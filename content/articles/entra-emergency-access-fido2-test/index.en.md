---
title: "Test Microsoft Entra Emergency Access Accounts With FIDO2"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Run an authorized Entra emergency access drill. Verify a FIDO2 sign-in, its log event, and an alert received by a responder."
genre: ["Cloud Security", "Identity Security", "Disaster Recovery"]
tags: ["Microsoft Entra ID", "Emergency Access", "FIDO2", "Azure Monitor", "Sign-in Logs"]
cover: "/img/cover/entra-emergency-access-fido2-test.webp"
coverAlt: "A key symbol beside an identity check and alert indicator."
coverCaption: "A successful drill includes sign-in, a log entry, and alert delivery."
---

Your team stores a FIDO2 key for a Microsoft Entra emergency access account. Will the account still work when the normal administrator path fails? Run an **authorized sign-in drill** from the designated workstation, verify the **sign-in log**, and confirm the responder received the **alert**. Keep the UTC timestamps as the drill record.

<!--more-->

## Key Takeaways

- Test a **preconfigured account and physical security key** from the approved workstation.
- Verify the key sign-in in **Entra sign-in logs** and match the account object ID.
- Treat **delivery to the responder** as a separate outcome from the alert firing.

## Prepare the Drill

Use a tenant you administer and an approved test window. The worked example uses a lab tenant with two **cloud-only** emergency access accounts, registered hardware keys and a configured Azure Monitor alert. An account operator and a responder verify different parts of the drill. Allow about 30 minutes plus any log, evaluation and notification delay.

[Microsoft’s emergency access guidance](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) calls for at least two emergency access accounts, permanent active Global Administrator assignments, separate credential storage, phishing-resistant authentication and a designated secure workstation. Check that policies which would block or restrict emergency sign-in exclude the emergency accounts under the approved design. Inspect policy and registration before the exercise. Keep the drill separate from policy edits.

## Check Logging and Alert Delivery

Use your normal monitoring account to confirm interactive sign-in events reach the intended Log Analytics workspace. [Microsoft’s log integration instructions](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs) document the diagnostic settings and permissions. Confirm the scheduled rule is enabled and its action group targets the designated responder.

In Log Analytics, use the emergency accounts’ **Entra object IDs**. Replace both sample strings. Use the same filter in the scheduled rule. Preserve both success and failure events for this check.

~~~kusto
SigninLogs
| where UserId in (
    "REPLACE_WITH_FIRST_ACCOUNT_OBJECT_ID",
    "REPLACE_WITH_SECOND_ACCOUNT_OBJECT_ID"
  )
| project TimeGenerated, UserId, ResultType, CorrelationId
~~~

Microsoft’s [emergency account alert example](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access#monitor-sign-in-and-audit-logs) uses a threshold above zero for matching activity. Confirm the evaluation window and frequency cover the expected ingestion delay. Use your tenant’s separate monitoring policies for other sign-in categories and audit events.

{{< figure src="emergency-drill-evidence.webp" alt="An authorized sign-in is checked against an Entra log, a fired alert, and a responder receipt." caption="Example drill evidence. The responder confirms delivery separately from the sign-in and alert status." >}}

## Run One Sign-in and Trace the Evidence

1. The responder records the planned UTC window and expected notification channel.
2. The operator starts a fresh browser session on the designated workstation, selects the emergency account and uses its registered FIDO2 hardware key. Follow the [Microsoft passkey guidance](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-enable-passkey-fido2) for supported key enrollment.
3. The operator opens the Entra admin center, verifies the expected tenant and completes an approved read-only check, such as opening the role assignment view. End the emergency session once the check finishes.
4. The responder opens the matching sign-in event. Check **Authentication Details** for the successful key method, and compare the object ID and timestamp. Use the event or correlation ID to match the drill record.
5. In Azure Monitor, confirm the relevant rule fired. The responder verifies actual receipt in the approved channel and records its time. Repeat for the second account in a separate window.

| Evidence | Expected drill result |
|---|---|
| Account access | The registered key works and the operator opens the expected tenant and authorized view. |
| Sign-in event | The correct object ID and UTC time appear in the interactive log. Authentication Details show the key method. |
| Alert and delivery | The expected rule fired and the designated responder confirms receipt. |

These are expected results for the example. If the sign-in succeeds without a matching event, check the selected tenant, time range and ingestion. If the rule fires without delivery, check the action group and responder channel. Use the [Azure Monitor alert rule documentation](https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-create-log-alert-rule) to inspect those settings.

## Next Steps

Save only the evidence needed for the internal drill record. Leave any identifiers, workstation details and alert destinations out of public notes. Microsoft recommends validating the accounts at least every **90 days**. For a separate detection exercise, use the [Microsoft SOC home lab](/articles/microsoft-soc-home-lab-2026/).
