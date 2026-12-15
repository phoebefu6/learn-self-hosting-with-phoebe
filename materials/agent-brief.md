# Agent brief - shared by every fan-out page of learn-self-hosting-with-phoebe

Your file lives in /Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-self-hosting-with-phoebe/courses/. The template pages below belong to a SIBLING course: copy their structure only, never their content, title, palette hexes or crumb.

You are writing ONE static HTML session page. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and stop.** Write the file, return its path and one
line of coverage. No HTML in your reply.

## Read first, in this order

1. The template page for YOUR track. Copy its structure, classes, SVG grammar and quiz markup
   EXACTLY (not its words or colours), including four options per quiz question:
   - Leader: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-raspberry-pi-5-with-phoebe/courses/a1-the-lock-in-itch.html`
   - Builder: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-raspberry-pi-5-with-phoebe/courses/b1-pi-5-headless-setup.html`
2. The source map: every verified number, its evidence tier, per-session coverage, the seams. Use
   ONLY its numbers; never invent a statistic; if a fact is missing, teach the uncertainty.
   `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-self-hosting-with-phoebe/materials/official-course-map.md`
3. The stylesheet `:root` block for the palette tokens: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-self-hosting-with-phoebe/assets/style.css`

## Page skeleton (keep every component)

toolbar (crumb EXACTLY "<a href="../index.html">learn-self-hosting-with-phoebe</a> / Leader session N of 6" or "... / Builder session N of 8", #toggle-all, #zoom-toggle) · masthead (eyebrow
"Learn Self-Hosting with Phoebe · Leader track · Session N of 6" (or "Builder track · Session N of 8"), h1 with one `<span class="accent">`, .sub, .chip-row with the level chip
(🟢 Start here / 🟡 Building / 🟠 Stretch / 🔴 Deep end, per the map's colour for the session), .agenda a1-a4) · main.wrap · section#intro (Part 0: kicker, .lede, .legend pills,
.callout.win "★ What you walk out with tonight") · 3 Parts, each `section.section#part-N` with
section-kicker (klabel "Part N · covers ...", h2, `.tag.concept "N min live"`), a `.lede`, ONE
figure, `details.card` accordions (summary: `.mode.live` or `.mode.self`, title, `.mini`,
`.caret ▶`), at least one `.callout.example` with `span.ex-pill` "Real world" on the page ·
section#demo-1 Build-along (kicker `.tag.demo "★ 22 min · everyone builds"`, .lede, ONE figure,
`.steps > .step`, each with a `.prompt-box.good` carrying a `span.label` where a prompt or command helps; Leader build-alongs are no-code planning artefacts; Builder build-alongs are commands, with a practice path in a local virtual machine (or a spare old laptop) for anyone without a box yet)
· section#exercise Homework (ol, 4 items) · section#quiz (3 x `.quiz-q data-answer="0-based"`,
`p.qtext`, FOUR `button.qopt` "A · ..." to "D · ...", `p.qwhy`; one `p.quiz-score` after the
last; vary the correct letter) · section#official, h2 EXACTLY "What this session teaches, and where it came from",
`.covered > .covered-row` (pill solid ✓ / light ◐ + name + note), then the `.mono` line EXACTLY
"Every fact on this page, and its verification tier, is recorded in the course's source map." ·
section.cheat#cheatsheet (h3 "Leader session N cheat sheet <span>· pin this</span>" or "Builder session N cheat sheet ...", .grid-2 of six
.cheat-item) · `.callout.next` with `.nx-pill` "Next session" · footer.pagefoot ·
`<script src="../assets/app.js?v=1">`.

Head: the template's social meta block with this page's own title/description/url
(https://phoebefu6.github.io/learn-self-hosting-with-phoebe/courses/<file>);
`<title>Leader session N · <Title> - learn self hosting with phoebe</title>`; `<link rel="stylesheet" href="../assets/style.css?v=1">`.
Nothing else external.

First `details.card` in the FIRST Part is `open`; no other. Sentence case headings. Warm
practitioner voice, concrete, never dry. Inside prompt-boxes escape `&` `<` `>`. 450 to 650 lines
is guidance about depth, never a target: never collapse whitespace, dissolve a list into a
paragraph, or drop a component to fit.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash, anywhere (prose, code, aria-labels, comments). Hyphen only.
- No meta text: never "this course", "in this course", "the course teaches", "banned here". State
  the professional norm directly with its reason. The two exact estate phrases above are the only
  self-references; "session 5" or "builder session 4" cross-references are fine.
- Attribution "by Phoebe Fu". Never "built with" a tool.
- Every number comes from the map or is labelled constructed. For constructed data print "your
  numbers will differ", never invented outputs as if run.
- Contested or missing evidence: teach the disagreement; never resolve what the evidence has not (drive failure rates vary widely by model and age: teach the range).
- Citations in the exact form of the map's appendix; anything marked R is "reported".
- NEVER "lottery" or "lotteries"; never "gamble" or "bet" either. Say the mechanism ("the chance a copy is quietly broken").
- Default to the English word; no Chinese terms.
- Titles, widget ids and class names must not collide with siblings: "Run it quietly", "A Pi 5 with no screen", "The lock-in meter", "Command Line", "Docker & Containers", "Cyber Security".
- COURSE-SPECIFIC:
  - The running case is FICTIONAL and labelled "Constructed.": the household at Hollow Lane, a family of four (two adults, two teenagers). One mini PC under the TV (an SSD for live data) runs a photo library, a notes app, a password manager and a media library for the family's phones and laptops. One adult runs it in spare evenings. Every Real world callout about Hollow Lane ends "Constructed." A callout citing a real public fact (a documented rule, a tool's documented behaviour) ends with its source instead.
  - Name no real person's home, no real company incident unless the map lists it.
  - Hardware is generic: "a mini PC", "a Raspberry Pi or any small Linux box". Commands target Debian-family Linux (Debian, Ubuntu, Raspberry Pi OS).
  - Never tell a learner to open a port on the router. Public exposure appears only as the thing not to do, or as a deliberate, labelled exception.
  - Secrets: the restic password and recovery keys are typed by the learner, kept in a password manager and a sealed paper copy, never written into a file in the repo or a prompt.
  - Leader pages are for leaders: no shell commands in the build-along; planning artefacts and prompts to an AI are fine.
  - Seams: link, do not reteach. Shell basics -> learn-command-line; Dockerfiles and images -> learn-docker-containers; attacker paths and frameworks -> learn-cyber-security; a second brain on a Pi -> learn-raspberry-pi-5.

