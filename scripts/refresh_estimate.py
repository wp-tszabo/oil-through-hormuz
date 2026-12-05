#!/usr/bin/env python3
"""
Refresh the published Hormuz daily estimate.

Why this exists
---------------
The site headlines a *dated* model estimate ("our model's estimate for
<yesterday>"). That date is only true on the day it is written. Left
hand-maintained it goes stale by construction, which is GOVERNANCE.md
critical-issue category 1 (the tracker isn't showing current data). That
is exactly what happened on 2026-09-18 -- see critical issue #7.

The model (methodology.md section 19 -- "option C", critical issue #9)
------------------------------------------------------------------------
Until 2026-09-23 the estimate was pure persistence: the latest published
quarterly Hormuz average, carried forward unchanged. It is now:

    estimate(d) = r_A * G_m

    r_A = Hormuz total oil in the latest published quarter A
          / GPCI averaged over quarter A          (the "transit share")
    G_m = GPCI in the latest month of observed history (monthly, EIA STEO)

GPCI is the Gulf Producer Crude Index (scripts/gpci.py). In words: the strait
is assumed to carry the same share of Gulf crude output as it did in the last
quarter anyone measured, and the estimate moves month by month with that
output. Both inputs are EIA, U.S. federal public domain.

The band is NOT a fixed percentage. It is re-derived on every run from this
estimator's own back-test against the published record (see backtest()):

  * calm regime:      point +/- max(3%, 1.5 x worst calm-regime miss)
  * disrupted regime: one end is persistence (the strait's volume unchanged
                      since quarter A); the other is the estimator's worst
                      measured miss (factor K), applied in the direction
                      production has moved since quarter A.

So when Gulf output has risen since A the band is [H_A, point * K]; when it
has fallen, [point / K, H_A]. The point always lies between the two.

What it does
------------
1. Re-fetches the EIA Global Energy Security Data supplement and parses
   Tables 2 and 4 BY PERIOD LABEL (never by column position). If a new
   quarter appears it RE-ANCHORS and scores the estimate it had published for
   that quarter, alongside what persistence would have said.
2. Re-fetches the EIA STEO workbook and rebuilds GPCI (history months only).
3. Re-dates the estimate to yesterday (UTC), recomputes point and band.
4. Past the back-tested horizon, widens the band rather than suppressing the
   estimate to null (owner directive 2026-10-08, "Always show a current
   estimate"; methodology.md section 39). See "The horizon guard" below.
5. Rewrites the generated block in site/index.html and site/data/hormuz.json.
6. Appends today's published estimate (normal, or extrapolated States B/C
   past the horizon -- see "The horizon guard" below) to the persistent
   history -- site/data/history.json, site/data/history.csv,
   site/feed.xml and site/history.html (scripts/generate_history.py,
   backlog.md "NEW 2026-09-23 (G5)"). Idempotent by for_date.
7. Writes a plain "what changed and why" sentence comparing today's
   published figure to the previous one (build_change_note()), shown near
   the headline on site/index.html. It only ever cites causes already in
   model['estimator'] (re-anchor, a revised transit-share ratio, or a new/
   revised GPCI production figure) or falls back to a neutral sentence when
   the number is unchanged, either day is suppressed, or the recorded
   fields don't explain the move -- it never guesses at a cause. G5
   follow-up (okrs.md, backlog.md 2026-09-28), tracked as the deliberate
   scope cut on PR #19.
8. Sets site/sitemap.xml's <lastmod> for / and history.html to today's UTC
   run date, since both are rewritten by this run (update_sitemap_lastmod();
   backlog.md G3, 2026-11-18). The other three sitemap entries are static,
   hand-set to each page's actual last-edit date, and are not touched here.

What it deliberately will NOT do
--------------------------------
* It never invents prose. It writes only inside the <!-- GENERATED:...-->
  markers, choosing between fixed, owner-reviewed sentences.
* It never publishes on a failed fetch, a failed parse, an incomplete GPCI
  quarter or stale production data. It exits non-zero and leaves the
  previous content in place. A loud red build is the intended behaviour.
* It never uses an uncleared source. The only network calls are to eia.gov.

The horizon guard
-----------------
The back-test measures error ONE QUARTER past the anchor ratio. Within that
window (MAX_HORIZON_DAYS = 92, owner 2026-09-19) the published band is the
back-tested one, unchanged.

Past 92 days, the 2026-09-19 design suppressed the estimate to null rather
than overstate confidence -- but the owner ruled on 2026-10-08 ("Always show
a current estimate", GOVERNANCE.md) that a blank page is a defect, not an
acceptable resting state. methodology.md section 39 (CEO, methodology
authority) replaces suppression with two further states, both built from the
SAME point already being computed (point_raw = ratio * g_latest, which keeps
tracking GPCI monthly regardless of horizon) with only the band widened:

  * State B (92 < horizon <= 184 days): the disrupted-regime band shape,
    using k_ext = k ** (1 + extra) in place of k, where
    extra = (horizon - 92) / 92 -- a continuous geometric widening that is
    identical to the normal disrupted band at horizon == 92 and grows from
    there. Forced regardless of what classify() says the live regime is
    (section 39.3).
  * State C (horizon > 184 days): extra is capped at 1.0 (k_ext = k**2,
    frozen) -- the band stops widening because there is no evidence to shape
    it further, but the point keeps updating from fresh GPCI months. A
    horizon this long also means EIA's own release is unusually overdue,
    which the disclosure text flags as an operational signal.

Both states say plainly that they are extrapolated and carry a visibly wider
band than the backtested one, per GOVERNANCE.md's standing rule that "always
show an estimate" never means dropping the confidence label.

The band-gate (v2, methodology.md section 88, CEO methodology decision
2026-11-23)
-----------------------------------------------------------------------
The point formula above is UNCHANGED. What changed is that the one-sided
disrupted/extrapolated band (shown above) can now gain a GATE: when the
regime is disrupted (or the horizon guard above is forcing a
disrupted-shaped band in States B/C) AND a confirmed, dated, PRIMARY tier-2
signal (today: UKMTO's own successive weekly transit counts, never
PortWatch or any other tier-3 series) is moving opposite the direction the
one-sided band currently assumes, the band widens to the two-sided
`[point/k, point*k]` instead of the usual one-sided
`[persistence, point*k]` / `[point/k, persistence]`. This uses the SAME
already-validated `k` -- no new fitted parameter -- and is implemented as a
min/max against the existing one-sided band (apply_band_gate() below), so it
is a superset of the one-sided band by construction and can only ever widen
it, never narrow it, regardless of where `persistence` happens to sit.

The gate's current state is read from `company-memory/signal-state.json`,
a small file Research maintains (at most once per weekly research cycle,
not live) holding its current confirmed-signal determination. That file is
internal only (never under site/, never served) -- see load_signal_state().
If it is missing or malformed, the gate defaults OFF (v1's existing
one-sided band, unchanged): this is a fail-safe default, never a reason to
fail the refresh job.

Every run also appends one record to `company-memory/shadow-predictions.jsonl`
(idempotent by for_date, append-only, internal only -- see
append_shadow_prediction()) recording what BOTH v1 (the old one-sided band)
and v2 (what was actually published, gate included) would show for today,
so that whichever quarter lands next can score both variants' band-capture
honestly, per methodology.md section 88.9.

The band-gate's bounded reversion rule (methodology.md section 99.13, CEO
methodology decision, backlog.md "NEW 2026-12-04 (87th cycle)")
-----------------------------------------------------------------------
The gate above is Research/CEO hand-set (`signal-state.json`'s
`gate_active`) and this script never flips it on its own. Section 99.13
adds a bounded rule for when the gate should revert to OFF: once BOTH (1)
the triggering reading (`signal-state.json`'s `trigger_date`) is more than
`reversion_threshold_days` days stale as of this run, AND (2) an
already-used corroborating source still shows the opposite-of-trigger
direction (`corroboration_opposite_direction`). Condition (1) used to be
counted by hand in `reason` prose every cycle; `reversion_days_stale()` and
`reversion_conditions_met()` below compute both conditions automatically
from the structured fields so they cannot drift out of sync with the prose.

This computation is DETECTION ONLY. Finding both conditions true never
makes this script revert the gate itself -- `gate_active` in
`signal-state.json` is still the only thing that decides the gate's ON/OFF
state for this run (unchanged from before 99.13). What it does instead is
print a loud, hard-to-miss banner so the CEO notices and makes the actual
call (PR + rubric + decisions-log entry) to publish the reversion, per
GOVERNANCE.md's methodology-authority rules -- the same "fails safe, never
silently" discipline load_signal_state() already uses for a missing/
malformed file, applied here to a *met* condition instead of an absent one.
"""

import datetime
import html as htmllib
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpci as gpcimod  # noqa: E402
import generate_chart as chartmod  # noqa: E402
import generate_history as historymod  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(REPO, "site", "data", "hormuz.json")
PAGE = os.path.join(REPO, "site", "index.html")
SITEMAP = os.path.join(REPO, "site", "sitemap.xml")
# v2 band-gate inputs/outputs (methodology.md section 88, CEO methodology
# decision 2026-11-23; decisions-log.md same date). Both live under
# company-memory/, NEVER under site/ -- signal-state.json is an internal,
# never-served hand-off file from Research to this job, and
# shadow-predictions.jsonl is an internal, never-served daily log, not a
# public artifact.
SIGNAL_STATE_PATH = os.path.join(REPO, "company-memory", "signal-state.json")
SHADOW_LOG_PATH = os.path.join(REPO, "company-memory", "shadow-predictions.jsonl")

