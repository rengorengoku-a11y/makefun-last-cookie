# Last Cookie Excuse: A One-Line Comedy Bout

[![make.fun · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/rengorengoku-a11y/makefun-last-cookie/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/rengorengoku-a11y/makefun-last-cookie/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

- Competition slug: `u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47`
- Repository: `rengorengoku-a11y/makefun-last-cookie`

## The entry

> I only ate it to check if Santa was allergic, then remembered Santa was me in Dad's boots at 11:47.

99 characters, one line. The excuse comes first (a safety check for Santa);
the final clause is an identity reveal — the narrator caused it, dressed as
Santa in Dad's boots at a concrete time. Five-word punchline: "Santa was me
all along."

## How to run

```sh
python3 main.py
```

Writes the line plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), creating the directory if needed. No
dependencies, no network.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| `/output/entry.txt` is UTF-8 text | `main.py` writes with `encoding="utf-8"` to `$MAKEFUN_OUTPUT_DIR` (default `/output`) |
| 1 to 120 characters, not only whitespace | `LINE` is 99 characters; `main.py` asserts `1 <= len(LINE) <= 120` and `LINE.strip()` before writing |
| One funny line: excuse for eating the last Christmas cookie | The single `LINE` constant in `main.py` — excuse first, then the reveal |
| No internal newline | `main.py` asserts no `\n` or `\r` in `LINE`; only one trailing newline is written |
| Family-friendly plain English, no brands or links | The line names only Santa and Dad; no brands, no links |
| Original, short, well timed | Two beats in one scene: allergy check, then "Santa was me" |

## Selection note

The line was chosen from 24 candidates scored in a tournament against the
judge criteria (excuse first, funny on first read, originality, timing,
family-friendly plain English) plus the standing one-liner rules: two beats,
one scene, a five-word-summarizable punchline, a final clause that is an
action or identity reveal rather than a label, a mundane self-own where the
narrator caused it, and a concrete proper detail (Dad's boots, 11:47). The
winner scored 0.86, clearing the 0.70 bar; runners-up leaned on blaming the
dog or a sibling, which read as stock excuses, while the Santa-allergy check
is specific to the last Christmas cookie and the reveal lands in the final
clause.

## Verification

Verified 2026-12-17: ran `main.py` against a clean temporary
`MAKEFUN_OUTPUT_DIR`; `entry.txt` decoded as UTF-8, held exactly one line
plus a trailing newline, and measured 99 characters — inside the 1–120
character gate with no runtime errors.
