# Modem basics

[← back](./index.md)

A quick reference for the [HyperTerminal modem experiment](./hyperterminal/index.md). For host setup and traffic logs, see [Virtual modem](./virtual-modem.md).

## Operating modes

The modem interprets bytes from the computer differently depending on its mode:

| Mode | What happens to typed text | Telephone connection |
| --- | --- | --- |
| Command mode (offline) | The modem interprets AT commands locally. | No active call. |
| Data mode (online) | The modem sends bytes to the other modem. | Active. |
| Command mode (online) | The modem accepts local commands again. | Still active; returning to commands does not itself require hanging up. |

In data mode, typing `ATH` sends those characters to the other computer. Return to command mode before issuing a hang-up command. Opening COM1 in HyperTerminal only opens the computer-to-modem connection; it does not place a telephone call.

## Switching modes

```text
Command mode, no call
    └─ ATDT<number> / ATA → successful connection → Data mode
                                                      │
                                                     +++
                                                      ↓
                                             Command mode, call active
                                                ├─ ATO → Data mode
                                                └─ ATH → Command mode, no call
```

To escape from data mode, stop typing for at least one second, type `+++` promptly, then wait at least one second before typing anything else. Do **not** add `AT` or press Enter after `+++`. These pauses are commonly called *guard time*. On physical modems, timing and whether escape preserves the call depend on configuration; consult the modem manual. See the [U.S. Robotics escape-sequence reference](https://support.usr.com/support/0707/0707-files/0707-unkg-Manual.pdf#page=47).

Once the modem acknowledges command mode, use `ATO` to resume data transfer or `ATH` to hang up. For the HyperTerminal lab, restore CR-only sending before issuing AT commands.

## Basic commands

Enter these commands in **command mode**, followed by Enter (CR, `\r`). Use uppercase in this lab. `AT` is the attention prefix; `+++` is a separate escape sequence, not an AT command.

| Command | Purpose | Example |
| --- | --- | --- |
| `AT` | Check that the modem responds; normally returns `OK`. | `AT` |
| `ATDT<number>` | Dial a telephone number using tone dialing. | Win95A calls NT4: `ATDT5550100`. |
| `ATA` | Answer an incoming call after `RING`. | On NT4: `ATA`. |
| `ATH` / `ATH0` | Hang up. | After escaping from data mode: `ATH`. |
| `ATO` | Return to data mode on the existing call. | After `+++`: `ATO`. |
| `ATZ` | Reset the modem; exact reset behavior depends on the implementation. | `ATZ` |

General command reference: [U.S. Robotics AT command summary](https://support.usr.com/support/3453c-ref/3453c-ref-ug/alphabetic.html).

## VirtualModem specifics

The emulator implements a subset of modem behavior:

- Successful dialing or answering enters data mode with `CONNECT 33600` for this lab's configuration.
- `+++` preserves the call and returns `OK`. The implementation checks for a pause of about 0.5 seconds after the sequence; it does not enforce the usual preceding guard time. Use the one-second pauses above as a consistent manual procedure.
- `ATO` returns `CARRIER 33600`, rather than `CONNECT 33600`; with no connection it returns `NO CARRIER`.
- `ATH` closes the call and returns `OK`. `ATZ` also closes it and clears the emulated registers.
- Unknown commands can return `OK` even when unsupported. An `OK` response alone does not prove that a setting took effect.

These details were checked in the [command handler](https://github.com/starsharp06sharp/VirtualModem/blob/master/cmd_processor.py) and [mode-switching code](https://github.com/starsharp06sharp/VirtualModem/blob/master/modem.py). The lab verified dialing, answering, and text transfer; escape, resume, and hang-up behavior here is based on source inspection.
