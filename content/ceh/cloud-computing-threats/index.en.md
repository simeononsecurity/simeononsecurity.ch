---
title: "CEH v13: Cloud Computing Threats"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master cloud computing threats for the EC-Council Certified Ethical Hacker (CEH v13) exam. Learn the shared responsibility model, cloud misconfigurations, IAM weaknesses, ScoutSuite, Pacu, container escape, and CSPM."
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "cloud computing threats", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/cloud-computing-threats-ceh-v13.webp"
coverAlt: "An illustration of a cloud computing environment showing stylized cloud icons and digital locks, set against a dark background with abstract network connections, depicting threats to cloud security."
coverCaption: "Master Cloud Computing Threats for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**Cloud Computing Threats** targets cloud environments in the **EC-Council CEH v13** course. This module covers the shared responsibility model, common misconfigurations, identity attacks, container risks, and controls for cloud workloads. Get authorization from the resource owner and check the provider's current testing rules before any test. Provider preapproval varies. [AWS permits testing of listed customer services without prior approval](https://aws.amazon.com/security/penetration-testing/), while some activities still require it. [Azure permits tests of customer resources without prior approval](https://learn.microsoft.com/en-us/azure/security/fundamentals/pen-testing) under its rules of engagement.

Customer misconfiguration, weak identity controls, and vulnerable applications create cloud exposure. This lesson shows where those gaps appear and how to assess them within an authorized scope.

## Shared Responsibility Model

The provider secures the cloud, and you secure what you put in it. The split shifts by service model.

| Model | Provider secures | You secure |
|-------|------------------|------------|
| **IaaS** | Hardware, hypervisor | OS, apps, data, IAM |
| **PaaS** | OS, runtime | Apps, data, access |
| **SaaS** | Most of the stack | Data, user access |

*A misread of this model is the root cause of most cloud incidents.*

To compare the major platforms, see [AWS vs Azure vs Google Cloud Platform](/articles/aws-vs-azure-vs-google-cloud-platform/).

## Common Cloud Misconfigurations

Attackers scan for predictable mistakes that expose data and control.

- **Open storage buckets** leave S3 or blob storage public to the internet.
- **Exposed APIs** and metadata endpoints leak credentials and tokens.
- **Weak IAM policies** grant broad permissions with wildcards.
- **Hardcoded keys** sit in source code, containers, and config files.

The **instance metadata service** is a frequent target. A server-side request forgery flaw can pull temporary credentials from it.

```bash
# Classic IMDSv1 credential theft from a vulnerable host
curl http://169.254.169.254/latest/meta-data/iam/security-credentials/
```

IMDSv2 requires a session token and blocks this simple request, so enforce it.

## Cloud Auditing Tools

You assess cloud posture with purpose-built tools.

| Tool | Use |
|------|-----|
| **ScoutSuite** | Multi-cloud configuration audit |
| **Pacu** | AWS exploitation framework |
| **CloudSploit** | Misconfiguration scanning |

These tools map permissions, find public resources, and flag risky settings across an account.

## Container and Serverless Risks

Containers add their own attack surface. **Container escape** breaks out of a container to the host when the runtime is misconfigured or over-privileged.

- **Privileged containers** share the host kernel with full rights.
- **Exposed Docker sockets** hand an attacker control of the host.
- **Vulnerable images** ship with known CVEs and embedded secrets.

To understand the isolation tradeoffs, read [Docker vs VMs](/articles/docker-vs-vms/).

## Cloud Defense

| Control | Purpose |
|---------|---------|
| **CSPM** | Finds and fixes misconfigurations continuously |
| **CSPM** | Detects misconfigurations and may propose or apply remediation according to configuration |
| **Least privilege** | Limits IAM roles to required actions |
| **Encryption** | Protects data at rest and in transit |
| **Logging** | Records API calls for detection and forensics |

Least-privilege IAM and continuous posture management stop most cloud attacks before they start.
Least-privilege IAM and posture management reduce exposure, but they do not prevent every cloud attack. Protect identities and workload credentials, monitor control-plane activity, test recovery, and review provider and tenant boundaries.

## Separate deployment rights from runtime access

A team deploys a **serverless function** to resize images. The build service publishes code. The function reads uploaded images and writes thumbnails. An administrator grants both identities the same storage permissions, including permission to delete originals.

Split the roles and remove unnecessary access. In a disposable lab, the **runtime identity** should produce a thumbnail while policy denies removal of the source image. Check the audit record for the caller and decision. *A posture alert documents a policy concern. Verify remediation independently.*

## Separate CSPM findings from automated remediation

Cloud security posture management (CSPM) tools detect and report configuration risks. Some products also offer remediation, but an enabled action can change production resources. Start in read-only mode, validate the finding and affected resource, and route any proposed change through the approved owner and change process. Record whether a result was detected, proposed, approved, executed, and verified.

## Identify the container boundary

A container image packages the application and its dependencies. A running container uses an isolated process environment and generally shares the host kernel. A virtual machine has its own guest kernel. When reviewing a container finding, identify the running image, workload identity, host or node, and exposed mounts. A patched image in a registry gives no assurance that existing replicas use it.

**Verify a rollout with three replicas.** The registry lists an approved patched digest. An inventory export shows two running replicas use that digest and one still runs the previous digest. Keep the finding open for the third replica. Ask the workload owner to verify the rollout and record the digest, workload identity and timestamp for each running replica. Check whether an attached volume or runtime configuration changes the result of the original finding.

## Verify the affected cloud access decision {#verify-affected-cloud-access-decision}

A review report shows a cloud configuration changed successfully. The change ticket names a storage account in the test environment. The original access finding names a production resource. The production audit records an expired access grant and gives no application transaction result for the disputed request.

**Worked decision.** Keep the production finding open. Match the resource, environment, grant, and observed data-plane decision before accepting remediation. Ask the production service owner to verify the current effective access and record both the intended denial and an approved access result. Retain the test change as evidence for its own environment.

## Next Steps

Continue with [Cryptography and PKI](/ceh/cryptography-and-pki/). Review the previous module on [IoT and OT Hacking](/ceh/iot-ot-hacking/), compare providers in [AWS vs Azure vs Google Cloud Platform](/articles/aws-vs-azure-vs-google-cloud-platform/), and study isolation in [Docker vs VMs](/articles/docker-vs-vms/). Return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
