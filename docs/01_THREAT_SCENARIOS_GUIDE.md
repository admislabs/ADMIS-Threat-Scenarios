# Threat Scenarios Guide

ADMIS Threat Scenarios Preview packages five high-signal demos around the current agentic security problem: LLM agents are increasingly connected to tools, credentials, APIs, files, terminals, and business systems.

The purpose of this drop is not to reveal the ADMIS production risk engine. The purpose is to demonstrate the control point:

```text
Agent proposes action
        ↓
ADMIS Action Guard evaluates the proposed tool call
        ↓
Decision is returned before execution
        ↓
Action is allowed, constrained, escalated, quarantined, blocked, or aborted
        ↓
Receipt is issued
```

## Why these five scenarios

The five scenarios were selected because they map to real enterprise concerns:

1. Sensitive data movement
2. Privileged identity misuse
3. Multi-signal suspicious behavior
4. Unknown or low-trust agents
5. Autonomous actions in regulated workflows

## Public claim discipline

Use precise claims:

- “pre-execution authorization”
- “tool-call guard”
- “decision receipt”
- “sanitized demo policy”
- “breach-pattern demo”

Avoid overclaims:

- “prevents all breaches”
- “cryptographically impossible”
- “production-grade risk scoring”
- “full enterprise control plane”
