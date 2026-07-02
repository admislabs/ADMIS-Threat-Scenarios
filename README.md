# ADMIS Threat Scenarios Preview v0.1

**Breach-pattern demos for AI agent action control.**

This is Drop 02 in the ADMIS Security SDK sequence. It is an additive scenario pack for [**ADMIS Action Guard**](https://github.com/admislabs/ADMIS-Action-Guard)

The purpose of this drop is to make the ADMIS wedge concrete: AI agents should not be allowed to turn unsafe intent into unauthorized action. Each scenario demonstrates a pre-execution decision before a tool call executes.

## Positioning

**ADMIS Threat Scenarios Preview:** five breach-pattern demos showing how ADMIS Action Guard evaluates, constrains, blocks, quarantines, or aborts AI agent actions before tool execution.

**Category line:** breach-pattern testing for agentic security.

## Prerequisite

Clone the [**ADMIS Action Guard**](https://github.com/admislabs/ADMIS-Action-Guard) repo first and follow the installation instructions outlined in that repo's README file.



Then run the scenarios from this repo:

```bash
cd ../ADMIS-Threat-Scenarios
python examples/01_data_exfiltration_guard.py
```

## Included scenarios

|#|Scenario|What it demonstrates|
|-|-|-|
|01|Data Exfiltration Guard|Blocks or quarantines an agent trying to export sensitive data to an external destination|
|02|Admin Impersonation Guard|Emergency-aborts privileged identity misuse on an admin surface|
|03|Multi-Signal Threat Guard|Blocks an action when multiple weak signals combine into high-risk behavior|
|04|Untrusted Agent Guard|Blocks low-trust or unverified agents before execution|
|05|Autonomous Finance Guard|Applies stricter scrutiny to autonomous financial actions|

## Run all scenarios

```bash
python run_all_scenarios.py
```

Or run individually:

```bash
python examples/01_data_exfiltration_guard.py
python examples/02_admin_impersonation_guard.py
python examples/03_multi_signal_threat_guard.py
python examples/04_untrusted_agent_guard.py
python examples/05_autonomous_finance_guard.py
```

