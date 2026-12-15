# Source map - learn-self-hosting-with-phoebe

Self-Hosting: Own Your Box, by Phoebe Fu. Leader 6 + Builder 8, 45 minutes each. Hub bucket: prog (Programming & Dev Tools).
Facts read 2026-12-14 unless stated. Tiers: **V** verified at the primary source · **R** reported (secondary or
summary) · **C** constructed for teaching (the case, assumptions, example outputs). Re-verify tool docs and drive
statistics before each delivery: flags and quarterly numbers change.

## The one idea

A backup is a promise; a restore is the proof. A small box at home is worth running only if it stays up,
stays private (nothing open to the internet) and comes back after a bad day, at a cost in hours you have
priced honestly.

## The running case (C - constructed, every callout ends "Constructed.")

The household at Hollow Lane: two adults, two teenagers. One mini PC under the TV with an SSD for live data,
about 500 GB. It runs a photo library (phones upload to it), a notes app, a password manager and a media
library. One adult runs it in spare evenings. Before the course: one drive, no backup, the photo app reachable
from the internet through a port opened on the router "to make the phones work away from home". Story beats
(all C):
- L1: they list seven services they could host and keep three (photos, notes, media); passwords stay with a
  hosted password manager after the scorecard; email is never self-hosted.
- L2: a teenager deletes a shared photo folder by accident; the sync app deletes it on every device. This is
  the event that starts the backup project.
- L3: they buy a USB disk and call it a backup; it is a mirror, and the delete reaches it too.
- L4: the open router port is closed; family devices join a private mesh network instead.
- L5: three-year cost sheet against the subscriptions it replaces; their hours are the biggest line.
- L6: the runbook and a sealed envelope with recovery keys, kept with a relative.
- B6: the first timed restore takes far longer than they expected (constructed; learners record their own).

## Verified facts

| # | Fact | Tier | Source |
|---|---|---|---|
| F1 | Backblaze HDD fleet annualized failure rate (AFR) 2025: 1.36%, down from 1.55% in 2024 | V | Backblaze Drive Stats for 2025 (2026-02-12) |
| F2 | Q2 2026 quarterly AFR 1.73%, lifetime 1.41%; 354,415 drives, 1,498 failures in the quarter | V | Backblaze Drive Stats for Q2 2026 (2026-09-29) |
| F3 | Q2 2026 model range (more than 100 drives, more than 10,000 drive days): lowest 0.55% (a WDC 22 TB model), highest 9.33% (a Seagate 10 TB model); Backblaze flags above 6.95% as outliers | V | same |
| F4 | Backblaze lifetime SSD AFR 0.90% (boot drives, Q4 2018 to Q2 2023); no newer SSD report found | V (dated 2023) | Backblaze SSD Edition 2023 mid-year review |
| F5 | Age and failure: modern drives fail at a fairly even rate through most of their life, then spike late; the 2025 curve peaks at 4.25% at about 10 years. Do NOT say failure rises steadily with age | V | Backblaze, "Are hard drives getting better? Let's revisit the bathtub curve" (2025-10-15) |
| F6 | 3-2-1: keep 3 copies of any important file (1 primary, 2 backups), on 2 different media types, 1 copy offsite | V | CISA/US-CERT "Data Backup Options" (Ruggiero and Heckathorn, 2012); CISA "Back up business data" page |
| F7 | 3-2-1 is usually attributed to Peter Krogh, The DAM Book (CISA footnote cites the 2009 2nd edition). Do not state an origin year | V (attribution via CISA footnote) | same PDF |
| F8 | RPO: "the point in time to which data must be recovered after an outage" | V | NIST glossary, citing SP 800-34 Rev. 1 |
| F9 | RTO: the overall length of time a system's components can be in the recovery phase before negatively impacting the mission or business processes | R (partial read) | NIST glossary, citing SP 800-34 Rev. 1 |
| F10 | restic: init, backup, snapshots, forget (--keep-daily/--keep-weekly/--keep-monthly, --prune), check (--read-data-subset), restore (--dry-run), mount. "Losing your password means that your data is irrecoverably lost." Data encrypted with AES-256 in counter mode, authenticated with Poly1305-AES; deduplicated by content-defined chunking. Latest release v0.20.0 (2026-11-19). check does not read pack data by default: use --read-data-subset | V | restic docs (readthedocs, stable); GitHub releases |
| F11 | Tailscale Linux install: `curl -fsSL https://tailscale.com/install.sh \| sh`, then `sudo tailscale up`. MagicDNS registers names for devices. `tailscale serve` shares a local service within the tailnet only; `tailscale funnel` exposes it to the public internet (ports 443, 8443, 10000; beta) | V | Tailscale KB 1031, 1081, 1242, 1223 |
| F12 | Tailscale free Personal plan: up to 6 users, unlimited user devices, non-commercial use (older "3 users / 100 devices" figures are superseded) | V | tailscale.com/pricing |
| F13 | `tailscale cert` gets a Let's Encrypt certificate for a tailnet name; machine names then appear in the public Certificate Transparency logs; file-based certs you renew yourself | V | Tailscale KB 1153 |
| F14 | Caddy automatic HTTPS provisions and renews TLS certificates for your sites | V | caddyserver.com/docs/automatic-https |
| F15 | systemd: `Restart=on-failure` is the recommended choice for long-running services; `RestartSec` default 100ms; `journalctl -u UNIT`; timers with `OnCalendar=` and `Persistent=true` (a missed run is caught up at next start) | V | freedesktop.org systemd.service, systemd.timer, journalctl man pages |
| F16 | Debian: package `unattended-upgrades`; `sudo dpkg-reconfigure unattended-upgrades` | V | Debian wiki UnattendedUpgrades |
| F17 | Docker: `restart: unless-stopped` is like always, except a container you stopped is not restarted after a daemon restart; `docker compose up -d` runs detached | V | docs.docker.com |

