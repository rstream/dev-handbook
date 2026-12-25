# Seyon - GUI modem terminal

[← back](index.md)

On SuSE Linux 4.2 is available out of the box.

## Start

You should specify a COM port:
```shell
seyon -modem /dev/ttyS0
```

## Seyon Terminal Emulator

Main window for entering commands.

### Chat mode

By default, does not append `LF` to the incoming messages, so you should set up "Send CR+LF" on another end.

## Seyon Command Center

Settings window.

### Send CR/LF at the end of line

`Set` > `New Line` > `NL->CR/LF`
