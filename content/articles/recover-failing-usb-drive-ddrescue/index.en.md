---
title: "Recover Files from a Failing USB Drive with GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Recover files from a failing USB drive on Linux. Resume a GNU ddrescue image with a mapfile and verify recovered files."
genre: ["Data Recovery", "Linux"]
tags: ["GNU ddrescue", "USB file recovery", "disk imaging", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "A USB flash drive beside a portable drive, with a streak of blue light between them."
coverCaption: ""
---

Does your USB drive return read errors while Linux still shows the expected capacity? If the drive stays connected, **image the whole drive with GNU ddrescue**. Save the disk image (a whole-device copy) and its mapfile (a record of imaging progress) to a different physical drive.

Resume with the mapfile and recover files from the image. If losing the files would be unacceptable, stop and seek professional recovery.

The exercise below uses a 16 MiB image with two known files. You will copy the first MiB, resume with the same mapfile, and check the recovered files against their original SHA-256 checksums.

## Decide whether to stop

**Stop and contact a professional recovery service** if the files have no backup and losing them would be unacceptable. Do the same if the connector is damaged, the drive gets unusually hot, Linux reports the wrong capacity, or the device repeatedly disconnects. Disconnect the drive after imaging has stopped. Avoid repeated reconnects and repair attempts.

Try a first imaging pass if the USB drive stays connected, reports the expected capacity, and you accept the risk of losing data. Keep the source unmounted. Do not format, run filesystem repair, or save anything to the failing drive. See the [GNU ddrescue safety guidance](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Practice on a disposable image

Use a Debian or Ubuntu terminal with administrator access to install the lab tools. The package is called `gddrescue`, and the imaging command is `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Create the source and record checksums

Use a new shell for the exercise. After creating the temporary directory, all lab commands run as your regular user and use ordinary files. The FAT filesystem starts at the beginning of the image, so the lab needs no partition table or mount.

```bash
lab=$(mktemp -d) && cd "$lab" || exit 1
mkdir originals recovered
printf '123,456\n' > originals/REPORT.TXT
head -c 2097152 /dev/zero | LC_ALL=C tr '\000' 'A' > originals/SAMPLE.BIN
(cd originals && sha256sum REPORT.TXT SAMPLE.BIN) > SHA256SUMS

truncate -s 16M source.img
mkfs.fat source.img
mcopy -i source.img originals/REPORT.TXT originals/SAMPLE.BIN ::
```

### Copy the first MiB and resume

The first command limits the copy to **1 MiB**. This creates a predictable stopping point on healthy test data. The exercise introduces no read errors.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

The image should be 1,048,576 bytes. The mapfile records which ranges ddrescue copied. Keep the **same input, output and mapfile**, and remove the size limit. Ddrescue skips the finished ranges and copies the rest. See the [GNU ddrescue manual](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Expect 16,777,216 bytes and no output from `cmp` when the images match. A real drive might leave unreadable ranges. For a complete image, the map’s `rescued` total must match the source size, and `non-tried`, `non-trimmed`, `non-scraped`, and `bad-sector` must all be zero. A finished run alone gives no such assurance.

### Extract and verify both files

Read from `rescue.img` and write the files to the separate `recovered` directory. Run the checksum check there against the manifest from the originals.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

Both lines should end in `OK`. A mismatch or a missing file means verification failed. On a real recovery without prior checksums, open or test the recovered files on healthy storage. A successful open gives you less assurance than a checksum match.

## Image the failing drive on Linux

### Verify the source and destination

Identify the **whole USB device** by transport, model, serial where available, and size. Use the disk entry, such as `/dev/sdb`, for imaging. Unmount every mounted partition on the source using your file manager or `umount`, then confirm the source and its partitions show no mount points.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Use a **different physical drive** with space for the full USB capacity plus the recovered files. Choose a filesystem large enough for the image. Replace `/mnt/healthy` with the actual destination mount point. Match the `findmnt` source to the device tree from `lsblk`.

For example, if `findmnt` reports `/dev/sdc1`, check that `lsblk` lists the partition under `/dev/sdc` and that the failing USB drive is a different device, such as `/dev/sdb`. Stop if the mount is missing or you cannot confirm the destination is on a separate physical drive.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Set `source` to the verified whole-device link under `/dev/disk/by-id/`, without a partition suffix. Set `recovery` on the healthy drive. Create a fresh directory for each USB device. If directory creation fails or the source link is uncertain, stop and check the paths.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Make the first pass

Check the argument order before confirming the prompt. The source comes first, the image file second, and the mapfile third. `--no-scrape` skips the scraping phase so ddrescue spends less effort on difficult areas during the first run.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

If you need to stop, press **Ctrl+C** and let ddrescue save the mapfile and exit. Before resuming, confirm the device identity and mount state again. Rerun the same command with the same image and mapfile. Keep the pair together during and after recovery. See the [GNU ddrescue options](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Recover from the image

If your file recovery tool reads the filesystem on the image, try copying the files with their names and folders intact. Use a tool that opens the image read-only. Work from a copy of the image if you plan to try filesystem repair.

If the filesystem is unreadable, try **PhotoRec** on the image. On Debian or Ubuntu, install the `testdisk` package to get the `photorec` command. PhotoRec scans for file signatures and generally loses the original names and directory structure.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Select the relevant partition in the image and choose **Search**. Choose **Other** for FAT, exFAT, or NTFS. If PhotoRec offers **Whole** for a damaged filesystem, use it to scan the entire selected partition.

Select `photorec-output` on the healthy drive. PhotoRec places recovered files in `recup_dir.*` folders. Follow the [PhotoRec step-by-step guide](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) for the selection screens.

### Decide whether to retry unreadable areas

Check your recovered files before reading the USB again. If essential files are still missing and the drive is stable, confirm the source identity and mount state before trying one retry pass. This command also allows scraping. The retry count does not cap the time.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Stop if the drive starts disconnecting, heats up, or shows worsening read behavior. If ddrescue recovers more data, repeat extraction into a fresh output directory so you keep the earlier files. Seek professional recovery if the remaining files justify it.

## Keep the verified recovery

Copy the recovered files you verified to another healthy location. Keep the image and mapfile together until you have checked the files you needed. For other platforms and recovery scenarios, see the [data recovery tools roundup](/articles/best-data-recovery-tools-recover-lost-files/).
