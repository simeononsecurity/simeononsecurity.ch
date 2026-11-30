---
title: "SSH指南：安全远程访问、密钥与文件传输"
date: 2023-06-14
lastmod: 2026-11-29
toc: true
draft: false
description: "了解SSH的作用、密钥创建、主机密钥验证、文件传输，以及客户端和服务器设置管理。"
tags: ["SSH", "Secure Shell", "远程访问", "远程管理", "加密", "身份验证", "数据完整性", "可移植性", "文件传输", "SCP", "SFTP", "SSH密钥", "Ed25519", "SSH配置", "已知主机", "网络协议", "远程命令执行", "OpenSSH", "双因素身份验证", "公钥密码学", "IP地址", "域名", "终端", "命令提示符", "安全", "系统管理员", "开发者", "身份验证方法", "隧道"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_securely_connecting.webp"
coverAlt: "插图展示一位用户通过SSH安全连接到服务器。"
coverCaption: ""
---

**什么是SSH，如何使用SSH？**

**SSH**（Secure Shell）是一种网络协议，用于加密远程登录、执行命令、端口转发和文件传输。SSH客户端通过不可信网络连接到SSH服务器。服务器使用主机密钥证明自身身份，随后用户通过密码、公钥或其他已配置的方法进行身份验证。

[OpenBSD `ssh(1)`手册](https://man.openbsd.org/ssh)将客户端描述为在不可信主机之间进行安全加密通信的工具。本指南介绍**OpenSSH**，即许多Linux、macOS、BSD和Windows系统使用的实现。

{{< youtube id="Atbl7D_yPug" enable="true" >}}

**难度：** 入门。 **时长：** 15分钟。

## 要点

- SSH会先检查服务器主机密钥，再验证用户身份。
- 对新用户，使用口令短语保护的Ed25519密钥是推荐的起点。
- 使用`ssh`执行远程命令，使用`scp`复制文件，使用`sftp`进行交互式传输。
- 禁用密码身份验证前，先在独立会话中测试新密钥。

## 开始前

- 在本地计算机上安装OpenSSH客户端。
- 获取远程主机名或IP地址、账户名、SSH端口和获准的身份验证方式。
- 从可信控制台、管理员记录或其他独立来源获取服务器主机密钥指纹。
- 安装公钥或修改服务器设置时，保留现有密码登录或本地控制台会话，以便恢复访问。

本指南中的Shell命令在Linux、macOS、BSD或兼容环境中使用POSIX语法。Windows版OpenSSH用户应针对PowerShell或WSL调整文件路径和权限命令。客户端命令在本地计算机运行。包括`sshd -t`在内的服务器命令，在可访问配置和主机密钥的SSH服务器上运行。

## SSH速览

| 任务 | 工具 | 结果 |
|------|------|------|
| **远程登录** | `ssh` | 打开Shell，或在远程主机执行命令 |
| **创建密钥** | `ssh-keygen` | 创建私钥及其对应的公钥 |
| **复制文件** | `scp` | 通过SSH连接复制文件 |
| **交互式传输** | `sftp` | 通过SFTP浏览和传输文件 |
| **客户端设置** | `~/.ssh/config` | 按主机保存连接选项 |
| **服务器设置** | `/etc/ssh/sshd_config` | 配置OpenSSH守护进程 |

*加密通道保护传输过程。你仍需核对目标、限制密钥权限，并检查每条远程命令。*

## SSH的优势

SSH将**主机身份验证**与**用户身份验证**分开。客户端检查服务器的主机密钥，也就是服务器的密码学身份。随后服务器验证用户密码、公钥或其他允许的方法。

1. **安全性**：SSH加密客户端与服务器之间的会话，保护凭据、命令和返回数据，使其在不可信网络中传输时免遭读取。

2. **身份验证**：SSH支持密码、公钥、keyboard-interactive以及服务器批准的其他方法。公钥身份验证将私钥保留在客户端，并在登录时证明用户拥有对应密钥。

3. **数据完整性**：SSH传输可防止消息被悄悄篡改。有效的加密会话仍依赖正确的主机密钥验证。

4. **可移植性**：Linux、macOS、BSD和Windows均有OpenSSH客户端和服务器。`ssh`、`scp`和`sftp`的基本工作流程可跨这些平台使用。

5. **灵活性**：SSH支持远程命令、文件传输、端口转发和其他连接功能。每项功能只用于获准的目的和已核实的目标。

| 身份验证方式 | 优点 | 运维权衡 |
|----------------|------|----------|
| **密码** | 熟悉且易于部署 | 容易遭受猜测攻击，也容易因凭据重复使用而受影响 |
| **公钥** | 私钥保留在客户端 | 需要规划密钥生命周期和恢复方式 |
| **带口令短语的公钥** | 私钥文件被复制时增加保护 | 需要输入口令短语或使用SSH代理 |
| **Keyboard-interactive或多因素身份验证（MFA）** | 增加由服务器控制的挑战 | 需要服务器和客户端支持 |

***交互式管理默认使用带口令短语保护的用户密钥。***

## 如何使用SSH

### 生成SSH密钥

使用公钥身份验证前，先创建SSH密钥对。密钥对包括远程账户使用的**公钥**和本地客户端使用的**私钥**。将公钥放入远程账户的`~/.ssh/authorized_keys`文件。私钥保留在客户端，并用口令短语保护。

1. 如果本地计算机没有**OpenSSH**，请先安装。参考操作系统的官方文档。

2. 打开终端或命令提示符，运行原有的RSA示例：

```shell

ssh-keygen -t rsa -b 4096

```

对于新用户密钥，在支持当前OpenSSH的系统上使用**Ed25519**：

```shell
ssh-keygen -t ed25519 -C "reader@example.com"
```

当前OpenBSD手册将Ed25519列为`ssh-keygen`未收到`-t`选项时的默认密钥类型。旧版系统或兼容性要求仍可能需要原有RSA命令。`-b`标志控制RSA密钥长度。Ed25519使用固定密钥长度。

3. 出现提示时输入文件名和强口令短语。只有当默认密钥用于目标账户时，才按Enter接受默认文件名。空口令短语无法保护被复制的私钥文件。

4. 系统会生成密钥对。公钥以`.pub`结尾。私钥没有扩展名，必须保密。

通过现有密码登录或本地控制台会话安装公钥。在具有`ssh-copy-id`的系统上运行：

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub username@remote_server_ip
```

Ed25519命令使用`~/.ssh/id_ed25519.pub`。保留的RSA命令会生成`~/.ssh/id_rsa.pub`，安装RSA密钥时应替换为该路径。如果没有`ssh-copy-id`，通过现有密码登录，在客户端运行：

```shell
cat ~/.ssh/id_ed25519.pub | ssh username@remote_server_ip 'umask 077 && mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys'
```

该命令会创建权限受限的远程`.ssh`目录，并追加一行公钥。确认远程`~/.ssh/authorized_keys`文件中包含目标密钥。该文件列出获准登录的公钥。如果只能通过本地控制台访问，则在控制台中添加同一行密钥，然后将`~/.ssh`模式设为`700`，将`authorized_keys`模式设为`600`。

如果选择RSA示例，后续所有`id_ed25519`路径都替换为`id_rsa`。

修改服务器身份验证设置前，打开新终端测试密钥：

```shell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -i ~/.ssh/id_ed25519 username@remote_server_ip
```

确认新会话打开的是目标账户。如果测试失败，保留现有会话用于恢复。

安装或审计公钥前检查其指纹：

```shell
ssh-keygen -l -f ~/.ssh/id_ed25519.pub
```

*不要将私钥粘贴到工单、聊天、Shell历史记录或远程命令中。怀疑密钥泄露时应更换私钥，并从所有获准账户中删除对应公钥。*

### 连接远程服务器

按以下步骤通过SSH连接远程服务器：

1. 获取远程服务器的**IP地址**或域名。

2. 打开终端或命令提示符，并使用以下命令启动SSH连接：

```shell
ssh username@remote_server_ip
```

将`username`替换为服务器上的用户名，将`remote_server_ip`替换为真实IP地址或域名。

3. 首次连接时，SSH会显示主机密钥警告。接受密钥前，将指纹与可信控制台、管理员记录或其他独立来源进行比较。客户端会将接受的主机密钥保存在`~/.ssh/known_hosts`中。

4. 出现提示时输入账户密码或所选私钥的口令短语。使用`-i`选定密钥：

```shell
ssh -i ~/.ssh/id_ed25519 username@remote_server_ip
```

5. 身份验证成功后，SSH会打开远程Shell。主机密钥发生变化时，应先调查原因再尝试登录。不要为了消除警告而绕过主机密钥检查。

使用以下命令查看已保存的已知主机指纹：

```shell
ssh-keygen -l -f ~/.ssh/known_hosts
```

### 使用SSH传输文件

SSH也支持安全文件传输。**SCP**通过SSH连接复制文件。**SFTP**提供交互式文件传输会话。

1. 在本地计算机上打开终端或命令提示符。

2. 使用以下命令将本地文件复制到远程服务器：

```shell

scp /path/to/local/file username@remote_server_ip:/path/to/remote/location

```

将`/path/to/local/file`替换为本地文件的实际路径和名称。也将`username@remote_server_ip:/path/to/remote/location`替换为适当的用户名、服务器和远程位置。

如果客户端配置没有选择目标密钥，可用`-i`指定某个私钥：

```shell
scp -i ~/.ssh/id_ed25519 /path/to/local/file username@remote_server_ip:/path/to/remote/location
```

3. 首次连接通常会显示主机真实性警告。继续前验证服务器指纹。

4. 出现提示时输入账户密码或所选私钥的口令短语。文件会通过SSH连接复制。

如需交互式SSH文件传输协议（SFTP）会话，使用：

```shell
sftp username@remote_server_ip
```

从OpenSSH 9.0起，`scp`默认使用SFTP。`-O`选项会选择旧版SCP协议，以兼容需要旧模式的服务器或文件名模式。除非有明确记录的兼容性需求，否则优先使用默认模式。

### 配置SSH

SSH配置文件可自定义客户端和服务器行为。服务器主配置文件通常是`/etc/ssh/sshd_config`。每个用户的客户端文件是`~/.ssh/config`。

创建客户端别名，让重复连接复用相同的已检查设置：

```sshconfig
Host lab-server
    HostName remote_server_ip
    User username
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

使用别名连接：

```shell
ssh lab-server
```

`IdentityFile`选择密钥。`IdentitiesOnly yes`会限制客户端只提供已配置的身份。保护客户端配置目录和文件：

```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

OpenSSH守护进程默认从`~/.ssh/authorized_keys`读取公钥。在服务器上应用配置更改前，使用以下命令检查守护进程配置语法和主机密钥可用性：

```shell
sshd -t
```

在服务器端以可读取服务器配置和主机密钥的权限运行此检查。它不会检查用户的授权密钥，也不能证明公钥登录可用。测试新密钥时保留现有会话。只有在独立会话中成功完成公钥登录且已有恢复途径后，才设置`PasswordAuthentication no`。

| 配置区域 | 文件或选项 | 检查问题 |
|----------|------------|----------|
| **客户端别名** | `~/.ssh/config` | 别名是否指向目标主机和用户？ |
| **客户端身份** | `IdentityFile` | 密钥是否属于目标账户？ |
| **身份选择** | `IdentitiesOnly` | 客户端是否只提供已检查的密钥？ |
| **服务器授权** | `~/.ssh/authorized_keys` | 每个密钥是否有负责人和删除计划？ |
| **密码备用方式** | `PasswordAuthentication` | 更改前是否有经过测试的恢复途径？ |

## SSH故障排查

从客户端解析后的配置和详细输出开始。这些检查可在不修改服务器设置的情况下发现错误的别名、用户、密钥和主机密钥文件路径：

```shell
ssh -G lab-server
ssh -vvv lab-server
```

密钥身份验证失败时，按以下顺序检查：

- **主机身份**：将显示的指纹与可信记录比较。
- **密钥对**：将本地公钥指纹与远程账户中安装的密钥指纹比较。
- **文件权限**：保护`~/.ssh`、`config`、私钥和`authorized_keys`，避免其他用户访问。
- **客户端选择**：检查解析后的配置中的`IdentityFile`和`IdentitiesOnly`。
- **服务器语法**：重新加载已修改的服务器配置前运行`sshd -t`。
- **恢复途径**：新登录成功前保留单独的管理会话。

连接失败时，将网络检查与身份验证检查分开：

- **名称解析**：使用操作系统的DNS工具测试主机名。只有通过可信来源确认后，才尝试服务器IP地址。
- **端口和防火墙**：使用已配置的SSH端口。确认服务器防火墙允许客户端网络。
- **连接被拒绝**：检查SSH守护进程是否运行，以及是否在预期地址和端口监听。
- **连接超时**：更换密钥前检查路由、安全组、主机防火墙和VPN访问。
- **服务器日志**：查看服务器的SSH守护进程日志，查找被拒绝的用户名、密钥或策略。
- **远程密钥权限**：确认账户拥有`~/.ssh`，`authorized_keys`权限受限，且上级主目录允许SSH读取路径。

## 结论

SSH是用于远程访问和管理服务器及计算机的安全协议。加密、主机密钥检查、身份验证方法和文件传输工具可供管理员、开发者和其他获准用户使用。

从口令短语保护的密钥开始，验证服务器指纹，为每台主机使用独立客户端别名，并在修改服务器时保留恢复会话。这样可建立可重复的SSH流程，而不会把加密误当作访问控制的替代品。

下一步可阅读[Linux加固指南](/articles/dos-and-donts-for-hardening-linux/)，了解主机层控制措施。要实现可重复的管理流程，请参阅[Ansible入门](/articles/ansible-for-beginners/)及其基于SSH的连接流程。

______

## 后续步骤

- 将示例主机名、用户名和路径替换为已针对你环境检查过的值。
- 在管理记录中登记主机密钥指纹及密钥负责人。
- 更改密码或防火墙设置前，测试第二个管理登录。
- 将SSH配置审查纳入系统加固和自动化流程。

## 参考资料

- [维基百科上的SSH](https://en.wikipedia.org/wiki/Secure_Shell)
- [SCP文档](https://man.openbsd.org/scp)
- [SSH配置文件文档](https://man.openbsd.org/sshd_config)
- [OpenSSH `ssh-keygen(1)`手册](https://man.openbsd.org/ssh-keygen)
- [OpenSSH `ssh(1)`手册](https://man.openbsd.org/ssh)
- [OpenSSH `ssh_config(5)`手册](https://man.openbsd.org/ssh_config)
- [OpenSSH `sshd(8)`手册](https://man.openbsd.org/sshd)
- [OpenSSH发布说明](https://www.openssh.org/releasenotes.html)
