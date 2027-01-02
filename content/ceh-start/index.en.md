---
title: "EC-Council CEH v13 Course: Defensive Verification and Cryptographic Recovery"
date: 2025-01-01
toc: true
draft: false
description: "Study 20 CEH v13 modules across nine Blueprint 5.0 domains. Apply TLS, key replacement, and archive evidence checks in a cryptographic incident closeout exercise."
lastmod: 2027-01-02
genre: ["CEH Course", "Certified Ethical Hacker", "Ethical Hacking", "Penetration Testing", "EC-Council Certification", "Network Security", "Web Application Security", "Malware Analysis", "Social Engineering", "Cryptography"]
tags: ["CEH", "CEH v13", "Certified Ethical Hacker", "ethical hacking", "footprinting", "reconnaissance", "scanning", "enumeration", "system hacking", "malware", "social engineering", "denial of service", "session hijacking", "web server hacking", "SQL injection", "wireless hacking", "cloud security", "cryptography", "IoT security", "EC-Council"]
course_landing: true
course_keywords: ["ethical hacking", "social engineering", "SQL injection", "reconnaissance"]
cover: "/img/cover/ec-council-ceh-course-study-guide-illustration.webp"
coverAlt: "A digital illustration of a hacker silhouette analyzing network data against a dark background, with vibrant accents representing cybersecurity tools, networks, and vulnerabilities."
coverCaption: "Master the CEH and Think Like an Attacker"
---

This course follows the **twenty CEH curriculum modules**. Those modules are not twenty exam domains. The certification exam has a separate blueprint. Compare this guide with EC-Council's [current exam details](https://www.eccouncil.org/train-certify/certified-ethical-hacker-ceh/) and [v13 course brochure](https://www.eccouncil.org/wp-content/uploads/2024/09/EC-CEHv13-Course-Brochure-2.pdf) before planning an exam. Practice only in a disposable lab or against systems named in your written authorization.

## Exam Blueprint Crosswalk

