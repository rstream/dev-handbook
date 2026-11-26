# Allow incoming ping from a VirtualBox network

[← back](index.md)

Example: a Windows host and a guest OS are connected to an isolated VirtualBox **Host-only** network, `192.168.56.0/24`. The host's virtual adapter has the IP address `192.168.56.1`; the guest uses an address such as `192.168.56.101`.

The goal is to let the guest ping the host. Create the rule **on the Windows host**, which receives the requests. VirtualBox **Internal Network** mode does not include the host; this example assumes Host-only mode.

## Add the rule

Open PowerShell or Command Prompt **as administrator** and run:

```bat
netsh advfirewall firewall add rule name="Retro Network Ping" dir=in action=allow protocol=icmpv4:8,any localip=192.168.56.1 remoteip=192.168.56.0/24
```

| Command part | Meaning |
| --- | --- |
| `netsh advfirewall firewall` | Manage Windows Firewall rules. |
| `add rule` | Create a rule. |
| `name="Retro Network Ping"` | Rule name used to find or delete it. |
| `dir=in` | Apply to incoming traffic. |
| `action=allow` | Allow traffic that matches the rule. |
| `protocol=icmpv4:8,any` | ICMP for IPv4: type `8` is Echo Request (a ping request), and `any` matches any ICMP code for that type. This is not a port number. |
| `localip=192.168.56.1` | Local destination address on the Windows host. |
| `remoteip=192.168.56.0/24` | Allowed source subnet; `/24` corresponds to the subnet mask `255.255.255.0`. |

The rule allows incoming IPv4 Echo Requests from the specified subnet to `192.168.56.1`. It does not open TCP/UDP ports or allow other ICMP types. Since `profile` is omitted, the rule applies to all firewall profiles while retaining the IP address restrictions.

ICMP rule syntax: [Microsoft Learn — netsh advfirewall firewall](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/netsh-advfirewall-firewall-control-firewall-behavior).

## Verify

Run this command in the guest OS:

```bat
ping 192.168.56.1
```

If there are no replies, check the IP addresses and make sure both machines are connected to the same Host-only network. An explicit firewall block rule can take precedence over an allow rule.

## Delete the rule

On the Windows host, run this command in a console opened **as administrator**:

```bat
netsh advfirewall firewall delete rule name="Retro Network Ping"
```

The command deletes all rules with this name, so use a distinct name for this scenario. Deleting the rule removes this permission only: if another rule allows incoming ping, it will still work.

Reference: [Microsoft Learn — manage Windows Firewall with the command line](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/configure-with-command-line).
