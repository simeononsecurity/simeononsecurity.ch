---
title: "How to Verify ECC Memory on Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Check whether ECC is enabled on Linux. Compare hardware support, firmware settings, and Linux memory error counters."
genre: ["Hardware Guides", "System Reliability"]
tags: ["ECC Memory", "Linux", "EDAC", "Memory Errors", "Homelab"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Illustration of a memory module above a dark motherboard with cyan traces"
coverCaption: ""
---

To check if **ECC memory** is enabled on Linux, verify the hardware combination, check the firmware’s active memory mode, and look for memory error reporting on the host. A zero reading means the counter recorded no errors of its type on the controller during the counting window. Missing counters leave Linux reporting unverified.

Run the checks on the **physical host** for your homelab server or network-attached storage (NAS). A VM sees the hardware and telemetry its hypervisor exposes. The [ECC memory explainer](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) covers how error correction protects data.

## Check hardware and firmware

Match the exact **CPU, motherboard or NAS model, and installed memory module part numbers** to the vendor’s documentation. Check the supported module type and slot population. Look for an explicit statement of system-level ECC support with your CPU and memory combination. DDR5 on-die ECC works inside each DRAM chip and leaves the link to the memory controller outside its coverage. [Kingston’s DDR5 on-die ECC explanation](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

In **BIOS or UEFI**, check the active memory mode if the vendor displays one. Record the firmware version and the exact setting shown. If the board shows only `Auto`, check the vendor’s description for your configuration. An inventory entry leaves the active setting unresolved.

Use [dmidecode](https://www.nongnu.org/dmidecode/) to read **SMBIOS**, the hardware inventory supplied by firmware. Type 16 describes the physical memory array. Type 17 describes the installed memory devices. Read each populated slot’s part number and compare its `Data Width` and `Total Width` when both are available.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

A type 16 **`Error Correction Type`** of `Multi-bit ECC` describes firmware-reported support for the array. A wider total width is another clue. Confirm the configured mode with firmware or driver evidence before drawing a conclusion. [SMBIOS specification, types 16 and 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Read Linux memory error telemetry

Linux **EDAC** stands for error detection and correction. A supported reporting driver exposes memory controllers as `mc0`, `mc1`, and so on. Run this read-only check in a POSIX shell such as `sh`. [Linux EDAC documentation](https://docs.kernel.org/driver-api/edac.html)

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

**`ce_count`** counts correctable errors. **`ue_count`** counts uncorrectable errors. Use **`seconds_since_reset`** to interpret the counting window when the driver exposes this field. If present, `dimm_edac_mode` under a `dimm*` or `rank*` directory describes the driver-reported mode for the corresponding module or rank. [Linux EDAC sysfs interface](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

If the loop prints no usable counts, check the **current boot’s kernel log**. On a systemd host, run the command below. Elsewhere, inspect the kernel log with `sudo dmesg`. Look for an explicit memory report. A driver banner or a generic hardware error message leaves memory reporting unresolved.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

Some systems report errors through **firmware-first reporting**, where firmware passes an error record to the OS. Look for a memory section in the record. Read the surrounding event in the full log and check the hardware management log if your system has one. A quiet log leaves event delivery unverified. If log access fails, record the access failure separately. [Linux firmware error record format](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Compare two homelab hosts

These **illustrative examples** show how to read the same firmware inventory claim with different Linux evidence.

| Evidence | Host A, Linux counters | Host B, no usable counters |
| --- | --- | --- |
| Hardware | Vendor supports the installed CPU, board, and DIMMs | Vendor supports the installed CPU, board, and DIMMs |
| Firmware | SMBIOS lists `Multi-bit ECC`. Active ECC mode displayed | SMBIOS lists `Multi-bit ECC`. Active mode unavailable |
| Linux | `mc0/ce_count 0` and `mc0/ue_count 0` | No readable EDAC counts or memory error records for the current boot |
| Record | ECC enabled per firmware. Linux counters available with zero recorded errors | ECC support documented. Active mode and Linux reporting unverified |

*On Host A, zero describes the observed interval. On Host B, record the missing evidence and check the vendor’s documented reporting path.*

## Save your evidence checklist

- **Hardware:** Record the CPU, board or NAS model, and installed DIMM part numbers. Save the vendor’s supported configuration.
- **Firmware:** Record the firmware version, active memory mode when shown, and SMBIOS correction type separately.
- **Linux:** Record the kernel version from `uname -r`, controller name, CE and UE counts, reset window if available, and any memory-specific log records.
- **Decision:** Mark active ECC and Linux reporting separately. Save a dated baseline. If corrected errors recur, compare readings within the same counting window and follow the vendor’s diagnostics.
