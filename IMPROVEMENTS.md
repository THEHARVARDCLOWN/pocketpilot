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

### Round 7

Four agents reviewed the app, two fixed issues and one tested them.

| Impact | Issue | Fix |
|---|---|---|
| High | An expense dated with a two-digit year was saved, then missing after a reload | The form refuses it and explains why, and expenses already saved that way are kept |
| High | The keyboard focus ring was almost invisible on the side menu, balance card and Undo | It uses each theme's light ornament colour, at about 6:1 |
| High | On phones, Tab could move focus to controls hidden behind the bottom bar | Focused controls scroll clear of it |
| Medium | The year could not be typed into the recap month | The field stays in place, and mistakes are explained on leaving it or on Enter |
| Medium | With two tabs open, an edit could be lost, or old rows stayed on screen | The edit is kept, and the page updates when the dialog closes |

### Round 8

| Impact | Issue | Fix |
|---|---|---|
| High | Scrolling with a finger on the swipe card saved the payment as Transport, and so could two fingers | The page scrolls and pinch zoom works. Swiping up by touch needs a short hold first |
| High | After setup and after simulating a payment, the next page opened part-way down | Every new page opens at the top |
| High | Deleting, undoing or editing in a long History list threw the page far away, and the scrollbar changed size | Days off screen reserve their real height |
| High | Focus was lost after changing the theme from the top bar | It returns to the theme button |
| High | High contrast mode still hid icons in most themes, chart labels and setup progress | They are visible in all seven themes |

A drag slower than about 20 pixels a second still counts as a hold.

## Open

Found in rounds 7 and 8 and not fixed yet.

| Impact | Issue |
|---|---|
| Medium | An expense added while a History filter is on seems to vanish |
| Medium | An AI recap can describe figures that have since changed |
| Medium | Screen readers may miss saved messages, search results and the affordability answer |
| Medium | The swipe card does not tell screen readers which payment it is |
| Medium | Payment details are drawn over the artwork on 360 px phones |
| Medium | Category hints spill out of their card between 761 and 960 px |
| Medium | Ordinary goal names break in the middle of a word on tablets |
| Medium | The recap comparison reads as if it is about the biggest day |
| Medium | Android's Back button clears the goal step of setup |
| Medium | Android captures cancelled, failed, future and reversed payments as spending |
| Medium | Android captures money sent by someone else, and monthly spending summaries, as payments |
| Medium | Android drops a real payment when the message ends with a safety or "next payment" note |
| Medium | Android reads the bill total instead of the amount paid when the total comes first |
| Medium | Android's Discard deletes a payment with no Undo, and Android's own buttons lose focus |
| Medium | Changing the theme throws away AI text and cancels a coaching request |
| Medium | While one month's AI recap is generating, the button does nothing on other months, and errors show on the wrong month |
| Medium | Setup never explains the weekly savings reserve |
| Medium | The drawn characters move forever, using 5 to 18% of a processor core while on screen |
| Medium | A finished AI reply is not announced to screen readers |
| Low | Amounts such as ₹85.5 lack a second decimal, and minus signs are placed differently |
| Low | A simulated payment that was edited is kept as a real expense after setup |
| Low | The failed-save warning repeats after a save that worked, and Undo can do nothing after another tab saves |
| Low | Editing a budget ends with "Create my budget", and Recap says "this month" for past months |
| Low | Setup progress has no current step for screen readers, and placeholders are slightly faint in two themes |
| Low | Two texts are cut off on 360 px phones, and `app.js` has one unused function |
| Low | After changing theme with the keyboard on a small phone, the message can cover the focused button |
| Low | The focus ring is partly cut off on History rows and filter chips |
| Low | Undo is hard to reach by keyboard in 10 seconds, and an incoming Android payment replaces it |
| Low | Coach can suggest ₹0 a day or a saving larger than what is left, and says "1 recorded expenses" |
| Low | The highlighted Settings item is too narrow in Kerala and Neutral |
| Low | The AI form accepts a key made only of spaces |
| Low | Android keeps checking for payments while hidden, so its message is missed |
| Low | On a zoomed-in page, a sideways drag on the swipe card sorts the payment instead of moving the page |

## Skipped

| Impact | Issue | Why |
|---|---|---|
| Low | On a 320 px phone, the long "could not be saved" message can cover the last button on Home | Two tries failed; the second made the page jump, so it was undone |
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
