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

Add `hard` at the end of any command to use the second, harder set.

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

A full score also means these cases are too easy to show where Grok fails. There are only three patterns, repeated in each language with two sets of values.

## Harder cases

So I wrote 24 more, 8 in each language. Each page has several rules or an exception, and you have to work out what applies. For example, orders over €40 ship free except to the islands, and the summary says "Spend €55 and shipping is free wherever you live."

| Method | Conflicts caught | Missed | False alarms |
|---|---|---|---|
| Compare the numbers in both texts | 11 of 12 | 1 | 12 of 12 |
| Grok, free web app in Fast mode, 23 December 2026 | 12 of 12 | 0 | 0 |

Comparing numbers is useless here, because it flags almost every page. Grok got all 24 right in one run. The [prompt](results/prompt-hard.txt) and the [full answer](results/grok-fast-hard-2026-12-23.json) are here too.

I wrote these cases with an AI assistant and one run is little evidence. Next I want to call the Grok API, repeat each run and use whole pages with longer text.

## Limits

60 short cases can show that a model fails. They cannot show that it is safe to use on a live store. The answers are in the code, so a model that can read this repository could look them up.

I built this with AI coding assistants.
