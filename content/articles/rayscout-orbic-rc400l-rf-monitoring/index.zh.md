---
title: "Orbic RC400L 上的 RayScout：Wi-Fi 与蜂窝网络监测"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "了解 RayScout 如何将 Orbic RC400L 的 Wi-Fi 和蜂窝观测与 EFF Rayhunter 警报结合起来。"
genre: ["无线安全", "隐私", "网络诊断"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Wi-Fi 监测", "蜂窝安全"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "紧凑型热点旁呈现彼此独立的 Wi-Fi 与蜂窝信号图案的编辑插图。"
coverCaption: ""
---
RayScout 将 Orbic RC400L 变成本地仪表板，用于查看 Wi-Fi 和蜂窝网络观测结果。AnubisDarkwatch 的独立 Go 项目与 EFF Rayhunter 并行运行，并提取选定的 Rayhunter 警报。它的主要价值在于提供背景信息。你可以在同一处查看附近的无线环境和 Rayhunter 发现，然后打开 Rayhunter 检查底层蜂窝记录。[RayScout 项目](https://github.com/anubisdarkwatch/RayScout)

如果你只研究蜂窝监控，请先使用 Rayhunter。只有在 Wi-Fi 观测、带位置的导出或可选 Bluetooth 传感器有助于回答具体问题时，再添加 RayScout。本文介绍于 2026 年 12 月 2 日发布的 RayScout 1.0.1。以下功能来自对应标签的源代码和项目文档。[RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## RayScout 能观察什么

| 输入 | 标准 RC400L | 预期内容 |
| --- | --- | --- |
| Wi-Fi | 支持 | 观察 2.4 和 5 GHz 接入点，并根据 MAC 地址前缀提供厂商提示。 |
| 蜂窝网络 | 支持 | 从调制解调器读取小区信息，并单独汇总 Rayhunter 警报。 |
| Bluetooth Low Energy | 添加传感器 | 文档中的 XIAO ESP32-S3 配套设备会将 Bluetooth 观测发送到中心设备。 |
| GPS | 添加位置来源 | 手机或兼容配套设备提供位置，用于地理记录。 |
| LoRa | 添加兼容硬件 | 可选的 Wio-SX1262 中继通过无线电发送警报。 |

RayScout 使用热点的 Wi-Fi 扫描工具，并定期查询调制解调器以获取小区信息。Wi-Fi 扫描可能发送常规探测流量。将 LoRa 中继用于警报时，它会发射信号。RC400L 是 LTE 热点。RayScout 能解析更新的蜂窝字段，并不代表 Orbic 增加了 5G 无线电。[RayScout 版本文档](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Orbic Speed 4G 手册](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## 为什么要保留 Rayhunter

 **Rayhunter 会分析热点自身的蜂窝信令** ，查找与基站模拟器有关的模式。 **RayScout 汇总部分 Rayhunter 发现** ，并与自身观测并列显示。需要启发式名称、时间或捕获记录时，请在 Rayhunter 中打开原始记录。RayScout 中的小区变化与 Rayhunter 警报属于不同证据。两者都无法识别附近发射器的操作者。[EFF 对 Rayhunter 的介绍](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [EFF 在早期部署中的发现](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

假设添加 mesh 节点后，你自己的接入点以第二个无线电地址出现。RayScout 让你比较这些观测。先检查路由器的无线电清单，再判断新条目是否异常。如果 Rayhunter 在同一时间报告蜂窝事件，请单独检查并记录。仅仅时间相同不足以把两件事联系起来。

## 查看仪表板并管理导出

连接 Orbic 的专用 Wi-Fi 后，打开  **`http://192.168.1.1:8090`**  使用 RayScout，或打开  **`http://192.168.1.1:8080`**  使用 Rayhunter。两者都使用 HTTP。将热点 Wi-Fi 视为访问边界，不要把这两个界面暴露在共享或公共网络上。RayScout 服务器除了观测结果，也提供设置和导出操作。[RayScout 仪表板文档](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Rayhunter Web 界面指南](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout 支持导出  **WiGLE CSV、GeoJSON 和 KML** ，也允许选择上传到第三方。先进行本地导出。分享前检查坐标和无线电标识符。即使记录是在自有设备附近采集的，也可能包含周边网络，或将观测与你的住址或旅行路线关联起来。[RayScout 版本文档](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

如需 **仅限本地使用** ，请将上传凭据留空，并在打开  **Live Map & Radar（实时地图与雷达）**  前阻断互联网访问。该标签默认打开 Street Map（街道地图），有位置信息时会请求外部地图图块。RSSI 雷达视图可离线运行。[RayScout 地图与雷达源代码](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## 选择下一步

先阅读 [RayScout 安装指南](/articles/install-rayscout-orbic-rc400l/)，以运行模拟仪表板，或将中心设备添加到已管理的 RC400L。查看[包含三个仪表板的 Orbic 隐私实验室](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/)，了解 DagShell 的用途以及逐项验证服务的顺序。[Rayhunter 设备对比](/articles/rayhunter-device-comparison-2026-complete-review/)介绍硬件选择。[Rayhunter 安全分析指南](/articles/rayhunter-security-analysis-best-practices-2026/)介绍如何检查记录。

 **商店说明。**  如需购买已准备好的 Orbic，请查看[可选择固件的 STS Collective 商品页](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)。在提供 DagShell 选项的商品中查找 RayScout，并在下单前确认固件选择。使用  **SIMEONONSECURITY** ，符合条件的商品最高可享 20% 折扣。
