---
title: "使用 GNU ddrescue 从故障 USB 驱动器恢复文件"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "在 Linux 上恢复故障 USB 驱动器中的文件。借助映射文件继续用 GNU ddrescue 创建镜像，并验证恢复的文件。"
genre: ["数据恢复","Linux"]
tags: ["GNU ddrescue","USB 文件恢复","磁盘镜像","PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "一只 USB 闪存盘放在便携式驱动器旁，两者之间有一道蓝光。"
coverCaption: ""
---

USB 驱动器出现读取错误，但 Linux 仍显示预期容量吗？如果驱动器能保持连接，请**使用 GNU ddrescue 为整个驱动器创建镜像**。将磁盘镜像（整个设备的副本）和映射文件（记录制作镜像的进度）保存到另一块物理驱动器上。

使用映射文件继续制作镜像，然后从镜像恢复文件。如果无法承担文件丢失的后果，请停止操作并寻求专业数据恢复服务。

下面的练习使用一个 16 MiB 的镜像，其中有两个已知文件。先复制第一个 MiB，再使用同一个映射文件继续复制，最后用原始 SHA-256 校验和验证恢复的文件。

## 判断是否需要停止

如果文件没有备份，且无法承受文件丢失，**请停止操作并联系专业数据恢复服务**。连接器损坏、驱动器异常发热、Linux 显示的容量不正确或设备反复断开时，也应停止。等镜像制作停止后再拔下驱动器。避免反复插拔或尝试修复。

可以尝试第一轮镜像复制，前提是 USB 驱动器始终保持连接、显示预期容量，且你愿意承担数据丢失的风险。保持源设备处于未挂载状态。请勿格式化故障驱动器、修复其文件系统或向其写入任何内容。参阅 [GNU ddrescue 安全建议](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice)。

## 用可丢弃的镜像练习

在拥有管理员权限的 Debian 或 Ubuntu 终端中安装练习所需的工具。软件包名为 `gddrescue`，创建镜像的命令是 `ddrescue`。

```bash
sudo apt install gddrescue dosfstools mtools
```

### 创建源镜像并记录校验和

打开一个新的 shell 来做练习。创建临时目录后，所有练习命令都以普通用户身份运行，并且只操作普通文件。FAT 文件系统从镜像开头开始，因此此练习无需分区表或挂载。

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

### 先复制第一个 MiB，再继续复制

第一条命令将复制量限制为 **1 MiB**。这样就能在正常的测试数据上得到一个确定的停止点。此练习不会引入读取错误。

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

镜像应为 1,048,576 字节。映射文件记录 ddrescue 已复制的区段。继续使用**相同的输入、输出和映射文件**，并移除大小限制。ddrescue 会跳过已完成的区段，复制其余部分。参阅 [GNU ddrescue 手册](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm)。

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

如果两个镜像相同，大小应为 16,777,216 字节，且 `cmp` 不应输出任何内容。实际故障驱动器可能留有无法读取的区段。要确认镜像完整，映射状态中的 `rescued` 总量必须等于源容量，且 `non-tried`、`non-trimmed`、`non-scraped` 和 `bad-sector` 均须为零。运行结束本身不足以证明镜像完整。

### 提取并验证两个文件

从 `rescue.img` 读取文件，写入单独的 `recovered` 目录。在该目录中，按从原始文件生成的清单校验文件。

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

英文终端输出中的两行都应以 `OK` 结尾，表示校验通过。校验和不匹配或文件缺失均表示验证失败。实际恢复时，如果没有原始校验和，请在状态良好的存储设备上打开或测试恢复的文件。成功打开文件不如校验和匹配可靠。

## 在 Linux 上为故障驱动器创建镜像

### 核对源设备和目标位置

根据传输类型、型号、容量以及序列号（若能获取）识别**整个 USB 设备**。为磁盘条目（例如 `/dev/sdb`）创建镜像。使用文件管理器或 `umount` 卸载源设备上已挂载的所有分区，然后确认源设备及其分区均未显示挂载点。

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

使用**另一块物理驱动器**，确保可用空间能容纳按 USB 完整容量生成的镜像及恢复的文件。选择支持相应大小文件的文件系统。将 `/mnt/healthy` 替换为目标位置的实际挂载点。根据 `lsblk` 的设备树核对 `findmnt` 显示的挂载源。

例如，如果 `findmnt` 显示 `/dev/sdc1`，请检查 `lsblk` 是否将它列在 `/dev/sdc` 下，并确认故障 USB 驱动器是另一个设备，例如 `/dev/sdb`。如果目标位置没有挂载，或无法确认目标位置位于另一块物理驱动器上，请停止操作。

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

将 `source` 设为 `/dev/disk/by-id/` 下经核实的整盘链接，链接不能有分区后缀。将 `recovery` 设在状态良好的驱动器上。为每个 USB 设备创建一个新目录。如果目录创建失败，或不能确定源链接是否正确，请停下来核对路径。

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### 运行第一轮复制

确认提示之前先核对参数顺序。第一个是源设备，第二个是镜像文件，第三个是映射文件。`--no-scrape` 会跳过细读阶段，让 ddrescue 在第一轮中少花时间处理难读区段。

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

需要停止时，按 **Ctrl+C**，让 ddrescue 保存映射文件并退出。继续之前，再次确认设备身份和挂载状态。用同一个镜像和同一个映射文件重新运行原命令。在恢复期间和完成后，将这两个文件保存在一起。参阅 [GNU ddrescue 选项](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue)。

### 从镜像恢复文件

如果文件恢复工具能读取镜像里的文件系统，请尝试保留文件名和文件夹结构来复制文件。使用以只读方式打开镜像的工具。如果打算修复文件系统，请在镜像副本上操作。

如果工具无法读取文件系统，请尝试用 **PhotoRec** 处理镜像。在 Debian 或 Ubuntu 上安装 `testdisk` 软件包即可获得 `photorec` 命令。PhotoRec 按文件特征扫描，通常无法保留原始文件名和目录结构。

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

选中镜像中的相应分区，再选择 **Search** （搜索）。对于 FAT、exFAT 或 NTFS，请选择 **Other** （其他）。如果文件系统损坏，且 PhotoRec 提供 **Whole** （整个分区）选项，请用它扫描选定的整个分区。

选择状态良好的驱动器上的 `photorec-output`。PhotoRec 会将恢复的文件写入 `recup_dir.*` 文件夹。选择界面的操作步骤见 [PhotoRec 分步指南](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step)。

### 判断是否重试无法读取的区段

再次读取 USB 驱动器之前，先检查已恢复的文件。如果仍缺少重要文件，而且驱动器状态稳定，请确认源设备身份和挂载状态，然后尝试一轮重试。这条命令也允许细读。重试次数并不限制耗时。

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

如果驱动器开始断开连接、发热或读取情况恶化，请停止。如果 ddrescue 恢复了更多数据，请在新的输出目录重新提取，以保留先前恢复的文件。如果尚未恢复的文件足够重要，请寻求专业数据恢复服务。

## 保存经过验证的恢复结果

将已验证的恢复文件复制到另一个状态良好的存储位置。在确认所需文件之前，将镜像和映射文件保存在一起。其他平台和恢复场景可参阅[数据恢复工具汇总](/articles/best-data-recovery-tools-recover-lost-files/)。
