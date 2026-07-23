# Review Cards

This repo can use Anki or a plain review checklist. The rule is the same either way: every missed concept becomes a small recall item.

## Rebuilding the Week 1 deck

```bash
python scripts/gen_anki.py anki/0001-linux-what-is-it.txt \
  --deck "learning-linux::01-linux-fundamentals"
```

## Card rules

- One fact per card.
- Answerable in under 10 seconds.
- Commands should use cloze-style blanks where useful.
- Troubleshooting cards should map symptom to evidence, not just symptom to fix.

## Good examples

```text
{{c1::pwd}} prints the current working directory.
What command shows the current user? whoami.
Symptom: `cat app.conf` says no such file. What evidence should I collect first? `ls -la` and/or `find` for the expected path.
```

## Bad examples

```text
Explain Linux.
Know permissions.
Study systemd.
```

Those are too broad to review effectively.
