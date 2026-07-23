# Weekly Linux Exercises

Each week ends with an exercise that proves hands-on skill. The minimum pass is score **3**: I can complete the exercise independently and explain the basics. A score **4** requires diagnosis, reproduction in a fresh environment, and a clear explanation another engineer could follow.

## Stage 1 — Linux Foundations

### Week 1 — Linux mental model and essential commands

Build a tiny service workspace from memory, capture command evidence, and diagnose a deliberately renamed config file.

Evidence:

- kernel/user-space diagram,
- `pwd`, `whoami`, `id`, `uname`, `ls`, `find`, and `man` output,
- recreated filesystem tree,
- missing-config break/fix note.

Detailed assessment: `../../assessments/weekly/0001-linux-foundations.md`.

### Week 2 — Filesystem hierarchy

Create a filesystem map explaining these paths: `/`, `/etc`, `/var`, `/usr`, `/home`, `/tmp`, `/proc`, `/sys`, `/dev`, `/run`.

End-of-week exercise:

1. For each directory, write what belongs there and what should not belong there.
2. Use commands to inspect at least five of them.
3. Create a “misplaced file” scenario and explain where the file should live instead.
4. Build a one-page mentor explanation: “How I navigate a Linux filesystem without guessing.”

Pass evidence:

- `filesystem-map.md`,
- command outputs for inspected directories,
- corrected misplaced-file explanation.

### Week 3 — Links, search, and archives

End-of-week exercise:

1. Create a directory with three files.
2. Create one hard link and one symlink.
3. Modify the original file and observe link behavior.
4. Delete the original file and explain which link survives and why.
5. Use `find` and `xargs` to locate matching files.
6. Archive and extract the directory.

Pass evidence:

- inode comparison output,
- broken symlink diagnosis,
- archive creation/extraction transcript,
- explanation of hard link vs symlink.

### Week 4 — Text processing and logs

End-of-week exercise:

Given a synthetic access log, produce:

1. count by status code,
2. top five IP addresses,
3. top five endpoints,
4. error-only log,
5. one `awk` or `sed` transformation.

Pass evidence:

- command pipeline file,
- output files,
- short explanation of each command choice.

### Week 5 — Bash, pipes, redirection, and exit codes

End-of-week exercise:

Write `health-check.sh` that checks whether required files exist, reports status in structured text, writes errors to stderr, and exits `0` for healthy and non-zero for unhealthy.

Pass evidence:

- script,
- healthy run output,
- broken run output,
- captured stdout/stderr separately,
- explanation of exit codes.

### Week 6 — Users, groups, sudo, permissions, umask

End-of-week exercise:

Create a shared directory where one group can read/write, other users cannot write, and new files inherit expected permissions.

Break/fix:

- remove group write permission,
- attempt a write as the wrong user,
- diagnose with `id`, `ls -l`, `stat`, and group membership,
- restore the correct permission.

Pass evidence:

- permission table,
- failed write transcript,
- fix transcript,
- explanation of owner/group/other bits.

### Week 7 — Storage, mounts, and `fstab`

End-of-week exercise:

Use a loopback file or disposable disk to create a filesystem, mount it, write data, unmount it, and remount it.

Break/fix:

- create a bad mount entry,
- observe the failure safely,
- diagnose using mount output and logs,
- fix the entry.

Pass evidence:

- device/filesystem/mount diagram,
- mount commands,
- `df`, `lsblk`, or equivalent evidence,
- broken-entry recovery note.

### Week 8 — SSH and remote copy

End-of-week exercise:

Set up key-based SSH access in a safe environment, copy files using `scp` and `rsync`, and diagnose permission problems.

Break/fix:

- set private key permissions incorrectly,
- observe SSH refusal,
- fix permissions,
- explain why the fix matters.

Pass evidence:

- SSH config notes,
- key permission transcript,
- successful remote command,
- `scp`/`rsync` comparison.

### Week 9 — Package management

End-of-week exercise:

Install a small package, inspect which files it installed, identify dependencies, remove it, and reinstall it.

Break/fix:

- attempt to install an unavailable package name,
- diagnose repository/package-name issue,
- find the correct package.

Pass evidence:

- package lifecycle transcript,
- dependency notes,
- repository explanation.

### Week 10 — Processes and signals

