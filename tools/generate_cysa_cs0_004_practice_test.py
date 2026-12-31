#!/usr/bin/env python3
"""Generate the original CySA+ CS0-004 objective-aligned practice bank."""

import argparse
import json
from pathlib import Path
import random

BANK = Path(__file__).resolve().parents[1] / "static/quiz-dicts/cysaplus004dict.json"
ROLE = "security operations analyst"

# Objective numbering and domain names follow the CS0-004 V4 v2.0 outline.
DATA = {
    "Security Operations": {
        "1.1": """
Log ingestion :: the transfer of event records from source systems into a central collection pipeline
Time synchronization :: the alignment of device clocks to a common reference for reliable event ordering
Log retention :: the preservation of event records for a defined period to support later investigations
Containerization :: the packaging and execution of applications with dependencies in isolated operating system environments
Secure access service edge (SASE) :: a network architecture combining wide-area connectivity with cloud-delivered security controls
Privileged access management (PAM) :: the control and oversight of elevated access through measures such as administrator session recording
Secrets management :: the controlled storage, retrieval and rotation of sensitive values such as service credentials
Supervisory control and data acquisition (SCADA) :: a system for central monitoring and supervisory control of equipment across remote industrial sites
""",
        "1.2": """
Rogue device :: a device connected to a network without the network owner's approval
Abnormal resource consumption :: a departure from a host's usual processor or memory usage for a comparable workload
Unauthorized configuration change :: a change to system settings without the required approval, such as enabling public access to private storage
Application service disruption :: an interruption in users' ability to complete normal requests through an application
Impossible travel :: an alert for consecutive sign-ins to one account from locations too far apart for physical travel in the elapsed time
Typosquatting :: the registration of a domain resembling a common typing error in a trusted site's name
Business email compromise (BEC) :: a fraud scheme using a trusted business identity in email to solicit a transfer of funds or sensitive information
""",
        "1.3": """
Wireshark :: a graphical packet analyzer with a protocol tree for inspecting individual frames in a saved capture
Zeek :: a network monitor producing structured traffic logs such as conn.log and dns.log
Endpoint detection and response (EDR) :: a host security capability linking process ancestry and file activity to response actions such as device isolation
User and entity behavior analytics (UEBA) :: the comparison of account and device activity with learned behavioral baselines to flag unusual patterns
Windows event log file (EVTX) :: a native binary container for Windows event records from channels such as Security and System
YARA :: a rule language for identifying files through named string patterns and logical match conditions
Malware Information Sharing Platform (MISP) :: a threat intelligence platform for sharing events with attributes, tags and distribution controls among trusted communities
Security information and event management (SIEM) :: a central platform for normalizing logs from multiple systems and correlating events into security alerts
Regular expression :: a text pattern specifying character classes, repetition or position for matching fields in log records
""",
        "1.4": """
Atomic indicator :: a single directly observable value of investigative interest, such as one reported domain name
Behavioral indicator :: a suspicious activity pattern such as a new mailbox forwarding rule followed by an unusual bulk export
Open-source intelligence (OSINT) :: intelligence derived from publicly available sources such as published advisories and public records
Threat intelligence confidence :: an assessment of how well the timeliness, relevance and accuracy of evidence support an intelligence judgment
Pyramid of Pain :: a model ranking indicator types by the effort an adversary needs to change them
STRIDE :: a threat modeling framework grouping risks into spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege
Cyber deception :: the defensive use of decoy resources such as a synthetic mailbox to reveal unexpected access
""",
        "1.5": """
Incident playbook :: a decision guide assigning roles, escalation paths and approval points for a class of incidents
Operational runbook :: a step-by-step procedure for one repeatable task such as preserving a reported email
Security orchestration, automation and response (SOAR) :: a platform coordinating automated security tasks and analyst approvals across connected tools
Webhook :: an event-triggered HTTP callback for notifying another service of a change such as a new case
Infrastructure as code (IaC) :: the management of infrastructure through machine-readable definitions suitable for version control and repeatable deployment
Alert tuning :: the adjustment of detection thresholds or exceptions to reduce noise while preserving coverage of known incidents
""",
        "1.6": """
AI hallucination :: a model-generated claim without factual support, such as a payment confirmation absent from the source records
Model poisoning :: the corruption of model behavior through deliberate manipulation of training or feedback data
Prompt injection :: an attempt to override an AI assistant's instructions through untrusted input such as message content
AI usage policy :: an organization's written rules for approved AI services, permitted inputs and required human oversight
AI data exposure :: the disclosure of sensitive information to an unauthorized recipient through model inputs or outputs
""",
    },
    "Vulnerability Management": {
        "2.1": """
Asset inventory :: a register of systems, identifiers and owners for reconciling assessment coverage
Assessment window :: an approved time interval for checks with potential effects on service performance
External assessment :: a review of service exposure from a point outside the assessed network boundary
Agent-based assessment :: a collection method using a resident reporting component on each assessed endpoint
Credentialed assessment :: a review of local patch or configuration records through authenticated access
Passive assessment :: an evaluation based on existing traffic without additional test requests
Device fingerprinting :: an estimate of equipment type from observed device characteristics
CIS Benchmarks :: platform-specific consensus guides for evaluating secure configuration settings
Payment Card Industry Data Security Standard (PCI DSS) :: a set of security requirements for cardholder data environments and systems affecting their security
""",
        "2.2": """
Network mapping report :: a record of observed systems and connections from a specific network vantage point
Maltego relationship graph :: a visual network of associations between entities such as organizations and domains
Web application scanner report :: a collection of route-specific findings supported by saved web requests and responses
Host vulnerability scanner report :: a list of suspected operating system flaws by host with supporting package or version checks
Cloud posture report :: an assessment of provider account settings and access policies within surveyed regions
Container image assessment report :: a package review tied to a specific container build by its image digest
Infrastructure as code assessment report :: a record of policy violations in a versioned deployment template before rollout
Breach and attack simulation report :: a comparison of expected control responses with observed results from an authorized security exercise
""",
        "2.3": """
Common Vulnerability Scoring System (CVSS) base score :: a numerical rating of a flaw's intrinsic technical severity on a scale from zero to ten
Exploit Prediction Scoring System (EPSS) score :: an estimated probability of observed exploitation of a published vulnerability in the next 30 days
Active exploitation evidence :: confirmed reports of real-world abuse of a specific vulnerability
Asset criticality :: the importance of a system to essential business operations
True positive :: a reported flaw independently confirmed on the assessed build
False positive :: a reported flaw independently ruled out on the assessed build
True negative :: a completed check with no finding for a verified unaffected build
False negative :: a completed check missing a verified flaw on the assessed build
Compensating control :: an alternative safeguard covering a protection gap during a delay in the required fix
Remediation exception :: a documented departure from a required fix deadline with an owner and review date
Remediation validation :: a follow-up check of the deployed fix against the original security requirement
""",
        "2.4": """
Inherent risk :: the exposure facing a business activity before accounting for safeguards
Residual risk :: the exposure left after accounting for safeguards already in place
Risk appetite :: the amount and type of uncertainty management is willing to bear in pursuit of business goals
Risk transfer :: an agreement shifting specified financial consequences of a risk to another party
Risk avoidance :: the elimination of an exposure by ending the activity responsible for the risk
Preventive control :: a safeguard designed to block an unwanted action before execution
Detective control :: a safeguard designed to identify signs of an unwanted event
Responsive control :: a safeguard designed to contain an ongoing event upon detection
Corrective control :: a safeguard designed to restore an affected system to an approved state after a failure
Service-level objective (SLO) :: a measurable performance target such as the required share of findings verified within seven days
Static application security testing (SAST) :: an examination of source or compiled code for security defects without running the application
Dynamic application security testing (DAST) :: an evaluation of security behavior through the interfaces of a running application
Software composition analysis (SCA) :: a review of third-party dependencies for known vulnerabilities and license issues
Software bill of materials (SBOM) :: a release-specific inventory of software components and their versions
""",
    },
    "Incident Response and Management": {
        "3.1": """
Cyber Kill Chain :: a seven-stage model for placing incident evidence from reconnaissance through actions on objectives
Diamond Model of Intrusion Analysis :: a four-vertex model linking the responsible party, target, means and supporting resources in an intrusion event
MITRE ATT&CK :: a knowledge base of adversary tactics and techniques with identifiers for classifying observed behavior
Adversary vertex :: the actor behind an intrusion event, even when the actor’s identity is unknown
Victim vertex :: the target of an intrusion event, such as the affected billing mailbox
Capability vertex :: the tool or method behind an observed intrusion event, such as an unauthorized forwarding rule
Infrastructure vertex :: the supporting resource in an intrusion event, such as the destination mail server
""",
        "3.2": """
Preparation :: the lifecycle phase for arranging response tools, training and authority before an incident
Detection :: the lifecycle phase for recognizing signs of a possible incident in reports or telemetry
Analysis :: the lifecycle phase for evaluating suspicious activity against evidence to establish its nature and scope
Containment :: the lifecycle phase for limiting further harm while the threat is still present
Eradication :: the lifecycle phase for removing unauthorized access and closing the underlying entry path
Recovery :: the lifecycle phase for returning affected services to normal operation under monitoring
Post-incident review :: a structured debrief on response successes, failures and improvements after service recovery
""",
        "3.3": """
Incident response plan :: an organization-wide document assigning authority and responsibilities across the response lifecycle
Communication plan :: a notification guide specifying recipients, approved channels, deadlines and backup contacts
Containment authorization :: approval from the designated decision maker before applying restrictions with operational impact
Incident commander :: the designated lead coordinating response decisions across teams during an incident
Tabletop exercise :: a discussion-based rehearsal of incident decisions without technical changes
Simulation exercise :: a controlled test of technical response actions in a practice environment
Log collection :: the gathering of original event records from authorized sources with identifiers and time offsets intact
Log correlation :: the linking of events across sources by shared account or session identifiers
Log enrichment :: the addition of device ownership or privilege context alongside original event records
Alert notification :: a message directing an on-duty analyst to a newly flagged event
Triage :: an initial screening of incoming alerts for relevance and investigative follow-up
Incident timeline :: a chronological reconstruction of observed events using a common time reference
Severity rating :: a classification of incident seriousness on a defined scale
Impact assessment :: an evaluation of actual and potential consequences for services, data and business operations
Prioritization :: the ordering of competing cases for attention based on urgency and business exposure
Chain of custody :: a continuous record of evidence handlers, storage locations and transfers
Data integrity validation :: a comparison of the working copy digest with the protected acquisition digest
Evidence preservation :: the protection of original artifacts against alteration or loss during an investigation
Legal hold :: a directive suspending routine disposal of specified records for a legal matter
Network isolation :: a block on ordinary network traffic to and from an affected host while preserving power
Incident escalation :: the referral of a case to a higher authority or specialist when response limits are reached
Remediation verification :: a documented check of a fix against the original failure condition
Release from isolation :: the authorized lifting of quarantine restrictions after required safety checks pass
Backup restoration :: the recovery of service data from a verified clean copy selected for the approved recovery point
Root cause analysis :: an investigation into the underlying reason a control failed to prevent the incident
Corrective action development :: the design of a specific change to prevent recurrence, with an owner, deadline and follow-up test
""",
    },
    "Reporting and Communication": {
        "4.1": """
Vulnerability scan report :: a dated record of assessed assets, coverage gaps and technical evidence for detected weaknesses
Compliance finding :: a documented deviation between an observed condition and an applicable control requirement
Risk scorecard :: a comparative display of exposure ratings across services using consistent scoring criteria
Remediation action plan :: a prioritized work schedule assigning each fix an owner, deadline and verification method
Remediation escalation :: the referral of an overdue fix to a decision maker for intervention
Remediation dependency :: a prerequisite for a planned fix, such as completion of a related platform upgrade
Contractual restriction :: a support contract clause reserving update work for an authorized supplier
Governance constraint :: an internal approval rule delaying a change until the review board meets
Business process interruption :: a temporary halt to billing during a required maintenance outage
Degraded functionality :: a loss of invoice features after an update despite continued service availability
Legacy system constraint :: a repair obstacle arising from dependence on an obsolete platform
Proprietary system constraint :: a repair obstacle arising from supplier control of a closed product design
Patch unavailability :: the absence of a released vendor fix for a documented weakness
Stakeholder identification :: the selection of report recipients by service ownership, decision authority and exposure to disruption
Trend analysis :: a comparison of successive reporting periods using consistent scope and measurement rules
Top risks :: a shortlist of exposures warranting leadership attention based on likelihood and business impact
Service-level agreement :: a formal commitment between parties specifying service targets, exclusions and escalation duties
""",
        "4.2": """
Incident declaration :: the formal activation of incident procedures once organizational criteria are met
Incident escalation notice :: an urgent message requesting a higher authority’s intervention in an active incident
Executive summary :: a brief for leadership covering confirmed impact, outstanding uncertainty and recommended decisions
Legal team :: the advisers responsible for interpreting notification duties across jurisdictions and contracts
Public relations :: the function coordinating approved media statements through a designated spokesperson
Regulatory reporting agency :: the oversight body designated to receive a mandatory incident filing under applicable rules
Law enforcement liaison :: the designated contact for coordinating police requests through an approved evidence process
Customer notification :: an approved message to affected clients describing service impact and protective steps
Out-of-band communication :: the use of a separate trusted channel when the usual messaging system is under investigation
After-action report :: a retrospective account of incident events, response decisions, outcomes and assigned improvements
Lessons learned :: practical insights from response successes and failures for use in future incidents
Root cause finding :: an evidence-backed explanation of the underlying failure behind an incident, with confidence limits
Shift handover :: the acknowledged transfer of an open case, pending tasks and deadlines to the incoming analyst
Internal threat intelligence report :: an assessment of observed threat behavior in light of local platforms, detection coverage and exceptions
Alert volume :: the total number of detector notifications during a defined reporting period
False-positive rate :: the proportion of all known benign events flagged by a detector
True-positive rate :: the proportion of all known malicious events flagged by a detector
False alert share :: the proportion of all alerts classified as false after complete review
Mean time to close :: the average delay from detection to administrative case closure using the course's stated measurement convention
Mean time to detect :: the average interval from incident onset to initial detection for cases with known timestamps
Mean time to respond :: the average delay from detection to the first response action using the course's stated measurement convention
Mean time to remediate :: the average delay from detection to verified correction using the course's stated measurement convention
Phishing campaign click rate :: the percentage of recipients of delivered exercise messages with at least one human link click
""",
    },
}