# site/sitemap.xml <lastmod> for these two pages only -- both are rewritten
# every run (the estimate/history blocks above), so their lastmod is kept
# truthful by recomputing it here on every refresh rather than hand-editing
# it once and letting it go stale (backlog.md G3, 2026-11-18: the company has
# already been burned once by a frozen hand-written date, see parse_supplement
# above and critical-issues-log.md). The other three pages (sources.html,
# strait.html, terms.html) change rarely and are NOT touched here -- their
# <lastmod> is set by hand to that file's actual last git-commit date.
SITEMAP_DAILY_LOCS = (
    "https://oilthroughhormuz.com/",
    "https://oilthroughhormuz.com/history.html",
)

EIA_URL = "https://www.eia.gov/outlooks/steo/report/energysecurity/article.php"
UA = "oilthroughhormuz.com refresh bot"

# Owner decision 2026-09-19; see module docstring.
MAX_HORIZON_DAYS = 92
# methodology.md section 39.5: stop widening the extrapolated band at double
# the tested horizon -- owner directive 2026-10-08 ("Always show a current
# estimate") replacing the old null-past-horizon suppression.
EXTRAPOLATION_CAP_DAYS = 2 * MAX_HORIZON_DAYS
# Calm-regime floor on the band half-width (methodology.md section 4).
CALM_FLOOR = 0.03
# A quarter-on-quarter move beyond this is "disrupted" (methodology.md section 5).
REGIME_THRESHOLD = 0.10
# If the newest month of GPCI history is older than this relative to the day
# being estimated, the production input is stale: fail rather than publish.
# STEO is monthly; 70 days tolerates one missed release, not two.
MAX_GPCI_AGE_DAYS = 70

MONTH_WORDS = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]


class Fail(Exception):
    pass


# --------------------------------------------------------------------------
# Fetching
# --------------------------------------------------------------------------

def fetch(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=180) as r:
        if r.status != 200:
            raise Fail("fetch of %s returned HTTP %s" % (url, r.status))
        body = r.read()
    return body if binary else body.decode("utf-8", "replace")


# --------------------------------------------------------------------------
# Quarters and months
# --------------------------------------------------------------------------

def quarter_info(label):
    """'2Q26' -> (start_date, end_date, ['202604', '202605', '202606'])."""
    m = re.fullmatch(r"([1-4])Q(\d\d)", label)
    if not m:
        raise Fail("unexpected period label %r" % label)
    q, y = int(m.group(1)), 2000 + int(m.group(2))
    first = 3 * q - 2
    start = datetime.date(y, first, 1)
    nxt = datetime.date(y + (1 if q == 4 else 0), 1 if q == 4 else first + 3, 1)
    end = nxt - datetime.timedelta(days=1)
    months = ["%04d%02d" % (y, first + i) for i in range(3)]
    return start, end, months


def next_quarter_label(label):
    """'2Q26' -> '3Q26', '4Q26' -> '1Q27'. Used by the State B disclosure text
    (methodology.md section 39.6) to name the quarter whose publication would
    re-anchor the model and end the extrapolation."""
    m = re.fullmatch(r"([1-4])Q(\d\d)", label)
    if not m:
        raise Fail("unexpected period label %r" % label)
    q, y = int(m.group(1)), int(m.group(2))
    return "1Q%02d" % (y + 1) if q == 4 else "%dQ%02d" % (q + 1, y)


def period_words(label):
    """'2Q26' -> 'April&ndash;June 2026' (HTML)."""
    start, end, _ = quarter_info(label)
    return "%s&ndash;%s %d" % (MONTH_WORDS[start.month - 1], MONTH_WORDS[end.month - 1], end.year)


def month_words(yyyymm):
    """'202608' -> 'August 2026'."""
    y, m = int(yyyymm[:4]), int(yyyymm[4:])
    return "%s %d" % (MONTH_WORDS[m - 1], y)


def month_end(yyyymm):
    y, m = int(yyyymm[:4]), int(yyyymm[4:])
    nxt = datetime.date(y + (1 if m == 12 else 0), 1 if m == 12 else m + 1, 1)
    return nxt - datetime.timedelta(days=1)


# --------------------------------------------------------------------------
# Parsing the EIA supplement -- by period label, never by column position
# --------------------------------------------------------------------------

def _rows(page):
    """[(offset, [cell text...])] for every table row, in document order."""
    out = []
    for m in re.finditer(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        cells = [
            re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", c))).replace("\xa0", " ").strip()
            for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", m.group(1), re.S)
        ]
        if any(cells):
            out.append((m.start(), cells))
    return out


def _find_row(rows, start, label, after=None):
    """First row at/after `start` (and after `after`, if given) whose first
    cell starts with `label`.

    Returns ({period: value}, offset). Values are mapped to the most recent
    period-header row seen after `start`, so a table that gains or drops a
    column still lands every figure under its correct quarter.
    """
    periods = None
    for off, cells in rows:
        if off < start:
            continue
        if len(cells) > 1 and all(re.fullmatch(r"[1-4]Q\d\d", c) for c in cells[1:]):
            periods = cells[1:]
            continue
        if after is not None and off <= after:
            continue
        if cells[0].startswith(label):
            if periods is None:
                raise Fail("row %r has no period header above it" % label)
            vals = cells[1:]
            while vals and vals[-1] == "":
                vals.pop()  # tolerate trailing empty cells, nothing else
            # EXACT count, never truncate: a row with more (or fewer) values
            # than header periods means we cannot tell which figure belongs
            # to which quarter, and guessing is how figures get mislabelled.
            if len(vals) != len(periods):
                raise Fail("row %r has %d values for %d periods" % (label, len(vals), len(periods)))
            try:
                return {p: float(v) for p, v in zip(periods, vals)}, off
            except ValueError:
                raise Fail("row %r has a non-numeric value: %r" % (label, vals))
    raise Fail("could not locate row %r" % label)


def parse_supplement(page):
    """Return (release_iso, hormuz {period: {total, crude, products}}, companions)."""
    text = re.sub(r"<script.*?</script>", " ", page, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text))
    # The supplement carries its OWN release date, distinct from the parent
    # STEO banner at the top of the page. Conflating the two was a real error
    # caught by the rubric on 2026-09-17; anchor on the supplement heading.
    m = re.search(r"Global Energy Security Data Supplements\s+Release Date:\s*([A-Z][a-z]+ \d{1,2}, \d{4})", text)
    if not m:
        raise Fail("could not find the supplement's own release date (page structure changed?)")
    release = datetime.datetime.strptime(m.group(1), "%B %d, %Y").date().isoformat()

    rows = _rows(page)
    t4 = page.find("Table 4.")
    if t4 < 0:
        raise Fail("could not locate Table 4")
    total, off = _find_row(rows, t4, "Total oil flows through the Strait of Hormuz")
    crude, off2 = _find_row(rows, t4, "Crude oil and condensate", after=off)
    products, _ = _find_row(rows, t4, "Petroleum products", after=off2)
    if not (set(total) == set(crude) == set(products)):
        raise Fail("Table 4 rows disagree on which quarters they cover")
    hormuz = {p: {"total": total[p], "crude": crude[p], "products": products[p]} for p in total}

    companions = {}
    t2 = page.find("Table 2.")
    for key, label in [
        ("malacca", "Strait of Malacca"),
        ("bab_el_mandeb", "Bab el-Mandeb"),
        ("danish_straits", "Danish Straits"),
        ("turkish_straits", "Turkish Straits"),
        ("panama_canal", "Panama Canal"),
        ("world_total_oil_supply", "World total oil supply"),
    ]:
        try:
            companions[key], _ = _find_row(rows, t2, label) if t2 >= 0 else (None, None)
        except Fail:
            companions[key] = None  # diagnostic for the regime detector, not load-bearing
    return release, hormuz, companions


# --------------------------------------------------------------------------
# The model
# --------------------------------------------------------------------------

def quarter_gpci(gpci, label):
    months = quarter_info(label)[2]
    if not all(m in gpci for m in months):
        return None
    return sum(gpci[m] for m in months) / 3


def is_disrupted_step(prev, cur):
    return abs(cur / prev - 1) > REGIME_THRESHOLD


def backtest(series, gpci):
    """One-quarter-ahead back-test of the estimator, as it could actually run.

    For each target quarter T with anchor A = the quarter before it, the live
    model is only ever unsuppressed from A's publication (~6 weeks after A
    ends, i.e. mid-way through T's second month) to 92 days after A ends. In
    that window the newest GPCI month is T's first month, then T's second.
    So each target is scored at those two months -- not with hindsight GPCI
    for the whole of T.
    """
    rows = []
    for i in range(1, len(series)):
        a, t = series[i - 1], series[i]
        ga = quarter_gpci(gpci, a["period"])
        if ga is None:
            continue
        ratio = a["total_oil"] / ga
        disrupted = is_disrupted_step(a["total_oil"], t["total_oil"]) or (
            i >= 2 and is_disrupted_step(series[i - 2]["total_oil"], a["total_oil"]))
        tm = quarter_info(t["period"])[2]
        for m in tm[:2]:
            if m not in gpci:
                continue
            pred = ratio * gpci[m]
            rows.append({
                "target": t["period"], "anchor": a["period"], "gpci_month": m,
                "predicted": round(pred, 2), "actual": t["total_oil"],
                "error_pct": round((pred / t["total_oil"] - 1) * 100, 1),
                "persistence_error_pct": round((a["total_oil"] / t["total_oil"] - 1) * 100, 1),
                "regime": "disrupted" if disrupted else "calm",
            })
    return rows


def band_parameters(bt):
    dis = [r for r in bt if r["regime"] == "disrupted"]
    calm = [r for r in bt if r["regime"] == "calm"]
    if not dis:
        raise Fail("no disrupted-regime back-test history; cannot size a disrupted band")
    k = max(max(r["predicted"] / r["actual"], r["actual"] / r["predicted"]) for r in dis)
    calm_worst = max((abs(r["error_pct"]) / 100 for r in calm), default=0.0)
    return round(k, 3), round(max(CALM_FLOOR, 1.5 * calm_worst), 3)


