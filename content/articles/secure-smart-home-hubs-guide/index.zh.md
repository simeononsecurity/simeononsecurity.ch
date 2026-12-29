---
title: "安全的智能家居中枢"
date: 2023-09-16
lastmod: 2026-12-29
toc: true
draft: false
description: "断网后灯还会亮吗？比较五种方案，保持家庭网络运行，再测试从传感器到灯的完整规则。"
genre: ["技术", "家庭安全", "智能家居", "家庭自动化", "隐私", "物联网", "数字安全", "联网设备", "家居改善", "消费电子产品"]
tags: ["最佳智能家居中枢", "安全的家庭自动化", "Amazon智能设备", "注重隐私的控制器", "Z-Wave与Zigbee对比", "安全的家庭连接", "智能家居隐私", "家庭自动化指南", "如何选择安全控制器", "互联生活解决方案", "智能家居中枢", "家庭自动化安全", "Amazon", "安全设备", "隐私", "智能技术", "互联生活", "家庭安全", "Z-Wave", "Zigbee"]
cover: "/img/cover/secure-smart-home-hubs.webp"
coverAlt: "安全的智能家居中枢，保护隐私并确保控制权。"
coverCaption: "安全与便利兼顾：Amazon上的安全智能家居中枢"
---
## 家庭自动化安全：Amazon精选的安全智能家居中枢和控制器

### 简介

断网后灯还会亮吗？比较五种方案，保持家庭网络运行，再测试从传感器到灯的完整规则。

## 安全智能家居自动化的必要性

分别确认传感器、操作、应用和通知是否依赖厂商服务。

## 精选安全智能家居中枢和控制器

照片和购物链接来自较早的版本。请通过厂商链接核对确切型号和硬件版本。

### [Amazon Echo（第4代）- 你的控制中心](https://amzn.to/43RJndY)

