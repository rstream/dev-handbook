# SuSE Linux 4.2 - set up wallpaper

[← back](index.md)

This guide uses XV 3.10a to display a JPEG image on the X Window desktop. X must already be configured and working;

## 1. Install XV

Run YaST from a text console and select packages for installation:

1. Select the **pay** series (Commercial Software), or select **ALL** to view all packages.
2. Select **xv**. YaST displays a shareware notice; choose **Continue**.
3. If prompted about dependencies, choose **AUTO** to select missing packages. In this installation XV required `xf86` and `libgr`.
4. Finish package selection and start the installation.

XV is shareware; consult its included documentation for its usage terms.

## 2. Prepare and test an image

Place a JPEG image in the guest filesystem. For example, transfer it from the host FTP server using binary mode. The examples below assume the file is `/root/wallpaper.jpg`; replace this path with the actual location. An image matching the desktop resolution, such as 1280x720, fills the screen without resizing.

Start X and open an `xterm`. To view the image:

```sh
xv /root/wallpaper.jpg
```

In XV, choose **Root → Root: Centered**, then click **Quit**. The image remains on the desktop for the current X session. Alternatively, set it directly from `xterm`:

```sh
xv -root -quit /root/wallpaper.jpg
```

## 3. Restore wallpaper at X startup

The system's default startup script is `/usr/X11R6/lib/X11/xinit/xinitrc`. If the current user has no `~/.xinitrc`, copy that script into the user's home directory:

```sh
cp /usr/X11R6/lib/X11/xinit/xinitrc ~/.xinitrc
chmod u+w ~/.xinitrc
vim ~/.xinitrc
```

The destination name starts with a dot. For root it is `/root/.xinitrc`. If `~/.xinitrc` already exists, edit it instead of overwriting it.

Find `# start some nice programs` and insert the XV command before the programs and window manager are started:

```sh
# start some nice programs
xv -root -quit /root/wallpaper.jpg

xclock -geometry 50x50-1+1 &
```

Use the full path to your image. Keep the existing lines that start the terminals and window manager, including `exec fvwm2`. The XV command must come **before** `exec`: commands after a successful `exec` will not run.

In Vim, press `Esc`, type `:wq`, and press Enter. Exit the X session and start it again with `startx`. The wallpaper should appear automatically. This setting applies only to the user whose home directory contains `.xinitrc`; repeat it for another user with an image path accessible to that user.