# --------------------------------------------------------------------------
# v2 band-gate (methodology.md section 88, CEO methodology decision
# 2026-11-23) -- see the module docstring's "The band-gate (v2...)" section.
# --------------------------------------------------------------------------

def load_signal_state(path=SIGNAL_STATE_PATH):
    """Read company-memory/signal-state.json, Research's current confirmed-
    signal determination (updated at most once per weekly research cycle,
    never computed live against a news feed by this job -- methodology.md
    section 88.9). Returns a dict with at least "gate_active" (bool) and
    "direction" ("rising" | "declining" | "none"), plus the section 99.13
    bounded-reversion fields "trigger_date" (ISO date string or None),
    "reversion_threshold_days" (int or None) and
    "corroboration_opposite_direction" (bool, default False).

    FAILS SAFE, NEVER LOUD: a missing file (nothing recorded yet), a
    malformed file, or a non-bool "gate_active" all default to the gate
    being OFF (v1's existing one-sided band, unchanged) rather than
    crashing the daily refresh job over an internal hand-off file that is
    not part of the published data pipeline's own required inputs (EIA/
    GPCI). This mirrors the same "never publish on a failure" discipline
    the rest of this module uses for EIA/GPCI, inverted: here, a failure
    means fall back to the pre-v2 behaviour, not stop publishing.
    """
    default = {"gate_active": False, "direction": "none", "reason": None, "source_entries": [],
               "trigger_date": None, "reversion_threshold_days": None,
               "corroboration_opposite_direction": False}
    try:
        with open(path) as f:
            state = json.load(f)
        if not isinstance(state, dict) or not isinstance(state.get("gate_active"), bool):
            raise ValueError("signal-state.json missing a boolean 'gate_active'")
        state.setdefault("direction", "none")
        state.setdefault("reason", None)
        state.setdefault("source_entries", [])
        # methodology.md section 99.13 fields. Older signal-state.json files
        # (pre-99.13) won't have these -- default to "not yet eligible"
        # (None/False) rather than raising, same fail-safe spirit as the
        # rest of this function.
        state.setdefault("trigger_date", None)
        state.setdefault("reversion_threshold_days", None)
        state.setdefault("corroboration_opposite_direction", False)
        return state
    except FileNotFoundError:
        print("signal-state.json not found at %s -- v2 band-gate defaults OFF (v1 behaviour)" % path)
        return default
    except Exception as exc:
        print("signal-state.json malformed (%s: %s) -- v2 band-gate defaults OFF (v1 behaviour)"
              % (type(exc).__name__, exc))
        return default


def reversion_days_stale(trigger_date, today):
    """Days between the band-gate's triggering reading and `today`
    (methodology.md section 99.13's first reversion condition).
    `trigger_date` may be a datetime.date or an ISO 'YYYY-MM-DD' string
    (as stored in signal-state.json); `today` is a datetime.date.
    """
    if isinstance(trigger_date, str):
        trigger_date = datetime.date.fromisoformat(trigger_date)
    return (today - trigger_date).days


def reversion_conditions_met(signal_state, today):
    """Whether BOTH of methodology.md section 99.13's bounded band-gate
    reversion conditions are met as of `today`:

      1. the triggering reading (signal_state["trigger_date"]) is more than
         signal_state["reversion_threshold_days"] days stale, and
      2. signal_state["corroboration_opposite_direction"] is True (an
         already-used corroborating source still shows the opposite-of-
         trigger direction).

    Returns (stale_days, threshold_met, corroboration_met, both_met).
    `stale_days` is None if `trigger_date` is missing. A missing
    `trigger_date` or `reversion_threshold_days` makes `threshold_met`
    (and so `both_met`) False rather than raising: this is a detection-only
    computation (see the module docstring's "bounded reversion rule"
    section) and must fail toward "not yet eligible", never toward
    crashing the run or toward treating absence as eligibility.
    """
    trigger_date = signal_state.get("trigger_date")
    threshold = signal_state.get("reversion_threshold_days")
    corroboration_met = bool(signal_state.get("corroboration_opposite_direction"))
    if not trigger_date or not threshold:
        return None, False, corroboration_met, False
    stale_days = reversion_days_stale(trigger_date, today)
    threshold_met = stale_days > threshold
    return stale_days, threshold_met, corroboration_met, (threshold_met and corroboration_met)


def gate_fires(signal_state, phase, regime, horizon, today=None):
    """Whether v2's band-gate is active THIS run: Research's recorded signal
    is active AND points opposite the CURRENT phase AND we are in a
    disrupted or extrapolated (States B/C, forced disrupted-shape) regime --
    methodology.md section 88.5 ("scoped to disrupted/extrapolated only").
    Recomputing the "opposite the current phase" check here (rather than
    trusting signal-state.json's own "direction" field blindly) means a
    phase flip between Research's weekly updates to that file cannot
    silently misfire the gate in the wrong direction.

    `today` (a datetime.date; optional only for callers that don't care
    about the reversion check, e.g. older tests) additionally triggers the
    section 99.13 bounded-reversion check: if BOTH reversion conditions
    (see reversion_conditions_met()) are met, this prints a loud banner so
    the CEO notices and decides whether to publish the reversion. It NEVER
    changes the return value based on that check -- the gate's ON/OFF
    decision for this run is, exactly as before 99.13, decided solely by
    signal_state["gate_active"]/["direction"] and the current phase/regime/
    horizon. See the module docstring's "bounded reversion rule" section.
    """
    if not signal_state.get("gate_active"):
        return False
    opposite = {"rising": "declining", "falling": "rising"}.get(phase)
    if signal_state.get("direction") != opposite:
        return False
    active_this_run = regime == "disrupted" or horizon > MAX_HORIZON_DAYS
    if active_this_run and today is not None:
        stale_days, threshold_met, corroboration_met, both_met = reversion_conditions_met(signal_state, today)
        if both_met:
            print("=" * 78)
            print("BAND-GATE REVERSION ELIGIBLE (methodology.md section 99.13): trigger "
                  "reading is %s days stale (> %s threshold) AND the corroborating source "
                  "still shows the opposite-of-trigger direction. BOTH bounded-reversion "
                  "conditions are now met." % (stale_days, signal_state.get("reversion_threshold_days")))
            print("This script does NOT auto-revert the gate -- signal-state.json still says "
                  "gate_active=true, so the band stays gated THIS run. The CEO must decide "
                  "whether to publish the reversion (PR + rubric + decisions-log entry), per "
                  "GOVERNANCE.md's methodology-authority rules.")
            print("=" * 78)
    return active_this_run


def apply_band_gate(lo, hi, point_raw, k, active):
    """v2's band-gate (methodology.md section 88.5/88.10): when `active`,
    widen the one-sided band (lo, hi) to be a superset of the two-sided
    [point_raw/k, point_raw*k], using min()/max() rather than overwriting
    outright -- this GUARANTEES the "only ever widens, never narrows"
    property by construction, rather than relying on an algebraic claim
    about where `persistence` happens to sit relative to point/k and
    point*k. For every case measured so far (methodology.md 88.6/88.7) this
    produces exactly [point_raw/k, point_raw*k], since persistence does sit
    inside that range -- but the min/max form stays safe even if a future
    case breaks that pattern.

    Returns (new_lo, new_hi, widened) where `widened` is True iff the gate
    actually changed either bound (so callers can tell "gate was active"
    from "gate changed the published numbers" -- they are usually, but not
    provably always, the same thing with this construction).
    """
    if not active:
        return lo, hi, False
    new_lo, new_hi = min(lo, point_raw / k), max(hi, point_raw * k)
    return new_lo, new_hi, (new_lo, new_hi) != (lo, hi)


def append_shadow_prediction(record, path=SHADOW_LOG_PATH):
    """Append one JSON Lines record to company-memory/shadow-predictions.jsonl
    (methodology.md section 88.9). Append-only, idempotent by `for_date`:
    if a line for this for_date already exists, this does nothing -- past
    lines are NEVER rewritten, the same discipline site/data/history.json
    already uses (scripts/generate_history.upsert), so a same-day re-run of
    this job does not duplicate or mutate a frozen shadow record.
    """
    for_date = record["for_date"]
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    existing = json.loads(line)
                except ValueError:
                    continue
                if existing.get("for_date") == for_date:
                    return False
    with open(path, "a") as f:
        f.write(json.dumps(record) + "\n")
    return True


def classify(series, companions):
    """Regime detector v2 -- methodology.md section 5 (quarterly, by period)."""
    a, b = series[-2], series[-1]
    h = (b["total_oil"] / a["total_oil"] - 1) * 100
    if abs(h) <= REGIME_THRESHOLD * 100:
        return "calm", h, None
    keys = ("danish_straits", "turkish_straits", "panama_canal")
    if not all(companions.get(k) and a["period"] in companions[k] and b["period"] in companions[k] for k in keys):
        return "disrupted", h, None
    ca = sum(companions[k][a["period"]] for k in keys)
    cb = sum(companions[k][b["period"]] for k in keys)
    c = (cb / ca - 1) * 100
    if abs(c) < REGIME_THRESHOLD * 100 and abs(h - c) > 20:
        return "disrupted", h, "local"
    return "disrupted", h, "systemic"


# --------------------------------------------------------------------------
# "What changed and why" (backlog.md G5 follow-up, okrs.md G5), and its
# weekly-grain extension (growth-plan.md section 10, 77th-cycle G3 action).
#
# Both build_change_note() (day-over-day) and build_weekly_change_note()
# (week-over-week, against the history.json entry from exactly 7 days
# earlier) compare a pair of published entries and decide what, if
# anything, can be honestly said about why the figure moved. That decision
# -- what counts as an honest attributable cause -- lives in exactly one
# place, _attribute_point_change(), plus one shared band-only-change
# helper, _describe_band_change() (backlog.md "band-gate v2" gap (1): even
# on a day/week the point estimate itself did not move, the band-gate
# (methodology.md section 88) can still change the published RANGE by
# activating or deactivating, and the two callers below must say so rather
# than silently reporting "no change"). Neither helper is reused by
# anything that invents a cause outside model['estimator'] or the
# compared entry's own recorded fields -- no news, no geopolitics.
# --------------------------------------------------------------------------