The CEH learning path has twenty curriculum modules. The current CEH exam blueprint groups tested material into nine domains. Use this crosswalk alongside the [EC-Council Candidate Handbook and exam blueprint](https://cert.eccouncil.org/images/doc/CEH-Handbook-v7.3.pdf). The listed percentage applies to each exam domain, not to an individual lesson. The published domain percentages total 101%.

**Check the blueprint version.** The handbook labels Blueprint 5.0 effective April 10, 2024. The table follows the displayed percentages. The handbook leaves the rounding method unspecified. Use the percentages for study planning. The v13 brochure address opens a download form. Use the [EC-Council course page](https://www.eccouncil.org/train-certify/certified-ethical-hacker-ceh/) for the public module list.

| Exam domain | Weight | Course modules |
|---|---:|---|
| 1. Information Security and Ethical Hacking Overview | 6% | [Introduction to Ethical Hacking](/ceh/introduction-to-ethical-hacking/) |
| 2. Reconnaissance Techniques | 17% | [Footprinting and Reconnaissance](/ceh/footprinting-and-reconnaissance/), [Scanning Networks](/ceh/scanning-networks/), [Enumeration](/ceh/enumeration/) |
| 3. System Hacking Phases and Attack Techniques | 15% | [Vulnerability Analysis](/ceh/vulnerability-analysis/), [System Hacking](/ceh/system-hacking/), [Malware Threats](/ceh/malware-threats/) |
| 4. Network and Perimeter Hacking | 24% | [Sniffing](/ceh/sniffing/), [Social Engineering](/ceh/social-engineering/), [Denial of Service](/ceh/denial-of-service/), [Session Hijacking](/ceh/session-hijacking/), [Evading IDS, Firewalls, and Honeypots](/ceh/evading-ids-firewalls-honeypots/) |
| 5. Web Application Hacking | 14% | [Hacking Web Servers](/ceh/hacking-web-servers/), [Hacking Web Applications](/ceh/hacking-web-applications/), [SQL Injection](/ceh/sql-injection/) |
| 6. Wireless Network Hacking | 5% | [Hacking Wireless Networks](/ceh/hacking-wireless-networks/) |
| 7. Mobile Platform, IoT, and OT Hacking | 10% | [Hacking Mobile Platforms](/ceh/hacking-mobile-platforms/), [IoT and OT Hacking](/ceh/iot-ot-hacking/) |
| 8. Cloud Computing | 5% | [Cloud Computing Threats](/ceh/cloud-computing-threats/) |
| 9. Cryptography | 5% | [Cryptography and PKI](/ceh/cryptography-and-pki/) |

Before booking, check the vendor blueprint version and test the objective topics within authorized labs. The linked practice bank currently has 109 questions, so use it as supplementary recall practice rather than proof of complete blueprint coverage.

The [EC-Council CEH Blueprint 5.0 Defensive Review](/ceh-blueprint-5-defensive-review/) provides 15 scenarios across all nine blueprint domains. Use supplied records to check authorization, evidence and control decisions. The cryptography questions cover attachment protection, advisory response, client trust-anchor retirement, signing transitions, TLS negotiations, key replacement, and historical session exposure. Each domain links to a related lesson.

The module lists summarize **vendor curriculum topics**. For worked practice in this guide, use the linked lesson decisions and the defensive review. In Domain 5, [compare origin and cache records](/ceh/hacking-web-applications/#check-whether-a-shared-cache-preserves-account-boundaries) before closing a report about exposure across accounts.

The [defensive evidence cases](#defensive-evidence-cases) give you supplied reports to interpret across eight of the blueprint domains.

### Review a missed defensive decision

Match the domain number in your answer explanation to its lesson section. Use the full table above to continue through the remaining modules for that domain.

| Domain | Review this decision |
|---|---|
| 1 | [Who authorizes a change in scope?](/ceh/introduction-to-ethical-hacking/#who-owns-the-decision) |
| 2 | [How do you reconcile conflicting inventory records?](/ceh/scanning-networks/#reconcile-conflicting-inventory-records) |
| 3 | [What does a malware analysis report establish?](/ceh/malware-threats/#read-a-malware-analysis-report) |
| 4 | [How do you verify a changed payment instruction?](/ceh/social-engineering/#verify-a-payment-change-independently) |
| 5 | [Where should an application enforce field access?](/ceh/hacking-web-applications/#check-the-web-api-response) |
| 6 | [Which wireless authentication mode uses client certificates?](/ceh/hacking-wireless-networks/#distinguish-personal-and-enterprise-authentication) |
| 7 | [What evidence shows the state of the physical process?](/ceh/iot-ot-hacking/#compare-unexpected-device-activity-with-process-evidence) |
| 8 | [What shows a cloud access correction reached production?](/ceh/cloud-computing-threats/#separate-cspm-findings-from-automated-remediation) |
| 9 | [Which protection follows an attachment across services?](/ceh/cryptography-and-pki/#choose-protection-for-a-traveling-employee) · [Check an S/MIME recipient certificate](/ceh/cryptography-and-pki/#check-an-smime-recipient-certificate) |

### Defensive evidence cases {#defensive-evidence-cases}

For each supplied record, name the affected asset or identity, the observation the record supports, the evidence still needed, and the person who owns the next check. Use the worked answers to check whether the evidence supports each conclusion.

| Blueprint domain | Evidence cases |
|---|---|
| 2. Reconnaissance Techniques | [Public exposure](/ceh/footprinting-and-reconnaissance/#reconcile-public-exposure-inventory), [inventory coverage](/ceh/scanning-networks/#check-approved-inventory-report-coverage), [legacy device identity](/ceh/enumeration/#resolve-a-legacy-device-name) |
| 3. System Hacking Phases and Attack Techniques | [Account and host records](/ceh/system-hacking/#separate-account-and-host-findings) |
| 4. Network and Perimeter Hacking | [Capture evidence](/ceh/sniffing/#check-the-limits-of-a-capture-report), [factor-change request](/ceh/social-engineering/#review-a-factor-change-request), [availability records](/ceh/denial-of-service/#compare-availability-and-demand-records), [session audit](/ceh/session-hijacking/#verify-the-session-effect), [control verdicts](/ceh/evading-ids-firewalls-honeypots/#reconcile-a-missing-control-verdict) |
| 5. Web Application Hacking | [Deployed service](/ceh/hacking-web-servers/#trace-finding-to-deployed-web-service), [application controls](/ceh/hacking-web-applications/#review-six-application-control-results), [database fix coverage](/ceh/sql-injection/#decide-database-fix-report-coverage) |
| 6. Wireless Network Hacking | [Wireless incident observations](/ceh/hacking-wireless-networks/#reconcile-wireless-incident-with-policy) |
| 7. Mobile Platform, IoT, and OT Hacking | [Mobile integrity](/ceh/hacking-mobile-platforms/#review-two-mobile-integrity-results), [device and process evidence](/ceh/iot-ot-hacking/#escalate-device-identity-and-process-visibility) |
| 8. Cloud Computing | [Cloud access verification](/ceh/cloud-computing-threats/#verify-affected-cloud-access-decision) |
| 9. Cryptography | [Signing policy and archival verification](/ceh/cryptography-and-pki/#respond-to-a-cryptographic-advisory), [verify the running library](/ceh/cryptography-and-pki/#verify-running-crypto-patch), [Match advisory conditions to deployed profiles](/ceh/cryptography-and-pki/#match-advisory-conditions-to-deployed-profiles), [Verify disk recovery after key rotation](/ceh/cryptography-and-pki/#verify-disk-recovery-after-rotation), [Verify archive recovery after encryption migration](/ceh/cryptography-and-pki/#verify-archive-recovery-after-encryption-migration) |

Record these results as defensive evidence practice. Use the official blueprint to track remaining exam topics and the kind of assessment each requires.

## Resources

- [EC-Council CEH Practice Test](/ceh-practice-test/)
- [Official EC-Council CEH Page](https://www.eccouncil.org/train-certify/certified-ethical-hacker-ceh/)
- [CompTIA Security+ Course](/security-plus-start/) - Recommended foundation
- [CompTIA PenTest+ Course](/pentest-plus-start/) - Related certification
- [Cybersecurity Career Playbook](/cyber-security-career-playbook-start/)
- [Additional Learning Resources](/recommendations/learning_resources/)

-----

## Phase 1: Foundations

### [Module 01: Introduction to Ethical Hacking](/ceh/introduction-to-ethical-hacking/)

- Understand the scope and legal framework of **ethical hacking** and penetration testing
- Learn the **five phases of hacking**: reconnaissance, scanning, gaining access, maintaining access, and covering tracks
- Distinguish between **black-box, white-box, and grey-box** testing engagements
- Review key information security laws, compliance frameworks, and the importance of written authorization
- Explore the **CEH exam objectives** and the mindset required to think like an attacker

### [Module 02: Footprinting and Reconnaissance](/ceh/footprinting-and-reconnaissance/)

- Perform **passive reconnaissance** using open-source intelligence (OSINT) sources and public records
- Use tools such as **Maltego**, **theHarvester**, and **Shodan** to map an organization's external footprint
- Extract DNS records, WHOIS data, and BGP routing information to build a target profile
- Identify email addresses, employee names, and social media presence as attack surface indicators
- Understand **Google dorking** and advanced search operators for targeted information gathering

-----

## Phase 2: Reconnaissance and Scanning

### [Module 03: Scanning Networks](/ceh/scanning-networks/)

- Use **Nmap** to perform host discovery, port scanning, and service version detection
- Understand TCP/IP scanning techniques including **SYN scans, FIN scans, XMAS scans**, and NULL scans
- Perform **OS fingerprinting** and banner grabbing to identify remote systems
- Enumerate open ports and map network topology using tools like **Hping3** and **Zenmap**
- Use scanning results to prioritize targets and plan the next phase of an engagement

### [Module 04: Enumeration](/ceh/enumeration/)

- Extract detailed information from target systems using **NetBIOS**, **SNMP**, and **LDAP** enumeration
- Enumerate **SMB shares**, user accounts, and group memberships on Windows systems
- Use tools such as **enum4linux**, **SNMPwalk**, and **NBTscan** for systematic enumeration
- Perform **DNS zone transfers** and brute-force subdomain enumeration
- Identify service banners, application versions, and default credentials exposed on the network

### [Module 05: Vulnerability Analysis](/ceh/vulnerability-analysis/)

- Use **Nessus**, **OpenVAS**, and **Qualys** to scan for known vulnerabilities in target systems
- Understand the **CVSS scoring system** and how to prioritize vulnerabilities by risk
- Distinguish between **authenticated and unauthenticated** vulnerability scans
- Map discovered vulnerabilities to **CVE entries** and public exploit databases
- Interpret scan reports and translate findings into actionable remediation recommendations

-----

## Phase 3: System Attack Techniques

### [Module 06: System Hacking](/ceh/system-hacking/)

- Follow the **system hacking methodology**: gaining access, escalating privileges, maintaining access, and clearing logs
- Crack passwords using **John the Ripper**, **Hashcat**, and rainbow table attacks
- Use **Metasploit Framework** to exploit known vulnerabilities and gain shell access
- Perform **privilege escalation** on both Windows and Linux systems
- Cover tracks by clearing event logs, modifying timestamps, and using rootkits

### [Module 07: Malware Threats](/ceh/malware-threats/)

- Analyze the behavior of **viruses, worms, Trojans, ransomware**, and spyware
- Understand how **Remote Access Trojans (RATs)** establish persistent backdoors
- Use **static and dynamic analysis** techniques to examine malware samples safely
- Study **keyloggers**, fileless malware, and living-off-the-land attack strategies
- Implement malware countermeasures including endpoint detection, application whitelisting, and sandboxing

### [Module 08: Sniffing](/ceh/sniffing/)

- Capture and analyze network traffic using **Wireshark** and **tcpdump**
- Understand **passive versus active sniffing** and when each applies
- Perform **ARP poisoning** and **MAC flooding** to intercept traffic on switched networks
- Identify credentials and sensitive data transmitted over unencrypted protocols
- Deploy countermeasures such as **dynamic ARP inspection** and encrypted communications

### [Module 09: Social Engineering](/ceh/social-engineering/)

- Recognize common **social engineering attack vectors**: phishing, vishing, smishing, and pretexting
- Conduct **phishing simulations** using frameworks like **GoPhish** to test user awareness
- Understand **impersonation, baiting, tailgating**, and other physical social engineering techniques
- Build security awareness training programs to reduce human-factor risk
- *All social engineering testing requires explicit written scope approval and rules of engagement*

-----

## Phase 4: Network Attack Techniques

### [Module 10: Denial-of-Service](/ceh/denial-of-service/)

- Understand the difference between **DoS and DDoS** attacks and their traffic patterns
- Study volumetric attacks, **protocol attacks**, and application-layer attacks
- Analyze **amplification and reflection** techniques used in large-scale DDoS campaigns
- Use tools such as **LOIC**, **HOIC**, and **hping3** in controlled lab environments
- Implement defenses including **rate limiting, scrubbing centers, and anycast filtering**

### [Module 11: Session Hijacking](/ceh/session-hijacking/)

- Understand **TCP session hijacking** and how attackers exploit sequence number prediction
- Perform **cookie theft** and **session fixation** attacks against web applications
- Use **cross-site scripting (XSS)** to steal session tokens from authenticated users
- Analyze tools such as **Hamster** and **Ferret** for session capture and replay
- Apply countermeasures including **secure cookie flags**, HTTPS enforcement, and token rotation

### [Module 12: Evading IDS, Firewalls, and Honeypots](/ceh/evading-ids-firewalls-honeypots/)

- Understand how **intrusion detection systems (IDS)** and **intrusion prevention systems (IPS)** detect attacks
- Use **packet fragmentation, TTL manipulation**, and protocol obfuscation to evade signature-based detection
- Bypass **firewall rules** using port knocking, tunneling, and allowed-protocol abuse
- Identify **honeypots** and honeynet deployments to avoid triggering deception environments
- Study **Snort rules** and learn how attackers craft traffic to avoid triggering alerts

-----

## Phase 5: Application and Platform Attacks

### [Module 13: Hacking Web Servers](/ceh/hacking-web-servers/)

- Enumerate web server software versions and misconfigurations using **Nikto** and **dirb**
- Exploit **default credentials**, directory traversal, and verbose error messages
- Study **web server attack types**: defacement, DoS, DNS hijacking, and cache poisoning
- Use **Metasploit modules** targeting Apache, IIS, and Nginx vulnerabilities
- Harden web servers through patch management, disabling unnecessary modules, and WAF deployment

### [Module 14: Hacking Web Applications](/ceh/hacking-web-applications/)

- Map web application attack surfaces using **Burp Suite** for intercepting and modifying requests
- Exploit **authentication flaws**, broken access control, and insecure direct object references
- Perform **command injection**, file inclusion (LFI/RFI), and XML external entity (XXE) attacks
- Understand the **OWASP Top 10** and how each category translates to real attack scenarios
- Apply secure development practices and input validation to remediate application vulnerabilities

### [Module 15: SQL Injection](/ceh/sql-injection/)

- Perform **in-band, blind, and out-of-band SQL injection** attacks against vulnerable web applications
- Use **SQLMap** to automate detection and exploitation of SQL injection vulnerabilities
- Extract database schemas, tables, and credentials through **UNION-based and error-based** injection
- Bypass authentication forms using **SQL injection payloads** and comment sequences
- Prevent SQL injection in value positions with **parameterized queries**. Validate identifiers and query structure separately, apply least privilege, and test each query path.

### [Module 16: Hacking Wireless Networks](/ceh/hacking-wireless-networks/)

- Perform **wireless reconnaissance** using **Aircrack-ng** and **Kismet** to identify access points
- Execute **WPA2 handshake capture** and offline dictionary attacks against Wi-Fi passwords
- Understand **evil twin attacks**, rogue access points, and **KARMA attacks** against clients
- Analyze **Bluetooth vulnerabilities** including bluejacking, bluesnarfing, and BlueBorne
- Secure wireless networks with **WPA3**, certificate-based authentication, and rogue AP detection

### [Module 17: Hacking Mobile Platforms](/ceh/hacking-mobile-platforms/)

- Understand the **Android and iOS attack surfaces** including app sandboxing and permission models
- Analyze **malicious apps**, sideloading risks, and insecure data storage on mobile devices
- Use **ADB (Android Debug Bridge)** and tools like **MobSF** for mobile application analysis
- Study **mobile device management (MDM)** bypass techniques and jailbreaking/rooting risks
- Implement mobile security controls including app vetting policies and containerization

### [Module 18: IoT and OT Hacking](/ceh/iot-ot-hacking/)

- Enumerate IoT devices using **Shodan** and identify exposed management interfaces
- Understand **OT and SCADA system architectures** and the consequences of attacks on critical infrastructure
- Exploit **default credentials, insecure firmware**, and unencrypted communications on IoT devices
- Study **Modbus, DNP3**, and other industrial protocols and their security weaknesses
- Apply **network segmentation, firmware hardening**, and OT-specific monitoring as defenses

-----

## Phase 6: Advanced Topics

### [Module 19: Cloud Computing](/ceh/cloud-computing-threats/)

- Understand **IaaS, PaaS, and SaaS** security responsibilities under the shared responsibility model
- Identify common cloud misconfigurations including **open S3 buckets**, exposed APIs, and weak IAM policies
- Use tools such as **ScoutSuite**, **Pacu**, and **CloudSploit** to audit cloud environments
- Study **container security** risks with Docker and Kubernetes including escape vulnerabilities
- Implement **cloud security posture management (CSPM)** and least-privilege access controls

### [Module 20: Cryptography](/ceh/cryptography-and-pki/)

- Understand **symmetric and asymmetric cryptography** and the use cases for each
- Study **PKI components**: certificate authorities, digital certificates, and certificate revocation
- Analyze common **cryptographic attacks** including brute force, birthday attacks, and padding oracle attacks
- Understand **TLS/SSL handshake processes** and how weak cipher suites expose encrypted traffic
- Apply cryptographic best practices including **key management, forward secrecy**, and algorithm selection
- [Respond to a cryptographic advisory](/ceh/cryptography-and-pki/#respond-to-a-cryptographic-advisory) by separating new signing, failover, and legacy verification evidence
- [Choose the evidence required to close a cryptographic finding](/ceh/cryptography-and-pki/#choose-cryptographic-closure-evidence) for a retired signing profile, an implementation fix, or a compromised key
- [Verify what a TLS 1.3 negotiation established](/ceh/cryptography-and-pki/#verify-tls-13-negotiation-evidence) by checking the cipher suite, key exchange group, and signature scheme
- [Apply NIST guidance to a signing transition](/ceh/cryptography-and-pki/#apply-nist-signature-transition-guidance) by separating new signatures, legacy verification, and file checksums
- [Verify key replacement after a generator fix](/ceh/cryptography-and-pki/#verify-key-replacement-after-a-generator-fix) using the package, key, and certificate records from each path
- [Complete the cryptographic incident closeout exercise](/ceh/cryptography-and-pki/#cryptographic-incident-closeout-exercise) and grade your release, failover, and archive decisions
- [Assess earlier TLS sessions after key compromise](/ceh/cryptography-and-pki/#assess-earlier-tls-sessions-after-key-compromise) using negotiation and secret-handling evidence
- [Track a temporary mitigation through failover](/ceh/cryptography-and-pki/#track-temporary-cryptographic-mitigation) by recording expiry, correcting the recovery runbook, and verifying the fixed standby
- [Reconcile a revised advisory with local policy](/ceh/cryptography-and-pki/#reconcile-advisory-and-local-policy) by recording distinct dispositions for the affected build range and the deployed policy
- [Verify a cryptographic patch](/ceh/cryptography-and-pki/#verify-running-crypto-patch) by matching the running library build and client checks to each service path
- [Verify approved cryptographic mode after an update](/ceh/cryptography-and-pki/#verify-approved-cryptographic-mode) by matching the deployed module, effective mode, and observed operation
- [Verify the cryptographic fix after a worker replacement](/ceh/cryptography-and-pki/#verify-cryptographic-fix-after-a-worker-replacement) by matching current signing workers to their own runtime verification records
- [Verify retirement of a client trust anchor](/ceh/cryptography-and-pki/#verify-retirement-of-a-client-trust-anchor) by checking the approved and retired certificate chains on each client path
- [Verify a backported cryptographic fix](/ceh/cryptography-and-pki/#verify-a-backported-cryptographic-fix) by checking the distributor advisory, package origin, and deployed build
- [Verify archive recovery after an encryption migration](/ceh/cryptography-and-pki/#verify-archive-recovery-after-encryption-migration) by reconciling retained records and restoring a standby snapshot
- [Renew archived integrity evidence before its cutoff](/ceh/cryptography-and-pki/#renew-archived-integrity-evidence) by choosing the renewal supported by the affected part of the proof
- [Verify releases after a signing key compromise](/ceh/cryptography-and-pki/#verify-release-after-signing-key-compromise) by checking the replacement key and current policy on each install path
- [Verify revocation and active sessions](/ceh/cryptography-and-pki/#verify-revocation-and-active-sessions) after a client key compromise
- [Verify fresh certificate status after revocation](/ceh/cryptography-and-pki/#verify-fresh-certificate-status) by checking OCSP response freshness and gateway decisions
- [Choose verification without sharing a signing secret](/ceh/cryptography-and-pki/#choose-verification-without-a-signing-secret) when an independent auditor must verify a release
- [Check that failed authentication stops data processing](/ceh/cryptography-and-pki/#verify-authenticated-decryption-failure) by comparing the application response and downstream records

-----

## CEH v13 AI Supplement

CEH v13 adds AI-assisted work to the classic topic sequence. Use a model as a bounded helper, not as evidence or permission to expand a test.

1. In an isolated lab, give an assistant a synthetic inventory and ask for a prioritized test plan. Review each proposed target against the written scope.
2. Give the assistant a synthetic scan excerpt. Ask it to separate observations from hypotheses, cite the line supporting each observation, and list a safe validation step.
3. Give it a mock incident timeline. Check every time, host, and conclusion against the supplied records. Reject invented findings.
4. Record the model and version, input classification, allowed data handling, output, human corrections, and final decision. Do not send real credentials or restricted client data to an unapproved service.

**Pass condition:** the learner produces a scope-checked plan, a corrected evidence table, and an uncertainty list. Any invented target, uncited finding, or external action outside the lab fails the exercise. The [v13 brochure](https://www.eccouncil.org/wp-content/uploads/2024/09/EC-CEHv13-Course-Brochure-2.pdf) provides the vendor's AI emphasis. Use the current exam blueprint to identify any objective outside this topic guide.

Work through the twenty modules and the AI supplement, then use the [CEH Practice Test](/ceh-practice-test/) as one check of recall. Lab work and the separate exam blueprint remain necessary for exam planning. Explore [Courses and Playbooks](/courses-and-playbooks/) for more learning paths.
