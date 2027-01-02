---
title: "CompTIA Network+ N10-009 课程与网络故障排除实验"
date: 2023-07-28
toc: true
draft: false
description: "通过分阶段实验、三故障实操考核、给定的命令记录和 IPv6 返回路径练习，掌握 N10-009 故障排查。"
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "网络", "认证课程"]
tags: ["CompTIA Network+", "N10-009", "网络实验", "网络概念", "网络实施", "网络运维", "网络安全", "网络故障排除", "备考"]
course_landing: true
course_keywords: ["网络故障排除"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "一幅卡通插画，人物手持 Network+ 认证徽章，四周环绕网络设备与线缆，代表 Network+ 精通课程。"
coverCaption: "助力你的网络职业生涯"
---

**N10-009 考试包含五个知识域。** 预约考试前，请用官方考试目标逐项核对每个主题。本课程是学习指南，不能替代有监督的配置练习。

| 知识域 | 权重 | 学习重点 |
|---|---:|---|
| **网络概念** | 23% | 协议、编址、端口与架构 |
| **网络实施** | 20% | 路由、交换、无线与物理安装 |
| **网络运维** | 19% | 监控、文档、服务与恢复 |
| **网络安全** | 14% | 访问控制、分段、加固与威胁 |
| **网络故障排除** | 24% | 方法、故障隔离、工具与证据 |

## 学习资源

请查阅[N10-009 第 6.0 版目标（PDF）](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)确认现行主题名称。下方的 AzureEdge 链接指向旧版 4.0。

- [通过 CompTIA 考试的技巧](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Network+ 练习测试](/network-plus-practice-test/)
- [官方 Network+ N10-009 考试目标](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Professor Messer 的 Network+ 视频](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [更多学习资源](/recommendations/learning_resources/)

## 知识域 1：网络概念（23%）

{{< figure src="networking-fundamentals-osi-model.webp" alt="一张信息图，展示互连的网络节点，说明 OSI 模型各层及其功能。每层用不同颜色标记并附有标注，形成便于理解各层及其交互的可视化指南。" caption="认识网络分层：OSI 模型基础的可视化指南。" >}}

### [OSI 数据包跟踪与虚拟网络](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#网络基础入门}

- 网络基础重要性的介绍
- OSI 模型与封装概念概览
- 探讨网络拓扑及其特性
- 详细讲解 OSI 模型的七个层次
- 每一层的功能、协议与示例
- 强调封装在数据传输中的作用
- 探讨多种网络拓扑：总线、星型、环型、网状与混合
- 每种拓扑的优势、劣势与适用场景
- 讨论拓扑对网络性能与容错能力的影响
- 比较与对照 LAN、WAN、MAN、PAN 与 WLAN
- 理解每种网络类型的范围与典型使用场景
- 区分客户端-服务器网络与对等网络
- 跨路由器追踪 ICMP 和 HTTP，验证链路恢复并比较现代网络设计

[找出虚拟交换机上的 VLAN 分配错误](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[验证 GRE 隧道提供哪些保护（目标 1.4 和 1.8）](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [线缆、连接器与 IP 编址 (英语)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#线缆连接器与-ip-编址}

- 不同线缆类型及其适用场景概览
- 讲解连接器、端接标准与光纤类型
- 配置子网并理解 IP 编址方案

### [端口、协议与网络服务 (英语)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#端口协议与网络服务}

- 讲解常见端口与协议及其应用
- 介绍用于安全通信的加密替代方案
- 理解 IP 协议类型以及面向连接与无连接的区别

### [网络服务、DHCP、DNS 与安全授时](/network-plus/network-services-connectivity-options-architecture/) {#网络服务连接选项与架构}

- 探讨 DHCP、DNS 与 NTP 服务及其功能
- [对照客户端、中继和服务器的记录，定位 DHCP 租约获取失败的位置](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [检查时间样本的采集时间、偏差和认证结果](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [通过加密连接检查 DNSSEC](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [诊断 DNS 缓存中的否定响应](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- 理解基本的企业与数据中心网络架构
- 概述云概念与连接选项
- 讲解存储区域网络中的不同连接类型
- 讨论 Fibre Channel、FCoE 与 iSCSI 技术

### [云计算与基础设施概念 (英语)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#云计算与基础设施概念}

- 理解部署模型：公有、私有、混合与社区
- 讲解服务模型：SaaS、IaaS、PaaS 与 DaaS
- 基础设施即代码入门及其在自动化中的重要性
- 探讨云计算与多租户中的安全影响
- 理解网络中的弹性与可扩展性概念
- 强调网络安全措施的重要性


## 知识域 2：网络实施（20%）

{{< figure src="network-devices-management.webp" alt="一张图片，展示网络技术员在操作带有路由器、交换机与接入点等各类网络设备的控制面板。技术员正在连接线缆、配置参数并优化网络性能。设备均加有标注与颜色区分，便于识别。" caption="掌控网络：高效管理网络设备。" >}}

### [网络设备入门 (英语)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#网络设备入门}

- 网络设备及其角色概览
- 讲解二层交换机、路由器、集线器、接入点等设备
- 各类网络设备及其特性比较

### [路由技术与概念](/network-plus/routing-technologies-concepts/)

- [核实出站队列的时延](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- 理解动态路由协议：RIP、OSPF、EIGRP、BGP
- 讲解链路状态、距离矢量与混合路由协议
- 静态路由与默认路由的配置与使用

### [QoS 队列、流量整形与流量监管（英语）](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#带宽管理与-qos}

- [计算突发流量造成的队列积压，并选择限速方式（英语）](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- 带宽管理与流量整形入门
- 讲解服务质量（QoS）的原则与技术
- 通过 QoS 实现网络流量的优先级划分

### [以太网交换特性与配置 (英语)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#以太网交换特性与配置}

- VLAN 与语音 VLAN 的配置与部署
- 讲解端口配置、标记与链路聚合
- 实施端口安全、端口镜像与巨型帧

### [ARP 绑定和 IPv6 地址冲突检查](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#地址解析协议arp与邻居发现协议}

- 理解 ARP 及其把 IP 地址解析为 MAC 地址的作用
- 讲解 IPv6 网络中的邻居发现协议（NDP）
- 排查与 ARP 和 NDP 相关的常见问题

[对照 DHCP 与静态地址的 ARP 证据](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[核实 IPv6 地址冲突后的恢复](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [无线标准与技术](/network-plus/network-plus-course-wireless-standards-technologies/)

- 探讨不同的 802.11 标准：a、b、g、n、ac、ax
- 无线网络中的频率、覆盖范围与信道绑定
- 天线类型、加密标准与 SSID 配置概览

### [蜂窝技术与无线通信 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#蜂窝技术与无线通信}

- 理解蜂窝技术：CDMA、GSM、LTE、3G、4G、5G
- 探讨无线通信中的 MIMO 与 MU-MIMO 概念
- 分析蜂窝网络的进步与影响


## 知识域 3：网络运维（19%）

{{< figure src="network-performance-monitoring.webp" alt="一张图片，展示配有多个屏幕的网络运行中心（NOC），屏幕上显示实时性能指标、日志与环境传感器数据。技术人员正在监控并管理网络性能，处理各类问题。该 NOC 布局整洁，配备了先进的监控工具。" caption="优化网络性能：走进网络运行中心（NOC）。" >}}

### [性能监控与管理 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#性能监控与管理}
- 性能指标与传感器入门
- 理解设备与机箱的性能指标
- 监控温度、CPU 使用率与内存
- 网络指标：带宽、时延与抖动
- SNMP（简单网络管理协议）概览
- 使用陷阱、OID 与 MIB 进行监控

### [网络日志与记录 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#网络日志与记录}
- 网络设备日志的重要性
- 日志审查及其意义
- 日志类型：流量日志、审计日志、syslog
- 日志级别与严重级别
- 接口统计与状态及其解读
- 监控接口错误或告警

### [环境因素与传感器 (英语)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#环境因素与传感器}
- 监控环境因素：温度、湿度与电力
- 监控水浸及其对网络影响的重要性
- 基线及其在网络监控中的意义
- 用于网络分析的 NetFlow 数据概览
- 跟踪网络的正常运行时间与停机时间

### [计划、流程与策略 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#计划流程与策略}
- 网络运维中的计划与流程入门
- 变更管理及其在维护网络稳定性中的作用
- 事件响应计划、灾难恢复计划与业务连续性计划
- 系统生命周期及其对网络运维的影响
- 网络管理的标准操作流程（SOP）

### [文档与策略 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#文档与策略}
- 组织文档与策略的重要性
- 常见文档概览：网络图与布线图
- 现场勘测报告与审计评估报告
- 基线配置及其在网络管理中的作用
- 理解常见协议：NDA、SLA、MOU

### [网络可用性与韧性 (英语)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#网络可用性与韧性}
- 讲解高可用（HA）与灾难恢复（DR）概念
- 负载均衡及其在保障网络可用性中的作用
- 用于冗余的多路径与网卡组合
- 通过冗余硬件与集群提升网络韧性
- 支撑网络正常运行时间的设施与基础设施

### [备份与恢复 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#备份与恢复}
- 网络设备备份与恢复的重要性
- 备份与恢复设备状态和配置
- 理解不同的恢复站点：冷站、温站、热站与云
- 实施冗余与高可用（HA）机制
- 网络运维中的 MTTR、MTBF、RTO 与 RPO

## 知识域 4：网络安全（14%）

{{< figure src="network-security-administration.webp" alt="一张图片，展示网络管理员配置网络防火墙、实施访问控制列表（ACL），并管理网络设备上的补丁与固件更新。管理员正专注工作，以加强网络安全并防范漏洞。" caption="强化网络安全：管理员的警觉与实践。" >}}

### [网络加固技术 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#网络加固技术}
- 网络加固入门
- 网络加固的最佳实践
- 加固 SNMP（简单网络管理协议）
- 部署路由器通告（RA）防护
- 配置端口安全与动态 ARP 检查
- 控制平面限速与私有 VLAN

### [物理安全及其重要性 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#物理安全及其重要性}
- 理解物理安全的重要性
- 落实物理安全的最佳实践
- 保护交换机端口并关闭不需要的服务
- 更改默认密码并强制密码复杂度
- 部署 DHCP 侦听并更改默认 VLAN

### [补丁与固件管理 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#补丁与固件管理}
- 补丁与固件管理在网络安全中的重要性
- 管理补丁与固件更新的最佳实践
- 配置访问控制列表与基于角色的访问
- 理解防火墙规则与隐式拒绝和显式拒绝
- 无线安全注意事项与最佳实践

### [无线安全与 IoT 接入](/network-plus/network-plus-course-wireless-security-iot-access/)
- 部署 MAC 过滤并正确放置天线
- 为无线网络设置合适的功率级别
- 配置无线客户端隔离与访客网络隔离
- 理解预共享密钥（PSK）与 EAP（可扩展身份验证协议）
- 探讨地理围栏与强制门户以增强无线安全
- IoT 接入的考量与 IoT 设备保护

### [检测与预防方法 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#检测与预防方法}
- 探讨网络安全的多种检测方法
- 部署基于摄像头的检测与移动侦测
- 使用资产标签与防拆检测机制
- 员工培训及其在预防中的作用
- 部署门禁读卡器与生物识别等访问控制硬件
- 机柜上锁与门禁前室的重要性

### [资产处置与数据清除 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#资产处置与数据清除}
- 网络安全中资产处置的最佳实践
- 执行恢复出厂设置并清除配置
- 处置前对设备做数据清除以保障数据安全
- 安全处置网络资产的正确方法


## 知识域 5：网络故障排除（24%）

{{< figure src="network-troubleshooting-technician.webp" alt="一张图片，展示网络技术员使用线缆测试仪与装有网络软件工具的笔记本电脑等诊断工具，排查并解决网络连接问题。技术人员身旁是网络机柜与线缆。" caption="网络故障排除实战：技术员解决连接问题。" >}}

### [网络故障排除方法论](/network-plus/network-troubleshooting-methodology/)

- 网络故障排除入门
- 识别问题：收集信息、询问用户并确定症状
- 建立可能原因的理论：考虑多种思路并借助 OSI 模型
- 测试理论以确定原因：确认或重新建立理论
- 制定行动计划：解决问题并识别潜在影响
- 实施解决方案或升级处理：修复问题，必要时上报
- 验证系统整体功能：确认问题已解决并落实预防措施
- 记录发现、操作、结果与经验教训。关闭工单前确认用户完成了原来的任务。
- [制定包含明确回退步骤的修复计划](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [排查线缆连接问题 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#排查线缆连接问题}
- 常见线缆考量：吞吐量、速度与距离
- 理解屏蔽与非屏蔽线缆、通风管道级与竖井级线缆
- 探讨线缆应用：翻转控制台线、交叉线与以太网供电
- 排查常见线缆问题：衰减、干扰、引脚接错、端口损坏、开路与短路等
- 线缆排查的必备工具：压线钳、打线刀、寻线器、线缆测试仪等

### [网络工具、网关恢复与链路邻居](/network-plus/network-plus-course-network-software-tools-commands/) {#网络软件工具与命令}
- 探讨必备的网络软件工具：WiFi 分析器、协议分析器、带宽测速器等
- 理解命令行工具：ping、ipconfig/ifconfig/ip、nslookup/dig、traceroute/tracert 等
- 用于排查的基础网络平台命令：`show interface`、`show config`、`show route` 等。执行前请核对设备操作系统支持的命令语法。
- 使用网络软件工具与命令时的注意事项：设备配置审查、路由表等
[核实上行链路接到了哪台交换机](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [排查通用网络问题 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#排查通用网络问题}
- 常见网络问题：冲突、广播风暴、MAC 或 IP 地址重复、非对称路由等
- 针对具体问题的排查技术：交换环路、路由环路、DHCP 服务器问题等
- 网络性能考量与基线
- 处理安全相关问题：防火墙设置、被阻止的服务、端口与地址等
- 探讨 DNS、NTP、BYOD 与授权功能带来的挑战

## 渐进式 N10-009 实验

使用 **Cisco Packet Tracer**，即 Cisco Networking Academy 提供的最新稳定非测试版。基线只使用 Packet Tracer 的内置设备，无需下载 IOS 镜像。请让该项目与生产网络保持隔离。

**前置条件：** 一台受当前 Packet Tracer 版本支持的计算机、一个免费的 Cisco Networking Academy 账户，以及安装软件和保存项目文件的权限。

**时间：** 29 个检查点预计需要 20 至 30 小时，实操结业考核需要 3 小时。

### 拓扑

```text
互联网云
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                   AP2 )) IOT1
```

- **R1** 为园区 VLAN 提供路由，并通过 `10.255.0.0/30` 连接 R2。
- **R2** 代表 WAN 边缘。其环回地址 `198.51.100.1/32` 代表外部测试目标。
- **SW1** 与 **SW2** 之间使用两条链路，供后续的 VLAN、生成树与链路聚合练习。
- **AP1** 在 VLAN 10 上提供员工 SSID。**AP2** 在 VLAN 40 上提供 IoT SSID。
- **PC-A**、**PC-B**、**LAP1** 与 **IOT1** 提供测试终端。
- **SRV1** 以 `10.10.30.10/24` 接入 SW2 的 VLAN 30。随着课程推进，它提供 Packet Tracer 支持的服务。

### 地址规划

| 网段 | IPv4 前缀 | IPv6 文档前缀 | 网关 |
|---|---|---|---|
| **VLAN 10 用户** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` 与 `::1` |
| **VLAN 20 语音** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` 与 `::1` |
| **VLAN 30 服务器** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` 与 `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` 与 `::1` |
| **VLAN 99 管理** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` 与 `::1` |
| **R1 至 R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`，R2 `.2` |

`2001:db8::/32` 地址块保留用于文档示例。本实验使用该地址块，以避免与真实的 IPv6 分配发生冲突。

基准配置验证到 R2 的 IPv4 连通性。请复制项目，在可选的[IPv6 返回路径练习（英文）](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53)中为 R2 配置预留的 IPv6 中转地址。

### 合法获取 Packet Tracer

1. 创建或使用一个 Cisco Networking Academy 账户。
2. 报名 Cisco 免费的 [Cisco Packet Tracer 入门课程](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000)课程。
3. 从该课程下载最新的稳定非测试版安装程序。不要使用镜像站、共享安装包或第三方 IOS 镜像。
4. 为你的操作系统安装该软件包，接受 Cisco 的许可协议并登录。
5. 打开 **Help > About**。将版本记录到 `00-environment.md`。

### 设备清单

添加以下内置设备：

| 实验名称 | Packet Tracer 设备 | 数量 |
|---|---|---:|
| **R1、R2** | 2911 路由器 | 2 |
| **SW1、SW2** | 2960 交换机 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A、PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1、AP2** | AccessPoint-PT | 2 |
| **IOT1** | 任意无线 IoT 终端设备 | 1 |

### 精确端口映射

| 设备端口 | 连接端口 | 角色 |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | 路由传输 |
| **R1 G0/1** | SW1 G0/1 | 802.1Q 园区干道 |
| **SW1 G0/2** | SW2 G0/1 | 802.1Q 交换机干道 |
| **SW1 F0/1** | PC-A F0 | VLAN 10 接入 |
| **SW2 F0/1** | SRV1 F0 | VLAN 30 接入 |
| **SW2 F0/2** | PC-B F0 | VLAN 10 接入 |
| **SW2 F0/3** | AP1 Port 0 | VLAN 10 员工接入 |
| **SW2 F0/4** | AP2 Port 0 | VLAN 40 IoT 接入 |
| **LAP1 Wireless0** | AP1 radio | 员工无线 |
| **IOT1 无线连接** | AP2 radio | IoT 无线 |

所有有线连接使用铜质直通线。在这些设备型号上，Packet Tracer 会自动处理以太网按介质决定的交叉。

### 基线路由器配置

在 R1 上输入以下配置：

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

在 R2 上输入以下配置：

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### 基线交换机配置

在两台交换机上输入以下公共配置块：

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

在 SW1 上输入：

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

在 SW2 上输入：

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### 终端设置

在每个终端上使用 **Desktop > IP Configuration**：

| 终端 | IPv4 地址 | 子网掩码 | 网关 | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

打开每个接入点的 **Config** 选项卡。为 AP1 设置 SSID `LAB-STAFF`，为 AP2 设置 SSID `LAB-IOT`。有 WPA2-PSK 选项时选择它。创建仅用于实验的密钥，并避免让它出现在提交的截图中。将 LAP1 关联到 AP1，将 IOT1 关联到 AP2。为 LAP1 分配 `10.10.10.30/24`，为 IOT1 分配 `10.10.40.30/24`，并使用各自所属 VLAN 的网关。

### 基线验证

运行：

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

预期结果：

- R1 G0/0 与 G0/1 显示 `up/up`。
- R1 列出全部五个 VLAN 与 `10.255.0.0/30` 的直连路由。
- SW1 与 SW2 列出 VLAN 10、20、30、40 与 99。
- 两条干道都允许全部五个 VLAN。
- PC-A 能够访问其网关、SRV1 与 R2 的环回地址。
- 到 `198.51.100.1` 的跟踪经过 `10.10.10.1` 与 `10.255.0.2`。

将文件保存为 `network-plus-n10-009-baseline.pkt`。然后为每个检查点另存一份副本。不要修改基线文件。

### Packet Tracer 的限制与提供证据路线

Packet Tracer 无法复现所有 N10-009 技术。只有当所选设备支持某个命令或服务时，才在 Packet Tracer 中做实操。其余内容使用对应课程中已填好的示例证据。

| 主题 | 课程路线 |
|---|---|
| **线缆映射、光功率、OTDR、PoE 功率预算** | 分析提供的物理层证据。不要声称做过模拟测量。 |
| **温度、湿度、水浸、电力与 NetFlow** | 分析提供的 CSV 格式样本与阈值。 |
| **LTE、5G、实际射频勘测** | 分析提供的无线与勘测数据。 |
| **云 IAM、计费、直连** | 使用本地纸面设计与提供的路由策略样例。无需云账户，也不产生费用。 |
| **SNMPv3、NTS、PTP、经 TLS 保护的 syslog、高级 RADIUS** | 当 Packet Tracer 缺少该功能时，使用提供的命令记录与事件样本。 |
| **VRRP、负载均衡器、集群、电力、恢复站点** | 使用提供的故障域记录。在 Packet Tracer 中只演练链路与路由的故障切换。 |
| **物理访问、摄像头、门禁卡、处置、固件故障** | 使用虚构记录。不要把删除项目当作物理管控或介质数据清除。 |

### 基线搭建

1. 按设备清单与端口映射精确搭建。
2. 应用路由器与交换机配置。
3. 应用终端与无线设置。
4. 运行全部基线验证命令。
5. 在开始检查点 1 之前修正任何不一致。
6. 保存只读基线并导出设备配置。

**预期基线证据：** 每个终端都能访问其网关。PC-A 能访问 SRV1。R1 能访问 `10.255.0.2` 上的 R2。交换机 MAC 表在预期的接入端口上列出每个已接入终端。

**基线交付物：** 保存 `00-topology.png`、`00-address-plan.md`、`00-connectivity.txt` 以及导出的配置。记录模拟器名称与版本。

### 检查点规则

每节课都产生一份带编号的交付物。每份交付物必须包含：

- **变更记录**，写明目的、受影响设备、风险与回滚步骤
- **变更前证据**，来自命令、抓包、图示、计数器或记录
- **故障证据**，来自指定的受控故障
- **恢复证据**，在故障消除后采集
- **清理说明**，写明已恢复的快照或保留的已批准变更

当预期证据相符、故障依据证据得到诊断、清理后服务恢复，并且指定的交付物存在时，检查点才通过。

## 实操结业考核

从 `network-plus-n10-009-baseline.pkt` 的副本开始。使用以下三个固定故障，让学习者无需搭档：

1. 在 SW2 上输入 `interface g0/1` 与 `switchport trunk allowed vlan 10,20,40,99`。
2. 在 PC-A 上打开 **Desktop > IP Configuration**，将默认网关改为 `10.10.10.254`。
3. 在 R2 上删除 `ip route 10.10.0.0 255.255.0.0 10.255.0.1`，并添加 `ip route 10.10.0.0 255.255.0.0 Null0`。

一次只施加一个故障，且不要先阅读下方的修复步骤。保存每个故障副本。用本课程的方法诊断并修复。

1. 提交工单，记录范围、受影响用户、安全限制与开始时间。
2. 画出预期的数据包路径。
3. 收集接口、VLAN、路由、地址、名称解析与服务证据。
4. 至少排列两种理论。先测试干扰最小的理论。
5. 通过书面变更记录修复每个已确认的原因。
6. 修复后验证用户流量、管理流量、日志、时间与监控。
7. 恢复干净快照并重复核心连通性测试。

**提交：** `final-ticket.md`、`final-topology.png`、`final-before.txt`、`final-captures.pcapng`、`final-changes.md`、`final-after.txt` 与 `final-configs/`。

**预期诊断：** 故障 1 使 SRV1 被隔离，而 VLAN 10 流量仍能穿过干道。故障 2 使 PC-A 无法离开本地子网。故障 3 允许流量离开 R1，但破坏了来自 R2 的返回路径。

**修复检查：** 将 SW2 的允许列表恢复为 `10,20,30,40,99`，将 PC-A 网关恢复为 `10.10.10.1`，删除 R2 的 Null0 路由，并恢复 `ip route 10.10.0.0 255.255.0.0 10.255.0.1`。重复基线命令，并将输出与 `00-connectivity.txt` 比较。

**通过标准：** 识别全部三个故障，避免无关改动，保留变更前后证据，恢复每项所需服务，解释每条数据包路径，并回到完全一致的基线状态。

### 根据所给记录完成实操结业考核

如果没有可用的模拟器或无法抓包，请使用**课程提供的记录**分析三项故障。每行代表一次独立实验，每次都从无故障的基线配置开始。PC-A 和 PC-B 位于 VLAN 10，SRV1 位于 VLAN 30，环回接口位于 R2。请运用考试目标 2.1、2.2、5.1、5.3 和 5.5 所涉及的知识。先为每行写出一个可能的故障、另一种解释和一项验证方法，再查看上文的预期诊断。

| 实验 | 故障期间的观察结果 |
|---|---|
| **实验 A** | PC-A 能访问 PC-B 和自己的网关，但无法访问 SRV1。SW1 的中继链路允许列表中有 VLAN 30。SW2 的中继链路允许列表中有 VLAN 10、20、40 和 99。SRV1 所接的接入端口处于启用且链路正常的状态，属于 VLAN 30。 |
| **实验 B** | PC-A 能通过 IP 地址访问 PC-B 和基线配置中的网关。PC-A 当前配置的网关与基线不同。在本地网段能看到针对当前所配网关的 ARP 请求，但没有应答。PC-A 无法通过 IP 地址访问 SRV1，PC-B 则可以。 |
| **实验 C** | PC-A 能访问 SRV1，R1 能访问 R2 的环回接口。R2 记录到来自 PC-A 的回显请求。R2 为 PC-A 匹配到的路由是指向 `Null0` 的汇总路由。PC-A 没有收到应答。 |

**比较证据。** 实验 A 的记录表明中继链路可能限制了部分 VLAN，即使 VLAN 10 的流量仍能通过同一条链路。实验 B 的记录指向 PC-A 的网关配置错误。正确的路由器与 PC-A 位于同一本地网段，因此仍可直接访问。实验 C 中，请求已到达 R2，可以排除本次实验中缺少去程路径的情况。R2 根据回程路由丢弃了应答。

**逐项验证修复结果。** 实验 A 中，两端的允许列表都应包含 VLAN 30，两台电脑都应能访问 SRV1。实验 B 中，PC-A 的网关配置应与基线一致，这台电脑应能通过 IP 地址访问 SRV1。实验 C 中，R2 应选择 R1 的传输链路接口作为到达 PC-A 的下一跳，这台电脑应收到来自环回接口的应答。通过 IP 地址测试成功只能证明目标可达。如果按名称访问服务仍然失败，请分别测试 DNS 和服务本身。

**提交记录。** 如果无法导出抓包文件，请用 **`final-packet-evidence.txt`** 代替 **`final-captures.pcapng`**。将每段记录标为 `supplied`（课程提供）或 `observed`（实际观察），并写明采集位置、流量方向、结果和证据所支持的结论范围。如果仅使用课程提供的记录，请绘制拓扑图，写出修复后的预期结果和预期配置。要通过这项练习，请解释全部三项故障，并写出各项修复的验证方法及预期结果。在模拟器中实际观察到服务恢复和快照清理之前，请将这两项标为未经测试。

## 当前考试范围

官方 N10-009 考试目标列出五个知识域：网络概念占 23%，网络实施占 20%，网络运维占 19%，网络安全占 14%，网络故障排除占 24%。预约考试前，请核对发出机构的文档。

- [CompTIA Network+ N10-009 考试目标](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [CompTIA Network+ N10-009 现行考试目标，第 6.0 版（PDF）](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [IPv6 文档前缀，RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## N10-009 各编号考试目标的覆盖范围

请将下表与“当前考试范围”中的第 6.0 版 PDF 配合使用。每个链接都指向讲解对应编号主题的课程。请在 PDF 中查看具体子项，并记录哪些示例超出了模拟器的能力范围。

| 考试目标 | 课程与覆盖内容 |
|---|---|
| 1.1 OSI 参考模型 | [网络基础入门](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 专用设备、应用程序和功能 | [网络设备入门 (英语)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/)、[网络服务、连接选项与架构](/network-plus/network-services-connectivity-options-architecture/)、[带宽管理与 QoS (英语)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 云计算概念与连接 | [云计算与基础设施概念 (英语)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/)、[网络服务、连接选项与架构](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 端口、协议、服务及流量类型 | [端口、协议与网络服务 (英语)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 传输介质和收发器 | [线缆、连接器与 IP 编址 (英语)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)、[排查线缆连接问题 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 拓扑、架构和网络类型 | [网络基础入门](/network-plus/networking-fundamentals-osi-model-topologies-network-types/)、[网络服务、连接选项与架构](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 IPv4 网络编址 | [线缆、连接器与 IP 编址 (英语)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 现代网络环境 | [云计算与基础设施概念 (英语)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/)、[网络服务、连接选项与架构](/network-plus/network-services-connectivity-options-architecture/)、[网络加固技术 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 路由技术 | [路由技术与概念](/network-plus/routing-technologies-concepts/) |
| 2.2 交换技术与功能 | [以太网交换特性与配置 (英语)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 无线设备与技术 | [无线标准与技术](/network-plus/network-plus-course-wireless-standards-technologies/)、[无线安全与 IoT 接入](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 物理安装 | [环境因素与传感器 (英语)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/)、[物理安全及其重要性 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 组织流程与规程 | [计划、流程与策略 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/)、[文档与策略 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/)、[补丁与固件管理 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 网络监控技术 | [性能监控与管理 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/)、[网络日志与记录 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/)、[网络软件工具与命令](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 灾难恢复概念 | [网络可用性与韧性 (英语)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/)、[备份与恢复 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 IPv4 和 IPv6 网络服务 | [网络服务、连接选项与架构](/network-plus/network-services-connectivity-options-architecture/)、[地址解析协议（ARP）与邻居发现协议](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/)、[线缆、连接器与 IP 编址 (英语)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 网络访问与管理方法 | [网络加固技术 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)、[无线安全与 IoT 接入](/network-plus/network-plus-course-wireless-security-iot-access/)、[网络软件工具与命令](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 网络安全基本概念 | [网络加固技术 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)、[物理安全及其重要性 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 网络攻击及影响 | [无线安全与 IoT 接入](/network-plus/network-plus-course-wireless-security-iot-access/)、[网络加固技术 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)、[排查通用网络问题 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 网络安全功能与防御措施 | [网络加固技术 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)、[补丁与固件管理 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/)、[无线安全与 IoT 接入](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 故障排除方法 | [网络故障排除方法论](/network-plus/network-troubleshooting-methodology/) |
| 5.2 布线与物理接口问题 | [排查线缆连接问题 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)、[网络软件工具与命令](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 网络服务问题 | [网络服务、连接选项与架构](/network-plus/network-services-connectivity-options-architecture/)、[排查通用网络问题 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 性能问题 | [性能监控与管理 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/)、[排查通用网络问题 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 适用工具或协议 | [网络软件工具与命令](/network-plus/network-plus-course-network-software-tools-commands/)、[网络故障排除方法论](/network-plus/network-troubleshooting-methodology/) |

### 第 6.0 版子项补充对照表

核对官方第 6.0 版文档中的以下条目时，请一并参考这些课程。

| 目标子项 | 对应课程 |
|---|---|
| 3.2 端口镜像与 SNMP 版本 | [以太网交换特性与配置 (英语)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)、[网络加固技术 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 无客户端、分流隧道及全隧道 VPN，跳板主机，带内或带外管理 | [网络服务、连接选项与架构](/network-plus/network-services-connectivity-options-architecture/)、[网络软件工具与命令](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 蜜罐与数据所在地 | [检测与预防方法 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/)、[文档与策略 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 VLAN 跳跃、翻找废弃物和肩窥 | [检测与预防方法 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/)、[物理安全及其重要性 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 无线漫游 | [无线标准与技术](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 音频信号发生器与可视故障定位仪 | [排查线缆连接问题 (英语)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## 模拟考试范围

链接中的 Network+ 题库目前有 68 道题。本页课程和目标对照表涵盖的主题更广。单凭题库无法证明所有 N10-009 目标均有覆盖。请以官方目标为核对清单，每将一个主题标记为已学，就记录一个完整解题示例或一次故障排查决策。