## Figure grammar (hand-drawn, every figure)

Palette, ONLY these hexes (no invented greys): #17231C (ink) · #4B5A51 (muted) · #00731D (accent) · #004D13 (accent deep, axis captions and values) · #005E18 · #9FD3AC · #EEF7F0 (accent tint) · #E0A100 (status amber, a FILL only) · #4A3300 (amber ink) · #FFF6DE (amber tint) · #E4ECE6 · #CBD6CF · `#FFFFFF` · universal reds
`#991B1B` `#FEF2F2` `#FCA5A5` only for a wrong-way panel.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" role="img" aria-label="the data, not the
  shape">` > `<defs>` + `<style>` + content, then `<figcaption>🔍 Click to zoom - takeaway</figcaption>`.
  Grow H, never W.
- Prefix unique per figure, used for every class and id: page id + letter (a2a, a2b, a2c, a2d; b5a ...).
- `<defs>` holds with the figure prefix P: a wobble filter `id="PSk"`
(`feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="<int>"` +
`feDisplacementMap scale="2.4" xChannelSelector="R" yChannelSelector="G"`, `x="-3%" y="-3%"
width="106%" height="106%"`), optionally a hachure pattern `id="PHc"` (7x7 userSpaceOnUse, rotate(-38), one
#00731D line, opacity .5), an open arrowhead `id="PAr"` (path `M1 1 L9 5 L1 9`, fill none, #17231C stroke
1.6). ALL shapes sit inside ONE `<g filter="url(#PSk)" fill="none" stroke="#17231C" stroke-width="2"
stroke-linecap="round" stroke-linejoin="round">`; rects carry a tiny rotation (under 1 degree for panels). Fills: white, #EEF7F0, #FFF6DE, the hachure for "the pile", and #00731D ONLY for the one thing the figure is about (white text on it). Text classes: `.PH` 800 12px ink heading · `.PL` 600 12px
ink label · `.PS` 400 11px muted · `.PB` 800 11px #4A3300 · `.PV` 800 16px #004D13
value · `.PW` 800 12px white on a fill · `.PA` 700 11px #004D13 axis caption · `.PN` 400 12px muted
note. Every class in the `<style>` sets its own `fill`.
- ALL `<text>` outside the filtered group, sans stack, never below 10.5px.
- Fit: max chars ≈ (box width - 20) / 7 at 12px, 6.4px per char at 11px; full-width note under 110 chars; 40px between neighbouring labels; bottom
  note 22px below the last row, H clears it by 8px. When in doubt, shorten. A connector line must not cross any text: route lines through empty space; text sitting on hachure gets a white rect behind it.
- Floor: one figure per Part plus one in the build-along. Draw the MECHANISM (what flows where, who may write which file, which step gates which, what is lost when a tool is unplugged), never a metaphor literally, never decoration.

## Voice and honesty

Every Part gets a real-world story from the map's case. Constructed examples say "Constructed." Never claim a test passed.

## Cross-links (absolute URLs)

- Shell basics: https://phoebefu6.github.io/learn-command-line-with-phoebe/
- Containers: https://phoebefu6.github.io/learn-docker-containers-with-phoebe/
- Security depth: https://phoebefu6.github.io/learn-cyber-security-with-phoebe/
- Secrets for agents and scripts: https://phoebefu6.github.io/learn-agent-secrets-access-with-phoebe/
- A second brain on a Pi: https://phoebefu6.github.io/learn-raspberry-pi-5-with-phoebe/
- Hub: https://phoebefu6.github.io/learn-with-phoebe/

## Footer chain(s) and session titles

Leader: a1-rent-or-own.html "Rent or own?" -> a2-what-can-go-wrong.html "What can go wrong" -> a3-backups-and-restores.html "Backups are a promise, restores are proof" -> a4-nothing-open.html "Nothing open to the internet" -> a5-the-real-running-cost.html "The real running cost" -> a6-the-handover-runbook.html "The handover runbook"
Builder: b1-first-login-locked-down.html "First login, locked down" -> b2-services-that-stay-up.html "Services that stay up" -> b3-containers-on-one-box.html "Containers on one box" -> b4-private-access.html "Private access" -> b5-backups-that-run-themselves.html "Backups that run themselves" -> b6-the-restore-drill.html "The restore drill" -> b7-the-restore-odds-bench.html "The restore-odds bench" -> b8-quiet-operations.html "Quiet operations"
Footer left: "Leader session N of 6 · learn-self-hosting-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>"
Footer right: "<a href="prev">← Prev: Title</a> &nbsp;·&nbsp; <a href="next">Next: Title →</a>" (first page: "← Course home"; last page: "← Prev" and "Course home").

h1 (sentence case, one accent span) = the session title above.
