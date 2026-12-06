# HyperTerminal connection and text exchange

[← HyperTerminal guide](./index.md)

Complete [HyperTerminal setup](./setup.md) on both machines first. The examples use the [lab telephone numbers](./index.md#lab-numbering).

## 1. Establish a test telephone connection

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

## 2. Exchange text

After `CONNECT`, the modems enter data mode. Type a message on Win95A and verify that it appears on NT4. Reply from NT4 and verify reception on Win95A.

If pressing Enter causes the next message to overwrite the beginning of the previous line, the terminal is receiving CR without LF.

For interactive text exchange, enable **Send line ends with line feeds** under **File → Properties → Settings → ASCII Setup** on both machines. Leave **Append line feeds to incoming line ends** disabled to avoid adding unnecessary line feeds. Before the next AT-command session, restore CR-only sending.

## 3. Continue with file transfer or hang up

To send a file, keep the call active in data mode and continue to [File transfer](./file-transfer.md).

To finish the call:

1. Stop typing for at least one second.
2. Type `+++` promptly without Enter, then wait at least one second for `OK`.
3. Restore CR-only sending in ASCII Setup.
4. Type `ATH` and press Enter to hang up.

Returning to command mode with `+++` keeps the call active; `ATH` ends it. To resume data transfer instead, use `ATO`. See [Modem basics](../modem-basics.md) for mode transitions and VirtualModem-specific responses. This escape/hang-up procedure is based on source inspection, rather than the original connection test.

## Troubleshooting and logs

| Symptom | Check |
| --- | --- |
| Dial returns `BUSY` | Check the exact telephone number and whether the destination is available. In our test, a mistyped number returned `BUSY`. |
| Dial returns `OK` instead of `RING` on the remote side | Inspect the log for unexpected bytes before the AT command, such as arrow-key escape sequences. Retry with a clean uppercase command. |
| Text overwrites the previous line | Enable CRLF sending for text exchange. |

See [Virtual modem logs](../virtual-modem.md#7-logs) for the log location, live monitoring, and traffic markers.
