# PocketPilot web demo

With Python installed, run from this directory

```sh
python server.py
```

Then open http://127.0.0.1:8766/. Use `python server.py --port 8000` to choose another port. The HTML can also run on a static server, but AI recap generation requires the included server.

## Try the flow

1. Enter a name, savings goal and weekly budget, then choose a theme. The sample dashboard is also available from the welcome screen.
2. Open Inbox and select **Simulate UPI**.
3. Send a sample payment to the inbox. Drag left for Food, right for Shopping or up for Transport. Use the category buttons for all four choices, including Other.
4. Check Home for updated totals. Use Undo after sorting or deleting an expense.
5. Open Coach to see weekly category totals, purchase counts, a comparison with the same days last week, and the affordability calculator. Switch themes from the button at the top of any page or in Settings.
6. Open **Recap** to view the monthly trend, category breakdown and daily average. Select an earlier month to review its spending.
7. Coach and Recap show built-in coaching without a key. For optional AI, choose Groq or OpenAI in Settings, enter your own key and apply it for the session.
8. Choose **Rewrite with AI** in Coach or Recap. The request runs only when you select the button. If it fails, the built-in version stays.

## Demo boundaries

Payment notifications are simulated. Weekly snapshots and affordability calculations run locally. Optional AI coaching and monthly recaps call Groq or OpenAI using your key and selected model. Groq has a free plan with limits and requires account holders to be 18 or older. OpenAI usage may incur charges. Coaching sends category totals and counts, daily amounts and counts for comparable weeks, and weekly allowance figures. Recaps send monthly category totals and daily amounts. Names and merchants are excluded. Real notification capture requires a separate Android implementation with user consent.

Budget data is stored in browser local storage. The API key is held in page memory for the current session and cleared on refresh. The demo uses original procedural artwork inspired by regional motifs. Charts and the rest of the app work without a paid API or a build step.
