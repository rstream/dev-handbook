# Windows 95 - display driver

[← back](index.md)

## 1. Install the display driver

Use **VBoxVGA** as the VirtualBox graphics controller and install
**VBEMP9x** inside Windows 95.

[Driver download page](https://bearwindows.zcm.com.au/vbe9x.htm)

Restart Windows and check that **Display Properties → Settings** opens
and offers additional color depths and resolutions.

Make sure you installed a correct `display driver` (e.g. SuperVGA 1280x1024), so it will support all resolutions of your graphics card.

## 2. Add widescreen resolutions

Fully shut down the VM.

Open **cmd.exe on the Windows host** and run:

```bat
"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" setextradata "Win95B" "CustomVideoMode1" "1024x600x16"
"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" setextradata "Win95B" "CustomVideoMode2" "1280x720x16"
"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" setextradata "Win95B" "CustomVideoMode3" "1024x600x32"
"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" setextradata "Win95B" "CustomVideoMode4" "1280x720x32"
```

Replace `Win95B` if your VM has another name.

Start Windows and open **Display Properties → Settings**.
Select the appropriate color depth and resolution.

All four combinations are supported by the working configuration:

| Resolution | Color depth |
| --- | --- |
| 1024 × 600 | 16-bit or 32-bit |
| 1280 × 720 | 16-bit or 32-bit |

These settings persist; do not repeat the commands at every startup.