CONTRAST_GROUPS = (
    ("AI hallucination", "Model poisoning", "Prompt injection", "AI data exposure"),
    ("External assessment", "Agent-based assessment", "Credentialed assessment", "Passive assessment"),
    ("Common Vulnerability Scoring System (CVSS) base score", "Exploit Prediction Scoring System (EPSS) score",
     "Active exploitation evidence", "Asset criticality"),
    ("True positive", "False positive", "True negative", "False negative"),
    ("Inherent risk", "Residual risk", "Risk appetite", "Risk transfer", "Risk avoidance"),
    ("Preventive control", "Detective control", "Responsive control", "Corrective control"),
    ("Static application security testing (SAST)", "Dynamic application security testing (DAST)",
     "Software composition analysis (SCA)", "Software bill of materials (SBOM)"),
    ("Adversary vertex", "Victim vertex", "Capability vertex", "Infrastructure vertex"),
    ("Preparation", "Detection", "Analysis", "Containment", "Eradication", "Recovery", "Post-incident review"),
    ("Chain of custody", "Data integrity validation", "Evidence preservation", "Legal hold"),
    ("Contractual restriction", "Governance constraint", "Legacy system constraint",
     "Proprietary system constraint", "Patch unavailability"),
    ("False-positive rate", "True-positive rate", "False alert share", "Phishing campaign click rate"),
    ("Mean time to close", "Mean time to detect", "Mean time to respond", "Mean time to remediate"),
)


