# Improvements

Issues found while checking the app on the `improve/ui-quality` branch, ranked by effect on the person using it. Every item was measured or reproduced. Run `node work/check_ui.mjs` to repeat the checks.

## Fixed

### Round 1

| Impact | Issue | Fix |
|---|---|---|
| High | One damaged value in saved data left a blank page | Saved data is repaired on opening, and a copy of the original is kept if an entry cannot be read |
| High | Keyboard and screen reader users lost their place after every action | Focus returns to the same control, or to the new page's heading. Dialogs have names |
| High | The browser's Back button left the app | Back returns to the previous page, or closes an open dialog. Each page has its own title |
| Medium | Expenses could be dated in the future, and amounts could be impossibly large | Forms explain the limit and refuse the value |
| Medium | History took about 300 ms to redraw per key typed with 1,000 expenses | Date formatting and grouping are faster, and off-screen days are not laid out |

## Open

| Impact | Issue |
|---|---|
| High | Labels on the monthly chart are about 7 px tall on phones |
| Medium | Setup is filled in with sample amounts, so a new user can save someone else's numbers |
| Medium | "Edit goal", "View all" and the sample links are only 17 px tall |
| Medium | Regional field labels are 9 px and the tagline is 10 px |
| Low | "Explore the sample dashboard" is offered when editing a real budget |

## Skipped

None yet.
