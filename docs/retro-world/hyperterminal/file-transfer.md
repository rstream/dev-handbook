# HyperTerminal file transfer

[← HyperTerminal guide](./index.md)

## Before transferring

Complete [Connection and text exchange](./connection.md): both modems must have reported `CONNECT`, and text must reach the other terminal. Keep the call active in **data mode**. XMODEM is a file-transfer protocol used over that connection, not a modem command mode.

Choose a small test file, record its original size in bytes, and create a destination folder on the receiving machine. Use a different filename for the received copy so that the original remains available for comparison.

## Transfer using XMODEM

The example sends from Win95A to NT4. The sender and receiver roles can be reversed independently of which machine placed the telephone call.

1. On the **receiver**, open **Transfer → Receive File**.
2. Select the destination folder and choose **Xmodem** as the receiving protocol, then click **Receive**. Supply the destination filename when prompted: XMODEM does not transmit the filename.
3. On the **sender**, promptly open **Transfer → Send File**.
4. Browse to the source file, choose **Xmodem** as the protocol, and click **Send**. Use the same protocol on both machines; for this test choose plain Xmodem, not Xmodem-1K.
5. Wait for both transfer dialogs to finish. Do not type messages or AT commands into the connection while the transfer is running.
6. Locate the received file and compare its contents and size with the original.

Use **Send File**, rather than **Send Text File**, so that HyperTerminal performs a protocol transfer. The CR/LF options used for interactive typing are not a way to control XMODEM padding. HyperTerminal's vendor describes the transfer workflow in its [file-transfer guide](https://www.hilgraeve.com/using-as-file-transfer-software/).

## Main limitation: the original file size is unknown

**Classic XMODEM does not transmit the exact file length.** It sends data in 128-byte blocks, and the final incomplete block needs padding. The receiver cannot determine the original length from the protocol alone. `0x1A` (Ctrl+Z, the historical CP/M end-of-file character) is commonly used as padding. See [Tera Term's XMODEM notes](https://teratermproject.github.io/manual/5/en/usage/tips/xmodem.html).

In our HyperTerminal experiment, the received file grew to **128 bytes**, with **`0x1A` bytes appended** after its original contents. This was the observed padding behavior, not additional user data.

For example, a 10-byte file with this behavior becomes 128 bytes: 10 original bytes plus 118 padding bytes. For a nonempty file, the padded length is `ceil(original size / 128) × 128`.

Check the size in bytes, not the filesystem's “size on disk”. A hex viewer makes the trailing `1A` bytes visible; a text editor may hide them or treat Ctrl+Z as end-of-file.

If an exact copy is required, obtain the original length separately and trim the received copy to that length, then compare the bytes or a checksum. Do not blindly remove every trailing `0x1A`: those bytes can legitimately belong to the original file. A successful transfer does not guarantee that the saved file has its original length.

## Cancellation and troubleshooting

To stop a transfer, use **Cancel** in the transfer dialog on each machine that is still waiting. Treat any partial destination file as incomplete and use a fresh destination filename when retrying. Once both dialogs are closed, check that text exchange still works before restarting the transfer.

| Symptom | Check |
| --- | --- |
| Transfer waits or times out | Put the receiver into Receive File, then start Send File promptly; select Xmodem on both ends. |
| Protocol characters appear in the terminal instead of a transfer dialog | Confirm that the receiving side has started Receive File and that the modem call is still in data mode. |
| Repeated errors or no progress | Confirm the COM settings from [Setup](./setup.md), stop typing into the connection, and inspect [VirtualModem logs](../virtual-modem.md#7-logs). |
| Received file is larger and ends in `0x1A` | Compare with the recorded original length; this matches the padding observed in our experiment. |

When finished, keep the call for another transfer or follow the [hang-up procedure](./connection.md#3-continue-with-file-transfer-or-hang-up).
