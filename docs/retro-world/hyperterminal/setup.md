# HyperTerminal setup

[← HyperTerminal guide](./index.md)

First complete the [VirtualModem and VirtualBox setup](../virtual-modem.md). Keep VirtualModem running and verify established TCP connections for both guests. This confirms the host transport, but does not yet prove that the guests can open COM1.

## 1. Check COM1 in the guest OS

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

## 2. Release COM1 if Remote Access Service is running (NT4 only)

On the tested NT4 Server, HyperTerminal initially reported `Unable to open COM1` because Remote Access Server was running.

1. Close HyperTerminal.
2. Open **Control Panel → Services**.
3. Find **Remote Access Server** and click **Stop** if it is running.
4. Leave the service startup type unchanged.
5. Reopen HyperTerminal and try COM1 again.

**Important:** We also attempted to stop **Remote Access Connection Manager**, but NT4 returned error 2140. The manager was left running. Stopping Remote Access Server alone was sufficient to release COM1 in our experiment. Do not disable or uninstall the manager or modem driver unnecessarily.

On an NT4 installation without RAS, this step may not be needed. Skip this step on Windows 95 in our configuration; no RAS service needed to be stopped there. If COM1 still cannot be opened, check whether another application is using it.

## 3. Create a direct HyperTerminal session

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

## 4. Test AT commands

For an overview of command and data modes, switching between them, and a command reference, see [Modem basics](../modem-basics.md).

Type `AT` and press Enter. The modem should respond:

```text
OK
```

If the typed characters are invisible, open **File → Properties → Settings → ASCII Setup** and enable **Echo typed characters locally**. This was the working echo configuration in our experiment.

Keep **Send line ends with line feeds** disabled while issuing AT commands: Enter should send CR (`\r`).

Do not use Up/Down arrows to recall commands. HyperTerminal sends their escape sequences to the modem, which can corrupt the command buffer. If this happens, press Enter to clear the pending command, then type a fresh command.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| `Unable to open COM1` on NT4 | Check Control Panel → Ports and stop Remote Access Server if running. |
| `Unable to open COM1` on Win95 | Check Device Manager and run Add New Hardware if COM1 is absent. |
| `AT` returns `OK`, but typed text is invisible | Enable local echo in HyperTerminal. |
| No established host TCP connection | Check the [VirtualModem troubleshooting guide](../virtual-modem.md#8-troubleshooting). |

Next: [establish a telephone connection and exchange text](./connection.md).
