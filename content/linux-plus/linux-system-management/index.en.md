---
title: "Linux+ XK0-006 System Management and NetworkManager Package Evidence"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Practice Linux system management for XK0-006. Interpret nmconnect for XK0-006. Match NetworkManager commands to their packages, saved profiles, and active connections."
genre: ["CompTIA Linux+ Course", "Linux System Administration", "System Management", "Storage Management", "Linux Networking", "Process Management", "systemd", "Package Management", "Linux Certification", "DevOps"]
tags: ["CompTIA Linux+", "XK0-006", "system management", "LVM", "systemd", "file management", "storage", "partitions", "networking", "processes", "cron", "package management", "dnf", "apt", "GRUB2", "kernel modules", "user management", "fstab"]
cover: "/img/cover/comptia-linux-system-management-illustration.webp"
coverAlt: "A laptop displaying a Linux terminal interface with various commands and colorful outputs. Surrounding elements include files, storage devices, and network representations, all on a dark background."
coverCaption: "Master Linux System Management for the XK0-006 Exam"
---

[Click Here to Return To the CompTIA Linux+ Course Page](/linux-plus-start/)

**System Management** is **23%** of the **CompTIA Linux+ XK0-006** exam. This lesson covers files, storage, networking, and boot tasks. Some process, service, software, and user examples also appear here as background. Practice those against the separate [Services and User Management](/linux-plus/services-user-management/) domain before checking them off the exam objectives.

## Choose a Linux image (1.1)

A **bootloader** reads configuration and passes parameters to the kernel. Early userspace in an **initrd** or **initramfs** loads drivers and finds the root filesystem. A **PXE** client starts from network resources, so a failed network boot might precede any local disk access.

Match the **image architecture** to the processor. A vendor package for **x86_64** or **AMD64** targets 64-bit x86. AArch64 and RISC-V require their own builds unless you provide emulation. Check the package family next. An RPM package and a Debian package for the same processor use different metadata and tools.

| Filesystem Hierarchy Standard location | What belongs there |
|---|---|
| **`/`**, **`/boot`** | Root of the tree and boot files, respectively |
| **`/bin`**, **`/sbin`**, **`/lib`** | Essential programs, administration tools and libraries, often linked into `/usr` |
| **`/usr`**, **`/etc`** | Installed software and host configuration, respectively |
| **`/home`**, **`/tmp`**, **`/var`** | User directories, temporary files and changing data such as logs |
| **`/dev`**, **`/proc`** | Device nodes and a virtual view of kernel and process state |

For a graphical session, the **display manager** handles sign-in. Under X, the **X server** handles display and input while a window manager arranges windows. A **Wayland compositor** combines display and window management.

**Redistribution check.** You plan to ship a modified utility in an appliance. Free software and open source licenses grant rights to inspect, modify and share code. Copyleft licenses impose conditions on redistribution, such as providing corresponding source. A proprietary license might prohibit redistribution entirely. *Check the exact license before shipping, even for a free download.*

## File and Directory Management

The shell is where you spend most of your time. Learn these commands until they are muscle memory.

**ls** lists directory contents. The flags matter on the exam:

```bash
ls -l       # long format: permissions, owner, size, date
ls -lh      # human-readable sizes (K, M, G)
ls -la      # include hidden dotfiles
ls -lt      # sort by modification time, newest first
ls -lR      # recurse into subdirectories
```

**cp**, **mv**, and **rm** copy, move, and remove. The `-r` flag works on directories, and `-i` prompts before overwriting:

```bash
cp -r /etc/skel /home/newuser    # copy a directory tree
mv report.txt /srv/reports/      # move (or rename)
rm -rf /tmp/build                # remove recursively, no prompt
```

*The command `rm -rf /` deletes everything, so check your path twice before you run a recursive delete as root.*

**find** searches the live filesystem by name, size, owner, type, or time. It is the most flexible search tool you have:

```bash
find /var/log -name "*.log" -mtime +7      # logs older than 7 days
find /home -user alice -type f             # files owned by alice
find / -size +100M 2>/dev/null             # files larger than 100 MB
find /etc -name "*.conf" -exec grep -l ssh {} \;   # run a command on each hit
```

**locate** searches a prebuilt index instead of walking the disk, so it returns results fast. The index is refreshed by **updatedb**:

```bash
sudo updatedb
locate sshd_config
```

*locate is fast but stale, since it only knows what the last updatedb run indexed.*

### Archiving with tar

**tar** bundles many files into one archive, often compressed:

```bash
tar -czf backup.tar.gz /etc            # create gzip archive
tar -xzf backup.tar.gz                 # extract
tar -tzf backup.tar.gz                 # list contents without extracting
tar -cJf backup.tar.xz /etc            # create xz archive (smaller)
```

Remember the letters: **c** create, **x** extract, **t** list, **z** gzip, **J** xz, **f** file.

### Links: hard vs symbolic

