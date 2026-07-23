# Linux Syllabus

This is the Linux-only syllabus extracted from the larger infrastructure engineering plan. Non-Linux tracks such as DSA, Go, cloud certification, Terraform, Kubernetes, and SRE have been removed unless they depend directly on Linux fundamentals.

## Programme shape

The Linux path is split into three stages:

1. **Stage 1 — Linux Foundations, Weeks 1–12**  
   Shell basics, filesystem, text tools, Bash, users, permissions, storage, SSH, packages, processes, systemd, and basic networking.

2. **Stage 2 — Linux Internals, Weeks 14–23**  
   Boot process, systemd deep dive, logs/time, processes/resources, diagnostic tools, cgroups, namespaces, routing, sockets, and SSH internals.

3. **Stage 3 — Linux Networking and Containers-as-Linux, Weeks 25–34**  
   DNS, HTTP/TLS, NAT/firewalls, troubleshooting, namespaces/cgroups/capabilities, image layers, container networking, volumes, Compose, and hardening.

The skipped week numbers are buffer/checkpoint weeks from the original plan. In this standalone repo, they are used for remediation and mentor review.

## Learning cycle for every topic

1. **Learn** — watch/read a small amount of source material.
2. **Retrieve** — close the source and write what I remember.
3. **Perform** — complete a hands-on exercise without copying.
4. **Break** — introduce one deliberate failure.
5. **Diagnose** — prove the cause using commands and evidence.
6. **Explain** — write a short explanation for another engineer.
7. **Review** — turn misses into flashcards or follow-up drills.

## Stage 1 — Linux Foundations

Primary resource: **Linux Fundamentals, 3rd Edition**.  
Conceptual resource: **How Linux Works, 3rd Edition**, Chapters 1–4.  
Practice environment: local Ubuntu VM/WSL and iximiuz Linux playground.

| Week | Topic | Main source | End-of-week evidence |
|---|---|---|---|
| 1 | Linux mental model, shell orientation, essential commands | Linux Fundamentals Module 1 + HLW Ch 1 | Draw kernel/user-space boundary. Build a tiny filesystem workspace. Capture `pwd`, `whoami`, `id`, `uname`, `ls`, `find`, and `man` evidence. |
| 2 | Filesystem hierarchy and basic file management | Linux Fundamentals Lessons 2–3 + HLW Ch 2 | Explain `/etc`, `/var`, `/usr`, `/proc`, `/sys`, `/dev`, `/tmp`. Build a filesystem map and navigate without getting lost. |
| 3 | Paths, hard links, symlinks, `find`, `xargs`, archives | Linux Fundamentals Lessons 4–5 | Create hard links and symlinks. Break a symlink. Explain inode behavior. Build a duplicate-file finder exercise. |
| 4 | Text processing: `grep`, regex, `cut`, `sort`, `tr`, `awk`, `sed` | Linux Fundamentals Lessons 6–7 | Parse synthetic logs: count status codes, endpoints, IPs, and errors. Save reproducible command pipeline. |
| 5 | Bash scripting, pipes, redirection, exit codes | Linux Fundamentals Lessons 8–9 | Write a health-check script with structured output and correct exit codes. Capture stdout/stderr separately. |
| 6 | Users, groups, `sudo`, permissions, `umask` | Linux Fundamentals Lessons 10–11 | Create least-privilege shared directory. Diagnose permission denied using ownership, mode bits, and groups. |
| 7 | Storage: devices, partitions, filesystems, mounts, `fstab` | Linux Fundamentals Lessons 12–13 + HLW Ch 3–4 | Attach or simulate a disk, partition/format/mount it, document mount state, and recover from a broken `fstab` entry. |
| 8 | SSH, keys, remote access, `scp`, `rsync` | Linux Fundamentals Lessons 14–15 | Set up SSH key auth. Diagnose wrong key permissions, wrong user, and copy failures. |
| 9 | Package management and repositories | Linux Fundamentals package-management section | Install, inspect, remove, and reinstall packages. Explain repository, package, dependency, and local package database. |
| 10 | Process management: `ps`, `top`, jobs, signals, priorities | Linux Fundamentals process section | Start CPU-heavy and sleeping processes. Inspect them. Send signals. Use background jobs. Explain process state. |
| 11 | systemd basics: units, services, logs | Linux Fundamentals systemd section | Run a simple service under systemd. Add restart policy. Inspect status and logs with `systemctl` and `journalctl`. |
| 12 | Networking basics: `ip`, `ss`, `ping`, DNS | Linux Fundamentals networking section | Identify interfaces, IPs, routes, listening ports, and DNS behavior. Diagnose a basic connectivity failure. |

