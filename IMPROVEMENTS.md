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

### Round 2

| Impact | Issue | Fix |
|---|---|---|
| High | Monthly chart labels were about 6 px tall on phones | Phones get a narrower chart with readable labels, and a rounded scale |
| Medium | Setup was filled in with sample amounts, which a new user could save as their own | Fields start empty with examples, and Back keeps what was typed |
| Medium | "Edit goal", "View all" and the sample links were 17 px tall | They are at least 27 px tall, in the same positions |
| Medium | Regional field labels were 9 px and the tagline 10 px | Raised to 12 px and 11 px |
| Low | "Explore the sample dashboard" was offered while editing a real budget | It now says "Keep my current budget" |

### Round 3

| Impact | Issue | Fix |
|---|---|---|
| Medium | Field borders had 1.4 to 2.2 to 1 contrast, below the 3 to 1 guideline | Darker borders mixed from each theme's own colours |
| Medium | The local server closed the connection when an AI provider sent an unexpected reply | It returns a clear error |
| Medium | The local server answered requests sent by other websites, and listed its folders | Only this computer's own page is answered, and folders are not listed |
| Low | A long name without spaces widened the page in the Neutral theme | Long names wrap |

### Round 4

| Impact | Issue | Fix |
|---|---|---|
| High | Two open tabs overwrote each other's expenses | A change in one tab is picked up by the other |
| Medium | "Saved" messages hid the warning that saving had failed | The warning is always shown |
| Medium | Keyboard focus was lost while AI was generating | The button keeps focus while it shows progress |
| Medium | Android's payment review accepted impossible amounts and future dates | Same limits as the other forms |
| Low | The hosted build stopped in a OneDrive folder | It clears old files without deleting read-only folders |

### Round 5

A full check of the same areas found no high or medium issues. Later rounds looked at new areas.

### After the loop

| Impact | Issue | Fix |
|---|---|---|
| Medium | Expenses added while exploring the sample were cleared when setup finished | They are kept. Only sample expenses and simulated payments are cleared |

### Round 6

| Impact | Issue | Fix |
|---|---|---|
| High | Settings could not be reached on a phone held sideways | The side menu scrolls, and Settings is also in the top bar |
| Medium | Browsers that show the recap month as a text box accepted anything and displayed "NaN" | Months are checked, with a message that explains the format |
| Medium | Windows high contrast mode hid the icons, bars and current page | They are visible, and artwork behind text is hidden |
| Medium | Android could restart the page, losing typed details and the AI key, when split screen or dark mode changed | The app handles these changes without restarting |
| Low | Dates stayed on yesterday when the app was left open overnight | Dates refresh when the app is opened again |
| Low | The Undo message disappeared after 6.5 seconds | It stays for 10 seconds, and waits while pointed at or focused |
| Low | Sunday said "1 days left" | It says "1 day left" |

## Skipped

| Impact | Issue | Why |
|---|---|---|
| Low | `styles.css` still has rules for earlier Tamil artwork that `regional.css` replaces | Little gain for the risk of changing how a theme looks |
| Not checked | Screen readers, and the updated app on a real Android phone | Neither was available here. The Android app builds and its pages were tested with a stand-in for the phone |

## Skills used

Installed in `.claude/skills/`, which is not committed.

- Official, from [anthropics/skills](https://github.com/anthropics/skills): `frontend-design` and `webapp-testing`. The second one's scripts need Playwright, which is not installed, so its method was followed with `work/check_ui.mjs`.
- Written for this project: `accessibility-check`, `performance-check`, `security-check` and `code-quality-check`. The official security and code review plugins depend on hooks and several agents, so they do not work as copied skill folders.

Third-party skills to consider, not installed:

| Link | Purpose | Risks |
|---|---|---|
| [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) | Accessibility, performance, Core Web Vitals and best practices. MIT licence | Not from Anthropic. Some advice assumes a build step or public search ranking |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills), `web-design-guidelines` only | Checks interface code against a published set of rules | Not from Anthropic. GitHub detects no licence, and other skills there can deploy to Vercel |
