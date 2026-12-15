"""Builds index.html for learn-self-hosting-with-phoebe. Mindmap data via json.dumps."""
import json, pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
donor = (R.parent / "learn-databricks-with-phoebe" / "index.html").read_text()
style = donor[donor.index("<style>"):donor.index("</head>")]
style = style.replace('<style>/* contrast-patch-2 */', '<style>/* contrast */')

L = [
 ("a1-rent-or-own.html","🏠","#34D399","Rent or own?","What a box at home buys you (control, privacy, a clean exit) and what it costs (your evenings, and being the one who gets called). A scorecard for each service, not a creed.",["Control vs convenience","The on-call cost","Per-service scorecard","Hollow Lane's list"]),
 ("a2-what-can-go-wrong.html","⚡","#34D399","What can go wrong","A threat model for one household: dead drives, power cuts, a burglary, ransomware, and the most common one, a person deleting the wrong folder.",["Five failure families","Likelihood x damage","The person is a threat","Assumptions you write down"]),
 ("a3-backups-and-restores.html","🧯","#FBBF24","Backups are a promise, restores are proof","The 3-2-1 rule, recovery point and recovery time in plain words, why a mirror is not a backup, and a restore test as the only proof that counts.",["3-2-1","RPO and RTO","A mirror is not a backup","Test restores"]),
 ("a4-nothing-open.html","🚪","#FBBF24","Nothing open to the internet","Why an open port is an invitation, how a private mesh network gives family access without one, and where a public link is ever worth it.",["Open ports","Private mesh","Who gets in","Public only on purpose"]),
 ("a5-the-real-running-cost.html","🧮","#FB923C","The real running cost","Hardware, power, disks and your hours over three years against the subscriptions they replace, with the hour you spend on a Sunday priced in.",["Three-year cost","Power draw","Your hours","When renting wins"]),
 ("a6-the-handover-runbook.html","📒","#F87171","The handover runbook","If you were away for a month, could someone else restore the photos? A runbook, a sealed envelope of recovery keys, and a yearly fire drill.",["Bus factor of one","The runbook","Recovery keys","Yearly drill"]),
]
B = [
 ("b1-first-login-locked-down.html","🔑","#34D399","First login, locked down","A headless Linux install, one admin user, SSH keys only, automatic security updates, and a firewall that says no by default.",["Headless install","SSH keys only","Unattended upgrades","Default-deny firewall"]),
 ("b2-services-that-stay-up.html","♻️","#34D399","Services that stay up","systemd units that restart on failure, start at boot and log to the journal, plus timers in place of cron.",["Unit files","Restart on failure","journalctl","Timers"]),
 ("b3-containers-on-one-box.html","📦","#FBBF24","Containers on one box","Docker Compose for the photo library and the notes app, data on named volumes you can find, and a restart policy that survives a reboot.",["Compose file","Volumes you can find","Restart policy","Pinned versions"]),
 ("b4-private-access.html","🔒","#FBBF24","Private access","A private mesh network for the family's devices, friendly names, and HTTPS on the private network, with zero ports open at the router.",["Mesh VPN","Private names","HTTPS inside","Zero open ports"]),
 ("b5-backups-that-run-themselves.html","🗄️","#FB923C","Backups that run themselves","restic to a USB disk and to cloud storage: encrypted, deduplicated, versioned, pruned on a schedule, and checked.",["Encrypted repo","Two targets","Keep rules and prune","Integrity check"]),
 ("b6-the-restore-drill.html","⏱️","#FB923C","The restore drill","A timed restore of one file, then one service, then the whole box onto a blank drive. The stopwatch is the lesson.",["One file","One service","Whole box","Write the times down"]),
 ("b7-the-restore-odds-bench.html","🎲","#F87171","The restore-odds bench","A computed bench: the chance a year's data survives, the minutes to get it back, and the one event that decides the year. Four setups, then your own.",["Survival odds","Event table","Silent failure","Your own copies"]),
 ("b8-quiet-operations.html","🌙","#F87171","Quiet operations","Health checks, the few alerts worth waking for, update windows, disk health, and a yearly rebuild from scratch.",["Health checks","Alerts that matter","Update windows","Yearly rebuild"]),
]

def cards(rows, track):
    out=[]
    for i,(href,ic,diff,title,blurb,_) in enumerate(rows,1):
        num = f"{track} session {i}" + (" · start here" if i==1 else "")
        meta = ""
        if i==1: meta='\n        <span class="meta"><span class="pill amber">▶ Start here</span></span>'
        if track=="Builder" and i==7: meta='\n        <span class="meta"><span class="pill amber">the bench</span></span>'
        if track=="Leader" and i==6: meta='\n        <span class="meta"><span class="pill amber">the leader capstone</span></span>'
        out.append(f'''      <a class="course-card" href="courses/{href}" style="--diff:{diff}">
        <span class="cicon">{ic}</span>
        <span class="cnum">{num}</span>
        <h3>{title}</h3>
        <p>{blurb}</p>{meta}
      </a>''')
    return "\n".join(out)

mm = {"title":"Own your\nbox","centerColor":"#004D13","sessions":[
  {"label":t if len(t)<=22 else t[:22].rsplit(" ",1)[0],"href":"courses/"+h,"concepts":[{"label":c,"href":"courses/"+h} for c in cs]} for (h,_,_,t,_,cs) in L+B]}