### Stage 1 checkpoint

At the end of Week 12, I should be able to set up and document a basic Ubuntu host manually. The project is described in `projects/linux-baseline/README.md`.

## Stage 2 — Linux Internals

Primary resource: **How Linux Works, 3rd Edition**, Chapters 5–10.  
Companion: **Linux Under the Hood, 2nd Edition** matching sections.

| Week | Topic | Main source | End-of-week evidence |
|---|---|---|---|
| 14 | Boot process: firmware, bootloader, kernel, initramfs | HLW Ch 5 | Annotated boot timeline using `dmesg` and `journalctl -b`. Explain what happens before user space. |
| 15 | systemd deep dive: units, targets, dependencies, timers | HLW Ch 6 | Create service + timer. Show dependencies. Demonstrate restart limits and failure logs. |
| 16 | Logging, journald, log rotation, NTP, time | HLW Ch 7 | Configure log rotation. Query logs by boot, unit, time range, and priority. Explain why time sync matters. |
| 17 | Processes, threads, signals, priorities, load average | HLW Ch 8 | Diagnose CPU-heavy, memory-heavy, sleeping, and orphaned process scenarios. |
| 18 | Diagnostic tools: `lsof`, `strace`, `vmstat`, `pidstat`, I/O monitoring | HLW Ch 8 continued | Profile a workload with multiple tools and explain what each tool proves. |
| 19 | Cgroups, resource control, namespaces introduction | Linux internals companion sections | Put workloads under CPU/memory limits. Observe behavior. Explain cgroup vs namespace. |
| 20 | Interfaces, IP addressing, CIDR, subnets | HLW Ch 9 | Create two network namespaces, connect them with veth, assign IPs, and calculate subnets manually. |
| 21 | Routing, gateways, forwarding, bridges | HLW Ch 9 continued | Build a Linux bridge between namespaces. Turn a namespace into a router. |
| 22 | TCP, UDP, sockets, ports, `ss`, `tcpdump` | HLW Ch 10 | Create simple TCP/UDP traffic. Observe connections with `ss`, `lsof`, and `tcpdump`. |
| 23 | SSH deep dive, sockets, packet capture | HLW Ch 10 continued | Operate SSH, inspect sockets, capture packets, and explain the flow. |

## Stage 3 — Linux Networking and Containers-as-Linux

This stage treats containers as Linux features: namespaces, cgroups, capabilities, filesystems, networking, processes, and security boundaries.

| Week | Topic | End-of-week evidence |
|---|---|---|
| 25 | DNS: hierarchy, records, caching, resolver config | Trace DNS resolution from root to authoritative. Break resolver config and recover. |
| 26 | HTTP, reverse proxies, TLS basics | Put a local service behind Nginx. Create local TLS. Inspect request/response and handshake. |
| 27 | NAT, firewalls, `iptables`/`nftables`, connection tracking | Configure forwarding/NAT between namespaces. Add allow/deny rules. Prove behavior with packets. |
| 28 | Network troubleshooting capstone | Diagnose a multi-failure scenario: DNS, route, firewall, closed port, TLS, and app layer. |
| 29 | Containers as Linux processes: namespaces, cgroups, capabilities | Use `unshare` to create basic isolation. Explain what is isolated and what is not. |
| 30 | Images, layers, registries, tags vs digests | Build an image, inspect layers, explain digest vs tag, and document reproducibility risk. |
| 31 | Container networking: bridge, veth, DNS, NAT, port publishing | Reproduce Docker-style networking manually with namespaces, bridge, veth, and NAT. |
| 32 | Container filesystems, volumes, bind mounts, persistence | Demonstrate bind mounts and named volumes. Back up and restore data safely. |
| 33 | Compose: multi-service apps, health checks, networks | Run a multi-service system with dependency health checks and isolated networks. |
| 34 | Container hardening: non-root, read-only FS, capabilities, secrets | Harden a container and document the threat model. Prove what changed. |

## Mastery targets

For each topic, the target score is:

- **3** for normal progression: perform independently and explain the basics.
- **4** for troubleshooting-heavy topics: perform, diagnose, teach, and apply under unfamiliar conditions.

Linux, networking, and container troubleshooting should reach score **4** before being treated as strong.
