# Measurement Studio | Shivam’s 30-day build plan

**14 December 2026 – 12 January 2027** · 20 weekday evenings · 8:45–9:35 pm IST proposed · 16 hours 40 minutes

## Start here in ChatGPT

Use this conversation, or add this file to one private ChatGPT Project called Measurement Studio. The case below works on its own. For local coding, unzip the starter and open README.md. If the chat cannot see your code, share the small synthetic function and its test output. Do not assume separate chats see local files.

**First message to send**

> Start session 01 using this plan. I have 50 minutes. Show the Slot Selected case and ask for my prediction. Wait for my answer before showing any result or code.

**Project instructions to copy**

> Coach me through one session at a time. I work in analytics implementation and QA. I am new to JSON and APIs and have some Python experience. Ask for my prediction first. Give a small hint only after I try. Review my own test, explain one misconception in plain language and give me one changed case to solve independently. Avoid completing the whole feature unless I explicitly ask. Ask me to explain any supplied solution. End with evidence, one recall question and the next ten-minute action. Use synthetic examples. If you lack my files or results, ask for the relevant snippet and never invent a successful test. Keep a clear distinction between the starter, my code and AI-assisted work.

## The product

An analyst chooses the expected event from a tracking specification, supplies one captured event, sees reviewable discrepancies and checks a second capture after a fix. The first customer is the analyst doing that repetitive work. A downstream developer should be able to act on the report without a call.

**Minimum useful version** · A structured spec, a capture, precise deterministic checks, a readable finding and a reliable retest on synthetic data. Add one rule yourself, test unseen cases and explain how it works. If time runs short, protect this path.

**Stretch version** · Support one standard PowerPoint table and one editable output slide. Add a local paste interface and evaluate AI-written notes. Drop the interface first if you are behind. Never label a failed import as a clean result.

**Outside this month** · Arbitrary slide extraction, screenshots and OCR, auto-capturing real devices, multiple analytics platforms, paid APIs, cloud deployment, autonomous agents and sales. Keep training data fictional. Do not upload or reuse client decks, raw logs, identities or employer code.

## Sunday reset · 13 December

After sleeping, take 15 minutes. Decide in your own words what extra income would let you do. Describe an ordinary Tuesday a year from now if the habit stays the same, then the Tuesday you want. Pick one visible difference. On paper write your reason and a maximum of three commitments. Pick the entertainment window you will keep. Leave the exercise ready to open.

At the first urge to scroll, ask whether you actually want a break or are avoiding an unclear task. If you need a break, take one deliberately. In the evening, write the first visible action for Monday. Privately, calculate accessible cash divided by your average monthly spending if you want a baseline for financial independence. Keep personal figures out of the project.

## A work night

- After work, eat or decompress first. If work ends on time, at 8:45 pm put the phone out of reach with the hotspot left on if needed. Keep calls available. Block the feeds for 50 minutes. Keep gym, football and sleep.
- Use 5 minutes for closed-book recall, 10 for one concept and a prediction, 25 for the smallest change, and 10 to test, explain and log it. On a 45-minute day shorten the reading. On a 60-minute day add a fresh case.
- If work runs late, use ten minutes for one prediction, one test or one explanation. Stop there. If you are exhausted, sleep. Resume the first unfinished task at the next session. A missed day never doubles tomorrow’s load.
- Weekends, 25 December and 1 January are free. At most, use an optional short catch-up if you want it. Do not trade a full weekend for an overambitious feature list.

## Session 01 · Predict before running

The fictional app books football turfs. A slot selection requires venue_id as a string, player_count as an integer and is_weekend as a boolean. The optional source must be a string if present. All four are **event** properties. The expected event name is exactly Slot Selected.

~~~json
{
  "event_type": "Slot Selected",
  "event_properties": {
    "player_count": "5",
    "is_weekend": false,
    "source": "search"
  },
  "user_properties": {
    "venue_id": "V07"
  }
}
~~~

1. What should the status be? Write the exact path, expected type and observed state of each problem.
2. Does false mean absent? Does the location of venue_id matter? What happens if the same field exists in both places?
3. Can this one payload show that the event fired exactly once or explain the root cause? What other evidence would you ask for?
4. Only after predicting, run the CLI in README.md. Explain one difference between your answer and the result. If you got it all right, invent a case that could fool a naive implementation.

## The 20 sessions

Use the dates as checkpoints. The proof at the end of a session matters more than the date.

### Week 1 · Read and change the checker

**01 · Mon 14 Dec · Read one event**  
Predict the result of the example below. Run the broken and corrected examples separately. Trace each mismatch back to its JSON path. Save one developer note with expected, observed and how to retest.

