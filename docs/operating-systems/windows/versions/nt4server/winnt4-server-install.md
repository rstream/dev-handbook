# Windows NT 4.0 Server installation (VirtualBox)

[← back](./index.md)

## 1. VirtualBox configuration

Create a virtual machine named `WinNT4 Server`.

| Setting | Value |
| --- | --- |
| OS type | Windows NT 4 |
| RAM | 64 MB |
| Processors | 2 |
| Chipset | PIIX3 |
| I/O APIC | Enabled |
| EFI | Disabled |
| Pointing device | PS/2 Mouse |
| System disk | IDE, 2 GB (suggested size) |
| Network | Host-only adapter |
| Serial port | COM1, IRQ 4, I/O 0x3F8 |

For the initial serial-link experiment, configure COM1 as follows:

- Port Mode: `Host Pipe`
- Connect to existing pipe/socket: unchecked
- Path: `\\.\pipe\retro-line`

The pipe provides a serial connection, not a Hayes modem. A modem emulator will be connected later.

### SMP troubleshooting

If NT Setup detects only one processor or does not offer `MPS Multiprocessor PC`, power off the VM and try disabling x2APIC from the Windows host:

```cmd
cd "C:\Program Files\Oracle\VirtualBox"
VBoxManage modifyvm "WinNT4 Server" --x2apic off
```

If necessary, also try disabling ACPI:

```cmd
VBoxManage modifyvm "WinNT4 Server" --acpi off
```

Keep I/O APIC enabled. Restart Setup; press F5 during initial hardware detection if manual computer selection is needed.

The installation eventually detected `MPS Multiprocessor PC` successfully. The exact setting responsible for resolving the issue was not isolated. Verify both processors in Task Manager after installation.

## 2. Install Windows NT

Boot from the installation CD and select **Windows NT 4.0 Server**, not Enterprise or Terminal Server Edition.

Accept the following hardware settings in text-mode Setup:

| Setting | Value |
| --- | --- |
| Computer | MPS Multiprocessor PC |
| Display | Auto Detect |
| Keyboard | XT, AT, or Enhanced Keyboard (83–104 keys) |
| Keyboard layout | US |
| Pointing device | Microsoft Mouse Port Mouse |

Create and format the system partition as NTFS. A separate data partition can be prepared after installation.

In graphical Setup, use the following settings:

| Setting | Value |
| --- | --- |
| Computer name | `NT4S` |
| Server type | Primary Domain Controller (PDC) |
| Domain | `RETRO` |
| Licensing mode | Per Server |
| Concurrent connections | According to available CALs (e.g. 5) |

A PDC is not required for basic TCP/IP or dial-up experiments, but it allows later domain administration exercises. NT4 does not provide a supported in-place conversion from a stand-alone server to a domain controller.

## 3. Network configuration

Select both network participation options:

- Wired to the network
- Remote access to the network

Enable TCP/IP only. Leave NWLink IPX/SPX and NetBEUI disabled for now; they can be added later through Control Panel → Network.

Keep the default network services:

- Microsoft Internet Information Server
- Remote Access Service (RAS)
- RPC Configuration
- NetBIOS Interface
- Workstation
- Server

Use a network adapter supported by NT4 and matching the VirtualBox adapter type.

### Ethernet addressing (planned)

| Setting | Value |
| --- | --- |
| IP address | `192.168.56.10` |
| Subnet mask | `255.255.255.0` |
| Default gateway | Leave blank |
| DNS / WINS | Leave blank until configured |

Use a static address for the server. Keep the VM on the isolated host-only network, without bridged networking or direct Internet exposure.

## 4. Remote Access Service (RAS)

When Setup reports that no RAS-capable devices are available, select **Yes** to open the modem installer.

Install the modem manually rather than using automatic detection:

| Setting | Value |
| --- | --- |
| Modem | Standard 28800 bps Modem |
| Port | COM1 |
| Country | United States of America |
| Area code | 212 |
| Outside line access number | Blank |
| Dialing | Tone dialing |

Add the modem to RAS and configure it for **Receive calls only**.

In RAS Server TCP/IP Configuration, select:

