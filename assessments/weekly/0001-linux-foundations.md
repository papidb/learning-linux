# Weekly Assessment 0001 — Linux Foundations

Related plan: `../../weeks/001/README.md`  
Timebox: **90–120 minutes**  
Allowed references: **None for Parts 1–4. Notes allowed only for Part 5 reflection.**

## Passing standard

I pass Week 1 with a score of **3 or higher**.

| Score | Meaning | Advance? |
|---|---|---|
| 0 | Did not attempt or cannot operate the shell. | No |
| 1 | Recognizes terms but cannot perform tasks without step-by-step help. | No |
| 2 | Can perform with notes but not independently. | No |
| 3 | Can perform independently and explain the basics. | Yes |
| 4 | Can perform, diagnose a breakage, explain clearly, and reproduce in a fresh environment. | Yes |

Do not advance to Week 2 Linux material if the score is below 3. Repeat missed sections and reassess.

## Output location

Create this directory before starting:

```bash
mkdir -p ~/learning-linux/week-001/assessment/{evidence,notes,workspace}
cd ~/learning-linux/week-001/assessment
```

All evidence must live under `~/learning-linux/week-001/assessment/`.

## Part 1 — Closed-book concept recall, 15 minutes

Create `notes/01-concept-recall.md`.

Without looking at notes, answer these in my own words:

1. What is the Linux kernel?
2. What is user space?
3. What is kernel space?
4. What is a process?
5. Why is the terminal not the same thing as Linux?
6. What is the filesystem?
7. What command tells me my current directory?
8. What command tells me the current user?
9. What command tells me user and group IDs?
10. What command opens the manual page for another command?

Minimum pass:

- At least 8 of 10 answers are correct enough to be useful.
- Kernel/user-space/process/filesystem are not confused with each other.

Score 4 evidence:

- Answers include one concrete example for each concept, such as `bash`, `ls`, `open()`, `/tmp`, or `id`.

## Part 2 — Build a filesystem workspace from memory, 25 minutes

Inside `workspace/`, create this exact structure:

```text
workspace/
  service/
    README.md
    config/
      service.conf
    logs/
      service.log
  ops/
    runbook.md
    commands.txt
```

Required contents:

`service/README.md`:

```text
# Assessment Service

This directory is used for Week 1 Linux filesystem practice.
```

`service/config/service.conf`:

```text
PORT=8080
ENV=assessment
```

`service/logs/service.log`:

```text
INFO service started
WARN config loaded from local file
ERROR simulated failure
```

`ops/runbook.md`:

```text
# Runbook

If the service config is missing, inspect service/config/ and restore service.conf.
```

`ops/commands.txt` must contain the commands used to inspect the workspace.

Evidence commands:

```bash
pwd > evidence/01-pwd.txt
whoami > evidence/02-whoami.txt
id > evidence/03-id.txt
uname -a > evidence/04-uname.txt
find workspace -maxdepth 4 -print > evidence/05-tree.txt
ls -la workspace/service > evidence/06-service-listing.txt
```

Minimum pass:

- Directory tree matches exactly.
- Required files exist with the required content.
- Evidence files `01` through `06` exist.

Score 4 evidence:

- I complete this without looking at the Week 1 plan.
- `ops/commands.txt` is accurate enough that another person could reproduce the inspection.

## Part 3 — Essential command drill, 20 minutes

Run each task and save evidence.

1. Find every `.conf` file under `workspace/` and save output:

   ```bash
   find workspace -name '*.conf' -print > evidence/07-conf-files.txt
   ```

2. Display only the service log and save output:

   ```bash
   cat workspace/service/logs/service.log > evidence/08-service-log.txt
   ```

3. Use `man ls` to find the option that shows hidden files. Record the option and one-sentence meaning in `notes/02-man-ls.md`.

4. From the assessment directory, list `workspace/service/config/` without using `cd`, saving output:

   ```bash
   ls -la workspace/service/config > evidence/09-config-listing.txt
   ```

5. Save a files-only listing using `find`, then write one sentence explaining why `find` is useful even if `ls` exists:

   ```bash
   find workspace -type f -print > evidence/10-files-only.txt
   ```

Minimum pass:

- Evidence files `07` through `10` exist.
- `notes/02-man-ls.md` correctly identifies `-a` or `--all`.
- I can explain `pwd`, `ls`, `find`, `cat`, and `man`.

Score 4 evidence:

- I can explain when to use `find` instead of `ls`.
- I can run all five tasks without changing directory.

## Part 4 — Break/fix diagnosis, 25 minutes

Deliberately break the workspace:

```bash
mv workspace/service/config/service.conf workspace/service/config/service.conf.broken
cat workspace/service/config/service.conf
```

I should get an error because the file is missing.

Now diagnose and fix it:

```bash
ls -la workspace/service/config > evidence/11-broken-config-listing.txt
find workspace/service/config -maxdepth 1 -type f -print > evidence/12-config-find.txt
mv workspace/service/config/service.conf.broken workspace/service/config/service.conf
cat workspace/service/config/service.conf > evidence/13-restored-config.txt
```

Create `notes/03-break-fix.md` with these headings:

```markdown
# Break/fix: missing service config

## What I broke

## Error observed

## Evidence used

## Fix applied

## How I would explain this to another engineer
```

Minimum pass:

- I deliberately break the config filename.
- I capture the listing that proves the renamed file exists.
- I restore the filename.
- `evidence/13-restored-config.txt` contains the original config.

Score 4 evidence:

- My explanation names the difference between “file missing” and “directory missing.”
- My explanation uses evidence from `ls` or `find`, not guessing.

## Part 5 — Review and learning record, 15 minutes

Create `notes/04-review.md` with:

1. Three things I can now do without notes.
2. Three things I still confuse.
3. The exact commands or concepts that need review cards.
4. Whether Week 2 should proceed normally or include remediation.

Suggested review cards/checklist items:

```text
{{c1::pwd}} prints the current working directory.
Which command searches for files by name? Answer: find.
What does user space contain? Shells, commands, services, and applications that run outside the kernel.
```

## Final evidence checklist

The assessment directory must contain:

```text
assessment/
  evidence/
    01-pwd.txt
    02-whoami.txt
    03-id.txt
    04-uname.txt
    05-tree.txt
    06-service-listing.txt
    07-conf-files.txt
    08-service-log.txt
    09-config-listing.txt
    10-files-only.txt
    11-broken-config-listing.txt
    12-config-find.txt
    13-restored-config.txt
  notes/
    01-concept-recall.md
    02-man-ls.md
    03-break-fix.md
    04-review.md
  workspace/
    service/
    ops/
```

## Rubric

| Area | Score 0–1 | Score 2 | Score 3 | Score 4 |
|---|---|---|---|---|
| Concepts | Confuses kernel, shell, Linux, filesystem | Defines some terms with notes | Defines core terms without notes | Explains using concrete examples and boundaries |
| Commands | Cannot complete basic shell tasks | Completes with notes | Completes independently | Completes independently and explains command choice |
| Filesystem | Cannot build tree | Builds partially | Builds exact tree | Rebuilds exact tree and documents reproducibly |
| Diagnosis | Guesses or skips | Fixes with hints | Uses evidence to fix | Explains cause/evidence/fix clearly |
| Retention | No review/cards | Minimal notes | Learning record + review cards | Cards target actual mistakes and include multiple types |

Final score is the lowest of the five area scores. This prevents a strong concept explanation from hiding weak hands-on command ability.
