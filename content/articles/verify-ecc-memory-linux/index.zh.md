---
title: "如何在 Linux 上验证 ECC 内存"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "检查 Linux 主机是否已启用 ECC。对照硬件支持、固件设置和 Linux 内存错误计数。"
genre: ["硬件指南", "系统可靠性"]
tags: ["ECC 内存", "Linux", "EDAC", "内存错误", "家庭实验室"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "带有青色走线的深色主板上方悬着一条内存模块的插图"
coverCaption: ""
---

要检查 Linux 主机是否启用了 **ECC 内存**，请核实硬件组合、查看固件当前采用的内存模式，并检查主机是否报告内存错误。某个可读取的计数器为零，说明在其计数时段内，该控制器没有记录该类型的错误。缺少计数器时，Linux 的报告情况仍需验证。

请在家庭实验室服务器或网络附加存储（NAS）的 **物理主机** 上执行检查。虚拟机只能看到虚拟机管理程序公开的硬件及遥测数据。[ECC 内存原理](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/)介绍纠错如何保护数据。

## 检查硬件和固件

在厂商文档中核对 **CPU、主板或 NAS 的确切型号，以及已安装内存模块的部件编号**。检查受支持的模块类型和插槽安装方式。查找厂商明确说明当前 CPU 和内存组合支持系统级 ECC 的内容。DDR5 片上 ECC 在每颗 DRAM 芯片内部运行，芯片与内存控制器之间的链路不在其保护范围内。[金士顿对 DDR5 片上 ECC 的说明](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

如果厂商在 **BIOS 或 UEFI** 中显示当前内存模式，请检查该模式。记录固件版本及界面显示的确切设置。如果主板只显示 `Auto`，请查阅厂商对当前配置的说明。硬件清单中的条目无法确定实际生效的设置。

使用 [dmidecode](https://www.nongnu.org/dmidecode/) 读取 **SMBIOS**，即固件提供的硬件清单。类型 16 描述物理内存阵列。类型 17 描述已安装的内存设备。读取每个已装入内存的插槽所对应的部件编号。若同时提供 `Data Width` 和 `Total Width`，请对比两者。

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

类型 16 的 **`Error Correction Type`** 若为 `Multi-bit ECC`，表示固件报告该阵列支持这种纠错方式。总位宽大于数据位宽也是一个线索。得出结论前，请用固件或驱动程序提供的证据确认配置模式。[SMBIOS 规范中的类型 16 和 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## 读取 Linux 内存错误遥测数据

Linux 的 **EDAC** 指错误检测与纠正。支持报告功能的驱动程序将内存控制器公开为 `mc0`、`mc1` 等。在 `sh` 等 POSIX 命令解释器 中执行以下只读检查。[Linux EDAC 文档](https://docs.kernel.org/driver-api/edac.html)

```sh
for mc in /sys/devices/system/edac/mc/mc[0-9]*; do
  [ -d "$mc" ] || continue
  for field in mc_name ce_count ue_count seconds_since_reset; do
    [ -r "$mc/$field" ] || continue
    printf '%s/%s ' "${mc##*/}" "$field"
    cat "$mc/$field"
  done
done
```

**`ce_count`** 统计可纠正错误。**`ue_count`** 统计不可纠正错误。如果驱动程序提供 **`seconds_since_reset`**，请用它判断计数所涵盖的时段。如果 `dimm_edac_mode` 存在于 `dimm*` 或 `rank*` 目录下，该字段说明驱动程序报告的对应模块或内存秩的模式。[Linux EDAC 的 sysfs 接口](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

如果循环未输出可用的计数，请检查 **本次启动的内核日志**。在使用 systemd 的主机上运行下面的命令。其他系统请使用 `sudo dmesg` 查看内核日志。查找明确指向内存的报告。驱动程序的启动信息或笼统的硬件错误消息不足以确认内存错误报告情况。

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

有些系统使用 **固件优先报告** 机制。固件会把错误记录传递给操作系统。在记录中查找内存部分，并在完整日志中阅读该事件前后的条目。如果系统有硬件管理日志，也请检查该日志。如果日志没有相关条目，事件是否成功传递仍需验证。如果无法访问日志，请单独记录访问失败的情况。[Linux 固件错误记录格式](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## 对比两台家庭实验室主机

以下 **示例** 说明如何结合不同的 Linux 证据，解读固件清单中同一项声明。

| 证据 | 主机 A，有 Linux 计数器 | 主机 B，没有可用的计数器 |
| --- | --- | --- |
| 硬件 | 厂商支持已安装的 CPU、主板和 DIMM | 厂商支持已安装的 CPU、主板和 DIMM |
| 固件 | SMBIOS 列出 `Multi-bit ECC`。界面显示当前 ECC 模式 | SMBIOS 列出 `Multi-bit ECC`。无法查看当前模式 |
| Linux | `mc0/ce_count 0` 和 `mc0/ue_count 0` | 本次启动没有可读取的 EDAC 计数或内存错误记录 |
| 记录 | 固件显示 ECC 已启用。Linux 计数器可用，记录的错误数为零 | 文档说明支持 ECC。实际生效的模式和 Linux 报告情况仍需验证 |

*主机 A 的零值只说明观察时段内的情况。对主机 B，请记录缺失的证据，并查看厂商文档所述的报告渠道。*

## 保存核查记录

- **硬件：** 记录 CPU、主板或 NAS 的型号，以及已安装 DIMM 的部件编号。保存厂商列出的受支持配置。
- **固件：** 分别记录固件版本、当前内存模式（若有显示）和 SMBIOS 纠错类型。
- **Linux：** 记录 `uname -r` 返回的内核版本、控制器名称、CE 和 UE 计数、重置后的计数时长（若可获取），以及明确涉及内存的日志记录。
- **结论：** 分别记录 ECC 是否已启用以及 Linux 是否报告内存错误。保存带日期的基准记录。如果已纠正的错误反复出现，请比较同一计数时段内的读数，并按厂商的诊断流程处理。
