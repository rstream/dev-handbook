# Upgrading openSUSE version

[← back](index.md)

Migrate an existing system without reinstalling it using the official `opensuse-migration-tool`. Tested upgrade Leap 15.6 to 16.1.

## 1. Preparation

Check partitions, free disk space, and repositories:

```bash
lsblk -f
df -h /
zypper lr -u
```

- Back up the entire system disk (including the EFI partition) to an external drive, using bootable Acronis True Image or Clonezilla media, for example. Verify the backup image.
- Preferably, have at least 15–20 GB of free space on `/`.
- Leap 16 requires a CPU supporting x86-64-v2.

Update the current system:

```bash
sudo zypper refresh
sudo zypper update
sudo reboot
```

## 2. Install the migration tool

```bash
sudo zypper install opensuse-migration-tool
```

Perform a dry run (without applying changes):

```bash
sudo opensuse-migration-tool --dry-run
```

Select Leap 16.1 if available. If the tool only offers 16.0, migrate to 16.0 first, then repeat the procedure for 16.1.

## 3. Migration

Switch to a text console (`Ctrl+Alt+F3`), log in, and run:

```bash
sudo opensuse-migration-tool
```

Select the target release and review the proposed changes, including how third-party repositories (Packman, etc.) will be handled.

### Migration options

Recommended settings for a developer workstation:

- [ ] **Switch to SELinux (new default)** — avoid changing the security framework during the upgrade.
- [x] **Keep AppArmor** — retain the existing security framework.
- [x] **Allow 32-bit binary execution (Steam)** — enable execution of 32-bit x86 applications (Steam, Wine, legacy software). Install additional libraries separately if needed. Leave this option disabled if compatibility is not required.
- [x] **Switch to PipeWire (new default)** — replace PulseAudio with the modern multimedia framework.

The first two options are mutually exclusive. Do not interrupt the package installation process.

After the migration completes successfully:

```bash
sudo reboot
```

## 4. Post-upgrade checks

```bash
cat /etc/os-release
zypper lr -u
sudo zypper refresh
sudo zypper update
```

Check that KDE, audio, networking, and your everyday applications work correctly. Ensure that third-party repositories match the new Leap release; do not re-enable old 15.6 repositories.

## Documentation

- [openSUSE System upgrade](https://en.opensuse.org/SDB:System_upgrade)
- [openSUSE Migration Tool](https://github.com/openSUSE/opensuse-migration-tool)
- [Leap 16.1 Release Notes](https://doc.opensuse.org/release-notes/x86_64/openSUSE/Leap/16.1/html/release-notes-leap-161/index.html)
