"""Use a Windows COM pair for the Wildcat node and TCP for the other nodes."""

import asyncio
import ctypes
from ctypes import wintypes
import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)

import config
from common import MsgType, QueueMessage, VConnEventType, VConnState, logger, phone2modem
from fake_conn_server import create_server
from main import create_handler
from modem import Modem


class SerialPort:
    def __init__(self, name):
        win32 = ctypes.WinDLL("kernel32", use_last_error=True)
        handle = wintypes.HANDLE
        dword = wintypes.DWORD
        pointer = wintypes.LPVOID
        win32.CreateFileW.argtypes = [wintypes.LPCWSTR, dword, dword, pointer, dword, dword, handle]
        win32.CreateFileW.restype = handle
        for operation in (win32.ReadFile, win32.WriteFile):
            operation.argtypes = [handle, pointer, dword, ctypes.POINTER(dword), pointer]
        win32.SetCommTimeouts.argtypes = [handle, pointer]
        win32.EscapeCommFunction.argtypes = [handle, dword]
        win32.GetCommModemStatus.argtypes = [handle, ctypes.POINTER(dword)]
        win32.CloseHandle.argtypes = [handle]
        self.win32 = win32
        self.handle = win32.CreateFileW("\\\\.\\" + name, 0xC0000000, 0, None, 3, 0, None)
        if self.handle == ctypes.c_void_p(-1).value:
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            # Return immediately from reads and bound writes to one second.
            self.check(win32.SetCommTimeouts(self.handle, (dword * 5)(0xFFFFFFFF, 0, 0, 0, 1000)))
            self.set_carrier(False)
            self.check(win32.EscapeCommFunction(self.handle, 3))  # SETRTS
        except OSError:
            self.close()
            raise

    @staticmethod
    def check(result):
        if not result:
            raise ctypes.WinError(ctypes.get_last_error())

    def set_carrier(self, active):
        # CNCB0 DTR is wired to CNCA0 DCD.
        self.check(self.win32.EscapeCommFunction(self.handle, 5 if active else 6))

    def terminal_ready(self):
        # CNCA0 DTR is wired to CNCB0 DSR.
        status = wintypes.DWORD()
        self.check(self.win32.GetCommModemStatus(self.handle, ctypes.byref(status)))
        return bool(status.value & 0x20)

    def read(self):
        data = ctypes.create_string_buffer(4096)
        count = wintypes.DWORD()
        self.check(self.win32.ReadFile(self.handle, data, len(data), ctypes.byref(count), None))
        return data.raw[:count.value]

    def write(self, data):
        count = wintypes.DWORD()
        self.check(self.win32.WriteFile(self.handle, data, len(data), ctypes.byref(count), None))
        if count.value != len(data):
            raise OSError(f"COM port wrote {count.value} of {len(data)} bytes")

    def close(self):
        self.win32.EscapeCommFunction(self.handle, 6)  # CLRDTR
        self.win32.EscapeCommFunction(self.handle, 4)  # CLRRTS
        self.win32.CloseHandle(self.handle)


async def run_serial(modem, port):
    carrier = False
    terminal_ready = port.terminal_ready()
    modem.activated = True
    try:
        while True:
            ready = port.terminal_ready()
            call = modem.vconn
            connected = call is not None and call.status == VConnState.CONNECTED
            if connected and terminal_ready and not ready:
                # Wildcat drops DTR when the caller selects Goodbye.
                await call.close(modem)
                await modem.process_msg(QueueMessage(MsgType.VConnEvent, VConnEventType.HANG))
                connected = False
            terminal_ready = ready
            if connected != carrier:
                port.set_carrier(connected)
                carrier = connected
            data = port.read()
            if data:
                logger.info(f">{modem.id} {data!r}")
                await modem.msg_recvq.put(QueueMessage(MsgType.ComData, data))
            while not modem.com_sendq.empty():
                data = modem.com_sendq.get_nowait()
                logger.info(f"<{modem.id} {data!r}")
                port.write(data)
            await asyncio.sleep(0.01)
    finally:
        modem.activated = False


async def main():
    tasks = []
    servers = []
    serial = None
    try:
        for index, cfg in enumerate(config.modems):
            modem = Modem(index, cfg["phone"], cfg["bps"])
            phone2modem[modem.phone] = modem
            tasks.append(asyncio.create_task(modem.main_loop()))
            if modem.phone == "5550100":
                serial = SerialPort("CNCB0")
                tasks.append(asyncio.create_task(run_serial(modem, serial)))
                print("Modem0 ready on CNCB0 (5550100)", flush=True)
            else:
                server = await create_server(create_handler(modem), cfg["address"])
                servers.append(server)
                tasks.append(asyncio.create_task(server.serve_forever()))
        await asyncio.gather(*tasks)
    finally:
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
        for server in servers:
            server.close()
            await server.wait_closed()
        if serial is not None:
            serial.close()


if __name__ == "__main__":
    asyncio.run(main())
