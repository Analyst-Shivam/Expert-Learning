# Measurement Studio · Start here

A local exercise for a football booking app. The checker compares one expected event with one Amplitude-style capture. It runs without a network connection, packages, keys or real customer data.

## Before running anything

Open samples/spec.json and samples/capture.json side by side. The spec asks for properties on the event itself. Write down every problem you can defend. What is present, what is missing and what evidence would you need before blaming a developer? Keep your prediction.

## Try the starter

Unzip the folder. In VS Code choose File → Open Folder → Measurement-Studio, then Terminal → New Terminal. On Mac use the commands below. On Windows replace python3 with py. Use Python 3.9 or newer. For the later optional interface, use a recent Python version in a separate virtual environment.

    python3 studio.py
    python3 studio.py --event samples/retest.json
    python3 -m unittest -v

The first command deliberately reports FAIL and returns 1. This means it found a defect. The second should pass. The third checks the code with 14 baseline tests. Run the commands one at a time. The learner exercise is separate.

## Your first change

1. Predict whether the integer 0 is valid under the current rules. Is "0" equivalent? Is a type check enough to sell five-a-side bookings?
2. Edit first_test.py. Replace the skipped test with your own assertion. Add the second test. Run it with the command below. "Skipped" is unfinished.
3. Show a prediction, the test output and your explanation in your own words. The strongest evidence is being able to change the case without help.

    python3 first_test.py -v

## What the program knows

- The expected event name comes from the spec. Names and fields are case-sensitive. A mismatch stops property comparison.
- It checks only the top-level event_properties object. With no event_properties, required keys are absent. User-level values cannot fill them. Extra envelope fields are ignored.
- Local rules support string, integer, number, boolean, object and array. An integer counts as a number. Under this exercise's strict policy, 5.0 is a number, not an integer. Null differs from missing. A present optional field must match its type. An empty string still has string type.
- PASS means the supplied structure matches. REVIEW means only unexpected fields were found. FAIL means a required field is missing, the name differs or a supplied field has the wrong type. A failure takes priority over an extra field. Malformed input is a separate input error.
- These are teaching rules, not universal Amplitude requirements. There are no range checks, nested validation, duplicate event detection or automatic exceptions yet. No payload can prove when an event fired, how many times it fired, consent status, receipt by a destination or the cause of a defect by itself.
- The CLI accepts one file per input, up to 1,000,000 characters each. It reads ordinary UTF-8 JSON. Duplicate object keys and non-finite numbers are rejected. Use only trusted synthetic files. Field names can appear in the output. This is not a redaction tool.

## Files and next steps

- validator.py contains the teaching code. Trace check() first. studio.py handles input and printing. Switch to structured output with python3 studio.py --json or select an input with --spec and --event.
- test_validator.py checks the starter. first_test.py is yours. Keep the original fixtures intact. Work on copies.
- practice/cases.json has 15 cases in five groups. Predict the results before opening practice/answer_key.json. Run python3 grade.py to score your current checker against that key. It grades code, not your manual answers. A fixed test set cannot establish production accuracy.
- Build-Plan.md is the 30-day guide and ChatGPT Project source. Evidence.md is a small log and benchmark template. The optional calendar uses India time and adds no online meetings. Import once if the proposed slot works.
- There is no live integration, PowerPoint support, server or AI call in this starter. The exercises add features in stages. The starter is provided scaffolding. Describe the parts you implemented yourself accurately in an interview.

## If setup gets in the way

Use the inline case in Build-Plan.md inside ChatGPT. Finish the manual analysis and write your first proposed test there. Next time, share the exact error text after removing local names and paths. Do not spend an evening switching editors or installing several frameworks.
