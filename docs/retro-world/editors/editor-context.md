# ConTEXT

[← back](../index.md)

ConTEXT v0.98.6 is a code editor with syntax highlight which can work on Windows NT 4.0.

## Download and install

Download: https://www.contexteditor.org/downloads

## Highlight support

By default, ConTEXT does not have support for `bat`/`cmd` files.

You can download the highlighters for `bat`/`cmd` (and many other formats) here: https://www.contexteditor.org/highlighters

Download `*.chl` files and copy them to:
```
C:\Program Files\ConTEXT\Highlighters
```

**Note:** there's no way to set dark theme for all formats, so you have to do it on a per-format basis for each format you use.

## Settings backup

To back up all settings, including manually set colors, run:
```
regedit /e D:\context-settings.reg "HKEY_CURRENT_USER\Software\Eden\ConTEXT"
```

**Note:** color settings for custom highlighters (from `*.chl` files) are not stored in the registry. They are stored directly in `*.chl` files - so you need to back up them after you set up your color theme (you need to do this for `bat`/`cmd`).
