# ftp — Windows client basics

[← back](../../index.md)

This guide covers the built-in `ftp.exe` client in Windows. The examples assume that NT is a VirtualBox guest and an FTP server is already running on the host at `192.168.56.1` in a Host-only network.

**Local** means the NT machine running the client. **Remote** means the FTP server. FTP transfers files and credentials without encryption; use this setup within your isolated lab network.

## Connect

Open Command Prompt on the NT machine. Create a download directory if it does not exist, then connect:

```bat
mkdir C:\Downloads
cd C:\Downloads
ftp 192.168.56.1
```

Enter the username and password configured on the FTP server when prompted. Password characters are not displayed.

For **anonymous access**, enter `anonymous` at the username prompt:

```text
anonymous
```

The server must allow anonymous login.

The server may log you in immediately, without asking for a password. If you see a successful login message and the `ftp>` prompt, you are connected; do not enter a password as a command.

**Only if a password is requested**, follow the server's instructions. Conventionally, an email address such as `guest@example.com` is used, not your email account password. Some servers also accept an empty password (press `Enter`).

After connecting, enter the commands below at the `ftp>` prompt, without typing the prompt itself.

Alternatively, start `ftp` without an address, then connect from inside the client:

```text
open 192.168.56.1
```

FTP uses port 21 by default. For a server on another port, specify it separately, for example `open 192.168.56.1 2121`. To retry login, enter `user your_username` and supply the password when asked.

## Browse remote directories

| Command | Action on the server |
| --- | --- |
| `pwd` | Show the current remote directory. |
| `dir` | List files and directories with details. |
| `ls` | List names in the current directory. |
| `cd downloads` | Enter the `downloads` directory. |
| `cd ..` | Go to the parent directory. |

Remote paths are interpreted by the FTP server. Its visible root may be a dedicated FTP directory rather than the server's filesystem root.

## Choose the local directory

```text
lcd
lcd C:\Downloads
```

`lcd` alone displays the current local directory; with a path it changes that directory. Downloads are saved there unless a different local path is supplied. The directory must already exist.

To list local files without disconnecting:

```text
! dir
```

`!` runs a command on the local machine. Unlike `! dir`, plain `dir` lists the server's files. There is no `lcdpwd` command: use `lcd` for the local path and `pwd` for the remote path.

Reference: [Microsoft Learn — ftp lcd](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ftp-lcd).

## Choose a transfer mode

The mode remains selected for subsequent transfers until you change it.

| Command | Use |
| --- | --- |
| `ascii` | Plain text when line-ending conversion between systems is wanted. This is the client's default mode. |
| `binary` | Exact byte-for-byte transfer: programs, archives, images, disk images, and any file that must remain unchanged. |

Use `binary` for `.exe`, `.zip`, `.dll`, `.iso`, and similar files. ASCII mode can corrupt them. Binary mode also works for text files and is the right choice when their original bytes or encoding must be preserved. ASCII mode is not a general character-encoding converter.

Reference: [Microsoft Learn — ftp ascii](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ftp-ascii).

## Download files

### Plain text with line-ending conversion

```text
ascii
get file.txt
```

Downloads `file.txt` from the current remote directory to the current local directory.

### Binary files or an exact copy

```text
binary
get tools.zip
```

To save under a different local name, provide it as the second argument:

```text
get tools.zip tools-backup.zip
```

An existing local file with the destination name can be overwritten. Use a different name when keeping an earlier copy.

### Multiple files

```text
binary
mget *.zip
```

By default, the client asks for confirmation for each file. Enter `y` to download or `n` to skip. `prompt` toggles these confirmations off or on; use `status` to check the current setting. `mget` handles matching files, not recursive directory downloads.

Reference: [Microsoft Learn — ftp get](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ftp-get).

## Upload files

Uploads require write permission on the server. Set the local source directory with `lcd` and the remote destination with `cd` first.

```text
binary
put tools.zip
```

`put` copies a local file to the current remote directory. An optional second argument sets the remote name:

```text
put tools.zip tools-backup.zip
```

Use `mput *.zip` for multiple files. The same transfer modes and confirmation setting apply to uploads. Uploading to an existing remote filename may replace that file, depending on server permissions.

## End the session

```text
bye
```

`bye` disconnects and exits to Command Prompt. `quit` does the same.

To disconnect but keep the FTP client open:

```text
close
```

You can then use `open` to connect again.

## Help and status

| Command | Purpose |
| --- | --- |
| `help` or `?` | List available client commands. |
| `help get` | Show help for a command. |
| `status` | Display current connection and client settings. |
| `hash` | Toggle progress marks during transfers. |

These commands are entered inside `ftp`, not directly in Command Prompt. The installed client's `help` is the reference for the commands available on your NT system. Microsoft's [FTP command reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ftp) documents later Windows versions and provides additional command details.

## Example: download an archive from the host

Start from Command Prompt:

```bat
ftp 192.168.56.1
```

Log in, then run the following inside the client. This example assumes that `C:\Downloads` already exists locally and `downloads/tools.zip` exists on the server:

```text
lcd C:\Downloads
pwd
dir
cd downloads
binary
get tools.zip
bye
```

The downloaded archive is now at `C:\Downloads\tools.zip` on the NT guest.

## Common problems

| Symptom | What to check |
| --- | --- |
| Connection refused or timed out | Server address, FTP service, listening port, and firewall rules. |
| `530` login error | Username, password, and whether the account is allowed to use FTP. |
| `550` file unavailable | Filename, current remote directory, and access permissions. |
| Login works, but `dir` or `get` hangs | FTP data connections and firewall configuration. |
| Downloaded archive or program is damaged | Select `binary` and download the file again. |

The Windows command-line client uses active FTP: the server connects back to the client for directory listings and file transfers. Allowing only the control connection to server port 21 may therefore be insufficient. The client does not support passive mode; sending `quote PASV` does not switch its transfer behavior. See [Microsoft's FTP firewall guidance](https://learn.microsoft.com/iis/publish/using-the-ftp-service/configuring-ftp-firewall-settings-in-iis-7).
