# 0004. Three named ratios instead of one "combined ratio"

Status: accepted, 2026-12-19

## Context

The canon uses two bases under one name. The business dictionary defines Combined Ratio as Loss Ratio plus Expense
Ratio, Loss Ratio being ultimate loss over earned premium for one accident year. `facts.json`'s `combinedRatio` is a
calendar-year IFRS 17 ratio net of reinsurance: for motor in 2025 it is 0.9883, while its loss ratio plus expense
ratio is 0.7119 + 0.2523 = 0.9642; the difference is the net reinsurance expense over insurance revenue.

## Decision

Kestrelmoor names three metrics, each defined by its calculation:

| Metric | Calculation | Basis |
|---|---|---|
| Accident-year loss ratio (gross) | ultimate loss ÷ earned premium, one accident year | the dictionary's Loss Ratio |
| Underwriting combined ratio (gross) | loss ratio + expense ratio | the dictionary's Combined Ratio |
| Calendar-year combined ratio (IFRS 17, net) | (insurance service expenses + net reinsurance expense) ÷ insurance revenue | `facts.json`'s `combinedRatio` |

Ratios are always computed from their parts, never stored. The semantic layer (stage 4) carries all three; a
question that says only "combined ratio" is ambiguous on purpose and is answered by asking which.

## Consequences

`facts.json` is not edited (0001): its field is read as the third metric.
