# HyperTerminal modem connection

[← back](./index.md)

Windows NT 4.0 and Windows 95 — Virtual Modem and HyperTerminal Setup

## Purpose

Connect Windows NT 4.0 and Windows 95 virtual machines to a virtual telephone line and establish a direct modem-to-modem connection using HyperTerminal. No ISP, RAS connection, PPP or guest TCP/IP networking is required for this experiment.

Tested with Windows NT 4.0 Server SP6a and Windows 95 (Win95A), VirtualBox on a Windows 10 host, and [VirtualModem](https://github.com/starsharp06sharp/VirtualModem). Both machines act as ordinary telephone subscribers, not Internet providers. The same approach is intended for NT4 Workstation and Win95B, but those additional machines have not yet been tested.

> VirtualModem in this experiment is the Python application, not a Node.js application. TCP is used internally on the host to transport serial bytes; the guest sees a COM port.

## 1. Configure VirtualModem on the host

Install Python 3 and download VirtualModem from its GitHub repository. In the VirtualModem directory, edit `config.py`:

```python
# -*- coding: utf-8 -*-
import logging

log_level = logging.DEBUG

modems = [
    {
        # WinNT4 Server
        'address': ('127.0.0.1', 9000),
        'phone': '5550100',
        'bps': 33600,
    },
    {
        # Win95A
        'address': ('127.0.0.1', 9001),
        'phone': '5550101',
        'bps': 33600,
    },
]
```

Start VirtualModem from its directory on the Windows 10 host:

```cmd
python main.py
```

The program may produce no console output. Leave it running. In a second Git Bash window, verify that both TCP ports are listening:

```bash
netstat -ano | grep -E ':(9000|9001)'
```

Expected: `LISTENING` on `127.0.0.1:9000` and `127.0.0.1:9001`.

Each subscriber needs a unique host TCP port and telephone number. The planned lab numbering is:

| Machine | Telephone number | Host TCP port |
|---|---|---|
| WinNT4 Server | 5550100 | 9000 |
| Win95A | 5550101 | 9001 |
| Win95B (planned) | 5550102 | 9002 |
| WinNT4 WS (planned) | 5550103 | 9003 |

Add corresponding entries to `modems` when expanding the lab.

## 2. Configure the virtual serial port

Shut down both virtual machines. For each VM, in VirtualBox, open **Settings → Serial Ports → Port 1**.

| Setting | Value |
|---|---|
| Enable Serial Port | Checked |
| Port Number | COM1 |
| IRQ | 4 |
| I/O Port | 0x3F8 |
| Port Mode | TCP |
| Connect to existing pipe/socket | Checked |
| Path/Address | `127.0.0.1:9000` (NT4), `127.0.0.1:9001` (Win95A) |

VirtualBox acts as a TCP client; VirtualModem must already be running. The address is on the Windows 10 host, not inside either guest.

Start both VMs and repeat the `netstat` command on the host. An `ESTABLISHED` connection for each of ports 9000 and 9001 confirms that both VirtualBox instances have connected to their virtual modems. This alone does not confirm that either guest can open COM1.

## 3. Check COM1 in the guest OS

### Windows NT 4.0

Open **Start → Settings → Control Panel → Ports**.

Verify that COM1 is listed. If it is missing, check the VirtualBox serial-port configuration before proceeding.

An installed modem driver is not required for direct COM-port communication. In the tested NT4 Server installation, `Standard 28800 bps Modem` was already installed on COM1. It was left installed.

### Windows 95

Open **Control Panel → System → Device Manager → Ports (COM & LPT)**.

Verify that `Communications Port (COM1)` is present and has no warning icon. In our Win95A installation, the entire Ports category was initially missing, even though the host TCP connection was established. HyperTerminal reported `Unable to open COM1`.

To install the newly added serial port:

1. Open **Control Panel → Add New Hardware**.
2. Click **Next** and select **Yes (Recommended)** when asked to search for new hardware.
3. Let Windows detect and install the communications port.
4. Restart if prompted and verify COM1 in Device Manager.

Automatic hardware detection solved the problem in our lab. If detection fails, check VirtualBox settings and consider manually adding a standard communications port using IRQ 4 and I/O address `0x3F8` (manual installation was not needed in our test).

## 4. Release COM1 if Remote Access Service is running (NT4 only)

On the tested NT4 Server, HyperTerminal initially reported `Unable to open COM1` because Remote Access Server was running.

1. Close HyperTerminal.
2. Open **Control Panel → Services**.
3. Find **Remote Access Server** and click **Stop** if it is running.
4. Leave the service startup type unchanged.
5. Reopen HyperTerminal and try COM1 again.

**Important:** We also attempted to stop **Remote Access Connection Manager**, but NT4 returned error 2140. The manager was left running. Stopping Remote Access Server alone was sufficient to release COM1 in our experiment. Do not disable or uninstall the manager or modem driver unnecessarily.

On an NT4 installation without RAS, this step may not be needed. Skip this step on Windows 95 in our configuration; no RAS service needed to be stopped there. If COM1 still cannot be opened, check whether another application is using it.

## 5. Create a direct HyperTerminal session

On both machines, open **Start → Programs → Accessories → HyperTerminal** and create a new connection, for example `Modem Test`.

In the **Connect using** list, choose **Direct to COM1**, not `Standard 28800 bps Modem`.

This bypasses Windows modem control and lets us send Hayes AT commands ourselves.

On Windows 95, HyperTerminal may warn that no modem is installed and offer to install one. Decline the installation and continue with Direct to COM1. This worked in our test. NT4 already had a modem driver installed; there was no need to remove it.

Configure the port:

| Setting | Value |
|---|---|
| Bits per second | 115200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |
| Flow control | None |

The 115200 bit/s setting is the computer-to-modem serial speed; 33600 bit/s is the configured virtual modem-to-modem connection speed.

The HyperTerminal status should indicate `Connected`. At this point it means that the serial port is open, not that a telephone call has been established.

## 6. Test AT commands

For an overview of command and data modes, switching between them, and a command reference, see [Modem basics](./modem-basics.md).

Type `AT` and press Enter. The modem should respond:

```text
OK
```

If the typed characters are invisible, open **File → Properties → Settings → ASCII Setup** and enable **Echo typed characters locally**. This was the working echo configuration in our experiment.

Keep **Send line ends with line feeds** disabled while issuing AT commands: Enter should send CR (`\r`).

Do not use Up/Down arrows to recall commands. HyperTerminal sends their escape sequences to the modem, which can corrupt the command buffer. If this happens, press Enter to clear the pending command, then type a fresh command.

## 7. Establish a test telephone connection

Keep HyperTerminal open on both machines, with both modems responding to `AT`. Leave Remote Access Server stopped on NT4.

On Win95A, type:

```text
ATDT5550100
```

On NT4, expect:

```text
RING
```

Answer the call on NT4:

```text
ATA
```

Both terminals should report:

```text
CONNECT 33600
```

This is the incoming-call procedure tested successfully in our lab. NT4 can also attempt an outgoing call by dialing `ATDT5550101` while Win95A answers with `ATA`; that direction was not tested in this session.

## 8. Exchange text

After `CONNECT`, the modems enter data mode. Type a message on Win95A and verify that it appears on NT4. Reply from NT4 and verify reception on Win95A.

If pressing Enter causes the next message to overwrite the beginning of the previous line, the terminal is receiving CR without LF.

For interactive text exchange, enable **Send line ends with line feeds** under **File → Properties → Settings → ASCII Setup** on both machines. Leave **Append line feeds to incoming line ends** disabled to avoid adding unnecessary line feeds. Before the next AT-command session, restore CR-only sending.

## 9. Troubleshooting and logs

VirtualModem writes its network log to `log/network.log`. From its directory in Git Bash:

```bash
tail -n 60 log/network.log
```

To monitor live traffic:

```bash
tail -f log/network.log
```

| Symptom | Check |
|---|---|
| No console output from Python | Verify listening ports with `netstat`; silence is not necessarily an error. |
| No established TCP connection | Check VirtualModem startup, TCP address and VirtualBox client mode. |
| `Unable to open COM1` | NT4: check Control Panel → Ports and stop Remote Access Server if running. Win95: check Device Manager and run Add New Hardware if COM1 is absent. |
| `AT` returns `OK`, but typed text is invisible | Enable local echo in HyperTerminal. |
| Dial returns `BUSY` | Check the exact telephone number and whether the destination is available. In our test, a mistyped number returned `BUSY`. |
| Dial returns `OK` instead of `RING` on the remote side | Inspect the log for unexpected bytes before the AT command, such as arrow-key escape sequences. Retry with a clean uppercase command. |
| Text overwrites the previous line | Enable CRLF sending for text exchange. |

In the example configuration, log markers `>0` and `<0` represent traffic from and to NT4 respectively; `>1` and `<1` represent Win95A. `\r` denotes CR and `\n` denotes LF.

## Result

The lab successfully verified COM1 access on both NT4 Server and Win95A, AT command exchange, incoming call notification, manual answering, `CONNECT 33600`, and bidirectional text exchange. No modem driver was needed for the direct terminal test, although an existing driver remained installed on NT4.

The emulated connection transports digital bytes rather than real analog telephone signals. RAS/PPP operation and the handling of modem hardware control signals have not been validated by this test.
