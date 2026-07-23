# Week 1 — Linux Foundations and First Mastery Gate

Week 1 goal: build the first durable Linux mental model and the first command-line reflexes.

By the end of this week, I should be able to do four things without notes:

1. Explain the difference between **kernel space**, **user space**, **processes**, and the **filesystem**.
2. Use essential commands to inspect where I am, what files exist, who I am, and how to get help.
3. Create a small filesystem workspace with directories, files, command output captures, and a short README.
4. Complete a closed-book assessment where I build, break, diagnose, document, and review a tiny Linux workspace.

## Required environments

Set up two practice environments:

- local Ubuntu VM or WSL Ubuntu — persistent practice environment,
- iximiuz Linux playground/sandbox — disposable verification environment.

If iximiuz lab names differ, use the closest disposable Linux shell or Ubuntu playground. Do not use Docker or Kubernetes playgrounds yet.

## Daily plan

### Day 1 — Orientation and Linux mental model

Timebox: 90 minutes.

Source material:

- Linux Fundamentals, 3rd Edition:
  - `Linux Fundamentals: Introduction`
  - `Module 1: Essentials`
  - `Lesson 1: Installing Linux`
  - `1.1 Understanding the Linux Operating System`
  - `1.5 Ubuntu`
  - `1.7 Linux in Cloud`
- How Linux Works, Chapter 1: big picture.

Do this:

1. Watch/read the source material above.
2. Close the source material.
3. Draw this stack from memory:

   ```text
   user programs
   shell / terminal
   system calls
   kernel
   hardware
   ```

4. Write a five-sentence answer to: “Linux is not just the terminal because…”
5. Create `learning-records/0001-what-is-linux.md` using `../../templates/learning-record.md`.

Mastery check:

- I can explain what the kernel does in under 60 seconds.
- I can name three things that run in user space.

### Day 2 — Login, identity, location, and help

Timebox: 2 hours.

Source material:

- Linux Fundamentals, Lesson 2:
  - `2.1 Logging in to Linux`
  - `2.2 Using sudo`
  - `2.3 Command Line Essentials`
  - `2.4 Seven Essential Linux Command Line Tools`
  - `2.5 Getting Help with man`
  - `2.6 Finding Which man Page to Use`

Create this exact workspace in Linux:

```bash
mkdir -p ~/learning-linux/week-001/{notes,evidence,sandbox}
cd ~/learning-linux/week-001
pwd > evidence/01-pwd.txt
whoami > evidence/02-whoami.txt
id > evidence/03-id.txt
uname -a > evidence/04-uname.txt
date -Iseconds > evidence/05-date.txt
ls -la > evidence/06-ls-initial.txt
man pwd > evidence/07-man-pwd.txt
```

Create `notes/day-2-summary.md` with answers to:

1. What command tells you your current directory?
2. What command tells you the current user?
3. What command tells you user and group IDs?
4. What command gives help for a command?
5. What is the difference between `pwd` and `ls`?

Practice tier:

- Run `man ls`.
- Find the option that shows hidden files.
- Run the command using that option.
- Save the output to `evidence/08-ls-hidden.txt`.

Challenge tier:

- From outside `~/learning-linux/week-001`, list the contents of `evidence/` without using `cd`.
- Save the command you used in `notes/day-2-challenge.md`.

Mastery check:

- I can explain `pwd`, `whoami`, `id`, `uname`, `ls`, and `man` without notes.
- My `evidence/` directory has eight files.

### Day 3 — Files, directories, output, and command evidence

Timebox: 2 hours.

In `~/learning-linux/week-001/sandbox`, create this exact tree:

```text
sandbox/
  app/
    README.md
    logs/
      app.log
    config/
      app.conf
  scripts/
    health-check.sh
```

Commands I must use at least once:

- `mkdir`
- `touch`
- `printf` or a text editor
- `ls`
- `find`
- `tree` if installed, otherwise `find`
- output redirection using `>`

Required file contents:

`app/README.md`:

```text
# Week 1 Sample App

This is not a real app. It exists so I can practise Linux filesystem navigation.
```

`app/config/app.conf`:

```text
PORT=8080
ENV=week1
```

`app/logs/app.log`:

