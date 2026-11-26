# ipconfig

[← back](../../index.md)

`ipconfig` displays Windows network adapter configuration. Run it from Command Prompt or PowerShell; viewing configuration does not require administrator rights.

## View configuration

```bat
ipconfig
ipconfig /all
```

The basic command shows IP addresses, subnet masks, and default gateways. `/all` adds details such as MAC addresses, DHCP status, and DNS servers.

| Field | Meaning |
| --- | --- |
| IPv4 Address | The adapter's IPv4 address. |
| Subnet Mask | Defines the local subnet together with the IP address. |
| Default Gateway | Router used to reach other networks. |
| DHCP Enabled | Whether the adapter obtains its configuration automatically. |
| DNS Servers | Servers used to resolve domain names. |

For the VirtualBox example, find the Host-only adapter and check that its IPv4 address is `192.168.56.1` with mask `255.255.255.0`. An isolated Host-only adapter normally does not need a default gateway.

## DNS cache

```bat
ipconfig /displaydns
```

Displays the local DNS resolver cache. To clear it, open a console **as administrator** and run:

```bat
ipconfig /flushdns
```

## Renew a DHCP lease

In an administrator console, replace `Ethernet` with the adapter name shown by `ipconfig`:

```bat
ipconfig /renew "Ethernet"
```

This requests renewed DHCP configuration for that adapter; it does not change a static IP configuration.

Reference: [Microsoft Learn — ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig).
