---
title: "Linux+ XK0-006 Security"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Practice Linux+ XK0-006 permissions and hardening. Review audit evidence for patch status, service exposure, and media sanitization."
genre: ["CompTIA Linux+ Course", "Linux Security", "System Hardening", "Access Control", "SELinux", "Firewall Configuration", "SSH Hardening", "PKI", "Linux Certification", "Cybersecurity"]
tags: ["CompTIA Linux+", "XK0-006", "Linux security", "file permissions", "chmod", "ACLs", "sudo", "PAM", "SSH", "SELinux", "AppArmor", "firewalld", "nftables", "iptables", "auditd", "OpenSSL", "gpg", "hardening"]
cover: "/img/cover/comptia-linux-security-file-permissions-access-control.webp"
coverAlt: "A digital illustration of a Linux terminal with colorful command lines showing Linux security commands like chmod, chown, and setfacl, against a dark background."
coverCaption: "Master Linux Security for the XK0-006 Exam"
---

[Click Here to Return To the CompTIA Linux+ Course Page](/linux-plus-start/)

**Security** makes up **18%** of the **CompTIA Linux+ (XK0-006)** exam. This module teaches you how to lock down a Linux system through permissions, access control, authentication, mandatory access controls, firewalls, and auditing. *The system management skills from the previous module make every step here faster.*

## Trace a denied request (3.1)

A user signs in successfully but receives a denial when changing a system setting. **Separate authentication from authorization** before resetting a password.

| Question | Evidence |
|---|---|
| **Who signed in?** | Inspect the service’s PAM stack and identity source. SSSD or Winbind connects Linux to centralized identities. Samba supports Windows domain and file sharing integration. |
| **Who approved the action?** | Polkit evaluates policy for participating system services. A successful login grants no automatic right to perform each action. |
| **What happened?** | Correlate service journal entries with audit events by time, user and action. Check configured `audit.rules` against active audit coverage. |
| **Where did the record go?** | Follow rsyslog destinations and logrotate retention rules before declaring an event missing. |

*If the journal records a policy denial after successful authentication, review the action and group mapping first.* Record the exact decision and any gaps in audit coverage.

**Directory check.** On a host managed by realmd, **`realm list`** shows configured domains by default. Compare the domain with the expected identity source, then verify the affected user’s group lookup through SSSD or Winbind. Enrollment alone proves neither a successful login nor permission to change a setting.

## File Permissions and Ownership

Every file has three permission sets, one each for the **owner (u)**, **group (g)**, and **others (o)**. Each set holds **read (r)**, **write (w)**, and **execute (x)** bits.

```bash
ls -l report.txt
# -rw-r--r-- 1 alice staff 2048 Jan 1 10:00 report.txt
```

Read that output left to right: file type (`-`), owner `rw-`, group `r--`, others `r--`.

**chmod** sets permissions with octal or symbolic notation. Octal maps r=4, w=2, x=1:

```bash
chmod 750 script.sh     # owner rwx, group r-x, others none
chmod u+x script.sh     # add execute for the owner
chmod go-w shared.txt   # remove write from group and others
```

| Octal | Symbolic | Meaning |
|-------|----------|---------|
| 7 | rwx | read, write, execute |
| 6 | rw- | read, write |
| 5 | r-x | read, execute |
| 4 | r-- | read only |

**chown** sets owner and group, and **chgrp** sets only the group:

```bash
chown alice:developers project/    # owner alice, group developers
chown -R alice /srv/app            # recurse through a tree
chgrp staff report.txt
```

**umask** sets the default permissions stripped from new files. A umask of `022` gives new files `644` and new directories `755`:

```bash
umask 027    # group loses write, others lose everything
```