配对受支持的 Zigbee 设备。 [Echo (4th Gen)](https://developer.amazon.com/en-US/blogs/alexa/device-makers/2023/05/alexa-matter-update-may-2023)

{{< figure src="alexa.webp" alt="Amazon Echo（第4代）" link="https://amzn.to/43RJndY" >}}

#### 主要特点：

- Echo 可用作 Matter 设备的 Thread 边界路由器。
- 检查语音记录。 曾使用 Guard+ 的读者应确认 [Emergency Assist](https://www.amazon.com/gp/help/customer/display.html?nodeId=Teba2rFBrAfqIlHCOm) 的可用性。

### [Ring Alarm 基站（第二代）](https://ring.com/products/alarm-base-station-v2) {#ring-alarm五件套---加强家庭防护}

第二代基站内置警报器。 套装的键盘为独立设备。 [Ring Alarm Base Station (2nd Gen)](https://ring.com/products/alarm-base-station-v2)

{{< figure src="ring.webp" alt="Ring Alarm五件套" link="https://ring.com/products/alarm-base-station-v2" >}}

#### 主要特点：

- 核对支持的 Z-Wave 配件以及蜂窝备份和监控套餐，启用两步验证。
- 兼容的警报配件。

### [Samsung SmartThings - 广泛兼容的生态系统](https://amzn.to/4576RN0)

[Aeotec Smart Home Hub 2](https://aeotec.com/products/smartthings-smart-home-hub-2/)

Aeotec Hub 2 支持 Zigbee、Matter 和 Thread。

{{< figure src="smartthings.webp" alt="Samsung SmartThings家庭中枢" link="https://amzn.to/4576RN0" >}}

#### 主要特点：

- 核对设备驱动程序，并测试整条规则能否在本地运行。
- Zigbee、Matter 和 Thread。

### [Hubitat Home Automation Hub - 你的家，由你作主](https://amzn.to/47aa14B)

[Hubitat Elevation C-8 Pro](https://hubitat.com/products/7194320273451)

C-8 Pro 支持 Zigbee 和 Z-Wave，也能运行本地规则。

{{< figure src="hubitat.webp" alt="Hubitat家庭自动化中枢" link="https://amzn.to/47aa14B" >}}

#### 主要特点：

- 选择适合当地的 Z-Wave 版本，检查外部服务依赖。
- Zigbee 和当地版本的 Z-Wave。

### [Home Assistant - 你的个人智能家居管理器](https://www.home-assistant.io/)

[**Home Assistant**](https://www.home-assistant.io/) 在家庭网络内运行。

{{< figure src="homeassistant.webp" alt="Home Assistant中枢" link="https://www.home-assistant.io/" >}}

#### 主要功能：

- 使用本地集成，给 Green 配置独立 Zigbee 协调器。
- 开源平台，提供完整的控制和定制能力 支持大量智能设备和协议的集成

#### 组建所需设备

[Connect ZBT-2](https://www.home-assistant.io/connectivity/zigbee/) · [Raspberry Pi 安装指南](https://www.home-assistant.io/installation/raspberrypi/)

下文保留较早的 Raspberry Pi 与 USB 购物链接。 请核对型号、固件和地区。

- [Raspberry Pi 4 8GB入门套件](https://amzn.to/3qijFl6)
- 按协议选择适配器
  - [GoControl HUSBZB-1](https://amzn.to/3OFEJvb). 旧款双协议适配器 (Zigbee + Z-Wave)
  - [SONOFF Zigbee 3.0 USB Dongle](https://amzn.to/44SWvAF). 仅支持 Zigbee
  - [Aeotec Z-Stick 7](https://amzn.to/44PY7Ln). 仅支持 Z-Wave

## 比较确切型号

| 方案 | 检查的连接 | 互联网中断时 |
| --- | --- | --- |
| Echo (4th Gen) | Zigbee 或 Matter。Thread 边界路由器。 | 分别测试例程、语音、应用及第三方服务。 |
| Ring Alarm Base Station (2nd Gen) | 兼容的警报配件。 | 分别测试本地控制与订阅提供的蜂窝备份。 |
| Aeotec Smart Home Hub 2 | Zigbee、Matter 和 Thread。 | 确认驱动程序及整条规则能在本地运行。 |
| Hubitat Elevation C-8 Pro | Zigbee 和当地版本的 Z-Wave。 | 核查远程通知等外部依赖。 |
| Home Assistant Green + Connect ZBT-2 | 通过 ZHA 连接 Zigbee 传感器和灯。 | 本地规则应能运行。分别测试云服务和远程访问。 |

[Home Assistant 的离线功能](https://www.home-assistant.io/faq/works-without-internet/)

## 断网测试门磁传感器和灯

借助 ZHA，将 Zigbee 门磁传感器和灯泡配对到配有 Connect ZBT-2 的 Green。测试设备应独立于警报、门锁和关键服务。

1. 建立开门亮灯的规则。 [自动化编辑器](https://www.home-assistant.io/docs/automation/editor/) · **设置 > 自动化与场景** · **打开灯**
2. 先联网测试。
3. 仅断开测试网络的互联网出口，确认本地面板可用而公共网站打不开。
4. 从关灯、门磁闭合的状态重新测试。
5. 恢复联网后再次测试，记录设备、固件及三次结果。

## 有助于加强安全的协议

### Z-Wave {#z-wave---加密防护堡垒}

Z-Wave S2 使用 AES-128。核对无线电地区，配对后检查安全等级，并留意电池电量。

### Zigbee {#zigbee---安全的网状网络}

Zigbee 使用 AES-128 和由路由设备形成的网状网络。配对后关闭入网许可，并在使用位置检查覆盖。

## 总结

根据设备和自动化规则选择硬件。扩大安装范围之前，先验证本地运行结果。

______

## 参考资料

1. [Amazon Echo (4th Gen)](https://amzn.to/43RJndY)
2. [Ring 门窗传感器六件装](https://amzn.to/3OFKRU0)
3. [Samsung SmartThings](https://amzn.to/4576RN0)
4. [Hubitat Home Automation Hub](https://amzn.to/47aa14B)
5. [Z-Wave技术](https://z-wavealliance.org/z-wave-specifications/)
6. [Zigbee Alliance](https://csa-iot.org/all-solutions/zigbee/)
