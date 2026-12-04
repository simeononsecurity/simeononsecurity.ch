---
title: "使用 Rayhunter、DagShell 和 RayScout 构建 Orbic RC400L 隐私实验室"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "配置 Orbic RC400L 隐私实验室，并测试 Rayhunter、DagShell 和 RayScout 的本地仪表板。"
genre: ["无线安全", "隐私", "网络诊断"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "隐私实验室"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "编辑插图：一台小型热点位于三个独立仪表板面板的中央。"
coverCaption: ""
---

Orbic RC400L 在一台口袋大小的 LTE 热点中整合了三种用途。**EFF Rayhunter** 标记异常的蜂窝信令。**DagShell** 显示热点的接口、路由和连接状态。**RayScout** 补充 Wi-Fi 和服务小区观测，并汇总 Rayhunter 警报。在私人渗透测试台上，这三个视图有助于记录自己的设备，并判断哪个层面产生了发现。

从预配置设备或现有的授权访问开始。每次检查一项服务，并记录重启后哪些服务仍可用。RayScout 维护者说明了它与 Rayhunter 以及可选 DagShell 的并行运行方式。本文描述的三工具配置已对照项目文档和源代码核查。单台设备上的性能和稳定性仍需硬件测试。[RayScout v1.0.1 文档](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## 三种工具和三个本地仪表板

连接 Orbic 自带的专用 Wi-Fi 网络，并输入包含协议和端口的完整地址。以下地址假设热点使用默认网关，各服务使用默认监听端口。

| 工具 | 仪表板 | 用途 |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | 开始或查看蜂窝记录、检查启发式规则并下载捕获文件。 |
| DagShell | `https://192.168.1.1:8443/` | 检查运行时间、热点接口、路由和活动连接。 |
| RayScout | `http://192.168.1.1:8090` | 查看 Wi-Fi 和服务小区观测、Rayhunter 状态，并导出本地会话。 |

Rayhunter 和 RayScout 通过 HTTP 提供仪表板。DagShell 使用本地证书通过 HTTPS 提供服务。浏览器警告表示浏览器尚未信任该证书。信任仪表板之前，请根据设备配置记录核对证书或签发证书的 CA。管理界面应留在专用的管理链路上。[EFF 网页界面文档](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [DagShell 仪表板访问说明](https://github.com/dagnazty/DagShell#accessing) · [RayScout 仪表板访问说明](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## 每次启动一项服务

1. **先启动 Rayhunter。** 确认硬件标签标明 RC400L。插入兼容 SIM 卡以监测蜂窝网络。EFF 表示 Rayhunter 不需要付费服务套餐。通过热点进行普通互联网连接仍受运营商的其他要求约束。打开 Rayhunter，检查是否存在时间戳合理的记录，并保存一份小型基线捕获。[EFF Rayhunter 常见问题](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Verizon Orbic 支持页面](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **在已准备或已管理的设备上验证 DagShell。** 打开 HTTPS 仪表板，检查运行时间，并将 IP 与路由视图和测试台已知配置进行比较。查看设备配置记录中的已安装版本和证书信息。检查过程限定为只读诊断。[DagShell 项目文档](https://dagnazty.github.io/DagShell/) · [DagShell 与 Rayhunter 指南](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#互补能力)
3. **通过现有的授权 USB 管理访问添加 RayScout。** 使用 [RayScout 安装指南](/articles/install-rayscout-orbic-rc400l/)配置 ARMv7 集线器和仅限 USB 的仪表板。该配置在已连接的计算机上通过 `http://127.0.0.1:8090` 打开。绑定 Wi-Fi 的标准 RayScout 服务使用表中的地址。添加蓝牙传感器或 GPS 来源之前，请阅读 [RayScout 概览](/articles/rayscout-orbic-rc400l-rf-monitoring/)。
4. **重启并重复检查。** 确认原厂管理页面、Rayhunter 记录和 DagShell 状态。若使用仅 USB 指南，手动重启 RayScout。仪表板可访问只证明 Web 服务有响应。更新的记录时间戳、网络状态和新观测可用于检查三条数据路径。

**明确安装范围。** 项目文档中的设备操作流程使用 Orbic 特权访问路径。预配置 Rayhunter 和 DagShell 的设备可作为前两个仪表板的基线。RayScout USB 流程假设已具备管理 USB 访问权限。如果设备没有此权限，请先使用模拟演示。

## 在低负载下检查服务

使用自己的接入点和已知网络布局。在 RayScout 中查找该接入点的新观测。在 DagShell 中检查热点路由和状态。在 Rayhunter 中记录当前活动记录的时间和任何带名称的启发式警告。测试期间不要更改设置，将结果与已知配置比较。

**不同端口并不会隔离无线电模块。** RayScout 会轮询调制解调器 AT 接口，并通过 Rayhunter 的本地 HTTP 接口读取数据。部分调制解调器接口与 DagShell 重叠。如果结果停止更新或变得不一致，请停止额外的调制解调器轮询，再单独检查 Rayhunter。每次更改后都进行比较，并记录版本和症状。[RayScout 蜂窝采集器](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [DagShell 设备配置](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

如果三个仪表板都无法使用，请重新打开 Orbic 原厂管理页面 `http://192.168.1.1`，检查 Wi-Fi 连接和网关。如果只有一个无法使用，请检查协议和端口，再确认相应服务是否运行。[Verizon 原厂管理说明](https://www.verizon.com/support/knowledge-base-232789/)

使用 [Rayhunter 设备兼容性常见问题](/articles/how-to-flash-rayhunter-devices-complete-guide/#设备和兼容性问题)识别热点，使用 [Rayhunter 故障排查指南](/articles/advanced-rayhunter-techniques-troubleshooting-2026/)处理记录故障，并通过 [Rayhunter 安全分析指南](/articles/rayhunter-security-analysis-best-practices-2026/)解释发现。警报只是调查线索。没有警报不能排除监控。[EFF 早期部署发现](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## 需要时购买预配置基线设备

STS Collective 提供三种适用于 Orbic 的购买选项。如果有 DagShell 选项，请选择 RayScout，并在下单前确认固件、硬件标签和随附配件。符合条件的商品使用 **SIMEONONSECURITY** 可享最高 20% 折扣。

- [预配置 Rayhunter 和 DagShell 的 Orbic RC400L](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [可选择成色和固件的 Orbic](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [带固件选项的开箱 Orbic RC400L](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

围绕你想回答的第一个问题搭建基线。使用 Rayhunter 检查蜂窝信令，使用 DagShell 查看热点配置，使用 RayScout 观察附近的无线网络。检查内容之前，将记录和位置数据保存在本地。
