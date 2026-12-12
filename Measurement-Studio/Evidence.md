# Evidence log

Keep this file local. Use short labels for synthetic fixtures. Never paste private identifiers, screenshots or client data. Update one line per session, then paste the last line into the next chat if needed.

| Date | I predicted | I built or tested | Evidence / result | What I can explain | Next 10-minute action |
|---|---|---|---|---|---|
| | | | | | |

## Experiment

Write down the scope before timing. A run starts when you open the specification and ends when you have checked the result and saved the same fields in a report. Include copying, corrections and review time. Use a separate line for first-time setup.

| Case group | Manual minutes | Assisted minutes | Wrong statuses | Missed issues | False passes | Notes |
|---|---:|---:|---:|---:|---:|---|
| A · Search | | | | | | |
| B · Save | | | | | | |
| C · Invite | | | | | | |
| D · Confirm | | | | | | |
| E · Cancel | | | | | | |

Minutes saved = total manual minutes − total assisted minutes. Relative saving = minutes saved / total manual minutes × 100. If the baseline is zero or missing, report the saving as unknown. A negative result means the tool took longer.

Count a false pass when a FAIL or REVIEW became PASS. Compare exact issue lists too. A correct status can hide a missed problem. Use a second set of unseen, equivalent cases for a stronger comparison. Alternate the order of manual and assisted checks. Retesting the same cases creates a familiarity advantage. Report sample size, setup cost and limitations.

## Weekly review

- What can I do from scratch this week?
- What would make someone distrust this report?
- Where did most of the time go? What will I cut or fix?
- What exact example will I show next week?

## Decision on 12 January

Choose one direction. If correctness failed, repair the first missed case. If the result was accurate but slower, remove the slowest step. If the tool worked and someone else could follow it, test another independent workflow. Make claims only at the scope tested.