APPLIED = {
    "1.1": (
        'A badge reader records entry at 08:04 and a workstation records sign-in at 08:03. The '
        'collector received the badge event first. Both clocks drifted overnight. Which evidence best '
        'supports a defensible sequence?',
        "Original events, protected archive digests and each clock's measured offset at the event "
        'time',
        (
            "Original events, protected archive digests and each clock's current time zone",
            'Collector arrival times, queue positions and a digest of the exported report',
            'Source timestamps, badge assignments and a list of workstation users',
        ),
        'Archive checks help establish integrity. Historical clock offsets help compare event times '
        'despite drift and collection delays.',
    ),
    "1.2": (
        'A designer uses a corporate VPN. A map places two sign-ins for the designer on different '
        'continents eight minutes apart. The design portal then records a bulk download during a '
        'scheduled project migration. Which check best tests both ordinary explanations?',
        'Match the sessions to corporate VPN exits and the download to the migration manifest',
        (
            "Match the sessions to corporate VPN exits and the download to the user's storage quota",
            'Compare the two geolocation labels and match the download to the migration manifest',
            "Compare the designer's travel calendar and the project's total monthly download volume",
        ),
        'VPN records test whether an exit location explains the distance. The manifest identifies '
        'files approved for migration.',
    ),
    "1.3": (
        'A saved capture shows an encrypted connection to a print server. An endpoint report lists a '
        'print utility on the same laptop. Which evidence best links a running copy of the utility to '
        'the destination?',
        'A process start and socket record tied to the same process instance, matched to the capture',
        (
            'A software inventory entry and a server name lookup near the start of the capture',
            'A process start and a matching packet size from an earlier print job on the laptop',
            "A server certificate and the utility's installation time from the laptop inventory",
        ),
        'The process start supports execution. A socket record links the process instance to the '
        'observed connection.',
    ),
    "1.4": (
        'Three bulletins cite one historic report about a file associated with a retired application. '
        'Your records team now uses a different application. How should you assess the lead?',
        'Count one original observation and check current inventory and file sightings for relevance',
        (
            'Count three independent observations and raise confidence based on publication frequency',
            'Count one original observation and use the newest bulletin date as the last sighting',
            'Count three recent sightings and compare publisher reputations before checking inventory',
        ),
        'Republication adds no independent observation. Current inventory and local evidence '
        'establish whether the report applies.',
    ),
    "1.5": (
        'Two monitoring services assign alert numbers independently. Each sends alert 52, and the '
        'first service retries after a timeout. The automation team owns ticket creation. Which '
        'change preserves both alerts without duplicating cases?',
        'Have automation match each delivery by source service and original alert number',
        (
            'Have automation match each delivery by alert number across both source services',
            'Have the service desk group deliveries by affected device and five-minute interval',
            'Have the service desk create a separate ticket for each delivery attempt',
        ),
        'The source and alert number distinguish separate events while linking retries to the '
        'original case.',
    ),
    "1.6": (
        'An AI draft names a nurse as the person who approved a roster change. Two employees share '
        'the displayed name. The audit trail records separate requester and approver IDs. What should '
        'the analyst verify before naming the approver?',
        'Match the change ID and time to the original approval event and resolve its approver ID',
        (
            'Match the change ID and time to the original request event and resolve its requester ID',
            'Compare the displayed name with the employee scheduled to work on the affected ward',
            "Compare a second model summary with the shift supervisor's current staff directory",
        ),
        'The approval event identifies the actor for the decision. A shared display name or requester '
        'ID leaves approval unresolved.',
    ),
    "2.1": (
        'A museum permits passive review only for its climate controllers. Exhibit kiosks run a '
        'disposable image replaced daily. Which evidence best shows assessment coverage for both '
        'groups?',
        'Reconcile passive observations with the controller inventory and match image reports to '
        'deployed digests',
        (
            'Reconcile passive observations with the controller inventory and review the newest image '
            'by tag alone',
            'Count controller messages over one day and match image reports to deployed digests',
            'Count controller messages over one day and review the build schedule for kiosk '
            'replacements',
        ),
        'Message counts hide missing controllers. Deployed digests identify which exact kiosk images '
        'the reports cover.',
    ),
    "2.2": (
        'A report flags a library by its upstream version. The distributor lists a backported fix for '
        'one package revision on the supported release. Which evidence best resolves the finding?',
        "The installed package revision and release matched to the distributor's fixed build notice",
        (
            'The upstream version and original publication date matched to the public advisory',
            'The latest package in the repository and the date of the last maintenance window',
            'The update ticket and the current version label from the application help page',
        ),
        'A distributor can apply a fix without changing the upstream version. The installed package '
        "revision and release establish whether the fix applies.",
    ),
    "2.3": (
        'Two services have equal business impact. One public service has a high-severity issue under '
        'active exploitation. An isolated service has a critical issue with no known exploitation. '
        'Both fixes are approved. Which plan best addresses immediate risk?',
        'Fix the public service first and confirm the corrected build on every serving instance',
        (
            'Fix the isolated service first and confirm the corrected build on every isolated '
            'instance',
            'Fix the public service first and close the finding when the change request receives '
            'approval',
            'Fix the isolated service first and close both findings once the update package is '
            'available',
        ),
        "Exposure and active exploitation raise the public service's priority. Deployment evidence on "
        'each instance supports closure.',
    ),
    "2.4": (
        'A lab requires a signed authorization before entry. A mechanical barrier blocks entry and a '
        'sensor reports forced openings without locking the door. Which classification fits the '
        'policy, barrier and alert in order?',
        'Administrative preventive, physical preventive, technical detective',
        (
            'Administrative detective, physical preventive, technical preventive',
            'Administrative preventive, physical detective, technical corrective',
            'Administrative corrective, physical preventive, technical detective',
        ),
        'The policy and barrier aim to prevent unauthorized entry. The sensor reports an event '
        'without changing access.',
    ),
    "3.1": (
        'A gateway confirms delivery of a targeted phishing message with a malicious attachment to a '
        'researcher. No retained record shows execution. Which set of model entries fits the '
        'evidence?',
        'Kill Chain delivery, Diamond victim researcher, ATT&CK Spearphishing Attachment',
        (
            'Kill Chain exploitation, Diamond victim researcher, ATT&CK Spearphishing Attachment',
            'Kill Chain delivery, Diamond adversary researcher, ATT&CK Spearphishing Attachment',
            'Kill Chain delivery, Diamond victim researcher, ATT&CK User Execution',
        ),
        'Delivery establishes the recipient and phishing method. No available record establishes '
        'execution or exploitation.',
    ),
    "3.2": (
        'A team isolated a file server, removed an unauthorized service and closed the confirmed '
        'entry path. Verification found no remaining unauthorized components, but staff still lack '
        'access. What should the incident lead report?',
        'Containment and eradication checks passed, with recovery pending restoration and user '
        'validation',
        (
            'Containment and recovery checks passed, with eradication pending user confirmation',
            'Eradication and recovery checks passed, with containment pending network reconnection',
            'Containment checks passed, with eradication pending until staff regain access',
        ),
        'Isolation limits spread. Removal and closure of the entry path address eradication. Recovery '
        'requires restored and verified service.',
    ),
    "3.3": (
        'A warehouse system passed integrity checks. Its release plan requires live monitoring, '
        'system owner approval and a successful test order after reconnection. The approved '
        'management channel stays available during isolation. The monitoring console shows no new '
        'events. What should the coordinator do?',
        'Keep isolation, verify fresh monitoring events, obtain owner approval, then reconnect and '
        'check a test order',
        (
            'Obtain owner approval, reconnect, check a test order, then restore monitoring during the '
            'next shift',
            "Keep isolation, verify fresh monitoring events, then reconnect with the analyst's "
            'approval and check a test order',
            'Obtain owner approval, reconnect with the existing monitoring status and use the first '
            'customer order for validation',
        ),
        'The plan requires working monitoring and owner approval before release. A test order '
        'verifies service after reconnection.',
    ),
    "4.1": (
        'A library system missed its patch target because the vendor needs a two-hour outage. Branch '
        'managers need a decision brief. The operations lead owns temporary access limits. Which '
        'update best supports their decision?',
        'Request an outage window, describe borrowing delays and name the operations lead and review '
        'date for temporary limits',
        (
            'Report the overdue patch count, attach vendor release notes and provide a trend chart '
            'for the next management meeting',
            'Request an outage window, list affected package versions and defer discussion of '
            'temporary limits until the change closes',
            "Describe borrowing delays, record the vendor's estimate and mark the missed target "
            'resolved once a window is proposed',
        ),
        'Managers need the service impact and scheduling decision. Naming the mitigation owner and '
        'review date keeps temporary controls accountable.',
    ),
    "4.2": (
        'Audit record R8 confirms a shared folder became public. Decision D6 approves restricting '
        'access, but no completion event is available. The lead needs a decision on containment '
        'status at 16:00 UTC. Which handover best guides the incoming analyst?',
        'R8 confirms public exposure. D6 records approval. Verify restriction before declaring '
        'containment and review download logs by 16:00 UTC.',
        (
            'R8 confirms public access. D6 confirms restriction. Review download logs before the '
            '16:00 UTC update.',
            'R8 confirms a download. D6 records approval. Verify restriction and notify the response '
            'lead at 16:00 UTC.',
            'R8 confirms public access. D6 records approval. Close the access review and report '
            'completed containment at 16:00 UTC.',
        ),
        'Approval alone leaves containment unverified. Public access also leaves downloads '
        'unconfirmed.',
    ),
}


