# Newsroom log

Append-only working log for the Newsroom agent, same convention as
`decisions-log.md` and `methodology.md`: one dated entry per cycle, oldest
first, nothing deleted. Started 2026-12-11, the agent's first real
dispatch (owner directive 2026-12-10; see GOVERNANCE.md → "Newsroom",
`okrs.md` G6, `weekly-plans/2026-12-07.md` owner amendment).

## 2026-12-11 — First dispatch: build `source-registry.md` from scratch

**Task this cycle (owner-set, via the weekly plan amendment):** build out
the source registry before writing any blog posts. No posts drafted this
cycle — none were due; Build has not yet shipped `site/news/`, and the
brief explicitly said not to write posts until the registry goal is met.

**What I did.** Read GOVERNANCE.md in full (focus: "Newsroom", "Prediction
mandate and information sources", "Standing goals"), `.claude/agents/
newsroom.md`, `okrs.md` G6, `weekly-plans/2026-12-07.md`'s 2026-12-10 owner
amendment, and the (empty) `source-registry.md` skeleton. Confirmed
`site/news/` does not exist yet. Then worked through the owner's suggested
candidate list plus my own searches, testing each candidate by direct
`WebFetch` (homepage or a representative section/topic page), falling back
to `WebSearch` when direct fetch failed twice or when checking X/Twitter
content (which needs search-indexing to be reachable at all — see below).

**Sources landed, by the numbers:**
- **29 entries in the Active sources table**, of which **26 are open or
  partial (usable)** and 3 are logged active-but-blocked with a secondary
  route noted (UKMTO, and its row explains how JMIC/mscio.eu and
  quoting outlets substitute for the blocked direct site).
- **Countries represented (working sources): 15** — international/UN
  (IMO), US, Qatar, Saudi Arabia, UAE, Singapore, Greece, Russia,
  France/Luxembourg, China, Japan, South Korea, UK, Czech Republic,
  Pakistan. Comfortably over the ≥8 target.
- **Languages: 3** confirmed working — English (most), Arabic (Al Jazeera
  Arabic, and Arabic-language official content on SPA/WAM once their JS
  issue is fixed), Persian (Radio Farda; Iran International also runs a
  Persian edition not yet separately tested).
- **Every listed kind has at least one working example**: official/
  government (US Treasury, Aramco), state media (Global Times, Xinhua,
  SPA/WAM partially), independent media (Arab News, Gulf News, Khaleej
  Times, The Peninsula, Nikkei Asia, Korea Herald, Iran International,
  Radio Farda, Dawn), industry/market participant (gCaptain, Splash247,
  Hellenic Shipping News, MarineLink, PortNews, Kpler, Maritime
  Executive), maritime authority (IMO working directly; UKMTO/JMIC working
  only through a secondary route), social (X — working only through
  search-indexed quotes, not a monitorable timeline; see below).
- **18 candidates tried and currently blocked**, logged with what was
  tried so the next check doesn't repeat a dead end for no reason. Full
  detail, including two named coverage gaps, is in `source-registry.md`'s
  "Candidates checked this cycle and rejected or still blocked" table.

**The two gaps I think matter most, flagged plainly rather than papered
over:**
1. **No Iranian state-media voice works.** Tasnim (DNS failure — host not
   in this session's network allowlist), Press TV, IRNA and Fars News (all
   503) and Mehr News (503) all failed today, while non-Iranian,
   Iran-focused outlets (Iran International, Radio Farda) worked cleanly.
   That could be this tool's network reaching Iranian infrastructure
   poorly rather than the sites being down — but either way, right now the
   registry has strong Iran-critical/opposition coverage (Iran
   International, Radio Farda) and **no state-aligned Iranian voice at
   all**, which cuts against the editorial line's "show the range of
   accounts" requirement specifically on the side most likely to dispute
   Western/Gulf framing. I'd retry each individually next cycle before
   concluding they're genuinely unreachable rather than just blocked by
   this session's network.
2. **No Indian source works.** Five attempts (Business Standard, CNBC-TV18,
   The Hindu, Times of India, and the Economic Times energy vertical)
   all failed (403 or unreachable). India is named explicitly in
   GOVERNANCE.md as a "main buyer" to cover. Needs another run with
   different candidates (e.g. Moneycontrol, Mint, PTI's own site) next
   cycle.

A third, smaller gap: Oman, Iraq and Bahrain (the three smallest Gulf
producers) have no working official source yet, against three of seven
(Saudi, UAE, Qatar) that do. Kuwait's KUNA is a half-success (reachable,
but redirected to an Arabic-only homepage I didn't yet read). ONA's English
path 404'd but the correct link was found and not yet followed — an easy
fix next cycle, not a dead end.

**X/Twitter, specifically.** A direct fetch of `x.com/UK_MTO` returned
**HTTP 402 Payment Required** — confirming in practice what the owner's
2026-12-10 note implied: there is no free, unauthenticated way to read an
X timeline directly through this tool. The only working route is
`WebSearch`, which surfaces a post when some outlet has already quoted or
embedded it. That's real (found a genuine @UK_MTO post and an Iranian
official's quoted post this way) but it's a "find it after someone else
already reported it" mechanism, not a monitored feed — logged as its own
limitation in the registry rather than claiming X coverage we don't
actually have.

**Facts handed to Research.** Four dated, cited leads found incidentally
while testing access (Qatari gas-carrier "hostile act" claim, a Treasury
sanctions action on an oil network, two IMO press-briefing items) are in
`signal-log.md` under "2026-12-11 — Newsroom contribution." None moved the
model; that's Research's call, not mine, per the newsroom brief.

**Access claims are spot-checkable.** Every "open"/"partial" row states
exactly what was fetched and what came back, so the CEO's daily
spot-check (open at least three entries) can verify directly against this
log rather than take my word for it.

**My read on "is the registry good enough to start writing" — not my
call, but here's my honest view:** close, not quite. The breadth target
(≥20/≥8/≥3) is clearly met and then some, and every kind has a working
example. But two of the editorial line's core promises — "show the range
of accounts" and "say the country where it matters, state media
especially" — are weakest exactly where they matter most for this beat:
no working Iranian state media, and a thin India leg among the "main
buyers." Writing a Hormuz post today would mean every Iran-side claim
routes through opposition-aligned or Western-funded outlets (Iran
International, Radio Farda) with no state-aligned Iranian source to put
beside them — which the editorial line would require us to say outright
("no Iranian state media was reachable for this story") rather than
silently work around. I'd spend one more cycle specifically on those two
gaps (retry the Iranian outlets individually; find a working Indian
source) before the first post, but that's a recommendation, not a
blocker I'm imposing — the CEO decides when the registry is good enough.

**Proposed operating change (per "Being challenged" — one per week,
this is this week's):** add a standing rule to the registry's own
instructions: *when a direct fetch of a primary body (UKMTO, MARAD,
CENTCOM, SPA, WAM, KUNA, etc.) fails, the next action is always to search
for either (a) the specific document/press-release URL rather than the
homepage, or (b) a reputable outlet quoting it verbatim — and log which of
the two worked, not just "blocked."* Evidence for it: today, every outlet
that failed on its homepage (SPA, WAM, KUNA) returned a JS-rendered shell
or a redirect rather than a hard block, suggesting homepage-level fetches
of several official sites are the wrong target — a specific article or
advisory PDF URL, found via search, is more likely to render usable text.
This is exactly the pattern Research has already learned the hard way with
UKMTO/MARAD (`signal-log.md`, 94th-cycle entry: tried the PDF-products path
for the first time this cycle after years of homepage-only retries) —
Newsroom should adopt the same lesson rather than re-discover it
independently.

**Spend:** $0. No logins, no paywalls circumvented, no API access
purchased. The X/Twitter 402 was observed, not paid through.

**Next cycle:** retry the Iranian-media and India gaps named above;
follow through on ONA's correct English link and KUNA's Arabic homepage;
open a couple of the "headline only, not yet opened" items (Treasury's
8 Dec release, the IMO briefings, The Peninsula's gas-carrier story) fully
before they're usable in a post; keep searching for at least one more
source not yet in the registry per the daily-work brief. Still no posts
until the CEO decides the registry (or this cycle's gaps closed) is
sufficient and Build ships `site/news/`.

## 2026-12-12 — Second dispatch: retry the two named gaps, draft first post

**Task this cycle (CEO brief):** Build has since shipped `site/news/`
(PR #58, merged: `_template.html`, `index.html`, `about.html`, `feed.xml`).
The CEO held the first post one more cycle specifically over two gaps from
2026-12-11: no reachable Iranian state media, no reachable Indian source.
Brief: retry both individually with article-level URLs rather than
homepages (my own proposed operating change from last cycle), keep polling/
pruning the rest of the registry, seek one new source, give a clear
readiness recommendation, and draft one real post if I judge the registry
ready — but not publish it.

**Iran retry — real progress, not a full fix.** Searched for individual
article URLs for Tasnim, Press TV, IRNA, Fars and Mehr rather than
homepages, per last cycle's proposed fix.
- **Press TV now works.** `https://www.presstv.co.uk/` (note: `.co.uk`,
  not the `.ir` domain that 503'd last cycle) opened cleanly by direct
  fetch — both the homepage (live, dated 11-12 Dec 2026 headlines) and a
  specific article (`/Detail/2026/12/05/782359/...`, the IRGC's 5 Dec
  statement on halting regional oil exports). This is a genuine, working,
  directly-read Iranian state-media voice — the first in the registry.
  Moved to Active sources.
- **Tasnim, IRNA, Fars, Mehr are still blocked**, and the block is harder
  than I expected: I tried Tasnim at both a full article URL and its AMP
  variant (`.../3768866/source-deplores-qatar-s-allegations-against-iran/
  amp`), found via search, not just the homepage — both still returned
  HTTP 503. That rules out "it's a homepage-JS-shell problem" for Tasnim
  specifically; something about the domain itself is blocked for this
  session, consistently across two cycles now. IRNA/Fars/Mehr weren't
  re-tried with specific URLs today (no mirror domain surfaced for them
  the way `.co.uk` did for Press TV) — worth a dedicated search for
  outlet-specific mirrors next cycle.
- **Net effect:** the gap is **substantially narrowed, not closed**. There
  is now one working Iranian state broadcaster to put beside Iran
  International and Radio Farda on any Iran-side claim. Four of five named
  Iranian outlets remain unreachable by direct fetch; their content still
  only reaches us as headlines via `WebSearch` indexing (used once today,
  for Tasnim, with that caveat stated plainly in the draft post below) or
  as quoted by other outlets (e.g. Al Jazeera citing IRNA on the 5 Dec
  tanker-fire claim).

**India retry — closed.** Tried ThePrint, The Tribune (India), and (via
search) Moneycontrol/Mint/PTI's own site, plus a specific Deccan Herald
article URL.
- **ThePrint** (`theprint.in`) opened cleanly: a Bloomberg-wire piece via
  ThePrint on India's options for securing Hormuz passage for nine ships,
  with named quotes (Oil Minister Hardeep Singh Puri, an MEA statement).
- **The Tribune (India)** (`tribuneindia.com`) opened cleanly: an
  ANI-wire piece on India's evacuation of 13 flagged ships, with named
  officials quoted (Ministry of Shipping, MEA spokesperson).
- Moneycontrol didn't surface a direct article in search; PTI's own site
  wasn't found with an India-Hormuz article either (PTI content reaches us
  only as datelines republished by other outlets, e.g. Business Standard,
  theprint.in). Deccan Herald's specific article URL still 403'd — the
  article-URL fix that worked for Press TV/ThePrint/Tribune didn't help
  there, so not every block is a homepage-only problem.
