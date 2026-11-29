# Virtual modem

[← back](./index.md)

## 1. Install Python

Install Python on the Windows 10 host from https://www.python.org/downloads/.
Enable **Add Python to PATH** during installation.

Verify the installation:

```bash
python --version
```

## 2. Download VirtualModem

In Git Bash, run:

```bash
cd /d/DEV/Retro-web
git clone https://github.com/starsharp06sharp/VirtualModem.git
cd VirtualModem
```

## 3. Configure VirtualModem

Edit `config.py`:

```python
import logging

log_level = logging.DEBUG

modems = [
    {
        'address': ('127.0.0.1', 9000),
        'phone': '5550100',
        'bps': 33600,
    },
    {
        'address': ('127.0.0.1', 9001),
        'phone': '5550101',
        'bps': 33600,
    },
]
```

| Machine | Phone number | TCP port |
| --- | --- | --- |
| WinNT4 Server | 5550100 | 9000 |
| Win95A | 5550101 | 9001 |

- `address`: TCP endpoint on the Windows 10 host.
- `phone`: virtual telephone number.
- `bps`: configured modem connection speed in bits per second.

The TCP endpoints are independent of the guest operating systems' IP addresses and network adapters.

## 4. Start VirtualModem

```bash
python main.py
```

Keep the process running while using the virtual modems.

VirtualModem may produce no console output. To verify that it is running, open another Git Bash window:

```bash
netstat -ano | grep -E ':(9000|9001)'
```

Both TCP ports should have the `LISTENING` status.

To monitor modem traffic and troubleshoot problems:

```bash
tail -f log/network.log
```

## 5. Configure VirtualBox Serial Ports

Power off each virtual machine and open **Settings → Serial Ports → Port 1**.

| Setting | WinNT4 Server | Win95A |
| --- | --- | --- |
| Enable Serial Port | Enabled | Enabled |
| Port Number | COM1 | COM1 |
| IRQ | 4 | 4 |
| I/O Port | 0x3F8 | 0x3F8 |
| Port Mode | TCP | TCP |
| Connect to existing pipe/socket | Enabled | Enabled |
| Path/Address | 127.0.0.1:9000 | 127.0.0.1:9001 |

VirtualModem acts as the TCP server, while VirtualBox acts as the TCP client. Start VirtualModem before starting the virtual machines.

Each guest sees a standard COM1 serial port. TCP is used only as a transport on the host side.

## 6. Verify Connections

Start both virtual machines and run the following command on the host:

```bash
netstat -ano | grep -E ':(9000|9001)'
```

Both modem endpoints should now have `ESTABLISHED` connections in addition to their listening sockets.

This confirms that VirtualBox is connected to VirtualModem. Guest-side COM port detection and AT command testing are covered separately.

## 7. Troubleshooting

| Problem | Solution |
| --- | --- |
| VirtualModem produces no console output | Check listening sockets with `netstat`. Inspect `log/network.log`. |
| Serial port settings are disabled in VirtualBox | Power off the virtual machine before editing its hardware settings. |
| No established TCP connection | Check that VirtualModem is running, the TCP address matches `config.py`, and client mode is enabled in VirtualBox. |

## Result

Two virtual modems are connected to their respective virtual machines. No Internet provider, PPP connection, or guest TCP/IP configuration is required for direct modem communication.
