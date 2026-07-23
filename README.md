# Learning Linux

This repository is a Linux-only extract from a broader infrastructure engineering curriculum. It exists so a mentor can see exactly what I am learning, what I am expected to practise, and what evidence proves I can actually do the work.

The goal is not to passively watch Linux videos. The goal is to build operational Linux skill: explain the system, use the shell, build small environments, deliberately break them, diagnose with evidence, and document the fix.

## Current starting point

- Linux level: beginner. I know only a few basic commands such as `pwd`, `cd`, and `mkdir`.
- Cloud background: I have GCP ACE certification, but this repo focuses only on Linux.
- Preferred learning style: concrete tasks, increasing difficulty, real exercises, and weekly pass/fail assessment.

## How this repo is organized

| Path | Purpose |
|---|---|
| `SYLLABUS.md` | Linux-only roadmap: what I will learn week by week. |
| `RESOURCES.md` | The books, courses, labs, and references used for Linux. |
| `exercises/weekly/README.md` | End-of-week Linux exercises for the full roadmap. |
| `weeks/001/README.md` | Exact day-by-day plan for Week 1. |
| `assessments/weekly/0001-linux-foundations.md` | Formal Week 1 assessment with pass/fail criteria. |
| `lessons/night/0001-linux-what-is-it.html` | First HTML lesson with worked example, practice, challenge, quiz, and cards. |
| `anki/` | Week 1 review cards and Anki generation notes. |
| `scripts/gen_anki.py` | Script for rebuilding `.apkg` decks from `.txt` card sources. |
| `projects/linux-baseline/README.md` | Phase 1 Linux baseline project brief. |
| `mentor/mentor-brief.md` | How a mentor can review my progress and where help is most useful. |
| `templates/` | Learning-record and weekly-retrospective templates. |

## Learning method

Every topic uses three exercise tiers:

1. **Worked example** — I follow a demonstrated example and explain what happened.
2. **Practice** — I solve a similar task with new parameters.
3. **Challenge** — I diagnose a failure, combine concepts, or reproduce the task in a fresh environment.

I do not treat a topic as learned until I can:

- explain it without notes,
- perform the commands without copying,
- diagnose at least one deliberate failure,
- save evidence of what I did,
- write a short learning record.

## Weekly completion rule

A Linux week is complete only when these exist:

- closed-book concept recall,
- working lab evidence,
- deliberate break/fix evidence,
- short explanation or runbook,
- end-of-week assessment score of **3 or higher**.

The scoring scale is:

| Score | Meaning |
|---|---|
| 0 | Did not attempt or cannot operate the shell. |
| 1 | Recognizes words but cannot perform tasks without step-by-step help. |
| 2 | Can perform with notes. |
| 3 | Can perform independently and explain the basics. |
| 4 | Can perform, diagnose, explain, and reproduce in a fresh environment. |

If I score below 3, the next week should include remediation instead of rushing forward.