def _attribute_point_change(headline, estr, anchor_period, prev_entry):
    """Shared cause-attribution logic for a point-estimate change between
    `estr` (today's model['estimator']) and `prev_entry` (the earlier
    history.json row being compared against -- yesterday's for the daily
    note, 7-days-ago's for the weekly note). Only ever cites a cause
    already recorded in one of those two places (an anchor-quarter
    re-anchor, a revised transit-share ratio, or a revised/new GPCI
    production figure); falls back to an honest "we don't have enough
    detail recorded" sentence otherwise. `headline` is the already-built
    lead sentence describing the move (the one piece that legitimately
    differs between the daily and weekly callers' wording).
    """
    prev_anchor = prev_entry.get("anchor_period")
    prev_transit_share = prev_entry.get("transit_share")
    cur_transit_share = estr.get("transit_share")
    prev_gpci_month = prev_entry.get("gpci_latest_month")
    cur_gpci_month = estr.get("gpci_latest_month")
    prev_gpci = prev_entry.get("gpci_latest")
    cur_gpci = estr.get("gpci_latest")

    if prev_anchor and anchor_period and prev_anchor != anchor_period:
        return ("%s because our anchor quarter updated: EIA published new Strait "
                "of Hormuz figures and the anchor moved from %s to %s, which "
                "resets the transit-share ratio (anchor Hormuz volume &divide; "
                "anchor Gulf production) the model multiplies by." % (
                    headline, period_words(prev_anchor), period_words(anchor_period)))

    if (prev_transit_share is not None and cur_transit_share is not None
            and prev_transit_share != cur_transit_share):
        return ("%s. Our anchor quarter (%s) is still the same quarter, but EIA "
                "revised the published Hormuz figure for it, which changed the "
                "transit-share ratio the model multiplies by." % (headline, period_words(anchor_period)))

    if (prev_gpci_month and cur_gpci_month and prev_gpci is not None and cur_gpci is not None
            and (prev_gpci_month != cur_gpci_month or prev_gpci != cur_gpci)):
        gpci_dir = "higher" if cur_gpci > prev_gpci else "lower"
        if cur_gpci_month != prev_gpci_month:
            gpci_clause = (
                "what moved is the latest Gulf producer crude output figure (GPCI) "
                "the model tracks: a new month, %s, is now the latest observed, at "
                "%.2f million b/d, %s than %s's %.2f." % (
                    month_words(cur_gpci_month), cur_gpci, gpci_dir, month_words(prev_gpci_month), prev_gpci))
        else:
            gpci_clause = (
                "what moved is the latest Gulf producer crude output figure (GPCI) "
                "the model tracks: %s's figure was revised from %.2f to %.2f million "
                "b/d, %s than before." % (month_words(cur_gpci_month), prev_gpci, cur_gpci, gpci_dir))
        return "%s. The anchor quarter (%s) and its transit-share ratio are unchanged; %s" % (
            headline, period_words(anchor_period), gpci_clause)

    if (prev_transit_share is not None and cur_transit_share is not None
            and prev_gpci_month and cur_gpci_month and prev_gpci is not None and cur_gpci is not None):
        return ("%s. Our recorded anchor, transit-share ratio and latest GPCI "
                "figure driving the point are all unchanged from the figure we are "
                "comparing against, to the precision we store them, so this is a "
                "small move at a rounding boundary." % headline)

    return ("%s. Our anchor quarter (%s) is unchanged since the figure we are "
            "comparing against (%s); we do not have enough detail recorded from "
            "that comparison to say more precisely what moved it." % (
                headline, period_words(anchor_period), prev_entry.get("for_date", "that run")))


def _describe_band_change(cur_low, cur_high, prev_low, prev_high, gate_now, gate_then):
    """Band-gate v2 gap (1), backlog.md: when the POINT estimate is
    unchanged but the published RANGE moved, say so rather than reporting
    "no change" -- the band-gate (methodology.md section 88) can widen or
    narrow the range back with the point held fixed. Returns None if the
    band is unchanged to the precision we publish it (one decimal place,
    the same rounding build_change_note()/the page itself use), so callers
    can fall through to their own ordinary "no change" sentence.

    Only ever cites the band-gate specifically as a cause when its own
    recorded active/inactive state (model['estimator']['band_gate']['active']
    today, the persisted 'band_gate_active' field on the comparison entry)
    actually flipped between the two entries being compared -- the same
    guilty-until-checked discipline as build_change_note()'s point-cause
    attribution. If the gate's recorded state did NOT flip but the band
    still moved (e.g. a revised back-tested miss factor k), this falls back
    to an honest neutral sentence rather than guessing at the band-gate as
    a cause it cannot support.
    """
    if cur_low is None or cur_high is None or prev_low is None or prev_high is None:
        return None
    cur_low, cur_high = round(cur_low, 1), round(cur_high, 1)
    prev_low, prev_high = round(prev_low, 1), round(prev_high, 1)
    if cur_low == prev_low and cur_high == prev_high:
        return None

    band_desc = ("The point estimate itself did not change, but the published "
                 "range moved: from %.1f&ndash;%.1f to %.1f&ndash;%.1f million barrels "
                 "per day." % (prev_low, prev_high, cur_low, cur_high))
    if gate_now and not gate_then:
        return ("%s This is the band-gate (methodology.md section 88) activating: a "
                "confirmed primary signal is now recorded as pointing opposite the "
                "model's current phase, which widens the range to the two-sided form "
                "regardless of the point." % band_desc)
    if gate_then and not gate_now:
        return ("%s This is the band-gate (methodology.md section 88) deactivating: "
                "the confirmed primary signal that had widened the range is no longer "
                "recorded as active, so the range reverts to its usual one-sided form." % band_desc)
    return ("%s We do not have a specific recorded cause for this change in our own "
            "data (the band-gate's own recorded state is unchanged between the two), "
            "so we are not attributing it further." % band_desc)


def build_change_note(est, model, prev_entry):
    """A short, honest, plain-language sentence about how today's published
    figure compares to the previous one, and -- only when we can actually
    show it from data already in hormuz.json (model['estimator']) plus the
    previously published row in history.json -- why.

    Never invents a cause outside the model's own cleared inputs: no news,
    no geopolitics, nothing not already in model['estimator']. When we
    cannot honestly attribute the move to a specific recorded input (first
    day, suppressed either side, or the recorded fields don't explain it),
    this falls back to a neutral sentence rather than guessing. Also
    detects a band-only change (see _describe_band_change()) on a day the
    point is unchanged but the band-gate moved the published range.
    """
    estr = model.get("estimator", {})
    anchor_period = est.get("anchor_period")
    point = est.get("point")
    gate_now = bool((estr.get("band_gate") or {}).get("active"))

    if prev_entry is None:
        return ("This is the first estimate in our published history, so there "
                "is nothing yet to compare it to.")

    if est.get("suppressed") or point is None:
        return ("We are not publishing a point estimate today, so there is no "
                "day-over-day change to describe &mdash; see above for why.")

    prev_point = prev_entry.get("point")
    if prev_entry.get("suppressed") or prev_point is None:
        return ("The previous day has no published estimate to compare against "
                "(it fell past our tested horizon on %s), so we are not "
                "describing a change here." % prev_entry.get("for_date", "the prior day"))

    if round(prev_point, 1) == round(point, 1):
        band_note = _describe_band_change(
            est.get("band_low"), est.get("band_high"),
            prev_entry.get("band_low"), prev_entry.get("band_high"),
            gate_now, bool(prev_entry.get("band_gate_active")))
        if band_note:
            return band_note
        return ("No change since our %s estimate: still %.1f million barrels "
                "per day." % (prev_entry["for_date"], point))

    direction = "rose" if point > prev_point else "fell"
    headline = "The estimate %s from %.1f to %.1f million barrels per day" % (direction, prev_point, point)
    return _attribute_point_change(headline, estr, anchor_period, prev_entry)


def build_weekly_change_note(est, model, history, for_date):
    """The same "what changed and why" comparison as build_change_note(),
    but against the history.json entry from exactly 7 days before
    `for_date` instead of the previous day -- growth-plan.md section 10
    (77th-cycle G3 growth action). Reuses the exact same honest
    attribution logic (_attribute_point_change(), _describe_band_change())
    build_change_note() uses, so there is exactly one place deciding what
    counts as an honest attributable cause for either cadence.

    `history` is the full history.json doc (as returned by
    generate_history.load_history()); `for_date` is today's published
    estimate's date (a datetime.date). Falls back to an honest "not enough
    history yet" sentence when no entry exists for exactly 7 days back
    (early in the series), the same shape as build_change_note()'s
    first-estimate-ever fallback.
    """
    week_ago = for_date - datetime.timedelta(days=7)
    week_ago_str = week_ago.isoformat()
    week_entry = next((e for e in history.get("entries", []) if e.get("for_date") == week_ago_str), None)

    estr = model.get("estimator", {})
    anchor_period = est.get("anchor_period")
    point = est.get("point")
    gate_now = bool((estr.get("band_gate") or {}).get("active"))

    if week_entry is None:
        return ("We do not yet have a published estimate from exactly 7 days ago "
                "(%s) to compare against, so there is no weekly change to describe "
                "yet &mdash; this starts showing once our history is at least a "
                "week deep." % week_ago_str)

    if est.get("suppressed") or point is None:
        return ("We are not publishing a point estimate today, so there is no "
                "week-over-week change to describe &mdash; see above for why.")

    week_point = week_entry.get("point")
    if week_entry.get("suppressed") or week_point is None:
        return ("The estimate from 7 days ago (%s) was not published (it fell past "
                "our tested horizon then), so we are not describing a weekly change "
                "here." % week_ago_str)

    if round(week_point, 1) == round(point, 1):
        band_note = _describe_band_change(
            est.get("band_low"), est.get("band_high"),
            week_entry.get("band_low"), week_entry.get("band_high"),
            gate_now, bool(week_entry.get("band_gate_active")))
        if band_note:
            return "Over the past week (since %s): %s" % (week_ago_str, band_note)
        return ("No change over the past week: our estimate for %s was %.1f million "
                "barrels per day and it is still %.1f today." % (week_ago_str, week_point, point))

    direction = "rose" if point > week_point else "fell"
    headline = ("Over the past week, the estimate %s from %.1f (our %s estimate) to "
                "%.1f million barrels per day today" % (direction, week_point, week_ago_str, point))
    return _attribute_point_change(headline, estr, anchor_period, week_entry)


