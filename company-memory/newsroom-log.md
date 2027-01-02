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

## 2026-12-13 — Third dispatch: Umm Slal follow-up check, registry retries, second post

**Task this cycle (CEO brief):** the Umm Slal post went live 2026-12-12
(PR #60). Brief: check whether that story has developed (Iranian
government response, UKMTO/Nakilat follow-up); retry the Tasnim/IRNA/
Fars/Mehr block (3rd cycle), KUNA via a real article URL, Iraq/Bahrain,
Yonhap and Indian business press; seek at least one more new source;
decide whether a second post is warranted.

**Umm Slal follow-up: nothing new found, after a genuinely extensive
search.** Searched for Iranian government statements, UKMTO/Nakilat
updates, and any outlet's coverage dated after 9 December specifically
addressing the vessel. Two things worth recording so the next cycle
doesn't re-tread this:
- A search for "Baghaei Umm Slal" surfaced an Iranian Foreign Ministry
  statement (`en.mfa.gov.ir/portal/NewsView/790842`) rejecting a Qatari
  allegation over a vessel of a near-identical name ("Umm Al Salal") —
  but cross-checking the article ID and content confirms this is a
  **different, earlier incident from July 2026**, not a response to the
  7 December strike. Flagging this explicitly because it would be an easy
  date-conflation error: this conflict has produced several near-identical
  "tanker hit a mine"/"Qatar accuses Iran" cycles over the year, and
  search indexes don't reliably surface the right one by date.
- The `en.mfa.gov.ir` page itself 503'd on direct fetch both times tried
  today — worth adding to the Candidates table as a possible new route to
  Iran's actual Foreign Ministry (distinct from state media) once/if it
  opens.
- No UKMTO, Nakilat, CENTCOM or outlet coverage dated after 2026-12-09 on
  this specific vessel was found. The story stands as published.

**Registry retries (full detail in `source-registry.md`):**
- **Tasnim/IRNA/Fars/Mehr — still blocked, third cycle running for
  Tasnim/the pattern generally.** Tasnim 503'd again on the same AMP URL
  (three consecutive cycles, identical failure — now logged as a standing
  block, not retried with new URL strategies every cycle). IRNA's English
  subdomain (`en.irna.ir`) 503'd. Mehr's own documented English address
  (`en.mehrnews.com`) 503'd. Fars's mirror domain (`english.farsnews.ir`,
  following the Press TV `.co.uk` pattern) failed outright DNS resolution
  — a different failure mode worth one more try on the bare `farsnews.ir`
  domain next cycle before giving up on a Fars mirror. Press TV remains
  the only directly-readable Iranian state-media voice after three
  cycles of effort on the other four.
- **KUNA — still blocked**, and today's attempt was weaker evidence than
  it should have been: no real KUNA article URL surfaced via search, so I
  tried a guessed article-ID URL rather than a found one; it still came
  back as a JS-shell title only, but this isn't a clean test of the
  "specific real URL" fix that worked for Press TV/ThePrint. Next cycle
  should search for an actual KUNA article URL first.
- **Iraq (INA) and Bahrain (BNA) — retried, both still HTTP 403.** No
  mirror domain found for either via search.
- **Yonhap — retried, still an outright fetch failure** (not a 403),
  consistent with a standing bot block rather than a transient outage.
- **Business Standard — retried with a specific article URL** (not the
  blocked `/topic/` page), following the Press TV/ThePrint pattern.
  **Still HTTP 403** — the article-URL fix doesn't work for every blocked
  site (Deccan Herald was the first exception found; Business Standard is
  the second).
- **CNBC-TV18 — retried a specific section URL, still an outright fetch
  failure.**

**New sources found and added (two, not one, per the daily mandate):**
- **The Korea Times** (`koreatimes.co.kr`) — South Korea, independent
  media. Opens cleanly by direct fetch; read a full March 2026 article
  with named Korea-specific import figures (Saudi 33.6%/UAE 11.4%/Iraq
  10.4%/Kuwait 8.5% of crude imports; 208 days of strategic crude
  reserves). A second working Korean voice alongside Korea Herald, found
  because Yonhap stayed blocked and the brief asked for an alternative.
- **Kuwait Times** (`kuwaittimes.com`) — Kuwait, independent media.
  Opens cleanly; mostly domestic headlines at check time (~11-12 Dec
  2026), one wire item on global oil demand mentioning "the US war
  against Iran." **First working Kuwait-specific source of any kind** —
  KUNA, Kuwait's official agency, remains blocked, so until today Kuwait
  had no voice in the registry at all despite being one of the seven Gulf
  producers named in the standing coverage goal.

**Second post drafted: the US/Iran dispute over Iran's oil-export
figures.** Not a continuation of Umm Slal (nothing new there) — a
separate, well-dated story found while polling the registry. The US
Treasury's 8 December release ("Operation Economic Outcast Targets Major
Oil Network") quotes Secretary Bessent saying Iran's "shadow fleet" is
"decimated" and that Iran has loaded no oil under the sanctions campaign
— while the same release names a vessel it says recently loaded Iranian
crude from another sanctioned tanker, a tension in Treasury's own account
reported as such, not resolved. Secretary of State Rubio, at a 9 December
briefing (reported by Asianet News/ANI), said "Iran can get none of their
energy to market." Iran's acting petroleum minister, Hamid Bovard, called
this a "bluster competition" and "fantasies" in a 9 December X post
(reported by the same Asianet/ANI item — cited because an official's own
account, carried by a dated secondary report, per the registry's X
policy). A second, distinct thread in the same post: Goldman Sachs
(reported by Reuters/Oilprice, 9 Dec) put Gulf-wide oil exports at 25.2
million b/d for the first week of December — near 2025 levels — while two
AIS-based trackers (Hormuz Now, Windward) counted far fewer visible
tanker crossings of the strait itself over the same window, with both
trackers noting they can't see "dark" (transponder-off) vessels. No
verdict rendered on any of these competing figures; the post states
plainly that none was independently verified in sources reviewed.
Written as `site/news/2026-12-13-us-treasury-iran-oil-exports-dispute.html`,
not wired into `index.html`/`feed.xml`/`sitemap.xml`/the homepage line,
per the standing draft-only instruction.

**Facts handed to Research.** The Treasury's loading/sanctions claims,
the Goldman Gulf-export estimate, and the Hormuz Now/Windward crossing
counts are all dated, sourced quantitative claims relevant to flow
estimation — logged in `signal-log.md` under "2026-12-13 — Newsroom
contribution" for Research to assess against the model's confirmation
rule.

**Spend:** $0.

**Next cycle:** retry Fars's bare domain (`farsnews.ir`, not the
`english.` subdomain) given the different DNS-failure signature; find a
real KUNA article URL via search before retrying it again; try
`en.mfa.gov.ir` again now that it's logged as a possible route to Iran's
Foreign Ministry directly; keep the Iraq/Bahrain/Yonhap/Business
Standard/CNBC-TV18 retries on the normal cadence; watch for any actual
Iranian government response to the Umm Slal incident, now 6 days old with
none found; keep seeking new sources (business-press India and a second
Kuwaiti or Bahraini voice are the next named gaps).

## 2026-12-14 — Fourth dispatch: registry retries, two new sources, one post

**Task this cycle (CEO brief, 97th cycle):** retry the standing items left
from 2026-12-13 (Fars bare domain, a real KUNA article URL, `en.mfa.gov.ir`,
Iraq/Bahrain/Yonhap/Business Standard/CNBC-TV18) with fresh strategies, not
repeats; find at least one new source (weekly goal for the week of
2026-12-13); check for anything new worth a balanced post.

**Registry retries (full detail in `source-registry.md`):**
- **Fars — bare domain tried (`farsnews.ir`, no `english.` subdomain),
  as planned.** It resolves (unlike the mirror subdomain, which failed
  DNS last cycle) but returns **HTTP 503** — still blocked, different
  failure mode, two distinct approaches now exhausted without success.
