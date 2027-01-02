---
title: "CompTIA Network+ N10-009：网络工具、网关恢复与链路邻居"
date: 2023-07-29
toc: true
draft: false
description: "检查网关，并将交换机链路两端的 LLDP 记录与布线方案对照。"
genre: ["CompTIA Network+", "N10-009", "计算机网络", "认证课程"]
tags: ["CompTIA Network+", "N10-009", "网络工具", "网络实验", "网络故障排除", "备考"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: 一幅生动的卡通风格插图，展示一位网络专业人员自信地使用各种工具和命令来排查网络故障。
coverCaption: 提升您的网络故障排除技能！
lastmod: 2027-01-02
archive-genres: ["CompTIA Network+认证", "WiFi分析", "命令行实用程序", "带宽测试", "数据包捕获", "网络工具", "网络技术", "网络配置"]
archive-tags: ["arp", "hostname", "ipconfig", "iperf", "IP扫描器", "NetFlow分析器", "netstat", "nslookup", "ping", "route", "show config", "show interface", "show route", "telnet", "TFTP服务器", "traceroute", "WiFi分析器", "协议分析器", "带宽速度测试器", "文档与培训", "终端仿真器", "网络+认证", "网络软件工具", "设备配置", "路由表"]
---

{{< section-alias "点击这里返回网络课程页面" >}}

[点击这里返回网络+课程页面](/network-plus-start)

在网络领域，拥有合适的**网络软件工具**和**命令行工具**对于有效地排查和管理网络至关重要。无论您是准备CompTIA Network+认证考试，还是仅仅想提升您的网络技能，了解这些工具和命令都是必不可少的。本文将探讨每位网络专业人员都应熟悉的关键网络软件工具和命令行工具。

## 介绍

网络专业人员依赖各种软件工具和命令行实用程序来诊断网络问题、分析网络流量和配置网络设备。这些工具有助于监控网络性能、识别瓶颈并确保网络顺畅运行。让我们深入了解一些行业中广泛使用的最重要的网络软件工具和命令行工具。

______

## 网络软件工具

| 工具/命令 | 描述 |
|--------------|-------------|
| **WiFi分析器** | WiFi分析器是一种用于检查和优化无线网络的工具。它提供有关附近接入点、信号强度、频道干扰及其他相关指标的详细信息。通过使用WiFi分析器，网络管理员可以识别无线网络的最佳频道，检测干扰源，并优化WiFi性能。 |
| **协议分析器 / 数据包捕获** | 协议分析器（也称为数据包捕获工具）用于捕获和分析网络流量的包级数据。它允许网络专业人员检查单个网络数据包，分析协议，排查网络问题，并执行网络安全评估。流行的协议分析器包括Wireshark和tcpdump，它们提供了丰富的捕获和分析网络数据包的功能。 |
| **带宽速度测试器** | 带宽速度测试器用于测量互联网连接的速度和质量。它有助于评估网络性能并识别潜在的带宽限制。常用的工具如Ookla Speedtest和Fast.com，用于测量上传和下载速度、延迟及其他网络性能指标。 |
| **端口扫描器** | 端口扫描器是一种网络工具，用于发现目标系统上的开放端口。它使网络管理员能够通过识别可能易受攻击的开放端口来评估网络安全。Nmap是一款流行且强大的端口扫描工具，可以扫描开放端口，检测运行在这些端口上的服务，并提供潜在漏洞的信息。 |
| **简单文件传输协议（TFTP）服务器** | 简单文件传输协议（TFTP）服务器允许网络设备之间轻松传输文件。它通常用于传输配置文件、固件更新及其他网络相关文件。Tftpd32和SolarWinds TFTP服务器是广泛使用的TFTP服务器软件。 |
| **NetFlow分析器** | NetFlow分析器收集并分析来自网络设备的流量数据，以提供网络流量模式、带宽使用和应用性能的洞察。它们有助于网络监控、容量规划和故障排除。SolarWinds NetFlow Traffic Analyzer和PRTG Network Monitor等工具提供全面的NetFlow分析功能。 |
| **终端仿真器** | 终端仿真器允许网络专业人员使用命令行界面（CLI）访问和管理远程设备。它提供基于文本的界面，用于配置和排查网络设备。流行的终端仿真器包括PuTTY（适用于Windows）和Terminal（macOS和Linux内置）。 |
| **IP扫描器** | IP扫描器用于发现网络上活动的主机和设备。它扫描一系列IP地址以识别当前在线的设备。Advanced IP Scanner和Angry IP Scanner是流行的IP扫描工具，提供有关发现设备的信息，如IP地址、MAC地址和开放端口。 |

### 选择设备部署所需的传输方式（目标 1.4）

旧接入点通过 TFTP 读取可公开的启动映像。在获准的抓包中，初始请求发往 UDP 69 端口，而服务器从为本次传输选择的端口应答。TFTP 不提供用户身份验证或加密。将此例外限制为部署网络的只读访问。通过经过身份验证的加密服务传输含凭据的配置。批准变更前，核对预期映像并确认其他网络的访问请求被拒绝。 [TFTP 规范 RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## 命令行工具

| 工具/命令 | 描述 |
|--------------|-------------|
| **Ping** | ping 命令是基本的网络故障排除工具，用于测试设备之间的连通性。它向目标 IP 地址发送 ICMP 回显请求消息，并等待 ICMP 回显应答。通过分析 ping 响应时间和成功率，网络管理员可以判断设备是否可达并评估网络延迟。 |
| **ipconfig / ifconfig / ip** | Windows 上的 ipconfig 命令、Linux 和 macOS 上的 ifconfig 命令，以及现代 Linux 发行版上的 ip 命令用于查看和配置设备上的网络接口。它们提供有关 IP 地址、子网掩码、默认网关及其他网络接口参数的信息。 |
| **nslookup / dig** | Windows 上的 nslookup 命令和 Linux 及 macOS 上的 dig 命令用于查询 DNS（域名系统）服务器，检索域名、IP 地址及其他 DNS 记录的信息。这些命令有助于排查 DNS 问题和验证 DNS 配置。 |
| **traceroute / tracert** | Linux 和 macOS 上的 traceroute 命令以及 Windows 上的 tracert 命令用于追踪数据包从源设备到目标设备的路径。它显示中间路由器及其响应时间，帮助网络管理员识别网络延迟和路由问题。 |
| **arp** | arp 命令显示和修改地址解析协议（ARP）缓存，该缓存将 IP 地址映射到本地网络上的 MAC 地址。它有助于排查网络连接问题和解决 MAC 地址冲突。 |
| **netstat** | netstat 命令提供有关设备上的网络连接、监听端口和网络统计信息。它有助于监控网络活动、识别开放端口和排查网络问题。 |
| **hostname** | hostname 命令显示设备的主机名。它有助于识别网络中的设备，并可用于各种网络管理任务。 |
| **route** | route 命令用于查看和修改设备上的路由表。它显示 IP 路由表，其中包含网络目的地及其关联的下一跳路由器信息。该命令对于排查网络路由问题和配置静态路由至关重要。 |
| **telnet** | telnet 命令允许网络专业人员与远程设备建立命令行会话。它常用于远程管理、配置和排查网络设备。 |
| **tcpdump** | tcpdump 命令是 Linux 和 macOS 上强大的数据包捕获工具。它捕获网络数据包，允许对网络流量进行详细分析。tcpdump 提供丰富的过滤选项，可聚焦特定协议或网络条件。 |
| **nmap** | Nmap 是多功能的网络扫描工具，用于主机发现、服务枚举和漏洞检测。它可以扫描大型网络，提供有关发现的主机、开放端口和运行服务的详细信息。 |


______

## 基本网络平台命令

除了前面提到的命令行工具外，网络管理员还经常使用特定平台的命令来管理和排查网络设备。以下是一些常用的基本网络平台命令：

| 工具/命令 | 描述 |
|--------------|-------------|
| **`show interface`** | `show interface` 命令显示设备上网络接口的详细信息。它提供每个接口的统计数据、配置参数和运行状态。该命令有助于诊断接口相关问题和监控接口性能。 |
| **`show config`** | `show config` 命令用于查看网络设备的配置。它显示运行配置，包括接口设置、路由协议、访问控制列表（ACL）及其他设备特定配置。网络管理员常用此命令验证设备配置和排查配置相关问题。 |
| **`show route`** | `show route` 命令显示网络设备的路由表。它展示设备学习到的路由及其关联的下一跳路由器。网络管理员依赖此命令验证路由信息、排查路由问题并确保数据包正确转发。 |

**配置检查（5.5）。** 表中的 `show config` 随平台而异。在 Cisco IOS 上，用 `show running-config` 查看当前运行配置，用 `show startup-config` 查看已保存的启动配置。两者的差异能解释为何重启后某项更改会丢失。

**交换机检查（5.5）。** 考试目标列出 `show mac-address-table`，许多 Cisco 交换机使用 `show mac address-table`。将学到的 MAC 地址、VLAN 和端口与 `show vlan` 显示的接入端口归属进行核对。如果工作站应在 VLAN 30，而两处均显示接入端口属于 VLAN 20，请先检查端口分配，再考虑更改工作站的 IP 设置。

______

## 使用网络软件工具和命令时的注意事项

虽然网络软件工具和命令行实用程序是网络专业人员的重要资源，但需要注意以下几点：

### 设备配置审查

在使用网络软件工具和命令之前，确保您拥有管理设备所需的权限和访问权。审查设备配置并理解所执行的任何更改或命令可能产生的影响至关重要。

### 路由表

在分析网络流量或排查路由问题时，了解网络设备的路由表非常重要。路由表决定了网络中数据包的转发路径，准确且最新的路由信息对于有效的网络管理至关重要。

### 文档和培训

网络软件工具和命令行实用程序通常配有丰富的文档和培训资源。利用这些资源熟悉所用工具的功能和能力。CompTIA Network+ 考试考生可以参考官方的 CompTIA Network+ 考试目标和学习资料，深入了解网络工具和命令。

## 可重复的网络服务诊断流程

1. 核对接口状态与分配的地址。 (`ipconfig /all`, `ip addr`)
2. 测试本地网关。 (`ping <gateway-address>`)
3. 直接测试获准的 IP 目标，无需解析域名。 (`ping <approved-test-address>`)
4. 向已知解析器查询名称，将 DNS 回答与预期结果比对。 (`nslookup example.com`, `dig example.com`)
5. 查看路由表并追踪路径。 (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. 查明哪些进程正在监听本地端口。 (`netstat -ano`, `ss -tulpn`)
7. 捕获数据包前先确定问题和范围。 (Wireshark, `tcpdump`)

## 按问题选择工具

| 要回答的问题 | 首选工具 | 后续核对 |
|---|---|---|
| **主机的本地设置是否正确？** | `ipconfig`, `ip`, `ifconfig` | 将地址、前缀、网关和 DNS 与网络规划核对。 |
| **是否有通往目的地的路由？** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | 检查匹配的前缀和下一跳。跟踪路径以观察哪些跳点有响应。 |
| **DNS 是否响应？** | `nslookup`, `dig` | 查询已知的解析器，并与权威服务器的应答比较。 |
| **哪个服务正在本地监听？** | `netstat`, `ss` | 将端口与进程对应起来，并确认服务负责人。 |
| **哪些数据包通过了接口？** | Wireshark, `tcpdump` | 将简短的抓包保存为 pcapng 格式，并记录过滤条件。 |
| **哪些主机对外提供该服务？** | Nmap | 仅检查已获授权的系统。 |

第三跳没有响应，第四跳和目的端却有响应。本记录中的转发继续进行。部分路由器会限制 ICMP 响应。报告故障前先验证服务本身。 [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft 的 `nslookup` 命令参考](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft 的 `netstat` 命令参考](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Nmap 官方手册](https://nmap.org/book/man.html). 记录观察时间、接口、源地址、目标、命令及结果。

______

## 结论

网络软件工具和命令行实用程序在网络故障排除、分析和配置中发挥着重要作用。通过探索和理解这些工具，网络专业人员能够高效管理和维护网络，确保最佳性能和可靠性。无论您是准备 CompTIA Network+ 认证考试，还是希望提升网络技能，掌握这些工具都将助力您的网络之旅。

## 参考文献

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow 流量分析器](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG 网络监控](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [高级 IP 扫描器](https://www.advanced-ip-scanner.com/)
- [Angry IP 扫描器](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [SolarWinds TFTP 服务器](https://www.solarwinds.com/free-tools/free-tftp-server)
- [CompTIA Network+ 考试目标](https://www.comptia.org/certifications/network)
- [Windows 命令参考: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Windows 命令参考: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Nmap 官方手册](https://nmap.org/book/man.html)
- [CompTIA Network+ N10-009 现行考试目标，第 6.0 版（PDF）](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## 比较邻居发现协议（目标 5.5）

LLDP 是 IEEE 制定的、与厂商无关的链路层发现协议。CDP 是 Cisco 专有的发现协议。启用后，两者都会向相邻设备通告设备标识、端口和功能。选择两端均支持的协议，核对本地端口与邻居端口的对应关系。在不可信网段启用发现功能前，先落实相关策略。

### 从链路两端核实上行连接 {#verify-uplink-neighbor}

获批的布线记录显示交换机 A 连接交换机 B。上行链路的最新 LLDP 记录显示交换机 C，而交换机 C 在对应端口上也报告了交换机 A。把两端的本地接口和通告的远端端口标识与布线记录对照。旧的邻居条目或单侧端口标签提供的证据更弱。

记录拓扑不一致，并请网络负责人先追踪获批的线缆，再决定是否改动。修正后，确认两台交换机都报告预期的邻居和端口。[Cisco 的 LLDP 监控参考](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## 解读供电和地址解析信息（目标 5.5）

**供电检查。** 支持相关功能的 PoE 交换机通过 `show power` 系列命令报告供电情况。例如，Cisco Catalyst 上的 `show power inline` 会显示总功率预算、用量和端口状态。假设预算为 120 W，已分配 110 W。新接入点申请 15 W，比剩余的 10 W 多 5 W。先检查单端口上限和拒绝供电的原因，再判断线缆是否有问题。

**邻居检查。** 在支持 `show arp` 的路由器上，逐项核对 IPv4 地址、硬件地址和本地接口。PC-A 通过 R1 访问 SRV1 后，PC-A 应已解析出本地网关的 MAC 地址。R1 在直连的服务器 VLAN 上解析服务器地址。通信前缺少表项说明不了多少问题。尝试一次获准的连接后再检查。

如果模拟器不支持 PoE，请用以上数值练习解读数据。将计算结果与实际观察到的设备输出分开标注。

### 为单向故障选择证据（目标 5.5）

监控图上只有请求，没有响应。服务负责人却报告事务成功。判断丢包前，先检查观测点。

| 问题 | 适用证据 |
|---|---|
| 监控设备是否记录了两个方向？ | 将交换机的镜像源端口和方向与文档中的路径对照。即使生产流量转发正常，镜像目的端口过载也会丢失复制的包。 |
| 链路是否有专用流量副本？ | 网络测试接入点（TAP）复制流量供分析。有些设备把两个方向的流量分别送到不同输出口。请在获准的监控记录中核对两路输入。 |
| 线缆是否接到预期插座？ | 用音频信号发生器和探头识别线路，用线缆测试仪核对线序。两者都无法检测无线电干扰。 |
| 无线信道是否繁忙？ | Wi-Fi 分析仪显示附近的网络、信道和信号强度。请与接入点的空口占用时间计数器对照。测速工具测量所选路径的吞吐量。 |

**判断。** 本例中的监控设备只记录了请求方向。记下监控缺口，再将获准的双向样本与应用日志中的同一笔事务对照。只保留授权范围内的样本数据。

## 后续学习 {#next-steps}

接着阅读《[常见网络问题排查 (英文)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/)》，然后返回[Network+ 课程](/network-plus-start/)。

## 递进实验第 26 站：网络工具

在隔离的模拟器副本中打开[共享拓扑](/network-plus-start/#渐进式-n10-009-实验)。保存 `26-before`。

**目标与任务。** 建立使用 UTC 时间的证据文件夹。记录地址、邻居缓存、路由、DNS、套接字和路径测试。加入一个获准的流量样本与给定的 SRV1 结果。写明平台、命令、预期结果、观察结果与解释。

### 预期证据 {#expected-evidence}

保存能够支持各项检查结果的命令输出、数据包、计数器或图表。将观测结果与拓扑及地址规划对照。更改实验环境之前，先解释每处差异。

### 故障与恢复

为 PC-A 设置错误的默认网关。分别检查本地链路、路由、DNS 和服务。恢复网关，重新测试服务，然后停止捕获。

### 交付要求与通过标准

提交 **`26-tool-transcript.txt`**，包括目标、节点、风险、回滚、变更前证据、故障证据、恢复证据和清理结果。

**通过：** 用实验范围内的检查结果说明诊断。 列出执行的命令，指出支持诊断的具体记录。恢复后重复服务测试，并记录结果。

[上一站（英语）](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [下一站](/network-plus/network-troubleshooting-methodology/)

### 可复现步骤

在 Packet Tracer 的 PC-A 命令提示符中运行 `ipconfig /all`、`arp -a`、`ping 10.10.30.10`、`tracert 198.51.100.1` 和 `nslookup app.lab.example`。在路由器和交换机上使用共享拓扑中的 `show` 命令。在**模拟模式**下记录数据包。给定的 `10.10.30.10 tcp/80 open http` 描述观察到的服务。确认漏洞还需要独立的证据。

### 考试参考

- [CompTIA Network+ N10-009 考试目标](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [现行 N10-009 考试目标第 6.0 版（PDF）](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
