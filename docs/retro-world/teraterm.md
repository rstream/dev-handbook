# TeraTerm

[← back](index.md)

TeraTerm is a terminal emulator for serial and Telnet connections. [Download TeraTerm Pro 2.3](https://zx.net.nz/mirror/hp.vector.co.jp/authors/VA002416/ttermp23.zip).

In this Windows 95 setup, TeraTerm receives data reliably without loss. HyperTerminal currently fails to receive data for an unknown reason, so TeraTerm is a working alternative.

## Serial port

1. Open **File → New connection...**, select **Serial**, and choose the port (for example, **COM1**).
2. Open **Setup → Serial port...** to select the **Port** and configure **Baud rate**, **Data**, **Parity**, **Stop**, and **Flow control**. Match these settings to the connected modem or serial device.

Close HyperTerminal before opening the same COM port in TeraTerm.

## File download

### Download directory

To set up directory for file download (xmodem/ymodem/zmodem) - from other terminal app of BBS:  
`File` > `Change Directory...`

### BBS file download

After you started file download in your BBS, you need to initiate the download process via Teraterm:  
`File` > `Transfer` > `ZMODEM` > `Receive`

After download is completed the popup window with 100% progress may be visible for a minute, you just have to wait.

## Terminal settings

### Local echo

Open **Setup → Terminal...**, enable **Local echo**, and click **OK**. Typed characters will appear locally.

### New line after incoming messages

Open **Setup → Terminal...**, set **Receive** to `CR+LF`.

## Save settings

Choose **Setup → Save setup...** and save to **TERATERM.INI** in the TeraTerm directory to keep the configuration for future starts. Repeat this after changing settings; changes are not saved automatically. To load a separately saved configuration, use **Setup → Restore setup...**.

Menu references: [terminal setup and local echo](https://docs.silabs.com/rs9116-wiseconnect/2.15.0/wifibt-wc-getting-started-with-pc/tera-term-setup), [saving setup](https://teratermproject.github.io/manual/4/en/menu/setup-save.html). These references describe later versions; this guide targets Pro 2.3 on Windows 95.