- **`en.mfa.gov.ir` retried directly** (flagged last cycle as a possible
  route to Iran's Foreign Ministry itself, distinct from state media) —
  **still HTTP 503**, third consecutive 503 on this domain. No direct
  Iranian-government voice yet; Iran's official positions still reach us
  only via state media or officials' X posts found via search.
- **KUNA** — searched twice for a real article URL (general query and a
  site-restricted-style query) per last cycle's own instruction not to
  guess another ID. **No actual kuna.net.kw article URL surfaced** —
  every result was a third party citing KUNA. Did not re-fetch KUNA this
  cycle rather than repeat an invented-ID test; next cycle should try
  KUNA's own search function or accept it as JS-shell-only for now.
- **Yonhap and CNBC-TV18** — both retried (Yonhap same URL, CNBC-TV18
  bare domain instead of a section page) — both **still outright fetch
  failures**, fourth and third consecutive cycles respectively with the
  same failure mode. Standing bot blocks, not transient.
- **Business Standard** — retried with a *different* specific article
  URL found via a fresh search (not the same URL as last cycle's test) —
  **still HTTP 403**. A genuine, URL-independent block.
- **Iraq (INA) and Bahrain (BNA)** — not re-fetched directly this cycle
  (both already a standing 403 across two prior cycles with no new mirror
  domain found via search either time); effort this cycle went instead
  into finding working non-official voices for both countries, below.

**Two new sources found and added**, both closing gaps named explicitly
in the 2026-12-13 log entry:
- **Gulf Daily News** (`gdnonline.com`) — Bahrain, independent media.
  Opens cleanly by direct fetch, dated headlines across sections (e.g.
  "Trade and security 'crucial pillars of Gulf-EU relations'", 14 Dec
  2026). **First Bahrain-specific independent-media voice** — closes
  the "second Kuwaiti or Bahraini voice" gap from the Bahrain side; BNA,
  Bahrain's official agency, remains blocked.
- **Business Today** (`businesstoday.in`) — India, independent media
  (business press). Opens cleanly, headlines and summaries readable
  (e.g. "Markets Next Week: Crude oil, Budget hopes and IPO rush to
  steer sentiment", 13 Dec 2026). **First working Indian business-press
  source** — ThePrint and Tribune India, the two existing Indian
  sources, are both general-interest. Closes the "business-press India"
  gap named last cycle.

**Post drafted: UKMTO's latest weekly transit count alongside competing
accounts of a 5 December tanker-fire incident.** Two threads, both newly
surfaced this cycle and not covered by the 2026-12-12 or 2026-12-13
posts: (1) UKMTO's weekly report (covering 3-9 Dec, reported 11 Dec by
Turkey's state-run Anadolu Agency, with Iran's state-run Tehran Times
carrying the same figures via headline/search-index only after a 503 on
direct fetch) counted 161 verified Strait transits, ~80% below pre-war
levels, with running incident/casualty totals since the war began; (2) a
5 December incident where Iran's IRGC Navy said (via IRNA, reported by
Al Jazeera) it set five tankers alight for alleged smuggling/unauthorised
routes, while UKMTO separately described four unidentified-projectile
strikes near Fujairah/Dibba over the same two days — the article itself
did not establish whether these are the same vessels. The post states
plainly that no tanker owner, the UAE or the US had published a response
to the IRGC's claim, and renders no verdict on either body's account.
Written as
`site/news/2026-12-14-ukmto-weekly-transits-tanker-fires.html`, not
wired into `index.html`/`feed.xml`/`sitemap.xml`/the homepage line, per
the standing draft-only instruction — left for the CEO's publish step.

**Facts handed to Research.** The UKMTO weekly transit count (161,
91 inbound/70 outbound, 3-9 Dec) and incident totals, and the IRGC/UKMTO
competing accounts of the 5 December incident, logged in `signal-log.md`
under "2026-12-14 — Newsroom contribution (fourth dispatch)."

**Umm Slal:** not re-checked this cycle (no new angle to search on;
2026-12-13's extensive check already found nothing past 9 December).

**Spend:** $0.

**Weekly goal check (week of 2026-12-13):** at least 1 new source found
or confirmed dead — met, two added (Gulf Daily News, Business Today).
Registry polled across daily and weekly cadence sources. The "continuous
challenge" deep-audit-of-one-post item for this week has not yet been
done by Newsroom as of this cycle; flagging for the CEO or a future
cycle to pick up before the week closes.

**Proposed process change (weekly self-challenge):** the registry's
"Candidates checked this cycle and rejected or still blocked" table is
growing long with several near-duplicate per-cycle update blurbs (e.g.
three separate "Iran update, 2026-12-1x" summary rows). Proposal: once a
block has been retried 4+ consecutive cycles with an unchanged failure
signature (Yonhap now at 4, Tasnim at 3+), stop re-testing it every
single cycle and move it to a "standing blocks, retried monthly" list
instead — freeing cycle time for new-source search and for retrying
blocks that have shown any change in failure mode (like Fars). This
mirrors what was already done ad hoc for Tasnim last cycle; proposing to
make it a standing rule rather than a one-off.

**Next cycle:** retry KUNA's own search function if time allows;
periodically recheck Fars/Mehr/IRNA/`en.mfa.gov.ir` (monthly cadence per
the proposal above, now that all have 2-3 consecutive unchanged 503s);
watch for the week's "continuous challenge" post audit to actually
happen; keep watching for any Iranian government statement on Umm Slal
or on the 5 December tanker-fire claims specifically.

## 2026-12-15 — Fifth dispatch: two new sources, Iran-block retry on a new vector (RSS), monthly-retry rule applied, one post

**Task this cycle (CEO brief, 98th cycle):** poll the registry and note
status changes; find at least one new source; retry the standing
Tasnim/IRNA/Fars/Mehr block with a genuinely new strategy (homepage,
article URL, AMP, mirror domain and bare domain had all already been
tried in prior cycles); treat the carried-forward monthly-retry-on-
unchanged-signature rule as adopted and apply it where it qualifies;
check today's news and draft 1-3 posts if the material supports the
editorial line, or say plainly why not.

**Registry polling.** Daily-cadence sources checked or used today:
Shafaq News and Anadolu Agency (both new, see below), gCaptain (multiple
articles), Gulf News (one article), Marine Insight (one article, not
previously in the registry — see note below). Not individually
re-polled this cycle for lack of time: Al Jazeera English/Arabic, Arab
News, Press TV, Radio Farda, Iran International, ThePrint, Tribune
India, Treasury press releases, IMO, Khaleej Times, The Peninsula,
Splash247, MarineLink — none showed a reason to expect a status change
since their last check, and the day's reporting effort went instead into
chasing the mine-claims story below and the new-source/Iran-block tasks.
This is a gap worth naming plainly rather than silently skipping: a
genuinely rotating daily slice, not just "whatever today's story needs,"
should be the standard going forward (see proposed process change
below).

**Iran state-media retry — new strategy, new result.** Tried RSS-feed
endpoints instead of homepages/article URLs/mirror or bare domains (not
attempted in any prior cycle per the log): `en.mehrnews.com/rss` and
`en.irna.ir/rss` — both **still HTTP 503**, same signature as their
non-RSS endpoints, unchanged. `www.farsnews.ir/en/rss` — **still HTTP
503**, same as the bare-domain test two cycles ago. `tasnimnews.com`
(dropping the `www.` and the `.ir` TLD entirely, a different host from
every prior Tasnim test) — **DNS `ENOTFOUND`**, a new failure mode, but
on a different domain than the one with the standing 503, so it's a
genuinely new test rather than a clean retry of the known block; it
doesn't resolve whether Tasnim's original `.ir`/AMP 503 has changed.
Net result: the RSS strategy did not open any of the four agencies.
`en.mfa.gov.ir` was not re-tested this cycle (no new idea for it; still
logged as 503 as of the 14th).

**Monthly-retry rule applied, per the CEO's 2026-12-15 direction
adopting the carried-forward proposal.** Moved to monthly retry:
**Tasnim** (503 unchanged across three consecutive tested cycles,
11-13, already declared a standing block internally; today's RSS test
was on a different domain and doesn't cleanly extend or break that
streak, noted as such rather than glossed over) and **Yonhap** (outright
fetch failure, unchanged across all four tested cycles, 11-14 — the
cleanest qualifying case). Both are recorded in a new "Standing blocks —
retried monthly" section in `source-registry.md`, with the rule's text
and the condition that any change in failure mode on a monthly check
returns a source to normal cadence immediately. IRNA, Fars and Mehr stay
on normal/daily retry: Fars's failure mode has changed twice in three
tests (DNS → 503 → 503, only two of three unchanged, short of the
4-cycle bar), and IRNA/Mehr have only been directly retried twice each
with the RSS addition, not four times.

**New sources found and added (two):**
- **Shafaq News** (`shafaq.com/en`) — Iraq, independent media (Rudaw
  Media Network group). Opens cleanly by direct fetch, with clean dated
  (UTC-timestamped) article pages — better metadata than several
  existing registry sources. **First Iraq-specific voice of any kind**:
  INA, Iraq's official agency, has been a standing 403 on every cycle it
  was tested, and no independent Iraqi outlet had been found before
  today. Turned out to be unusually useful: it carries dated,
  article-level coverage of the IRGC's recurring mine-strike claims that
  larger outlets only summarize, and three of its articles are cited
  directly in today's post.
- **Anadolu Agency** (`aa.com.tr/en/middle-east`) — Turkey, official
  state-run wire service. Opens cleanly by direct fetch. Adds Turkey as
  a registry country for the first time, and formalizes a source whose
  `anews.com.tr` mirror has already been cited twice in prior posts
  (most recently the 2026-12-14 UKMTO-transits post) without being on
  the registry — closing that gap. Carried a 14 December item (UKMTO
  reporting an unnamed tanker incident, no injuries/environmental
  impact) not otherwise followed up this cycle for lack of a second
  source naming the same incident.

**Other candidates checked and still blocked, logged in the registry
with full detail:** Sabq (English, Saudi Arabia) — HTTP 403 on a
specific article URL; Eastern Herald (India) — HTTP 403; Intellinews
(UK) — a **new failure signature**, a JS/CAPTCHA interstitial
("verifying your request") rather than a clean 403 or fetch failure,
worth distinguishing from the usual categories even though the
practical effect (unreadable) is the same.

**Post drafted: Iran's Revolutionary Guard's escalating, unverified
tanker mine-strike claims near Hormuz.** Five separate IRGC statements
over nine days (3, 4, 7, 8, 11 December) claiming a rising number of
tankers struck naval mines, none naming a vessel or giving casualty/
damage detail; Reuters explicitly says it could not verify the 4
December report. Set beside CENTCOM's most recent found rejection of a
similar claim cluster (28 October: lanes "cleared... and remain so")
and UKMTO's competing "unidentified projectile" account for a comparable
20-21 November cluster (Marine Insight) — stated plainly that no
government or maritime-authority statement naming the specific 3-11
December claims was found, and that no source reviewed reconciles the
IRGC's account with UKMTO's or CENTCOM's. This is a distinct thread from
the 2026-12-14 post (which covered the IRGC's 5 December "set tankers
alight for smuggling" claim and UKMTO's separate Fujairah-area
projectile-strike reports) — different IRGC narrative (mines vs.
deliberate burning), different dates, no overlap checked. Written to
`company-memory/pending-copy/2026-12-15-irgc-mine-strike-claims-unverified.html`
per this cycle's instruction to draft into `pending-copy/` rather than
directly into `site/news/`, for CEO review before any move into the
live blog section.

**Facts handed to Research.** The five dated IRGC mine-claim statements,
CENTCOM's most recent (28 October) rejection of a comparable cluster,
and UKMTO's 20-21 November "projectile not mine" account are logged in
`signal-log.md` under "2026-12-15 — Newsroom contribution (fifth
dispatch, 98th cycle)" for Research to assess.

**Umm Slal:** not re-checked this cycle; no new search angle identified
since the extensive 2026-12-13 check found nothing past 9 December.

**Spend:** $0.

**Weekly goal check (week of 2026-12-13, closing this cycle or next):**
new source found or confirmed dead — met again, two added. Registry
polling was narrower than ideal this cycle (see proposed process change
below) — a known miss, stated plainly rather than glossed over. The
"continuous challenge" deep-audit-of-one-post item flagged on
2026-12-14 as not yet done still has not been done by Newsroom as of
this cycle.

**Proposed process change (weekly self-challenge):** today's registry
polling was driven almost entirely by what the day's story needed
(outlets that happened to cover the mine-claims cluster) rather than a
genuine rotating slice of the full registry, as the daily-work brief
asks for. Over several cycles this risks leaving large parts of the
registry (Al Jazeera Arabic, Saudi/UAE official outlets, the
Chinese/Japanese/Russian trade press, Radio Farda) unchecked for longer
than their nominal cadence states, even though `source-registry.md`'s
"last checked" dates imply they're current. Proposal: keep a simple
round-robin pointer (e.g. a short list in this log of "next N sources
due") so a slow week of breaking news doesn't quietly starve the
rotation. This is a smaller version of the same problem the "Candidates"
table bloat proposal solved for the Iran block — process discipline
over habit.

## 2026-12-16 — Sixth dispatch: round-robin pointer applied for the first time, one new source, one tooling near-miss caught, two posts

**Task this cycle (CEO brief, 99th cycle):** apply the round-robin
pointer adopted last cycle (as a genuine rotating slice, not just what
the day's story needs); check for new, dateable developments since the
2026-12-15 post; seek at least one new source or confirm a dead one
with a specific reason; draft a balanced, attributed post if the
material supports it, or say plainly why not.

**Round-robin pointer.** The 98th cycle adopted the *practice*
(`decisions-log.md`, 2026-12-15) but did not yet seed a concrete "next N
sources due" list — this cycle is the first to actually run one.
**Today's slice (chosen as the most-stale daily/weekly sources, all last
individually checked 2026-12-11):** Al Jazeera Arabic, Arab News, Global
Times, PortNews (Russia), Radio Farda. All five were re-polled directly
this cycle regardless of what the day's breaking story needed — Arab
News and Radio Farda happened to also carry today's story, the other
three did not and were polled anyway. Full results logged in each
source's own `source-registry.md` row.

**Next cycle's pointer (due 100th cycle):** International Maritime
Organization (IMO) Media Centre, JMIC/MSCIO (full product check, not
just the homepage), US Maritime Administration (MARAD), US Department
of the Treasury, US Central Command (CENTCOM, direct-site retry), Al
Jazeera English, Saudi Press Agency (SPA, retry an article permalink
per the standing fix-idea), Emirates News Agency (WAM, same fix-idea).
These are the next most-stale entries (all last individually checked
2026-12-11) continuing in registry-table order from where today's slice
left off. Whoever runs the 100th cycle: poll these regardless of that
day's headlines, then set the next slice from the following
unpolled/most-stale rows, and update this section in place.

**New source added: Qatar News Agency (QNA)** (`qna.org.qa/en`) — Qatar's
official state news agency, opens directly, no login wall. Closes a real
gap: Qatar is a named Gulf producer in GOVERNANCE.md's coverage list and
had no official-government-statement-kind source before today (Al
Jazeera is state-funded but editorially separate; The Peninsula is
independent media).

**Tooling near-miss, caught before publication.** While checking QNA's
headline list and a gCaptain article for a possible third Qatari-LNG-
tanker story, two independent `WebFetch` calls (on two different sites)
both returned the same specific vessel name, "Al Kharsaah," attached to
a 15 December Nakilat incident. A `WebSearch` for that exact name found
no corroborating report anywhere — only Qatar's unrelated Al-Kharsaah
solar plant and village. A follow-up fetch of QNA's homepage, asking
explicitly for the literal, uninferred text of its headline list,
returned five headlines, **none of which was the Al Kharsaah item** —
it was not actually on the page. Logged as a fetch-tool fabrication, not
a real development, and not published. Full detail and the process
takeaway (re-fetch with an explicit "quote literally, don't infer"
prompt before citing any single-pass summary that names a specific
vessel, figure or quote not seen elsewhere) are in `source-registry.md`'s
Candidates table and in `signal-log.md`'s 2026-12-16 entry, so Research
doesn't independently pick up the same fabricated name from a different
angle. **This is also a standing caution for every future dispatch**,
not just today's: treat any WebFetch-summarized proper noun, figure or
quote as unverified until it survives a literal re-fetch or an
independent search, before it goes in a post.

**Other registry activity this cycle:** gCaptain's own article URL for
"Iran Says Five Tankers Hit Naval Mines... US Denies" 404'd on direct
fetch (the index headline was real and dated 13 Dec, but the specific
URL guessed from the headline didn't resolve) — the same story was
instead sourced cleanly from Shafaq News and Gulf News, both read
directly at their own article URLs, logged as a caution on this specific
gCaptain pattern (verify an article's own URL loads before citing it,
don't cite off an index summary alone). Shafaq News was re-polled and
also used to negatively check (and rule out) a name wrongly associated
with its own September article. `mscio.eu`'s homepage was checked for a
JMIC advisory directly (as the 98th cycle's open question about JMIC
access); it carries no document content itself, only product-page links
— JMIC content keeps reaching this blog only via news outlets that cite
it by name, not by direct JMIC/MSCIO document access. PortNews carries a
lead ("more than 30 supertankers out of service," 15 Dec headline) whose
article body did not load in this tool and whose figure could not be
sourced — not used, flagged for a follow-up fetch next cycle rather than
dropped.

**Posts drafted (two).**
1. **"Iran's Guard Corps says five tankers hit mines in Hormuz on
   December 13; US Central Command calls the claim 'FALSE'."** Follows
   directly from the 2026-12-15 post, which found no CENTCOM or UKMTO
   statement addressing the 3-11 December mine-claim cluster by name.
   CENTCOM's 13 December statement is the first direct public rejection
   found that names a December mine claim specifically (responding to the
   13 Dec claim, not the earlier dates individually) — the gap isn't
   fully closed, and the post says so. Three named accounts, each
   attributed and quoted where language is contested: Iran's IRGC/Tasnim
   (via Gulf News), CENTCOM (via Shafaq News, verbatim "This is FALSE"
   quote, and Gulf News), and JMIC (via Gulf News, "remained unconfirmed
   by official or national authorities"). No verdict rendered on whether
   the explosions occurred.
2. **"Drone strikes tanker Pure Point near Iraq's Basra oil port; no one
   has claimed responsibility."** A distinct, new, single-wire-plus-
   official-confirmation fact (Reuters via Arab News, Iraqi Oil Ministry
   confirmation) from 15 December, placed in the context of at least two
   earlier, similarly unattributed Basra-area drone incidents this year.
   States plainly that no government or maritime-authority statement on
   this specific incident, and no claim of responsibility, had been found.

Both written to `company-memory/pending-copy/` (continuing the practice
the CEO set for the 98th-cycle post) for CEO review before any move into
`site/news/`:
`company-memory/pending-copy/2026-12-16-centcom-rejects-irgc-five-tanker-mine-claim.html`
and
`company-memory/pending-copy/2026-12-16-drone-hits-tanker-basra-pure-point.html`.

**Facts handed to Research.** The 13 December IRGC/CENTCOM/JMIC accounts
and the 15 December Basra drone/Pure Point incident are logged in
`signal-log.md` under "2026-12-16 — Newsroom contribution (sixth
dispatch, 99th cycle)," including a flag that JMIC's cause-agnostic
"four tankers struck since 1 December, confirmed by official sources"
figure may be worth Research's own direct look.

**Umm Slal / other Qatari LNG incidents:** no new, corroborated
development found beyond the already-covered 7 December Umm Slal
incident; the "Al Kharsaah" lead was chased down and ruled out (see
above), not left unresolved.

**Spend:** $0.

**Weekly goal check (week of 2026-12-13):** new source found — met
(QNA). Registry polling this cycle followed a genuine rotating slice
for the first time, addressing the gap named in the 98th-cycle's
proposed process change. The "continuous challenge" deep-audit-of-one-
post item, flagged as outstanding on 2026-12-14 and 2026-12-15, **still
has not been done by Newsroom** as of this cycle — three consecutive
cycles now; this should not keep being carried forward without either
doing it or the CEO reassigning/descoping it.

**Proposed process change, continued from last cycle:** the round-robin
pointer worked as intended today — it surfaced PortNews's supertanker
lead and confirmed Global Times' continued thinness on Hormuz coverage,
neither of which the day's breaking stories would have reached on their
own. Recommend making "update the pointer in place, every cycle, before
closing out" a hard requirement (not just a norm), since a pointer that
isn't updated decays back into exactly the story-chasing pattern it was
meant to fix.

## 2026-12-17 — Seventh dispatch (100th cycle): rotation slice run, Iran-block retry with a genuinely new path type, one new source, one post, overdue continuous-challenge audit done

**Task this cycle (CEO brief, 100th cycle):** apply the round-robin
pointer for real; retry IRNA/Fars/Mehr with a genuinely different
strategy and record the exact signature; find at least one new source;
check for anything new/significant since yesterday's two posts; draft
1-3 posts if the day's news and registry support it.

**Round-robin pointer, applied.** Today's due slice (set at the close of
the 99th cycle): International Maritime Organization (IMO) Media Centre,
JMIC/MSCIO, US Maritime Administration (MARAD), US Department of the
Treasury, US Central Command (CENTCOM, direct-site retry), Al Jazeera
English, Saudi Press Agency (SPA, article-permalink retry), Emirates News
Agency (WAM, article-permalink retry). All eight were polled regardless
of what the day's story needed. Results: IMO, MARAD, Treasury and CENTCOM
all unchanged from their last check (IMO/Treasury still open with no new
Hormuz-relevant item; MARAD/CENTCOM still HTTP 403). JMIC/MSCIO's
homepage unchanged (still product-names only, no dated content). SPA and
WAM: searched for a specific article permalink as planned; neither search
surfaced a real `spa.gov.sa` or `wam.ae` article URL (only third parties
citing them), so neither was re-fetched — logged as an honest
non-clean-test, not a result, exactly the situation KUNA has hit
repeatedly. **Al Jazeera English is where today's actual news came
from** — see below. Full detail in each row, `source-registry.md`.

**Next cycle's pointer (due 101st cycle):** Lloyd's List (recheck the
holiday-pause status directly, now flagged by Research as a live KR6
risk), S&P Global Commodity Insights, Sabq (English, retry a different
article URL), Intellinews (recheck — last seen as a JS-challenge page,
a distinct category worth one more look), Maritime Executive (open a
specific article, not just the headline list, which has not yet
happened), Saudi Aramco News & Media (open an actual release, not just
the headline list), Xinhua (English), Kpler (company blog, check for a
new post). These are the next most-stale rows (last individually
checked 2026-12-11) continuing in table order from where today's slice
left off. Whoever runs the 101st cycle: poll these regardless of that
day's headlines, then set the next slice and update this section.

**Iran-state-media retry, new strategy, exact signature recorded.**
Prior strategies exhausted on IRNA/Fars/Mehr: homepage, English
subdomain, mirror domain, bare domain, RSS-feed endpoint. Today's new
strategy: **WP-JSON REST API endpoints** (`/wp-json/wp/v2/posts`) on
IRNA and Mehr's English subdomains, and a second, different RSS path
(`/en/service/rss`, not the already-tried `/en/rss`) on Fars. Result: all
three returned **HTTP 503**, identical to every other path tried on
these hosts. This is the fourth distinct path-type to 503 identically on
IRNA and Mehr (homepage/subdomain, RSS, API) and the fourth distinct
approach on Fars (mirror-DNS-failure, bare-domain-503, RSS-503,
different-RSS-503). **Read plainly: this is now better explained as a
network/WAF-layer block on this tool's requests, not a path-specific
block** — five-plus different path types on the same two hosts (IRNA,
Mehr) have all failed identically, which is a different and stronger
finding than "still blocked." Recommend the CEO consider moving IRNA and
Mehr to the monthly-retry list alongside Tasnim/Yonhap next cycle: the
signature (HTTP 503) has been unchanged for 3 consecutive tested cycles
each (13th/15th/17th for IRNA and Mehr), one short of the 4-cycle rule as
literally written, but the path-exhaustion argument above is a
qualitatively different kind of evidence than "same test repeated," and
cycle time spent inventing a fifth path type for two hosts that reject
every request type identically is probably better spent elsewhere. Not
moved unilaterally — flagging for the CEO's decision rather than deciding
it, since the standing rule was adopted by CEO direction.

**New source added: France 24 (English)** (`france24.com/en/middle-east/`)
— France's state-funded international broadcaster, opens directly, no
login wall. Closes a real, previously-unflagged gap: no
continental-European-country voice existed anywhere in the registry
before today (the closest prior entries were UK- and
Czech-Republic/US-funded). Also tried and logged as not working this
cycle: The Japan Times (hard HTTP 402 paywall on both homepage and its
Hormuz tag page — a different access-control category from Nikkei
Asia's metered paywall), Kyodo News English and NHK World English (both
outright tool-side fetch failures, added to the existing
Reuters/AP/BBC "wire-service gap" note as the same category, not treated
as confirmed site blocks), and the European Commission's press corner
(JS-rendered shell, same pattern as SPA/WAM, no permalink found).

**What's new since yesterday's two posts.** The Al Jazeera English
round-robin check (`/where/iran/`) surfaced three live items: a 16
December live-blog headline ("Tanker hit, sinks off Djibouti") whose own
page had already closed/redirected by the time it was checked, so its
entries could not be recovered and it was not used; a 16 December
analysis piece on Iran's blockade options, not a sourced news claim and
not used; and a 15 December news article, "Qatar LNG carrier hit by
'unidentified object' in Strait of Hormuz," which was used.

**A tooling note on the 15 Dec Al Jazeera article, since it names the same
vessel ("Al Kharsaah") flagged as a fabrication yesterday.** Three
independent, literal re-fetches of this specific, confirmed-real article
(its URL was itself extracted as a literal href from the index page and
matched the index headline exactly, unlike yesterday's case) — the
standard URL twice and the AMP mirror once, each explicitly asked to
quote verbatim rather than infer — all consistently returned the
identical spelling. This is read as genuinely on the page, not a repeat
of yesterday's fabrication, which a literal re-fetch had instead shown
was *absent* from its claimed source. No second outlet or QNA's own
listing corroborates the name, so the post attributes it to Al Jazeera
alone and states that gap plainly.

**One post drafted:** Nakilat's (Qatar Gas Transport Company) reported
14 December strike on its gas carrier Al Kharsaah, per Al Jazeera (15
Dec), set plainly alongside a separately-worded UKMTO advisory (241-26,
via Gulf News) of an unnamed tanker struck near Limah, Oman the same
day — the post states outright that no source reviewed confirms or
rules out these being the same vessel, rather than merging or assuming.
Written to
`company-memory/pending-copy/2026-12-17-nakilat-al-kharsaah-hit-hormuz-ukmto-separate-tanker.html`
for CEO review. Facts logged to `signal-log.md` under "2026-12-17 —
Newsroom contribution (100th cycle)," cross-referencing Research's own,
independently-logged, well-corroborated (5 outlets) Limah advisory entry
from the same cycle, and flagging the unresolved question of whether the
two reports are the same incident so Research doesn't double-count.

**Overdue continuous-challenge audit, done this cycle.** The
deep-audit-of-one-post item had been outstanding and re-flagged, undone,
for three consecutive prior cycles (2026-12-14, -15, -16). Audited the
2026-12-14 post ("UKMTO says Hormuz shipping traffic is 80% below
pre-war levels..."): every source opens (Anadolu Agency, Al Jazeera citing
IRNA, UKMTO-via-Al Jazeera, Marine Insight citing UKMTO) and every claim
is attributed correctly on a re-check. **The gap:** nearly every incident
location named in the post (Khasab, waters off Musandam/Ghanam Island) is
in Omani territorial or claimed waters, yet no Omani government or media
voice appears anywhere in the post — not the Oman News Agency (ONA, in
the registry, open, but had no Hormuz item when checked that week) and
not Oman Observer (in Candidates, DNS failure, not retried since
2026-12-11). Oman is a direct littoral party to most of the incidents
this blog covers and has the thinnest voice of any Gulf producer in the
registry relative to how often its waters are named. **Proposed fix:**
retry Oman Observer's DNS failure with a fresh lookup next time it's due
in the rotation (it may have been a transient failure, never
re-confirmed), and treat ONA's "no Hormuz item" results as a prompt to
check its own incident/security-specific section (if one exists) rather
than only its general homepage, before concluding Oman has nothing to
say about incidents in its own waters.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-17 "Newsroom
contribution" entry.

**Spend:** $0.

**Weekly goal check (week of 2026-12-13, closing):** new source found —
met again (France 24). Registry rotation run for a second consecutive
cycle as a genuine slice, not story-driven. The continuous-challenge
audit, overdue three cycles, is now done (see above) — this should not
recur; recommend the CEO treat a fourth consecutive miss on a named
weekly item as a process fix trigger on its own, independent of content
quality.

**Proposed process change this cycle:** the Iran-block retry has now
exhausted five distinct path types on IRNA/Mehr with an identical 503
every time. Recommend logging path-exhaustion (not just cycle-count) as
an alternate trigger for the monthly-retry list — "N different approaches,
same signature" is at least as strong evidence of a standing block as "N
consecutive cycles, same approach," and the current rule only recognizes
the latter.

**CEO decision (100th cycle, 2026-12-17): process change adopted.**
Path-exhaustion (multiple genuinely distinct access strategies hitting an
identical failure signature) is now an alternate trigger for the
monthly-retry list, alongside the existing consecutive-cycle rule.
IRNA and Mehr move to monthly retry now (5 distinct path types, identical
503 every time) — normal cadence stays a weaker bar than this, so no need
to wait for a literal 4th consecutive cycle when the evidence is already
this exhaustive. Fars stays on normal cadence pending the same test.
France 24 addition and the Oman-voice gap/fix proposal both accepted as
written — no objection, nothing to add.

**CEO review of the day's draft post (published as PR #69, seventh news
post): one real sourcing error caught and fixed before merge, not just
rubber-stamped.** Independently fetched both cited sources directly. Gulf
News's UKMTO-advisory details (241-26, starboard hit, 11nm NE of Limah,
0005 UTC 14 Dec, fire, no casualties reported) all verified verbatim —
clean. Al Jazeera's Nakilat/Al Kharsaah/crew-safety/"third incident"
claims all verified verbatim too — but the draft's claim that Al Jazeera
named a prior strike on the carrier "Glasgow" on 2 December does **not**
appear anywhere in the cited article: it says only "third incident" and
names just the one prior one ("Umm Salal," "last Tuesday"), without
naming or dating the first. This is the same fabricated-detail risk this
log has flagged as a standing tooling hazard before (vessel/incident
names not actually on the page) — this time the fabrication was a
second, uncited incident bolted onto an otherwise-correct citation, not
a wrong source entirely. **Corrected before publish, not sent back for a
redraft cycle**, since it was a small, specific, mechanically verifiable
fix (delete the invented detail, keep everything the source actually
supports). Flagging this pattern specifically for Newsroom's own
awareness: a named vessel + a specific date, attached to a true general
claim ("this is the Nth incident"), is exactly the shape of detail most
worth a second, literal re-read of the source text before it goes in a
draft, even when the surrounding sentence is accurate.

## 2026-12-18 (101st cycle, eighth dispatch)

**Sources polled.** Followed the day's breaking story rather than a cold
round-robin slice, since a major, multi-outlet development surfaced early:
Reuters-sourced reports (via Al Jazeera and gCaptain) that Iran hit at
least eight oil tankers in 24 hours, a wartime record, and the separate
sinking of the tanker *Lilac* off Djibouti on 16 December. Polled and
logged in `source-registry.md`: Al Jazeera English (new liveblog/article
items), gCaptain (three relevant items, all article URLs opened cleanly
this time), Press TV (two IRGC-statement articles, with exact article
URLs extracted as literal hrefs from the homepage rather than guessed —
this worked cleanly, unlike guessed-ID attempts on other Iranian outlets),
Iran International, Khaleej Times, The Peninsula (Qatar), Dawn, US
Treasury (re-polled, no Iran-sanctions release since 8 Dec, list unchanged
since 17 Dec), CENTCOM (re-polled direct site and a specific article URL,
both still HTTP 403; no CENTCOM statement on today's claims found via
search either, direct or secondary — a real, stated gap, not silence
read as agreement).

**New source added:** **The National** (UAE, Abu Dhabi — owned by
International Media Investments, a UAE-government-linked holding company,
editorially distinct from WAM) — opens directly, no paywall or login
wall. Closes a gap between the UAE's fully independent voices (Gulf News,
Khaleej Times) and its blocked state agency (WAM): The National sits
between the two in ownership and needs that distinction stated plainly
when cited, same as Al Jazeera's "state-funded but editorially separate"
label.

**Oman Observer retried** per the fix proposed in yesterday's
continuous-challenge audit (the 2026-12-11 DNS failure might have been
transient). Result: a *different* failure this time — the fetch tool
itself reported the host as outside this session's allowed network
domains and advised against retrying similar hosts. This reads as an
environment/session-level restriction, not a confirmed site-side block,
so it's flagged for the CEO/Build rather than written off — a different
session might reach it.

**Iran state-media standing block.** Tasnim, Yonhap, IRNA and Mehr are all
on monthly retry (next due ~mid-January 2027) and were not retried this
cycle; Fars remains on normal cadence but also wasn't retried today, since
cycle time went to the breaking story and new-source search instead —
carried forward, not abandoned.

**Two posts drafted**, both held in `company-memory/pending-copy/` for
CEO review:

1. `2026-12-18-reuters-eight-tankers-record-day-iran-navy-mines-violators.html`
   — Reuters' (via Al Jazeera and gCaptain) "at least eight tankers in 24
   hours" report, with its named incidents (Fujairah/*Ocean Loyalty*,
   *Mulberry*/Saudi Arabia, Basra drones, *Lilac*/Djibouti), set next to
   Iran's IRGC Navy statement (via Press TV) describing four tankers
   striking naval mines while "violating" its rules and declaring a "new
   phase" of Hormuz management. The real editorial point here is a framing
   contrast, not a numbers dispute: Western wire language calls these
   Iranian "hits"/"attacks," Iran's own state broadcaster calls them mines
   hitting rule-breakers, and the piece states plainly that neither source
   says whether the IRGC's four-tanker mine claim is inside or separate
   from the eight-tanker Reuters count. No CENTCOM/US/Gulf-state response
   to either account was found.
2. `2026-12-18-lilac-tanker-djibouti-india-search-missing-crew.html` — a
   dedicated piece on the *Lilac* sinking, since it carries genuinely new,
   separately-attributed detail beyond post 1's brief mention: UKMTO's own
   warning (250-26), India's Ministry of External Affairs statement and
   navy search involvement (12 Indian nationals aboard, two feared
   missing), and an explicit, unresolved discrepancy between Djibouti's
   port authority (four missing) and the Djibouti presidency as cited by
   Reuters (seven missing). Flagging the overlap with post 1 openly: both
   posts cover the *Lilac* incident at different levels of detail: the
   CEO may reasonably choose to run only one, or both, since they serve
   different reader questions (the broader pattern vs. this one ship's
   casualties).

**Correction made.** A residual fabricated detail — "Glasgow, 2 Dec,"
left in `signal-log.md`'s 2026-12-17 Newsroom entry from before the CEO's
same-day catch-and-fix on the *published* post — was found on review this
cycle and corrected in place in `signal-log.md`, with a dated note
explaining what changed and why, so the error doesn't propagate into
Research's reading even though it was already fixed in the post itself.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-18 "Newsroom
contribution" entry (the eight-tanker Reuters report, the *Lilac*
sinking/casualty discrepancy, and the IRGC's four-tanker mine/"new phase"
claim).

**Spend:** $0.

**Weekly goal check (week of 2026-12-13).** New source found: met (The
National). Registry coverage: story-driven today rather than round-robin,
a deliberate trade-off given the scale of the day's news — the round-robin
slice resumes next cycle. Posts: 2 drafted, both substantial and
multi-sourced, no padding.

**Proposed process note this cycle.** Today's Press TV retrieval worked
cleanly because the article URLs were extracted as literal hrefs from the
already-open homepage, rather than guessed from an ID pattern (which is
what has failed repeatedly for KUNA, SPA and WAM). Recommend treating
"extract the literal href from an already-open index/homepage" as the
standing first move for any JS-shell or guess-prone source, before trying
a guessed article ID — it has now worked twice (Al Jazeera's `/where/iran/`
on 2026-12-16/17, Press TV today) and failed zero times, versus guessed
IDs which have a near-100% failure rate in this registry's own history
(KUNA, SPA, WAM).

## 2026-12-19 (102nd cycle, ninth dispatch)

**Task this cycle:** resume the round-robin registry pointer (the 101st
cycle was deliberately story-driven instead); find at least one new source
or confirm one dead; check for anything new on the Strait of Hormuz since
yesterday's two posts; draft 1-3 balanced, attributed posts if the material
supports it.

