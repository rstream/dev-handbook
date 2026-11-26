# ping

[← back](../../index.md)

`ping` sends ICMP Echo Requests to an IP address or hostname and reports replies and round-trip times. Run it from Command Prompt or PowerShell; administrator rights are not required.

## Basic usage

```bat
ping 192.168.56.1
ping example.com
```

Windows sends four requests by default. A hostname is resolved to an IP address before testing connectivity.

## Common options

| Command | Purpose |
| --- | --- |
| `ping -n 10 192.168.56.1` | Send ten requests. |
| `ping -t 192.168.56.1` | Keep sending requests; press `Ctrl+C` to stop. |
| `ping -w 1000 192.168.56.1` | Wait up to 1,000 milliseconds for each reply. |
| `ping -4 example.com` | Use IPv4. |
| `ping -6 example.com` | Use IPv6. |

## Read the results

- `time` shows the round-trip time; the summary reports packet loss and minimum, maximum, and average times.
- `Request timed out` means no reply arrived within the timeout. A firewall may block ICMP even when the host is running.
- `Destination host unreachable` indicates that the local machine or a router could not reach the destination.

A reply confirms ICMP connectivity, not that a website or a particular TCP/UDP service is available.

For the VirtualBox example, see [netsh: allow incoming ping](../netsh/allow-incoming-ping.md).

Reference: [Microsoft Learn — ping](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping).