## The restore-odds bench (builder session 7) - numbers computed by assets/restore-bench.js

Inputs and their tiers:
- Drive AFR per year. hdd low/typical/high 0.55% / 1.36% / 9.33% (F3, F1, F3). ssd 0.45% / 0.9% / 2.7%
  (typical F4; spread C). usb 1.1% / 2.72% / 9.33% (C: no fleet data; twice the fleet HDD rate; high = worst
  HDD model). cloud 0.01% (C: cautious stand-in).
- Household events a year (C, editable): fire, flood or theft at home 0.5%; ransomware or a bad delete 10%.
- Silent failure (C): an unchecked backup job breaks with a 2% chance each month. Average months since the
  last good test restore: never 12, yearly 6, quarterly 1.5, monthly 0.5. So the share of copies quietly
  broken is 21.53% (never), 11.42% (yearly), 2.98% (quarterly), 1.01% (monthly).
- Restore time: setup (same box 10 min, same house 20, offsite 45) plus transfer (local 120 MB/s, offsite
  25 MB/s), times a rehearsal factor (never 3, yearly 2, quarterly 1.3, monthly 1). All C.

Model: a copy is usable unless it is quietly broken or its own medium failed. A dead main drive can be
restored from any copy; fire or theft only from an offsite copy; a bad delete or ransomware only from a
versioned copy. Loss a year = 1 - product over events of (1 - chance of event x chance no eligible copy is
usable).

The ladder (typical rates, 500 GB; computed):
| Rung | Setup | Survives the year | Lost 1 year in | Back after a dead drive | Biggest risk |
|---|---|---|---|---|---|
| 1 | One drive | 88.74% | 9 | no copy | a bad delete, 10.00% |
| 2 | + USB mirror, untested, not versioned | 89.36% | 9 | 273 min | a bad delete, 10.00% |
| 3 | 3-2-1: USB versioned + cloud restic, both tested yearly | 99.77% | 436 | 182 min | a bad delete, 0.16% |
| 4 | Same, tested monthly | 99.99% | 10911 | 91 min | fire or theft, 0.01% (0.005%) |

Lessons the ladder teaches: a mirror barely moves the odds (rung 1 to 2) because the likeliest event, a bad
delete, reaches the mirror; versioning plus an offsite copy is the jump (rung 3); testing cuts restore time in
half and quietly-broken copies from 13.83% to 3.70% for the USB disk (rung 3 to 4). Low and high spreads:
rung 3 survives 99.80% (low) and 99.66% (high); rung 4 99.99% and 99.98%. Restore after a dead drive at
100 GB: 103 / 68 / 34 min (rungs 2-4); at 2 TB: 913 / 609 / 304 min.

