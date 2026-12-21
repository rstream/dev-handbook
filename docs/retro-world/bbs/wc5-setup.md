# Wild Cat 5 - install and initial setup

[← back](./index.md)

This guide describes the setup for accepting modem calls on Wildcat! 5. The host runs Windows 10, VirtualBox, com0com and the project's Python VirtualModem. The BBS runs on Windows NT 4 Server.

Note: calling to BBS using COM port "mode=TCP" will not work - BBS will not accept the call, that's why you need:
* install and set up `com0com` software
* set COM port mode to "Host Device" / Address = `\\.\CNCA0`

## 1. Install Wildcat! 5

1. Transfer the Wildcat! 5 installer to NT4 Server using the auxiliary host-only FTP connection.
2. Run the installer and select **Wildcat 5 Install**.
3. Run **wcSetup** and create a new configuration.
4. Start **wcServer**, then **wcLocal**. Register a local user and confirm that the BBS starts.

## 2. Install and configure com0com on the host

1. Download the [signed com0com 2.2.2.0 x64 package](https://sourceforge.net/projects/com0com/files/com0com/2.2.2.0/com0com-2.2.2.0-x64-fre-signed.zip/download) and install it on Windows 10 (project page: https://sourceforge.net/projects/com0com/).
2. Open **Setup for com0com**. Use the pair **CNCA0** and **CNCB0**.
3. Configure the signal connections for **CNCA0**:
    - Connect (drag&drop) DSR on the left with RTS on the right
    - Make sure:
        - DSR and CTS connect to the opposite port's RTS.
        - DCD connects to the opposite port's DTR.
4. Click **Apply**.

CNCA0 connects to VirtualBox. CNCB0 connects to the Python modem. The RTS connection supplies DSR and CTS; DTR controls DCD.

## 3. Connect NT4 Server to CNCA0

With the VM powered off, open **Settings → Serial Ports → Port 1**:

- Enable the port and select **COM1**.
- Set **Port Mode** to **Host Device**.
- Set **Path/Address** to `\\.\CNCA0`.

To switch the running VM to this device, use the project's `reset-port-winnt4s-serial.cmd`. The TCP reset script targets a different connection mode.

## 4. Configure the Wildcat modem node

In **wcConfig → Node Settings**, configure node 1:

- Enable **Modem node** and select **COM1**.
- Select **Generic Hayes Compatible**.

Settings:
- determine ring using = Ring detect
- Connect tab:
    * Baud rate = 33600
    * String = CONNECT 33600

The tested modem profile uses `ATZ` to initialize and `ATA` to answer. Its Connect table includes baud rate `33600` and string `CONNECT 33600`. **Hardware flow control** was disabled during testing. The final **Determine ring using** selection was not recorded conclusively; verify it in the working configuration before reproducing it.

## 5. Start the modem and BBS

1. Stop any previous instance of VirtualModem.
2. On the host, run `start-modem-serial.cmd` from the project root. Wait for `Modem0 ready on CNCB0 (5550100)`.
3. Start **wcServer** on NT4 Server, then **wcOnline**. Wait for **Waiting for calls**.
4. On a client, open Tera Term or HyperTerminal connected to its VirtualModem COM port. Dial:

```text
ATDT5550100
```

Wildcat should show its welcome screen and ask for the caller's first name. If typed characters appear twice in Tera Term, disable **Setup → Terminal → Local echo**.

The successful call from NT4 Workstation reached the name prompt. Completing registration, logging out with Goodbye and making a second call still need confirmation.

Files:  
[start-modem-serial.cmd](start-modem-serial.cmd)  
[VirtualModem/start-modem-serial.py](start-modem-serial.py)  
