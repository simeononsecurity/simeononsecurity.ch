---
title: "CompTIA Network+ N10-009：Wi-Fi 标准与信道规划"
date: 2023-07-11
lastmod: 2027-01-02
toc: true
draft: false
description: "比较 Wi-Fi 标准、PHY 速率和实测吞吐量。根据测量数据规划信道并核查漫游，准备 N10-009 考试。"
genre: ["CompTIA Network+", "N10-009", "计算机网络", "认证课程"]
tags: ["CompTIA Network+", "N10-009", "无线网络标准", "网络实验", "网络故障排除", "备考"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "一幅卡通插图展示了不同的无线网络设备和信号。"
coverCaption: "释放无线网络的力量"
archive-genres: ["无线标准", "联网", "认证考试"]
archive-tags: ["802.11a", "802.11ac", "802.11ax", "802.11b", "802.11g", "802.11n", "Network+ 认证考试", "SSID 配置", "Wi-Fi 4", "Wi-Fi 5", "Wi-Fi 6", "天线类型", "无线标准", "无线网络协议", "无线网络培训", "无线网络性能", "无线网络技术", "无线网络故障排除", "无线网络最佳实践", "无线网络考试", "无线网络认证", "无线网络配置", "范围", "通道粘接"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[返回 Network+ 课程](/network-plus-start)

无线网络在我们的互联世界中发挥着至关重要的作用，它允许无缝通信和互联网访问。作为**CompTIA Network+ 认证考试**的一部分，了解各种无线标准和技术至关重要。在本文中，我们将探讨无线网络中常用的**802.11 标准**、频率、范围、信道绑定、天线类型、加密标准和 SSID 配置。

______

## 探索不同的 802.11 标准

802.11 标准（通常称为 Wi-Fi）定义了无线局域网（WLAN）的规格。
让我们深入了解一些最普遍的 802.11 标准：

| 标准 | 年份 | 频段 | 最大物理层速率（PHY） |
| --- | --- | --- | --- |
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2.4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2.4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2.4 GHz / 5 GHz | 最高 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | 最高 6.93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (认证启动) | 2.4 GHz / 5 GHz | 最高 9.6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (认证启动) | 6 GHz (频段扩展) | 最高 9.6 Gbit/s |

IEEE 在 [2013 年发布 802.11ac](https://ieeexplore.ieee.org/document/7797535/)，在 [2021 年发布 802.11ax](https://standards.ieee.org/ieee/802.11ax/7180/)。表中最后两个年份分别指 [Wi-Fi 6 认证](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era)与 [Wi-Fi 6E 认证](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program)启动。Wi-Fi 6E 将 802.11ax 扩展至 6 GHz。启用该频段前，核对当地规定和设备支持情况。表中给出物理层的速率上限。即使接入点支持八条空间流，仅有一条空间流的 802.11ac 客户端在 80 MHz 信道的理想条件下，PHY 速率上限也约为 433 Mbit/s。达到 6.93 Gbit/s 的理论上限需要八条空间流和 160 MHz 信道。比较协商的链路速率与实测的应用吞吐量，并记录信道宽度、空间流数、干扰和负载。[802.11ac 速率表](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## 无线网络中的频率、范围和信道绑定

无线网络使用不同的频率，每个频率都有其独特的特性。让我们来探讨一下常见的频率及其对范围和信道绑定的影响。

### 频率和范围

- **2.4GHz**：该频率使用广泛，覆盖范围更远。不过，它更容易受到微波和无绳电话等其他设备的干扰。

- **5GHz**：与 2.4GHz 相比，5GHz 频率的数据传输率更高，干扰更少。不过，由于该频率的信号衰减较高，其传输距离较短。

- **6 GHz**。Wi-Fi 6E 在当地法规允许的范围内使用额外频谱和信道。设备必须支持 6 GHz。在相同功率和部署条件下，6 GHz 穿墙后的覆盖距离通常比 2.4 GHz 短。根据现场勘测规划接入点位置。

### 信道

无线网络按信道划分，可用信道可能因监管领域而异。

**监管影响**：不同国家对无线频率的使用有特定的规定。例如，在美国，联邦通信委员会（FCC）根据其规则和条例的第 15 部分对无线通信进行监管。

**信道绑定**：信道绑定允许聚合多个信道，以增加数据传输的总带宽。它通过提高数据传输速率来改善网络性能。

______

## 天线类型、加密标准和 SSID 配置概览

无线网络依赖于各种组件，包括天线、加密标准和 SSID 配置。让我们来详细了解这些组件。

### 天线类型

无线网络利用不同类型的天线发射和接收信号。常见的两种类型是

- **全向**：全向天线可向所有方向辐射信号，因此适合大范围覆盖。

- **定向**：定向天线将信号集中在特定方向，可在特定方向进行较远距离的连接。

### 加密标准

确保无线网络的安全至关重要。加密标准在保护网络流量免遭未经授权访问方面发挥着重要作用。常用的加密标准包括

同时选择身份验证和加密方式。新建网络时，如果客户端支持，应优先使用 WPA3。对不支持 WPA3 的客户端，使用采用 AES-CCMP 的 WPA2。下方的 WPA 和 TKIP 仅用于了解旧式网络。

| 模式 | 常见身份验证方法 | 使用场景 |
|---|---|---|
| WPA2-Personal | 共享口令（PSK） | 客户端兼容的小型网络 |
| WPA3-Personal | SAE | 客户端支持 WPA3 的新建个人网络 |
| WPA2-Enterprise | 通过身份验证服务器使用 802.1X/EAP | 拥有独立凭据的受管理用户 |
| WPA3-Enterprise | 采用 WPA3 保护的 802.1X/EAP | 设备和基础设施兼容的受管理用户 |

WiFi保护访问（WPA）/WPA2个人： 早期 WPA-Personal 通常采用 TKIP 和共享口令。WPA2-Personal 应使用基于 AES 的 CCMP。

WPA/WPA2 企业： 早期 WPA-Enterprise 也使用 TKIP，并通过 802.1X 和认证服务器验证身份。WPA2-Enterprise 应使用基于 AES 的 CCMP。

即使隐藏 SSID 或筛选 MAC 地址，也应保留推荐的身份验证和加密设置。

[N10-009 考试目标归档版 4.0（PDF）](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [N10-009 最新考试目标 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### SSID 配置

服务集标识符（SSID）是区分一个无线网络和另一个无线网络的唯一标识符。不同的 SSID 配置可满足特定的网络要求：

- **基本服务集（BSS）**：BSS 代表一个接入点（AP）和相关客户端设备。

- **扩展服务集（ESS）**：ESS 由多个接入点组成，相互连接形成一个逻辑网络。

- **独立基本服务集（Ad-hoc）**：Ad-hoc 网络允许设备建立直接连接，无需 AP。

- **漫游**：漫游使设备能够在同一 ESS 内的接入点之间无缝切换，而不会丢失连接。

______

总之，了解无线标准和技术对于希望在**CompTIA Network+ 认证考试**中取得优异成绩的网络专业人员来说至关重要。通过探索不同的 802.11 标准、频率、范围、信道绑定、天线类型、加密标准和 SSID 配置，个人可以在无线网络原理方面打下坚实的基础。

请记住，随着无线技术的快速发展，要随时了解与无线技术相关的最新进展和政府法规。掌握了这些概念，您就具备了有效设计、部署无线网络并排除故障的能力。

该选哪个信道？ 信号和噪声的测量值反映接收状况。结合频谱调查结果和 AP 清单，检查各信道的占用情况以及附近 AP 的信道分配。另举一个假设的例子。4 台相邻的 AP 可使用同一个 80 MHz 频块内的 4 个相邻信道，每个信道的带宽为 20 MHz。如果给每台 AP 分配整个频块，4 台 AP 就必须复用相同的信道。先给每台 AP 分配一个不同的 20 MHz 信道，再比较繁忙时段的吞吐量、重传次数和空口占用时间，然后决定是否采用该方案。 [Cisco Meraki 高密度 Wi-Fi 部署指南](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## 参考文献

- [美国联邦通信委员会（FCC）](https://www.fcc.gov/)
- [Wi-Fi Alliance 认证项目](https://www.wi-fi.org/)

## 识别无线网络和接入点（目标 2.3）

SSID 是客户端看到的无线网络名称。在扩展服务集中，多个接入点可共用同一 SSID，各无线接口有不同的 BSSID。附近互不相关的网络也可能重名。排障时结合 BSSID、信道和控制器清单识别接入点。仅凭 SSID 相同不能认定两台无线设备属于同一受管网络。

### 规划第二台无线设备并检查漫游（目标 2.3 和 5.4）

在纸上为员工规划第二台 AP。共用实验的 IoT AP 保持独立。在**基础设施**网络中，客户端与 AP 关联。**自组**网络让设备直接互联。**网状**网络通过节点间链路回传流量。**点对点**网桥连接两个固定地点，通常使用定向天线。

**自治型 AP** 自行保存配置。**轻量型 AP** 从控制器接收集中策略。两台员工 AP 应使用相同的扩展服务集标识符（ESSID）及兼容的安全设置。为每个无线接口记录不同的 BSSID。

- **信道规划。** 在美国，使用 2.4 GHz 频段和 20 MHz 带宽时，先调查本地占用情况，再从互不重叠的 1、6、11 信道中选择。假设 1 拥挤、6 占用适中、11 空闲，先让一台 AP 在 11 上使用 20 MHz，再重新测量。信道越宽，占用频谱越多。仅看信号强度无法辨别空闲信道。
- **法规检查。** IEEE 802.11h 涵盖动态频率选择（DFS）和发射功率控制。在适用的 5 GHz 信道检测到雷达时必须更换信道。对照信道事件和断线时间。
- **频段引导。** AP 鼓励兼容客户端使用其他频段，例如 5 GHz。客户端决定是否关联。将额外容量纳入计划前，确认客户端与 AP 都支持 6 GHz。

**漫游案例。** 笔记本电脑从一间办公室移到另一间。信号仍强，BSSID 改变后身份验证失败。先检查第二台 AP 的安全配置和身份验证日志。若身份验证成功但网关不可达，则比较 VLAN 分配。从接收功率（dBm）中减去噪声（dBm），得到信噪比（SNR，单位 dB）。仓库的测量结果为 `−74 − (−89) = 15 dB`。

## 后续学习

继续阅读[蜂窝技术与无线通信（英语）](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)，或返回 [Network+ 课程](/network-plus-start/)。

## 渐进式实验第 09 关：无线标准

在隔离的模拟器副本中扩展[课程共用拓扑](/network-plus-start/#渐进式-n10-009-实验)。将更改前的状态保存为 `09-before`。

**目标和任务。** 把 AP1 和拟议的第二个 AP 标在平面图上。记录 SSID、BSSID、频段、信道、宽度、安全设置、天线和客户端类型。分析六组 RSSI、噪声和 SNR 样本。说明 802.11h、频段引导、漫游、自主管理 AP 与控制器管理 AP 的区别。区分 PHY 速率和实测吞吐量。

### 预期证据

保存能证明各项结果的命令输出、数据包、计数器、图示或记录。将观察结果与拓扑和地址规划对照。修改配置前解释每项差异。

### 设置故障并恢复服务

将两个 AP 设置为使用同一宽信道。记录争用风险，调整规划并保存修正后的布局。

### 提交内容与通过条件

提交 **`09-wireless-channel-plan.md`**，说明目标、受影响的节点、风险和回退办法，并附上初始状态、故障、恢复和清理测试改动的证据。

**通过：** 用测量数据说明信道宽度、重叠、信号、噪声、天线、漫游和安全设置。

[上一关](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [下一关](/network-plus/network-plus-course-wireless-security-iot-access/)

### 可复现的操作与填写示例

Packet Tracer 提供客户端关联记录。如需经过校准的射频测量，请另行开展现场勘测。无线电分析使用平面图给出的样本：`Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`。每组依次是 RSSI、噪声和 SNR。根据相关数据选择信道和宽度，并将数据标记为题目提供的样本。

**选择哪个信道？** 六组样本描述接收条件。通过频谱调查和 AP 清单判断占用情况及相邻 AP 的信道。在另一个虚构的规划中，四个相邻 AP 有一个允许使用的 80 MHz 频段，其中包含四个相邻的 20 MHz 信道。若给每个 AP 分配整个 80 MHz，四个 AP 就会复用同一信道。先为每个 AP 分配一个 20 MHz 信道，比较高峰时段的吞吐量、重传次数和无线介质占用时间。[Cisco Meraki 高密度 Wi-Fi 设计指南](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### 主要参考资料

- [CompTIA Network+ N10-009 考试目标](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [IEEE 802.11 标准](https://standards.ieee.org/ieee/802.11/10548/)
