# SuSE Linux 4.2 - installation

[← back](index.md)

## Contents

1. [Configure the VirtualBox machine](#configure-the-virtualbox-machine)
2. [Prepare installation media and floppies](#prepare-installation-media-and-floppies)
2. [Boot the installer](#boot-the-installer)
3. [Partition the disk](#partition-the-disk)
4. [Install the software](#install-the-software)
5. [Select the installed kernel and create a boot disk](#select-the-installed-kernel-and-create-a-boot-disk)
6. [Configure LILO](#configure-lilo)
7. [Configure networking and mail](#configure-networking-and-mail)
8. [Reboot and complete first-login setup](#reboot-and-complete-first-login-setup)
9. [Start and shut down](#start-and-shut-down)
10. [Slow SMTP init](#slow-smtp-init)

## Configure the VirtualBox machine

Create a separate VM for S.u.S.E. Linux 4.2. The following hardware choices are supported by the observed installation:

| VirtualBox setting | Configuration / evidence |
| --- | --- |
| Pointing device | PS/2 mouse; the YaST PS/2 driver and GPM test worked |
| Hard disk | IDE; Linux identified the first disk as `/dev/hda` |
| Optical drive | IDE ATAPI; identified as `/dev/hdc`, on the secondary IDE channel |
| Floppy drive | Enabled; attach images as needed below |
| Serial port | COM1 was detected as `cua0`; `/dev/modem` was linked to it |
| Network | TCP/IP configured for loopback only; no external interface configured at this stage |
| Clock | Choose the YaST GMT/local setting to match VirtualBox's **Hardware Clock in UTC Time** setting |

The system chipset, CPU count, memory size, graphics adapter, IDE controller model and disk capacity were discussed during setup, but their final values are not available in the retained record. In particular, do not confuse the **system chipset** with the independently selected **IDE controller type** (PIIX3 or PIIX4). Inspect the actual VM settings to record the exact choices.

## Prepare installation media and floppies

Keep the CD and three floppy images distinct:

| Medium | Purpose |
| --- | --- |
| S.u.S.E. 4.2 installation CD | Packages and installation data; attach as the virtual IDE CD-ROM |
| `BOOT02.img` | 1.44 MB installation boot floppy. The accompanying `README` describes BOOT02 IDE-1 and IDE-2; IDE-2 supports ATAPI drives and network cards |
| `suse-install-settings.IMA` | 1.44 MB YaST installation-settings disk. It contains `install.inf` and package selection `suse42dn.sel` |
| `suse-boot.IMA` | 1.44 MB image named for the recovery boot disk. Verify its role before overwriting it; the recovery disk has not been tested separately |

The boot image and its accompanying kernel `README` are present in `temp/suse`. The exact original CD location and extraction procedure are not available in the retained record; do not assume a particular directory on the CD. Preserve a copy of the installer floppy before creating or replacing any floppy image.

In VirtualBox, attach `BOOT02.img` to the floppy drive and the installation CD to the optical drive. When YaST requests a settings or recovery disk, use the appropriate writable image through **Devices → Floppy Drives**, keeping the installer image intact. The saved settings image can restore a previous YaST configuration; it is not the same thing as the boot disk. A recovered settings file may contain disk layout information, so review it before applying it to any other VM.

## Boot the installer

Boot the installation floppy with the CD attached and follow the installer into YaST. Select English and the ATAPI EIDE CD-ROM installation source; in this installation the CD drive appeared as `/dev/hdc`.

If YaST asks for a disk containing settings from an earlier installation, use it only if it is the intended settings disk: it may contain partition and mount-point information. Check those settings carefully, especially when using a disk created on another machine.

## Partition the disk

Use YaST's disk partitioning and mount-point setup. Partitioning and formatting destroy existing data on the selected virtual disk; check the target carefully.

The completed installation used these confirmed partitions:

| Device | Mount point | Confirmed details |
| --- | --- | --- |
| `/dev/hda1` | `/` | Root device, checked successfully at boot |
| `/dev/hda5` | Not confirmed | Present in the saved YaST settings; the entry does not establish its filesystem or role |
| `/dev/hda6` | `/data` | ext2, mounted read/write at boot |

The saved `install.inf` lists `hda1`, `hda5` and `hda6`; their exact partition sizes, swap assignment and creation sequence require confirmation. The boot output reported 1,024,001 filesystem blocks for `/dev/hda1` and 691,456 for `/dev/hda6`; these are filesystem figures, not verified partition sizes. Record `fdisk -l` and `cat /etc/fstab` from the installed VM to complete this section.

## Install the software

From YaST choose **Start / set up installation**, select the installation source and packages, and install them to the new root filesystem. SuSEconfig reads `/etc/rc.config` and applies configuration changes. Return to the main menu and select **Finish installation and exit YaST**.

The saved YaST selection `suse42dn.sel` is described as `suse 4.2 retro setup with dev/network tools`. Its `Toinstall` list records the chosen packages, including GCC, Apache, networking tools, terminal programs, XFree86 and FVWM. This is a saved selection, not independent proof that every package installed or runs. The complete list is reproduced below so the selection can be reconstructed:

```text
3d-chess 3dpixm 3dpixms a2ps aaa_base apache aps arena asedit at autolog axe
base bash bc bdflush bin86 binutils buffer cnews compress coolmail cpio cron
cvs db deco devs diald dialog diff dosemu duconv dump ed elm elvis ext2fs
file fileutil find fvwm fvwm1 fvwm95 gawk gcc gccinfo gdb gdbm ghostscr git
gpm gpp gppshare groff gsfonts gzip howto idled imagemag inetcfg ipfwadm joe
kbd kernmod ldso less libaout libc libcinfo libgpp lilo linclude linux loadlin
lxuser lynx mail make man manyfaqs mc metamail mgetty minicom modules mt_st
mtools nc ncftp ncpfs ncurses net_tool netcfg nkita nkitb nntpd nvi patch
pdksh perl pico pine plp ppp procmail ps recode rzsz samba sc screen sendmail
seyon sh_utils shadow sharutil shlibs strace sudo susefvwm syslogd sysvinit
taper tcl tcpdump tcsh termcap terminfo texinfo textutil timezone tk trn-spl
umsprogs unzip util uucp uucpcfg vim xaw3d xcoral xdoc xf86 xfm xfntcyr xftp
xgopher xless xli xman xmemory xmine xosview xpdf xpm xshared xsvga xsysinfo
xtail xtar xteddy xtetris xvga16 xwpick yast ypclient zip zsh
```

## Select the installed kernel and create a boot disk

1. At **Select kernel**, select **2. Non-SCSI-Kernel (net)** for the IDE/ATAPI machine. YaST describes it as supporting ATAPI CD-ROM drives and network cards. If a known working installation kernel differs, YaST recommends choosing that same kernel.
2. When asked to create a boot disk, attach a suitable writable floppy image and select **Yes**. Preserve this recovery disk: it contains a kernel independent of the installed LILO and hard-disk kernel. If YaST says an installation-settings disk is already in the drive, follow its instruction not to switch it at that prompt.
3. Wait for creation to finish. Test the disk separately before relying on it for recovery.

## Configure LILO

1. Accept the offer to configure LILO. For this dedicated VM, choose **Master boot record**, retain the enabled **linear** option and the displayed boot delay of `10`.
2. Press **F4 — New Config** and fill in:
    - Configuration name: `Suse4.2`
    - Operating system: **Boot Linux**
    - Root partition: `/dev/hda1`
    - Kernel: `/vmlinuz`
    - Leave **Kernel optional** unchecked.
3. Continue and verify the entry is listed. Select **Continue** to install LILO. Successful output in this installation was `Added Suse4.2 *`; the asterisk marks the default entry.

Installing a boot loader to an MBR modifies the boot record. The example assumes a dedicated virtual disk, not a disk containing another operating system.

## Configure networking and mail

1. Set hostname to `suse42`; the domain name was left empty.
2. Choose **TCP/IP in loopback mode only**. This configures local communication without setting up an external network connection.
3. Enable **inetd** at boot. Its services can be reviewed before any network interface is connected.
4. On the Sendmail configuration screen select **Do not install `/etc/sendmail.cf`**. This leaves mail setup for later; it does not by itself prove that the sendmail startup script is disabled.
5. Let SuSEconfig apply the settings.

## Reboot and complete first-login setup

1. When installation is complete, eject the installer CD and floppy from the virtual drives. Continue to the shell and run `reboot`.
2. LILO displays `boot:` and automatically starts the default entry after its delay. The installed system reached the login prompt and displayed Linux kernel `2.0.0`.
3. Log in as `root`. On the first login this installation prompted for a root password. Enter it twice when requested; characters are not displayed.
4. Screen fonts may be previewed; **Esc** or **Abort** restores the previous font. The final choice was not recorded.
5. In modem configuration select **cua0 — COM1**, creating `/dev/modem` pointing to `/dev/cua0`. This does not itself connect a virtual modem.
6. Select **C&T 82C710 or PS/2 mouse (Aux-port)** for a VirtualBox PS/2 mouse. Enable GPM, test the console mouse, and choose **Keep** if it works. The mouse test succeeded in this installation.
7. Select **GMT** or **Local time** to match the VM's hardware-clock setting. The selected value was not recorded.
8. Exit YaST to the console.

## Start and shut down

At the LILO prompt, allow the default to boot or press Tab to request available labels. Verify the running kernel with `uname -a`.

To stop the system cleanly:

```sh
shutdown -h now
```

Wait for `System halted`, then power off the VM if it remains running. To reboot, use `shutdown -r now`.

## Slow SMTP init

Open `/etc/rc.config`:  
Replace `SMTP="yes"` with `SMTP="no"`.
