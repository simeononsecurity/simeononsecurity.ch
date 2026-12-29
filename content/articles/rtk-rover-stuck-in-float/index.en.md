---
title: "Why Your RTK Rover Stays in Float"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Diagnose an RTK rover stuck in float by comparing correction age, incoming RTCM messages, and the UM980 fix state."
genre: ["Satellite Navigation"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "GNSS Troubleshooting"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Illustration of a GNSS rover, a reference station, and the correction stream between them."
coverCaption: ""
---

Yesterday, a survey crew checked its UM980 rover on a known mark and got **RTK Fixed**. Today, the same mark and the same correction service leave the rover in **Float**. The client says it is connected. Should the crew investigate the correction link or move the antenna?

**Start at the rover and put three records on one timeline.** Compare the correction messages that arrive, the age of the corrections the receiver reports using, and the fix state it reports. If frames stop arriving before the solution drops, trace delivery. If compatible observations keep arriving and the receiver reports using fresh corrections, check satellite tracking and whether the reference source fits the site. The crew in this example is fictional. The software run below shows how to follow the evidence before changing anything in the field.

## Why the same mark no longer gives a fixed solution

**Float describes the receiver’s estimate of the carrier phase ambiguities.** The receiver measures the phase of a radio wave, but it does not initially know the whole number of wavelengths between the satellite and the antenna. A float solution estimates those unknowns as real numbers. A fixed solution resolves them as integers. Tracking continuity, the measurements shared with the reference, and the geometry of the usable satellites affect that resolution. Standing in yesterday’s spot does not recreate yesterday’s satellite geometry or signal conditions. [ESA’s RTK fundamentals](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Connection, correction use, and ambiguity resolution answer different questions.** The client may keep its network session open while the bridge stops writing to the receiver. The bridge may write complete but stale frames. The receiver may use fresh corrections and still need more continuous phase measurements to resolve the ambiguities. A satellite count alone does not show which frequencies and satellites the reference and rover both observed. Compare the three records before deciding which change to test.

## Follow one observation from the base to the rover

**RTCM is the data format. NTRIP is one way to carry it.** A base or network service supplies a stream to a caster. The client selects a named stream, or mountpoint, and forwards its bytes to the receiver’s correction input. A radio can deliver RTCM to the same input without a caster or mountpoint. The checks at the rover are the same in either case. Trace the upstream hops only once you know what the rover is getting. [BKG’s NTRIP overview](https://igs.bkg.bund.de/ntrip/about)

For the crew’s network feed, first ask if the mountpoint provides a **virtual reference station (VRS)**. A VRS service needs the rover’s location, typically from live NMEA GGA messages sent by the client. Verify updates are reaching the service if the provider requires them. This outbound copy of GGA helps select or generate the reference. The GGA sentence you record locally is also where you read the rover’s fix quality. For a direct base-to-rover radio link, focus on the base output and local radio path. [Unicore’s connection and GGA instructions](https://en.unicore.com/faq/)

**Observe the input before touching the setup.** Capture passively on the receiver side of the bridge if available. Otherwise, record exactly what the bridge forwards and mark the log as a bridge-side observation. Check the selected receiver input, serial settings, and wiring separately. A caster-side log cannot prove the bridge delivered those bytes, and a bridge-side log does not prove the receiver accepted them.

Run the input through an **RTCM 3 decoder that validates each frame’s checksum**. For each valid frame, record the arrival time and type. Include the reference station ID and observation epoch where present. Here is what the crew looks for in the decoded feed.

| What arrives | What to check |
| --- | --- |
| **Reference coordinates** | Type `1005` supplies reference antenna coordinates. Type `1006` adds antenna height. Wait for the provider’s specified interval before treating a slower reference message as missing. |
| **Phase observations** | Multiple Signal Messages (MSM) carry observations by constellation. For example, `1074` is GPS MSM4 and `1094` is Galileo MSM4. Verify compatible recurring observations for signals tracked at both ends. |
| **Valid frames with repeated epochs** | A fresh host timestamp shows arrival. Use the observation epochs within the stream to see whether the source measurements advance or a bridge is delivering delayed data. |

**Start with the configured message set.** Use the provider’s required message list for your feed. Verify the rover supports the provider’s format and signals. Compare station IDs among the coordinate and observation messages meant to describe the same reference. After a reconnect, record any station or coordinate change and check it against expected VRS or provider behavior. The [Unicore N4 commands reference, revision 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf) lists the RTCM messages in Appendix 2. The [u-blox RTCM interface description](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf) shows the RTCM frame fields and the distinction between a checked frame and a used message.

## Put receiver output beside the input log

**Use one host clock.** Timestamp the RTCM capture and the receiver output as the host sees each event. Use one collector or synchronize the logs before comparing them. Keep the receiver’s observation epoch separate from the host arrival time and the receiver’s reported differential age. For cadence checks, compare successive epochs in the same message family. For absolute epoch-to-arrival comparisons, first account for the clocks and the time scale used by the message.

Record **receiver firmware, the chosen stream, the port settings, and the antenna setup**. Use an existing receiver readout if the logs are present. Otherwise, send the documented output requests from the receiver terminal and record the old output settings so you can restore them.

**Keep the serial path explicit.** UPrecise shows receiver messages in its Data Stream window and receives network corrections through its RTCM tool. Use one owner of a given serial port, or a separate configured logging port, if your tools cannot share the connection. The requests below are for diagnosis. Leave the saved configuration alone. [Unicore’s UPrecise instructions](https://en.unicore.com/faq/)

1. **Fix quality.** Send `GPGGA 1` on the current receiver port to request the GGA sentence at 1 Hz. The command name starts with GP. The documented output example starts with `$GNGGA`. Identify the GGA sentence type and allow for the talker prefix. Split the sentence at the commas and keep empty fields. After the header, `qual` is the sixth comma-separated value. That is item 7 in Unicore’s table, which counts the header. `4` is RTK Fixed, `5` RTK Float, and `1` single-point positioning.
2. **Age the receiver reports.** Request `BESTNAVA 1` for the ASCII `BESTNAV` log at 1 Hz. Find the separator (`;`) between the header and payload. The position `diff_age` is the 12th comma-separated payload value, immediately after the station ID. It is item 13 in Unicore’s table because the manual counts the header. Use the first differential-age field, which belongs to position. The log also has a velocity age field. Unicore defines a position age of zero as no differential correction in use. See sections 7.2.3 and 7.5.22 of the N4 reference.

**Use a rolling view of the three records.** For each receiver sample, note whether you saw a valid observation frame at the correction input since the previous sample. Preserve the actual frame timestamps as well. If a valid observation arrives after the receiver sample, compare it with the next sample. That distinction matters when you are trying to tell whether a short gap caused a change in fix.

## Rehearse a correction outage with the antenna still

The crew needs a comparison before deciding whether today’s **Float** is a transport problem. Use a stationary antenna outdoors and a correction source that already gives a stable fixed solution. If today’s feed never fixes, do this exercise with a known-good feed. Run it while no positioning task depends on the receiver’s output.

1. **Record the baseline.** Log a stable interval at GGA quality `4`, recurring observation messages, and the usual differential age. Compare the reference messages over their expected interval.
2. **Interrupt only the rover’s correction path.** Pause forwarding at the client or bridge and mark the last valid observation. Keep the receiver and its logging powered. Keep the antenna and base in place. Choose a safe maximum pause before the test and end the pause at that limit. If quality stays `4`, record that outcome.
3. **Restore the same live feed.** Discard queued stale frames. Mark the first fresh observation and the first sustained return to `4`, if it occurs. Repeat with the same setup. Recovery may include Float, return directly to Fixed, stay in Float, or show no state change if the outage never broke the fix.

**Software simulation.** In this deterministic rehearsal, the input is synthetic events labeled with RTCM types. The run uses no wire frames, UM980 input, or field capture. The simulator records `1005` and `1074` at seconds 0 and 9, only `1074` at other active seconds, and no events from seconds 4 through 8. Each observation arrives 0.4 seconds after its epoch.

The model switches to **Float** at an observation age of 3 seconds and to **single-point positioning** at 5 seconds. Three consecutive resumed observation events restore **Fixed** in the model. These settings apply only to the simulator. The UM980’s firmware, configuration, and conditions determine actual transitions. Section 4.44 of the N4 reference documents a configurable maximum RTK data age. Check applicability for the installed build and record the current setting where available. Leave the setting in place during the test.

| Time (s) | RTCM type events | Age (s) | GGA quality |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | None | 3.4 | `5` |
| 8 | None | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

At second 6, the missing frames and rising age point to **lack of new corrections**. At second 8, zero means the model uses no corrections. At second 9, the first fresh events restore a low age immediately but the solution is still Float. If you compared only fix quality at seconds 6 and 9, you would miss the difference between an interrupted feed and a recovering solution.

## Decide what to change and verify the result

**Back with the fictional crew, the client stays connected.** The bridge input shows advancing observation epochs and valid RTCM checksums. The capture at the UM980 correction input shows no new observation frames, the reported age rises, and GGA stays at Float. The crew checks the forwarding configuration and finds the bridge reconnected to a different serial port. They select the intended receiver input. At the rover, observation epochs advance again, reported correction age returns to the known-good range, and GGA quality holds at `4`. The antenna stays in place.

- **No new valid frames at the rover.** Move one hop upstream. Compare the bridge’s input and output and the receiver input. If the bridge has current observations but the receiver does not, check the selected serial port, baud rate and connection. If the bridge sees none, check the client, caster and mountpoint, or the radio link for a radio-fed receiver. Check live GGA delivery for a VRS that needs it.
- **Valid frames arrive, but age stays high or reads zero without a fix.** Check whether observation epochs advance, then check station identity, reference coordinates, and support for the message types and common signals. Test a known-good mountpoint serving the same location, with the same antenna and rover settings. Change one input at a time so you can attribute the difference.
- **The receiver uses fresh corrections and stays in Float.** Compare common satellites and signals, then try open sky away from walls, roofs, vehicles and other reflectors. Check antenna mounting, cable condition and compatibility with the bands in use. Consider the distance to the physical base and the network service’s coverage. A longer baseline makes atmospheric effects less alike at the two ends. A reflected signal can still corrupt the rover’s phase estimate close to the base. [ESA’s RTK error discussion](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Finish at the known mark.** When the crew has isolated one change, return to its checkpoint and log all three records again. Compare the resulting position against the mark in the project’s coordinate reference and verify antenna height and applicable project tolerance. For important work, repeat the check after an independent initialization at a suitable time. A Fixed label tells you the receiver settled on an integer solution, while the known mark tests whether the resulting position is fit for the job. In this fictional case, the crew’s project allows a difference of 3 cm horizontally and 5 cm vertically at the checkpoint. After a fresh initialization, GGA quality holds at `4` again and the checkpoint comparison meets both limits. Their job record identifies the intended receiver port, the restored flow of advancing observations, and the checkpoint comparison. Record those same facts for your own crew. [NOAA NGS field guidelines for single-base real-time GNSS](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

If the crew traces the interruption upstream to its own station, use the [ESP32 and UM980 base station setup guide](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/) to check correction output and its connection to the caster.
