---
title: "Linux+ XK0-006 Services and User Management Lab"
date: 2026-10-10
lastmod: 2026-10-21
toc: true
draft: false
description: "Practice Linux+ XK0-006 services and user management with accounts, processes, packages, systemd, logs, and containers in a disposable lab."
genre: ["CompTIA Linux+ Course", "Linux Certification", "System Administration"]
tags: ["CompTIA Linux+", "XK0-006", "user management", "systemd", "processes", "package management", "containers"]
cover: "/img/cover/comptia-linux-plus-xk0-005-study-guide-illustration.webp"
coverAlt: "Linux server and terminal illustration used for a services and user management lab."
coverCaption: "Practice Linux services and user management"
---

[Return to the Linux+ course](/linux-plus-start/)

**Services and User Management makes up 20% of Linux+ XK0-006.** You need to manage local accounts, processes, applications, systemd units, and containers. Follow this lesson on a disposable Debian or Ubuntu VM with a snapshot and a non-root account that has approved sudo access. The commands and expected observations are examples. Record your own output.

## Identify the System Before Changing It

Run these read-only checks and save the results in a private lab log:

```bash
cat /etc/os-release
id
getent passwd
systemctl --version
```

The release identifies the distribution. `id` shows your effective user and groups. `getent passwd` lists account records from configured identity sources, so it might include more than `/etc/passwd`. If `systemctl` reports that systemd is not PID 1, use a VM that runs systemd for the unit exercise.

## Verify files and devices (2.1)

A report name appears in a directory listing, but an application reads yesterday’s contents. **Check the path and file identity** before copying a replacement.

1. **Locate the file.** Confirm the working directory with **`pwd`**, change directories with **`cd`** and include hidden entries in **`ls`**. Compare an indexed **`locate`** result with a live **`find`** result.
2. **Compare identities.** **`file`** identifies content type and **`stat`** reports device and inode numbers. **`ln`** creates a hard link by default. A symbolic link stores a path. Compare content with **`diff`** or view text side by side with **`sdiff`**.
3. **Check open files.** **`lsof`** shows which file a process still holds. Replacing a path with **`mv`** leaves existing descriptors attached to the previous file.

**Lab check.** Use **`mkdir`** for a private scratch directory and **`touch`** for an empty file. Make a hard link, then replace the original path with a separate copy made by **`cp`** and moved into place. Expect equal contents but different inodes on the same filesystem. Remove only your scratch files with **`rm`**, then the empty directory with **`rmdir`**.

*Keep device nodes out of this exercise.* Under **`/dev`**, block devices expose storage in addressable blocks. Character devices provide a stream or device-specific interface. Special character devices include **`/dev/null`**, which discards writes, and **`/dev/zero`**, which supplies zero bytes.

## Manage One Disposable Account

Create a lab account named `labreader` only on the VM. Ask the VM owner before using a different host. The Debian `adduser` command prompts for a password and optional details:

```bash
sudo adduser labreader
id labreader
getent passwd labreader
sudo chage -l labreader
```

Check the UID, primary group, home directory, shell, and account aging. A user account, system account, and service account serve different purposes. Do not assign broad sudo rights to a service identity to make a test pass. To test access, create a harmless file in your home directory and compare its readability as your user and `labreader`. Record an allowed and a denied result. The [security lesson](/linux-plus/linux-security/) covers ownership, ACLs, and sudo policy in detail.

Locking a password is not the same as disabling every access route. SSH keys, sessions, and external identity systems need separate review. On this disposable account, compare `passwd -S labreader` before and after the following commands:

**Check the password in all three states.** In the Debian lab, run `sudo passwd -S labreader` before the lock, between the two commands and after the unlock. For an account with a newly set password, expect `P`, `L`, then `P` in the status field. Keep `labreader` for the AAA exercise below. [Shadow password reference](https://github.com/shadow-maint/shadow/blob/master/man/passwd.1.xml)

```bash
sudo passwd -l labreader
sudo passwd -u labreader
```

Only remove the account after you have saved evidence and confirmed that no lab task still needs it. `sudo deluser --remove-home labreader` deletes its home directory on Debian-based systems. Check the path before using that cleanup command.

### Interpret account history (2.2)

**Interactive users** sign in for human work. System accounts support operating system tasks. A service account runs a particular workload and often falls within a system UID range. Check local allocation policy in **`/etc/login.defs`** before drawing conclusions from a number.

**Account review.** A contractor’s password shows a lock, but the account has no expiry date. Both **`passwd -l`** and **`usermod -L`** lock the local password. Read **`chage -l`** for the separate password expiry, inactivity period after password expiry and account expiry. Compare the account expiry with the contract end date and report any remaining access routes.

| Decision | Evidence or tool |
|---|---|
| **Which defaults apply?** | `/etc/skel` supplies initial home files. `/etc/profile` supplies system login settings for compatible shells. |
| **Which record matters?** | `/etc/passwd` holds local account fields, `/etc/group` lists groups and protected `/etc/shadow` stores password and aging fields. |
| **Which identity is active?** | `whoami` reports the effective user. `groups` lists memberships. `who` and `w` report current sessions. |
| **Who signed in before?** | `last` reads available session history. `lastlog` reports each account’s latest recorded login on systems maintaining its database. |
| **Which object changes?** | `useradd`, `usermod` and `userdel` manage users. `chsh` changes a shell. `groupadd`, `groupmod` and `groupdel` manage groups. |

*Keep the disposable user until you finish the accounting checks below.* A missing login record might reflect log retention or an unavailable database. Compare session records with authentication logs before declaring an account unused.

## Inspect Processes and Jobs

Use `ps -eo pid,ppid,user,stat,comm` to see process IDs, parents, owners, states, and names. Compare one service process with its unit using `systemctl status`. A sleeping process is not necessarily stuck. A zombie has exited but awaits parent collection. A high CPU value needs a time window and baseline before you label it a fault.

Start a harmless shell job in your own session:

```bash
sleep 60 &
jobs -l
```

Record its PID. Send `TERM` with `kill <PID>`, then confirm the job has exited with `jobs -l` or `ps -p <PID>`. Replace `<PID>` with the PID you observed. Do not send signals to a guessed system process. `TERM` permits graceful handling, while `KILL` forces termination and gives a process no cleanup opportunity.

### Explain a stalled job (2.3)

Read **`ps`** state letters alongside **`pstree`** and **`/proc/<PID>/`**. **R** means running or runnable, **S** means interruptible sleep, **D** means blocked in uninterruptible sleep, **T** indicates a stop and **Z** means a zombie. Compare process limits with open file counts when a worker reports too many open files.

- **`top`**, **`htop`** and **`atop`** summarize activity. **`mpstat`** separates CPUs and **`pidstat`** separates processes. **`strace`** reports system calls and risks capturing sensitive arguments.
- **`nice`** sets initial scheduling niceness. **`renice`** changes an existing value. A lower nice value favors CPU scheduling under normal time-sharing policy.
- **Ctrl+Z** suspends a foreground job. **`bg`** resumes in the background and **`fg`** returns the job to the foreground. **Ctrl+C** requests interruption. **Ctrl+D** signals end of input at an empty terminal line in canonical mode.
- **`exec`** replaces the shell with a program when given a command. **`nohup`** ignores hangup. **HUP (1)** has program-specific handling. **TERM (15)** requests termination and **KILL (9)** forces termination. Check the full scope of **`pkill`** or **`killall`** before selecting multiple processes.

**Schedule check.** A laptop sleeps through its nightly job. A **crontab** entry schedules a recurring time, **`at`** schedules a single job and **anacron** handles overdue periodic work when the machine returns. *Choose anacron for daily work where catch-up matters more than the exact hour.*

## Inspect Packages and a Service

Use the package manager for the distribution you recorded. On Debian or Ubuntu, run `apt-cache policy nginx` to inspect the candidate version without installing it. On an RPM-based system, use `dnf info nginx`. Confirm repository trust and planned changes before installing any package. A third-party repository adds its own update and signing risk.

Use an already installed service for a read-only systemd check. On many VMs, `systemd-journald.service` exists:

```bash
systemctl status systemd-journald.service --no-pager
journalctl -u systemd-journald.service -n 20 --no-pager
systemctl is-enabled systemd-journald.service
```

Expected evidence is a unit state, recent log entries, and an enablement result. `active` and `enabled` answer different questions. A service can run now without starting automatically at boot. If this unit is absent, choose another installed service and write down its exact unit name. Practice start, stop, reload, and override commands only on a disposable lab service, not on the host logger or remote access service.

Systemd also manages timers, mounts, and targets. Use `systemctl list-timers --all` to identify one timer and its next scheduled run. Use `timedatectl status` to inspect time synchronization. Explain which service or timer owns each observed action.

### Resolve a package conflict (2.4)

An update proposes removing a required service. **Compare the candidate and installed versions**, their dependencies, enabled repositories and any package exclusions. Check the approved GPG signing key and repository metadata before accepting a new origin. Disable an unintended source through the distribution’s package manager and preview the transaction again.

**Source builds** need their own update plan. For managed software, preview installation, upgrades and removal against the dependency list. Confirm the installed version or absence afterward. Keep a rollback package and configuration backup before replacing a working service.

**`pip`**, **Cargo** and **`npm`** handle Python, Rust and JavaScript packages respectively. Sandboxed applications limit access through declared permissions. On Debian, **`update-alternatives`** selects among registered implementations of a command.

| Service | Configuration to check |
|---|---|
| **DNS and DHCP** | Compare address records with the lease, gateway and resolver options issued to a client |
| **NTP and PTP** | Check time sources for NTP or clock roles and timestamp support for precision time synchronization |
| **Apache httpd or Nginx** | Match the HTTP host name and listener to the intended virtual host and document root |
| **SMTP and IMAP4** | Check submission or relay policy for sending and mailbox access policy for reading |

*If users receive mail but cannot send, start with SMTP submission and authentication.*

### Read systemd changes (2.5)

A **service** runs the workload, a **timer** schedules activation, a **mount** unit attaches storage and a **target** groups units. Use **`systemctl edit`** for a local override. **`daemon-reload`** rereads unit definitions.

A service **reload** asks the application to reread supported configuration. A **restart** stops a running workload and starts the service again. A restart request also starts an inactive service.

**Start and stop** change current activity. **Enable and disable** manage activation links for units with installation instructions. Compare the unit’s status with its enablement before predicting the next boot. A dependency or timer might start a disabled service.

**`hostnamectl`** reports host identity. **`resolvectl`** queries **systemd-resolved**. **`sysctl`** handles kernel parameters. For slow boot, **`systemd-analyze blame`** ranks initialization times. *Check dependencies before blaming the longest entry, since units start in parallel.*

**Check.** The manager sees a new environment setting, but the running worker still uses its old value. Plan a controlled restart of the disposable service and verify the worker’s behavior afterward.

## Inspect a Container Safely

If Podman or Docker is installed and the VM owner approved a known image, run a small offline-capable or local image. Record its exact source and digest before use. Use `podman ps -a`, `podman inspect <container>`, and `podman logs <container>` to capture state, configuration, and output. Stop and remove only the container you created. A container shares the host kernel, so it is not a substitute for a disposable VM when testing untrusted code.

Without an approved runtime or image, mark this task Not run. Explain image layers, a `Dockerfile` with `FROM`, `USER`, `CMD`, and `ENTRYPOINT`, bridge versus host networking, and why a privileged container broadens host access. Compare those notes with the [official XK0-006 objective 2.5](https://lecbyo.files.cmp.optimizely.com/download/4ae79a48529711f08baa4a1390fb0d85).
Without an approved runtime or image, mark this task Not run. Explain image layers, a `Dockerfile` with `FROM`, `USER`, `CMD`, and `ENTRYPOINT`, bridge versus host networking, and why a privileged container broadens host access. Compare those notes with final objective 2.6 in the [official XK0-006 objectives, version 5.0](https://lecbyo.files.cmp.optimizely.com/download/90b9ac985c0e11f0b004a2a93c999a21).

## Trace Authentication, Authorization, and Accounting

Objective 2.6 covers the path from identity to permitted action and audit evidence. On the same disposable VM, use the account you created above. Run read-only checks:
Objective 3.1 covers the path from identity to permitted action and audit evidence. On the same disposable VM, use the account you created above. Run read-only checks:

```bash
id labreader
getent group sudo
sudo -l -U labreader
sudo journalctl _COMM=sudo -n 10 --no-pager
```

Record the groups for `labreader`, whether a sudo rule permits any command, and whether the journal contains an event from your own lab activity. `sudo -l -U` might return a nonzero status for a user without privileges. That denial is useful evidence. The journal might have no matching entries if logging is configured elsewhere. Redact account names and host details before sharing a report. Do not edit sudoers or a production PAM stack to create a passing result.

On Debian or Ubuntu, inspect `/etc/pam.d/sudo` with `cat` and identify which PAM entries delegate authentication or account checks. If `pkaction` is installed, run `pkaction --version` and explain that Polkit governs selected system actions through policy and an authentication agent. These checks show configuration and available tools, not proof that every login or authorization path has been tested. For centralized identity, draw a path from a client through SSSD or Winbind to a directory such as LDAP or an authentication system such as Kerberos. Explain where Samba fits when Windows file or domain integration is in scope. Mark live centralized-identity tests Not run unless the VM has an approved test directory. If `auditd` is installed, identify its running state and one relevant audit rule or event without changing system policy.

**Pass check:** a reviewer can separate identity lookup, authentication, authorization, and accounting in your observed local example. The reviewer can point to the actual command output supporting each observed claim and identify which centralized-identity or auditing paths remain untested. Use the [official XK0-006 objective 2.6](https://lecbyo.files.cmp.optimizely.com/download/4ae79a48529711f08baa4a1390fb0d85) as the topic boundary.
**Pass check:** a reviewer can separate identity lookup, authentication, authorization, and accounting in your observed local example. The reviewer can point to the actual command output supporting each observed claim and identify which centralized-identity or auditing paths remain untested. Use the [official XK0-006 objective 3.1](https://lecbyo.files.cmp.optimizely.com/download/90b9ac985c0e11f0b004a2a93c999a21) as the topic boundary.

**Final-outline mapping:** the final version 5.0 assigns containerized applications to 2.6 and authentication, authorization, and accounting (AAA) to 3.1. The earlier 2.5/2.6 labels and draft-PDF links above remain historical references. Use the final PDF and these final IDs for current study notes.

## Current XK0-006 service and container terms

In the final XK0-006 version 5.0 objectives, systemd services are 2.5, containerized applications are 2.6, and AAA is 3.1. Use the final PDF when recording objective IDs. These numbers correct older references on this page.

Real UID/GID identify a process owner and group. Effective UID/GID determine credentials for many permission checks. `systemctl disable` removes automatic startup links but does not stop a running service. `systemctl mask` blocks manual and dependency-based starts. `unmask` removes the block; it does not start the service.

`containerd` manages container lifecycle and image operations while `runc` creates and starts containers through the OCI runtime interface. `macvlan` gives containers distinct Layer 2 identities on a parent network, `ipvlan` shares a parent MAC with different Layer 3 identities or modes, and overlay networking connects endpoints across hosts through an encapsulated virtual network. Confirm the network mode and isolation boundary before attaching a container.

### Preserve container data (2.6)

A replacement container starts with an empty report directory. **Compare the image, writable layer and volume mapping** before rebuilding.

1. **Identify the image.** Pulling retrieves existing layers. Building starts a stage with **`FROM`**. **`USER`** selects the runtime identity, **`ENTRYPOINT`** sets the executable in exec form and **`CMD`** supplies a default command or arguments. Tags move, so compare digests.
2. **Trace the data.** Create a named volume for persistent reports and map the same volume to the application path on replacement. Check ownership and SELinux context. An overlay filesystem combines image layers with a writable layer tied to one container.
3. **Check startup.** Compare environment variables and logs. A new run creates a container. Starting a stopped container reuses its settings. **`exec`** launches an additional process inside a running container.
4. **Choose connectivity.** Create an isolated project bridge for peer traffic. Publish only required ports to an approved interface. Host mode shares the host network namespace. None mode leaves a private loopback interface in a typical Docker setup.

*Keep the replacement unprivileged.* If the report survives stopping and starting but disappears on replacement, compare the two mount lists. Prove a restore before removing old containers. Review unused images, networks and volumes separately before pruning. An unattached volume might hold your only copy.

**Cleanup check.** Two stopped Docker containers share one image tag. Only one belongs to your exercise. The tag identifies an image reference, while a container ID identifies one instance. An unfiltered container prune targets both stopped containers. Check the ID, ownership labels and mounts before selecting only your lab instance for cleanup.

## Check Your Work

Give a reviewer your account record, allowed and denied file test, process PID and signal result, package candidate, unit state and log excerpt, timer result, authentication and authorization trace, and container evidence or Not run reason. Include the initial snapshot name, the commands you ran, and cleanup. A pass needs observed evidence from your VM and a correct explanation of why each result occurred. Revisit any numbered objective without evidence before claiming exam readiness.

### Account evidence and safe container cleanup (2.2 and 2.6)

Use the local account policy and account record to distinguish a person’s login from a system or service account. A UID range offers a convention. The account’s owner, login shell, groups and actual use establish its role. Check the original and effective IDs when a process runs with changed credentials. Compare current sessions with historical login records before deciding whether an account is active.

Before removing a disposable container, inspect its current state, selected image, startup arguments, environment and mount list. Export any fixture evidence you need. Stop the container first, then verify which resources the approved cleanup would remove. Keep the named volume or bind mount when its data must survive. Review data retention separately from deletion of a container or image.

Continue with [Linux Security](/linux-plus/linux-security/), then [Automation and Scripting](/linux-plus/scripting-containers-automation/).

## Next Steps

Continue with [Linux Security](/linux-plus/linux-security/) and return to the [Linux+ course](/linux-plus-start/).