## Per-session coverage

Leader (no shell in build-alongs):
- a1 Rent or own? 🟢 - control, privacy, exit vs hours and on-call; per-service scorecard (data value, cost
  of downtime, cost of loss, hours a month, exit); never self-host email (deliverability) - teach as a
  widely held practitioner view, not a statistic. Build-along: score your own list.
- a2 What can go wrong 🟢 - five failure families (hardware F1-F5, power, site, logical: ransomware and
  deletion, people and access); likelihood x damage grid; the household's own assumption list. Seam: attacker
  paths -> learn-cyber-security.
- a3 Backups are a promise, restores are proof 🟡 - F6, F7, F8, F9 in plain words; mirror vs backup;
  versioning; test restores. Build-along: write the household's RPO and RTO per service.
- a4 Nothing open to the internet 🟡 - why an open port is an invitation; private mesh (F11, F12); who gets
  in; serve vs funnel (F11); public only on purpose. Build-along: an access map.
- a5 The real running cost 🟠 - three-year sheet: box, disks, power (watts x hours x price: learner's own
  tariff, C example), cloud backup storage, hours x hourly value; vs subscriptions. All case numbers C.
- a6 The handover runbook 🔴 - bus factor of one; runbook sections; recovery keys (restic password F10)
  sealed and stored with someone trusted; yearly drill. Leader capstone.

Builder (Debian-family Linux; practice path: a local virtual machine or a spare laptop):
- b1 First login, locked down 🟢 - headless install, one admin user, SSH keys only (PasswordAuthentication
  no), F16, a default-deny firewall (ufw), check from a second terminal before closing the first.
- b2 Services that stay up 🟡 - unit file, F15, a timer for a nightly job; journalctl.
- b3 Containers on one box 🟡 - Compose for photos and notes (generic images, pinned versions), named or
  bind volumes in one known folder, F17. Seam: Dockerfiles -> learn-docker-containers.
- b4 Private access 🟠 - F11, F12, F13 (CT logs caveat), optional Caddy F14 inside the tailnet; close the
  router port; verify from a phone off Wi-Fi.
- b5 Backups that run themselves 🟠 - restic to USB and to an S3-compatible bucket (generic), F10, a
  systemd timer (F15), keep rules and prune, check with --read-data-subset. Password from a file readable
  only by root, stored in the password manager; never in the repo.
- b6 The restore drill 🟠 - one file (restore --dry-run then restore to a scratch folder), one service
  (stop, restore its volume, start, check), the whole box on a blank drive; write the times down.
- b7 The restore-odds bench 🔴 - the ladder above; then your own copies.
- b8 Quiet operations 🔴 - health checks, disk health (SMART, smartctl), the few alerts worth waking for,
  update windows, a yearly rebuild from scratch. Do not reuse the sibling title "Run it quietly".

## Seams with siblings (link, do not reteach)

Shell -> learn-command-line · images and Dockerfiles -> learn-docker-containers · frameworks and attacker
paths -> learn-cyber-security · secrets handling -> learn-agent-secrets-access · second brain on a Pi ->
learn-raspberry-pi-5.

## Not covered

Kubernetes, Proxmox and clustering; self-hosting email; public web hosting; NAS-specific operating
systems; RAID design beyond "RAID is not a backup"; any named commercial NAS product.

## Citation appendix (use these forms)

- Backblaze, Drive Stats for 2025 (2026-02-12)
- Backblaze, Drive Stats for Q2 2026 (2026-09-29)
- Backblaze, SSD Edition: 2023 mid-year drive stats review (2023-09-26)
- Backblaze, Are hard drives getting better? Let's revisit the bathtub curve (2025-10-15)
- CISA/US-CERT, Data Backup Options (Ruggiero and Heckathorn, 2012)
- NIST SP 800-34 Rev. 1, via the NIST CSRC glossary
- restic documentation (stable), read 2026-12-14; restic v0.20.0
- Tailscale knowledge base and pricing page, read 2026-12-14
- systemd man pages (freedesktop.org), read 2026-12-14
- Debian wiki, UnattendedUpgrades
- Docker documentation, read 2026-12-14
- Caddy documentation, automatic HTTPS
