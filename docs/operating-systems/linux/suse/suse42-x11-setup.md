# SuSE Linux 4.2 - setup X11

[← back](index.md)

## Contents

1. [VGA16: 16 colours](#1-vga16-16-colours)
2. [Original BOXV: 8-bit colour](#2-original-boxv-8-bit-colour)
3. [Experimental BOXV16: 16-bit colour](#3-experimental-boxv16-16-bit-colour)
4. [Experimental BOXV32: TrueColor](#4-experimental-boxv32-truecolor)
5. [Widescreen modes: 1024x600 and 1280x720](#5-widescreen-modes-1024x600-and-1280x720)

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

## 4. Experimental BOXV32: TrueColor

`XF86_BOXV32` extends BOXV16 with a 32 bpp framebuffer holding 24-bit RGB colour. In the SuSE 4.2 VM it started successfully: `xdpyinfo` reported `24 planes` and XV displayed a JPEG using a TrueColor visual. Packed 24 bpp is not implemented. Further testing of mode switching and restoration is needed.

### Install the server

Transfer `drivers/boxv-svga/boxv32/XF86_BOXV32` to the guest and copy it alongside the existing servers. Substitute the actual transfer location for `/data/temp`:

```sh
cp /data/temp/XF86_BOXV32 /usr/X11R6/bin/XF86_BOXV32
chmod 755 /usr/X11R6/bin/XF86_BOXV32
```

### Configure and test 32 bpp

In `/etc/XF86Config`, add a `Display` subsection to the `Screen` section with `Driver "svga"`, keeping the existing 8- and 16-bit subsections:

```text
    Subsection "Display"
        Depth    32
        Modes    "800x600"
        ViewPort 0 0
        Virtual  800 600
    EndSubsection
```

Keep `DefaultColorDepth 16` for the first test. Exit X and start the new server explicitly from a plain text console:

```sh
/usr/X11R6/bin/startx -- /usr/X11R6/bin/XF86_BOXV32 -bpp 32
```

In an X terminal run `xdpyinfo | grep "depth of root"`. The expected result is `24 planes`: the colour depth is 24 bits even though each framebuffer pixel occupies 32 bits. Open a JPEG in XV to check the colours. If the startup fails, capture the output:

```sh
/usr/X11R6/bin/startx -- /usr/X11R6/bin/XF86_BOXV32 -bpp 32 > /root/boxv32.log 2>&1
less /root/boxv32.log
```

### Select BOXV32 for normal startup

After the test, exit X and update the link, assuming the SuSE link chain verified in section 2:

```sh
ln -sf /usr/X11R6/bin/XF86_BOXV32 /var/X11R6/bin/X
```

To request 32 bpp by default, change `DefaultColorDepth 16` to `DefaultColorDepth 32` in the enclosing `Screen` section and run `startx`. This default setting has not yet been confirmed in the guest; the explicit `-bpp 32` startup above is the tested path. To return to BOXV16, restore the link to `/usr/X11R6/bin/XF86_BOXV16` and set `DefaultColorDepth 16`.

## 5. Widescreen modes: 1024x600 and 1280x720

These custom modes have been tried with `XF86_BOXV16`: 1024x600 worked at 8 and 16 bpp, and 1280x720 worked at 16 bpp. The 1280x720 mode at 8 bpp is configured below but has not been separately checked. At 200% VirtualBox zoom, 1280x720 fills a 2560x1440 host display.

### Define the modes

Edit `/etc/XF86Config`. In the existing `Monitor` section with `Identifier "vboxmonitor"`, add these lines before `EndSection`:

```text
    # 1024x600 @ 62.5 Hz
    Modeline "1024x600" 75 1024 1080 1184 1600 600 603 609 750
    # 1280x720 @ 62.5 Hz
    Modeline "1280x720" 75 1280 1328 1440 1600 720 723 728 750
```

Both use a 75 MHz pixel clock, 46.875 kHz horizontal scan and 62.5 Hz vertical refresh. The `Device` section should still have its old `Clocks` line commented out as described in section 2; BOXV supplies the clock. Keep the configured `HorizSync 30-65` and `VertRefresh 50-70` for this VM.

### Select a widescreen desktop

In the `Screen` section with `Driver "svga"`, set the `Display` subsections for the depths you intend to use to the same mode list and virtual size. For BOXV32 include the 32 bpp subsection:

```text
    Subsection "Display"
        Depth    8
        Modes    "1280x720" "1024x600" "800x600" "640x480"
        ViewPort 0 0
        Virtual  1280 720
    EndSubsection

    Subsection "Display"
        Depth    16
        Modes    "1280x720" "1024x600" "800x600" "640x480"
        ViewPort 0 0
        Virtual  1280 720
    EndSubsection

    Subsection "Display"
        Depth    32
        Modes    "1280x720" "1024x600" "800x600" "640x480"
        ViewPort 0 0
        Virtual  1280 720
    EndSubsection
```

Choose `DefaultColorDepth 16` or `32` for the selected server in the enclosing `Screen` section. The first usable `Modes` entry determines the initial resolution. `Virtual 1280 720` allocates a desktop large enough for the largest listed mode; when a smaller mode is selected, the visible area can pan across that desktop. If you prefer a fixed 1024x600 desktop, put that mode first and set `Virtual 1024 600`, but 1280x720 will then be rejected.

Save the file and start a fresh X session from a regular console shell, outside Midnight Commander. Check `xdpyinfo | grep "depth of root"`: expect `16 planes` for 16 bpp or `24 planes` for 32 bpp. The user confirmed the 1280x720 desktop at 16 bpp and displayed a 1280x720 JPEG in TrueColor with BOXV32. Switching modes while X is running via Ctrl+Alt+keypad +/− caused incomplete repainting of the background in this VM; restart X after changing the preferred mode in the configuration.
