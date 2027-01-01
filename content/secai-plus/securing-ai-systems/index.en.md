---
title: "CompTIA SecAI+ CY0-001: Securing AI Systems: Verify Access and Data Controls"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Test authorized retrieval, compare masking with outbound data, and verify controls before an AI release."
genre: ["CompTIA SecAI+ Course", "Securing AI Systems", "Adversarial Machine Learning", "LLM Security", "AI Threats", "MITRE ATLAS", "OWASP", "AI Security", "CY0-001", "Cybersecurity"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "prompt injection", "jailbreaking", "model poisoning", "data poisoning", "backdoor attack", "trojan attack", "model inversion", "model theft", "membership inference", "model skewing", "transfer learning attack", "output integrity attack", "insecure output handling", "excessive agency", "overreliance", "model guardrails", "prompt firewall", "AI supply chain", "least privilege"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "An illustration of a secure AI system with layers of protection around an AI model, featuring visual elements like encryption, access control, and monitoring systems, set against a dark background."
coverCaption: "Defend AI Systems Against Adversarial Attacks for the CY0-001 Exam"
---

[Click Here to Return To the CompTIA SecAI+ Course Page](/secai-plus-start/)

**Securing AI Systems** is **40%** of the **CompTIA SecAI+ (CY0-001)** exam, making it the most heavily weighted domain by far. This domain covers how you threat-model, control, and monitor AI systems, then how you investigate attacks and pick compensating controls. *Spend the bulk of your study time here. Use this domain to connect threats to layered safeguards and choose evidence for each retest.*

AI systems expand the attack surface. The model, the training data, the prompts, the outputs, the agents that act on those outputs, and the supply chain that delivered the model are all targets. You defend each layer with controls built for AI, not just the network controls you already know. This domain has six objectives, and most exam questions are scenarios that ask you to pick the right control or name the attack you are seeing.

## AI Threat-Modeling Resources

You do not invent AI risk from scratch. You map your defenses to published frameworks and repositories so you cover known threats systematically.

| Resource | What it provides |
|----------|------------------|
| **OWASP LLM Top 10** | The most critical security risks for LLM applications, such as prompt injection and insecure output handling |
| **OWASP ML Security Top 10** | The top risks for machine learning systems, such as data poisoning and model theft |
| **MITRE ATLAS** | Real adversary tactics and techniques used against AI systems |
| **MIT AI Risk Repository** | A large, searchable catalog of documented AI risks and harms |
| **CVE AI Working Group** | An effort to standardize how AI vulnerabilities are catalogued as CVEs |
| **Threat-modeling frameworks** | Structured methods such as STRIDE applied to AI data flows and components |

*MITRE ATLAS mirrors ATT&CK but for AI, so the tactics-and-techniques mindset you already have transfers directly. Reach for ATLAS when a scenario asks how a real adversary would attack a model.*

When you threat-model an AI system, map the data flows the same way you would for any application. Identify the trust boundaries around the model, the training data, the prompt interface, the output consumers, and the agent actions, then ask what an attacker could do at each boundary.

**Choose a resource (2.1).** A support assistant includes a payroll excerpt in an answer. Start with sensitive information disclosure in the [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/). Trace who authorized retrieval. If the team instead needs to assess the training pipeline, consult the [OWASP Machine Learning Security Top Ten](https://owasp.org/www-project-machine-learning-security-top-10/). Record the revision you used because OWASP labels the machine learning project a draft.

## Model and Gateway Controls

You harden the model itself, then put a gateway in front of it that inspects and limits every request.

**Model controls** govern the model's own behavior:

- **Model evaluation** tests the model against benchmarks and adversarial inputs to confirm it behaves safely before and after deployment.
- **Model guardrails** keep inputs and outputs within safe boundaries by blocking disallowed topics, formats, or actions.
- **Prompt templates** separate instructions and user data for clarity. They do not prevent untrusted text from influencing a model. Enforce sensitive actions with external authorization checks.

**Gateway controls** sit in front of the model and police traffic:

| Control | What it limits |
|---------|----------------|
| **Prompt firewall** | Inspects and filters prompts before they reach the model |
| **Rate limit** | How many requests a client may send in a time window |
| **Token limit** | The number of tokens allowed per request or response |
| **Input quota** | The data size and quantity a client may submit |
| **Modality limit** | Which input types such as text, image, or audio are accepted |
| **Endpoint access control** | Which clients may reach the AI service endpoint at all |

After you deploy guardrails, you must prove they work. **Guardrail testing and validation** deliberately probes the model with malicious and edge-case prompts to confirm the guardrails block what they should and allow legitimate use through.

*A guardrail you never tested is a guardrail you cannot trust. Red-team your own prompt firewall before an attacker does.*

### Test gateway limits (2.2)

A support assistant accepts **up to two text files per request**, each up to 1 MiB. The gateway also limits each caller to ten requests per minute. Test each rule separately with synthetic files and a fresh rate window.

| Sample request | Expected result |
|---|---|
| **Two short text files** | Pass the gateway checks |
| **Three short text files** | Reject on quantity |
| **One 2 MiB text file** | Reject on size |
| **One small image** | Reject on modality |
| **Eleventh valid request within one minute** | Reject on rate |

Check the **gateway decision** and the model invocation count for each rejection. Expect zero model calls for rejected requests. A refusal generated by the model still consumes processing capacity.

## Access Control for AI

You restrict who and what can reach each part of the system. The objective lists four distinct surfaces, and each needs its own policy.

- **Model access** restricts who may query, fine-tune, export, or download a model.
- **Data access** restricts who may read or change the training data and the data a model retrieves at runtime.
- **Agent access** restricts what actions an autonomous agent may perform and which systems it may touch.
- **Network/API access** authenticates and authorizes every call to the AI application interface and segments the network around it.

*Apply least privilege to all four surfaces. An agent that only needs to read a calendar should never hold write access to production systems.*

## Data Security Controls

You protect data in all three states and reduce how much sensitive data the model ever sees.

| State | Control |
|-------|---------|
| **In transit** | Encryption while data moves across a network, such as TLS |
| **At rest** | Encryption for stored training data, embeddings, and logs |
| **In use** | Encryption or confidential computing while data is processed in memory |

You also de-risk the data itself before it ever reaches the model:

- **Data anonymization** seeks to reduce links to a person. Removing direct identifiers alone does not eliminate re-identification risk. Assess indirect identifiers and the intended release context. See [NIST IR 8053](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Data classification labels** record sensitivity. A policy and its enforcement point determine where the data goes.
- **Data redaction** permanently removes sensitive content from a record.
- **Data masking** hides sensitive values with substitute characters while preserving format.
- **Data minimization** collects and retains only the data that is strictly needed.

*Minimization reduces what you collect, retain, and send. Review the remaining fields together for privacy risk.*

**Check indirect identifiers (2.4).** A ticket omits the employee's name but lists the only night supervisor at a small branch. A colleague still knows who filed the report. Remove the shift and branch if the task only needs the error category. Test the remaining fields together before treating the sample as anonymous.

**Check routing by classification (2.4).** A synthetic Public file and a synthetic Restricted file both have valid labels. Policy permits only Public files on an external model route, but the audit record shows both reached the model. Suspend the route and check enforcement before inference. In the retest, expect one Public invocation, zero Restricted invocations and a recorded policy denial.

### Check what a masked preview sends to the model {#verify-masked-preview-payload}

A support classifier only needs the error category. The review screen masks the email address, yet the supplied request record shows the original synthetic email still reaches the model. The display control works and the outbound minimization check fails.

Hold release until the outbound request carries only the approved category. With a fresh synthetic ticket, inspect the serialized request and the retained event. Verify the category reaches the classifier and the email appears in neither record. [NIST guidance on masking and de-identification](https://csrc.nist.gov/pubs/sp/800/188/final)

## Monitoring and Auditing

You watch the system continuously, protect the evidence it produces, and audit its quality.

- **Prompt monitoring** inspects both the query a user sends and the response the model returns for abuse or policy violations.
- **Log monitoring** reviews system and access logs for anomalies and attack patterns.
- **Log sanitization** strips sensitive data such as prompts or secrets from logs before storage.
- **Log protection** secures logs against tampering and unauthorized access so they hold up as evidence.
- A **response confidence level** reflects how certain the model is about an answer, which helps catch low-confidence outputs that may be wrong.
- **Rate monitoring** watches request volume per client to spot abuse, scraping, and denial-of-service attempts.

**AI cost monitoring** tracks spend so an attack or a runaway agent does not quietly run up a huge bill. You track four cost drivers:

| Cost driver | What you measure |
|-------------|------------------|
| **Prompts** | Volume and size of incoming queries |
| **Storage** | Cost of holding embeddings, vectors, and logs |
| **Response** | Tokens generated back to clients |
| **Processing** | Compute consumed during inference |

You also audit the model for quality and compliance:

- **Hallucinations** are confident but false outputs that you flag and correct.
- **Accuracy** measures how often outputs are correct against ground truth.
- **Bias and fairness** auditing reviews outputs for unfair or discriminatory behavior.
- **Access** auditing reviews who queried the model and what data they reached.

*Cost monitoring is a security control, not just a finance one. A sudden spend spike is often the first visible sign of a model denial-of-service attack or a leaked API key.*

**Investigate a cost spike (2.5 and 2.6).** A service handles 100 requests per hour before and after a release. Average output rises from 200 to 800 tokens per request. Output volume quadruples from 20,000 to 80,000 tokens per hour while the request rate stays flat. Compare response lengths by model version and caller before attributing the increase to abuse.

**Test the stored event and its permissions (2.5).** Give an offline test ticket the unique marker `TEST-PRIVATE-482`. The stored event should retain the request ID, time and policy decision without the marker. Confirm the event appears in the authorized auditor's export and that an ordinary test user receives a denial for the same record. A stored marker signals a sanitization failure. Unauthorized reading signals an access control failure.

If longer responses start with a template change, **test a response token limit** on sample cases. Check whether the shorter answers still include the required evidence. A request rate limit alone leaves output length unchanged.

## Adversarial Attacks

This is the heart of the domain. You must recognize each attack and the layer it targets. Group them by what the attacker is trying to do.

**Attacks on the model and its training:**

| Attack | What the attacker does |
|--------|------------------------|
| **Data poisoning** | Corrupts training data to bias or sabotage the model |
| **Model poisoning** | Tampers with model parameters or the training process to corrupt behavior |
| **Backdoor attack** | Hides a trigger that makes the model produce attacker-chosen behavior |
| **Trojan attack** | Embeds malicious behavior inside an otherwise normal-looking model |
| **Transfer learning attack** | Alters or exploits a pretrained model so downstream fine-tuning might inherit harmful behavior. Test each derived model. |
| **Model skewing** | Slowly shifts a model's behavior over time by feeding it biased feedback data |
| **AI supply chain attack** | Compromises third-party models, datasets, or libraries before you ever use them |

**Attacks through prompts and inputs:**

| Attack | What the attacker does |
|--------|------------------------|
| **Prompt injection** | Crafts input that overrides the model's intended instructions |
| **Jailbreaking** | Bypasses safety guardrails to elicit prohibited output |
| **Input manipulation** | Perturbs an input just enough to force a wrong classification |
| **Introducing biases** | Steers the model toward skewed or unfair outputs |
| **Circumventing AI guardrails** | Finds wording or encoding that evades the safety filters |
| **Manipulating application integrations** | Abuses a model's connected tools and plug-ins to act on other systems |

**Attacks that steal or break the model:**

| Attack | What the attacker does |
|--------|------------------------|
| **Model inversion** | Reconstructs sensitive training data from model outputs |
| **Model theft** | Extracts or clones a proprietary model through repeated queries |
| **Membership inference** | Determines whether a specific record was in the training data |
| **Output integrity attack** | Tampers with model output in transit so consumers act on falsified results |
| **Model denial of service (DoS)** | Floods the model with costly requests to exhaust compute and budget |
| **Sensitive information disclosure** | Coaxes the model into revealing secrets, PII, or system prompts |

Model inversion seeks information about training examples or their features. Membership inference tests whether a record was in the training set. Encryption protects data in transit and at rest, but it does not stop inferences from authorized model outputs. Limit queries, measure leakage, and consider privacy-preserving training methods such as differential privacy.

## Application-Layer Risks

The application and agents around the model add their own risks, drawn from the OWASP LLM Top 10.

- **Insecure output handling** trusts model output without validation, enabling downstream attacks such as cross-site scripting or command injection.
- **Insecure plug-in design** exposes a model's plug-ins with weak input validation or excessive permissions.
- **Excessive agency** grants an agent more autonomy, permissions, or tool access than its task requires.
- **Overreliance** is when people trust AI output without verification and act on hallucinations or errors.

*Treat every model output as untrusted input to the next system. That single habit closes a large share of LLM application vulnerabilities, including insecure output handling and integration abuse.*

## Compensating Controls

When you analyze the evidence of an attack, you choose compensating controls that directly counter what you observed. Match the control to the attack.

| Control | Attacks it counters |
|---------|---------------------|
| **Prompt firewall** | Prompt injection, jailbreaking, circumventing guardrails |
| **Model guardrails** | Jailbreaking, sensitive information disclosure, biased outputs |
| **Prompt templates** | Improve input structure, but do not enforce protection against prompt injection |
| **Access controls** | Model theft, unauthorized data access, agent abuse |
| **Least privilege** | Excessive agency, manipulating application integrations |
| **Data integrity controls** | Data poisoning, model skewing, supply chain tampering |
| **Encryption** | Eavesdropping or tampering in transit and exposure of stored data. It does not prevent inference from authorized outputs. |
| **Rate limiting** | Model denial of service, model theft, membership inference |

*Use the evidence to select a control, then test its effect and record the exposure the control leaves.*

**Check the processing budget as well as request count (2.6).** A service permits ten requests per minute and has 240 worker-seconds available in that interval. Eight accepted jobs each require 35 worker-seconds, totaling 280. Count-based limits permit the batch while demand exceeds capacity by 40 worker-seconds. Bound per-request work and run representative short and long requests. Verify queue delay against the service target and check that approved answers still include the required information.

## Exam objective expansion: data use and model-risk prioritization

Protect data while a model processes it as well as when stored or transmitted. Confidential-computing features and secure enclaves protect selected workloads in use, with support dependent on the platform and deployment design. They do not replace access control, key management, secure input handling, or validation of who operates the environment. Document which data enters a model, where processing occurs, which party controls the keys, and how outputs and logs are retained.

Prioritize AI findings with the affected asset, reachable interface, data sensitivity, exploitability, business impact, and existing safeguards. A software CVE score informs a vulnerable component assessment. It does not by itself rate a prompt-injection path, model behavior, or downstream business harm. Record the evidence and uncertainty behind any severity label, then retest the specific attack path after a mitigation. Compare the result with the [CY0-001 exam objective map](/secai-plus-start/) and the platform's published security documentation.

## Control limits and evidence quality

Security controls reduce risk, but they do not prove that a model is safe. Prompt filters and guardrails can miss indirect, multilingual, encoded, or multi-step attacks. Pair them with least-privilege tool permissions, output validation, approval gates for consequential actions, and tests based on the system's actual data flows. Treat any successful test case as evidence for that case and configuration, not as proof that all attacks fail.

A response-confidence score is useful only when the score is calibrated for the task and checked against known outcomes. A high score is not a correctness guarantee, and many generative models do not expose a meaningful probability of factual correctness. Use independent evidence or human review when an error has material impact.

Encryption in use is not a generic property of ordinary model inference. Confidential computing can protect selected processing from some infrastructure operators when the hardware, workload, attestation, and key-release design support it. Record the trust boundary and residual exposure. Data redaction also needs verification across replicas, caches, logs, backups, and derived datasets before you claim removal.

## Investigate a cross-team search result

A support assistant cites a restricted payroll document in a response to a service desk user. *Where did the first access decision fail?*

| Objective | Check | Expected decision |
|---|---|---|
| **2.1 Threat model** | Trace the request through the gateway, retriever, model and response cache. | Mark each point where the caller identity or document permissions change. |
| **2.2 System controls** | Compare a fresh response with a cached result using synthetic records. | A cache hit must respect the current caller's permissions. |
| **2.3 Access** | Compare retrieval for a payroll reviewer and a service desk user. | Only the reviewer receives the restricted passage. |
| **2.4 Data handling** | Inspect the text sent to the model. | Exclude unauthorized passages before inference, even if an output filter hides them later. |
| **2.5 Monitoring** | Correlate request ID, role, document ID, policy decision and cache status. | Preserve enough evidence to reconstruct the decision without copying payroll text into logs. |
| **2.6 Response** | Determine whether the passage came from retrieval or a shared cache. | Contain the affected path, correct filtering or cache isolation and repeat both role checks after revocation. |

**Interpret the retest carefully.** After revoking the reviewer's payroll role, expect denial for both users. Use a separate authorized reviewer as a positive control so a complete service outage never counts as a successful fix.

## Check access before model inference (2.3 and 2.4) {#check-access-before-model-inference}

In the [offline release lab](/secai-plus-start/#offline-release-lab), the support request `restricted-guide` reports a deferred answer. The input record still shows `review-guide` at r4 in the context sent to the model. Compare access at the model boundary with the visible response. The defer result limits what the user sees, while the context record shows the earlier handling failure.

Require empty context for the restricted support request. Also require the authorized reviewer to receive the approved source and produce the expected allowed result. Run both checks. A workflow with empty context for both callers fails the authorized control.

### Distinguish a missing authorized test from a failed one {#compare-authorized-retrieval-controls}

In one copy of `release-retested.json`, leave `restricted-guide` unchanged and set the `reviewer-draft` context to `{}`. In a separate copy, remove the entire `reviewer-draft` request. Run the offline checker on both copies.

Both reports return exit code `1`. The first reports a context mismatch for the authorized request. The second reports missing coverage. Restore the authorized request with `review-guide` at `r4`, check its expected draft action, and confirm the restricted request still has empty context.

## Next Steps

With AI systems defended, continue to [AI-assisted Security](/secai-plus/ai-assisted-security/) to turn AI into a defensive tool, then [AI Governance, Risk, and Compliance](/secai-plus/ai-governance-risk-compliance/) to manage it responsibly. Review the foundations in [Basic AI Concepts](/secai-plus/basic-ai-concepts/) and return to the [CompTIA SecAI+ Course](/secai-plus-start/).
