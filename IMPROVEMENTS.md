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

### Round 9

| Impact | Issue | Fix |
|---|---|---|
| Medium | An AI recap or coaching reply could describe old figures, vanish on a theme change, or appear under the wrong month, key or provider | Each reply is kept with the figures and month it was written for, and late replies are ignored |
| Medium | Screen readers missed saved messages, results and AI replies, and the swipe card did not say which payment it showed | They are announced, and the card names its merchant, amount, date and suggestion |
| Medium | The purchase amount being typed was erased when AI coaching finished | It is kept |
| Medium | Android's Discard had no Undo, its buttons lost focus, and Back cleared the goal step of setup | Discard can be undone, focus stays, and the typed goal is kept |
| Medium | The drawn characters moved forever, using 5 to 18% of a processor core | They move for up to 5 seconds, then rest |
| Low | The wrong payment could be sorted if the list changed during the card's animation | The payment on the card is the one sorted |

### Round 10

Visible changes. Two agents reviewed the design and the code, one made the changes and another tested them.

| Impact | Issue | Fix |
|---|---|---|
| High | Banners took up to 390 px on phones and pushed the swipe card, lists and totals down | They are 137 to 243 px tall at 390 px wide, with the artwork beside the text |
| Medium | Choosing a category in the expense form took two taps in a plain list | Four buttons with icons |
| Medium | The weekly chart did not mark today or relate to the budget | Today is highlighted, and a dashed line shows the daily allowance |
| Medium | The monthly chart joined days with a sloping line, so one expense looked like a gradual rise | One bar for each day |
| Medium | The label on a dragged card was faint and slid off the screen | A bold label that stays in view, and the matching category is highlighted |
| Medium | On narrow screens, payment details covered the artwork and category hints left their card | Both have room |
| Low | Dialogs tinted the page behind them pink, blue or olive | A neutral dark background |

### Round 11

| Impact | Issue | Fix |
|---|---|---|
| Medium | Only five themes moved between pages, and dialogs and messages appeared and vanished suddenly | In every theme, pages slide in from the side they are on, dialogs glide up and away, messages slide, and the next payment card rises into place. All of it is off when a device asks for less motion |
| Medium | Large neighbouring amounts on the weekly chart cut each other off | They are shortened, such as ₹1.5k, and the chart takes the full width on narrow tablets |
| Low | The seventh theme sat alone on a second row in Settings on wide screens | All seven share one row |

## Open

Found in rounds 7 to 10 and not fixed yet.

| Impact | Issue |
|---|---|
| Medium | An expense added while a History filter is on seems to vanish |
| Medium | Ordinary goal names break in the middle of a word on tablets |
| Medium | The recap comparison reads as if it is about the biggest day |
| Medium | Setup never explains the weekly savings reserve |
| Medium | Deleting an expense sends keyboard focus to the top of the page |
| Medium | Printing hides expenses behind the bottom bar and leaves the bars blank |
| Medium | Monthly totals from about ₹10,000 run into the next column on phones |
| Medium | Switching apps on Android erases an AI key or model that was typed but not applied |
| Medium | Empty lists show one line of plain text, unlike the Inbox |
| Medium | On desktop, Coach and Recap leave large gaps under their shorter panels |
| Low | On phones, the History filters run off the edge of the screen |
| Low | At about 760 px wide, a very long name on Home touches the artwork in three themes |
| Low | Undoing a delete can move the expense to the top of its day |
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
| Low | Very large text on phones cuts off shop names and makes Inbox scroll sideways |
| Low | Very large amounts are cut off on the swipe card |
| Low | The hosted Coach page mentions AI, which that version does not have |
| Low | `work/integrate_kerala.py` was a one-time step and damages `kerala.css` if run again |

## Skipped

| Impact | Issue | Why |
|---|---|---|
| Medium | Android captures failed, cancelled, future, reversed and received payments as spending, drops some real ones that end with a note, and can read the bill total as the amount | Two tries still missed or misread real payments, so they were undone. Captured payments wait in the inbox for review |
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