- **Net effect: gap closed.** Two working, directly-read Indian outlets
  now exist, both general-interest dailies carrying wire copy (Bloomberg,
  ANI) with named official quotes — good enough to put an Indian "main
  buyer" voice into a story when relevant. Business Standard/CNBC-TV18/
  Hindu/Times of India/Deccan Herald remain blocked; a dedicated
  business-press source is still missing, but that's a depth gap, not the
  "nothing from India at all" gap the CEO held the post over.

**Other registry work this cycle.**
- **Oman News Agency (ONA)** now opens via the exact English link found
  last cycle (`index.ona?GetLang=en`) — domestic headlines only today, no
  Gulf/Hormuz item, but the access problem is fixed. Closes the Oman leg
  of the Oman/Iraq/Bahrain gap; Iraq (INA) and Bahrain (BNA) weren't
  re-tried today and remain blocked.
- **KUNA's Arabic homepage** was retried directly (as planned last cycle)
  and still returns only a JS-shell title — the fix that worked for other
  blocked sites didn't help here; next step is a specific Arabic article
  URL via search, not the homepage.
- **MARAD's bare domain** was retried (instead of the `/msci/alerts`
  subpage) and still 403s — looks like a genuine access block, not a
  subpage quirk.
- **New source added: Associated Press of Pakistan (APP)**
  (`app.com.pk`), Pakistan's official state news agency. Opens cleanly;
  domestic headlines only today. Adds an official/state kind for Pakistan
  alongside Dawn (independent media) — a different kind, same country, per
  the "seek at least one new source" brief.
