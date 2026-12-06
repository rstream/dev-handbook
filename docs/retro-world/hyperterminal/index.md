# HyperTerminal

[← back](../index.md)

## Purpose

Connect Windows NT 4.0 and Windows 95 virtual machines to a virtual telephone line and establish a direct modem-to-modem connection using HyperTerminal. No ISP, RAS connection, PPP or guest TCP/IP networking is required for this experiment.

Tested with Windows NT 4.0 Server SP6a and Windows 95 (Win95A), VirtualBox on a Windows 10 host, and [VirtualModem](https://github.com/starsharp06sharp/VirtualModem). Both machines act as ordinary telephone subscribers, not Internet providers. The same approach is intended for NT4 Workstation and Win95B, but those additional machines have not yet been tested.

> VirtualModem in this experiment is the Python application, not a Node.js application. TCP is used internally on the host to transport serial bytes; the guest sees a COM port.

## Guide

1. [Virtual modem](../virtual-modem.md) — configure the host emulator and VirtualBox serial ports.
2. [HyperTerminal setup](./setup.md) — check COM1, release it from RAS, and test AT commands.
3. [Connection and text exchange](./connection.md) — dial, answer, exchange text, and hang up.
4. [File transfer](./file-transfer.md) — send and receive a file using XMODEM.

For operating modes and AT commands, see [Modem basics](../modem-basics.md). For traffic markers and log locations, see [Virtual modem logs](../virtual-modem.md#7-logs).

## Lab numbering

Each subscriber needs a unique host TCP port and telephone number. The planned lab numbering is:

| Machine | Telephone number | Host TCP port |
|---|---|---|
| WinNT4 Server | 5550100 | 9000 |
| Win95A | 5550101 | 9001 |
| Win95B | 5550102 | 9002 |
| WinNT4 WS | 5550103 | 9003 |

Add corresponding entries to `modems` when expanding the lab.

## Result

The lab successfully verified COM1 access on both NT4 Server and Win95A, AT command exchange, incoming call notification, manual answering, `CONNECT 33600`, and bidirectional text exchange. No modem driver was needed for the direct terminal test, although an existing driver remained installed on NT4.

A subsequent XMODEM experiment received a short file padded to 128 bytes with `0x1A`.

The emulated connection transports digital bytes rather than real analog telephone signals. RAS/PPP operation and modem hardware control signals have not been validated by these tests.
