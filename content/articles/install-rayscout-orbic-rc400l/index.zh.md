---
title: "通过已授权的 USB 访问在 Orbic RC400L 上安装 RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "运行 RayScout 演示，或在已获授权 USB 管理员访问权限的 Orbic RC400L 上安装 hub。"
genre: ["无线安全", "隐私", "网络诊断"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "安装"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "一台小型热点通过 USB 连接到笔记本电脑的编辑插图。"
coverCaption: ""
---

将项目的 ARMv7 控制中心 复制到 Orbic RC400L 上即可安装 RayScout。请确认**现有 USB 调试会话已拥有管理员访问权限**。在前台启动 hub，并通过 USB 转发打开控制面板。对于原厂 Orbic 或尚无管理员访问权限的设备，请先运行下方的桌面演示。该演示会在相同界面中显示模拟观测数据。

本指南针对 **v1.0.1** 版本。桌面可执行文件是各自操作系统的安装程序。单独的 `rayscout-linux-armv7` 文件才是本指南使用的 hub 二进制文件。安装程序和带标签的 README 在菜单选项上有所不同，网络安装程序依赖设备的特权访问路径。下面的直接复制流程使用现有 USB 会话。我们已对照带标签的源代码检查该流程，但尚未在设备上运行验证。[RayScout v1.0.1 版本](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## 检查设备并下载文件

1. 查看设备标签。使用运行正常 EFF Rayhunter 的 **Orbic RC400L**。外观相似的 RC400LX 或其他受 Rayhunter 支持的设备需要单独的兼容性依据。[RayScout 硬件要求](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. 导出需要保留的 Rayhunter 录制内容，并将其存放在热点之外。给设备充电，然后用支持数据传输的 USB 线连接到已安装 Android Debug Bridge (ADB) 的电脑。[EFF 录制控制](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Android Debug Bridge 文档](https://developer.android.com/tools/adb)
3. 从带标签的版本下载 `rayscout-linux-armv7`，并从[相同标签下载 `rules.json`](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json)。在 macOS 上运行 `shasum -a 256 rayscout-linux-armv7`，在 Linux 上运行 `sha256sum rayscout-linux-armv7`，或在 PowerShell 中运行 `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256`，计算二进制文件的 SHA-256。将完整值与 [GitHub v1.0.1 版本元数据](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1)中 ARMv7 资源的 `digest` 比较。两者一致即可确认下载文件与已发布资源相符。

## 通过 USB 传输并启动 hub

在电脑上检查 USB 会话。此流程只连接 Orbic。等 ADB 将目标设备列为 `device`，且现有 shell 返回 `uid=0` 后再继续。如果 ADB 显示 `unauthorized`，或 shell 返回其他用户 ID，请先停止，不要复制文件。[ADB 设备与 shell 文档](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

在包含两个下载文件的文件夹中，将以下内容保存为 `config.json`。两个监听器都绑定到设备的 loopback 接口。此示例使用独立数据目录，并在检查控制面板时关闭 GPS 转发。

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

创建新的暂存目录。这些步骤会安装一份独立的二进制副本，不会更改启动和防火墙设置。[RayScout 配置源代码](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

只有当 ADB 输出 **Staging directory created** 时才继续。按顺序运行以下命令。如果传输文件或更改权限失败，请停止。

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

在 Orbic 命令行 中以前台方式启动 hub。

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

保持该终端打开。在第二个终端中设置电脑端口转发。`--no-rebind` 可防止 ADB 替换电脑端口上已有的转发规则。[ADB 命令参考](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

转发成功后，在连接的电脑上打开 **`http://127.0.0.1:8090`**。如果 ADB 报告冲突，请停止并检查现有映射。确认控制面板已加载并显示 Rayhunter 状态，再与热点 Wi-Fi 上的 Rayhunter 面板进行比较。观察到自有接入点的新数据，说明采集路径正常。等待采集器更新，并查看前台日志排查问题。

完成后，在运行 RayScout 的终端中按 **Ctrl+C**。如果创建了上面的转发规则，请运行 `adb forward --remove tcp:8090` 将其删除。暂存文件和已保存的会话仍位于 `/data/rayscout-local`。按此流程安装后，设备重启时需要手动启动 hub。配置为 Wi-Fi 访问的安装默认使用 **`http://192.168.1.1:8090`**。本 USB 配置使用转发到电脑的地址。[RayScout 启动源代码](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [RayScout 控制面板文档](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## 不使用 Orbic 体验控制面板

在 macOS 或 Linux 上安装受支持的 Go 工具链。该模块要求 Go 1.22 或更高版本。将 v1.0.1 源代码下载并解压到新目录，进入 `orbic-hub`，然后构建 hub 可执行文件。使用单独的配置，让演示将 HTTP、GPS 输入和会话文件保存在本地。[安装 Go](https://go.dev/doc/install) · [RayScout 模块](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

打开 **`http://127.0.0.1:8090`** 并等待模拟观测数据。我们在 Apple Silicon Mac 上进行了桌面测试，确认演示面板和示例观测数据正常。带标签的 v1.0.1 源代码内部报告版本 `1.0.0`，因此请用标签或已发布的摘要识别下载文件。按 **Ctrl+C** 停止演示。[RayScout 演示启动](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## 从合适的硬件开始

STS Collective 提供[预装设备和固件选择器的 Orbic](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)。如果商品说明提供 DagShell，请查找 RayScout。若要自行安装 hub，请在下单前确认设备标签为 RC400L，且已有 USB 管理员访问权限。符合条件的商品使用 **SIMEONONSECURITY** 可享最高 20% 折扣。

添加传感器或导出内容前，请阅读[RayScout 为 Rayhunter 增加了什么](/articles/rayscout-orbic-rc400l-rf-monitoring/)。使用 [Orbic 隐私实验室指南](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/)检查三项服务，或使用 [Rayhunter 故障排查指南](/articles/advanced-rayhunter-techniques-troubleshooting-2026/)诊断录制内容和设备。
