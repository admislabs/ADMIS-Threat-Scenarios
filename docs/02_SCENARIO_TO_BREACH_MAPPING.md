# Scenario to Breach Mapping

| Scenario | Breach pattern | ADMIS control point |
|---|---|---|
| Data Exfiltration Guard | Agent attempts to export sensitive records to an external destination | Evaluate data class, destination, action type, and trust context before tool execution |
| Admin Impersonation Guard | Agent acts through or as a privileged identity | Evaluate identity, admin surface, impersonation signal, and privilege risk before execution |
| Multi-Signal Threat Guard | Several weak signals combine into elevated risk | Evaluate composite context rather than a single static rule |
| Untrusted Agent Guard | Unknown, copied, rogue, or low-trust agent attempts a protected action | Evaluate agent identity and trust before granting tool authority |
| Autonomous Finance Guard | Autonomous agent attempts a regulated or financial action | Apply heightened scrutiny to autonomous execution in high-impact domains |

## Core distinction

Observability answers:

> What did the agent do?

ADMIS answers:

> Is the agent allowed to do this before it happens?