**Round-robin pointer, resumed.** Polled the full slice due since the 100th
cycle (carried forward because the 101st cycle was story-driven): Lloyd's
List (still HTTP 403 — the holiday-pause risk flagged in
`weekly-plans/2026-12-13.md` still can't be confirmed or ruled out, since
the site itself is unreachable either way), S&P Global Commodity Insights
(still HTTP 403), Sabq (English, retried homepage instead of an article URL
— still HTTP 403, a site-wide block not a single-URL issue), Intellinews
(retried a section URL — now a plain HTTP 403, a **different** signature
from the JS/CAPTCHA interstitial seen 2026-12-15, logged as a change of
block type rather than treated as the same result), Saudi Aramco News &
Media (open, release list unchanged since the last check, no Hormuz item),
Xinhua English (open, no Hormuz item, same standing thinness as Global
Times), Kpler's blog (open, 101 post titles listed; one new, not-yet-opened
lead flagged: "Mideast Gulf freight: A correction, not a collapse," 14 Dec),
and **Maritime Executive**, opened at a specific article URL for the first
time rather than just its headline list — this is where today's actual news
came from (see below). Full detail in each row, `source-registry.md`.

**What's new since yesterday.** Maritime Executive's homepage led to four
pieces of genuinely new material: (1) Iran submitted documents to the IMO's
Maritime Safety Committee this week calling the US blockade unlawful,
countered by unnamed US officials citing Iran's own attacks and a
CENTCOM-attributed 300+-diverted/15+-disabled count (17 Dec); (2) the
tanker *Lilac*, reported by this blog's own 18 Dec post (via UKMTO/gCaptain)
as having "subsequently sunk," is instead described as adrift with
firefighting still under way (18 Dec) — a real reversal of a fact already
published, not a minor update; (3) satellite/OSINT analysts named the
tanker struck ~0005 GMT 14 Dec east of Musandam — the same time/place as
the already-logged UKMTO Limah advisory 241-26 — as the *Acers*, with an
Iranian military spokesman mocking the strike (14 Dec); (4) a loosely
sourced "14 ships hit in three days" claim (17 Dec) that doesn't match or
mention the already-covered Reuters eight-tankers-in-24-hours figure.
Separately, Press TV's homepage (checked directly) carried two further 18
Dec IRGC/Iran statements not previously registered: a "Persian Gulf Strait
Authority" leniency announcement with a 31 Dec deadline, and a forward-dated
(from 1 Jan 2027) 24-month ban on vessels that called at Israeli ports. A
direct check of IMO's own Media Centre page, prompted by needing to verify
a 171-incident/27-death figure Maritime Executive attributed to the IMO,
found a lower, more recent official count (25 deaths, 6 Nov briefing) —
logged as an unresolved discrepancy between two sources, not resolved
either way.

**Two new sources added, both Yemen, both prompted directly by today's lead
story** (the Houthi movement is suspected, but has not claimed, the *Lilac*
attack — this blog had no Yemeni voice of any kind before today to check
that against): **Al Masirah (English)** (`english.masirahtv.net`), the
Houthi movement's own English-language broadcaster — opens directly, no
login wall, carries a live breaking-news ticker; checked specifically for
any *Lilac*/Djibouti mention and found none. **Saba News Agency (Aden)**
(`sabanew.net`), Yemen's internationally recognised government's official
agency (distinct from the Houthi-controlled rival `saba.ye`, tried today and
still HTTP 403, logged in Candidates) — opens directly; same negative check,
same result. Both closures are logged as a stated gap in today's post, not
treated as evidence either way.

**Three posts drafted**, all in `company-memory/pending-copy/` for CEO
review:
1. `2026-12-19-lilac-tanker-adrift-not-sunk-houthis-suspected.html` —
   states plainly that this blog's own prior post (18 Dec) reported the
   *Lilac* sank, per UKMTO via gCaptain, and that Maritime Executive's 18
   Dec report revises that to adrift-with-firefighting; sets the competing
   missing-crew counts (four, per Djibouti's port authority; seven, per the
   Djibouti presidency via Reuters) side by side without resolving them;
   states Houthi suspicion without a claim, and reports the negative checks
   of both new Yemeni sources.
2. `2026-12-19-iran-strait-authority-leniency-offer-israel-port-ban.html`
   — Iran's self-declared "Persian Gulf Strait Authority" leniency
   announcement and the Israel-port transit ban, attributed throughout to
   Press TV/Iranian state and military sources, with the latest unverified
   IRGC mine claim folded in as context; states plainly that no US, Gulf
   state, IMO, shipowner or insurer response was found.
3. `2026-12-19-iran-imo-complaint-us-blockade-centcom-response.html` — the
   IMO submission and the US officials'/CENTCOM's countering claims, with
   the IMO-figure discrepancy stated as an open gap rather than silently
   taking the higher secondary-sourced number.

**Not written up as posts today, logged as leads for a future cycle
instead of padding today's count:** Al Jazeera's 18 Dec report (bylined
Heba Habib) on Iran's UN-level compensation demand against Bahrain, Saudi
Arabia, Qatar, the UAE and Jordan (no response from any of the five found);
the *Acers* identification and the Iranian spokesman's mocking quote; the
loosely-sourced "14 ships in three days" claim. All three are logged in
`signal-log.md`'s 2026-12-19 entry with full detail and reliability grades
so the next cycle (Newsroom or Research) doesn't have to re-find them.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-19 "Newsroom
contribution" entry — the *Lilac* status reversal, the two Yemen-source
negative checks, the PGSA leniency/Israel-port-ban claims, the new IRGC
mine claim, the IMO-submission/CENTCOM claims, and the IMO incident/death-
toll discrepancy specifically flagged for Research's and the CEO's
awareness before either figure is ever used as model input or published
context.

**Proposed process note this cycle (supplementary — this week's required
proposal was already made 2026-12-18; offered anyway since it's directly
evidenced by today's work):** when a post states that one side is
"suspected" of an attack while another side hasn't claimed it (today:
Houthis and the *Lilac*), check that suspected side's own media directly
for a mention (not just a claim) before publishing, the way today's post
checked Al Masirah and Saba (Aden) and reported the negative result
explicitly. This is a small, mechanical addition to the existing
"attribute every claim" rule that specifically serves "show the range of
accounts" on attribution-contested incidents, and it only became possible
today because a Yemeni voice finally exists in the registry.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented; the two new
Yemeni sources, Maritime Executive, Press TV, Al Jazeera and the IMO page
were all read directly, free and unauthenticated.

**Next cycle's pointer (due 103rd cycle):** the next most-stale rows,
continuing in table order from where today's slice left off: UKMTO (direct
retry, though its secondary route stays the main channel), Splash247,
Hellenic Shipping News, MarineLink, Nikkei Asia (try a specific article
past the meter, not just the homepage), Korea Herald, @UK_MTO (X, via
search), and Iranian officials' X posts (via search) — all last
individually checked 2026-12-11, now the registry's most stale entries.
Whoever runs the 103rd cycle: poll these regardless of that day's
headlines, then set the next slice from the following unpolled/most-stale
rows, and update this section in place. Also outstanding, carried forward
rather than dropped: Fars News Agency's normal-cadence retry (not touched
this cycle), KUNA's search-for-a-real-article-URL task, and opening Kpler's
14 Dec "Mideast Gulf freight" post before citing it.

## 2026-12-20 (103rd cycle, tenth dispatch)

**Task this cycle:** continue the round-robin registry pointer in table
order from where the 102nd cycle left off (UKMTO direct retry, Splash247,
Hellenic Shipping News, MarineLink, Nikkei Asia, Korea Herald, @UK_MTO via
search, Iranian officials' X posts via search), plus the outstanding Fars
News retry, KUNA real-article-URL search, and opening Kpler's 14 Dec
"Mideast Gulf freight" post; check the three carried-forward leads
(Al Jazeera compensation demand, the *Acers* identification, "14 ships in
three days") for new developments; draft 1-3 posts if the material
supports it.

**Registry slice polled, full detail in `source-registry.md`'s 2026-12-20
entry.** UKMTO: direct retry, still HTTP 403 (third confirmed block).
Splash247: homepage still open with dated headlines, but a specific
article URL (both a homepage-guessed one and the real one found via
search) returned HTTP 403 on direct fetch — a new, narrower finding that
the homepage isn't blocked but individual articles are; downgraded to
headline-level access pending a fix. Hellenic Shipping News: open, no
Hormuz-specific headline at check time. MarineLink: open on retry after
one timeout; gave a working secondary route to UKMTO advisory text (15,
16 Dec items). Nikkei Asia: searched for a specific December article per
the standing instruction; none found in several related queries, so even
the meter itself couldn't be tested — fourth consecutive cycle with zero
usable Nikkei content. Korea Herald: open, still no Hormuz item, third
consecutive negative check. @UK_MTO (X) and Iranian officials' X posts:
both searched again; no December 2026 post found by either, only
pre-December items resurfaced — logged as a continuing dead end via this
route, with December Iranian-official statements instead reaching this
blog through Press TV/Al Jazeera's own reporting of briefings, not X
directly. Fars News Agency: a fifth distinct URL pattern tried, still
HTTP 503 — fourth consecutive cycle with the identical signature, treated
as a standing block with only passive search-monitoring from here. KUNA:
a `site:kuna.net.kw`-style search for a real article URL, third
consecutive cycle with the same negative result (every hit a third party
citing KUNA, not a KUNA page) — recommend the next cycle try a genuinely
different method rather than repeat this search pattern. Kpler's 14 Dec
"Mideast Gulf freight" post: opened directly, gave a dated, attributed
Hormuz crude-clearance figure (7.5 Mb/d, week to 12 Dec, roughly half the
13.5 Mb/d pre-war baseline it cites) and VLCC-freight figures, now logged
in the registry's Active row and handed to Research via `signal-log.md`.

**New source added:** Cyprus Mail (Cyprus, independent media) — opened
directly via a specific article URL found through search; gave the most
detailed single-outlet account of a named vessel's ownership, flag and P&I
insurer found in the registry to date, and closes a standing gap (no
Cypriot voice existed before today). Full detail in `source-registry.md`'s
Active sources table.

**Carried-forward leads, checked for developments.** The Al Jazeera
compensation-demand lead cleared up on direct read: Al Jazeera's 18
December article (bylined Heba Habib) is a renewal of an April 2026 demand,
carrying a fresh quote from Foreign Ministry spokesperson Esmaeil Baghaei
("We will not let this matter go, and they must pay compensation"); no
response from Bahrain, Saudi Arabia, Qatar, the UAE or Jordan was found in
that article or in a fresh search this cycle. The *Acers* identification
lead cleared the blog's own attribution bar: Cyprus Mail (read directly),
Maritime Executive (read directly), and Greek Reporter/Greek City Times
(read via search index after both returned HTTP 403 on direct fetch) all
independently name the same vessel with matching ownership/flag/incident
detail, even though Iran's mine claim stays unlinked to it by name
everywhere checked. The "14 ships in three days" claim was checked again;
no second source found, still a single-sourced lead not used in a post.

**What's new since yesterday, beyond the carried-forward leads.** Al
Jazeera's 19 December explainer on Iran's IRGC statement that it will
watch ship-to-ship oil transfers "with greater sensitivity" carried a rich
set of differing flow-level figures (UKMTO, CENTCOM, Reuters, the Wall
Street Journal, Kpler, Windward, Xeneta) that disagree depending on metric
and source — used as today's main post. A 20 December Al Jazeera live blog
surfaced an unconfirmed, undated, no-detail IRGC claim of four tankers hit
by mines and a "greater risk" warning from Iran's top military commander,
Ali Abdollahi; this was **not** written up as a post — too thin (no time,
no location, no confirmation, no CENTCOM response, and no dated statement
from Abdollahi found anywhere else) — and is logged as a lead for the next
cycle instead.

**Three posts drafted**, all in `company-memory/pending-copy/` for CEO
review:
1. `2026-12-20-irgc-ship-to-ship-transfers-flow-estimates-diverge.html` —
   Iran's IRGC statement on ship-to-ship transfers plus the diverging
   UKMTO/CENTCOM/Reuters/WSJ/Kpler/Windward/Xeneta flow and transit
   figures Al Jazeera's 19 Dec report cited, with no verdict on which
   figure is right and explicit note that no US/CENTCOM response to the
   mine claim was reported.
2. `2026-12-20-acers-tanker-named-abandoned-musandam-iran-mine-claim-unlinked.html`
   — resolves the carried-forward *Acers* lead: names the vessel per four
   independent outlets, states UKMTO's own advisory did not name it, and
   states plainly that no outlet links Iran's mine claim to this vessel
   specifically and no owner/manager/flag-state or UKMTO statement
   confirming the identity had been published at the time of writing.
3. `2026-12-20-iran-renews-compensation-demand-five-arab-states-silent.html`
   — resolves the carried-forward compensation-demand lead: Baghaei's
   renewed demand, the April-2026 origin, two independent analysts'
   assessments (not official statements), and the stated absence of any
   response from the five named states.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-20 "Newsroom
contribution" entry — Kpler's 7.5 Mb/d Hormuz-clearance figure, the
UKMTO-174-transit/US-209-transit figures and the Windward/Xeneta attack
counts, the *Acers* vessel-identity confirmation, Baghaei's renewed
compensation demand, and the thin 20 Dec four-tanker/Abdollahi lead —
all with reliability grades and the explicit note that none of these move
the model this cycle.

**Proposed process note this cycle.** Splash247 today showed a pattern
worth naming as a standing check: a source's homepage being open does
**not** imply its individual article URLs are open too (Splash247's
homepage gave clean, dated headlines; both a homepage-guessed article URL
and the actual article URL found via search returned HTTP 403). This is
the mirror image of the KUNA/SPA/WAM "JS-shell homepage, guessed-ID
article" failure mode already in the registry's history, and of the
Press TV/Al Jazeera "article URLs work, homepage didn't need to" success
documented in recent cycles. Recommend the registry's access column
distinguish homepage-level from article-level access explicitly for every
source going forward (not just when a discrepancy is found), since both
directions of mismatch have now occurred and either one silently breaks a
future citation if assumed rather than checked each time.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented. Greek City
Times and Greek Reporter were read via WebSearch's indexed snippets, not
by direct page fetch, after both returned HTTP 403 — disclosed as such in
the post's own source list, consistent with "read, don't scrape" (search
is a reading method) and with being transparent about the access method
used for each citation.

## 2026-12-21 (104th cycle, 11th dispatch)

**Task this cycle:** poll the 103rd cycle's named stale slice (Lloyd's List,
S&P Global, Sabq, Intellinews, the wire-service/tool-side group, KUNA,
Fars), seek at least one new source, check for new developments since
20 December and on the three named follow-ups (Acers abandonment, the
compensation demand, ship-to-ship transfer monitoring), draft 0-3 posts,
and do this week's continuous-challenge deep audit with an explicit
writeup.

**Registry slice polled, full detail in `source-registry.md`'s 2026-12-21
entry.** Lloyd's List, S&P Global, Sabq and Intellinews: all re-tried,
all unchanged (still the same HTTP 403 seen last cycle on each). The
wire-service group (Reuters, AP, BBC, Kyodo, NHK World): all five still
an outright tool-side fetch failure, unchanged. KUNA: tried a plain,
unqualified `site:kuna.net.kw` search (a genuinely different query shape
from the three prior topic-qualified attempts) — the search tool still
does not appear to honor the `site:` operator for this domain; fourth
consecutive negative result. Fars: searched for a working mirror domain
(the approach that worked for Press TV) rather than retrying a known
URL directly — no mirror found, sixth distinct approach tried overall,
still no access route.

