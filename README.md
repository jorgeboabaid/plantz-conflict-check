# Store text conflict check

[![Tests](https://github.com/jorgeboabaid/plantz-conflict-check/actions/workflows/test.yml/badge.svg)](https://github.com/jorgeboabaid/plantz-conflict-check/actions/workflows/test.yml)

A small test set for one problem: two texts in an online store that contradict each other. A page says the minimum order is 8, its search description says 7.

I run [Plantz](https://plantz.pt), a frozen plant-based food company in Portugal, and our store is in Portuguese, English and Spanish. I want to know how well a language model spots these conflicts before I let one near our store checks.

There are 36 cases in the three languages, 18 with a conflict and 18 without. They cover order minimums, delivery days and free shipping thresholds. All of them are made up, about a stationery shop, with no company or customer data.

## Run it

You need Python 3 and nothing else.

```bash
python3 conflict_check.py baseline
python3 -m unittest
```

To score a model, give it `cases.json`, ask for one `true` (conflict) or `false` per case id, save the reply as JSON and run:

```bash
python3 conflict_check.py score answers.json
```

## Results so far

| Method | Conflicts caught | Missed | False alarms |
|---|---|---|---|
| Compare the numbers in both texts | 6 of 18 | 12 | 0 |
| Grok, free web app in Fast mode, 23 December 2026 | 18 of 18 | 0 | 0 |

Comparing numbers finds a wrong quantity. It misses every wrong delivery day and every wrong shipping rule, because the numbers match or there are none.

Grok got all 36 right. I ran it in private chats and asked it not to search the web. The example in my first prompt gave away the answers to two cases, so I changed the example and ran it again. Both runs gave the same 36 answers. The second [prompt](results/prompt.txt) and its [full answer](results/grok-fast-2026-12-23.json) are in this repository. The app does not say which model version Fast uses.

A full score also means these cases are too easy to show where Grok fails. There are only three patterns, repeated in each language with two sets of values. The next set needs longer texts with more than one rule in them.

## Limits

36 short cases can show that a model fails. They cannot show that it is safe to use on a live store. The answers are in the code, so a model that can read this repository could look them up.

I built this with AI coding assistants.