```text
INFO app started
WARN missing optional feature flag
ERROR fake failure for practice
```

`scripts/health-check.sh`:

```bash
#!/usr/bin/env bash
printf 'ok\n'
```

Evidence to produce:

```bash
find ~/learning-linux/week-001/sandbox -maxdepth 4 -print > ~/learning-linux/week-001/evidence/09-tree.txt
ls -la ~/learning-linux/week-001/sandbox/app > ~/learning-linux/week-001/evidence/10-app-listing.txt
```

Practice tier:

- Find every file under `sandbox/` whose name ends in `.conf`.
- Save the command and output to `evidence/11-find-conf.txt`.

Challenge tier:

- Without changing directory, print only the contents of `app.log`.
- Save the command and output to `evidence/12-app-log.txt`.

Mastery check:

- I can recreate the tree from memory in a fresh directory.
- I can explain directory vs file vs path.

### Day 4 — iximiuz reproduction and deliberate break/fix

Timebox: 2–3 hours.

Use iximiuz only as a disposable Linux shell. The task is not to click around. The task is to reproduce the same operations in a clean environment.

In iximiuz:

1. Create `~/week-001-iximiuz`.
2. Recreate the Day 3 filesystem tree from memory.
3. Run:

   ```bash
   pwd
   whoami
   id
   uname -a
   find ~/week-001-iximiuz -maxdepth 4 -print
   ```

4. Copy the outputs into local file `~/learning-linux/week-001/evidence/13-iximiuz-reproduction.txt`.

Break/fix drill:

1. Rename `app/config/app.conf` to `app/config/app.conf.broken`.
2. Try to display `app/config/app.conf` and observe the error.
3. Diagnose using `ls` and `find`.
4. Restore the filename.
5. Save the full story to `notes/day-4-break-fix.md` with:
   - what I broke,
   - what error appeared,
   - which command proved the cause,
   - how I fixed it.

Mastery check:

- I can reproduce the filesystem tree in both local Linux and iximiuz.
- I can diagnose a missing file using evidence, not guessing.

### Day 5 — Rest plus light review

Do not add new Linux material.

Required:

- Review notes once.
- Write three questions I still have in `learning-records/0002-week-1-open-questions.md`.
- Convert missed facts into flashcards or a review checklist.

Optional:

- Watch no more than 20 minutes of Linux Fundamentals review clips.

### Day 6 — Integration practice

Timebox: 2 hours.

Closed-book first. Do not look at notes until after attempt 1.

In a fresh directory `~/learning-linux/week-001/retrieval-drill`, do this from memory:

1. Create `alpha/beta/gamma` nested directories.
2. Create files `one.txt`, `two.log`, `three.conf` in different directories.
3. Save current directory to `pwd.txt`.
4. Save username to `user.txt`.
5. Save recursive file listing to `files.txt`.
6. Find only `.conf` files and save result to `conf-files.txt`.
7. Use `man` to find one option for `ls` I did not know before; record it in `new-ls-option.txt`.

Then compare against notes and write `notes/day-6-retrieval.md`:

- what I remembered correctly,
- what I had to look up,
- what should become review cards.

Mastery check:

- I complete the retrieval drill with no more than two lookups.

### Day 7 — Weekly assessment and closeout

Complete the formal assessment:

- `../../assessments/weekly/0001-linux-foundations.md`

Then:

1. Add review cards/checklist items for anything missed.
2. Write `learning-records/0003-week-1-retrospective.md`.
3. Decide whether Week 2 proceeds normally or needs remediation.

## Week 1 completion checklist

- [ ] Local Linux environment works.
- [ ] iximiuz Linux shell works.
- [ ] `~/learning-linux/week-001/evidence/` contains files `01` through `13`.
- [ ] `notes/day-2-summary.md`, `notes/day-4-break-fix.md`, and `notes/day-6-retrieval.md` exist.
- [ ] At least three learning records were written.
- [ ] Weekly assessment completed with score **3 or higher**.

## If I fall behind

Priority order:

1. Local Linux workspace and evidence files.
2. Week 1 assessment.
3. iximiuz reproduction.
4. Review cards/checklist.

Do not skip the assessment. If the week goes badly, the assessment becomes the diagnostic tool for what Week 2 must repair.
