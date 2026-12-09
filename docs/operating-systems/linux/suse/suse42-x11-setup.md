# SuSE Linux 4.2 - setup X11

[← back](index.md)

## Contents

1. [VGA16: 16 colours](#1-vga16-16-colours)
2. [Original BOXV: 8-bit colour](#2-original-boxv-8-bit-colour)
3. [Experimental BOXV16: 16-bit colour](#3-experimental-boxv16-16-bit-colour)

## 1. VGA16: 16 colours

### Prerequisites

This procedure configures XFree86 3.1.2 in VirtualBox with a **VBoxVGA** graphics controller and a **PS/2 mouse**. It provides a basic 640x480 display with 16 colours. The mouse, terminal windows and graphical desktop were tested.

Log in as `root` and check that the X startup script, configuration tool and VGA16 server are installed:

```sh
ls -l /usr/X11R6/bin/startx /usr/X11R6/bin/xf86config /usr/X11R6/bin/XF86_VGA16
```

Install the missing X components from the SuSE installation media using YaST if necessary. `XF86_SVGA` is a separate server; the steps below use `XF86_VGA16`.

### Create the X configuration

Run the configuration tool:

```sh
/usr/X11R6/bin/xf86config
```

Answer its prompts as follows:

1. Select **PS/2 Mouse** and enter `/dev/psaux` as the mouse device. Enable three-button emulation only if needed: it emulates the middle button by pressing the left and right buttons together.
2. Decline the special Alt-key bindings for the initial US keyboard setup.
3. For the virtual monitor, select **standard VGA** horizontal sync and vertical refresh **50–70 Hz**. Enter `vboxmonitor` as the monitor identifier; leave the other descriptive strings at their defaults.
4. Skip the video-card database and select **XF86_VGA16** as the default screen type. Decline creation of the `X` symbolic link if the existing SuSE link already selects `XF86_VGA16`.
5. Select **Other** for video memory and enter **8192 KB**, matching the VM video-memory allocation. Enter `vboxcard` as the card identifier; leave the other descriptive strings at their defaults. This setting does not change the memory allocated to the VM.
6. Leave the clock chip unspecified and skip `X -probeonly`. Save the generated file as `/etc/XF86Config`.

The monitor frequency choices above are for this virtual machine. For a physical monitor, use its actual specifications.

### Set the VGA clocks and screen size

Back up the generated configuration and open it:

```sh
cp /etc/XF86Config /etc/XF86Config.backup
vim /etc/XF86Config
```

In the `Device` section identified as `vboxcard`, add the `Clocks` line before `EndSection`:

```text
Section "Device"
    Identifier "vboxcard"
    # Keep the other existing settings.
    Clocks 25.175 28.322
EndSection
```

These are VGA pixel clocks in MHz. The `Device` identifier must match the one referenced by the VGA16 screen section; do not add the line to a different device definition.

In the `Screen` section with `Driver "vga16"`, set its `Display` subsection to:

```text
    Subsection "Display"
        Modes "640x480"
        ViewPort 0 0
        Virtual 640 480
    EndSubsection
```

This makes the virtual desktop match the visible screen. A larger `Virtual` size causes the view to pan when the pointer reaches an edge.

Check that **all** `Modes` entries in the file have quoted mode names, including entries in unused screen sections. For example:

```text
Modes "640x400"
```

Keep the remaining generated settings. In Vim, press `Esc`, type `:wq`, and press Enter to save and exit.

### Start and use X

Start the graphical session:

```sh
/usr/X11R6/bin/startx
```

The desktop should show terminal windows and respond to the mouse. Test by typing a command in an `xterm`. To leave the session, use the window manager's exit menu. Changes to `/etc/XF86Config` take effect on the next X startup.

This initial VGA16 setup is limited to 16 colours. Continue below for BOXV.

## 2. Original BOXV: 8-bit colour

Michal Necasek's modified `XF86_SVGA` adds VBoxVGA support and provides 8-bit colour. The [Caldera OpenLinux article](https://virtuallyfun.com/2013/03/27/caldera-open-linux/) discusses the server. The downloaded original BOXV binary is also in this project at `drivers/boxv-svga/original/XF86_SVGA`. Transfer it to the guest, for example on a floppy or via the auxiliary FTP connection.

### Replace the stock SVGA server

If the stock `XF86_SVGA` is installed, back it up before replacing it. Replace `/data/temp/XF86_SVGA` below with the actual location of the downloaded BOXV binary in the guest:

```sh
cp /usr/X11R6/bin/XF86_SVGA /usr/X11R6/bin/XF86_SVGA.orig
cp /data/temp/XF86_SVGA /usr/X11R6/bin/XF86_SVGA
chmod 755 /usr/X11R6/bin/XF86_SVGA
```

If the stock file is absent, skip the first command. Keep `XF86_VGA16` as a fallback. Check the existing link chain before changing it:

```sh
ls -l /usr/X11R6/bin/X /var/X11R6/bin/X
```

On this SuSE installation, `/usr/X11R6/bin/X` points to `/var/X11R6/bin/X`. Update the latter to select the BOXV server:

```sh
ln -sf /usr/X11R6/bin/XF86_SVGA /var/X11R6/bin/X
```

If the first link points somewhere else on your system, inspect and adjust that chain rather than assuming this layout.

### Configure the SVGA screen

Back up `/etc/XF86Config` before editing it. In the `Monitor` section with `Identifier "vboxmonitor"`, change `HorizSync` to `30-65` for this virtual monitor; leave `VertRefresh 50-70`. Do not use these ranges for a physical monitor without checking its specifications.

In the `Device` section with `Identifier "vboxcard"`, enable `VideoRam 8192` if commented, and comment out the VGA16 `Clocks 25.175 28.322` line. The BOXV server detects the chipset and supplies its own clock values. Set `VideoRam` to match the VM allocation.

In the `Screen` section with `Driver "svga"`, select the named device and monitor. Configure the 8-bit `Display` subsection:

```text
Section "Screen"
    Driver            "svga"
    Device            "vboxcard"
    Monitor           "vboxmonitor"
    Subsection "Display"
        Depth    8
        Modes    "800x600" "640x480" "1024x768"
        ViewPort 0 0
        Virtual  800 600
    EndSubsection

EndSection
```

The first usable mode is the initial mode. With `Virtual 800 600`, 640x480 can pan across the larger desktop and 1024x768 is discarded because it exceeds the virtual size. Comment out `Virtual` to let the server choose the virtual size from usable modes; smaller modes may then pan. Not every listed mode is necessarily usable: it must also have a matching modeline and clock.

### Start and verify 8-bit X

Exit any current X session, run `startx`, and check the root window depth in an X terminal:

```sh
xdpyinfo | grep "depth of root"
```

The original BOXV server should report `8 planes`. Accepted modes can be switched with Ctrl+Alt+keypad +/−. Leave the session before continuing.

## 3. Experimental BOXV16: 16-bit colour

`XF86_BOXV16` is a separate experimental modification of Necasek's BOXV server. In this SuSE 4.2 VM it started successfully and `xdpyinfo` reported 16 planes. Further visual validation is ongoing; 24- and 32-bit modes are not implemented.

### Add and select the 16-bit server

Transfer `drivers/boxv-svga/boxv16/XF86_BOXV16` from this project to the guest. Copy it alongside `XF86_SVGA` and make it executable; replace the example source path with its actual location:

```sh
cp /data/temp/XF86_BOXV16 /usr/X11R6/bin/XF86_BOXV16
chmod 755 /usr/X11R6/bin/XF86_BOXV16
ln -sf /usr/X11R6/bin/XF86_BOXV16 /var/X11R6/bin/X
```

This preserves the original 8-bit BOXV server. The link command assumes the SuSE link chain checked in the previous section.

### Set 16-bit colour as the default

In `/etc/XF86Config`, edit the `Screen` section with `Driver "svga"`. Add `DefaultColorDepth 16` outside the display subsections and add a 16-bit subsection alongside the existing 8-bit subsection:

```text
Section "Screen"
    Driver            "svga"
    Device            "vboxcard"
    Monitor           "vboxmonitor"
    DefaultColorDepth 16

    Subsection "Display"
        Depth    8
        Modes    "800x600" "640x480" "1024x768"
        ViewPort 0 0
        Virtual  800 600
    EndSubsection

    Subsection "Display"
        Depth    16
        Modes    "800x600" "640x480" "1024x768"
        ViewPort 0 0
        Virtual  800 600
    EndSubsection
EndSection
```

### Start and verify 16-bit X

Exit any current X session, then run:

```sh
startx
```

In an X terminal, check the root window depth:

```sh
xdpyinfo | grep "depth of root"
```

The confirmed result was `16 planes`. Modes accepted by the server can be switched with Ctrl+Alt+keypad +/−. A message that the SpeedUp code selection changed because the virtual width is not 1024 is informational.

On this SuSE installation `startx` is a shell function that runs the real script in the background and saves errors to `~/.X.err`. If startup fails, inspect it with `less ~/.X.err`.