**ln** creates links. A **hard link** is a second name for the same inode and data. A **symbolic link** (symlink) is a small file that points to a path.

```bash
ln file.txt hardlink.txt        # hard link, same inode
ln -s /opt/app/bin app          # symbolic link to a path
ls -li                          # the -i flag shows inode numbers
```

| Property | Hard link | Symbolic link |
|----------|-----------|---------------|
| Points to | Inode | Path |
| Works across filesystems | No | Yes |
| Survives target rename | Yes | No (breaks) |
| Can link directories | No | Yes |

*A symlink breaks when its target path moves, while a hard link keeps working until every name for that inode is removed.*

### File globbing

The shell expands wildcards before the command runs:

- `*` matches any string, so `ls *.txt` lists every text file
- `?` matches one character, so `file?.log` matches `file1.log`
- `[a-c]` matches a range, so `report[1-3].csv` matches three files
- `{a,b}` brace expansion, so `cp file.{txt,bak}` copies to two names

## Read a shell session (1.5)

A report succeeds at your prompt but fails in a scheduled job. Compare **`USER`**, **`HOME`**, the working directory and **`PATH`** first. **`SHELL`** usually records the login shell. **`PS1`** sets the interactive prompt and **`DISPLAY`** identifies an X display.

An **absolute path** starts at `/`. Bash expands a leading unquoted `~` to your home directory. Relative paths start at the current directory (`.`), with `..` for its parent. **`cd -`** returns to the previous directory.

A Bash login shell checks **`.bash_profile`**, **`.bash_login`** and **`.profile`** in order and reads the first readable file. Interactive non-login Bash normally reads **`.bashrc`**. *Give scheduled jobs explicit paths and environment settings.*

| Input or output | Effect |
|---|---|
| **`<`**, **`<<`**, **`<<<`** | Supply standard input from a file, a here document or a Bash here string |
| **`>`**, **`>>`** | Replace or append standard output in a file |
| **`2>`** | Redirect standard error separately |
| **`\|`**, **`tee`** | Pipe standard output onward or copy the stream to a file and standard output |

**Report check.** You need the ten most frequent status codes in a plain, delimiter-separated log. Select the field with **`cut`** or **`awk`**, sort the codes, count adjacent duplicates with **`uniq -c`**, sort the counts numerically in descending order and take the first ten with **`head`**. Without the first sort, separated copies of one code produce separate counts.

- **`cat`**, **`less`** and **`more`** display files continuously or one screen at a time. **`tail`** shows the end.
- **`grep`** selects lines, **`sed`** edits a stream and **`tr`** translates characters.
- **`wc -l`** counts newline characters. **`bc`** evaluates arithmetic. **`printf`** formats output more precisely than **`echo`**.
- **`xargs`** builds argument lists from input. Use null-delimited records for arbitrary filenames.
- **`history`** lists prior commands. With Bash history expansion active, **`!!`** recalls the previous command and **`!`** starts a history reference. Review before repeating.
- **`alias`** names a shortcut. **`source`** executes a trusted file in the current shell. Use **`uname`** for kernel identification and **`vi`**, **`vim`** or **`nano`** for text edits.

## Storage, Partitions, and Filesystems

You prepare a new disk in three steps: partition it, put a filesystem on it, then mount it.

Use a disposable VM and an empty virtual disk for this exercise. First run `lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS` and record the disk size, device path, and mount state. Confirm the selected disk contains no needed data. A device name such as `/dev/sdb` is an example, not a safe default. Partitioning and `mkfs` erase data on the selected device. Stop if the disk identity is uncertain.

**Partition** the disk. Use **fdisk** for MBR and **gdisk** or **parted** for GPT:

```bash
sudo fdisk /dev/sdb     # interactive MBR partitioning
sudo gdisk /dev/sdb     # interactive GPT partitioning
sudo parted /dev/sdb print
```

**Create a filesystem** with the right **mkfs** variant:

```bash
sudo mkfs.ext4 /dev/sdb1
sudo mkfs.xfs  /dev/sdb1
```

Inspect block devices and usage:

```bash
lsblk                  # tree of disks, partitions, and mount points
blkid                  # show UUIDs and filesystem types
df -h                  # mounted filesystem usage, human readable
df -i                  # inode usage (a disk full of tiny files)
du -sh /var/log        # total size of a directory
```

*A disk that reports full while `df -h` shows free space often has run out of inodes, which `df -i` reveals.*

## Logical Volume Manager (LVM)

**LVM** adds a flexible layer between physical disks and filesystems. It lets you grow a logical volume, while online growth without downtime depends on the storage stack and filesystem. The stack is **physical volume (PV) → volume group (VG) → logical volume (LV)**.

A complete worked example that builds a volume and then grows it:

```bash
# 1. Mark two disks as physical volumes
sudo pvcreate /dev/sdb /dev/sdc

# 2. Pool them into a volume group named "data"
sudo vgcreate data /dev/sdb /dev/sdc

# 3. Carve a 50 GB logical volume named "web"
sudo lvcreate -L 50G -n web data

# 4. Put a filesystem on it and mount it
sudo mkfs.xfs /dev/data/web
sudo mkdir /srv/web
sudo mount /dev/data/web /srv/web

# 5. Later, grow the volume and the filesystem online
sudo lvextend -L +20G /dev/data/web
sudo xfs_growfs /srv/web          # XFS grows in place
# For ext4 you would run: sudo resize2fs /dev/data/web
```

Check LVM status with **pvs**, **vgs**, and **lvs**. *XFS only grows, never shrinks, so plan sizes before you commit.*

### Find the missing capacity (1.3)

A virtual disk grew by 20 GiB, but the application sees no extra space. **Compare sizes in order** before changing a layer.

| Layer | Evidence and decision |
|---|---|
| **Partition** | Compare disk and partition sizes. `growpart` needs adjacent free space. |
| **Physical volume** | `pvscan` finds volumes and `pvdisplay` reports details. `pvresize` accounts for a changed backing size. |
| **Volume group** | `vgscan` and `vgdisplay` identify groups and free extents. `vgextend` adds a physical volume. |
| **Logical volume** | `lvdisplay` shows allocation. `lvresize` supports size changes in either direction, so verify the intended increase. |
| **Filesystem** | Compare mounted capacity with the logical volume. Select the growth tool for the actual format. |

*If the logical volume already grew but the filesystem stayed small, stop allocating extents and check the filesystem step.*

**Migration** uses different operations. **`pvmove`** relocates allocated extents. **`lvchange`** and **`vgchange`** control properties such as activation. **`vgexport`** and **`vgimport`** support moving an inactive group between systems. Removal tools **`lvremove`**, **`vgremove`** and **`pvremove`** destroy storage objects or metadata. Keep them out of a growth plan.

**Filesystem choice** affects recovery. Btrfs supports copy-on-write snapshots. A tmpfs mount holds temporary data in virtual memory and loses contents on unmount. For software RAID, compare **`/proc/mdstat`** with the expected members. Reserve **`fio`** workload tests for scratch storage. Run filesystem-specific repairs such as **`xfs_repair`** only on a verified, unmounted recovery target with a backup.

### Compare storage latency and throughput (1.3)

Two fictional `fio` read reports use the same scratch workload, I/O size, queue depth, cache settings and duration. The acceptance criteria are at least 100 MiB/s and a 99th-percentile completion latency at or below 8 ms.

| Report | Read bandwidth | 99th-percentile completion latency |
|---|---:|---:|
| Before | 112 MiB/s | 6,000 μs |
| After | 144 MiB/s | 11,000 μs |

