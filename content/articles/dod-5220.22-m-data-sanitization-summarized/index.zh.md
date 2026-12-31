---
title: "DoD 5220.22-M 覆写与现行存储介质净化方法"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "了解旧版 DoD 5220.22-M 覆写预设的含义，以及如何选择和验证现行存储介质净化方法。"
tags: ["DoD 5220.22-M", "存储介质净化", "NISPOM", "NIST SP 800-88", "数据覆写", "数据安全"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "带有安全擦除数据标志的硬盘"
coverCaption: ""
---

磁盘擦除工具提供了 **DoD 5220.22-M** 预设。退役硬盘移交前，应当使用该预设吗？这个名称指的是一种旧版覆写配置。选用技术时，应考虑设备、数据敏感性、介质去向和适用规定。[NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) 给出了目前的存储介质净化框架。

{{< section-alias "什么是-dod-522022-m-规范" "为什么-dod-522022-m-规范很重要" >}}

## 旧版名称的含义

DoD 5220.22-M 曾是美国的**国家工业安全计划操作手册（NISPOM）**。早期清除与净化矩阵曾列出适用于特定磁性硬盘的覆写顺序：依次写入一个字符、将该字符逐位取反所得的值以及一个随机字符，随后验证结果。该矩阵禁止将这种方法用于净化含有绝密信息的介质。参见 [NISPOM 历史矩阵中的方法 d](https://allegrosupport.com/products/d522022m.pdf)。

美国国防部于 2006 年从手册中删除了覆写规范。现行 [NISPOM 规章（美国《联邦法规汇编》第 32 编第 117 部分）](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) 规定了美国国家工业安全计划中涉密信息的保护要求。对规章涵盖的涉密介质，应遵守适用的合同要求及主管安全机构的指导。参见第 117.15(g) 和 117.18 节，以及 [NIST 第 2 版第 3.1.1 节脚注 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf)。

{{< section-alias "实施-dod-522022-m-规范" "dod-522022-m-规范如何使用" "符合-dod-522022-m-的数据清除软件示例" >}}

## 选择现行方法和工具

- **磁性硬盘（HDD）。** 如果政策允许采用 Clear（清除），可使用获准技术覆写所有用户可寻址的存储区域。如果政策要求 Purge（彻底净化），应选择能够覆盖设备所需区域的获准技术。
- **固态硬盘（SSD）、U 盘或存储卡。** 普通覆写无法触及主机不可寻址的区域。如果要求 Purge，应使用设备支持的获准技术。如果没有既可用又可验证的获准 Purge 技术，则采用获准方式销毁。
- **工具提供的证据。** 核对具体型号和接口、覆盖的存储区域、报告的错误以及工具生成的记录。仅凭厂商预设或覆写次数，无法证明合规或有效净化。

[NIST 第 2 版存储介质净化指南](/articles/nist-800-88-ways-of-sanitizing-removable-media/) 介绍了如何在 Clear（清除）、Purge（彻底净化）和 Destroy（销毁）之间选择，还说明了加密擦除的前提条件及第 2 版引用的设备标准。

{{< section-alias "遵守-dod-522022-m-规范" "结论" >}}

## 移交前验证结果

检查完成状态和错误，或在销毁后检查残留物。依据政策和目标数据判断结果是否有效。记录设备、方法、技术和工具、操作人员、日期、验证证据、有效性判定以及最终去向。净化失败的设备应继续受控保管，直至选定其他获准技术或将问题上报。参见 [NIST 第 2 版第 4.5–4.6 节及附录 C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf)。

例如，如果政策规定 U 盘离开组织前必须完成 Purge，那么主机执行三遍普通写入的成功报告并不能满足要求。如果该设备没有获准的 Purge 技术，应记录拒绝此次结果的决定，并在解除受控保管前以获准方式销毁。