def parse_block(block):
    concepts = []
    for row in block.strip().splitlines():
        term, definition = row.split(" :: ", 1)
        concepts.append((term, definition))
    return concepts


def make_question(rng, question, correct, distractors, reasoning):
    options = [correct, *distractors]
    rng.shuffle(options)
    answers = dict(zip("ABCD", options, strict=True))
    return {
        "question": question,
        "answers": answers,
        "correctanswer": next(key for key, answer in answers.items() if answer == correct),
        "reasoning": reasoning,
    }


def build_bank():
    rng = random.Random(1337)
    bank = []
    seen_terms, seen_definitions = set(), set()
    contrast_by_term = {term: group for group in CONTRAST_GROUPS for term in group}
    for domain, blocks in DATA.items():
        by_objective = {objective: parse_block(block) for objective, block in blocks.items()}
        domain_concepts = [concept for group in by_objective.values() for concept in group]
        domain_definitions = dict(domain_concepts)
        if len(domain_concepts) * 3 < 100:
            raise ValueError(f"{domain} requires at least 100 generated questions")
        for objective, concepts in by_objective.items():
            if not concepts:
                raise ValueError(f"CS0-004 objective {objective} needs at least one concept")
            for term, definition in concepts:
                if term.casefold() in seen_terms or definition.casefold() in seen_definitions:
                    raise ValueError(f"Duplicate CySA+ concept in objective {objective}: {term}")
                seen_terms.add(term.casefold())
                seen_definitions.add(definition.casefold())
                if term in contrast_by_term:
                    alternatives = [
                        (candidate, domain_definitions[candidate])
                        for candidate in contrast_by_term[term]
                        if candidate != term
                    ]
                else:
                    pool = concepts if len(concepts) >= 4 else domain_concepts
                    alternatives = [item for item in pool if item[0] != term]
                other_terms, other_definitions = zip(*alternatives)
                reasoning = f"CS0-004 objective {objective} ({domain}). {term} refers to {definition}."
                styles = (
                    (f'Which concept matches the description "{definition}"?', term, other_terms),
                    (f"Within {domain}, what best describes {term}?", definition, other_definitions),
                    (f'As a {ROLE}, you review a case involving "{definition}". Which term applies?', term, other_terms),
                )
                for question, correct, pool in styles:
                    bank.append(make_question(rng, question, correct, rng.sample(pool, 3), reasoning))
    objectives = {objective: domain for domain, blocks in DATA.items() for objective in blocks}
    if APPLIED.keys() != objectives.keys():
        raise ValueError("Provide one applied question per CS0-004 objective")
    for objective, (question, correct, distractors, explanation) in APPLIED.items():
        if len(set((correct, *distractors))) != 4:
            raise ValueError(f"Applied question {objective} requires four distinct options")
        reasoning = f"CS0-004 objective {objective} ({objectives[objective]}). {explanation}"
        bank.append(make_question(rng, question, correct, distractors, reasoning))
    return bank


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=BANK)
    args = parser.parse_args()
    bank = build_bank()
    args.output.write_text(json.dumps(bank, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(bank)} CS0-004 questions to {args.output}")


if __name__ == "__main__":
    main()
