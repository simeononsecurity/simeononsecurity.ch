---
title: "NIST SP 800-88 Rev. 2 Media Sanitization Guide"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Choose Clear, Purge, or Destroy for HDDs, SSDs, and removable flash under NIST SP 800-88 Rev. 2. Verify and document the result."
tags: ["Media sanitization", "NIST SP 800-88", "Hard drives", "SSDs", "USB flash drives", "Optical discs", "Data security"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "A person holding a USB flash drive near a shredder"
coverCaption: ""
---

Ordinary deletion or quick formatting leaves sensitive files recoverable on some retired hard drives, SSDs, and USB drives. How should you sanitize yours before reuse or disposal? Choose **Clear, Purge, or Destroy** based on the storage technology, data sensitivity, destination, and organizational policy. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) superseded Revision 1 in September 2025.

{{< section-alias "why-sanitize-removable-media" "nist-800-88-revision-1-types-of-destruction" "physical-destruction" "clearing" "purging" >}}

## Clear, Purge, and Destroy

- **Clear** uses logical techniques across all user-addressable storage locations. The goal is protection against simple, non-invasive recovery through the user interface.
- **Purge** makes recovery infeasible with state-of-the-art laboratory techniques and leaves the medium potentially reusable. Prefer Purge where possible. Depending on the device, an approved technique might use a dedicated overwrite command, block erase, or cryptographic erase. Repeating a host overwrite does not turn Clear into Purge.
- **Destroy** makes recovery infeasible with state-of-the-art laboratory techniques and prevents reuse for storage. Use approved equipment and a process suited to the medium.

Rev. 2 gives the decision and assurance framework. For device-specific techniques, consult [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) or another standard your organization accepts. Check the exact model and interface against the approved procedure.

## Choose a technique for the medium

- **Magnetic HDD.** When policy accepts Clear, use an approved overwrite across all user-addressable locations. For Purge, use an approved device-native technique with documented coverage of areas ordinary writes cannot reach, such as remapped sectors. Approved degaussing is an option for compatible magnetic HDDs if reuse is unnecessary.
- **SSD.** Wear leveling, spare capacity, and remapped blocks limit what host overwrites reach. For Purge, use a supported, approved device sanitize technique such as block erase or qualifying cryptographic erase. Degaussing is ineffective on SSDs.
- **USB flash drive or memory card.** When policy accepts Clear, use an approved technique covering all user-addressable storage. Verify whether the exact device and connection expose an approved Purge technique. If Purge is required and unavailable or unverifiable, use approved destruction.
- **Optical disc.** When an approved logical technique cannot provide the required protection, such as for a write-once CD, DVD, or Blu-ray disc, use approved destruction suited to optical media.

Rely on **cryptographic erase** only if suitable encryption protected all target data from the start or since the last effective sanitization, and the procedure sanitizes every relevant key copy, including recoverable backups or escrow copies. Confirm implementation assurance and key coverage before selecting the technique. See [Rev. 2, section 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "conclusion" >}}

## Verify, validate, and record

1. **Verify execution.** Check completion status, errors, anomalies, and device health. For destruction, inspect the remnants and confirm the equipment used.
2. **Validate the result.** Decide whether the technique and evidence meet the required protection. If validation fails, keep the device in controlled custody and use another approved technique or escalate to a stronger method.
3. **Record disposition.** Log the device identifier, media type, method, technique, operator, date, verification evidence, validation decision, and destination. See [Rev. 2, sections 4.5–4.6 and Appendix C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

For example, consider an SSD with sensitive data leaving your organization. If policy requires Purge and the model supports approved block erase, record the command outcome and validate coverage before release. If the device reports an error and no approved Purge technique remains, hold the drive for approved destruction and record the disposition.

If a tool offers a legacy overwrite profile, check its actual coverage and approval before selecting a method. See the [history of DoD 5220.22-M overwrite profiles](/articles/dod-5220.22-m-data-sanitization-summarized/).