| Setting | Value |
| --- | --- |
| Remote client access | Entire network |
| Address allocation | Use static address pool |
| Begin | `192.168.56.20` |
| End | `192.168.56.39` |
| Excluded ranges | None |
| Allow clients to request a predetermined IP address | Disabled |

Ensure the RAS pool does not overlap with the VirtualBox DHCP pool or manually assigned addresses.

The modem driver alone does not provide an actual modem. Host-side modem emulation, dial-in permissions, PPP negotiation and client connectivity will be configured and tested in a separate exercise.

## 5. Internet Information Server (IIS)

Enable IIS during Windows Setup. Although the network service list identifies IIS 2.0, the installer on the CD used in this lab displays **IIS 3.0**.

Install all six components:

- Internet Service Manager
- World Wide Web Service
- WWW Service Samples
- Internet Service Manager (HTML)
- Gopher Service
- FTP Service

Keep the default installation directory and publishing directories:

```text
C:\WINDOWS\System32\inetsrv
C:\InetPub\wwwroot
C:\InetPub\ftproot
C:\InetPub\gophroot
```

After Windows installation, prepare the data volume using Disk Administrator, format it as NTFS, and assign drive letter D: (reassign the CD-ROM letter if necessary). Move publishing content to `D:\InetPub`, update the IIS directory mappings and permissions, and verify each service. Do not move the IIS system binaries.

## 6. Service packs and Guest Additions

1. Complete the base installation and take a snapshot.
2. Install **Windows NT 4.0 Service Pack 6a (SP6a)** directly.
3. Reboot and verify the installed service pack with `winver`.
4. Install VirtualBox Guest Additions and reboot.

SP6a is cumulative: SP1–SP5 and SP6 are not prerequisites. Earlier service packs were investigated but are not part of the final installation procedure.

### Security Rollup — omitted

Do not install the SP6a Security Rollup Package in the baseline configuration. During testing, the first reboot after installing it produced:

```text
STOP: 0x0000000A
IRQL_NOT_LESS_OR_EQUAL
ntoskrnl.exe
```

A subsequent reboot succeeded, but the lab returned to SP6a without the rollup. The root cause was not established; this is a lab-specific stability decision, not a general recommendation for production systems.

### Historical installation notes (optional)

- SP1 and SP2 are self-extracting packages on the CD. Extract them into a writable directory and run `UPDATE.EXE` from there.
- When an export-grade 40-bit `SCHANNEL.DLL` would replace a domestic-grade 128-bit version, skip that file if preserving the existing encryption capability. This also skips the fixes in the replacement file.
- During the SP2 experiment, select `No` when prompted to overwrite newer existing files, including `FSCFG.DLL`. Other affected filenames were not recorded.
- These observations are not mandatory installation steps for the SP6a baseline.

SP6a is a deliberate departure from the 1996–1997 timeline because Guest Additions require a later service pack. Successful Guest Additions installation has not yet been confirmed.

## 7. Post-installation checklist

- [ ] Confirm SP6a with `winver`.
- [ ] Confirm two processors in Task Manager → Performance.
- [ ] Check the System event log using Event Viewer.
- [ ] Verify the Ethernet address using `ipconfig /all`.
- [ ] Test connectivity to the host (`192.168.56.1`) and NT4 Workstation.
- [ ] Verify IIS version and test HTTP, FTP and Gopher.
- [ ] Verify display settings after installing Guest Additions.
- [ ] Confirm stable operation across several reboots.
- [ ] Create a snapshot: `NT4 Server - SP6a - Base Installation`.

The network settings above are the intended lab configuration; not every value or service has been independently verified after installation.

## 8. Next steps

- Connect the virtual modem emulator and configure Windows 95 as a dial-up client.
- Test AT commands, incoming calls, RAS authentication and PPP.
- Install DHCP, DNS and WINS separately as part of the networking exercises.
- Install SUSE Linux 4.2 and introduce Unix-based network services.
- Join NT4 Workstation to the RETRO domain when studying domain administration.

After adding system components from the original CD, check whether SP6a needs to be reapplied to restore updated system files.

> Keep this legacy system isolated. SP6a and its contemporary network services are not secure by modern standards.