Divide the reported microseconds by 1,000 to compare with the millisecond target. The newer run meets the bandwidth target and misses the latency target by 3 ms. Hold the change and repeat the same workload while checking queue depth and background I/O. Record the reported `clat` percentile separately from total latency, which includes submission time. [fio output documentation](https://fio.readthedocs.io/en/latest/fio_doc.html#interpreting-the-output)

### Interpret an XFS recovery report (1.3)

A recovery ticket names an XFS volume. The mount inventory still lists the production filesystem as mounted, and the backup custodian has verified a separate offline copy. Leave the production mount alone. Confirm the recovery copy's device identity and mount state before requesting a no-modify assessment with `xfs_repair -n` on that unmounted copy.

If the report stops with a dirty log, mark the assessment incomplete. Preserve its output and hand the copy to the recovery owner for an approved log replay plan. A dirty log assessment gives no evidence that the filesystem is clean. [XFS repair manual](https://man7.org/linux/man-pages/man8/xfs_repair.8.html)

## Mounting and /etc/fstab

**mount** attaches a filesystem to a directory, and **umount** detaches it:

```bash
sudo mount /dev/sdb1 /mnt
sudo umount /mnt
```

Manual mounts vanish on reboot. For persistent mounts, add a line to **/etc/fstab**. Each line has six fields:

```
UUID=1234-5678   /srv/web   xfs   defaults   0   2
```

| Field | Meaning |
|-------|---------|
| 1 | Device (UUID is safest, since device names change) |
| 2 | Mount point |
| 3 | Filesystem type |
| 4 | Options (defaults, noatime, ro) |
| 5 | dump (almost always 0) |
| 6 | fsck order (0 skip, 1 root, 2 others) |

Get the UUID from **blkid**, then test before rebooting:

```bash
sudo mount -a    # mount everything in fstab; errors show now, not at boot
```

*A bad fstab entry might delay a boot, fail a mount, or drop the host into recovery. The outcome depends on the failure and options such as `nofail` and timeouts. Run `mount -a` and inspect its output before rebooting a lab host.*

**autofs** mounts filesystems on demand and unmounts them after idle time, which suits network shares.

### Check effective mount options

Compare **`/etc/fstab`** with **`/proc/mounts`** in the application’s mount namespace. **`/etc/mtab`** often links to the kernel view. A **remount** changes supported options on an existing mount.

- **`ro`** allows reads only. **`rw`** permits writes subject to permissions.
- **`nodev`** prevents device interpretation. **`nosuid`** suppresses set-ID privileges. **`noexec`** blocks direct execution from the mount.
- **`noatime`** suppresses access-time updates, while **`nodiratime`** targets directories.

**Check.** A process with write permission still receives a read-only filesystem error. Compare the active mount flags and kernel errors before changing ownership.

**Missing reports after reboot.** On a systemd host, **`nofail`** lets boot proceed without waiting for an optional mount. If a report job starts first, its files might land in the local directory beneath the mount. Verify the mounted source and the job’s dependency on the share before a rerun. For an SMB share served by **Samba**, compare the server and share name with the expected destination.

*Separate a missing network mount from local filesystem damage.* **`fsck`** selects a filesystem-specific checker for local storage. A failed connection to a file server calls for a network and access check instead.

## Disk Quotas

Quotas limit how much storage a user or group consumes. Enable the `usrquota` or `grpquota` mount option, then:

```bash
sudo quotacheck -cug /home     # build quota database files
sudo edquota -u alice          # edit soft and hard limits for a user
sudo quota -u alice            # report a user's usage
```

A **soft limit** warns and starts a grace period, while a **hard limit** blocks writes immediately.

## Network Configuration

Modern distributions manage networking with **NetworkManager** and **systemd**. Learn the **ip** suite plus **nmcli**.

```bash
ip addr                # show interfaces and IP addresses
ip route               # show the routing table
ip link set eth0 up    # bring an interface up
nmcli device status    # NetworkManager view of devices
nmcli connection show  # saved connection profiles
nmtui                  # text menu for connections
hostnamectl set-hostname web01
```

DNS resolvers live in **/etc/resolv.conf**, static name mappings in **/etc/hosts**, and you inspect open sockets with **ss**:

```bash
ss -tulpn        # TCP/UDP listening ports with process names
```

*Edit connections through nmcli or nmtui, since NetworkManager overwrites hand-edited interface files on many distributions.*

### Verify a network change (1.4)

**Read `nmconnect` as an exam-outline label.** The outline supplies the label alone. Use the documented `nmcli` profile and device checks below.

NetworkManager documents `nmtui connect` and `nmtui-connect` as entry points to its text-mode connection selector. CompTIA's PDF leaves the intended meaning of `nmconnect` unspecified. In a supplied profile inventory, a stored `lab-secondary` record without a matching active connection is evidence of a saved profile only. Use the selector for profile activation in a disposable lab, then verify the active state with `nmcli`. [NetworkManager nmtui manual](https://networkmanager.dev/docs/api/latest/nmtui.html)

The XK0-006 outline lists `nmconnect` under NetworkManager. For profile checks, use the commands in the NetworkManager manual. `nmcli connection show` lists profiles held in memory or on disk. `nmcli connection show --active` limits the result to active profiles. If `lab-secondary` appears in the first list only, its presence gives no evidence of use by the interface. Use `nmcli device status` and `ip route` to check the interface and routing state. [NetworkManager manual](https://networkmanager.dev/docs/api/latest/nmcli.html)

**Check before observing.** `netplan status` relies on `systemd-networkd` and tries to start the service when inactive and unmasked. If the lab permits observation only, compare `ip address` and `ip route` with the approved configuration first. [Netplan status reference](https://github.com/canonical/netplan/blob/main/doc/netplan-status.md)

On a **Netplan** host, inspect the YAML under **`/etc/netplan`** and identify the renderer. Compare **`netplan status`** with the desired address and route. **`netplan apply`** activates the configuration. **`netplan try`** requests confirmation and attempts rollback on timeout. *Keep console access and verify both live and saved settings after a failed trial.*

| Question | Evidence to compare |
|---|---|
| **Is the link usable?** | `ip link` and `ethtool` report interface state and negotiation. Compare `ip address` with the expected subnet and `arp` with the IPv4 neighbor mapping. |
| **Which name wins?** | `hostname` identifies the local name. Check `/etc/nsswitch.conf` for lookup order. Compare local mappings with DNS answers from `dig` or `nslookup`. |
| **Where does delay begin?** | Compare IPv4 and IPv6 echo results, route selection and hop reports from `tracepath`, `traceroute` or `mtr`. |
| **Which service works?** | A TCP connection from `nc` tests a transport endpoint. An HTTP response from `curl` also tests application behavior. |
| **What does the traffic show?** | Compare an approved lab capture from `tcpdump` with throughput measured between controlled `iperf3` endpoints. A prior Nmap inventory records the service view from a particular vantage point. |

**Check.** A local application reaches the old address while DNS returns the new one. Check whether a local hosts entry takes precedence before changing DNS again.

**Dual-stack check.** In an approved lab, compare **`ping -4`** and **`ping -6`** results for the same dual-stack host. Modern iputils combines the older **`ping6`** function into **`ping`**. If only IPv6 echo fails, check the IPv6 address and route, then compare the application result before declaring an outage.

#### Identify the NetworkManager selector and profile {#identify-the-networkmanager-selector-and-profile}

An inventory report lists `nmconnect`. Keep that spelling when citing the [XK0-006 objective 1.4 outline](https://lecbyo.files.cmp.optimizely.com/download/90b9ac985c0e11f0b004a2a93c999a21). For a machine record, distinguish the exact command, the saved profile, and the active connection.

| Supplied record | What it identifies |
|---|---|
| NetworkManager manual lists `nmtui connect` and `nmtui-connect` | Two documented entry points to the same text-mode connection selector. [NetworkManager nmtui manual](https://networkmanager.dev/docs/api/latest/nmtui.html) |
| Saved file `lab-secondary.nmconnection` | A NetworkManager keyfile for the saved profile. [Red Hat keyfile documentation](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/network-networkmanager_connection_profiles_in_keyfile_format) |
| Active profile report shows a different profile on the device | Evidence of the active connection at the time of collection. Compare its profile ID and device with the saved profile inventory. |

**Worked disposition.** Record `lab-secondary` as saved and the other profile as active. Identify the selector by its upstream name in your notes. Request the original executable path and package ownership before attributing a local entry labeled `nmconnect`. The CompTIA objective supplies the study label without identifying an executable or a file format.

#### Match the connection editor to the installed release {#check-networkmanager-package-ownership}

A supplied Debian 13 amd64 inventory has a ticket labeled `nmconnect`. Its package record lists `/usr/bin/nm-connection-editor` under `nm-connection-editor`. An older Debian 11 amd64 inventory lists the same executable under `network-manager-gnome`. Which tool does the recorded path identify?

Record the graphical connection editor in both inventories and keep each package name with its Debian release and architecture. The package record identifies the installed file. Use the active connection report for evidence of what the device was using. Keep the exam label tied to the CompTIA outline until the issuer identifies it.

[Debian 13 file list](https://packages.debian.org/trixie/amd64/nm-connection-editor/filelist) · [Debian 11 file list](https://packages.debian.org/bullseye/amd64/network-manager-gnome/filelist) · [Graphical editor manual](https://manpages.debian.org/trixie/nm-connection-editor/nm-connection-editor.1.en.html)

#### Interpret `nmconnect` for exam study {#interpret-nmconnect-for-exam-study}

**Most likely meaning.** Treat `nmconnect` as shorthand for selecting or activating a NetworkManager connection. The closest documented command is `nmtui-connect`, also available as `nmtui connect`. CompTIA places the label under NetworkManager in objective 1.4. The upstream manual names the connection selector and its two entry points. This is a study interpretation of the published wording. [XK0-006 objectives, version 5.0](https://lecbyo.files.cmp.optimizely.com/download/90b9ac985c0e11f0b004a2a93c999a21) · [NetworkManager connection selector](https://networkmanager.dev/docs/api/latest/nmtui.html)

**Check what each source establishes.** CompTIA's command guide distinguishes NetworkManager's graphical, text, and command-line interfaces and uses `nmcli` for inspection. Use the upstream manual for the exact text-mode selector name. The guide predates XK0-006 and gives no definition of the outline label `nmconnect`. [CompTIA Linux network commands](https://www.comptia.org/en/blog/linux-network-commands/)

**Practice.** A question asks which text interface opens the saved connection list for activation. A separate inventory contains `lab-secondary.nmconnection`. Choose `nmtui-connect` for the text interface. Classify the file as a saved profile. Check `nmcli connection show --active` to see which profile is in use.

#### Identify the installed NetworkManager selector {#identify-the-installed-networkmanager-selector}

A Debian 13 amd64 change ticket says **`nmconnect`**. The attached launch record identifies **`/usr/bin/nmtui-connect`** from the **`network-manager`** package. The Debian file list includes this command and **`/usr/bin/nmtui`**. The upstream manual documents **`nmtui connect`** as a second way to open the same selector. [Debian 13 NetworkManager file list](https://packages.debian.org/trixie/amd64/network-manager/filelist) · [NetworkManager manual](https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmtui.html)

**Worked decision.** Record the text-mode selector as the command launched on this host. A launch record establishes which interface opened. Compare the connection ID and device before and after the change to decide whether the expected profile became active. Keep the ticket label in the source notes. A Debian package file list establishes what Debian ships. The published objective leaves the intended command unspecified.

### Compare local listeners and remote service records (1.4)

The inventory service should accept requests from the administration network. The guest network should have no access. Review these supplied records for one server and time window.

| Record | Observation | What to check next |
|---|---|---|
| Local `ss` output | The inventory process is listening on the server's management address. | Match the bound address to the service configuration. |
| Nmap inventory from the administration network | The expected TCP service reports `open`. | Check an approved application response for the same destination. |
| Nmap inventory from the guest network | The same TCP service reports `filtered`. | Look for the matching decision in firewall logs and the rule that applies to the guest path. |

The local record confirms a listening socket. The administration result supports remote reachability from one network. The guest result leaves the port's listening state uncertain from that vantage point. A matching deny log and effective guest rule establish the policy decision. Record the source network, destination, time window and any missing evidence before closing the ticket. [Nmap port state definitions](https://nmap.org/book/man-port-scanning-basics.html)

## Process and Service Management

Every running program is a **process** with a PID. You list, prioritize, and signal them.

```bash
ps aux              # every process with CPU and memory use
ps -ef              # full-format listing with parent PIDs
top                 # live, sortable process view
htop                # friendlier interactive version
```

Send signals with **kill**, **killall**, or **pkill**:

```bash
kill 1432           # send SIGTERM (15), a polite stop
kill -9 1432        # send SIGKILL (9), a forced stop
killall nginx       # signal by name
pkill -u alice      # signal all of a user's processes
```

*Reach for SIGTERM first so the process cleans up, and use SIGKILL only when it refuses to exit.*

Adjust scheduling priority with **nice** (start) and **renice** (running). Lower numbers get more CPU:

```bash
nice -n 10 ./batch.sh     # start with lower priority
renice -n -5 -p 1432      # raise priority of a running PID (root only)
```

Manage background jobs in your shell with **jobs**, **bg**, and **fg**, and suspend with Ctrl+Z.

### systemd and systemctl

**systemd** is the init system and service manager on most modern distributions. You control units with **systemctl**:

```bash
systemctl start nginx        # start now
systemctl stop nginx         # stop now
systemctl restart nginx      # stop then start
systemctl reload nginx       # reload config without dropping connections
systemctl enable nginx       # start at boot
systemctl disable nginx      # do not start at boot
systemctl status nginx       # state plus recent log lines
systemctl list-units --type=service
```

Unit files live in **/etc/systemd/system/** (admin) and **/usr/lib/systemd/system/** (packages). After editing one, run `systemctl daemon-reload`.

**Boot targets** replace old runlevels:

```bash
systemctl get-default
systemctl set-default multi-user.target    # text login, no GUI
systemctl isolate graphical.target         # switch now
```

Read logs with **journalctl**:

```bash
journalctl -u nginx          # logs for one unit
journalctl -b                # logs since last boot
journalctl -p err --since "1 hour ago"
```

**systemd timers** are a modern replacement for cron, pairing a `.timer` unit with a `.service` unit.

## Package Management

You install, update, and remove software with your distribution's package manager.

On Red Hat, Fedora, and Rocky Linux you use **dnf** (with **rpm** for single files):

```bash
sudo dnf install httpd
sudo dnf update
sudo dnf remove httpd
dnf search nginx
rpm -qa | grep httpd        # query installed packages
rpm -ivh package.rpm        # install a local rpm
```

On Debian and Ubuntu you use **apt** (with **dpkg** for single files):

```bash
sudo apt update             # refresh package index
sudo apt install nginx
sudo apt upgrade
sudo apt remove nginx
dpkg -l | grep nginx        # query installed packages
sudo dpkg -i package.deb    # install a local deb
```

When no package exists, you **compile from source**:

```bash
./configure        # check dependencies and set options
make               # build
sudo make install  # install
```

## Users, Groups, and Localization

Accounts live in **/etc/passwd** (account data), **/etc/shadow** (hashed passwords), and **/etc/group** (groups). Manage them with:

```bash
sudo useradd -m -s /bin/bash alice    # create with home dir and shell
sudo passwd alice                     # set a password
sudo usermod -aG wheel alice          # add to a supplementary group
sudo userdel -r alice                 # delete and remove home dir
sudo groupadd developers
```

The **/etc/skel** directory holds files copied into every new home directory, so put default dotfiles there.

Set localization with:

```bash
timedatectl set-timezone America/Chicago
timedatectl set-ntp true
localectl set-locale LANG=en_US.UTF-8
```

## Scheduling Tasks

**cron** runs recurring jobs. Edit your crontab with `crontab -e`. Each line has five time fields plus a command:

```
* * * * * command
| | | | |
| | | | +-- day of week (0-7, 0 and 7 are Sunday)
| | | +---- month (1-12)
| | +------ day of month (1-31)
| +-------- hour (0-23)
+---------- minute (0-59)
```

Examples:

```bash
0 2 * * *      /usr/local/bin/backup.sh    # every day at 02:00
*/15 * * * *   /usr/local/bin/check.sh      # every 15 minutes
0 0 1 * *      /usr/local/bin/report.sh      # midnight on the 1st
```

Run a one-time job later with **at**:

```bash
echo "/usr/local/bin/patch.sh" | at 22:00
```

**systemd timers** do the same work with logging and dependency control, using a `.timer` and `.service` pair.

## Kernel Modules

The kernel loads drivers as **modules**. Manage them with:

```bash
lsmod                       # list loaded modules
sudo modprobe e1000e        # load a module and its dependencies
sudo modprobe -r e1000e     # unload a module
modinfo e1000e              # show module details
```

To load a module at every boot, add its name to a file under **/etc/modules-load.d/**.

## Boot Loaders and GRUB2

**GRUB2** is the boot loader on most systems. You configure defaults in **/etc/default/grub**, then regenerate the real config:

```bash
sudo vi /etc/default/grub                 # edit timeout, kernel options
sudo grub2-mkconfig -o /boot/grub2/grub.cfg   # Red Hat family
sudo update-grub                          # Debian/Ubuntu wrapper
```

*Never hand-edit the generated grub.cfg, since the next regeneration overwrites it. Change /etc/default/grub instead.*

For recovery, you append `systemd.unit=rescue.target` or `single` to the kernel line in the GRUB menu to reach a minimal shell.

## Trace a boot and storage failure across host and guest (1.1–1.3, 1.7)

Start with the platform and device inventory. Identify whether the host uses x86-64, AArch64, or RISC-V, and distinguish a hardware device from its loaded kernel module and user-space driver. Check PCI, USB, block-device, and kernel logs before changing configuration. Names and support differ by architecture and distribution.

For a degraded software RAID array, record the member devices, array state, recent logs, and backup status before repair. With `mdadm`, inspect the array and recovery state first. Replace or re-add a member only after confirming the correct device and following the documented recovery procedure. A degraded array is not a backup.

For virtualization, map KVM (kernel support), QEMU (machine emulator), and VirtIO (paravirtual device interface) to the host and guest. Check whether a missing guest disk or network device needs a VirtIO driver, and keep the original virtual disk and snapshot state recoverable before changing drivers. Compare NAT for outbound connectivity, bridged networking for direct LAN presence, and an isolated network for contained testing. Do not select bridged mode for an exercise that requires isolation.

For network mounts, NFS is common for Unix-like systems and SMB is common for Windows file sharing, though both have broader platform support. Confirm protocol version, server identity, authentication, permissions, encryption, and mount options. A reachable share does not establish that the user or service has appropriate access.

## Identify a missing device (1.2)

A guest sees its processor but lacks an expected accelerator. **Identify the hardware first** and compare the guest inventory with the host assignment.

| Evidence | Tools |
|---|---|
| **Processor and memory** | `lscpu` and `lsmem` report CPU and memory layout |
| **Device inventory** | `lshw` summarizes hardware, `lspci` lists PCI devices and `lsusb` lists USB devices |
| **Firmware and health** | `dmidecode` reads firmware tables, `ipmitool` queries supported management controllers and `lm_sensors` reports exposed sensors |
| **Driver or workload** | `dmesg` shows kernel messages and `nvtop` reports activity on supported GPUs |

**`depmod`** builds module dependency information for **`modprobe`**. **`insmod`** inserts a specific module file and **`rmmod`** removes a loaded module. Embedded systems often build drivers directly into the kernel. A missing entry in **`lsmod`** alone proves little.

*If a storage controller appears after startup but fails during boot, check the early boot image for the matching driver.* **`dracut`** and **`mkinitrd`** build such images on distributions supplying those tools.

## Prove a restore (1.6)

Choose a **recovery method** based on the source.

| Need | Tool choice |
|---|---|
| **Bundle a tree** | `tar` archives paths. `cpio` accepts a list of paths in copy-out mode. |
| **Handle compression** | gzip, bzip2 and xz compress streams. 7-Zip handles archives and `unzip` extracts ZIP files. |
| **Inspect compressed logs** | `zcat` streams gzip data, `zgrep` searches and `zless` pages through output. |
| **Copy files or blocks** | `rsync` synchronizes file trees. `dd` copies blocks. `ddrescue` tracks recovery progress with a mapfile when reads fail. |

**Restore exercise.** In your private lab directory, create a small tree with a hidden file, a nested file and a symbolic link. Archive the tree by its relative name. List the archive, check every path and extract into a separate empty directory.

**Compare the results.** Check regular files with **`diff`**, link targets with **`readlink`** and modes with **`stat`**.

*Omit the hidden file from a second test archive.* Restore into another empty directory. Your comparison should report a missing name even if extraction succeeded. Retain the source until a fresh restore passes all three checks.

### Verify a fixed-length copy (1.6)

Run this in a disposable shell. The input and outputs are regular files in a new temporary directory. Keep device paths out of the exercise.

```bash
lab_dir=$(mktemp -d) || exit 1
printf 'BOOTDATA' > "$lab_dir/source.img"
dd if="$lab_dir/source.img" of="$lab_dir/full.img" bs=4 count=2
dd if="$lab_dir/source.img" of="$lab_dir/short.img" bs=4 count=1
wc -c "$lab_dir/source.img" "$lab_dir/full.img" "$lab_dir/short.img"
cmp "$lab_dir/source.img" "$lab_dir/full.img"
cmp "$lab_dir/source.img" "$lab_dir/short.img"
```

Expect 8, 8 and 4 bytes in that order. Both copy commands succeed. Only the full copy passes the byte comparison. A successful exit confirms the requested copy operation, so check the intended length as a separate step. Use `rsync` for a file tree and a recovery tool with a mapfile when the source has unreadable areas. [GNU dd manual](https://www.gnu.org/software/coreutils/manual/html_node/dd-invocation.html)

### Preserve hard links during a restore (1.6)

A reporting job updates a file through either of two names. Both names must still refer to the **same inode** after a restore. In your disposable Linux lab, use **`rsync`** and Bash to compare two copies on a filesystem that supports hard links.

```bash
(
  set -e
  restore_dir=$(mktemp -d)
  mkdir "$restore_dir/source" "$restore_dir/plain" "$restore_dir/linked"
  printf 'daily report\n' > "$restore_dir/source/report.txt"
  ln "$restore_dir/source/report.txt" "$restore_dir/source/latest.txt"

  rsync -a "$restore_dir/source/" "$restore_dir/plain/"
  rsync -aH "$restore_dir/source/" "$restore_dir/linked/"

  for copy in plain linked; do
    cmp "$restore_dir/source/report.txt" "$restore_dir/$copy/report.txt"
    cmp "$restore_dir/source/latest.txt" "$restore_dir/$copy/latest.txt"
    printf '%s: bytes match\n' "$copy"
    if [[ "$restore_dir/$copy/report.txt" -ef "$restore_dir/$copy/latest.txt" ]]; then
      printf '%s: same device and inode\n' "$copy"
    else
      printf '%s: distinct files\n' "$copy"
    fi
  done
)
```

**Expected result.** Both copies match the original bytes. Only `linked` reports the same device and inode for both names. The trailing slash copies the source directory’s contents. Archive mode `-a` preserves several attributes, while `-H` preserves hard-link relationships between paths in the transfer set. Keep both names in the same transfer. [rsync manual](https://download.samba.org/pub/rsync/rsync.1)

*Retain the original tree until both checks pass.* A file could match the backup today and then diverge after the application writes through the second name.

## Plan a VM move (1.7)

A **bare-metal** installation uses hardware directly. A virtual machine receives assigned CPUs, RAM, storage and network interfaces. **Nested virtualization** exposes virtualization support inside a guest. **libvirt** manages guests through interfaces such as **`virsh`** and the graphical **virt-manager**.

1. **Inventory** the running, paused or shut-off guest. Compare image format, virtual size, allocated space and backing files with destination support.
2. **Choose the operation.** Clone a clean template for an independent instance, migrate an existing guest to another host or snapshot a recovery point. Conversion changes image format. Resizing changes disk capacity.
3. **Check connectivity.** A routed network needs a return route to the guest subnet. In libvirt open mode, the administrator supplies forwarding firewall policy. Host-only networking still permits host contact.

*For a clone intended to stay offline, check every virtual adapter before first boot.* Verify the original guest, independent disk storage and distinct guest identity before connecting a clone.

## Distinguish the Desktop Session, Driver and Boot Paths (1.1 and 1.2)

A display manager starts or offers a graphical login. A window manager controls window placement and focus within a session. X and Wayland manage interaction with the display through different architectures. For a graphical-only failure, confirm whether the login screen, session startup or individual window activity is affected before changing boot settings.

An application distributed with a Linux image needs a license review. Compare proprietary redistribution restrictions with the applicable open-source terms. Copyleft obligations depend on the license and how the software is distributed. Record the approved image contents, source and license notices rather than assuming an entire distribution has a single license.

For a GPU workload, compare the architecture and device listed by the kernel with the driver required by the guest and the runtime that uses it. A device visible on PCI but unavailable to the application needs a separate driver or runtime check. A missing virtual device needs a host assignment check first.

**Rendering example.** A video job finishes slowly while the assigned GPU stays idle. Compare the encoder selected in the job log with the hardware acceleration modes supported by the device. A software encoder explains high CPU use even when the guest sees a working GPU.

## Next Steps

Continue with [Services and User Management](/linux-plus/services-user-management/), then [Linux Security](/linux-plus/linux-security/), [Automation and Scripting](/linux-plus/scripting-containers-automation/), and [Linux Troubleshooting](/linux-plus/linux-troubleshooting/).

Return to the [CompTIA Linux+ Course](/linux-plus-start/) to track your progress, and measure your readiness with the [CompTIA Linux+ Practice Test](/linux-plus-practice-test/).