U = "https://phoebefu6.github.io/learn-self-hosting-with-phoebe/"
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Fourteen sessions on running your own box at home: when to self-host and when to rent, a locked-down Linux server, services that stay up, private access with nothing open to the internet, backups that run themselves, and a timed restore drill.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Self-Hosting: Own Your Box">
<meta property="og:description" content="A backup is a promise; a restore is the proof. Run a small home server that stays up, stays private and comes back after a bad day.">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Self-Hosting: Own Your Box">
<meta name="twitter:description" content="Run a small home server that stays up, stays private and comes back after a bad day.">
<meta name="twitter:image" content="{U}assets/og-cover.png">
<!-- social:end -->
<title>Self-Hosting: Own Your Box - Learn with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{style}</head>
<body>
<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Programming &amp; Dev Tools</div>
    <h1>Self-Hosting: <span class="accent">Own Your Box</span></h1>
    <p class="sub">One small computer under the TV can hold a family's photos, notes, passwords and films, with no monthly bill and no company deciding what happens to them. It can also lose all of it on a Tuesday. Six leader sessions decide what is worth hosting and what can go wrong; eight builder sessions set up a box that stays up, stays private and comes back after a bad day, ending on a bench that computes your odds.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="14">14</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="3">3</b><span>copies, 2 media, 1 offsite</span></div>
      <div class="stat"><b data-count="0">0</b><span>ports open to the internet</span></div>
      <div class="stat"><b data-count="4">4</b><span>restore drills a year, at least</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>
<main class="wrap">
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Leader track 🧭 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· six sessions, no code</span></h2>
      <p class="plede">For whoever decides: what to host and what to keep renting, what can go wrong, what a backup must prove, how family members get in without the internet getting in, what it really costs, and the runbook that lets someone else take over.</p>
    </div>
    <div class="course-grid">
{cards(L,"Leader")}
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Builder track 🔧 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· eight sessions, hands-on</span></h2>
      <p class="plede">For whoever runs it: a locked-down first login, services that restart themselves, containers with data you can find, private access, backups on a schedule, a timed restore, the restore-odds bench, and quiet operations.</p>
    </div>
    <div class="course-grid">
{cards(B,"Builder")}
    </div>
    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>foundations</span>
      <span><i style="background:#FB923C"></i>hands-on</span>
      <span><i style="background:#F87171"></i>advanced and capstone</span>
    </div>
  </section>
  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same box. Each starts at a session 1, because the decision to host is where every later trade-off comes from.</p>
      <div class="path"><b>🤔 Should we even do this?</b>
        <a class="pstep" href="courses/a1-rent-or-own.html">L1</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/a2-what-can-go-wrong.html">L2</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/a5-the-real-running-cost.html">L5</a>
        <span style="font-size:.82rem;color:var(--muted)">a yes or no you can defend, service by service</span>
      </div>
      <div class="path"><b>😰 I already self-host, and I have never restored</b>
        <a class="pstep" href="courses/a3-backups-and-restores.html">L3</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b5-backups-that-run-themselves.html">B5</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b6-the-restore-drill.html">B6</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b7-the-restore-odds-bench.html">B7</a>
        <span style="font-size:.82rem;color:var(--muted)">from hope to a stopwatch time</span>
      </div>
      <div class="path"><b>📦 The box just arrived</b>
        <a class="pstep" href="courses/b1-first-login-locked-down.html">B1</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b2-services-that-stay-up.html">B2</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b4-private-access.html">B4</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b8-quiet-operations.html">B8</a>
        <span style="font-size:.82rem;color:var(--muted)">from a blank drive to a box that runs itself</span>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Fourteen stamps across both tracks, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">Every number says where it came from, and the ones that are assumptions say so.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>The running case: the household at Hollow Lane and its mini PC</td><td>Constructed for teaching. No real household is described</td></tr>
      <tr><td>Drive failure rates on the bench</td><td>From published fleet statistics, read as a range, because failure rates differ a lot by drive model and age</td></tr>
      <tr><td>Household event rates and the silent-failure rate on the bench</td><td>Assumptions, labelled on the page and editable; change them to your own</td></tr>
      <tr><td>Every number the bench prints</td><td>Computed in your browser from the inputs on screen</td></tr>
      <tr><td>Commands for systemd, Docker Compose, Tailscale and restic</td><td>From each tool's own documentation as read in December 2026; check the docs on the day, flags change</td></tr>
    </table>
  </section>
  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>
  <footer class="pagefoot">
    <span>learn-self-hosting-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-command-line-with-phoebe/">Command line ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-docker-containers-with-phoebe/">Docker ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-raspberry-pi-5-with-phoebe/">Raspberry Pi 5 ↗</a></span>
  </footer>
</main>
<script>
window.MINDMAP_DATA = {json.dumps(mm, ensure_ascii=False, indent=2)};
</script>
<script src="assets/app.js?v=1"></script>
<script src="assets/mindmap.js?v=1"></script>
</body>
</html>
"""
(R/"index.html").write_text(html)
print("ok", len(html.splitlines()))