End-of-week exercise:

Start multiple processes: one CPU-heavy, one sleeping, one background job. Inspect with `ps`, `top` or `htop`, jobs, and process IDs. Send signals and document behavior.

Pass evidence:

- process table snapshots,
- signal transcript,
- explanation of foreground/background/jobs/PID.

### Week 11 — systemd basics

End-of-week exercise:

Run a tiny service under systemd, inspect status, stop/start/restart it, and view logs.

Break/fix:

- point the unit at a wrong path,
- observe failure,
- diagnose with `systemctl status` and `journalctl`,
- fix the unit.

Pass evidence:

- unit file,
- status output,
- logs,
- failure diagnosis note.

### Week 12 — Linux networking basics

End-of-week exercise:

Identify interfaces, addresses, routes, listening ports, and DNS resolver behavior.

Break/fix:

- simulate wrong hostname or resolver issue,
- diagnose using `ip`, `ss`, `ping`, and DNS tools available in the environment.

Pass evidence:

- network map,
- command outputs,
- failure diagnosis note.

## Stage 2 — Linux Internals

### Week 14 — Boot process

Create an annotated boot timeline from firmware/bootloader to kernel to initramfs to systemd to login. Use `dmesg` and `journalctl -b` evidence.

### Week 15 — systemd deep dive

Create a service and timer with explicit dependencies. Break the dependency or executable path and diagnose the failure.

### Week 16 — Logs, journald, rotation, and time

Query logs by boot, unit, priority, and time range. Configure rotation for a test log. Explain how wrong system time affects troubleshooting.

### Week 17 — Processes, resources, load

Create CPU-heavy, memory-heavy, and blocked/sleeping workloads. Explain process state and load average using command evidence.

### Week 18 — Diagnostic tools

Use `lsof`, `strace`, `vmstat`, `pidstat`, and I/O tools to profile a workload. Explain what each tool proves and what it cannot prove.

### Week 19 — Cgroups and namespaces intro

Limit a process using cgroups and isolate a process using namespaces. Explain the difference between resource control and isolation.

### Week 20 — Interfaces, IP addressing, CIDR

Create two namespaces connected by veth. Assign IP addresses manually. Prove connectivity and explain the subnet math.

### Week 21 — Routing, forwarding, bridges

Build a bridge between namespaces and turn one namespace into a router. Break a route and diagnose the missing path.

### Week 22 — TCP, UDP, sockets, ports

Generate TCP and UDP traffic. Observe with `ss`, `lsof`, and `tcpdump`. Explain socket, port, listener, and connection.

### Week 23 — SSH deep dive

Trace an SSH connection at process/socket/network level. Capture relevant packets and explain what can and cannot be seen.

## Stage 3 — Linux Networking and Containers-as-Linux

### Week 25 — DNS

Trace DNS resolution and cache behavior. Break resolver configuration, prove the failure, and restore it.

### Week 26 — HTTP, reverse proxy, TLS

Run a local service behind Nginx, add local TLS, inspect request/response flow, and diagnose one TLS or proxy misconfiguration.

### Week 27 — NAT and firewalling

Configure NAT/forwarding between namespaces. Add allow/deny rules. Prove behavior with command output and packet capture.

### Week 28 — Network troubleshooting capstone

Diagnose a scenario with multiple possible layers: DNS, route, firewall, closed port, TLS, and application error. Use evidence before changing anything.

### Week 29 — Containers as Linux processes

Use `unshare` or equivalent tools to create basic isolation. Explain PID, mount, network, and user namespaces at a beginner operational level.

### Week 30 — Images and layers

Build an image, inspect layers, compare tag vs digest, and explain what makes a build reproducible or not.

### Week 31 — Container networking

Reproduce Docker-style bridge networking manually with namespaces, veth pairs, bridge, DNS behavior, and NAT/port publishing.

### Week 32 — Container filesystems and persistence

Demonstrate bind mounts and volumes. Back up and restore application data without relying on the running container.

### Week 33 — Compose and multi-service systems

Run a multi-service app with separate networks and health checks. Break a dependency and diagnose startup order vs health readiness.

### Week 34 — Container hardening

Run as non-root, drop capabilities, use read-only filesystem where possible, handle secrets safely, and document the threat model.