# --------------------------------------------------------------------------
# Share-card description (G3 growth action, 2026-11-22): Open Graph/Twitter
# cards should show the estimate WITH its range and the word "estimate" --
# GOVERNANCE.md standing goals / rubric section 3.2. Previously these tags
# were static hand-written copy (see the comment this replaced in
# site/index.html) specifically because a hardcoded number would go stale
# exactly the way earlier hand-maintained copy did (critical-issues-log.md,
# 2026-09-18/19). Generating the text here, from the same `est` dict the
# on-page headline is built from, and rewriting it every run the same way
# GENERATED:estimate is rewritten, closes that gap without reintroducing the
# staleness risk: it can never show a number the page itself isn't also
# showing.
# --------------------------------------------------------------------------

def build_share_text(est, target):
    """Open Graph / Twitter description text: the live point estimate with
    its range, the word "estimate" (never "measurement"), and the date,
    built only from `est` (already in hormuz.json) and `target` (the date
    the estimate is for). Mirrors the honesty bar already enforced on the
    on-page headline (rubric section 1.6/3.2): always a range, always
    labelled an estimate, flagged when extrapolated past the tested
    horizon.
    """
    when = target.strftime("%-d %B %Y")
    text = ("Our model&rsquo;s estimate for %s: %s million barrels per day through "
            "the Strait of Hormuz, range %s to %s. A modelled estimate, not a live "
            "measurement, published with its range and method."
            % (when, est["point"], est["band_low"], est["band_high"]))
    if est.get("extrapolated"):
        text += " Currently extrapolated past our tested horizon &mdash; see why on the site."
    return text


# --------------------------------------------------------------------------
# Sitemap lastmod (backlog.md G3, 2026-11-18)
# --------------------------------------------------------------------------

def update_sitemap_lastmod(path, run_date, locs=SITEMAP_DAILY_LOCS):
    """Set <lastmod>run_date</lastmod> (YYYY-MM-DD) for each <url> in the
    sitemap whose <loc> is in `locs`, leaving every other <url> block (and
    the rest of the file) untouched.

    Idempotent and byte-stable: re-running with the same run_date on a file
    that already has it produces no change, so a same-day re-run of this
    script does not dirty the working tree just by touching the sitemap.
    """
    with open(path) as f:
        text = f.read()

    def _one_url(block):
        loc_m = re.search(r"<loc>(.*?)</loc>", block)
        if not loc_m or loc_m.group(1) not in locs:
            return block
        if re.search(r"<lastmod>.*?</lastmod>", block):
            return re.sub(r"<lastmod>.*?</lastmod>", "<lastmod>%s</lastmod>" % run_date, block)
        # No existing <lastmod>: insert one right after <loc>.
        return re.sub(r"(<loc>.*?</loc>\n)", r"\1    <lastmod>%s</lastmod>\n" % run_date, block, count=1)

    new_text = re.sub(r"<url>.*?</url>", lambda m: _one_url(m.group(0)), text, flags=re.S)
    if new_text != text:
        with open(path, "w") as f:
            f.write(new_text)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def merge_series(doc, hormuz, release):
    """Merge parsed quarters into doc['series'] by label. Returns (changed, new_quarter, prev_latest)."""
    by_period = {r["period"]: r for r in doc["series"]}
    prev_latest = doc["series"][-1]["period"]
    changed = release != doc["source"]["release_date"]
    for p, v in hormuz.items():
        start, end, _ = quarter_info(p)
        row = by_period.get(p)
        if row is None:
            row = {"period": p, "start": start.isoformat(), "end": end.isoformat()}
            by_period[p] = row
            changed = True
        if (row.get("total_oil"), row.get("crude_and_condensate"), row.get("products")) != (v["total"], v["crude"], v["products"]):
            changed = True
        row["total_oil"], row["crude_and_condensate"], row["products"] = v["total"], v["crude"], v["products"]
    doc["series"] = sorted(by_period.values(), key=lambda r: r["start"])
    latest_published = max(hormuz, key=lambda p: quarter_info(p)[0])
    if doc["series"][-1]["period"] != latest_published:
        raise Fail("merged series ends at %s but EIA's latest quarter is %s"
                   % (doc["series"][-1]["period"], latest_published))
    return changed, latest_published != prev_latest, prev_latest


def score_published_in_quarter(start, end, actual):
    """Score every published daily estimate whose `for_date` falls inside
    [start, end] (a landed quarter's own date range) against `actual`.

    Bug fix (methodology.md section 81.5): the previous version of this
    scorer compared the new quarter's date range only against
    `model["last_published"]` -- a single field holding whatever estimate
    was most recently published, which by the time any new quarter's EIA
    release lands (release lag is routinely 6-10 weeks past quarter-end) has
    always already moved past that quarter's own end date. That made
    `error_pct` structurally null on every real re-anchor. Scoring instead
    against every entry in site/data/history.json that actually falls
    inside the landed quarter's window lets days that were genuinely
    published *during* that quarter be scored for real.

    Returns (scored_list, last_entry_in_quarter_or_None), where scored_list
    is a list of {"for_date", "point", "band_low", "band_high", "error_pct",
    "band_captured"} dicts, sorted by for_date (oldest first).
    """
    history = historymod.load_history()
    start_s, end_s = start.isoformat(), end.isoformat()
    scored = []
    for e in history.get("entries", []):
        for_date = e.get("for_date")
        if not for_date or not (start_s <= for_date <= end_s):
            continue
        point = e.get("point")
        band_low, band_high = e.get("band_low"), e.get("band_high")
        scored.append({
            "for_date": for_date,
            "point": point,
            "band_low": band_low,
            "band_high": band_high,
            "error_pct": round((point / actual - 1) * 100, 1) if point and actual else None,
            "band_captured": (band_low <= actual <= band_high)
                if band_low is not None and band_high is not None else None,
        })
    scored.sort(key=lambda s: s["for_date"])
    return scored, (scored[-1] if scored else None)


