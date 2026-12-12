# minicom

[← back](../index.md)

Minicom is a text-mode terminal for communicating through a serial port and modem. These instructions use the existing VirtualModem connection on COM1.

## Installation

On older SuSE Linux 4.2 may be pre-installed.

```sh
sudo zypper install minicom
```

## Configure

Run as root:

```sh
minicom -s
```

`-s` opens the setup menu. Under **Serial port setup**, check:

- **Serial Device:** `/dev/modem` (configured as a link to `/dev/cua0`, COM1).
- **Baud/Par/Bits:** `38400 8N1` (port speed, 8 data bits, no parity, 1 stop bit).
- **Hardware Flow Control:** `No`.
- **Software Flow Control:** `No`.

Under **Filenames and paths**, set **Download directory** to an existing directory for received files. An empty setting saved files in the directory from which Minicom was started in our test.

Choose **Save setup as dfl** to save the settings as defaults, then **Exit** to enter the terminal.

## Connect and chat

For subsequent sessions, start with `minicom`. Type `AT` and press Enter; the modem should respond `OK`. To dial a participant, enter `ATDT` followed by their phone number, for example:

```text
ATDT5550103
```

`ATDT` tells the modem to dial using tone dialling; `5550103` is the number of the NT4 workstation. Once the other side answers and the connection is established, type messages in the terminal.

If typed characters are invisible, toggle local echo with **Ctrl+A**, then **E**. In our version the setting did not persist after restarting Minicom.

## Transfer files

Both sides must use the same protocol and be ready to send or receive. In Minicom, press **Ctrl+A**, then **S** to send, or **Ctrl+A**, then **R** to receive; select a protocol and follow the prompts. When sending, select the file. Received files go to the configured download directory.

XMODEM and ZMODEM transfers have been tried with Tera Term on NT4. XMODEM can add padding to the end of a file; ZMODEM preserves the original file size. Minicom uses external transfer programs, which must be installed for the chosen protocol.

## Keyboard shortcuts

Press **Ctrl+A**, release the keys, then press the listed letter:

| Letter | Action |
|---|---|
| O | Open configuration |
| E | Toggle local echo |
| S | Send a file |
| R | Receive a file |
| Z | Show shortcut help |
| X | Exit Minicom |