**02 · Tue 15 Dec · Write your first tests**  
Open first_test.py. Compare player_count set to 0 and to the string "0". Write two assertions before running them. Explain why passing a type check cannot prove a valid team size.

**03 · Wed 16 Dec · Handle missing data**  
Make three copies of a valid event. Remove source, set it to null, then set it to an empty string. Predict each outcome and write a test for each. Write down which behaviour is a business decision.

**04 · Thu 17 Dec · Choose a new rule**  
Design an optional minimum for integer properties. Use a separate spec copy with minimums set to {"player_count": 1}. Define expected outcomes for 0, 1, false and "5". Write the failing tests first.

**05 · Fri 18 Dec · Implement the minimum**  
Accept that one extra spec key, reject unknown targets, and check the minimum only after a valid integer type. Test the boundary and rerun the baseline. Explain your change without looking at the code.

### Week 2 · Compare multiple cases

**06 · Mon 21 Dec · Measure the starting point**  
Use practice/cases.json. Manually label all 15 records in groups A to E. Time each group through a short report. Compare your calls with the key only afterwards. Record errors honestly.

**07 · Tue 22 Dec · Validate a batch**  
Write a loop that returns one status per case ID using check(). Keep the input order. Start with group A. A malformed entry must be reported as INPUT ERROR without losing its neighbours.

**08 · Wed 23 Dec · Summarise with SQL**  
Use Python sqlite3 in memory. Insert case ID and status for each result using parameterised SQL. Write a GROUP BY query for counts by status. Reconcile the counts to the input length and compare with grade.py.

**09 · Thu 24 Dec · Report a retest**  
Match an earlier and a later result by case ID and expected event. Compare sets of field and issue pairs. Show resolved, new and still open. Test a case where one defect is fixed and a different one appears.

### Week 3 · Connect the specification to a report

**10 · Mon 28 Dec · Define the input table**  
Create one synthetic PowerPoint slide with the table below or copy the rows into a list of lists. Write one row-to-spec converter. Reject a duplicate field or unknown type. Keep the slide and row numbers as separate evidence.

**11 · Tue 29 Dec · Try one PowerPoint import**  
With python-pptx in an isolated environment, read a single native table and pass its rows to the converter. If there is no table, ask for review. If setup takes more than 15 minutes, keep the manual table adapter and move on.

**12 · Wed 30 Dec · Make the result readable**  
Render a short report from structured findings. Include case, status, field, expected, observed and retest action. Include one sentence on scope. Avoid raw values. Ask a reader to name the next action.

**13 · Thu 31 Dec · Export a review slide**  
Use python-pptx to write one editable results slide for one synthetic event. Reopen it and compare every row to the checker. Use a second slide or flag overflow if rows do not fit. Keep the text report as a fallback.

### Week 4 · Try the workflow and challenge its limits

**14 · Mon 04 Jan · Define a local API**  
Sketch a POST /validate request with spec and event objects and a response with status and findings. Implement a local function accepting that JSON. Distinguish malformed input from a valid request that found defects. No hosted service is required.

**15 · Tue 05 Jan · Offer a paste workflow**  
Choose one input method. Use Streamlit locally with two text areas and one Validate button, or pipe JSON to the existing CLI with --event -. Display useful parse errors. Keep the rules inside check().

**16 · Wed 06 Jan · Evaluate AI on a narrow task**  
Use five synthetic findings. Give ChatGPT only the structured results and ask for concise developer notes. Score field accuracy, preservation of facts and invented causes. Keep the checker as the authority for status.

**17 · Thu 07 Jan · Test a fresh batch**  
Have a peer or a separate chat vary five case groups using the same rules. Label the expected outcomes independently before testing. Time a comparable manual and tool-assisted run including review. Log all misses, even when the status looks right.

**18 · Fri 08 Jan · Observe a user**  
Give someone outside the project the synthetic example and instructions. Ask them to validate and retest without your coaching. Capture their first stumbling point. If unavailable, record a clean run yourself and mark external feedback as pending.

### Final two sessions · Show the work and decide

**19 · Mon 11 Jan · Defend the work**  
Fix the largest verified issue. Record a 90-second demo and prepare one interview answer covering the problem, your specific change, why you used explicit rules, measured result and one remaining risk. Keep the demo private.

**20 · Tue 12 Jan · Make the decision**  
Rerun tests and grade.py. Compare manual and assisted time, false passes and fresh-case findings. Find three suitable job descriptions and record recurring gaps. Choose one next investment using the decision guide below.

## Test specification for the PowerPoint exercise

Use one native table with these exact headers and one event. Accept only yes or no in the Required column. This first import intentionally covers types only. The separate minimum rule does not come from this slide.