**Calculate from the requested mode (3.3).** Without a parent directory default ACL, a `0027` mask yields `0640` from a file request of `0666`, `0750` from a directory request of `0777` and `0600` from a private file request of `0600`. The calculation clears masked bits and leaves unrequested permissions clear. With a Linux parent default ACL, the inherited ACL takes the place of the umask and the requested mode still limits the result. [Linux `umask` reference](https://man7.org/linux/man-pages/man2/umask.2.html)

### Verify permissions on new and existing files (3.3)

In your Linux lab, run the exercise under Bash in a temporary location without inherited default ACLs. The grouped commands run in a **subshell**, so each `umask` change applies only to the exercise. [GNU stat reference](https://www.gnu.org/software/coreutils/manual/html_node/stat-invocation.html)

```bash
(
  set -e
  permissions_lab=$(mktemp -d)
  cd "$permissions_lab"
  umask 077
  : > personal.txt
  umask 027
  : > team.txt
  mkdir team
  stat -c '%a %n' personal.txt team.txt team
  printf 'Practice directory: %s\n' "$permissions_lab"
)
```

**Expected modes.** `personal.txt` stays at `600`. The file was created under `077`. The new `team.txt` reads `640`, and the directory `team` reads `750`. The mask removes the disallowed bits from the creation request. Changing the mask leaves existing file modes unchanged. If a new mode differs, check for inherited ACLs and confirm the file was created inside the printed directory.

The temporary parent directory stays private. Mode `750` on its child does not grant another user access through the parent. Verify permissions at each path component before treating a directory as shared.

## Special Permissions: SUID, SGID, Sticky Bit

Three special bits change how files and directories behave.

- **SUID** on an executable runs it with the file owner's privileges. The classic example is `/usr/bin/passwd`, which needs root to edit `/etc/shadow`.
- **SGID** on an executable runs it with the group's privileges. On a directory, it forces new files to inherit the directory's group.
- The **sticky bit** on a directory limits deletion or renaming to the file owner, directory owner, or root when the directory is writable. `/tmp` uses this to restrict users from deleting each other's files.

```bash
ls -l /usr/bin/passwd            # inspect a known SUID example
chmod g+s /srv/shared            # set SGID on a shared directory
chmod +t /srv/dropbox            # set the sticky bit
ls -ld /tmp
# drwxrwxrwt  ... the trailing 't' is the sticky bit
```

Do not add SUID to an arbitrary executable. First identify its owner and permissions, then compare the result with a trusted package or host baseline. An unexpected SUID root binary needs investigation.

## Access Control Lists (ACLs)

Standard permissions handle one owner and one group. **ACLs** grant access to extra users or groups. Use **setfacl** to set and **getfacl** to view:

```bash
setfacl -m u:bob:rw report.txt       # give bob read and write
setfacl -m g:auditors:r logs/        # give a group read
getfacl report.txt
setfacl -d -m u:bob:rw project/      # default ACL applied to new files
setfacl -x u:bob report.txt          # remove bob's entry
```

A `+` at the end of `ls -l` permissions means an ACL is present.

**Read the effective permissions (3.3).** In a separate example, the supplied ACL lists `user:bob:rw-` and `mask::r--`. Bob is a named user other than the owner, so the mask limits his effective access to `r--`. In a directory, a named group with `r--` as its effective access receives permission to list names. Searching the directory and reaching an entry by path also requires `x` on the directory. Check each path component before assigning the cause of an access failure. [Linux ACL reference](https://man7.org/linux/man-pages/man5/acl.5.html) and [path resolution](https://man7.org/linux/man-pages/man7/path_resolution.7.html)

## sudo and /etc/sudoers

**sudo** grants specific users elevated rights without sharing the root password. Edit the policy with **visudo**, which checks syntax before saving:

```bash
sudo visudo
```

```
# Grant a user full admin rights
alice   ALL=(ALL:ALL) ALL

# Grant a group a single command without a password
%operators  ALL=(root) NOPASSWD: /usr/bin/systemctl restart nginx
```

Drop custom rules into **/etc/sudoers.d/** instead of editing the main file. *Grant the narrowest command set that does the job, since NOPASSWD on a broad command is an easy escalation path.*

### Review privileged access (3.3)

A **sudo group** or **wheel group** grants only the rights defined in local policy. **`sudo -i`** requests a login shell under sudo policy. **`su -`** switches to a target login environment through its own authentication policy. Prefer a named administrative action over a root session. **`NOEXEC`** limits subprocess execution for supported programs and systems. Never rely on this tag for full isolation.

**File attributes** apply alongside ordinary modes. **`lsattr`** displays them and **`chattr`** changes them on supported filesystems. An immutable file resists changes and removal. An append-only file accepts additions at the end but rejects overwriting existing bytes.

**Check.** A log writer appends successfully, yet rotation fails. Inspect the file attributes and directory permissions before granting broader privileges. Compare setuid and setgid programs with the package baseline and remove unnecessary privileges through an approved change.

## PAM and Password Policy

**PAM (Pluggable Authentication Modules)** controls how services authenticate. Configuration lives in **/etc/pam.d/**.

- **pam_pwquality** enforces password complexity (length, character classes)
- **pam_faillock** locks accounts after repeated failures

```
# /etc/security/pwquality.conf
minlen = 14
minclass = 3
```

Set aging policy in **/etc/login.defs** and per account with **chage**:

```bash
chage -M 90 -m 7 -W 14 alice   # max 90 days, min 7, warn 14
chage -l alice                 # show aging settings
```

### Review account protections (3.4)

**Length and breached-password screening** address different risks. Check new passwords against an approved local blocklist without sending a password to an external service. Password history limits reuse. Apply expiration according to policy and require a change after known compromise. The aging example above illustrates syntax, not a universal schedule.

**`pam_tally2`** appears in older configurations. Inspect the installed PAM stack before choosing a lockout mechanism. For a service identity, **`/sbin/nologin`** refuses interactive shell use where installed. **`/bin/rbash`** restricts selected shell operations but provides no general security boundary.

*If a background service needs file access only, grant the service identity access to its working directory and test the job without a root login.*

## SSH Hardening

Secure remote access starts in **/etc/ssh/sshd_config**:

```
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
AllowGroups sshusers
Ciphers chacha20-poly1305@openssh.com,aes256-gcm@openssh.com
```

Generate a key pair and install the public key:

```bash
ssh-keygen -t ed25519 -C "alice@workstation"
ssh-copy-id alice@server          # appends to ~/.ssh/authorized_keys
sudo systemctl restart sshd
```

*Keep an active SSH session open while you change sshd_config, so a mistake does not lock you out.*

### Restrict remote features

**SSH keys** prove possession of a private key. A password authenticates through a shared secret. An **SSH agent** performs signing for a client. Restrict agent forwarding, SSH tunneling and X forwarding to documented needs. When **`AllowUsers`** and **`AllowGroups`** both apply, check both lists.

**Policy check.** A transfer account needs no graphical session. In the effective OpenSSH server settings, **`X11Forwarding no`** disables forwarding of X applications. Check **`AllowTcpForwarding`** separately for TCP tunnels through SSH. Review shell access independently before treating a forwarding restriction as isolation.

For a **file transfer account**, restrict the session to SFTP, use a properly owned chroot directory and keep writable uploads in a child directory. Prefer encrypted access over Telnet, plain FTP or TFTP. **fail2ban** responds to matching log events with temporary restrictions. Check recovery access and false positives.

**Boot check.** UEFI Secure Boot verifies trusted boot components. Review unused filesystem drivers separately and confirm recovery media requirements before disabling any driver.

## SELinux and AppArmor

These are **mandatory access control** systems that confine processes beyond standard permissions.

**SELinux** (Red Hat family) labels files and processes with contexts and enforces policy. The last two commands below change policy and belong only in a disposable lab after you confirm the service needs the access:

```bash
getenforce                 # Enforcing, Permissive, or Disabled
ls -Z /var/www/html        # show file contexts
sudo restorecon -Rv /var/www/html   # reset contexts to policy
sudo semanage port -a -t http_port_t -p tcp 8080
sudo setsebool -P httpd_can_network_connect on
```

When a service fails under SELinux, leave enforcement enabled while you inspect the denial. Check the path label, process domain, expected policy, and service configuration. Restore a known-good file context when the label is wrong. A temporary permissive test belongs only in an isolated lab with a rollback plan. Do not disable enforcement as a routine fix.

```bash
sudo ausearch -m avc -ts recent   # inspect the denial and its timestamp
```

If the service needs new policy, review the minimal proposed rule with the security owner and test it in a disposable environment before loading a module. A generated `audit2allow` rule grants access and should never be loaded without review.

**AppArmor** (Debian/Ubuntu) uses path-based profiles:

```bash
sudo aa-status
sudo aa-enforce /etc/apparmor.d/usr.sbin.nginx
sudo aa-complain /etc/apparmor.d/usr.sbin.nginx   # log only, do not block
```

Restore the enforcing state after any approved, temporary permissive test. Record the original state and the test result.

### Interpret SELinux evidence

**Enforcing** blocks forbidden access. **Permissive** logs denials without blocking them. **Disabled** leaves SELinux policy inactive. **`setenforce`** switches an active system between enforcing and permissive modes. **`getsebool`** reads policy switches and **`sealert`** helps interpret recorded denials.

*If a label correction disappears after relabeling, check the persistent file context mapping.* **`chcon`** changes a current label. An approved **`semanage fcontext`** mapping supplies the expected label for **`restorecon`**.

**Choose a label repair before a policy change (3.3).** An enforcing lab host records a denied read by an Apache worker in the `httpd_t` domain. The object at `/var/www/html/index.html` has type `user_home_t`. The approved file-context mapping expects `httpd_sys_content_t`, and ordinary file permissions already allow the read. Should you load a rule proposed by `audit2allow`?

Restore the expected label and repeat the same request with enforcement enabled. Expect the file to load without a new denial for that read. Compare the denial timestamp with the retest time so an old record does not look like a current failure. Keep the existing policy if the corrected label resolves the problem. [Red Hat SELinux troubleshooting](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/using_selinux/troubleshooting-problems-related-to-selinux_using-selinux)

## Host Firewalls

Control traffic at the host with one of three tools.

**firewalld** uses zones and services:

```bash
sudo firewall-cmd --get-active-zones
sudo firewall-cmd --permanent --add-service=https
sudo firewall-cmd --permanent --add-port=8080/tcp
sudo firewall-cmd --reload
```

**nftables** is the modern packet filter:

```bash
sudo nft list ruleset
sudo nft add rule inet filter input tcp dport 22 accept
```

**iptables** remains common on older systems:

```bash
sudo iptables -A INPUT -p tcp --dport 22 -j ACCEPT
sudo iptables -L -n -v
```

### Check a firewall change (3.2)

A service works until the firewall reloads. **Compare runtime and permanent rules** for the zone assigned to the incoming interface. Runtime settings govern current traffic. Reloading firewalld replaces runtime settings with permanent configuration.

- **Named services** group ports and protocols. A direct port rule describes a specific transport endpoint. Rich rules add conditions such as source networks and logging.
- **Uncomplicated Firewall (UFW)** accepts port rules and application profiles. Inspect the profile’s actual ports before approving access.
- **Netfilter** supplies kernel packet handling. The **`ipset`** utility groups addresses for matching in compatible rules. Check which firewall manager owns the active policy.
- **`net.ipv4.ip_forward`** controls IPv4 forwarding. Network address translation changes packet addresses or ports. Routing and filtering still govern delivery.

*Test one intended client and one excluded client against the disposable service before and after reload.* If access changes after reload, compare the effective zone, service definition and saved rules before widening access.

## Logging and Auditing

Centralize and review logs to catch attacks.

```bash
journalctl -p err -b               # errors since boot
journalctl -u sshd --since today   # one service
```

**rsyslog** writes to **/var/log/**, and **auditd** records security events for compliance:

```bash
sudo auditctl -w /etc/passwd -p wa -k passwd_changes   # watch a file
sudo ausearch -k passwd_changes                        # search by key
sudo aureport --summary
```

### Finding Risky Files

Audit for the file conditions attackers abuse:

```bash
find / -perm -4000 -type f 2>/dev/null     # SUID binaries
find / -perm -2000 -type f 2>/dev/null     # SGID binaries
find / -perm -0002 -type f 2>/dev/null     # world-writable files
```

*Compare the SUID list against a known-good baseline, since a new SUID root binary is a strong sign of compromise.*

## Encryption: OpenSSL and gpg

Generate a private key, a certificate signing request, and a self-signed certificate with **OpenSSL**:

```bash
openssl genrsa -out server.key 4096
openssl req -new -key server.key -out server.csr
openssl x509 -req -days 365 -in server.csr -signkey server.key -out server.crt
```

Encrypt files and verify package signatures with **gpg**:

```bash
gpg -c secret.txt                 # symmetric encryption with a passphrase
gpg -e -r alice@example.com doc   # asymmetric, for a recipient
gpg -d secret.txt.gpg             # decrypt
gpg --verify package.sig package  # confirm a signature
```

## Connect identity and firewall concepts to observed behavior (3.1–3.3)

SSSD and Winbind provide client-side integration with remote identity services. LDAP is a directory access protocol. Kerberos provides ticket-based authentication. A deployment can use these pieces together, but one does not replace the others. Trace the client, resolver, directory, authentication service, and group lookup path.

A stateless firewall evaluates each packet against rules without tracking a connection. A stateful firewall tracks connection state. DNAT changes a destination address, SNAT changes a source address, and PAT maps multiple flows through transport-layer ports. Forwarding controls whether the host routes traffic between interfaces. Record both the translation rule and the route/forwarding decision.

LUKS2 protects block-device data at rest. TLS protects data in transit between endpoints. A hash provides an integrity fingerprint but not keyed authentication. HMAC combines a secret key and hash function to authenticate a message. Linux vendors may backport security fixes without changing the upstream-looking version string, so check the distribution advisory and package changelog. OpenSCAP evaluates system compliance against a profile; CIS Benchmarks provide configuration guidance; AIDE detects file integrity changes. These tools provide different evidence.

Before restricting remote access, confirm an independent console path, membership in the approved `sshusers` group, and a fresh key-based login from the intended client. Keep the existing session until the new path works. A configuration line alone does not prove that the account can reconnect.

### Add MFA to Linux access control

MFA combines independent factor types: something you know, have, or are. Two passwords remain one factor type. Apply MFA to privileged and remote sign-ins where the identity system supports it, protect recovery methods, and document tightly scoped exceptions for service accounts. Test a normal sign-in and recovery path before enforcing a policy broadly.

## Choose data protection (3.5)

A lost laptop and an untrusted web certificate require different controls.

| Exposure | Protection and limit |
|---|---|
| **Offline storage** | LUKS2 protects a block device. Argon2 derives key material from a passphrase in supported key slots. A mounted volume still needs file permissions. |
| **Exported files** | GPG protects a file beyond the original disk. Confirm the recipient identity and recovery path before transfer. |
| **Network traffic** | WireGuard protects traffic between tunnel peers. Applications using OpenSSL or LibreSSL still need appropriate TLS versions and certificate validation. |
| **Changed content** | Compare a SHA-256 digest with a trusted reference. Use HMAC when producer and verifier share a secret and need message authentication. |

**Certificate check.** Treat the self-signed example above as an isolated exercise. For a public service, choose a no-cost or commercial issuer trusted by intended clients. Check the name, dates, intermediate chain and trusted root. *Retire obsolete protocols and weak algorithms after testing supported clients against the replacement policy.*

**Read three client results (3.5).** A lab server accepts TLS 1.3 only. The client trusts the lab certificate, which lists `lab.example.test` as a DNS name. For each probe, keep certificate and hostname verification enabled.

| Probe | Expected evidence |
|---|---|
| TLS 1.3 client checks `lab.example.test` | The handshake succeeds and reports TLS 1.3. |
| TLS 1.3 client checks `other.example.test` | The client rejects the hostname even though it trusts the certificate. |
| TLS 1.2-only client checks `lab.example.test` | The endpoints share no permitted protocol version. The handshake fails before the certificate name is verified. |

Record the negotiated version or exact error. Update the incompatible client for the version failure. Check the intended name and certificate assignment for the hostname failure. [OpenSSL client manual](https://docs.openssl.org/3.5/man1/openssl-s_client/)

## Review an audit finding (3.6)

A scanner flags an old package version. Record the **CVE identifier** for the vulnerability and **CVSS score** for technical severity. Compare the installed distribution release with the vendor’s fixed build. Review service exposure separately. A backported patch addresses the vulnerability while a configuration error might still expose an unintended service.

1. **Validate the source.** Check repository trust, package signature and software supply chain records. Compare installed files with trusted package records. A valid package signature alone says nothing about subsequent edits.
2. **Correlate findings.** Compare existing port inventory and protocol analyzer reports with approved services. Review anti-malware alerts, **rkhunter** findings and unexpected integrity changes as possible indicators of compromise. Preserve evidence and follow the response plan.
3. **Check notices.** **`/etc/issue`** supplies a local pre-login notice. **`/etc/issue.net`** serves remote services configured to use the file. **`/etc/motd`** supplies a post-login message where enabled.
4. **Plan retirement.** File overwrites with **`shred`**, block copies with **`dd`** and destructive write tests with **`badblocks`** provide no general assurance across flash remapping, snapshots or backups. Use the approved media-specific sanitization method. Cryptographic erasure requires prior encryption and control of every recoverable key copy.

*Close the finding only after recording the fixed build, effective service configuration and verification evidence.*

### Reconcile three security audit reports (3.6) {#reconcile-three-security-audit-reports}

A change record says a Linux web service was patched. A vulnerability report still shows an old version. Use the supplied records to decide which findings to close. The records refer to the same fictional asset, and the times are UTC.

| Record | Supplied evidence |
|---|---|
| Approved access policy SEC-41 | The management listener must accept connections from the admin network only. The public status endpoint must remain reachable from the application network. |
| Vulnerability scanner report VA-12 | At 10:17, a banner-only check flags the upstream version and reports a CVSS base score of 8.1. The report contains no package release or process build information. |
| Distribution advisory and package read-back PK-6 | The advisory identifies build B6 as the fixed distribution release with a backported patch. The 10:18 package read-back shows B6 installed on this asset. |
| Running service read-back RUN-4 | At 10:19, the active worker still reports build B5. The change ticket records no reload or restart. |
| Port scanner and protocol analyzer reports NET-11 and NET-12 | At 10:20, the port report shows the management listener reachable from the application network. A capture from the same observation point shows a completed TCP handshake to that listener. The capture contains no application authentication result. |

Write two findings, one for **the active worker** and one for **management exposure**. For each, cite the controlling record, assign an owner, and specify a retest. Explain which conclusions the banner report and packet capture support.

| Finding | Worked decision | Verification to close |
|---|---|---|
| Worker still runs the earlier build | Keep the patch finding open. PK-6 verifies installation of the backport. RUN-4 identifies B5 as the active worker, which is outside the advisory's verified fix. VA-12 gives a version clue and a technical severity score. Use the score to prioritize review and the package and worker records to verify fix status. | Have the service owner reload or restart under the change plan. Verify that every active worker reports B6 or a later release covered by the advisory. Confirm the application network still reaches the public status endpoint. |
| Management listener is reachable from the wrong network | File a separate access-policy finding with the network owner. NET-11 and NET-12 establish TCP reachability from the application network at the stated time. They provide no evidence of a successful sign-in or what an application user did. | Require the management listener to be unreachable from the application network and reachable from the authorized admin network. Confirm the approved public status path still works. Save the observation point and retest time with each result. |

Score your work by checking for two separate findings, the decisive evidence for each, and a retest that includes both a denied and an allowed path. Keep a finding open if its read-back still fails. Use the [official Linux+ objectives, version 5.0](https://lecbyo.files.cmp.optimizely.com/download/90b9ac985c0e11f0b004a2a93c999a21) to review CVEs, CVSS, backporting, service misconfiguration, port scanners, and protocol analyzers.

### Decide whether to accept a media sanitization record (3.6)

An organization plans to transfer an SSD out of its custody. The asset record identifies `LAB-SSD-A`, whose contents also appear in a retained VM snapshot. The policy requires an approved purge process for the device and a separate disposition for the snapshot. Review the supplied records. No media commands are needed for this exercise.

| Supplied record | What the record supports | Disposition |
|---|---|---|
| `shred` completed on a file in the VM | The guest reported a file overwrite. The snapshot might still contain an older copy. | Keep the snapshot disposition open. |
| `badblocks -w` reported no errors | A destructive write-mode diagnostic completed. | A passing diagnostic supplies no evidence of an approved purge. |
| The `dd if=/dev/urandom` job completed writing its target | The program reported a write to its addressed target. The output supplies no check of SSD remapped areas or the retained snapshot. | Ask for the approved method for this device and its completion evidence. |
| Cryptographic erasure record, with a recoverable backup of the media encryption key | The retained key copy leaves a recovery path for encrypted data. | Keep the device disposition open. Review key recovery and encryption coverage with the custodian. |
| A purge certificate lists `LAB-SSD-B` | The certificate identifies a different device. | Reconcile the physical asset and certificate before transfer. |

**Expected decision.** Keep `LAB-SSD-A` in custody. To close the device record, match its serial number to the approved technique and verify successful completion without unresolved errors. Then have the responsible reviewer validate whether the method and result satisfy the required confidentiality level. Track the snapshot separately until its disposition is authorized and evidenced. [NIST media sanitization guidance, sections 4.5.1 and 4.5.2 and Appendix C](https://csrc.nist.gov/pubs/sp/800/88/r2/final) · [GNU shred manual](https://www.gnu.org/software/coreutils/manual/html_node/shred-invocation.html) · [badblocks manual](https://man7.org/linux/man-pages/man8/badblocks.8.html)

## Verify the Effective Rule, Policy and Audit Trail (3.2 to 3.4 and 3.6)

| Ticket | Read-back evidence |
|---|---|
| An approved firewall change disappears after reload | Check the active rules and the configuration that reloads. A named service may describe several ports or protocols. Compare the rule, zone and bound interface before persisting the change. |
| A service worker is allowed to perform one privileged task | Review the assigned identity and approved command scope. A password-free sudo rule changes the authentication requirement for the matched rule. A no-exec rule limits subprocess launching where supported. Verify expected permissions and use least privilege and service isolation for the actual boundary. |
| A file remains unreadable after a permission change | Compare ownership, mode and ACLs with the effective process identity. Examine the applicable mandatory policy separately. SELinux enforcing applies policy decisions, permissive records relevant denials without enforcing them, and disabled leaves SELinux policy inactive. |
| An account appears idle in a shared environment | Verify its owner, current duties, activity and recovery requirements before changing access. Limit services to their intended identities. Review compromised-credential findings using the approved check, without copying stored passwords or keys into public tools. |

Use the audit trail to confirm which approved source installed a package and which changes occurred later. Verify logging and retention before using a missing event as evidence. Document accepted exceptions, responsible owners and evidence of closure.

## Next Steps

With systems hardened, automate these controls in [Scripting, Containers, and Automation](/linux-plus/scripting-containers-automation/), and revisit the administration tasks in [Linux System Management](/linux-plus/linux-system-management/). When a security anomaly appears, [Linux Troubleshooting](/linux-plus/linux-troubleshooting/) shows you how to investigate.

Return to the [CompTIA Linux+ Course](/linux-plus-start/) and test yourself with the [CompTIA Linux+ Practice Test](/linux-plus-practice-test/).