- Yonhap (South Korea) and the Oman Observer, Business Standard,
  CNBC-TV18, Hindu, Times of India weren't re-tried today; logged as such
  rather than silently dropped.

**My recommendation: the registry is ready to support a first post now.**
Both named gaps are substantively addressed — not with every candidate
outlet working, but with at least one genuine, directly-read voice each:
Press TV for Iran's state-aligned position, ThePrint/Tribune India for an
Indian "main buyer" angle when a story needs one. Holding further for
Tasnim/IRNA/Fars/Mehr specifically risks an indefinite wait: the same
domains failed the same way (503) across two separate cycles with
different URL strategies tried each time, which looks like a standing
block on this session's network reaching those specific hosts, not a
transient outage — Press TV's `.co.uk` mirror working while `.ir` fails is
the clearest evidence for that read. I'd keep retrying them (mirror-domain
searches specifically, since that's what worked for Press TV) but not hold
the first post on it. If the CEO disagrees and wants to wait for a second
or third Iranian outlet before publishing, that's a reasonable, more
conservative call too — the gap is real, just narrower than before.

**Draft post written, not published.** Judged the registry ready, so I
wrote one post: `site/news/2026-12-12-qatar-blames-iran-for-attack-on-lng-
carrier-umm-slal.html`. Story: Qatar's Ministry of Foreign Affairs blaming
Iran for the 7 December strike on the LNG carrier *Umm Slal*; Nakilat
(ship operator) and UKMTO describing an "unidentified object"/"unknown
projectile" without naming a responsible party; the UAE's solidarity
statement (which itself doesn't name Iran, per Khaleej Times' own
account) and the GCC secretary-general's statement that does; and the
plain fact that no Iranian government statement addressing this vessel was
found, with Iran's unrelated same-window mine claims about other tankers
given as context, not as a response. Six sources read directly (Al
Jazeera, Khaleej Times, Baird Maritime, Shafaq News, The Defense Post) plus
one (Tasnim) cited by headline/search-index only, with that caveat stated
in the post body itself, not just in this log. No verdicts rendered on who
struck the vessel. Not added to `index.html`/`feed.xml`/`sitemap.xml` —
left for the CEO's publish step per the brief (I don't merge or publish).

**Facts handed to Research.** The Umm Slal event chain (vessel struck,
confirmed by two independent primary sources; Iran-attribution claim,
one-sided) logged in `signal-log.md` under "2026-12-12 — Newsroom
contribution."

**Spend:** $0.

**Next cycle:** retry IRNA/Fars/Mehr with a dedicated mirror-domain search
(the Press TV `.co.uk` pattern); retry Tasnim again regardless, third
cycle running; retry KUNA with a specific article URL; retry Iraq/Bahrain
official agencies; retry Yonhap and the Indian business-press outlets
(Business Standard, CNBC-TV18) since a business-press voice is still
missing even though the general gap is closed; keep seeking one more new
source. If the CEO publishes the draft post, add its entry to
`index.html`, `feed.xml` and `sitemap.xml` (not done here, per the no-
publish instruction) and begin the 1-3-posts-a-day cadence.