| Event | Field | Type | Required |
|---|---|---|---|
| Slot Selected | venue_id | string | yes |
| Slot Selected | player_count | integer | yes |
| Slot Selected | is_weekend | boolean | yes |
| Slot Selected | source | string | no |

## Three reusable prompts for Wispr Flow

Use Snippets → Add new. Put the bold words in the spoken trigger field and the following text in the expansion. Speak your actual attempt after the prompt. Read back dictated code and identifiers before sending.

**Studio coach**

> Ask me one question about the next unfinished session. I will predict what happens and explain why in my own words. Correct the first misconception, then give me one similar case. Wait for my answer each time.

**Studio review**

> Review my diff as a senior engineer. Find the smallest input that breaks my rule. Explain the consequence for an analyst. Do not edit code yet. Ask me to write the failing test first.

**Studio close**

> Turn my spoken update into one short log entry with my prediction, change, evidence, remaining uncertainty and first action tomorrow. Flag anything I claim without proof. Ask one question I should answer from memory next time.

For Codex use Studio review on your own change, then ask it to run the tests and show their output. For an interview drill ask ChatGPT to role-play a hiring manager who wants to know why the same property can appear in two scopes and why an AI model should not decide a pass. Keep one topic per session.

## How to evaluate the product

Use Evidence.md. Write expected labels before looking at automated results. Record setup time separately and include copying and review time on each run. Compare the same reporting task on equivalent inputs. A successful run on supplied examples is only a regression check.

- **Correctness** · Count wrong statuses, missing findings and false passes. Zero false passes is a target on the tested set. A single false pass takes priority over more features.
- **Usefulness** · How many minutes did you save over five comparable groups? Aim for 50% as a stretch. Report the actual number, even if negative. State sample size, repeated cases and who ran the test.
- **Learning** · Can you write a new boundary test and explain the relevant function without assistance? Can you identify a mistake in an AI suggestion?
- **AI experiment** · Give ChatGPT five structured synthetic issues and ask it to return field, observation, suggested retest and unknowns. Compare to a fixed text template. Count unsupported causes, omitted facts and altered statuses. Keep the template if AI adds errors or extra review time.
- **Evidence** · Keep a short demo, a before/after example, your own tests, decision notes and one honest limitation. Separate starter code from your contribution.

## After 12 January

If checks are unreliable, fix the first false pass. If they are reliable but slow, time the bottleneck. If another analyst can use the tool and time falls, test it with two more independent users using synthetic data before adding another platform. Ask what they do today, where they slow down, what evidence they trust and whether they would use it on the next run.

For a better analytics role, compare three postings for analytics implementation, digital analytics QA or product instrumentation. Turn the most frequent missing skill into a new exercise. Build a five-line story about the task, your code, the hardest bug, the measured result and its limits. State that the data were synthetic.

For an AI engineering path, first expose the checker through a tested local API. Then evaluate drafts of notes or candidate rules against labelled examples with human review. Study retrieval only if users struggle to find the right spec. Consider agents only if a real task requires a choice of tools. Keep deterministic decisions in code.

Commercial work can wait. Before you share work externally, check rights to the code and the permitted scope of any side work. A private synthetic exercise is enough for this month. Do not assume a test result is a client testimonial.

## Reference shelf · open only when a task needs it

- [Amplitude raw event view](https://amplitude.com/docs/analytics/user-data-lookup) and [event vs user properties](https://amplitude.com/docs/data/user-properties-and-events). Real views can include persisted user information. The starter uses a simplified subset.
- [JSON in Python](https://docs.python.org/3/library/json.html), [unit tests](https://docs.python.org/3/library/unittest.html) and [SQLite](https://docs.python.org/3/library/sqlite3.html).
- [python-pptx quickstart](https://python-pptx.readthedocs.io/en/latest/user/quickstart.html) and [Streamlit installation](https://docs.streamlit.io/get-started/installation/command-line). Only relevant to later optional work.
- [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), [Study mode](https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt), [Codex](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) and [Flow snippets](https://docs.wisprflow.ai/articles/5784437944-create-and-use-snippets).
- [Sarthak Virmani’s video](https://youtu.be/3va19BXVV0k). See 3:26 for the daily note, 6:04 for shorter deadlines, 9:32 for what to give up and 12:50 for a decision date. The 2002 paper that appears to match the example around 6:56 [was retracted](https://pubmed.ncbi.nlm.nih.gov/42684323/). Treat the schedule as a personal experiment.
- [If–then planning](https://doi.org/10.1080/10463283.2024.2334563), [progress monitoring](https://pubmed.ncbi.nlm.nih.gov/26479070/), [retrieval practice](https://eric.ed.gov/?id=EJ1319572) and [an AI-assisted coding experiment](https://www.anthropic.com/research/AI-assistance-coding-skills). These inform the method. The exact timing and targets are proposed for this project.