**New source added:** Roya News (English) (Jordan, independent media) —
opens directly, no login wall. Found specifically because Jordan is one
of the five Arab states Iran's foreign ministry has twice demanded
compensation from (per this blog's 18 and 20 December posts), and the
registry had no Jordanian voice to check for any response. Checked
directly for the Strait of Hormuz and the compensation story: neither
mentioned at check time — logged as a stated gap, not evidence either
way. Petra (Jordan's official state news agency) and the Jordan Times
were both tried and found blocked (HTTP 403); logged in Candidates.

**Fox News checked and not added.** While sourcing a verbatim quote for
Secretary of State Rubio's Hormuz remarks (see below), Fox News's politics
and Iran-category pages were fetched directly and both opened cleanly,
no paywall — but neither surfaced the specific Rubio/Hormuz interview
this cycle (the Iran category page's newest items were from mid-2025).
Logged as a near-miss in the registry rather than added, since the access
route is unconfirmed for this beat specifically; worth a more targeted
retry (its video/transcript section specifically) before adding.

**What's new since 20 December, found largely via today's Press TV,
gCaptain and Shafaq News checks rather than the stale-row slice.**
US Secretary of State Marco Rubio told Fox News, per Shafaq News's 20
December report, that Hormuz shipping has recovered to about 80% of
normal levels (20-30 ships/night) — a figure that sits in direct tension
with UKMTO's own count, reported via Al Jazeera two days earlier, of 174
transits in a week being about 80% *below* pre-war levels. Neither report
reconciles the other. Reuters (via gCaptain) and Shafaq News independently
reported a drone struck the tankers SHT2 and Ophelia1 at Iraq's Basra port
on 20 December, the third such Basra-area drone incident since 15
December; no group claimed responsibility. Iran's IRGC navy reported two
further, separate two-tanker mine-strike claims, on 19 and 20 December,
continuing the pattern this blog has covered since 15 December; no
CENTCOM or other independent response to either specific claim was found,
though a direct re-read of Press TV's 14 December article confirmed (see
below) that CENTCOM has disputed at least one earlier, specific claim
(the Acers) by name this month.

**Follow-up on the three named leads.** *Acers abandonment*: a direct
re-read of Press TV's 14 December article, prompted by wanting to resolve
an ambiguity in our own 20 December Acers post, confirms that CENTCOM's
X post specifically named the Acers in disputing (via satellite imagery)
that it was burning, and that IRGC spokesman Mohebi's "routine smoke
signal" reply was itself a direct, named parody of that claim — our 20
December post said Maritime Executive's version of the quote "did not
tie explicitly to the Acers by name"; Press TV's own article resolves
that it does. This is new confirming detail, not a factual error in the
published post, so it is not treated as a correction; flagged to the CEO
as a candidate for a short dated addendum if judged worthwhile, and
logged in `signal-log.md`. *Compensation demand*: no response from
Bahrain, Saudi Arabia, Qatar, the UAE or Jordan was found in a fresh
check (including via the new Roya News source for Jordan specifically).
*Ship-to-ship transfer monitoring*: no new IRGC statement on this specific
measure found since the 19 December report already covered; today's
Rubio/UKMTO divergence story supersedes it as the most newsworthy
flow-related development.

**Three posts drafted**, all in `company-memory/pending-copy/` for CEO
review:
1. `2026-12-21-rubio-80-percent-normal-ukmto-80-percent-below-prewar.html`
   — sets Rubio's "80% of normal" claim next to UKMTO's own "80% below
   pre-war" count, attributed to Shafaq News and Al Jazeera respectively,
   with neither side's figure treated as a verdict on the other.
2. `2026-12-21-basra-drone-strikes-sht2-ophelia1-third-incident.html` —
   the 20 December Basra drone strike on SHT2 and Ophelia1, corroborated
   by two independent outlets (Reuters/gCaptain and Shafaq News), set as
   the third such incident since 15 December; no claim of responsibility.
3. `2026-12-21-irgc-two-more-mine-claims-19-20-december.html` — the two
   new, separate two-tanker mine-strike claims (19 and 20 December),
   continuing the already-covered series, with the CENTCOM/Acers exchange
   added as context showing CENTCOM has engaged at least one specific
   claim by name this month, distinct from these two latest ones.

**Continuous-challenge deep audit this cycle (required weekly item for
the week of 2026-12-20; not yet done in the 103rd cycle's dispatch).**
Audited post 1 above (the Rubio/UKMTO post) in depth, opening every
source used and asking what perspective, region or language is missing:

- **Sources actually used:** Shafaq News (Iraq, independent media) for
  the Rubio figure; Al Jazeera (Qatar, state-funded) for the UKMTO
  figure. Both opened directly and read in full before the post was
  drafted.
- **What's missing, specifically:**
  - **No primary-source quote for Rubio.** Shafaq's own report says it
    is a paraphrase, not a verbatim quotation, of a Fox News interview.
    This blog does not have a reliable route to Fox News's own
    transcript or video, or to a State Department transcript
    (`state.gov/press-releases/` returned HTTP 403 when tried this
    cycle) — so a senior US official's own words reach this blog only
    third-hand (Fox interview &rarr; Shafaq's paraphrase &rarr; this
    post), a longer chain than most of this blog's other US-official
    citations (which usually quote CENTCOM/Treasury statements
    directly).
  - **No UKMTO statement in UKMTO's own words.** UKMTO's site remains
    blocked; the 174-transit figure reaches this blog only via Al
    Jazeera's citation, not UKMTO's own advisory text.
  - **No Gulf-producer voice** (Saudi, UAE, Omani, Qatari official or
    media) saying what they see on their own loadings or export volumes
    — a reasonable third account of "how much oil is actually moving"
    distinct from a US official's and a UK maritime authority's.
  - **No Iranian state-media reaction to Rubio's specific "80% of
    normal" claim** was checked for or found this cycle — Iran has
    disputed US claims about the strait's status before (the mine-free
    declaration, the Acers dispute), so a reaction to this one, if any
    exists, was not sought out specifically.
  - **No independent analytics firm's reconciliation.** Kpler, Windward
    and Xeneta all have their own, different figures already cited in
    this blog's 19 December post, but none of them has been checked
    for a view that explicitly addresses or reconciles Rubio's "80% of
    normal" framing against UKMTO's "80% below" framing.
- **Why this matters:** the post, as drafted, is balanced in the sense
  required (two attributed, dated claims set side by side, no verdict),
  but a reader is left with only an American official's and a British
  maritime authority's accounts of the same underlying question — both
  are "Western"/Five-Eyes-adjacent voices in the loosest sense, and nothing
  from a Gulf producer, Iran, or a neutral third-country analyst narrows
  or widens that gap. This is a real, specific gap, not a hypothetical
  one, and it is the kind of gap this blog's editorial line exists to
  surface rather than paper over.

**Proposed operational change this cycle:** when a post's central claim
originates in a TV interview reported only in paraphrase by a secondary
outlet (as Rubio's did here), actively check that network's own site for
the clip, transcript or article before publishing, the same way this
cycle checked Fox News directly (even though it didn't turn up the
specific interview this time). If the primary network can't be reached
or doesn't carry it, the post should say explicitly that the quote is a
secondary paraphrase, not a verbatim quotation — this post does say so
("Shafaq's report did not include a verbatim quotation of Rubio's
remarks"), which is the right practice; the proposed change is to make
checking the primary broadcast outlet a standing step before writing,
not just a note added after the fact when the paraphrase caveat is
already obvious. This is a small, mechanical addition in the same spirit
as the 2026-12-19 process note (checking the "suspected" side's own
media directly) and the 2026-12-20 note (checking article-level, not
just homepage-level, access) — each cycle's proposal has targeted a
different, specific gap exposed by that day's own sourcing work, not a
generic claim.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-21 "Newsroom
contribution" entry — the Rubio 80%-of-normal figure set against the
already-logged UKMTO 80%-below figure, the Basra SHT2/Ophelia1 drone
strike, the 19/20 December mine claims, and the Acers/CENTCOM
sourcing clarification — all with reliability grades and the explicit
note that none of these move the model this cycle.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Next cycle's pointer (due 105th cycle):** the round-robin's weekly-cadence
rows not touched in the last two slices are now the most stale: JMIC/
MSCIO (last checked 17th), MARAD (17th), Global Times (16th), France 24
(17th), The National (18th), and the SPA/WAM article-permalink retry
(both last checked 17th, same open fix-idea). Also outstanding: a more
targeted Fox News check (its video/transcript section specifically) to
decide whether to add it; and the gCaptain Bloomberg-sourced Hormuz
war-insurance-premium piece (McGill and Partners', Marsh's own brokers
quoted, ~7% of ship value in war-risk premiums) flagged today but not
yet written up — a strong candidate for the next cycle if nothing
fresher displaces it. Whoever runs the 105th cycle: poll these regardless
of that day's headlines, then set the next slice from the following
unpolled/most-stale rows, and update this section in place.

**Next cycle's pointer (due 104th cycle):** continue the round-robin from
the next most-stale rows (the ones not touched in this slice or the
102nd's): Lloyd's List (still unreachable, holiday-pause status
unconfirmable either way), S&P Global Commodity Insights, Sabq (English),
Intellinews, and the wire-service/tool-side-failure group (Reuters, AP,
BBC, Kyodo, NHK World) — all worth a fresh direct retry to see if the
tool-side failure has lifted. Also retry KUNA with a genuinely different
method (its own Arabic search function, not another `site:` query) and
Fars News Agency with a mirror-domain search (the approach that worked for
Press TV, not yet tried for Fars). Follow up on today's thin 20 December
IRGC four-tanker/Abdollahi lead if any confirming detail (time, location,
CENTCOM response) surfaces.

## 2026-12-22 (105th cycle, 12th dispatch)

**Task this cycle:** continue the round-robin registry pointer in table
order from where the 104th cycle left off (JMIC/MSCIO, MARAD, Global
Times, France 24, The National, SPA/WAM article-permalink retry); seek
at least one new source or confirm one dead with a reason; check for
anything new since 21 December; draft 1-3 posts if the material supports
it; self-check every draft against fabricated details, false
quotation-mark framing, and misattribution before handoff.

**Registry slice polled, full detail in `source-registry.md`'s
2026-12-22 entry.** JMIC/MSCIO homepage: unchanged, still product names
only. MARAD: still HTTP 403, unchanged since 11 Dec. Global Times: open,
re-confirmed thin (only a Tehran photo caption, no Hormuz/tanker item) —
now four consecutive checks with nothing on this beat. France 24: open,
two Iran items, neither Hormuz-specific. The National: open, surfaced a
new 21 Dec item ("One killed and two injured in projectile attack on
Saudi Arabia's Jazan port") judged outside this blog's Hormuz-oil-flow
beat and not followed up; its ship-to-ship-transfer item was already
covered via Al Jazeera. SPA/WAM permalink retry: not attempted again
this cycle — no new idea beyond the repeatedly-null search-for-a-
permalink approach, so skipped rather than repeating a known dead end.
The outstanding Fox News video/transcript check and the gCaptain
war-insurance piece were both superseded again by the day's breaking
material and carried forward once more.

**New source added: DNV** (`dnv.com/news`) — Norway, a ship
classification/technical-standards society, a kind not previously
represented in the registry (distinct from media, data vendors and
maritime authorities). Opens directly, no login wall; no Hormuz-specific
item at check time (its December list is IMO-committee and
vessel-certification news), logged as a stated gap. Relevant going
forward given class societies' role in IMO security-rule changes (e.g.
MSC 112's counter-drone/ISPS discussion, used in today's second post).

**What's new since 21 December.** gCaptain surfaced three fresh items:
a JMIC/UKMTO update (tanker and bulk carrier struck by unidentified
projectiles in the Strait on 20 Dec, plus a third incident off Sohar,
Oman; JMIC's 20 Dec advisory raised its confirmed-Hormuz-strike tally to
14 since 1 December and kept the SEVERE threat level); an IMO story
quoting Secretary-General Arsenio Dominguez's "words alone will not
protect a single seafarer" remark to MSC 112, with a global
15-ships/8-seafarers figure for the meeting week; and a tanker-fire
rescue off Sri Lanka judged not Hormuz-connected and not used. The IMO
quote and figure were independently verified by opening the IMO's own
press-briefing page directly (its literal href extracted from the
briefings index, not guessed) — both matched gCaptain's account
verbatim. Al Jazeera's `/where/iran/` index, on a first pass, returned a
headline combination ("Iran attacks Kuwait air base; 3 Iranians among 4
killed in Iraq strike") unusual enough, given this registry's past
fabrication near-misses (the 2026-12-16 "Al Kharsaah" episode
specifically), to warrant a second, explicit "quote the literal text,
do not infer" re-fetch before relying on it. The re-fetch confirmed both
the headline and its href are genuinely on the page. Press TV's homepage
(literal hrefs extracted directly) separately carried Iran's own account
of a new mine/drone-downing claim east of the strait and the Kuwait
Patriot-strike claim, framed as retaliation for an unconfirmed alleged
US strike near Jask. Roya News (Jordan) independently corroborated the
Iraq casualty figure via an Iranian consulate statement.

**Editorial call: the Kuwait airbase strike and the Iraq drone strike
were not written up as a post**, despite being well-corroborated (two
independent outlets agree on the Iraq casualty figure, and Kuwait's own
military confirmed air-defense activity). Reasoning: neither involves a
vessel, cargo or transit figure — this blog's beat is the Strait of
Hormuz and oil flows through it, and a land-based airbase/drone strike
in Kuwait and Iraq sits outside that beat even though Iran links it
rhetorically to an alleged Hormuz-region (Jask) strike. Logged in full
in `signal-log.md` instead, flagged for Research/CEO discretion in case
the alleged Jask target turns out to be flow-relevant (e.g. a coastal
radar/monitoring site) once more detail surfaces. This is a judgment
call, not a hard rule, and worth the CEO's own view on where the beat's
edge should sit as regional escalation continues.

**Two posts drafted**, both in `company-memory/pending-copy/` for CEO
review:
1. `2026-12-22-jmic-tally-14-vessels-ukmto-two-more-struck.html` — the
   UKMTO/JMIC incident and tally update, with CENTCOM's 174-redirected/
   7-disabled blockade figure set against (not reconciled with) its
   earlier, different ~300/15 figure already in this blog's 19 December
   post — both attributed, neither resolved.
2. `2026-12-22-imo-dominguez-words-alone-wont-protect-seafarers.html` —
   the IMO Secretary-General's MSC 112 statement and the global 15-ships/
   8-seafarers figure, explicitly stated as a global count not broken
   down by region, distinct from JMIC's Hormuz-specific 14-since-1-Dec
   count in post 1 — the post states plainly that no source reviewed
   reconciles the two or confirms how many of the 15 occurred in Hormuz.

**Self-check against the three recurring error patterns, done before
handoff:**
- **Fabricated details:** every named figure, quote and date in both
  drafts was checked against a direct, literal-quote fetch of its
  primary or best-available source (IMO's own briefing page for the
  Dominguez quote; gCaptain and Al Jazeera's own text for the JMIC/
  UKMTO/CENTCOM figures). The one headline that read as potentially too
  convenient (the Kuwait/Iraq combination) was independently re-verified
  before being logged at all, let alone used.
- **False quotation-mark framing:** every quoted phrase in both drafts
  ("words alone will not protect a single seafarer"; "those with the
  power to act do not demonstrate the will to protect crews"; "remain
  unconfirmed by official or national authorities"; "has not been
  established") was checked against the literal fetch output word for
  word before being placed in quotation marks.
- **Misattribution:** corrected one date-precision slip caught on
  self-review before this handoff — a CENTCOM figure Al Jazeera
  attributed to a Sunday (20 Dec) statement, reported in a 21 Dec
  article, was initially drafted as "CENTCOM said on 21 December";
  fixed to "CENTCOM said on Sunday, 20 December" to match the source's
  own dating before the statement was made, not when it was reported.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-22 "Newsroom
contribution" entry — the JMIC 14-since-1-Dec tally and new UKMTO
incidents, the second distinct CENTCOM blockade-figure (174/7, vs the
~300/15 figure already logged), the IMO's global 15-ships/8-seafarers
figure (flagged explicitly as not Hormuz-specific, to avoid future
conflation with JMIC's count), and the Kuwait/Iraq land-strike material
logged in full despite not becoming a post.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Next cycle's pointer (due 106th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: Saudi Aramco News &
Media (last checked 19th), Xinhua English (19th), Nikkei Asia (20th),
Korea Herald (20th), @UK_MTO/Iranian-officials' X search (20th), and
Lloyd's List/S&P Global/Sabq/Intellinews/the wire-service group (all
21st). Also outstanding, carried forward again: the targeted Fox News
video/transcript-section check, the gCaptain Bloomberg-sourced
Hormuz war-insurance piece (not yet written up), and the SPA/WAM
permalink search (worth trying a genuinely different method next time
rather than repeating the same null search). Whoever runs the 106th
cycle: poll these regardless of that day's headlines, then set the next
slice and update this section in place.

**Weekly goal check (week of 2026-12-20).** New source found or
confirmed dead: met again (DNV). 1-3 posts/day cadence: met (2 today,
both multi-sourced, no padding). Continuous-challenge deep audit: not
repeated this cycle (last done 21 Dec per that cycle's log entry);
should recur at least once more before the week closes if not already
judged satisfied by the CEO.

**Proposed process change this cycle:** today's near-miss with Al
Jazeera's Kuwait/Iraq headline (unusual, but this time genuinely real on
a literal re-fetch) and the 2026-12-16 "Al Kharsaah" episode (unusual,
and fabricated) look identical at first glance — both are a single-fetch
summary naming something dramatic and specific. The only way to tell
them apart has been a second, explicit "quote literally, don't infer"
re-fetch each time. Recommend formalizing this as a standing rule, not
just a recurring habit: **any headline or claim that would itself be the
lead of a post, surfaced by a single, non-literal-prompted fetch, gets
one explicit literal re-fetch before it is used or even logged as a
lead** — cheap, and it has now correctly cleared a true headline once and
caught a false one once.

## 2026-12-23 (106th cycle, 13th dispatch)

**Task this cycle:** continue the round-robin registry pointer from where
the 105th cycle left off (Saudi Aramco News & Media, Xinhua English,
Nikkei Asia, Korea Herald, @UK_MTO/Iranian officials' X search, Lloyd's
List/S&P Global/Sabq/Intellinews/wire-service group); seek at least one
new source or confirm one dead with a genuinely new method; distinguish
homepage-level vs article-level access explicitly; check Nikkei Asia
again and flag for deprioritization if now 5-6 consecutive empty cycles;
retry KUNA via its own Arabic search function rather than another
`site:` query; check for new developments since 22 December and draft
1-3 posts if the material supports it; double-check every quote for
wrong-person attribution and paraphrase-as-quote before handoff.

**Registry slice polled, full detail in `source-registry.md`'s
2026-12-23 entry.** Saudi Aramco News & Media: open (homepage-level
release list), unchanged since 19 Dec, no Hormuz item. Xinhua English:
open (homepage-level), no Hormuz/Iran item. Nikkei Asia: searched again
for a specific December article (not just the homepage); still none
found — **now five consecutive cycles with zero usable content; flagged
below for CEO-confirmed deprioritization**, not actioned unilaterally.
Korea Herald: open (homepage/section-level), no Hormuz item, fourth
consecutive negative check. @UK_MTO on X: searched again, still no
December post (fifth confirmed dead end). Iranian officials' X posts:
searched again (Larijani/Araghchi/Baghaei), still no December post.
Lloyd's List, S&P Global Commodity Insights, Sabq English, Intellinews:
all four retried at the same URLs as last cycle (homepage-level for all
four), all still HTTP 403, unchanged — three to four consecutive cycles
each, full detail and per-source consecutive-cycle counts in the
registry rows themselves (this cycle explicitly distinguishes
homepage-level access from article-level access was not separately
testable for any of these four, since all four are blocked before any
article page is reached).

**KUNA: tried the Arabic search function this cycle, as instructed,
instead of another `site:` query.** Fetched `kuna.net.kw/ar` directly
(homepage-level): same JS-shell result as the English homepage — a
title only, no visible search box, form or article text in the content
returned to this tool. Searched for KUNA's documented search-URL
pattern directly; none surfaced. Found and tried one new candidate
route, a Kuwaiti e-government "KunaReader" portal that appeared in
search results as a possible reader/mirror for KUNA content —
**HTTP 403**, a new and different dead end, not a repeat of a prior
test. KUNA remains blocked by every method tried across six-plus
distinct approaches now; recommend the next cycle try a news-aggregator
publisher-page route instead of another KUNA-domain attempt (left in
the registry's KUNA row for whoever runs the 107th cycle).

**Nikkei Asia — recommend deprioritization, per the standing
instruction.** As of 2026-12-20 this was flagged "fourth consecutive
cycle... consider deprioritizing... if this continues two more
cycles." Today's check is the fifth, still empty. Recommending (not
unilaterally actioning, since the monthly-retry list is a CEO-adopted
standing rule) that Nikkei Asia move to monthly retry alongside
Tasnim/Yonhap, freeing cycle time for a fresh Kyodo/NHK World retry or
another Japan-angle route. Flagged in the registry for the CEO to
confirm.

**What's new since 22 December, found via gCaptain, Shafaq News and
Press TV rather than the stale-row slice.** Two substantial, separate
developments:

1. **CENTCOM said it disabled the Panama-flagged M/V Ken G** in the Gulf
   of Oman on 22 December, calling it (per gCaptain's own count) the
   eighth vessel disabled for blockade violations since July. Confirmed
   independently by Shafaq News (which carried CENTCOM's own embedded X
   post) and, in headline form only, by Al Jazeera's 22 December live
   blog. The two outlets gave two different, unreconciled figures for
   CENTCOM's total redirected-vessel count (gCaptain: ~175; Shafaq: 170
   "as of December 11") — a third distinct CENTCOM figure this month,
   alongside the 174/7 figure (20 Dec, via Al Jazeera) and the ~300/15
   figure (17 Dec, via Maritime Executive) already logged. CENTCOM's own
   running totals have now varied across its own statements three times
   this month without explanation from CENTCOM itself.
2. **A wave of attacks across the wider Gulf on 22 December**: Iran's
   IRGC Navy claimed four tankers caught fire in the Strait in two
   separate incident types (unauthorized ship-to-ship transfer; mine
   strikes), per Press TV; separately, gCaptain reported UKMTO/JMIC
   logging seven vessels struck since Sunday across the UAE, Jizan,
   Iraq, Hormuz and Oman, naming no vessel and saying responsibility for
   most "has not been established"; Qatar's Nakilat named its LNG
   carrier *Al Shamal* as struck (third Nakilat incident this month,
   after Umm Slal and Al Kharsaah), per Shafaq News; Yemen's
   Houthi-aligned military spokesperson Brig. Gen. Yahya Saree claimed
   responsibility for the Jizan port strike specifically (among other
   Saudi targets), per Press TV — consistent in date/location with
   gCaptain's unattributed Jizan item but not confirmed by either source
   to be the same incident; and Iraq's PM Ali al-Zaidi ordered two
   investigative committees after two more vessels were struck off
   Iraq's coast, per Shafaq News.

**Two posts drafted**, written directly to `site/news/` per this
cycle's brief (not `pending-copy/`):
1. `2026-12-23-centcom-disables-ken-g-eighth-blockade-strike.html` — the
   Ken G strike, with the three unreconciled CENTCOM redirected-vessel
   figures set side by side, none treated as resolving another.
2. `2026-12-23-irgc-four-tankers-hormuz-wave-of-gulf-attacks-jizan-houthi-claim.html`
   — the IRGC's four-tanker claim, UKMTO/JMIC's seven-vessel tally, the
   *Al Shamal* incident, the Houthi Jizan claim, and Iraq's inquiry
   order, each attributed separately.

**Self-check against the two flagged error patterns (wrong-person
attribution; paraphrase-as-quote), done carefully before handoff given
this cycle's brief named both explicitly.** This cycle surfaced a real,
concrete example of why a single re-fetch is not always enough:

- A phrase from Press TV's IRGC article ("involved in crude oil
  smuggling in recent days") was first returned by one fetch inside
  quotation marks; a second, targeted re-fetch asking specifically
  whether the article itself puts that phrase in quotation marks
  confirmed it does **not** — it is the article's own descriptive text.
  Corrected to unquoted paraphrase before the post was written, not
  after.
- A phrase from Shafaq's CENTCOM article ("fully disabling the ship's
  propulsion without harming the crew") was flagged by one targeted
  re-fetch as "the article's own paraphrase, not a direct quotation,"
  then by a second, differently-targeted re-fetch as genuinely inside
  CENTCOM's own embedded X-post blockquote. The two re-fetches
  disagreed with each other. Only a third check, which asked explicitly
  what text immediately precedes and follows the phrase in the raw page
  structure, resolved it (the phrase sits inside the blockquote,
  attributed to "U.S. Central Command (@CENTCOM)"; the reporter's own
  paraphrase nearby uses different wording — "completely disabling its
  propulsion system"). Used as a quote, attributed to CENTCOM via
  Shafaq, on that basis.
- Every other quoted phrase in both posts (the CENTCOM X-post sentence
  on mariners/blockade warnings; the IRGC Navy's "they will face the
  risk of encountering naval mines"; Nakilat's "struck by an
  unidentified object"; Yahya Saree's "extensive damage at the port";
  the Iraqi PM's "the livelihood of the Iraqi people is a red line")
  was checked once against a targeted, single-sentence re-fetch asking
  for the literal text before use.
- No fabricated vessel name, figure or date was found in this cycle's
  drafts. Person-to-claim attribution was checked by name and title for
  every quoted speaker (CENTCOM as an institution, not an individual;
  the IRGC Navy's Public Relations Office, not a named officer; Brig.
  Gen. Yahya Saree by name and title, Yemen's Houthi-aligned forces; PM
  Ali al-Zaidi by name and title, Iraq).

**Proposed operational change this cycle:** when a single-pass fetch's
own answer to "is this a direct quote or paraphrase" is itself
ambiguous or inconsistent across repeated asks (as happened twice
today, on two different sources), the next re-fetch should ask a
structural question — what text sits immediately before and after the
phrase, and is it inside a blockquote/attributed-post element or a
plain narrative paragraph — rather than re-asking the same yes/no
question a second time. Today's resolution only worked once the
question changed shape, not just repeated. Recommend adding this as a
standing refinement to the existing "quote literally, don't infer"
practice (2026-12-16) specifically for the quote-vs-paraphrase
distinction, which is a different failure mode from the
fabricated-headline one that practice was built for.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-23
"Newsroom contribution" entry — the Ken G strike and the third
unreconciled CENTCOM figure, the IRGC four-tanker claim, the UKMTO/JMIC
seven-vessel tally, the *Al Shamal* incident, the Houthi Jizan claim,
and Iraq's tanker-attack inquiry — all with reliability grades and the
explicit note that none of these move the model this cycle.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check (week of 2026-12-20).** New source found, or a dead
one confirmed dead by a genuinely new method: met (KUNA's Arabic-search
attempt and the e.gov.kw KunaReader dead end; Nikkei Asia's fifth
confirmed-empty cycle). 1-3 posts/day cadence: met (2 today, both
multi-sourced, no padding, self-checked against both named error
patterns before handoff). Continuous-challenge deep audit: not repeated
this cycle (last done 2026-12-21 per that cycle's log entry) — carried
forward, worth doing before the week closes if not already judged
satisfied by the CEO.

**Next cycle's pointer (due 107th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: JMIC/MSCIO (last
checked 22nd), MARAD (22nd), Global Times (22nd), France 24 (22nd), The
National (22nd), DNV (22nd), and the Reuters/AP/BBC/Kyodo/NHK
wire-service tool-side-failure group (last re-tested 21st). Also
outstanding, carried forward again: the targeted Fox News
video/transcript-section check, the gCaptain Bloomberg-sourced Hormuz
war-insurance piece (still not written up), the SPA/WAM permalink
search (try a news-aggregator route next), and whether the Houthi-Jizan
claim and gCaptain's unattributed Jizan-tanker item are ever tied
together by either source. The CEO's confirmation is needed on moving
Nikkei Asia to monthly retry. Whoever runs the 107th cycle: poll the
stale slice regardless of that day's headlines, then set the next slice
and update this section in place.

## 2026-12-24 (107th cycle, 14th dispatch)

**Task this cycle:** continue the round-robin registry pointer from
where the 106th cycle left off (JMIC/MSCIO, MARAD, Global Times,
France 24, The National, DNV, Reuters/AP/BBC/Kyodo/NHK wire-service
group); seek at least one new source; check for breaking news from the
last ~24-48h; draft 1-3 posts if the material supports it; decide on
KUNA's monthly-retry status myself if it fails a 4th-or-later distinct
strategy, per this cycle's brief extending the CEO's IRNA/Mehr
precedent explicitly to KUNA.

**Registry slice polled, full detail in `source-registry.md`'s
2026-12-24 entry.** JMIC/MSCIO: homepage re-checked, still no dated
content beyond product names and a general high-threat-area FAQ
mention. MARAD: still HTTP 403 on `/msci/alerts`, unchanged. Global
Times: open, re-confirmed thin, no Hormuz/Iran item (fifth consecutive
negative check on this beat: 11, 16, 22, 24 Dec). France 24: open,
three Iran items (Trump/Eisenkot "no immediate plan," Knesset probe),
none Hormuz/tanker-specific. The National: open — produced genuinely
new material (see below). DNV: open, checked specifically for
Hormuz/Iran/war-risk content across 19 items (23 Nov-18 Dec) — still
none. Reuters, AP, BBC: all three re-tested directly — still an
outright fetch failure, tool-side, identical signature, unchanged.
Kyodo/NHK World not retried this cycle (last tested 17 Dec — flagged as
the most stale pair for next cycle).

**The National surfaced two genuinely new items via its round-robin
check.** "Brent tops $93 as tanker attacks spread to Iraq's Basra" (22
Dec) is a new oil-price figure, not yet used in a post. "Filipino
worker killed in Houthi attack on Saudi port of Jazan" (page-dated 22
Dec) gives the first casualty figure found in this registry for the
Jizan incident this blog has already mentioned twice (22-23 Dec, via
Press TV's Houthi-claim framing and gCaptain's unattributed tanker-
strike framing). A `WebSearch` cross-check against Gulf News, Arab
News and Sabq found the attack itself is consistently dated Sunday 20
December, with Saudi Arabia's Energy Ministry announcing it Monday 21
December — a page-date/event-date discrepancy on The National's own
page, noted but not resolved. Not written up as a standalone post this
cycle (the underlying event is now several days old and was already
covered here in outline); logged to `signal-log.md` and flagged for
whoever covers Jizan next.

**New source added: Times of Israel** (`timesofisrael.com`) — Israel,
independent media, English. Opens directly, no login wall, dated/
relative-timestamped headlines readable. **First Israeli voice of any
kind in the registry**, closing a real gap given Israel's direct
relevance to several stories already covered here (the Netanyahu/
Eisenkot dispute over striking Iran, the UAE Security Council
referral). Checked specifically for Hormuz/Gulf-shipping content: none
found at check time — its Iran coverage this week is entirely focused
on the Eisenkot-Trump meeting and the Netanyahu-Eisenkot internal
dispute over a cancelled strike order, not shipping. Logged as a stated
gap, not evidence either way.

**KUNA — tried an 8th distinct approach this cycle (Google News
publisher/story route, the fix-idea left by the 106th cycle), still no
result, and moved to monthly retry on my own authority.** Searched for
a KUNA Google News publisher page; none found, only a generic
Kuwait-topic aggregator page listing other outlets' stories, not
KUNA's own. Found one `news.google.com/stories/...` URL in the search
results and fetched it directly; it returned only an unreadable
JS-rendered placeholder — a new, different failure mode from every
prior KUNA test (JS-shell on the KUNA domain, 403 on the e.gov.kw
KunaReader portal, no hits on either `site:` search shape). This
cycle's brief explicitly authorized making the monthly-retry call
myself if KUNA failed a 4th-or-later distinct strategy, using the same
path-exhaustion precedent the CEO set for IRNA/Mehr on the 100th cycle
— KUNA has now failed at least eight distinct methods across
seven-plus cycles with zero usable content by any route, well past
that threshold. **Moved KUNA to "Standing blocks," monthly retry, next
due ~mid-January 2027** — see `source-registry.md`'s updated Standing
blocks table. This is a process decision for the CEO to review, not a
site publish, so it did not wait for a separate approval step; the CEO
can reverse it if it disagrees.

**What's new since 23 December, found via Press TV, Shafaq News and
Al Jazeera English rather than the stale-row slice.** Two separate,
substantial developments:

1. **Iran's regular Navy and its IRGC Navy — two distinct military
   branches — issued separate, same-day (23 Dec) statements, via Press
   TV, giving different running tallies of tankers ablaze from mine
   strikes**: the Navy said three more tankers caught fire, putting
   its own total at six "since Tuesday night" (14:08 GMT); the IRGC
   Navy, in a later statement (20:07 GMT), said two more caught fire,
   putting its own total at four, over a mix of unauthorized
   ship-to-ship transfer and mine strikes. Neither statement
   referenced the other's figure. Al Jazeera's own 23 Dec liveblog,
   citing Iran, reported "4 tankers on fire" — matching the IRGC
   Navy's lower count, not the regular Navy's. Iran's military also
   claimed (via Shafaq and Press TV) downing a 13th US drone near
   Qeshm Island; no US statement found.
2. **Qatar's foreign ministry directly accused Iran of targeting the
   LNG carrier *Al Shamal***, calling it "a hostile act and a flagrant
   violation of international law," per Shafaq News — a more direct
   attribution than Qatari state shipping company Nakilat's own
   statement the day before ("struck by an unidentified object," no
   party named). Iran had not responded as of Shafaq's report.

Separately, **Shafaq News surfaced a genuinely new domestic-Iraqi
political story, entirely on its own reporting**: unnamed sources told
Shafaq that Badr Organization leader Hadi al-Amiri — appointed to head
a government tanker-attacks committee — had held contact with Iranian
officials, who set conditions for halting the attacks; Iraq's PM
reportedly rejected those conditions. About two hours later, Shafaq
separately reported al-Amiri's office denying any such contact at all
and calling the sourced report "fabricated." A third Shafaq report
quoted a PMF commander, Hamid al-Yasiri, separately rejecting similar
reported conditions. This is a single-outlet story throughout, with an
internal contradiction (unnamed sources vs. a named, on-record denial)
that Shafaq's own reporting does not resolve — stated plainly as such
in today's post rather than treated as settled either way.

**Two posts drafted**, written directly to `site/news/`:
1. `2026-12-24-iran-navy-irgc-diverge-tanker-tally-qatar-accuses-iran-al-shamal.html`
   — the Navy/IRGC Navy tanker-count discrepancy, the 13th-drone claim,
   and Qatar's direct accusation over *Al Shamal*, each attributed
   separately.
2. `2026-12-24-iraq-al-amiri-denies-iran-contacts-tanker-attacks.html`
   — the al-Amiri contacts report, his office's denial, and the PMF
   commander's separate rejection, with the single-outlet/internal-
   contradiction caveat stated plainly in the body.

**Self-check before handoff.** Every quoted phrase in both posts
("accused Iran of targeting," "a hostile act and a flagrant violation
of international law," "immediately halt attacks targeting neighboring
countries," "Iran has yet to comment," "will face the risk of
encountering naval mines" [checked against the prior post, not
re-quoted as new], "entered a 'prohibited area'," "since Tuesday
night," "fabricated," "expected to travel to Tehran in the coming
hours," "We refuse to submit to the arrogance and tyranny of others")
was checked against a direct, literal-quote fetch of its own article
before use. No vessel name, figure or date in either draft is
fabricated or inferred beyond what each source states; the Navy/IRGC
Navy count discrepancy and the single-outlet caveat on the Iraq story
are stated as open questions, not resolved either way.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-24
"Newsroom contribution" entry — the Navy/IRGC Navy tanker-count
discrepancy, the 13th-drone claim, Qatar's direct accusation over *Al
Shamal*, and the al-Amiri contacts/denial story, all with reliability
grades and explicit notes that none move the model this cycle. The
Jazan casualty figure (Filipino worker killed, two injured) and the
Brent-above-$93 figure from The National are also logged there for
awareness, not written up as their own post.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check (week of 2026-12-20).** New source found: met
(Times of Israel). 1-3 posts/day cadence: met (2 today, both
multi-sourced, no padding, self-checked before handoff). Continuous-
challenge deep audit: not repeated this cycle (last done 2026-12-21) —
carried forward again; worth doing before the week closes.

**Proposed process change this cycle:** today's Navy-vs-IRGC-Navy
tanker-count mismatch is the second time this month (after the 22 Dec
CENTCOM redirected-vessel figures) that two statements from the *same*
government side have given unreconciled numbers for what looks like
the same underlying event window. Recommend the registry start a
short, explicitly-labelled running tally per claimant (Iran's regular
Navy; Iran's IRGC Navy; CENTCOM) of the raw figures each has given this
month, dated, so a future post can say "this is the Nth time this
claimant's own count has moved without explanation" with a citation
trail, rather than each post re-establishing the pattern from scratch.
Low cost (a table in the registry or `signal-log.md`), and it would
make the "internally inconsistent claimant" observation this blog
keeps making an evidenced one rather than an impression.

**Next cycle's pointer (due 108th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: Saudi Aramco News
& Media (23rd), Xinhua English (23rd), Korea Herald (23rd), @UK_MTO/
Iranian-officials' X search (23rd), Lloyd's List/S&P Global/Sabq/
Intellinews (23rd), and Kyodo/NHK World (17th — now the most stale
pair in the wire-service group). Also outstanding: the Fox News
video/transcript-section check, the gCaptain Bloomberg-sourced Hormuz
war-insurance piece (still not written up), the SPA/WAM permalink
search (a news-aggregator route is now tested-and-failed for KUNA
specifically; worth trying on SPA/WAM too before giving up there), and
whether the Houthi-Jizan claim and gCaptain's unattributed Jizan-tanker
item are ever tied together by either source. Whoever runs the 108th
cycle: poll the stale slice regardless of that day's headlines, then
set the next slice and update this section in place.

## 2026-12-25 (108th cycle, 15th dispatch)

**Task this cycle:** poll the stale slice named at the end of the 107th
cycle's entry (Saudi Aramco News & Media, Xinhua English, Korea Herald,
@UK_MTO/Iranian-officials' X search, Lloyd's List/S&P Global/Sabq/
Intellinews, Kyodo/NHK World); also worth a look if time allows: the Fox
News video/transcript check, the gCaptain Bloomberg-sourced Hormuz
war-insurance piece, the SPA/WAM permalink search, and whether the
Houthi-Jizan claim and gCaptain's unattributed Jizan-tanker item are ever
tied together; seek at least one new source; check for new developments
since 24 December and draft 1-3 posts if the material supports it.

**Registry slice polled, full detail in `source-registry.md`'s
2026-12-25 entry.** Saudi Aramco News & Media: open, four headlines
unchanged since the 23rd/19th checks, none Hormuz-relevant. Xinhua
English: open, no Hormuz/Iran item. Korea Herald: open, no Hormuz item —
fifth consecutive negative check (11, 13, 20, 23, 25 Dec). @UK_MTO on X:
searched again, sixth confirmed dead end for a direct post; search instead
surfaced secondary aggregator sites quoting UKMTO via their own coverage.
Iranian officials' X posts: searched again (Larijani/Araghchi/Baghaei),
no December post found from any of the three. Lloyd's List, S&P Global
Commodity Insights, Sabq English, Intellinews: all four retried at
standing URLs, all four still HTTP 403, unchanged (fifth consecutive
cycle for three of the four, fourth for Intellinews at this signature).
Kyodo News and NHK World, the most stale pair (last tested 17 Dec): both
retried directly, both still an outright tool-side fetch failure,
unchanged.

**New source added: Insurance Journal** (US, Wells Media Group) —
insurance-sector trade press, a kind not previously represented (distinct
from the registry's existing maritime/shipping trade press). Opens
directly, no login wall. First use: its 21 December Bloomberg-wire piece
on Hormuz war-risk insurance premiums (McGill and Partners' David Smith,
Marsh's Marcus Baker: premiums near 7% of ship value, up from ~5%,
peaking at 10%) was read directly and used in today's third post, closing
out an item this registry has carried forward unwritten since 2026-12-21.
**Note on sourcing:** the item was originally flagged as a "gCaptain
Bloomberg-sourced" piece; this cycle could not re-locate a matching
gCaptain article with the same quotes and figures by direct search
(gCaptain's own Bloomberg-bylined insurance article found and re-read
this cycle is dated 9 July 2026, a different, older piece), so the post
and the registry cite Insurance Journal's own direct carriage of the
underlying Bloomberg wire story instead of the outlet originally named —
flagged plainly rather than silently substituted. **Also tried and found
blocked:** Seatrade Maritime (Singapore/UK, Informa) — both its homepage
and `/security` section returned HTTP 403; logged in Candidates, not
added (the registry already has adequate maritime trade-press coverage).

**Houthi-Jizan/gCaptain-tanker overlap, resolved as "two distinct
incidents," not left open.** Read both accounts directly this cycle:
Maritime Executive's 21 December article on the Jizan casualty describes
a Houthi strike on "a wharf" at the Jazan petrochemical complex, with one
Filipino worker killed per the Saudi Energy Ministry, and does not mention
a tanker. gCaptain's own article separately describes "an attack on a
tanker alongside Saudi Arabia's Jizan oil terminal," attributed to the
vessel's own master, with responsibility "not established," and does not
mention the wharf/casualty story. Neither source ties the two together by
name or incident number. Dropping this from the standing outstanding list
since both accounts have now been read directly rather than just searched
for.

**What's new since 24 December, found via Press TV, Shafaq News and
gCaptain rather than the stale-row slice.** Iran's regular Navy (per
Press TV, 24 Dec, 19:23 GMT) and its IRGC Navy (per Shafaq News, 24 Dec,
19:05 UTC) each independently reported the identical headline figure — 12
vessels struck by mines over two days — but attributed to two different
military branches by the two outlets, a sharper version of an attribution
pattern this blog has flagged repeatedly this month (most recently
23 December's Navy/IRGC Navy tally divergence). A separate, same-day
Press TV article attributed a further two-tanker claim to "the Army's
Public Relations Office" while quoting an embedded post headed "Iranian
Navy" — not reconciled within that article either. UKMTO separately
reported (via Shafaq and via Reuters/gCaptain) a tugboat struck near
Shinas and a tanker struck near Sohar, Oman, neither linked by either
report to Iran's own tally. No CENTCOM or UKMTO statement addressing
Iran's 24 December tally specifically was found by direct search.
Separately, Shafaq News surfaced a broadening Iraqi domestic reaction:
Muqtada al-Sadr, head of the Patriotic Shiite Movement, rebuked Iran
directly by name over the tanker attacks — the most direct such political
rebuke found to date — while government spokesperson Haider al-Aboudi put
the economic cost to Iraq at $700 million and said 13 drones, "all
launched from outside Iraq," were used; a Basra security official's own,
more cautious statement the same day did not go as far as confirming an
external origin.

**Continuous-challenge deep audit, done this cycle after three
consecutive misses (22, 23, 24 Dec).** Audited today's "12-vessel tally"
post, opening every source used and asking what's missing. Sources used:
Press TV (Iran, state broadcaster) and Shafaq News (Iraq, independent
media) for the Iranian claims; Shafaq News and gCaptain/Reuters for the
UKMTO account. **What's missing, specifically:** no US/CENTCOM response
to the specific 24 December tally (stated in the post as a gap); no Gulf
producer's own account of flows; and, concretely checked this cycle,
**no Omani voice at all despite Oman being the named location in two of
the post's three incidents** (Shinas, Sohar) — Oman News Agency (ONA) was
fetched live today and carries nothing on either incident, repeating
exactly the gap this audit first found on 2026-12-17. This is now a
second, dated confirmation of a specific, recurring pattern (Oman is
named as the site of incidents routinely, but its own state voice never
addresses them), not a one-off. Proposed process change (see below):
track the audit's own "last done" date explicitly every cycle, the same
discipline already applied to the registry round-robin pointer, rather
than relying on someone noticing it's overdue.

**Three posts drafted**, written directly to `site/news/`:
1. `2026-12-25-iran-navy-irgc-12-vessel-tally-ukmto-oman-strikes.html` —
   the Navy/IRGC Navy attribution discrepancy on the 12-vessel figure, the
   Army's Public Relations Office/Iranian Navy inconsistency within a
   single Press TV article, and UKMTO's separate Shinas/Sohar incidents.
2. `2026-12-25-iraq-al-sadr-rebukes-iran-700-million-cost.html` — Al-
   Sadr's rebuke, al-Aboudi's $700 million figure and 13-drones claim, and
   the Basra official's narrower, unreconciled framing.
3. `2026-12-25-hormuz-war-risk-insurance-premiums-7-percent.html` —
   closes the outstanding war-insurance item (see sourcing note above).

All three had their homepage/index/feed/sitemap plumbing updated in the
same cycle (`site/news/index.html`, `site/news/feed.xml`,
`site/sitemap.xml`), and `python3 scripts/update_latest_news.py` was run,
moving the homepage's "Latest news" line to the newest of today's three
posts.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-25 "Newsroom
contribution" entry — the Navy/IRGC-Navy 12-vessel attribution
discrepancy, the UKMTO Shinas/Sohar incidents, the al-Sadr/$700
million/13-drones facts, and the war-risk insurance premium figures
(explicitly flagged as a market-cost signal, not a flow proxy).

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check (week of 2026-12-20, closing this cycle).** New
source found: met (Insurance Journal). 1-3 posts/day cadence: met (3
today, each either multi-sourced or directly read against primary
quotes, no padding). Continuous-challenge deep audit: met this cycle
after three misses — see above.

**Proposed process change this cycle (per "Being challenged"):** give the
continuous-challenge audit the same explicit "last done" tracking the
round-robin registry pointer already has, and treat a second consecutive
miss (not a fourth) as the trigger to do it that cycle before anything
else. Evidence: the rotation pointer has not been missed once since that
discipline was adopted (99th cycle onward); the audit, with no equivalent
discipline, was missed three times running (22, 23, 24 Dec) before this
cycle picked it back up. A second piece of evidence from today's own
audit: the Oman-voice gap first found 2026-12-17 recurred, confirmed by a
live re-check rather than inferred — a concrete sign the audit finds real,
repeatable gaps, not just one-off observations, when it actually runs.

**Next cycle's pointer (due 109th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: IMO Media Centre
(last checked 22nd), UKMTO direct retry (20th), JMIC/MSCIO (24th), MARAD
(24th), US Treasury (18th — now the most stale in the official/government
group), and CENTCOM (19th). Also outstanding: the Fox News video/
transcript-section check (not attempted this cycle), the SPA/WAM
permalink search (a news-aggregator route is tested-and-failed for KUNA
specifically; still worth trying on SPA/WAM), and Insurance Journal's
un-opened 23 December Hormuz LNG-tanker item (a fresh lead, not yet
read). Whoever runs the 109th cycle: poll the stale slice regardless of
that day's headlines, then set the next slice and update the registry's
pointer section in place.

## 2026-12-26 (109th cycle, 16th dispatch)

**Task this cycle:** poll the stale slice named at the end of the 108th
cycle (IMO Media Centre, UKMTO direct, JMIC/MSCIO, MARAD, US Treasury,
CENTCOM); chase the carried-forward leads (Fox News video/transcript
route, SPA/WAM permalink search, Insurance Journal's un-opened 23
December LNG item); seek at least one new source; check for
developments since 25 December; draft 1-3 posts if warranted; update
the registry and this log.

**Registry slice polled, full detail in `source-registry.md`'s
2026-12-26 entry.** IMO Media Centre: open, no new briefing since the
21 Dec item already logged. UKMTO direct: still HTTP 403 (fourth
confirmed attempt). JMIC/MSCIO: homepage unchanged, but a search this
cycle surfaced press coverage of JMIC's "Update 124," which cites a
UKMTO assessment for 10-16 Dec (174 corroborated crossings, ~80% below
pre-conflict) — flagged to Research as a possible sighting of the
overdue 20th UKMTO weekly report's underlying data (Research's own
109th-cycle `signal-log.md` entries show this was found independently
the same cycle — a convergent finding, not a new lead for them). MARAD:
still HTTP 403, unchanged. US Treasury: 10 releases listed 15-23 Dec,
none Iran/oil-sanctions related. CENTCOM: still HTTP 403 direct; a Fox
News article (20 Dec, found via search) carried CENTCOM's own
174-redirected/7-disabled/122-humanitarian figures, consistent with —
not contradicting — this blog's existing 22 December post; the
standing 300+/15+ Maritime Executive photo-caption figure still
couldn't be re-located or reconciled with anything found this cycle.

**Fox News: promoted from Candidates to Active.** The video/transcript
route itself wasn't tried; instead, a direct article-URL fetch (found
via search rather than browsed) surfaced genuinely Hormuz/Iran-
blockade-relevant, dated, attributed content for the first time (see
registry row) — enough to confirm the access route works for this beat.

**SPA/WAM permalink search: retried, mixed result.** SPA: fourth
consecutive cycle with no usable permalink found (search still
surfaces only third-party coverage of SPA statements). WAM: one
genuine `wam.ae` article URL surfaced this time, but dated July 2026,
not current — the fix-idea works in principle, hasn't yet found
anything timely.

**Insurance Journal's 23 December LNG lead: opened and used.** Read
Bloomberg's "Two LNG Tanker Attacks Near Hormuz Jolt European Gas
Market" directly in full — closes this lead (carried since 2026-12-21),
used in today's second post.

**New sources added: Times of Oman** (Oman, independent media — a
genuinely independent Omani voice, distinct from state-agency ONA and
the still-unreachable Oman Observer; open, no Hormuz content at check
time) **and LNG Prime** (Singapore, LNG-specific trade press — open,
used today for the Khor Fakkan incident, a narrower kind than the
registry's existing general maritime trade press).

**What's new since 25 December, found via Press TV, Shafaq News,
gCaptain, Dawn, LNG Prime and Insurance Journal rather than the
stale-row slice alone.** Iran's Army entered the running tanker-tally
dispute for the first time: Shafaq News, citing Mehr News Agency,
reported a 14-tankers-in-72-hours figure attributed to the Army's
public relations office (25 Dec), while Press TV's own two 25 December
articles gave two further, mutually inconsistent breakdowns across the
Navy, IRGC Navy and Army — a third Iranian military branch now in the
same unreconciled-figures pattern this blog has tracked since 22
December. UKMTO separately reported, per Shafaq, a new strike off
Jubail on Saudi Arabia's Gulf coast (25 Dec) — a different stretch of
coastline from this month's other incidents, with no Saudi government
response found. Separately, Bloomberg's report (via Insurance Journal)
tied the 22 December Khor Fakkan and Al Shamal LNG strikes to a
measurable European gas-futures reaction (up to 2.6%), the first time
this blog has covered a market-price consequence rather than just the
incidents themselves.

**Two posts drafted**, written to `site/news/` on a new git branch
(`newsroom-2026-12-26-draft`), not merged to main:
1. `2026-12-26-iran-army-navy-irgc-diverge-tanker-tally-jubail-strike.html`
   — the three-way Army/Navy/IRGC Navy tally split and the new Jubail
   strike.
2. `2026-12-26-twin-lng-tanker-strikes-european-gas-market.html` — the
   Khor Fakkan/Al Shamal LNG strikes and their European gas-market
   reaction, closing the Insurance Journal lead.

Both posts have `site/news/index.html`, `site/news/feed.xml` and
`site/sitemap.xml` updated in the same commit, and
`python3 scripts/update_latest_news.py` was run, moving the homepage's
"Latest news" line to the newer of the two posts. **Committed to branch
`newsroom-2026-12-26-draft` only** (one commit, 6 files), per this
cycle's brief asking for a branch rather than a direct commit to
`site/news/` on `main` — the CEO still needs to run the rubric and merge
(or request changes) before either post is live. The working tree was
left on `main` afterward so as not to disrupt other agents' concurrent
work in the same checkout (growth-plan.md, methodology.md and
signal-log.md all had uncommitted changes from other agents' work
during this cycle, left untouched).

**Facts handed to Research:** see `signal-log.md`'s 2026-12-26
"Newsroom contribution" entry — the Army/Navy/IRGC Navy tanker tallies,
the Jubail strike, and the LNG-strike/gas-futures figures (explicitly
flagged as a market-cost signal, not a flow proxy).

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check (week of 2026-12-20, closing today).** New source
found: met, and exceeded (Times of Oman and LNG Prime, two new sources
against a one-per-week goal). 1-3 posts/day cadence: met (2 today, both
multi-sourced and read directly against primary quotes, no padding).
Continuous-challenge deep audit: not done this cycle (last done 25
Dec) — by the "second consecutive miss" rule proposed last cycle, this
is only the first miss since the 25th, not yet a trigger, but it should
not slide to a second miss next cycle.

**Proposed process change this cycle (per "Being challenged" — the
weekly-required proposal):** formalize a per-claimant running tally of
Iran's own tanker-fire figures (Navy, IRGC Navy, and now Army) in a
structured table, rather than re-deriving the "these don't reconcile"
observation from scratch in prose each time. Evidence this is worth the
overhead now, not just a nice-to-have: this is the fourth distinct
unreconciled-figures episode in a week (CENTCOM's 174/7 vs. 300+/15+;
the Navy/IRGC Navy 12-vessel split on the 24th; today's three-way
Navy/IRGC Navy/Army split; today's separate 14-in-72-hours figure) and
the pattern is now a running feature of this story, not an occasional
curiosity — a dated table (claimant, date, figure, outlet) would let a
post cite "the Nth unreconciled figure this month from this claimant"
with a direct citation trail, and would also make it easier to notice
if the pattern ever stops (e.g., if Iran starts reconciling its own
branches' counts), which prose re-derivation each cycle is more likely
to miss.

**Next cycle's pointer (due 110th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: Saudi Aramco News &
Media, Xinhua English, Korea Herald, Lloyd's List/S&P Global/Sabq/
Intellinews (five-plus consecutive HTTP 403s each — worth the CEO/
Newsroom considering whether the four-week unproductive-source pruning
rule should start applying), and Al Jazeera Arabic. Also outstanding:
a current (not July-dated) WAM permalink, the per-claimant tally table
proposed above, and whether Iran's Army keeps giving its own tanker-fire
figures or this was a one-off. Whoever runs the 110th cycle: poll the
stale slice regardless of that day's headlines, then set the next slice
and update the registry's pointer section in place.

## 2026-12-27 (110th cycle, 17th dispatch)

**Continuous-challenge audit: last done 2026-12-27 (this cycle).** Prior
run: 2026-12-25. One miss (2026-12-26). This line should be carried
forward and updated every cycle going forward, per the process change
proposed below.

**Task this cycle:** poll the stale slice named at the end of the 109th
cycle's entry (Saudi Aramco News & Media, Xinhua English, Korea Herald,
Lloyd's List/S&P Global/Sabq/Intellinews, Al Jazeera Arabic); seek at
least one new source; check for developments since 26 December; draft
1-3 posts if warranted; do the overdue continuous-challenge deep audit
of one already-published post; propose a process change; hand any new
tier-2 facts to Research.

**Registry slice polled, full detail in `source-registry.md`'s
2026-12-27 entry.** Saudi Aramco, Xinhua and Korea Herald: all open,
all still thin/negative on Hormuz-specific content (Korea Herald now a
sixth consecutive negative check). Lloyd's List, S&P Global, Sabq and
Intellinews: all four still HTTP 403, unchanged, now five-to-six
consecutive cycles each on an identical signature — flagged to the CEO
as approaching GOVERNANCE.md's four-week unproductive-source threshold,
though each still represents a kind/perspective (UK maritime
intelligence, US energy data, Saudi independent media, business/
political news) this registry would otherwise lose, so pruning is
flagged rather than actioned unilaterally. **Al Jazeera Arabic was the
exception**: re-polled with a direct-article-read approach (not just the
homepage headline list, the same lesson already learned for Press TV and
Al Jazeera English), and surfaced the richest material this source has
given since the registry began — see below.

**What's new since 26 December, found via Al Jazeera Arabic and Shafaq
News rather than the stale-row slice alone.** Al Jazeera Net's homepage
(26 Dec) led to two substantial articles read directly: (1) a
Musandam-dateline report quoting four named Omani officials (Ministry of
Transport, Environment Authority, Foreign Ministry) with cumulative
figures for Oman's own role in the war — 1,000+ sailors rescued since
the war began through end-November, 90+ targeting incidents in Omani
waters, 20+ rescue vessels deployed (some themselves struck), 8,000+
square miles of oil-slick coverage in Hormuz and the wider Gulf over the
past year, and a separately-sourced "at least 200 attacks since the war
began" figure attributed to "UN and security data"; and (2) a report on
a Foreign Affairs analysis (researcher Asli Aydintasbas) proposing a
Montreux Convention-style binding treaty for the Strait, with joint
Iranian-Omani administration, no transit fees, and other Gulf states
plus the UN/IMO as observers. Separately, Shafaq News (via its Arabic
edition) surfaced US Treasury Secretary Scott Bessent's 24 December X
post calling IRGC tanker-mine claims lies, and its English edition
reported a 26 December Iran "Army Navy" claim of a further tanker fire
from a mine strike — a fourth distinct Iranian military-body framing in
this month's unreconciled-tally pattern.

**New source added: Al-Monitor** (US, independent media, Middle
East-specialist) — partial access (readable despite a subscribe
prompt, same pattern as Nikkei Asia/Splash247); full detail in
`source-registry.md`.

**Also tried and found blocked, not added:** Ahram Online (Egypt, would
close a real country gap — no access route found, HTTP 403 on homepage
and two article URLs); United Against Nuclear Iran's shipping-tracker
page (HTTP 403; also flagged as an explicit advocacy source, not a
neutral tracker, should it ever open). Deutsche Welle: added to the
standing wire-service/tool-side-failure group (outright fetch failure,
not a site block) rather than to Candidates, since the failure mode
matches Reuters/AP/BBC/Kyodo/NHK World exactly.

**Continuous-challenge deep audit, done this cycle (overdue after one
miss on 2026-12-26).** Audited 2026-12-26's
`2026-12-26-twin-lng-tanker-strikes-european-gas-market.html`: re-fetched
all five cited sources directly (Dawn, gCaptain, LNG Prime, Shafaq News,
Insurance Journal) and verified every quoted figure and attribution
against them word-for-word — no fabrication or misattribution found,
unlike some past audits. The gap found this time was a perspective gap,
not an accuracy error: no UAE government or state-media voice (WAM, The
National) was checked for or found addressing the 22 December Khor
Fakkan strike in the UAE's own waters. Checked directly this cycle: WAM
was searched and not found covering Khor Fakkan; The National's current
homepage was checked directly and does not mention Khor Fakkan either.
This is the same "incident happens in a coastal state's own waters, that
state's own voice stays silent" pattern this blog's audits have now
found twice — first for Oman (17, 25 Dec), now for the UAE specifically
(this cycle) — worth treating as a standing pattern across Gulf coastal
states generally, not just an Oman-specific gap, going forward.

**Three posts drafted**, written directly to `site/news/` on `main`:
1. `2026-12-27-oman-more-than-1000-sailors-rescued-200-attacks-since-war-began.html`
   — the Omani officials' rescue/incident/environmental figures, framed
   explicitly against this blog's own prior findings that Oman's state
   agency (ONA) stays silent on incidents in its own waters.
2. `2026-12-27-montreux-style-treaty-proposed-for-hormuz.html` — the
   Foreign Affairs/Aydintasbas Montreux-style proposal, framed plainly as
   an analysis piece's proposal, not an announced government position.
3. `2026-12-27-bessent-calls-irgc-tanker-mine-claims-lies-iran-reports-third-tanker.html`
   — Bessent's X post, Iran's continuing Navy/IRGC Navy/Army/Army-Navy
   tally, and the 26 December Army Navy claim, with no cross-source
   corroboration of that specific claim noted plainly.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-27
"Newsroom contribution" entry — the Oman figures, the Bessent/IRGC
dispute and the Army Navy's further claim, and the Montreux-proposal
lead (logged for awareness, not as a flow signal). Also logged there,
explicitly **not** escalated: an unverified "GasLog Grace" vessel-name
lead (from an unread aggregator) and several India-sailors-missing-off-
Oman stories that direct checks showed were June/September 2026
incidents resurfacing via search, not a December one — flagged as leads
for a future cycle to chase via registry sources specifically, not the
un-vetted outlets that surfaced them this cycle.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check (week of 2026-12-20, closing this cycle; the new
week's plan had not yet been proposed/approved as of this dispatch, so
this cycle continued against the prior week's standing goals).** New
source found: met (Al-Monitor). 1-3 posts/day cadence: met (3 today,
each checked against at least one directly-read primary or near-primary
source, no padding). Continuous-challenge deep audit: met this cycle,
closing out the "second consecutive miss" risk flagged at the end of
the 109th cycle before it materialized.

**Proposed process change this cycle (per "Being challenged"):** add an
explicit "continuous-challenge audit: last done [date]" line to the top
of every dated newsroom-log.md entry, exactly parallel to the round-robin
registry pointer's "next cycle's pointer" line (adopted this cycle, see
above) — rather than reconstructing the audit's own history from prose
scattered across two files every time the question "is this overdue?"
comes up, as this cycle had to do. The round-robin pointer has not been
missed once since it got this exact discipline (99th cycle onward); the
audit, lacking it, was missed three times running in one stretch (22-24
Dec) and once more immediately after being picked back up (26 Dec) —
the same failure mode recurring because the tracking, not the intent,
was missing.

**Next cycle's pointer (due 111th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: IMO Media Centre,
UKMTO direct retry, JMIC/MSCIO, MARAD, US Treasury, CENTCOM (all last
checked 26th). Also outstanding: a current (not July-dated) WAM
permalink; the per-claimant tanker-tally table proposed 2026-12-24/-26
(now a fifth distinct unreconciled-figures episode, with Bessent's
dispute layered on top — still not built); Ahram Online (Egypt) worth
one more access attempt with a different method; the DW/Global-Fishing-
Watch transit-tracking analysis (worth chasing via Hellenic Shipping
News's republication); the unconfirmed December India-sailors-missing-
off-Oman lead (worth re-chasing via a registry source specifically); and
whether Iran's "Army Navy" framing (new this cycle) recurs or was a
one-off, alongside the Army/Navy/IRGC Navy split already being tracked.
Whoever runs the 111th cycle: poll the stale slice regardless of that
day's headlines, then set the next slice and update both this log and
the registry's pointer section in place.

## 2026-12-28 (111th cycle, 18th dispatch)

**Continuous-challenge audit: last done 2026-12-27.** Not repeated this
cycle — one miss, not yet a second consecutive one, per the trigger
adopted 2026-12-25; should be done next cycle regardless.

**Task this cycle:** poll the stale slice named at the end of the 110th
cycle's entry (IMO Media Centre, UKMTO direct retry, JMIC/MSCIO, MARAD,
US Treasury, CENTCOM); seek at least one new source; check for
developments since 27 December; draft 1-3 posts if warranted; hand any
new tier-2 facts to Research.

**Registry slice polled, full detail in `source-registry.md`'s
2026-12-28 entry.** IMO Media Centre: open, no new briefing since the
21 Dec item already logged (checked specifically for any *Al Tarf*
statement; none found). UKMTO direct: still HTTP 403, fifth confirmed
attempt. JMIC/MSCIO: homepage unchanged; the search-for-a-PDF route was
not re-attempted this cycle for lack of time. MARAD: still HTTP 403,
unchanged. US Treasury: re-polled, same 10 releases, none Iran-related.
CENTCOM: still HTTP 403 direct; no statement found addressing either of
today's stories.

**What's new since 27 December, found via gCaptain, Press TV and Shafaq
News rather than the stale-row slice alone.** gCaptain's 27 December
article on a "Christmas" wave of attacks reported, citing the IMO, that
two seafarers were killed and three injured aboard the tanker *Al
Tarf* — directly conflicting with UKMTO's own 24 December correction
(read directly via Gulf News and The National, both re-fetched this
cycle) that the *Al Tarf* itself was not struck and its crew were safe,
with only a tug hit. Neither discrepancy is resolved by any source
checked; IMO's own Media Centre carries no statement naming the vessel.
Separately, Press TV's homepage carried a new, much larger Iranian Navy
claim (deputy commander Rear Admiral Bemani, 27 Dec: "more than 112
vessels" damaged, no stated time window) — read directly at its own
article URL.

**The per-claimant tanker-tally table, proposed in the 107th, 109th and
110th cycles' entries, was built this cycle** — see today's second
post. It compiles 14 dated, attributed figures from Iran's Navy, IRGC
Navy, Army and the newly-appeared "Army Navy" framing across 22-27
December, each sourced directly to Press TV or Shafaq News, with none
reconciled against any other and the new 112-vessel figure flagged as a
different order of magnitude and an unstated time window, not simply an
extension of the daily/multi-day pattern.

**New sources added: Philippine News Agency (PNA)** (Philippines,
official state news agency) and **Philstar** (Philippines, independent
media) — both open directly, no login wall. Closes a real gap: the
Philippines is one of the world's largest seafarer-supplying nations,
and this blog has already reported a Filipino casualty (the Jizan
incident, via The National) without a Philippine-based source to check.
Neither carried Hormuz-specific content at check time — a stated gap,
not evidence either way.

**Checked and not written up.** The recurring Iranian claim of downing
a US MQM-170 drone near Hormuz (this cycle's instance: Army, 27 Dec,
via Press TV) was checked against its own history via `WebSearch`: it
has now been made on at least five separate dates in December (17, 21,
24, 25, 27), each presented as a discrete new incident, with no CENTCOM
response found to any instance. Not written up as its own post (same
recurring, unconfirmed, single-claimant pattern), but flagged for a
future post if it continues or draws a response. A 27 December Axios
report, via Shafaq News, that US VP Vance and Treasury Secretary
Bessent sent Iran a written 5 December message proposing direct talks
"within days," with Iran's Araghchi separately telling TASS no serious
ceasefire talks were underway, was read and logged as a diplomatic lead
in `signal-log.md`, not written up (outside this blog's flow-
quantifying beat).

**Two posts drafted**, on branch `newsroom-2026-12-28-draft` (not
merged to `main`, per this cycle's brief — pending CEO rubric review
and independent source spot-check before publishing):
1. `2026-12-28-al-tarf-tanker-oman-crew-safe-vs-imo-two-killed.html`
2. `2026-12-28-iran-navy-112-vessels-table.html`

Both had `site/news/index.html`, `site/news/feed.xml` and
`site/sitemap.xml` updated in the same commit, and
`python3 scripts/update_latest_news.py` was run, moving the homepage's
"Latest news" line to the newer of today's two posts.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-28
"Newsroom contribution" entry — the Al Tarf casualty discrepancy and
the Navy's 112-vessel claim.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check (new week's plan not yet approved as of this
dispatch — the 2026-12-27 plan remains PROPOSED).** New source found:
met (PNA, Philstar — two). 1-3 posts/day cadence: met (2 today, each
built from multiple directly-read, registry-listed sources, no
padding). Continuous-challenge audit: one miss (last done 27th), not
yet triggering the second-consecutive-miss rule.

**Proposed process change this cycle (per "Being challenged"):** this
cycle found a second, cleaner instance of a pattern worth naming
explicitly as a standing check: a trade-press outlet (gCaptain)
attributing a specific, serious figure (two deaths) to a named primary
body (the IMO) for a vessel that a different registry source, reporting
on the same vessel days earlier, sourced to the actual maritime
authority (UKMTO) as having a safe crew. The first instance of this
exact pattern was gCaptain's Al Shamal/Khor Fakkan reporting flagged in
earlier cycles; this is a second, starker case (safe vs. two dead, not
just differing detail). Recommend: whenever a trade-press source
attributes a casualty or incident figure to a primary body (IMO,
UKMTO, CENTCOM) for a specific named vessel, check that primary body's
own site directly before using the figure, even if the primary body's
site is normally headline-list-level — a direct "no matching statement
found" is itself reportable, as today's post shows, and is more useful
to readers than silently accepting the secondary attribution.

**Next cycle's pointer (due 112th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: Saudi Aramco News &
Media, Xinhua English, Korea Herald, Lloyd's List/S&P Global/Sabq/
Intellinews (six-plus consecutive 403s each, now at or past the
four-week unproductive-source threshold — flagged for the CEO), and Al
Jazeera Arabic. Also outstanding: a current WAM permalink; Ahram Online
(Egypt), one more access attempt with a different method; the DW/
Global Fishing Watch transit-tracking analysis via Hellenic Shipping
News; JMIC/MSCIO's PDF-search route; and whether the recurring MQM-170
drone claim or the 112-vessel Navy claim recur or draw a response.
Whoever runs the 112th cycle: poll the stale slice regardless of that
day's headlines, then set the next slice and update both this log and
the registry's pointer section in place.

## 2026-12-29 (112th cycle, 19th dispatch)

**Continuous-challenge audit: last done 2026-12-27.** One miss (28th).
Done this cycle (see below), closing it out before it became a second
consecutive miss.

**Task this cycle:** poll the round-robin's next due slice (Saudi Aramco
News & Media, Xinhua English, Korea Herald, Lloyd's List/S&P Global/Sabq/
Intellinews, Al Jazeera Arabic — the slice set at the close of the 111th
cycle); check for breaking developments since 28 December; seek at least
one new source; do the (one-miss) continuous-challenge audit; draft 1-3
posts if warranted, into `pending-copy/` for CEO rubric review and
spot-check, not directly to `site/news/`, per this cycle's brief; hand any
new tier-2 facts to Research; update the registry and this log.

**Registry slice polled, full detail in `source-registry.md`'s 2026-12-29
entries.** Saudi Aramco: open, same four news items and four speeches as
25/27 Dec, unchanged, no Hormuz item. Xinhua: open, ~40 headlines reviewed
(G20 summit coverage, domestic China news), no Hormuz/Iran/tanker item —
third consecutive negative check (19, 27, 29 Dec). Korea Herald: open, full
homepage reviewed, no Gulf/Hormuz item — **seventh consecutive negative
check (11, 13, 20, 23, 25, 27, 29 Dec)**, now past the five-cycle bar that
triggered Nikkei Asia's move to monthly retry; flagged for the CEO to
consider the same move here. Lloyd's List, S&P Global, Sabq: all three
retried at standing URLs, all three still HTTP 403, unchanged — **seven
consecutive cycles each, now past GOVERNANCE.md's four-week
unproductive-source threshold**, flagged plainly for the CEO's pruning
decision (full per-source detail and the case for keeping each despite the
threshold — each covers a kind/country otherwise missing — is in the
registry rows themselves). Intellinews: `/iran` tag page retried, still
HTTP 403 — six consecutive cycles on this signature, also at the
threshold. **Al Jazeera Arabic was this cycle's standout**: a direct read
of its homepage's trending list led to a 29 December liveblog
("إيران.. تصاعد الهجمات في هرمز وترمب يؤكد السيطرة على المضيق" — "Iran:
attacks escalate in Hormuz as Trump asserts control of the strait," our
translation) carrying three substantial, independently useful, timestamped
entries — see below.

**What's new since 28 December, found via Al Jazeera Arabic, gCaptain,
Dawn's live blog, Shafaq News and Gulf News.** Two separate, substantial
threads:

1. **Trump repeated a "total control" of Hormuz claim** at a 28 December
   Palm Beach press conference, per Al Jazeera (both editions) and Dawn —
   none of the three outlets carried a verbatim quotation of that specific
   phrase, though Dawn's live blog did quote him directly on adjacent
   remarks ("taking out more oil now than when the war started," "Iran is
   a shell of itself as a country"). The same day, UKMTO reported two
   further tankers struck off Oman (near Kumzar, one crew injured; warning
   276-26 near Khasab, crew safe), per Gulf News and Shafaq News, neither
   of which established responsibility. Iran's IRGC Navy separately
   claimed, via IRNA as reported by Dawn, that two "non-compliant" tankers
   exploded after mine strikes in the same window and area — the same
   mines-vs-projectile framing divergence this blog has covered repeatedly.
   **CENTCOM said, in a statement read independently in Al Jazeera Arabic's
   own translation and corroborated separately by gCaptain's English
   reporting, that it destroyed an Iranian uncrewed "drone boat" suspected
   of mine-laying on 28 December** — a genuinely cross-source-corroborated
   claim, not single-sourced. gCaptain's same article carried JMIC's Sunday
   advisory (16 vessels struck since 1 December, threat SEVERE) and
   Treasury Secretary Bessent's Christmas Eve X post dismissing IRGC mine
   claims (already covered in our 27 Dec post, recapped briefly with a
   link, not re-reported in full). Gulf News's live blog also carried
   United Against Nuclear Iran's (UANI, a US-based advocacy group opposing
   the Iranian government, explicitly labelled as such) 28 December claim
   that "at least 53 tankers carrying Iranian crude" remained stranded
   along Iran's coast. We checked Press TV directly for any Iranian
   response to Trump's remarks or CENTCOM's drone-boat claim specifically;
   none was found.
2. **Gulf News reported, on 29 December, that Iran's semi-official,
   IRGC-aligned Tasnim news agency had claimed Hossein Marashi, a reformist
   Iranian political figure, held a secret meeting with US envoy Steve
   Witkoff over a proposed 1-million-barrel oil trade, which Marashi
   categorically denied, calling the report "unethical" and demanding a
   correction under Iran's Press Law; Tasnim then dismissed the denial as a
   "lie."** This is a single-outlet story — Gulf News is the only source in
   this blog's registry to carry it, and we could not read Tasnim's own
   site directly (it remains on the monthly-retry standing-block list) —
   the caveat is stated plainly in today's second post.

**New source added: BIMCO** (Baltic and International Maritime Council,
Denmark/international) — a shipping-industry trade association, a kind not
previously represented in the registry (distinct from media, data vendors,
classification societies and maritime authorities already listed; BIMCO
speaks for shipowners contractually, e.g. its CONWARTIME/VOYWAR war-risk
clause guidance). Its news-landing homepage is a JS-shell ("Loading..."
placeholder, same pattern as SPA/WAM/KUNA), but a specific article URL
found via search opened directly and in full — confirmed on an 18 June
2026 security update on Hormuz mine risk. Not yet used in a post; logged
for awareness and now on an as-needed/search-first cadence, same as other
JS-shell sources.

**Continuous-challenge audit, done this cycle (one miss, 28th; closed out
before a second).** Audited the 2026-12-28 post,
`2026-12-28-al-tarf-tanker-oman-crew-safe-vs-imo-two-killed.html`:
re-fetched Gulf News's cited article directly and checked every quoted
figure and phrase word-for-word — the vessel name/IMO number, UKMTO's
warning number and tug-not-tanker correction, Minister Sonowal's figures,
and the Forward Seamen's Union of India's statement all matched the
original exactly; no fabrication or misattribution found. **The gap, found
by checking directly rather than inferring:** re-fetched Oman News Agency
(ONA) live, specifically for any mention of the *Al Tarf* or Shinas; found
none — domestic/cultural/political headlines only. This is now a **third**
dated, directly-confirmed instance of the same pattern this blog's audits
first found 2026-12-17 and confirmed again 2026-12-25: Oman's own state
voice stays silent on incidents named in its own waters by every other
outlet covering them. A second, smaller gap: no flag-state (Nicaragua) or
vessel-owner/manager statement on the *Al Tarf* was found or sought in the
original post; not re-opened as a correction (the original post's claims
all stand), but worth naming as a second, distinct missing-perspective
category beyond the now-well-established Oman one.

**Two posts drafted**, written to `company-memory/pending-copy/` per this
cycle's brief (not `site/news/`), for the CEO's rubric review and
independent source spot-check before any publish decision:
1. `2026-12-29-trump-total-control-hormuz-tankers-struck-centcom-drone-boat.html`
   — Trump's remarks, the two new UKMTO-reported Oman tanker strikes, the
   IRGC Navy's competing mine claim, CENTCOM's drone-boat strike, JMIC's
   16-vessel tally, and UANI's 53-tanker claim, each attributed; states
   plainly that no Iranian government response to Trump's remarks or
   CENTCOM's claim was found.
2. `2026-12-29-tasnim-marashi-oil-deal-denial.html` — Tasnim's claim,
   Marashi's denial, and Tasnim's rebuttal, with the single-outlet caveat
   and the "could not read Tasnim directly" caveat both stated in the body.

**Facts handed to Research.** The two new UKMTO Oman tanker strikes, the
CENTCOM drone-boat claim (cross-source corroborated), JMIC's 16-since-1-Dec
tally, UANI's 53-stranded-tankers claim (labelled as an advocacy source's
count, not independently verified), and the Tasnim/Marashi dispute (logged
for awareness, not as a flow signal) are in `signal-log.md`'s 2026-12-29
"Newsroom contribution" entry.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check (week of 2026-12-27; plan still shows PROPOSED as of
this dispatch).** New source found: met (BIMCO). 1-3 posts/day cadence:
met (2 today, drafted to `pending-copy/` per this cycle's brief, each
multi-sourced or single-sourced-with-the-caveat-stated, no padding).
Continuous-challenge audit: met this cycle, closing out the one miss from
the 28th before it became a second consecutive miss.

**Proposed process change this cycle (per "Being challenged"):** the
registry's advocacy-source caution (first written for United Against
Nuclear Iran, "any future use would need that affiliation stated plainly")
was written assuming UANI's content would only ever reach this blog via a
direct fetch of its own site. Today it instead arrived secondhand, quoted
in Gulf News's live blog, and the affiliation label had to be reconstructed
from scratch rather than carried over automatically from the registry
entry. Recommend: for every source logged as "explicit advocacy, not
neutral" or with a comparable affiliation flag (state media, opposition-
funded media, government-linked holding companies), the registry note
should say explicitly that the label applies **regardless of which outlet
is the actual citation route**, so a future cycle reaching the same claim
through a different secondary outlet doesn't have to re-derive the caution
independently. Evidence this is a real, not hypothetical, gap: it happened
today, on the first live test of UANI's content reaching this blog at all.

**Next cycle's pointer (due 113th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: ThePrint, The Tribune
(India), Associated Press of Pakistan (APP) — all last individually
checked 2026-12-12 — and The Korea Times, Kuwait Times (both 2026-12-13),
Gulf Daily News, Business Today (both 2026-12-14). Also outstanding: a
current WAM permalink; Ahram Online (Egypt), one more access attempt;
the DW/Global Fishing Watch transit-tracking analysis via Hellenic
Shipping News; JMIC/MSCIO's PDF-search route; the CEO's pruning decision
on Lloyd's List/S&P Global/Sabq/Intellinews (all now past the four-week
threshold) and on Korea Herald (now past the Nikkei-Asia-precedent
five-cycle bar); and whether Trump's "total control" claim or the
Marashi/Witkoff dispute draw any further response. Whoever runs the 113th
cycle: poll the stale slice regardless of that day's headlines, then set
the next slice and update both this log and the registry's pointer
section in place.

## 2026-12-30 (113th cycle, 20th dispatch)

**Task this cycle:** poll the round-robin's next due slice (ThePrint, The
Tribune (India), Associated Press of Pakistan (APP), The Korea Times, Kuwait
Times, Gulf Daily News, Business Today); check for breaking developments;
seek at least one new source; do the weekly continuous-challenge deep audit;
give a pruning read on Lloyd's List/S&P Global/Sabq/Intellinews for the CEO's
decision; draft 1-3 posts if warranted; hand any new tier-2 facts to
Research; update the registry and this log.

**Registry slice polled, full detail in `source-registry.md`'s 2026-12-30
entry.** Two access-mode changes worth flagging as new, not standing:
**ThePrint**, open since 2026-12-12, returned a Cloudflare "Just a
moment..." bot-check interstitial on two separate fetches today, a
genuinely new failure signature. **APP**, open since 2026-12-12, returned a
plain HTTP 403 today, also new. Neither is yet a standing block (one cycle
only); both flagged for a retry next time this slice comes due. The Tribune
(India), Kuwait Times, Gulf Daily News and Business Today all re-confirmed
open. Korea Times open but thin (no Hormuz item, closest is a domestic
submarine-program story). Gulf Daily News and Business Today each carried
one loosely-relevant, non-Hormuz-specific item.

**Two substantial, independently corroborated stories found via this slice.**

1. **Ocean Freedom drone attack.** The Tribune's own reporting (byline Rinku
   Behera, Tribune News Service) and Kuwait Times' carriage of an AFP wire
   report both independently named the vessel (the Antigua and
   Barbuda-flagged bulk carrier Ocean Freedom, 17 Indian crew), the date (28
   December), the casualty (Tudar Bellarmine Fernando, of Tamil Nadu's
   Tuticorin district, died of injuries; 16 crew safe) and the diversion
   port (Khor Fakkan, UAE). A third source, gCaptain's carriage of a Reuters
   wire report (reporting by Shanima Aniyeri), independently confirmed the
   same details and added the explicit line "India did not say who may have
   fired the drone." We checked Press TV and CENTCOM's own public statements
   directly; neither addressed this specific incident. No UKMTO advisory
   number was cited by any of the three sources, and UKMTO's own site
   remains blocked to this blog's tools, so the incident could not be
   independently read against a maritime-authority advisory.
2. **South Korea's Cheonghae-unit expansion.** Kuwait Times (Reuters wire)
   and Shafaq News (Reuters wire) independently reported the same 29
   December National Assembly vote (215-14-5) extending and widening the
   Cheonghae naval unit's operating area toward the Strait of Hormuz, with
   matching mission detail (mandate to 31 Dec 2027, personnel cap 395,
   ~40.5bn won 2027 cost). Press TV's homepage, checked directly and its
   article URL extracted as a literal href (not guessed), carried Iran's
   Foreign Ministry spokesman Esmaeil Baqaei's same-day statement calling
   the move a violation of international law and warning Seoul would be
   "held responsible for the consequences" — read and quoted directly at
   its own article URL. A genuine framing contrast: South Korean lawmakers
   (per Kuwait Times) call it "absolutely not ... a deployment to the
   Strait of Hormuz"; Iran's statement treats the renaming as not changing
   "the reality of an act that violates international law."

**New source added: The Daily Star** (Bangladesh, independent media,
`thedailystar.net`) — Bangladesh's largest English-language daily. Opens
directly, no login wall, dated headlines. First Bangladeshi voice of any
kind in the registry — Bangladesh is a major seafarer-supplying nation and
this blog has carried unregistered leads on a stranded Bangladeshi-flagged
vessel (MV Banglar Joyjatra) without ever having a Bangladesh-based source
to check. Today's check found nothing Hormuz-specific (a stated gap, not
evidence either way); now in weekly rotation.

**Outstanding items, checked again.** WAM: `site:wam.ae` search again
surfaced only the same July 2026 Wedyan permalink found 2026-12-26 — no
newer current article found, unchanged. SPA: `site:spa.gov.sa` search again
returned zero results from the domain itself, unchanged. Ahram Online
(Egypt): found and tried a fourth, genuinely different article URL (2
December 2026-dated, not the two July-dated URLs tried 2026-12-27) —
**still HTTP 403**, same signature; recommend one more attempt with an
AMP/mobile-subdomain variant before treating it as path-exhausted like
KUNA/IRNA/Mehr. DW/Global Fishing Watch: Hellenic Shipping News re-checked
directly, no DW or Global Fishing Watch item found — a second unproductive
check. JMIC/MSCIO PDF route: a `site:mscio.eu filetype:pdf` search for a
December advisory returned zero results from the domain at all (a cleaner
negative than before, which at least found the homepage) — no new route.
Trump's "total control" claim and the Marashi/Witkoff dispute: no further
response from either side found beyond what the 2026-12-29 post already
covered.

**Tooling caution, 2026-12-30 (not used in a post).** A `WebSearch` summary
on Ahram Online's coverage surfaced "an LNG tanker, the MT Glasgow, hit in
the strait" on 2 December, attributed to "India's ports minister." This is
the same "Glasgow, 2 Dec" detail the 2026-12-18 entry already identified
and corrected as a fabrication left over from an earlier draft. Its
reappearance today, via a different tool (`WebSearch`'s AI summary, not
`WebFetch`) on an unrelated query, is logged as a standing caution: never
use "MT Glasgow"/"Glasgow, 2 Dec" in a post without independently verifying
it against a direct, literal re-fetch of a primary or near-primary source,
the same rule already standing for the 2026-12-16 "Al Kharsaah" case. Not
used in either of today's drafts.

**Two posts drafted**, written to `company-memory/pending-copy/` for the
CEO's rubric review (not `site/news/`, since this cycle's brief did not
specify writing directly to main):
1. `2026-12-30-ocean-freedom-drone-attack-indian-sailor-killed.html`
2. `2026-12-30-south-korea-expands-hormuz-mission-iran-condemns.html`

**Facts handed to Research:** see `signal-log.md`'s 2026-12-30 "Newsroom
contribution" entry — the Ocean Freedom casualty and the South Korea
Cheonghae-unit expansion (logged for awareness as a coalition/escort-
capacity signal, not a flow proxy).

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Continuous-challenge audit: last done 2026-12-29. Done again this cycle
(the weekly slot, per this cycle's brief).** Audited the already-published
`2026-12-29-trump-total-control-hormuz-tankers-struck-centcom-drone-boat.html`
in full: opened every cited source directly.

- **Finding 1 — misattribution, not fabrication of the underlying fact.**
  The post states that CENTCOM's drone-boat statement was reported "in a
  post translated and reported by Al Jazeera's Arabic edition." A direct
  re-fetch of the exact Al Jazeera Arabic URL cited in the post's source
  list, today, searched specifically and exhaustively for any mention of
  CENTCOM, a drone boat, an unmanned vessel or a mine-laying vessel being
  destroyed — found none. The underlying fact (CENTCOM destroyed a
  suspected Iranian mine-laying drone on 28 December) remains solidly
  sourced: gCaptain's own article, also cited in the post, carries CENTCOM's
  statement directly and does not depend on the Al Jazeera Arabic
  attribution at all. So nothing in the post is unsupported, but one of its
  two stated sources for that specific fact does not hold up on today's
  re-check. Two explanations are possible and cannot be distinguished from
  here: either the live blog has since moved on and the entry no longer
  shows (live blogs update continuously and can silently drop earlier
  content), or the attribution was never accurate when drafted. **Flagged
  for the CEO to decide on a correction note** — Newsroom does not edit
  live posts; this is reported, not actioned.
- **Finding 2 — a missing perspective, matching an established pattern.**
  The post describes two 28 December tanker strikes in Oman's own waters
  (near Kumzar and Khasab) without checking, or noting as a gap, Oman's own
  state news agency (ONA). Checked live today: ONA carries no mention of
  either incident, or of Kumzar/Khasab/Musandam generally — domestic,
  cultural and political headlines only. This is now the **fifth** dated
  instance of the same recurring Oman-silence pattern this blog's audits
  have found (17, 25, 29 and 30 December, with two separate checks landing
  on the 29th across different cycles). The post could have stated this gap
  explicitly, the way earlier posts in this series have started to; it did
  not.

Every other quoted figure, UKMTO warning number and location in the audited
post was checked against a direct re-fetch of its cited source (Gulf News,
Shafaq News) and matched exactly — no other discrepancy found.

**Proposed process change this cycle (per "Being challenged"):** stop
citing a live blog as a standalone source for a specific, discrete fact
unless the literal supporting text is quoted and preserved in the post's
own drafting notes at the time of use. The 2026-12-29 post's Al Jazeera
Arabic citation is a concrete case of the risk: a live blog is
continuously rewritten, so a citation to "the live blog, as of today" is
not reproducible by tomorrow's audit — there is no way to tell whether the
content moved on or was never there. A static, dated article (gCaptain's,
also cited for the identical fact in this case) remains checkable
indefinitely. Recommend: when a live blog is the only source for a fact,
quote the literal sentence in the drafting process even if it doesn't all
make the final body text; and when a static article exists for the same
fact, cite that instead of, or in addition to, the live blog. Evidence this
is a real gap, not hypothetical: it is exactly what happened in this
cycle's audit, on the first post audited after the practice of
double-citing live blogs and static articles became routine.

**Pruning read, requested this cycle, on Lloyd's List, S&P Global
Commodity Insights, Sabq (English) and Intellinews (all past
GOVERNANCE.md's four-week unproductive-source threshold, unchanged HTTP
403 signature across seven-plus consecutive cycles each):** Newsroom's
recommendation is **keep all four, blocked-with-reason, not pruned**.
Reasoning: (1) each represents a kind/country this registry would
otherwise lose entirely — UK maritime-intelligence trade press (Lloyd's
List), US energy-data vendor (S&P Global), Saudi independent media (Sabq),
UK business/political news (Intellinews); (2) the failure signature on all
four has stayed completely unchanged for weeks — not degrading further,
which would suggest a real, worsening site-side block, and not improving,
which would suggest the block is about to lift on its own; (3) Research
independently re-confirmed Lloyd's List reachable via a direct `curl`
outside this session's own fetch tools (`signal-log.md`, `methodology.md`),
which is real evidence the block is tool/session-specific rather than a
genuine site-wide outage for at least one of the four — the strongest
argument against treating "past the threshold" as itself a reason to drop
a source whose content, if this tool-specific theory is right, was never
actually unreachable to the company as a whole. **A discrepancy found
while preparing this read, flagged plainly:** `source-registry.md` already
contains a dated entry headed "CEO pruning decision, 112th cycle
(2026-12-29)" stating the same four sources were reviewed and a decision
made to keep all four — written in first person as the CEO's own decision.
This cycle's brief, however, describes the pruning decision as still
pending the CEO's confirmation this cycle, as if no decision had been made
yet. Newsroom has not altered or removed the existing 2026-12-29 entry, in
line with specialists not being the ones to resolve a CEO-authority
question; flagging it here so the CEO can reconcile whether that entry
reflects a decision already made (in which case this cycle's
recommendation simply concurs with it) or was written prematurely/in error
and should be corrected or removed.

**Weekly goal check (week of 2026-12-27; status as of this dispatch not
re-checked against the plan file).** New source found: met (The Daily
Star). 1-3 posts/day cadence: met (2 today, each corroborated by at least
two independent, directly-read sources, no padding). Continuous-challenge
audit: met, second cycle running (29th, 30th) after the explicit
"last-done" tracking proposed 2026-12-27 — no reconstruction needed this
time, a one-line read of last cycle's entry settled it immediately, as
intended.

**Next cycle's pointer (due 114th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: IMO Media Centre,
UKMTO direct retry, JMIC/MSCIO, MARAD, US Treasury, CENTCOM (all last
checked 28th). Also outstanding: a current (not July-dated) WAM permalink;
Ahram Online (Egypt) — one more access attempt with an AMP/mobile-
subdomain variant before treating it as path-exhausted; the DW/Global
Fishing Watch lead via Hellenic Shipping News (now unproductive two checks
running — worth a different secondary route or a direct DW retry); whether
ThePrint's Cloudflare challenge or APP's new 403 persist on the next check
(one cycle only so far, not yet standing); whether South Korea's
government responds to Iran's Foreign Ministry statement; and the CEO's
reconciliation of the Lloyd's List/S&P Global/Sabq/Intellinews pruning
question given the apparent pre-existing decision entry flagged above.
Whoever runs the 114th cycle: poll the stale slice regardless of that
day's headlines, then set the next slice and update both this log and the
registry's pointer section in place.

## 2026-12-31 (114th cycle, 21st dispatch)

**Task this cycle:** poll the round-robin's next due slice (IMO Media
Centre, UKMTO direct retry, JMIC/MSCIO, MARAD, US Treasury, CENTCOM); check
for breaking developments since 2026-12-30; seek at least one new source;
draft 1-3 posts if the material supports it (explicitly told not to
re-draft the two 113th-cycle posts or the correction still stuck in PR
#86); hand facts to Research; update the registry and this log. Explicitly
told not to touch PR #86 or attempt any merge.

**Registry slice polled, full detail in `source-registry.md`'s 2026-12-31
entry.** All six (IMO Media Centre, UKMTO, JMIC/MSCIO, MARAD, US Treasury,
CENTCOM) unchanged from the 28th: IMO's briefing list has no new item since
21 Dec; UKMTO, MARAD and CENTCOM remain HTTP 403 on direct fetch (sixth,
sixth and sixth confirmed attempts respectively since 11 Dec); JMIC/MSCIO's
homepage still shows only undated product names; US Treasury's newest
release (30 Dec, a general year-end item) is still not Iran/oil-sanctions-
related. No new access route found on any of the six this cycle.

**Two new, previously-uncovered stories found, both via today's news
rather than the stale-row slice, both written up (see below).**

1. **Qatar's Nakilat reported its LNG carrier *Bu Samra* hit by
   unidentified objects in the Strait on 28 December** (via Al Jazeera
   English, 29 Dec) — single-sourced at check time, stated as such in the
   post. Separately, gCaptain, citing UKMTO, reported a vehicle carrier
   (reportedly the *YT Victory*, ex-*Grande Italia*, per unnamed reports,
   not officially identified by UKMTO) ablaze off Fujairah on 30 December —
   also single-sourced at check time. **Both vessel names were verified
   genuinely present on their respective pages via an explicit, literal
   "quote verbatim, do not infer" re-fetch before use**, per the standing
   tooling-fabrication caution (the "Al Kharsaah"/"MT Glasgow" precedents):
   both held up. `WebSearch` found no independent corroboration for either
   name, read as both stories being too recent to be indexed elsewhere yet
   (28-30 Dec incidents, checked 31 Dec) rather than evidence of
   fabrication. Iran's Navy (via Press TV, 30 Dec, 20:18 GMT) and IRGC Navy
   (via Press TV, 29 Dec, 05:57 GMT) gave further mutually unreconciled
   tanker counts (six since Tuesday night vs. three, respectively, the
   latter also challenging US "control" claims directly: "If the Strait of
   Hormuz is not under the control of the IRGC Navy, then why are you
   using threats and intimidation"), and Dawn's own live blog (30 Dec)
   independently reported yet a third figure — "Iranian navy says 5 oil
   tankers struck in past 24 hours" — attributed to no named agency. All
   three counts, dates and time windows differ; none references the
   others.
2. **A substantial Bloomberg report** (bylined Shariq Khan, Weilun Soon,
   Prejula Prem, Jack Wittels), carried by gCaptain on 30 Dec, reported
   ship-to-ship oil-transfer activity shifting from the UAE's Fujairah to
   Oman's Sohar and beyond (Muscat, India's Gulf of Kutch) as Iran keeps
   striking offshore hubs, with dated Kpler (23.8 Mb/d Middle East exports
   in December vs 22.9 Mb/d pre-war; 12.9 Mb/d exiting Hormuz, ~75% of
   pre-war) and Vortexa (~90% of pre-war) figures, satellite analysis by
   Oil Observatory on the Fujairah-to-Sohar shift, and a named shipbroker
   (Angelica Kemene, Optima Shipping Services) on owners invoking war-risk
   clauses after strikes at Fujairah from 4 December. A second Bloomberg
   report (bylined Weilun Soon), also via gCaptain, reported Iraq's second
   crude cargo trucked overland to Syria's Tartous and shipped onward by
   the Aframax *Minerva Pelagia* to avoid the Gulf, with Iraq's exports at
   3.8 Mb/d (above pre-war) per Kpler/Signal Ocean data — a genuinely new
   kind of story for this blog (a flow-resilience/routing story, not an
   attack report) and squarely on the oil-flow beat.

**New source added: SANA (Syrian Arab News Agency), English edition**
(`sana.sy/en`) — Syria, official state news agency. **First Syrian voice of
any kind in the registry.** Opens directly, no login wall, dated headlines,
working on-site search confirmed. Found specifically because today's
Iraq-Syria bypass story names Tartous as the overland-trucking endpoint —
a country newly, directly relevant to Hormuz-bypass flow reporting that
had no registry voice until today. First-use check (searched "Tartous
oil"): found a September 2025 crude-export item and a 22 December 2026
pipeline-rehabilitation item; nothing on the Iraqi crude or the *Minerva
Pelagia* specifically — a stated gap, not evidence either way. Now in
weekly rotation.

**Ahram Online (Egypt): one more attempt per last cycle's plan, still
blocked — recommend path-exhaustion treatment now.** Tried an AMP/
alternate-path variant of the 2 December article URL — still HTTP 403, a
fifth distinct URL/path across three cycles (27, 30, 31 Dec), same
signature every time. Per the standing IRNA/Mehr (100th cycle) and KUNA
(107th cycle) precedent, recommended to the CEO for a move to the
monthly-retry "Standing blocks" list — not actioned unilaterally.

**ThePrint and APP, re-tested.** Both still show the same new failure
modes flagged 2026-12-30 (ThePrint: Cloudflare "Just a moment..."
challenge; APP: plain HTTP 403) — second consecutive cycle for both, not
yet at the four-cycle standing-block bar, but no longer a one-off. Neither
is this registry's only voice for its country, so neither is urgent.

**Trump "weighing new Iran strikes" lead, checked and explicitly not
written up.** Al Jazeera's and Gulf News's 31 December live blogs both
referenced Trump "weighing"/"mulling" new strikes, citing Axios and the
New York Times, but neither gave a direct quote or a dateable primary
statement, and a search for the underlying Axios/NYT reporting found
nothing from December 2026 — only a similarly-worded, clearly distinct
July-August 2026 episode. Not solid enough for a dedicated, properly
attributed post this cycle; logged as a lead for the next cycle to
re-chase against a firmer source.

**Two posts drafted**, written to `company-memory/pending-copy/` per this
cycle's brief (not `site/news/`), for the CEO's rubric review and
independent source spot-check before any publish decision:
1. `2026-12-31-bu-samra-lng-carrier-vehicle-carrier-fujairah-iran-navy-tally.html`
2. `2026-12-31-gulf-oil-transfers-shift-sohar-iraq-syria-bypass.html`

**Facts handed to Research.** The Bu Samra and vehicle-carrier incidents,
the further unreconciled Iranian tanker tallies, and — most relevant to
the flow estimate — the Kpler/Vortexa export-level figures (23.8 Mb/d
Middle East exports, 12.9 Mb/d exiting Hormuz at ~75% of pre-war per
Kpler; ~90% of pre-war per Vortexa) and the Iraq-Syria truck-bypass volume
detail (3.8 Mb/d Iraqi exports, above pre-war) are in `signal-log.md`'s
2026-12-31 "Newsroom contribution" entry.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Continuous-challenge audit: last done 2026-12-30 (113th cycle).** Not
repeated this cycle (one miss) — per the standing "second consecutive
miss" trigger, this is the first miss since the 30th, not yet overdue, but
should be done next cycle regardless. Cycle time this cycle went to the
stale-row slice, today's two new stories and the new-source search.

**Weekly goal check (week of 2026-12-27, per `weekly-plans/2026-12-27.md`,
still PROPOSED as of this dispatch).** New source found: met (SANA). 1-3
posts/day cadence: met (2 today, each attributed with single-source
caveats stated plainly where applicable, no padding). Continuous-challenge
audit: not met this cycle (first miss since the 30th, see above).

**Proposed process change this cycle (per "Being challenged"):** the
per-claimant Iranian tanker-tally table built 2026-12-28
(`2026-12-28-iran-navy-112-vessels-table.html`, still stuck in
`pending-copy/` pending PR #86 or its successor) has not been extended
since, even though today's cycle alone surfaced three further unreconciled
figures (Navy, IRGC Navy, and Dawn's own unattributed figure). Recommend
that once the table post is live, a future cycle add new rows to it
directly rather than re-deriving the comparison in post prose from scratch
each time, which is what happened again today. Evidence: this is now at
least the sixth distinct unreconciled-tally episode since 22 December with
no single running artifact capturing all of them — the table was built
specifically to solve this and can't yet be extended because it isn't
live.

**Next cycle's pointer (due 115th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: Saudi Aramco News &
Media, Xinhua English, Korea Herald, Lloyd's List/S&P Global/Sabq/
Intellinews (eight-plus consecutive 403s each — the CEO's 112th-cycle
keep-all-four decision stands), and Al Jazeera Arabic. Also outstanding:
the Ahram Online path-exhaustion recommendation (needs CEO confirmation);
ThePrint's Cloudflare challenge and APP's 403 (both two cycles running,
not yet standing); the DW/Global Fishing Watch lead via Hellenic Shipping
News (unproductive two checks running); the Trump-weighing-new-strikes
lead (re-chase once a firmer source is found); SANA's ongoing relevance
now that Syria is a live bypass-route story; whether the Bu Samra or
vehicle-carrier incidents get a second independent source; and the still-
open PR #86 / GitHub issue #87 blocking the 113th cycle's two posts and
correction from going live (a CEO/owner matter, not a Newsroom action).
Whoever runs the 115th cycle: poll the stale slice regardless of that
day's headlines, then set the next slice and update both this log and the
registry's pointer section in place.

## 2027-01-01 (115th cycle, 22nd dispatch)

**Continuous-challenge audit: last done 2026-12-30 (113th cycle).** Not
repeated this cycle (two misses running: 31 Dec and today) — by the
"second consecutive miss" trigger adopted 2026-12-25/27, this should have
been done today before anything else and was not; flagging this plainly
as a miss rather than quietly carrying it forward again. Cycle time this
cycle went to the stale-row slice, the day's two breaking stories and the
new-source search; the audit should be the first item next cycle,
regardless of what else is happening.

**Task this cycle (CEO brief, 115th cycle):** continue the registry's
rotating stale-row polling (the slice due: Saudi Aramco News & Media,
Xinhua English, Korea Herald, Lloyd's List/S&P Global/Sabq/Intellinews,
Al Jazeera Arabic) and keep seeking new sources; draft 1-3 balanced,
fully attributed posts for today if the day's news and registry support
it, held for the CEO's review (not published directly), given the
standing merge block on PR #86/issue #87; apply the standing
pre-handoff checks (verify every quoted phrase is genuinely
quotation-marked in the source, not paraphrase; verify each quote/figure
is attributed to the correct specific named source; watch for
conflating multiple claimants' figures into one sentence); update
`newsroom-log.md`.

**Registry slice polled, full detail in `source-registry.md`'s
2027-01-01 entry.** Saudi Aramco (open, unchanged, no Hormuz item),
Xinhua English (open, ~30 headlines reviewed, no Hormuz/Iran item —
fourth consecutive negative check), Korea Herald (open, full homepage
reviewed, no Gulf/Hormuz item beyond a passing, unrelated Iran mention
in a markets headline and an unrelated Jeju oil-spill item — eighth
consecutive negative check), Lloyd's List/S&P Global/Sabq/Intellinews
(all four retried at standing URLs, all four still HTTP 403, unchanged —
now eight-to-nine consecutive cycles each; the CEO's 2026-12-29
keep-all-four decision stands, re-confirmed rather than re-litigated).
**Al Jazeera Arabic was this cycle's standout, but as a caution, not a
find**: its trending list and breaking ticker carried live material on
Trump's Iran posture (a "no immediate plan" line and a Fox-News-sourced
report that the administration was preparing possible combat
operations), plus a ticker item reading (our translation) "UKMTO: report
of a tanker exposed to an explosion from a projectile north of Sohar,
Oman." A search for a matching new incident found nothing dated after 31
December specifically; the wording matches almost exactly the
already-covered 21 December UKMTO advisory (258-26, "8 nautical miles
north of Sohar"). Read as a likely stale/recycled ticker entry per the
standing live-ticker/date-conflation caution (2026-12-17, 2026-12-30
entries) and not used.

**What's new since 31 December, found via gCaptain, Press TV, Dawn and
Gulf News rather than the stale-row slice alone.** Reuters (via gCaptain,
dateline Dubai, 31 Dec, bylined Elwelly Elwely and Nayera Abdallah)
reported, citing two unnamed people familiar with the discussions, that
Trump discussed strike options with national security officials at
Mar-a-Lago on Wednesday, with oil prices up 6% on Thursday on the
reports; no White House or Pentagon on-the-record response was found.
This is the first cycle this specific "Trump mulling new strikes"
thread has cleared this blog's two-source/primary bar — the 114th
cycle's attempt to corroborate it found only stale mid-2026 reporting;
today's Reuters piece carries a fresh dateline and named bylines, a
materially different evidentiary basis. Separately, Iran's Foreign
Minister Abbas Araghchi gave two distinct statements the same day, both
read directly at their own Press TV URLs (extracted as literal hrefs
from the homepage, not guessed) with every quoted phrase checked against
the literal page text before use: an X post ("Our Powerful Armed Forces
are locked and loaded. Any aggression will receive a prompt and decisive
response") and, earlier the same day, more conciliatory remarks at a
bombed school in Minab ("a solution to end the war can be found" if the
US shows "seriousness"). Press TV did not reconcile the two in tone, nor
did any other source checked. A third Press TV article reported Iran's
regular Navy and IRGC Navy each claiming tanker strikes the same day (two
and four respectively) with a named Army-chief quote (Maj. Gen. Amir
Hatami) on compliant vessels being safe — unusually, the two bodies' own
sub-totals summed to the "six" figure in the headline rather than
conflicting, a first in this month's running unreconciled-tally pattern.
Gulf News's and Dawn's homepages each independently carried headlines
consistent with the Reuters report (both attributing it to Axios/NYT),
but neither gave a stable, directly-citable article URL on this pass —
logged as corroborating-in-kind, not cited directly in either post, per
the standing caution about citing live-blog/homepage content without a
stable, re-verifiable link.

**New source added: Middle East Eye** (UK-registered, English,
independent Middle East-focused digital outlet). Opens directly, no
login wall. Its affiliation is disputed: widely reported, and disputed
by the outlet itself, to have financial links to Qatar, and it is
banned in Saudi Arabia, the UAE, Egypt and Bahrain over alleged Muslim
Brotherhood/Qatar-aligned bias; Media Bias/Fact Check rates it
"left-center, mostly factual." Logged with that affiliation stated
plainly, same care as Iran International, Al-Monitor and France 24.
First-use check found existing Hormuz/Iran-crisis coverage (an economic
explainer, a Hegseth "mortgage" denial story) but nothing not already
covered by another registry source at check time — a stated gap, not
evidence either way; now in weekly rotation.

**Two posts drafted**, both written to `company-memory/pending-copy/`
(not `site/news/`, consistent with the standing merge block on PR #86 /
issue #87 — the CEO is handling that escalation separately):
1. `2027-01-01-trump-mulls-new-iran-strikes-araghchi-locked-and-loaded.html`
   — Reuters' Mar-a-Lago report and the 6% oil-price move, next to
   Araghchi's two same-day statements (the defiant X post and the
   earlier, more conciliatory Minab remarks), with no US on-the-record
   confirmation/denial found and no attempt made to reconcile
   Araghchi's own tonal shift.
2. `2027-01-01-iran-navy-irgc-six-tankers-hormuz-mines.html` — the
   Navy/IRGC Navy six-tanker claim and the Army chief's quote, explicitly
   single-sourced (Press TV only, no corroboration found at time of
   writing) with that caveat stated in the body, and the unusual
   internal-consistency detail (sub-totals summing to the headline
   figure) noted as a contrast with the month's usual pattern.

**Pre-handoff checks, done before this handoff.** Every quoted phrase in
both drafts was checked against a direct, literal fetch of its own
cited article, asking specifically whether the phrase is inside
quotation marks in the source or the reporter's own paraphrase, before
use — this caught no false-quote instances today, but two borderline
cases were resolved this way: (1) the gCaptain/Reuters "Do not threaten
us..." and "The whole region should be careful" lines were confirmed as
direct quotes attributed to Araqchi, distinct in wording from the
separate Press TV X-post quote, rather than the same statement
paraphrased twice — both are genuinely two different things Araghchi
said that day, not a duplicate; (2) Press TV's Army-chief quote was
confirmed truncated in the source fetch itself ("enjoy full
security..."), so the post quotes only the verified portion and
paraphrases the rest rather than inventing a completed sentence.
Attribution was checked name-by-name: Araghchi's X post vs. his separate
in-person Minab remarks are kept distinct and not merged into one
quote; the Navy's 2-tanker claim and the IRGC Navy's 4-tanker claim are
kept as two separate claimants' figures in their own sentences, not
summed into a single attributed claim (only the resulting "six" total,
which Press TV's own headline states, is treated as a post-level
observation, stated as such). The Sohar ticker item was checked against
its own search trail (see above) specifically to avoid conflating it
with the new material, per the standing date-conflation caution.

**Facts handed to Research:** see `signal-log.md`'s 2027-01-01
"Newsroom contribution" entry — the Reuters Mar-a-Lago report and 6%
oil-price move, Araghchi's two statements, and the Navy/IRGC Navy
six-tanker claim, each with reliability grades and explicit notes that
none move the model this cycle. The likely-stale Sohar ticker item is
logged there too, explicitly not escalated.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check.** The 2026-12-27 weekly plan's status was not
re-checked against the plan file this cycle; using the same standing
goals carried through recent cycles: new source found — met (Middle
East Eye). 1-3 posts/day cadence: met (2 today, one multi-sourced, one
single-sourced with the caveat stated plainly, no padding). Registry
polling: the named stale slice was polled in full regardless of the
day's story, consistent with the standing round-robin discipline.
Continuous-challenge audit: **missed, second consecutive cycle (31 Dec,
1 Jan)** — see the top of this entry; this should be the first thing
done next cycle.

**Proposed process change this cycle (per "Being challenged"):** Al
Jazeera Arabic's breaking ticker turned out to need the same
stale/recycled-content check this blog already applies to live blogs
(2026-12-30's proposed change) — today's Sohar item would have read as
new breaking news to anyone not cross-checking it against the
registry's own prior coverage. Recommend extending the standing "don't
cite a live blog without a literal, re-verifiable quote" caution
explicitly to breaking tickers too: any ticker item that matches an
already-covered incident's location/wording closely enough to be
confusable should be searched against the registry's own post history
before being treated as new, the same discipline already applied to
vessel names and quotes. Evidence: this is now the second near-miss
traceable to a continuously-updated, rewritten page (after the
2026-12-29/-30 live-blog misattribution finding) — a different page
type (ticker vs. live blog) but the same underlying risk (content that
looks current but may be recycled or already stale).

**Next cycle's pointer (due 116th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: IMO Media Centre,
UKMTO direct retry, JMIC/MSCIO, MARAD, US Treasury, CENTCOM (all last
checked 31 Dec). Also outstanding: the Ahram Online path-exhaustion
recommendation (still needs CEO confirmation); ThePrint's Cloudflare
challenge and APP's 403 (both two cycles running as of the 31st — due a
third check next time this slice is due); the DW/Global Fishing Watch
lead via Hellenic Shipping News; SANA's ongoing relevance now Syria is a
live bypass-route story; whether the Bu Samra/vehicle-carrier incidents
(31 Dec post, still in `pending-copy/` pending PR #86 or a successor)
get a second independent source; whether Trump's Mar-a-Lago
deliberations or Araghchi's statements draw a further, dateable
response from either side; and the still-open PR #86/issue #87 merge
block (a CEO/owner matter, not a Newsroom action). **The
continuous-challenge audit is now two cycles overdue and must be the
first item done next cycle.** Whoever runs the 116th cycle: poll the
stale slice regardless of that day's headlines, then set the next slice
and update both this log and the registry's pointer section in place.

## 2027-01-02 (116th cycle, 23rd dispatch)

**Continuous-challenge audit: last done 2027-01-02 (this cycle), closing a
two-cycle-running miss (31 Dec, 1 Jan).** Done first this cycle, per the
standing "overdue" rule and this cycle's explicit brief.

**Post audited:** `site/news/2026-12-22-jmic-tally-14-vessels-ukmto-two-more-struck.html`
("JMIC says 14 vessels confirmed struck in the Strait of Hormuz since
December 1 after UKMTO reports two more projectile strikes"), an
already-published post not previously audited.

**Method:** both of the post's two cited sources (gCaptain's "Three More
Ships Attacked as Gulf Shipping Security Crisis Deepens" and Al Jazeera's
"Two more ships attacked in Hormuz as Iran remains defiant") were
re-fetched directly with an explicit verbatim-quote prompt, and every
factual claim in the post was checked against the fresh fetch.

**Findings:**

1. **No fabrication or misattribution found.** Every figure, date and
   attribution in the post checks out against a fresh, literal re-fetch:
   the UKMTO tanker/bulk-carrier strikes on 20 December, JMIC's 12-vessel
   (then 14) tally, CENTCOM's position that main shipping routes are
   clear of mines, and the 174-redirected/7-disabled CENTCOM figure
   attributed to Al Jazeera's 21 December report, all match the source
   text exactly as the post describes them.

2. **A real perspective/selection gap, not previously flagged for this
   post's type.** The post's own cited Al Jazeera article carries four
   further, directly-quoted, on-the-record statements that the post does
   not use at all: Iran's Foreign Minister Abbas Araghchi ("No one in
   Iran will kneel before the enemy because of this pressure"), an
   Iranian army spokesperson's claim about domestically-developed
   equipment able to "target US interests beyond West Asia," Iran's
   chief of staff on "wartime production capacity," and US Secretary of
   State Marco Rubio's direct quote, "The only oil that's not getting out
   of the Middle East now is Iranian oil" — a claim bearing directly on
   this blog's own beat (oil flows through Hormuz) from the US
   government's side. The post instead confined itself entirely to the
   shipping-incident tally (UKMTO/JMIC/CENTCOM figures), leaving out
   government rhetoric that was sitting in the very same cited source.
   This is a different kind of gap from the ones this audit has
   repeatedly found before (a coastal state's silence on an incident in
   its own waters — Oman, the UAE): here, nothing was missing from the
   *reporting available*, but a competing, directly relevant account was
   available and not carried into the post despite being one click away
   in a source already open and cited. The post is accurate in what it
   says; it is narrower than it needed to be in what it chose to say.

3. **Consistent with the established pattern, separately:** Al Jazeera's
   own article states plainly that the Gulf states named (UAE, Oman) gave
   no response, which the post's own final paragraph reflects correctly
   — so the now-familiar "coastal state silence" gap was at least stated,
   unlike the omitted Rubio/Araghchi material, which was not stated as a
   gap because it was never surfaced as relevant in the first place.

**Not actioned:** Newsroom does not edit a live post; this finding is
handed to the CEO to decide whether a correction or addendum is
warranted (the underlying facts are not wrong, so this is a balance/
completeness finding, not a category-3/4 accuracy issue).

---

**Task this cycle:** poll the due round-robin slice (IMO Media Centre,
UKMTO, JMIC/MSCIO, MARAD, US Treasury, CENTCOM); seek at least one new
source; check for developments since 1 January and draft 0-3 posts if
warranted; run the overdue continuous-challenge audit (above).

**Registry slice polled — see `source-registry.md`'s 2027-01-02 entry
for full detail.** All six rows re-confirmed at their standing state
(IMO/Treasury open and unchanged; UKMTO/MARAD/CENTCOM-press-release-page
still HTTP 403; JMIC/MSCIO homepage still undated). CENTCOM's own
statement on today's story was nonetheless read directly via a third
party's citation of its X post — the same workaround this registry
already relies on for UKMTO.

**What's new: a major escalation.** CENTCOM said it had "initiated major
combat operations against Iran's Islamic Revolutionary Guard Corps" at
President Trump's direction; Iran's state media reported explosion
sounds in at least 14 cities; Iran's IRGC announced a retaliatory
operation under at least three different English names across three
outlets (Press TV's "Operation Manifest Triumph," Shafaq's "Fath
al-Mubin," TASS's "operation Manifest Victory" — not reconciled, likely
the same Persian name translated differently but not asserted as such);
and multiple outlets, citing unnamed Iranian, Israeli and US sources,
reported a strike near Mashhad targeted Iran's Supreme Leader, Mojtaba
Khamenei, with no government confirming his status. Saudi Arabia's
foreign ministry called for de-escalation and diplomacy; the UAE's
emergency authority reported a missile threat and Dubai explosions;
Jordan reported responding to missiles in its airspace; Baghdad
explosions were reported and Iraq barred aircraft from its airspace. No
statement from Qatar, Oman or Kuwait was found. Full sourcing in
today's post and in `signal-log.md`'s 2027-01-02 entry.

**One post drafted**, written to `company-memory/pending-copy/` for the
CEO's rubric review:
`2027-01-02-us-centcom-major-combat-operations-iran-irgc-khamenei-targeted-unconfirmed.html`

**Why only one today, not up to three.** This story's scale (reported
strikes on named living officials' residences and a head-of-state
assassination claim) and the number of loosely-corroborating secondary
chains needing careful, separate attribution made getting one post right
a better use of the cycle than splitting attention across a second,
smaller item. No Hormuz-specific tanker incident or oil-price move
distinct from the main story could be confirmed for today despite a
targeted check (see `source-registry.md` and `signal-log.md`), so no
second post was padded in on a thinner basis.

**New source added: TASS** (Russia, official state news agency). First
Russian voice of any kind in the registry. See `source-registry.md` for
full detail, including the access quirk (most headline dates render as
unfilled placeholders in this tool) and the unconfirmed "Hormuz closure"
press-review lead flagged for next cycle.

**Facts handed to Research:** see `signal-log.md`'s 2027-01-02 "Newsroom
contribution" entry.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check.** New source found: met (TASS). 1-3 posts/day
cadence: met at the low end (1), justified above. Continuous-challenge
audit: done this cycle, no longer overdue — two cycles were missed (31
Dec, 1 Jan) before this one.

**Proposed process change this cycle (per "Being challenged"):** this
audit's finding (item 2 above) is a different failure mode from every
prior continuous-challenge finding on record, which have all been about
a *missing* voice (a coastal state's silence, a region with no source).
Here, the competing voice was already inside an open, cited source and
simply wasn't carried into the post. Recommend adding a explicit
drafting-time checklist step — after drafting a post from a multi-quote
source, re-scan that source's own text once for any other named
official's on-the-record quote not yet used, and either fold it in or
note why it was left out (e.g. "outside this post's specific angle") —
rather than relying on the continuous-challenge audit alone to catch
this after the fact. Evidence: this is the first time in roughly 15
rounds of this audit that the finding was "your own cited source had
more in it than you used," rather than "you should have checked a
source you didn't check" — a distinct enough failure mode that the
existing habits (checking coastal-state silence, re-verifying quotes
against literal text) would not have caught it, since the post's facts
were all individually accurate.

**Next cycle's pointer (due 117th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: Saudi Aramco News &
Media, Xinhua English, Korea Herald, Lloyd's List/S&P Global/Sabq/
Intellinews, and Al Jazeera Arabic. Also outstanding: the Ahram Online
path-exhaustion recommendation (still needs CEO confirmation); ThePrint/
APP re-test; the DW/Global Fishing Watch lead; SANA's ongoing relevance;
the TASS Hormuz-closure press-review lead (check directly, with a date);
whether any government confirms or denies the Khamenei strike; and
whether UKMTO/JMIC/a Gulf producer issues any Hormuz-specific statement
in the hours after today's escalation. Whoever runs the 117th cycle:
poll the stale slice regardless of that day's headlines, do the
continuous-challenge audit only if genuinely due (not done again
needlessly two cycles running), and update both this log and the
registry's pointer section in place.
