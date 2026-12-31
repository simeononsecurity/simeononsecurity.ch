---
title: "DoD 5220.22-M Overwriting and Current Media Sanitization"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Learn what the legacy DoD 5220.22-M overwrite label meant and how to select and verify a current media sanitization method."
tags: ["DoD 5220.22-M", "Media sanitization", "NISPOM", "NIST SP 800-88", "Data overwrite", "Data security"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "A hard drive with a symbol representing secure data erasure"
coverCaption: ""
---

Your disk-wiping tool offers a **DoD 5220.22-M** preset. Should you use it to release a retired drive? Treat the label as a historical overwrite profile. Choose a technique based on the device, its data sensitivity, its destination, and the rules covering the media. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) gives the current media sanitization framework.

{{< section-alias "what-is-the-dod-522022-m-specification" "why-is-the-dod-522022-m-specification-important" >}}

## What the historical label meant

DoD 5220.22-M was the **National Industrial Security Program Operating Manual (NISPOM)**. An older clearing and sanitization matrix listed an overwrite sequence for applicable magnetic disks. The sequence wrote a character, its complement, and a random character, then verified the result. The matrix barred this method for sanitizing media with Top Secret information. See [the historical NISPOM matrix, method d](https://allegrosupport.com/products/d522022m.pdf).

DoD removed the overwrite specifications from the manual in 2006. The current [NISPOM Rule, 32 CFR Part 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117), governs protection of classified information in the National Industrial Security Program. For covered classified media, follow applicable contract requirements and guidance from the cognizant security agency. See §§ 117.15(g) and 117.18 and [NIST Rev. 2, section 3.1.1, footnote 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "implementing-the-dod-522022-m-specification" "how-is-the-dod-522022-m-specification-used" "examples-of-dod-522022-m-compliant-data-sanitization-software" >}}

## Choose a current method and tool

- **Magnetic HDD.** An approved overwrite of all user-addressable storage fits Clear when policy accepts this level. If policy requires Purge, choose an approved technique with the required device coverage.
- **SSD, USB flash drive, or memory card.** Ordinary overwrite passes miss storage areas the host cannot address. Use an approved, supported device technique if Purge is required. If Purge is required and no approved technique is both available and verifiable, use approved destruction.
- **Tool evidence.** Check the exact model and interface, covered storage areas, reported errors, and the records the tool produces. A vendor preset or pass count alone does not demonstrate compliance or effective sanitization.

The [NIST Rev. 2 media sanitization guide](/articles/nist-800-88-ways-of-sanitizing-removable-media/) explains the Clear, Purge, and Destroy decision, including cryptographic erase prerequisites and the device standards that Rev. 2 points to.

{{< section-alias "compliance-with-the-dod-522022-m-specification" "conclusion" >}}

## Verify the result before release

Check completion status and errors or, for destruction, inspect the remnants. Validate the result against your policy and target data. Record the device, method, technique and tool, operator, date, verification evidence, validation decision, and disposition. Keep failed devices in controlled custody while you select another approved technique or escalate. See [NIST Rev. 2, sections 4.5–4.6 and Appendix C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

For example, if a policy requires Purge before a USB flash drive leaves your organization, a successful three-pass report for ordinary host writes does not meet the requirement. If you have no approved Purge technique for the device, document the rejection and use approved destruction before release from custody.
