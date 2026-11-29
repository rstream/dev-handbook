# Windows 95 OSR2 installation (VirtualBox)

[← back](./index.md)

## 1. Configure the virtual machine

Use the following storage and display settings:

| Setting | Value |
| --- | --- |
| VM name | Win95B |
| Hard disk | 1.2 GB |
| Storage controller | IDE |
| Hard disk and CD-ROM | Connected to IDE |
| Graphics controller | VBoxVGA |

Attach the Windows 95 installation ISO and boot from it.

The `A:\>` prompt can belong to the CD's emulated boot floppy.
The installation files are on a separate drive; with this boot image,
use `R:`.

## 2. Partition and format the hard disk

Run:

```dos
fdisk
```

1. Enable large disk support if you want FAT32.
2. Create a primary DOS partition for the system.
3. Mark the primary partition active.
4. Create an extended DOS partition and a logical drive for the second volume.
5. Exit FDISK and reboot from the CD.

Format both new volumes:

```dos
format C:
format D:
```

Confirm the prompts. Press Enter to leave the volume labels empty.

## 3. Run Setup

Check the installation directory:

```dos
dir R:\WIN95
```

Start the installer:

```dos
R:
cd \WIN95
setup
```

Follow the Setup prompts.

## 4. Complete installation and repair the network driver

After restarting, Setup may report:

```text
The file 'pcntnd.dos' on Windows 95 Disk 18 could not be found.
```

If the installation CD cannot be accessed through the source-path field:

1. Click **Cancel** in the file-copy dialog.
2. Allow Setup to finish and Windows to start.
3. Keep the installation ISO attached.
4. Open **My Computer → Properties → Device Manager**.
5. Open the network adapter's properties and update its driver.
6. Point the driver installer to the CD's `WIN95` directory.
7. Restart if requested.

Use the CD's current drive letter in Windows; it need not remain `R:`.

Cancelling the copy dialog leaves the network driver incomplete.
Updating it from the CD after Windows starts resolves this problem.

## 5. Install the display driver

Use **VBoxVGA** as the VirtualBox graphics controller and install
**VBEMP9x** inside Windows 95.

Restart Windows and check that **Display Properties → Settings** opens
and offers additional color depths and resolutions.

Make sure you installed a correct `display driver` (e.g. SuperVGA 1280x1024), so it will support all resolutions of your graphics card.

## 6. Add widescreen resolutions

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

## 7. Check network configuration

Run from **Start → Run**:

```text
winipcfg
```

Select the Ethernet adapter rather than **PPP Adapter**.

With TCP/IP installed, use an MS-DOS Prompt to test connectivity:

```dos
ping 192.168.56.1
```

Replace the address if your host-only network uses another host address.

## 8. Extend PATH permanently

Open from **Start → Run**:

```text
notepad C:\AUTOEXEC.BAT
```

Add the following line at the end, replacing `C:\TOOLS` with your folder:

```bat
SET PATH=%PATH%;C:\TOOLS
```

Save the file and restart Windows. Existing PATH entries are preserved.

## 9. Missing Web tab and Quick Launch

The **Web** tab in Display Properties and the **Quick Launch** toolbar
require **Windows Desktop Update**, supplied with Internet Explorer 4.

An installation with IE3 does not include these desktop features.
Check the browser version through **Help → About Internet Explorer**.

To add them, install IE4 with the **Windows Desktop Update** component.
This is a separate update, not a display-driver setting.