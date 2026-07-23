# Project — Linux Baseline

This is the Stage 1 project. The goal is to manually set up and document a basic Ubuntu host in a reproducible way.

## Deliverable structure

```text
projects/linux-baseline/
  README.md
  users-and-groups.md
  filesystem-map.md
  scripts/
    bootstrap.sh
    backup.sh
    health-check.sh
  systemd/
  runbooks/
    disk-full.md
    ssh-failure.md
    permission-denied.md
```

## Required capabilities

By the end of Stage 1, I should be able to:

1. Explain the filesystem layout of the host.
2. Create users, groups, and least-privilege permissions.
3. Install and inspect packages.
4. Manage files, archives, and text-processing pipelines.
5. Configure SSH access safely.
6. Create simple Bash scripts with correct exit codes.
7. Run and inspect a simple systemd service.
8. Diagnose basic failures using evidence.

## Required runbooks

Each runbook must include:

- symptom,
- likely causes,
- commands to inspect,
- safe fix,
- how to verify recovery,
- what not to do.

Minimum runbooks:

- `disk-full.md`
- `ssh-failure.md`
- `permission-denied.md`

## Mentor review checklist

The mentor can review this project by asking:

1. Can I rebuild the host setup by following the docs?
2. Are the scripts safe and readable?
3. Do the runbooks start with diagnosis instead of random fixes?
4. Can I explain why each permission exists?
5. Can I recover from the listed failures in a fresh environment?
