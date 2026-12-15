/* learn-self-hosting-with-phoebe - restore-odds bench (builder session 7)
   Computes, in the browser, the chance a household's data survives one year and the minutes to
   get it back, for a list of copies you can edit. Every rate is an input; the defaults are named
   in the page and in the source map. No network, no storage. */
(function (root) {
  "use strict";

  // Annualized failure rate by medium, as a fraction per year. "spread" picks the low / typical /
  // high end: drive models differ a lot, so the bench teaches the range, not one number.
  // hdd: Backblaze fleet 2025 = 1.36%; Q2 2026 model range 0.55% (best) to 9.33% (worst).
  // ssd: Backblaze lifetime SSD AFR 0.90% (2023 report); low/high = half and triple (constructed spread).
  // usb: no fleet data for consumer USB disks; assumed twice the fleet HDD rate, high = worst HDD model (constructed).
  // cloud: object-storage durability claims are far higher than any disk; 0.01% is a deliberately cautious stand-in.
  var AFR = {
    low:     { hdd: 0.0055, ssd: 0.0045, usb: 0.011,  cloud: 0.0001 },
    typical: { hdd: 0.0136, ssd: 0.009,  usb: 0.0272, cloud: 0.0001 },
    high:    { hdd: 0.0933, ssd: 0.027,  usb: 0.0933, cloud: 0.0001 }
  };
  // Household events per year (assumptions, labelled on the page; change them).
  var EVENTS = { site: 0.005, logical: 0.10 };
  // A backup job that is never checked breaks silently with this chance each month (assumption).
  var SILENT_PER_MONTH = 0.02;
  // Average months since the last successful test restore, by cadence.
  var EXPOSURE_MONTHS = { never: 12, yearly: 6, quarterly: 1.5, monthly: 0.5 };
  // An unrehearsed restore takes longer: you are reading docs while the family waits.
  var REHEARSAL = { never: 3, yearly: 2, quarterly: 1.3, monthly: 1 };
  var SETUP_MIN = { "same-box": 10, "same-house": 20, offsite: 45 };

  function brokenShare(cadence) {
    return 1 - Math.pow(1 - SILENT_PER_MONTH, EXPOSURE_MONTHS[cadence]);
  }

  // Chance this copy cannot be used when you need it: broken silently, or its own medium failed.
  function unusable(copy, spread) {
    if (copy.primary) return 1;
    var afr = AFR[spread][copy.media];
    return 1 - (1 - brokenShare(copy.tested)) * (1 - afr);
  }

  // Which copies survive each event.
  function eligible(copy, ev) {
    if (copy.primary) return false;
    if (ev === "disk") return true; // every backup copy lives on a different drive from the live data
    if (ev === "site") return copy.location === "offsite";
    if (ev === "logical") return !!copy.versioned;
    return false;
  }

  function restoreMinutes(copy, gb) {
    var mbps = copy.location === "offsite" ? 25 : 120; // MB per second: home download vs local USB
    var transfer = gb * 1024 / mbps / 60;
    return Math.round((SETUP_MIN[copy.location] + transfer) * REHEARSAL[copy.tested]);
  }

  function compute(copies, opts) {
    opts = opts || {};
    var spread = opts.spread || "typical";
    var gb = opts.gb == null ? 500 : opts.gb;
    var primary = copies.filter(function (c) { return c.primary; })[0] || copies[0];
    var events = [
      { id: "disk", label: "the main drive fails", p: AFR[spread][primary.media] },
      { id: "site", label: "fire, flood or theft at home", p: EVENTS.site },
      { id: "logical", label: "ransomware or a bad delete", p: EVENTS.logical }
    ];
    var rows = copies.map(function (c) {
      return { name: c.name, unusable: c.primary ? null : unusable(c, spread),
               restoreMin: c.primary ? null : restoreMinutes(c, gb) };
    });
    var survive = 1, perEvent = [];
    events.forEach(function (ev) {
      var cands = copies.filter(function (c) { return eligible(c, ev.id); });
      var noCopy = cands.reduce(function (acc, c) { return acc * unusable(c, spread); }, 1);
      var loss = ev.p * noCopy;
      survive *= (1 - loss);
      var best = null;
      cands.forEach(function (c) { var m = restoreMinutes(c, gb); if (best === null || m < best) best = m; });
      perEvent.push({ id: ev.id, label: ev.label, p: ev.p, noCopy: noCopy, loss: loss, restoreMin: best, copies: cands.length });
    });
    var lossYear = 1 - survive;
    var worst = perEvent.slice().sort(function (a, b) { return b.loss - a.loss; })[0];
    return {
      survive: survive, lossYear: lossYear,
      oneIn: lossYear > 0 ? Math.round(1 / lossYear) : Infinity,
      perEvent: perEvent, rows: rows, worst: worst,
      diskRestoreMin: perEvent[0].restoreMin
    };
  }

  function base() {
    return [{ name: "Mini PC drive (live data)", primary: true, media: "ssd", location: "same-box", versioned: false, tested: "never" }];
  }

  function rung(n) {
    var c = base();
    if (n >= 2) c.push({ name: "USB disk copy", media: "usb", location: "same-house", versioned: false, tested: "never" });
    if (n >= 3) {
      c[1].versioned = true; c[1].tested = "yearly";
      c.push({ name: "Cloud backup (restic)", media: "cloud", location: "offsite", versioned: true, tested: "yearly" });
    }
    if (n >= 4) { c[1].tested = "monthly"; c[2].tested = "monthly"; }
    return c;
  }

  var api = { AFR: AFR, EVENTS: EVENTS, SILENT_PER_MONTH: SILENT_PER_MONTH, brokenShare: brokenShare,
              compute: compute, rung: rung, restoreMinutes: restoreMinutes };

  // ---------------------------------------------------------------- DOM
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function pct(x, d) { return (x * 100).toFixed(d == null ? 1 : d) + "%"; }
  function mins(m) { if (m == null) return "no copy"; return m >= 120 ? (m / 60).toFixed(1) + " h" : m + " min"; }

  function mount(host) {
    var state = { rung: 1, copies: rung(1), spread: "typical", gb: 500 };
    var RUNGS = ["1 · One drive", "2 · Plus a USB copy", "3 · 3-2-1, tested yearly", "4 · 3-2-1, tested monthly"];
    var bar = el("div", "lb-bar"), ctl = el("div", "lb-ctl"), tiles = el("div", "lb-tiles");
    var scroll = el("div", "lb-scroll"), table = el("table", "lb-table"), verdict = el("p", "lb-verdict");
    var add = el("button", "lb-rung", "+ add a copy"); add.type = "button";
    var evt = el("table", "lb-table");
    var note = el("p", "lb-note", "Drive failure rates, household event rates and the silent-failure rate are inputs, not facts about your house. Change the spread, the size and the copies; the arithmetic stays honest.");

    RUNGS.forEach(function (label, i) {
      var b = el("button", "lb-rung", label); b.type = "button";
      b.addEventListener("click", function () { setRung(i + 1); });
      bar.appendChild(b);
    });

    function select(id, label, options, val, on) {
      var lab = el("label", "lb-lab", label + " ");
      var s = el("select", "lb-sel"); s.id = id;
      options.forEach(function (o) { var op = el("option", null, o[1]); op.value = o[0]; s.appendChild(op); });
      s.value = val; s.addEventListener("change", function () { on(s.value); render(); });
      lab.appendChild(s); return lab;
    }
    ctl.appendChild(select("rb-spread", "drive failure rates:", [["low", "low end"], ["typical", "typical"], ["high", "high end"]], "typical", function (v) { state.spread = v; }));
    ctl.appendChild(select("rb-gb", "data size:", [["100", "100 GB"], ["500", "500 GB"], ["2000", "2 TB"]], "500", function (v) { state.gb = +v; }));

    function cell(c, key, opts) {
      var td = el("td");
      if (opts) {
        var s = el("select", "lb-in"); opts.forEach(function (o) { var op = el("option", null, o); op.value = o; s.appendChild(op); });
        s.value = c[key]; s.disabled = !!c.primary && key !== "media";
        s.addEventListener("change", function () { c[key] = s.value; render(); }); td.appendChild(s);
      } else if (key === "versioned") {
        var cb = document.createElement("input"); cb.type = "checkbox"; cb.checked = !!c.versioned; cb.disabled = !!c.primary;
        cb.addEventListener("change", function () { c.versioned = cb.checked; render(); }); td.appendChild(cb);
      } else {
        var i = el("input", "lb-in lb-in-text"); i.value = c[key];
        i.addEventListener("change", function () { c[key] = i.value; render(); }); td.appendChild(i);
      }
      return td;
    }

    function render() {
      var r = compute(state.copies, { spread: state.spread, gb: state.gb });
      [].forEach.call(bar.children, function (b, i) { b.classList.toggle("on", i + 1 === state.rung); });
      tiles.innerHTML = "";
      [["data survives the year", pct(r.survive, 2), "chance, all three events"],
       ["data lost", r.oneIn === Infinity ? "never" : "1 year in " + r.oneIn, "at this setup"],
       ["back after a dead drive", mins(r.diskRestoreMin), "including the fumbling"],
       ["biggest risk", r.worst.label, pct(r.worst.loss, 2) + " a year"]].forEach(function (t) {
        var d = el("div", "lb-tile"); d.appendChild(el("div", "lb-tl", t[0])); d.appendChild(el("div", "lb-tv", t[1])); d.appendChild(el("div", "lb-ts", t[2])); tiles.appendChild(d);
      });
      table.innerHTML = "";
      var head = el("tr"); ["copy", "medium", "where", "versioned", "test restore", "unusable when needed", "restore time"].forEach(function (h) { head.appendChild(el("th", null, h)); });
      table.appendChild(head);
      state.copies.forEach(function (c, i) {
        var tr = el("tr"); if (c.primary) tr.className = "lb-hl";
        tr.appendChild(cell(c, "name"));
        tr.appendChild(cell(c, "media", ["ssd", "hdd", "usb", "cloud"]));
        tr.appendChild(cell(c, "location", ["same-box", "same-house", "offsite"]));
        tr.appendChild(cell(c, "versioned"));
        tr.appendChild(cell(c, "tested", ["never", "yearly", "quarterly", "monthly"]));
        var row = r.rows[i];
        tr.appendChild(el("td", "lb-num", c.primary ? "live copy" : pct(row.unusable, 1)));
        tr.appendChild(el("td", "lb-num", c.primary ? "-" : mins(row.restoreMin)));
        table.appendChild(tr);
      });
      evt.innerHTML = "";
      var eh = el("tr"); ["event", "chance a year", "copies that survive it", "none usable", "loss a year"].forEach(function (h) { eh.appendChild(el("th", null, h)); });
      evt.appendChild(eh);
      r.perEvent.forEach(function (e) {
        var tr = el("tr"); if (e === r.worst) tr.className = "lb-hl";
        tr.appendChild(el("td", null, e.label)); tr.appendChild(el("td", "lb-num", pct(e.p, 1)));
        tr.appendChild(el("td", "lb-num", String(e.copies))); tr.appendChild(el("td", "lb-num", pct(e.noCopy, 1)));
        tr.appendChild(el("td", "lb-num", pct(e.loss, 2))); evt.appendChild(tr);
      });
      verdict.textContent = r.worst.copies === 0
        ? "No copy survives " + r.worst.label + ". That one event decides the year: add a copy that it cannot reach."
        : "Every event has a copy that survives it. What is left is the chance that copy is quietly broken: test restores shrink it.";
      host.dataset.survive = (r.survive * 100).toFixed(2);
      host.dataset.diskRestore = String(r.diskRestoreMin);
      api.state = { rung: state.rung, result: r };
    }

    function setRung(n) { state.rung = n; state.copies = rung(n); render(); }
    add.addEventListener("click", function () { state.copies.push({ name: "New copy", media: "hdd", location: "same-house", versioned: false, tested: "never" }); state.rung = 0; render(); });

    host.innerHTML = "";
    host.appendChild(bar); host.appendChild(ctl); host.appendChild(tiles);
    scroll.appendChild(table); host.appendChild(scroll); host.appendChild(add);
    var s2 = el("div", "lb-scroll"); s2.appendChild(evt); host.appendChild(s2);
    host.appendChild(verdict); host.appendChild(note);
    api.setRung = setRung;
    render();
  }

  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
  else {
    root.RESTORE_BENCH = api;
    var go = function () { var h = document.getElementById("restore-bench"); if (h) mount(h); };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
  }
})(this);