def main(today=None, page=None, xlsx=None):
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    with open(DATA) as f:
        doc = json.load(f)
    model = doc["model"]

    page = page if page is not None else fetch(EIA_URL)
    release, hormuz, companions = parse_supplement(page)
    xlsx = xlsx if xlsx is not None else fetch(gpcimod.STEO_XLSX_URL, binary=True)
    try:
        gpci, last_hist, steo_label = gpcimod.parse_steo(xlsx)
    except gpcimod.GPCIError as exc:
        raise Fail("GPCI: %s" % exc)

    prev_anchor_value = doc["series"][-1]["total_oil"]
    changed, new_quarter, prev_latest = merge_series(doc, hormuz, release)
    series = doc["series"]
    anchor = series[-1]

    if changed:
        entry = {"scored_on": today.isoformat(), "release": release}
        if new_quarter:
            # Score what we actually published for the quarter that just
            # landed -- against every daily estimate in history.json whose
            # for_date falls inside that quarter's own window, not just the
            # single most-recently-published snapshot (methodology.md
            # section 81.5 bug fix; see score_published_in_quarter()).
            actual = anchor["total_oil"]
            start, end, _ = quarter_info(anchor["period"])
            scored_in_q, last_in_q = score_published_in_quarter(start, end, actual)
            entry.update({
                "quarter": anchor["period"],
                "new_actual": actual,
                "last_published_estimate": last_in_q,
                "error_pct": last_in_q["error_pct"] if last_in_q else None,
                "scored_during_quarter": scored_in_q,
                "persistence_counterfactual": prev_anchor_value,
                "persistence_error_pct": round((prev_anchor_value / actual - 1) * 100, 1) if actual else None,
                "note": "New quarter published; re-anchored and scored (methodology.md sections 3, 19 and 81.5).",
            })
            print("RE-ANCHORED on %s (EIA release %s)" % (anchor["period"], release))
            if scored_in_q:
                for s in scored_in_q:
                    print("    scored %s: point %.1f vs actual %.1f (%+.1f%%), band %.1f-%.1f (%s)"
                          % (s["for_date"], s["point"], actual, s["error_pct"],
                             s["band_low"], s["band_high"],
                             "captured" if s["band_captured"] else "missed"))
            else:
                print("    no published estimate fell inside %s's window (%s to %s) to score"
                      % (anchor["period"], start.isoformat(), end.isoformat()))
        else:
            entry["note"] = "EIA revised the published series or re-released it; re-read, no new quarter to score."
            print("EIA series revised/re-released (%s)" % release)
        model.setdefault("scored_errors", []).append(entry)
        doc["source"]["release_date"] = release
        doc["source"]["attribution"] = (
            "Source: U.S. Energy Information Administration, Global Energy Security Data, released %s. "
            "EIA volumes are based on Vortexa tanker tracking data with additional EIA analysis."
            % datetime.date.fromisoformat(release).strftime("%-d %B %Y"))

    doc["retrieved_utc"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Companion chokepoints, aligned to our periods (diagnostic only).
    comp_out = {}
    for k, v in companions.items():
        if v:
            comp_out[k] = [v.get(r["period"]) for r in series]
    if comp_out:
        model["companion_series"] = comp_out

    regime, qoq, kind = classify(series, companions)
    model["regime"], model["regime_kind"], model["regime_qoq_pct"] = regime, kind, round(qoq, 1)

    # --- the estimator -----------------------------------------------------
    g_anchor = quarter_gpci(gpci, anchor["period"])
    if g_anchor is None:
        raise Fail("GPCI history does not yet cover all of anchor quarter %s" % anchor["period"])
    if last_hist < quarter_info(anchor["period"])[2][-1]:
        raise Fail("newest GPCI month %s predates the end of the anchor quarter" % last_hist)
    g_latest = gpci[last_hist]
    ratio = anchor["total_oil"] / g_anchor

    bt = backtest(series, gpci)
    k, calm_half = band_parameters(bt)

    target = today - datetime.timedelta(days=1)
    anchor_end = datetime.date.fromisoformat(anchor["end"])
    horizon = (target - anchor_end).days
    gpci_age = (target - month_end(last_hist)).days
    # methodology.md section 39.7: this guard must run unconditionally, not
    # just within the tested horizon. States B/C (below) publish point_raw --
    # built from g_latest -- past the horizon too, so a stale GPCI month must
    # block publication there exactly as it already does in the normal
    # state; two separate staleness clocks (stale anchor quarter vs. stale
    # GPCI month) are kept independent on purpose (section 39.5).
    if gpci_age > MAX_GPCI_AGE_DAYS:
        raise Fail("newest GPCI month %s is %d days old for a %s estimate (limit %d); "
                   "production input stale" % (last_hist, gpci_age, target, MAX_GPCI_AGE_DAYS))

    point_raw = ratio * g_latest
    phase = "rising" if g_latest >= g_anchor else "falling"

    # v2 band-gate (methodology.md section 88, CEO methodology decision
    # 2026-11-23): read Research's current confirmed-signal determination
    # and decide, for THIS run, whether the gate fires. See gate_fires()'s
    # docstring for exactly what "fires" requires. `horizon` is already
    # known at this point (computed above); `regime` was set by classify()
    # earlier in main().
    signal_state = load_signal_state()
    gate_active = gate_fires(signal_state, phase, regime, horizon, today=today)
    if gate_active:
        print("BAND-GATE ACTIVE: %s" % signal_state.get("reason"))

    doc["production_source"] = {
        "publisher": "U.S. Energy Information Administration",
        "dataset": "Short-Term Energy Outlook",
        "table": "Table 3d. World Crude Oil Production (workbook STEO_m.xlsx, sheet 3dtab)",
        "url": gpcimod.STEO_XLSX_URL,
        "release": steo_label,
        "last_historical_month": last_hist,
        "cadence": "monthly",
        "licence": "U.S. federal government work, public domain; free to use and distribute with acknowledgement",
        "series_used": gpcimod.GPCI_SERIES,
        "construction": "GPCI = crude oil production of Iran + Iraq + Kuwait + Saudi Arabia + Bahrain, history months only. "
                        "UAE and Qatar excluded (carried only as total liquids, a different variable); Oman excluded "
                        "(its export terminals are outside the strait). An index, not a measure of the strait.",
    }
    model["estimator"] = {
        "name": "GPCI transit-share estimator (option C, critical issue #9)",
        "formula": "estimate = (Hormuz total oil in anchor quarter / GPCI averaged over anchor quarter) x GPCI in latest history month",
        "anchor_period": anchor["period"],
        "anchor_total_oil": anchor["total_oil"],
        "gpci_anchor_quarter": round(g_anchor, 2),
        "transit_share": round(ratio, 4),
        "gpci_latest_month": last_hist,
        "gpci_latest": round(g_latest, 2),
        "production_since_anchor": phase,
        "band_rule": "calm: point +/- max(3%, 1.5 x worst calm back-test miss). disrupted: between persistence (anchor "
                     "volume unchanged) and the estimator's worst measured disrupted miss (factor k) in the direction "
                     "production has moved since the anchor quarter. v2 band-gate (methodology.md section 88): if a "
                     "confirmed primary tier-2 signal (never PortWatch/tier-3) points opposite that direction, the "
                     "disrupted/extrapolated band widens to the two-sided [point/k, point*k] -- same k, never narrower.",
        "k_disrupted": k,
        "calm_halfwidth": calm_half,
        "backtest": bt,
        # v2 band-gate (methodology.md section 88.5/88.9/88.10): whether a
        # confirmed primary tier-2 signal (never PortWatch/tier-3) is
        # pointing opposite the current phase, widening the disrupted/
        # extrapolated band to two-sided this run. Recorded here, in the
        # same transparent spot as the rest of the estimator's working, so
        # the live data feed always shows why the band is the shape it is.
        "band_gate": {
            "active": gate_active,
            "direction": signal_state.get("direction"),
            "reason": signal_state.get("reason") if gate_active else None,
            "source_entries": signal_state.get("source_entries", []) if gate_active else [],
        },
    }
    model["shape_function"] = ("GPCI transit-share: the strait is assumed to carry the same share of Gulf producer crude "
                               "output (GPCI) as in the latest published quarter; the estimate moves monthly with GPCI. "
                               "Replaced persistence on 2026-09-23 (methodology.md section 19).")
    # Regenerated every run, same as shape_function above, so this description can never drift out of
    # sync with the actual horizon behaviour the way the old hand-written copy did: it described the
    # pre-2026-10-08 "suppress to null past the horizon" behaviour, which section 39 (below) retired.
    model["staleness_note"] = (
        "Regenerated daily by scripts/refresh_estimate.py (GitHub Actions). The job re-fetches both EIA "
        "sources, re-dates the estimate, recomputes point and band from the GPCI transit-share estimator "
        "and its own back-test, re-anchors on each new EIA quarter and scores the estimate it had "
        "published for that quarter against the measured figure (and against persistence). It fails "
        "loudly and publishes nothing if either fetch or parse fails, if GPCI does not cover the whole "
        "anchor quarter, or if the newest GPCI month is more than %d days old -- checked on every run, "
        "at any horizon (methodology.md section 39.7). Up to %d days past the anchor's coverage end, the "
        "band is the back-tested one. Past %d days it widens geometrically (methodology.md section 39) "
        "rather than suppressing the estimate to null; past %d days (double the tested horizon) the band "
        "stops widening but the point keeps tracking the latest GPCI month, and EIA's own release is "
        "flagged as unusually overdue." % (MAX_GPCI_AGE_DAYS, MAX_HORIZON_DAYS, MAX_HORIZON_DAYS, EXTRAPOLATION_CAP_DAYS))

    est = model["estimate"]
    est["for_date"] = target.isoformat()
    est["anchor_period"] = anchor["period"]
    est["anchor_value"] = anchor["total_oil"]
    est["horizon_days"] = horizon
    est["max_horizon_days"] = MAX_HORIZON_DAYS

    if horizon > MAX_HORIZON_DAYS:
        # methodology.md section 39 (owner directive 2026-10-08, "Always show
        # a current estimate"): past the tested horizon we no longer
        # suppress to null. We keep publishing point_raw (already tracking
        # GPCI monthly, see module docstring) and widen only the band, via a
        # geometric extension of the already-validated disrupted-regime miss
        # factor k -- forced into the disrupted-regime band *shape*
        # regardless of what classify() says the live regime is (39.3).
        extra = min((horizon - MAX_HORIZON_DAYS) / MAX_HORIZON_DAYS, 1.0)  # capped at 184 days (39.5)
        k_ext = k ** (1 + extra)
        state = "B" if horizon <= EXTRAPOLATION_CAP_DAYS else "C"
        point = round(point_raw, 1)
        if phase == "rising":
            lo, hi = anchor["total_oil"], point_raw * k_ext
        else:
            lo, hi = point_raw / k_ext, anchor["total_oil"]
        v1_lo, v1_hi = lo, hi
        # v2 band-gate (methodology.md section 88): States B/C already force
        # a disrupted-shaped band regardless of classify()'s own live
        # regime read (section 39.3), so the gate applies here on exactly
        # the same "disrupted-or-extrapolated" terms as the normal branch
        # below. Uses the SAME base k (not k_ext) per the gate's own design
        # (no new fitted parameter); apply_band_gate()'s min/max form means
        # this can only widen what's already here, never narrow it, even
        # though k_ext >= k makes the extrapolated one-sided band already
        # wider than the plain-k two-sided target on one side.
        lo, hi, gated = apply_band_gate(lo, hi, point_raw, k, gate_active)
        est["suppressed"] = False
        est["extrapolated"] = state
        est["point"] = point
        est["band_low"] = round(lo, 1)
        est["band_high"] = round(hi, 1)
        # No production-context block in States B/C (G1's "give readers
        # *something*" rationale no longer applies -- there is now a real,
        # if wide, figure): matches the normal state's empty markers.
        production_html = '<!-- GENERATED:production_context -->\n  <!-- /GENERATED:production_context -->\n'
        next_anchor = next_quarter_label(anchor["period"])
        gate_clause = (
            " Band-gate active (methodology.md section 88): a confirmed primary signal -- %s -- "
            "points the opposite way, so the range is also widened on the other side, to "
            "[point/k, point*k] = [%.1f, %.1f], using the same k; this never narrows the range, "
            "only ever widens it." % (signal_state.get("reason"), point_raw / k, point_raw * k)
        ) if gated else ""
        gate_sentence = (
            " A confirmed primary signal also points the other way, which widens the range further, "
            "on both sides, rather than only in the extrapolation's own direction."
        ) if gated else ""
        if state == "B":
            est["band_basis"] = (
                "Extrapolated past the 92-day tested horizon (methodology.md section 39): forced "
                "disrupted-style band, widened geometrically from the back-tested miss factor "
                "k=%.3f via k_ext=k^(1+extra) with extra=%.3f (horizon %d days past the %s anchor), "
                "giving k_ext=%.3f, applied in the direction production has moved (%s) since the "
                "anchor quarter.%s" % (k, extra, horizon, anchor["period"], k_ext, phase, gate_clause))
            note = "This estimate is extrapolated past our tested horizon &mdash; see"
            block = (
                '    <p class="est-label">Our model&rsquo;s estimate for %s (UTC) &mdash; '
                'extrapolated past our tested range</p>\n'
                '    <p class="figure">%s</p>\n'
                '    <p class="unit">million barrels per day</p>\n'
                '    <p class="band">\n'
                '      Range <strong>%s</strong> to <strong>%s</strong>, wider than usual: we are\n'
                '      %d days past the last published quarter (%s), beyond the 92 days our\n'
                '      back-test covers.%s <a href="sources.html#range">Why?</a>\n'
                '    </p>\n' % (target.strftime("%A %-d %B %Y"), point, est["band_low"], est["band_high"],
                                horizon, period_words(anchor["period"]), gate_sentence)
            )
            print("EXTRAPOLATED STATE B (%d days past %d-day horizon, cap %d) -- point %s band %s-%s, k_ext=%.3f%s"
                  % (horizon, MAX_HORIZON_DAYS, EXTRAPOLATION_CAP_DAYS, point, est["band_low"], est["band_high"],
                     k_ext, ", GATED" if gated else ""))
        else:
            est["band_basis"] = (
                "Extrapolated past the 184-day cap (methodology.md section 39.5): forced disrupted-style "
                "band frozen at k_ext=k^2=%.3f (k=%.3f, extra held at 1.0); the band no longer widens, but "
                "the point keeps tracking the latest GPCI month (%s). Horizon is %d days past the %s "
                "anchor, more than double the 92-day tested window -- EIA's release is overdue.%s"
                % (k_ext, k, last_hist, horizon, anchor["period"], gate_clause))
            note = ("This estimate is extrapolated well past our tested horizon, with EIA&rsquo;s "
                    "release overdue &mdash; see")
            block = (
                '    <p class="est-label">Our model&rsquo;s estimate for %s (UTC) &mdash; extrapolated '
                'well past our tested range; EIA&rsquo;s release is overdue</p>\n'
                '    <p class="figure">%s</p>\n'
                '    <p class="unit">million barrels per day</p>\n'
                '    <p class="band">\n'
                '      Range <strong>%s</strong> to <strong>%s</strong>. We are more than double our\n'
                '      tested horizon past the last published quarter, so treat this as a best\n'
                '      available guess, not a validated estimate.%s <a href="sources.html#range">Why?</a>\n'
                '    </p>\n' % (target.strftime("%A %-d %B %Y"), point, est["band_low"], est["band_high"], gate_sentence)
            )
            print("EXTRAPOLATED STATE C (%d days past %d-day horizon, cap %d) -- point %s band %s-%s, k_ext=%.3f; "
                  "EIA release overdue%s" % (horizon, MAX_HORIZON_DAYS, EXTRAPOLATION_CAP_DAYS,
                                           point, est["band_low"], est["band_high"], k_ext, ", GATED" if gated else ""))
        model["last_published"] = {"for_date": target.isoformat(), "point": point,
                                   "band_low": est["band_low"], "band_high": est["band_high"],
                                   "anchor_period": anchor["period"], "method": "gpci-transit-share",
                                   "extrapolated": state}
    else:
        point = round(point_raw, 1)
        gated = False
        if regime == "calm":
            # v2's band-gate is explicitly scoped to disrupted/extrapolated
            # regimes only (methodology.md section 88.5/88.6's back-test
            # table): a calm regime's band is already the tightest,
            # symmetric, back-tested shape, so the gate never applies here
            # regardless of what signal-state.json/gate_active says.
            lo, hi = point_raw * (1 - calm_half), point_raw * (1 + calm_half)
            v1_lo, v1_hi = lo, hi
            tail = ""
        elif phase == "rising":
            lo, hi = anchor["total_oil"], point_raw * k
            v1_lo, v1_hi = lo, hi
            lo, hi, gated = apply_band_gate(lo, hi, point_raw, k, gate_active)
            tail = (
                ("A confirmed signal points the other way, so the range is widened on both "
                 "sides rather than just the one side.\n      <a href=\"sources.html#range\">Why?</a>\n")
                if gated else
                ("The headline is more likely too low than too high.\n"
                 "      <a href=\"sources.html#range\">Why?</a>\n")
            )
        else:
            lo, hi = point_raw / k, anchor["total_oil"]
            v1_lo, v1_hi = lo, hi
            lo, hi, gated = apply_band_gate(lo, hi, point_raw, k, gate_active)
            tail = (
                ("A confirmed signal points the other way, so the range is widened on both "
                 "sides rather than just the one side.\n      <a href=\"sources.html#range\">Why?</a>\n")
                if gated else
                ("The headline is more likely too high than too low.\n"
                 "      <a href=\"sources.html#range\">Why?</a>\n")
            )
        est["suppressed"] = False
        # CEO pre-merge fix (30th cycle): the States B/C branch above is the
        # only place that sets this key. Without an explicit reset here, a
        # future re-anchor back into the normal (<=92 day) horizon would
        # leave a stale "B"/"C" tag on disk from the last extrapolated day,
        # mislabelling a normal, fully-backtested estimate as extrapolated
        # in hormuz.json and in the history/feed consumers that read it.
        est["extrapolated"] = None
        # No production-context block outside the suppressed state (G1):
        # the normal presentation is unchanged, only the suppressed one gains
        # this addition.
        production_html = '<!-- GENERATED:production_context -->\n  <!-- /GENERATED:production_context -->\n'
        note = ("The range is this wide because the strait is anything but steady right now\n"
                "    &mdash; see" if regime != "calm" else "See")
        est["point"] = point
        est["band_low"] = round(lo, 1)
        est["band_high"] = round(hi, 1)
        est["band_basis"] = (
            "Re-derived each run from the estimator's own one-quarter-ahead back-test (model.estimator.backtest). "
            + ("Calm regime: +/-%.1f%%." % (calm_half * 100) if regime == "calm" else
               "Disrupted regime, Gulf production %s since %s: from persistence (%.1f, the anchor volume unchanged) "
               "to the estimator's worst measured miss, factor k=%.3f, applied in the direction production moved."
               % (phase, anchor["period"], anchor["total_oil"], k)))
        if gated:
            est["band_basis"] += (
                " Band-gate active (methodology.md section 88): a confirmed primary signal -- %s -- points "
                "the opposite way, so the range widens to the two-sided [point/k, point*k] = [%.1f, %.1f] "
                "(same k) rather than the usual one-sided construction; this never narrows the range, only "
                "ever widens it." % (signal_state.get("reason"), point_raw / k, point_raw * k))
        model["last_published"] = {"for_date": target.isoformat(), "point": point,
                                   "band_low": est["band_low"], "band_high": est["band_high"],
                                   "anchor_period": anchor["period"], "method": "gpci-transit-share"}
        block = (
            '    <p class="est-label">Our model&rsquo;s estimate for %s (UTC)</p>\n'
            '    <p class="figure">%s</p>\n'
            '    <p class="unit">million barrels per day</p>\n'
            '    <p class="band">\n'
            '      Range <strong>%s</strong> to <strong>%s</strong>. '
            'Treat the range\n      as the answer. %s'
            '    </p>\n' % (target.strftime("%A %-d %B %Y"), point, est["band_low"], est["band_high"],
                            tail if tail else "\n")
        )
        if not tail:
            block = block.replace("as the answer. \n", "as the answer.\n")

    # G3 growth action, 2026-11-22: the share-card text, built the same way
    # for every state above (normal, State B, State C) since all three set
    # est["point"]/band_low/band_high/extrapolated before this point.
    share_desc = build_share_text(est, target)

    # v2 daily shadow-logging (methodology.md section 88.9, CEO methodology
    # decision 2026-11-23): one record per day, appended (never rewritten)
    # to company-memory/shadow-predictions.jsonl, so that whichever quarter
    # lands next can score v1's (pre-gate, one-sided) and v2's (what was
    # actually published, gate included) bands separately. v1.point and
    # v2.point are always equal, by design -- v2 never moves the point, only
    # the band (see the module docstring). Every state above (calm,
    # disrupted, State B, State C) sets v1_lo/v1_hi/gated before this point.
    append_shadow_prediction({
        "for_date": est["for_date"],
        "retrieved_utc": doc["retrieved_utc"],
        "anchor_period": est["anchor_period"],
        "anchor_value": est["anchor_value"],
        "regime": model.get("regime"),
        "regime_kind": model.get("regime_kind"),
        "phase": phase,
        "k_disrupted": k,
        "v1": {
            "point": est["point"],
            "band_low": round(v1_lo, 1),
            "band_high": round(v1_hi, 1),
            "extrapolated": est.get("extrapolated"),
        },
        "v2": {
            "point": est["point"],
            "band_low": est["band_low"],
            "band_high": est["band_high"],
            # "gate_active" here is whether Research's confirmed signal
            # condition held and was in scope this run (gate_fires()),
            # independent of whether it actually changed band_low/band_high
            # (that is visible by comparing this v2 block to v1 above --
            # apply_band_gate()'s min/max form means it is sometimes active
            # with no numeric effect, if the one-sided band already covered
            # the two-sided target on every side).
            "gate_active": gate_active,
            "gate_reason": signal_state.get("reason") if gate_active else None,
            "gate_source_entries": signal_state.get("source_entries", []) if gate_active else [],
        },
    })

    # G5 (backlog.md, 2026-09-23) -- append today's published estimate (or
    # its suppression) to the persistent history: site/data/history.json,
    # site/data/history.csv, site/feed.xml and the site/history.html table
    # and chart. Idempotent by for_date (scripts/generate_history.upsert),
    # so re-running for a date already recorded updates it in place instead
    # of duplicating it. This is a record of OUR OWN past outputs, never a
    # republished EIA series.
    history = historymod.load_history()
    # Captured BEFORE upsert (which mutates history in place) -- the most
    # recent entry strictly before today's date, i.e. what "yesterday"
    # actually published, not today's own (possibly re-run) row.
    prev_entry = next((e for e in reversed(history["entries"]) if e["for_date"] < est["for_date"]), None)
    # G5 follow-up (okrs.md, backlog.md 2026-09-28) -- a plain "what changed
    # and why" sentence. Computed from est/model['estimator'] (both already
    # in hormuz.json) plus prev_entry (history.json); never from anything
    # outside those two. See build_change_note()'s docstring.
    change_note = build_change_note(est, model, prev_entry)
    # growth-plan.md section 10 (77th-cycle G3 action) -- the weekly-grain
    # extension, computed from the SAME est/model plus the history.json
    # entry from exactly 7 days back (looked up inside the helper itself,
    # from `history` as it stands before this run's own upsert() below, so
    # "7 days ago" never resolves to today's own row). See
    # build_weekly_change_note()'s docstring.
    weekly_change_note = build_weekly_change_note(est, model, history, target)
    historymod.upsert(history, {
        "for_date": est["for_date"],
        "retrieved_utc": doc["retrieved_utc"],
        "point": est.get("point"),
        "band_low": est.get("band_low"),
        "band_high": est.get("band_high"),
        "band_basis": est.get("band_basis"),
        "anchor_period": est.get("anchor_period"),
        "method": None if est.get("suppressed") else "gpci-transit-share",
        "regime": model.get("regime"),
        "regime_kind": model.get("regime_kind"),
        "suppressed": bool(est.get("suppressed")),
        # methodology.md section 39 (owner directive 2026-10-08): "B" or "C"
        # when the point/band above are an extrapolation past the
        # back-tested horizon, None for a normal in-horizon estimate. Lets
        # history/feed/table consumers tell this apart from both the
        # backtested normal state and the retired null-suppressed state.
        "extrapolated": est.get("extrapolated"),
        "horizon_days": est.get("horizon_days"),
        # Recorded so a FUTURE run's change note can tell "new GPCI month
        # landed" apart from "EIA revised the anchor" apart from "nothing in
        # our recorded fields explains it" -- see build_change_note().
        "transit_share": model["estimator"].get("transit_share"),
        "gpci_latest_month": model["estimator"].get("gpci_latest_month"),
        "gpci_latest": model["estimator"].get("gpci_latest"),
        # Band-gate v2 gap (1), backlog.md: today's recorded gate state
        # (methodology.md section 88 -- whether a confirmed primary signal
        # condition fired and was in scope this run; see gate_fires()).
        # Persisted so a FUTURE run's change note (daily or weekly) can
        # tell "the gate activated/deactivated" apart from "the band moved
        # for some other, unrecorded reason" -- see _describe_band_change().
        # Entries from before this field existed simply lack it (read back
        # as None/False), which is correct: the gate did not exist yet.
        "band_gate_active": gate_active,
    })
    historymod.save_history(history)
    historymod.save_csv(history["entries"])
    historymod.save_feed(history["entries"])
    historymod.write_history_page(history["entries"])

    with open(PAGE) as f:
        pagetext = f.read()
    # IDEMPOTENT: re-running on an unchanged day must produce a byte-identical
    # file, otherwise the "nothing changed, publish nothing" guard never fires.
    new, n = re.subn(
        r"<!-- GENERATED:estimate -->.*?<!-- /GENERATED:estimate -->",
        lambda m: "<!-- GENERATED:estimate -->\n" + block + "  <!-- /GENERATED:estimate -->",
        pagetext, flags=re.S)
    if n != 1:
        raise Fail("could not find exactly one GENERATED:estimate block in index.html")
    # G1: production-context block, present only in the suppressed state
    # (production_html is the empty-marker pair otherwise). See backlog.md
    # "G1 -- Decide what the page shows past the horizon".
    new, n = re.subn(
        r"<!-- GENERATED:production_context -->.*?<!-- /GENERATED:production_context -->\n?",
        lambda m: production_html,
        new, flags=re.S)
    if n != 1:
        raise Fail("could not find exactly one GENERATED:production_context block in index.html")
    # The sentence under the block must agree with the block's state (suppressed /
    # disrupted / calm), so it is generated too (copy decided 2026-09-23 under the
    # CEO's publishing authority; draft: pending-copy/2026-09-19-suppressed-state-note.md).
    # Owner redesign 2026-11-16: the homepage shows only title, subtitle,
    # estimate and chart, so the note and change-note blocks are optional.
    # They are filled if their markers exist (0 or 1 allowed, never more).
    note_html = ('  <p class="note">\n    %s <a href="sources.html#how">how we get to a number</a>.\n  </p>\n' % note)
    new, n = re.subn(
        r"<!-- GENERATED:note -->.*?<!-- /GENERATED:note -->",
        lambda m: "<!-- GENERATED:note -->\n" + note_html + "  <!-- /GENERATED:note -->",
        new, flags=re.S)
    if n > 1:
        raise Fail("found more than one GENERATED:note block in index.html")

    # G5 follow-up: the "what changed and why" sentence computed above.
    change_note_html = '  <p class="change-note">\n    %s\n  </p>\n' % change_note
    new, n = re.subn(
        r"<!-- GENERATED:change_note -->.*?<!-- /GENERATED:change_note -->",
        lambda m: "<!-- GENERATED:change_note -->\n" + change_note_html + "  <!-- /GENERATED:change_note -->",
        new, flags=re.S)
    if n > 1:
        raise Fail("found more than one GENERATED:change_note block in index.html")
    # Since the 2026-11-16 redesign the change note lives on history.html.
    with open(historymod.HISTORY_PAGE) as f:
        histtext = f.read()
    histnew, n = re.subn(
        r"<!-- GENERATED:change_note -->.*?<!-- /GENERATED:change_note -->",
        lambda m: "<!-- GENERATED:change_note -->\n" + change_note_html + "  <!-- /GENERATED:change_note -->",
        histtext, flags=re.S)
    if n > 1:
        raise Fail("found more than one GENERATED:change_note block in history.html")
    # growth-plan.md section 10 (77th-cycle G3 action) -- the weekly rollup,
    # its own marker right next to the daily one, same substitution
    # discipline (0 or 1 allowed, never more; computed every run, not a
    # separate cron).
    weekly_change_note_html = '  <p class="change-note">\n    %s\n  </p>\n' % weekly_change_note
    histnew, n = re.subn(
        r"<!-- GENERATED:weekly_change_note -->.*?<!-- /GENERATED:weekly_change_note -->",
        lambda m: "<!-- GENERATED:weekly_change_note -->\n" + weekly_change_note_html + "  <!-- /GENERATED:weekly_change_note -->",
        histnew, flags=re.S)
    if n > 1:
        raise Fail("found more than one GENERATED:weekly_change_note block in history.html")
    if histnew != histtext:
        with open(historymod.HISTORY_PAGE, "w") as f:
            f.write(histnew)

    # The chart is generated from `series` itself (scripts/generate_chart.py)
    # so it extends automatically as EIA quarters are added -- see that
    # module's docstring and backlog.md, "Generate the chart from
    # hormuz.json". Regenerated every run, not just on `changed`, so it
    # stays byte-identical to what the current data would produce even on a
    # day nothing else moved.
    # Owner redesign 2026-11-16: a line chart of the quarterly record plus our
    # daily estimates and their range, replacing the quarterly bar chart.
    chart_svg = "\n".join("    " + line for line in
                          chartmod.render_line_chart(series, history["entries"]).splitlines())
    new, n = re.subn(
        r"<!-- GENERATED:chart -->.*?<!-- /GENERATED:chart -->",
        lambda m: "<!-- GENERATED:chart -->\n" + chart_svg + "\n    <!-- /GENERATED:chart -->",
        new, flags=re.S)
    if n != 1:
        raise Fail("could not find exactly one GENERATED:chart block in index.html")

    # G3 growth action, 2026-11-22: regenerate the Open Graph/Twitter card
    # description so shared links show the live estimate with its range and
    # the word "estimate" (GOVERNANCE.md standing goals; rubric section
    # 3.2), instead of the static placeholder copy this replaced. Matched by
    # the fixed `content="` prefix and closing `">` so this never touches
    # any other attribute; each must match exactly once, same discipline as
    # every other GENERATED substitution above.
    new, n = re.subn(
        r'(<meta property="og:description" content=")[^"]*(">)',
        lambda m: m.group(1) + share_desc + m.group(2),
        new)
    if n != 1:
        raise Fail("could not find exactly one og:description meta tag in index.html")
    new, n = re.subn(
        r'(<meta name="twitter:description" content=")[^"]*(">)',
        lambda m: m.group(1) + share_desc + m.group(2),
        new)
    if n != 1:
        raise Fail("could not find exactly one twitter:description meta tag in index.html")

    with open(PAGE, "w") as f:
        f.write(new)
    with open(DATA, "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")

    # Keep sitemap.xml's <lastmod> for / and history.html truthful: both are
    # rewritten on every run (above), so lastmod is today's UTC run date,
    # not a hand-maintained value that can go stale (backlog.md G3).
    update_sitemap_lastmod(SITEMAP, today.isoformat())

    print("OK: estimate dated %s, horizon %d d, regime %s/%s, GPCI %s=%.2f (anchor %s %.2f, %s), "
          "point %s band %s-%s, k=%.3f, band-gate %s"
          % (target, horizon, regime, kind, last_hist, g_latest, anchor["period"], g_anchor, phase,
             est["point"], est["band_low"], est["band_high"], k, "ACTIVE" if gated else "off"))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # Fail loudly. Publishing nothing is correct; publishing a stale or
        # half-parsed figure is not.
        print("REFRESH FAILED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        sys.exit(1)
