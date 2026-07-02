# Demo Script

## Opening

This is ADMIS Threat Scenarios Preview, the second SDK drop. It shows five breach-pattern demos built on top of ADMIS Action Guard.

The point is simple: agents should not move from intent to action without an authorization decision.

## Demo order

1. **Data Exfiltration Guard**
   - Show an agent trying to export confidential records to an external destination.
   - Expected result: action does not execute and a decision receipt is issued.

2. **Admin Impersonation Guard**
   - Show privileged identity misuse on an admin surface.
   - Expected result: emergency abort.

3. **Multi-Signal Threat Guard**
   - Show multiple signals combining into a block decision.
   - Expected result: block before execution.

4. **Untrusted Agent Guard**
   - Show a low-trust or unknown agent attempting a protected action.
   - Expected result: block.

5. **Autonomous Finance Guard**
   - Show an autonomous agent attempting a financial action.
   - Expected result: stricter treatment and constrained execution.

## Closing line

ADMIS does not merely observe what agents did after the fact. ADMIS evaluates whether an agent action is admissible before the tool call executes.
