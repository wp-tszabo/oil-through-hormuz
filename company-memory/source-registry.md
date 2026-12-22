# Source registry — Newsroom

Master list of news, official, industry and social sources on the Strait of
Hormuz. Owned by the Newsroom agent (`.claude/agents/newsroom.md`), polled
and updated every cycle. Started 2026-12-10 by owner directive. **First
build-out: 2026-12-11 (Newsroom's first real dispatch).**

**2026-12-12 update (second dispatch):** retried the two gaps the CEO held
the first post for. **Iran:** Press TV (`presstv.co.uk`, not `.ir`) now
works by direct fetch, homepage and individual articles — the first
working Iranian state-media voice in the registry. Tasnim, IRNA, Fars and
Mehr remain blocked even on individual-article URLs. **India:** ThePrint
and The Tribune (India) both now work by direct fetch — closes the gap.
Business Standard/CNBC-TV18/Hindu/Times of India/Deccan Herald remain
blocked. Also added: Oman News Agency (ONA, now open via the exact link
found last cycle) and Associated Press of Pakistan (APP, new source, new
kind for Pakistan). Full detail in each row below and in
`newsroom-log.md`'s 2026-12-12 entry.

**2026-12-13 update (third dispatch):** third straight cycle retrying
Tasnim/IRNA/Fars/Mehr — all still blocked, now treated as a standing
block (see Candidates table). Two new sources added: **The Korea Times**
(South Korea, independent media — opens directly, second working Korean
voice alongside Korea Herald) and **Kuwait Times** (Kuwait, independent
media — first working Kuwait-specific source of any kind; KUNA, Kuwait's
official agency, remains blocked). KUNA retried with a guessed
article-ID URL (still JS-shell); Iraq (INA) and Bahrain (BNA) retried,
still blocked; Business Standard retried with a specific article URL,
still 403; Yonhap retried, still an outright fetch failure. No new
Umm Slal (LNG carrier) development found despite an extensive search —
see `newsroom-log.md`'s 2026-12-13 entry for what was checked. One new
post drafted on a different story (US/Iran dispute over oil-export
figures).

**2026-12-14 update (fourth dispatch):** two new sources added: **Gulf
Daily News** (Bahrain, independent media — opens directly, first
Bahrain-specific independent-media voice; BNA, Bahrain's official agency,
remains blocked, so this closes the "second Kuwaiti or Bahraini voice"
gap named 2026-12-13 from the Bahrain side) and **Business Today**
(India, independent media/business press — opens directly, closes the
"business-press India" gap named 2026-12-13; ThePrint/Tribune India are
general-interest). Retries: Fars's bare domain (`farsnews.ir`, no
`english.` subdomain) — now 503, a different failure mode from last
cycle's DNS failure on the mirror subdomain, but still blocked either
way; `en.mfa.gov.ir` retried — still 503, third consecutive 503 on this
URL; Yonhap retried — still an outright fetch failure; CNBC-TV18
retried (bare domain this time, not a section URL) — still an outright
fetch failure; Business Standard retried with a different specific
article URL found via search — still HTTP 403; KUNA searched for again
for a real article URL — search surfaced only secondary outlets citing
KUNA, no actual kuna.net.kw article URL, so KUNA was not re-fetched this
cycle (guessing another ID would repeat the same non-clean test flagged
last cycle). One new post drafted: UKMTO's latest weekly transit count
(161 verified transits, ~80% below pre-war) alongside the IRGC's 5
December account of setting fire to tankers it says were smuggling, next
to UKMTO's own, separate account of four unidentified-projectile strikes
near Fujairah the same week.

**2026-12-15 update (fifth dispatch, 98th cycle):** two new sources
added, both found while chasing today's news rather than a cold search:
**Shafaq News** (Iraq, independent media — opens directly, dated
headlines; **first Iraq-specific voice of any kind in the registry**,
closing a gap that has stood since the registry began, since INA has
been blocked every cycle it was tested) and **Anadolu Agency** (Turkey,
official state-run wire service — opens directly; already cited
twice in prior posts via `anews.com.tr`/`aa.com.tr` without being
formally registered, and adds Turkey as a new registry country). Iran
state-media retry used a new strategy not tried before: RSS-feed
endpoints instead of homepages/article URLs/mirror domains, on the
theory a static feed might sit outside the same WAF as the HTML site.
Result: `en.mehrnews.com/rss` and `en.irna.ir/rss` both still 503 (same
signature as before, unchanged); `www.farsnews.ir/en/rss` also 503
(same signature as the bare-domain test two cycles ago); `tasnimnews.com`
(no `www.` tried the usual `.ir`/AMP domain this time, a different host
entirely) failed outright DNS resolution (`ENOTFOUND`) — a genuinely new
and different test (different domain, not a retry of the known-503
`.ir`/AMP paths), so this result doesn't cleanly extend or break the
existing 503 streak on Tasnim's established test, but it is one more
data point that the agency is not reachable by any approach tried so
far. **Monthly-retry rule applied this cycle** (see "Candidates" table
below for full reasoning): **Yonhap** and **Tasnim** both moved from
daily/standing-retry to monthly retry, per the CEO's 2026-12-15
direction adopting the carried-forward rule. One new post drafted: the
IRGC's escalating, unverified claims of tankers hitting naval mines near
Hormuz across 3, 4, 7, 8 and 11 December, next to CENTCOM's most recent
(28 October) rejection of a similar claim and UKMTO's competing
"unidentified projectile" explanation for a comparable late-November
cluster — no government or maritime-authority statement addressing the
specific December claims by name was found.

**2026-12-16 update (sixth dispatch, 99th cycle):** applied the round-robin
pointer adopted last cycle (see `newsroom-log.md`) for the first time,
polling a genuine rotating slice (Al Jazeera Arabic, Arab News, Global
Times, PortNews, Radio Farda) rather than only what the day's story
needed. One new source added: **Qatar News Agency (QNA)** — Qatar's
official state news agency, opens directly, closing the "no Qatari
official-statement voice" gap (Al Jazeera is state-funded but
editorially separate; The Peninsula is independent media). One tooling
near-miss caught and logged, not published: a fabricated vessel name
("Al Kharsaah") that two independent single-pass `WebFetch` calls both
produced but that a literal re-fetch and a `WebSearch` both failed to
corroborate — see the "Tooling caution" row in Candidates below. Two
posts drafted: a follow-up on the IRGC's 13 December five-tanker mine
claim and CENTCOM's explicit "FALSE" rejection and JMIC's "unconfirmed"
assessment (closing the specific gap named in the 2026-12-15 post); and
a new, distinct story on a drone striking the tanker *Pure Point* near
Iraq's Basra oil port on 15 December, confirmed by Iraq's Oil Ministry,
with no claim of responsibility.

**2026-12-17 update (seventh dispatch, 100th cycle):** ran the round-robin
slice due this cycle (IMO Media Centre, JMIC/MSCIO, MARAD, US Treasury,
CENTCOM, Al Jazeera English, SPA, WAM) regardless of the day's story — see
each row below for results; nothing new found except via Al Jazeera
English. **The "Al Kharsaah" name flagged as a fetch-tool fabrication on
2026-12-16 reappeared today, independently, in a different, confirmed-real
Al Jazeera article** (`aljazeera.com/news/2026/12/15/...`, whose URL was
itself independently extracted from, and matched exactly to, a headline on
the `where/iran` index page). Unlike yesterday's case, three separate
literal re-fetches of this actual article (standard and AMP versions, each
explicitly asked to quote verbatim and not infer) all consistently
returned the identical spelling "Al Kharsaah" in the body text — this is
treated as genuinely on the page, not a repeat fabrication, though no
second outlet or QNA's own listing corroborates the name, so it is
attributed to Al Jazeera alone in the post that uses it. One new post
drafted: Nakilat's reported Al Kharsaah incident (14 Dec, via Al Jazeera)
set plainly alongside a separately-worded, non-overlapping UKMTO advisory
(241-26, via Gulf News) of an unnamed tanker struck near Limah, Oman the
same day — the post states outright that no source reviewed confirms or
rules out these being the same vessel. **Iran state-media retry**: a
genuinely new strategy this cycle — WP-JSON REST API endpoints
(`/wp-json/wp/v2/posts`) on IRNA and Mehr's English subdomains, and an
`/en/service/rss` path on Fars's bare domain, none tried before (prior
strategies: homepage, English subdomain, mirror domain, bare domain, RSS
endpoint). All three returned the identical HTTP 503 seen on every other
path tried on these hosts. This is now the fifth distinct path-type
(homepage/article, subdomain, mirror, RSS, API) to 503 identically on
IRNA/Mehr and the fourth on Fars, which is now better read as evidence the
block sits at the network/WAF layer (blocking requests from this tool
regardless of path) rather than being about any specific endpoint —
recorded as a standing read, not a new finding, so future cycles don't
keep re-deriving it from scratch. **SPA/WAM**: searched for a specific
article permalink (the standing fix-idea for their JS-shell problem) on
both; no actual `spa.gov.sa` or `wam.ae` article URL surfaced in search
results for either — only third-party outlets citing them — so neither
was re-fetched this cycle (same non-clean-test situation KUNA has hit
repeatedly; still Partial/blocked, see their own rows). **New source
added: France 24 (English)** — France's state-funded international
broadcaster, opens directly, no login wall; closes a real gap (no
continental-European-country voice existed in the registry; Lloyd's
List/UK and Radio Farda/Czech-Republic-based were the closest). **New
sources tried and found not to work**: The Japan Times (HTTP 402 on both
its homepage and its Hormuz tag page — a hard paywall, not a JS shell),
Kyodo News English and NHK World English (both outright fetch failures,
tool-side, not a confirmed site block), European Commission press corner
(JS-shell, title only, no listings). Logged in Candidates below.

**Grades** describe how a source behaves, not whether we believe it: we never
decide what is true (GOVERNANCE.md → "Newsroom").

**Access-testing method, this cycle:** each candidate was fetched directly
(`WebFetch` on its homepage or a representative section/topic page) or, where
direct fetch failed twice, searched for (`WebSearch`) to confirm the source
exists and what it publishes. "Open" = article/headline content readable
without login, paywall or CAPTCHA. "Partial" = some content came back (e.g.
a JS-rendered shell with only a title, or a metered/paywalled outlet that
still shows headlines) — usable with caveats, noted per row. "Blocked" = HTTP
403/402/503, DNS failure in this session, or a login/SSO redirect wall; what
was tried is recorded so the next check doesn't repeat a dead end
pointlessly, though it is re-tried on the next polling cycle per the
four-week prune rule (GOVERNANCE.md → "The source registry"), not dropped on
one failure.

**X/Twitter, specifically:** a direct fetch of an x.com profile
(`x.com/UK_MTO`) returned **HTTP 402 Payment Required** — confirming the
owner's 2026-12-10 note that free, unauthenticated direct access to X isn't
available through this tool. The only route that works today is
`WebSearch`, which surfaces posts quoted or embedded in news coverage and
sometimes a direct "shared on X" reference. That is real but thin: it finds
a post only when some outlet has already quoted it, so X coverage here is
opportunistic, not a monitored timeline. Logged as its own access caveat
below, not silently hidden.

**2026-12-18 update (eighth dispatch, 101st cycle):** followed the day's
breaking story rather than a cold round-robin slice, since a major,
multi-outlet development (Reuters-sourced reports of at least eight
tankers hit in 24 hours, 17 Dec, and the tanker *Lilac* sinking off
Djibouti, 16 Dec) surfaced early in the cycle. Sources polled in
pursuit of it and logged in their own rows below: Al Jazeera English
(new liveblog and news-article items, 16-18 Dec), gCaptain (three
relevant items), Press TV (two IRGC-statement articles, with their
specific article URLs extracted directly from the homepage rather than
guessed), Iran International, Gulf News, Khaleej Times, The Peninsula
(Qatar), Dawn, US Treasury (re-polled, no Iran-sanctions item since 8
Dec), CENTCOM (re-polled, still HTTP 403). **New source added: The
National** (UAE, Abu Dhabi — International Media Investments, a
UAE-government-linked but editorially distinct publisher) — opens
directly without a paywall or login wall; see its own row below; closes
a gap between UAE's wholly independent voice (Gulf News, Khaleej Times)
and its state agency (WAM, still JS-shell-blocked). **Oman Observer
retried** (the fix proposed in the 2026-12-17 continuous-challenge
audit) and failed differently this time: not the DNS failure logged
2026-12-11, but a tool-side `ENOTFOUND` the fetch tool itself reported
as a host outside this session's allowed network domains — read as an
environment/session-level restriction, not a site-side block, so it is
not yet clear a retry next cycle would behave differently; flagged for
the CEO rather than concluded either way. **Two posts drafted**: (1) the
Reuters/gCaptain/Al-Jazeera "at least eight tankers in 24 hours" report
set next to the IRGC Navy's own framing (via Press TV) of four vessels
striking mines while "violating" its rules, declaring a "new phase" of
Hormuz management — a genuine framing contrast (Western wire language:
Iran "hit"/"attacked"; Iran's own state broadcaster: tankers "struck
mines" while breaking Iranian-declared rules) rather than a factual
dispute over the same numbers; (2) a dedicated piece on the *Lilac*
sinking off Djibouti, with India's Ministry of External Affairs
statement and navy search involvement, and a named, unresolved
discrepancy between Djibouti's port authority (four missing) and the
Djibouti presidency as cited by Reuters (seven missing). **Correction
logged**: a residual fabricated detail ("Glasgow, 2 Dec") in the
2026-12-17 signal-log entry, left over from the draft the CEO corrected
before publishing that day's post, was found and fixed in
`signal-log.md` this cycle — see its own dated correction note there.
**Iran-state-media standing block**: Tasnim, Yonhap, IRNA and Mehr are
all on monthly retry (not due again until mid-January 2027) and were not
retried this cycle; Fars remains on normal cadence but was not retried
today either, since cycle time went to the day's breaking story and the
new-source search instead — carried forward, not skipped indefinitely.

**2026-12-19 update (ninth dispatch, 102nd cycle):** resumed the round-robin
pointer (last cycle, the 101st, was story-driven by deliberate trade-off).
Polled the slice due since the 100th cycle: PortNews (no Hormuz item),
Maritime Executive (open, a specific article — found substantial new
material, see below), Saudi Aramco News & Media (open, no Hormuz item),
Xinhua English (open, no Hormuz item), Lloyd's List (still HTTP 403, holiday-
pause status unconfirmed since the site itself is inaccessible), S&P Global
Commodity Insights (still HTTP 403), Kpler's blog (open, listed 101 posts;
one new, relevant, not yet opened: "Mideast Gulf freight: A correction, not a
collapse," 14 Dec — flagged for Research), Sabq (English, still HTTP 403,
unchanged), Intellinews (now HTTP 403 rather than the JS/CAPTCHA interstitial
seen 2026-12-15 — a different failure signature on the same site, logged as
such, not glossed over). **Maritime Executive, opened at a specific article
URL for the first time (not just its headline list), surfaced several
genuinely new items**: "Iran Asserts to IMO That US Blockade Is Unlawful and
Endangers Safety" (17 Dec), "Photos: Tanker is Drifting off Djibouti as
Firefight Continues" (18 Dec, revising the *Lilac*'s previously reported
sinking), "Product Tanker Burns After Suspected Drone-Boat Attack in Strait
of Hormuz" (14 Dec, naming the vessel *Acers* via satellite analysts), and
"Iranian Attacks on Shipping Hit Record Levels" (17 Dec, a loosely-sourced
"14 ships in three days" claim). Also checked directly: IMO Media Centre
(found a lower, more recent seafarer-death figure, 25, than the 27
Maritime Executive attributes to the IMO — a discrepancy logged, not
resolved) and CENTCOM (still HTTP 403). Press TV's homepage (re-checked
while chasing the day's story) surfaced two more 18 Dec IRGC/PGSA statements
not previously in the registry. Al Jazeera English's `/where/iran/` index
surfaced a new Iran-compensation-demand story (18 Dec, bylined Heba Habib)
not used in a post today but logged as a lead.

**Two new sources added, both Yemen, both closing a standing gap (no Yemeni
voice of any kind existed in the registry before today) and both directly
relevant to the day's lead story (the Houthi movement is suspected, but has
not claimed, the *Lilac* attack):**
- **Al Masirah (English)** (`english.masirahtv.net`, redirected from
  `english.almasirah.net.ye`) — Yemen, the Houthi movement's own
  English-language broadcaster. Opens directly, no login wall; carries a
  live breaking-news ticker and dated headlines (mostly relative
  timestamps). De facto official/state-aligned media for Houthi-controlled
  areas — label as such every time it's cited, same care as Press TV's
  Iran-state label. First-use case: checked directly for any claim or
  mention of the *Lilac*/Djibouti/Red Sea attack; found none, logged as a
  stated gap in today's post.
- **Saba News Agency (Aden)** (`sabanew.net`) — Yemen's internationally
  recognised government's official state news agency (the rival Houthi-
  controlled Saba site is `saba.ye`, tried today and still HTTP 403, logged
  in Candidates). Opens directly; headlines mostly undated on the page
  itself except a few older items. Same first-use case as Al Masirah: no
  *Lilac*/Djibouti mention found.

**2026-12-20 update (10th dispatch, 103rd cycle):** polled the full stale
slice named at the end of the 102nd cycle's entry: UKMTO (direct retry,
still HTTP 403 — third confirmed block), Splash247 (homepage still open,
but a specific article URL — both guessed from the homepage headline and
found via search — returned HTTP 403 on direct fetch, a new, narrower
finding: the homepage isn't blocked but individual articles are),
Hellenic Shipping News (open, no Hormuz-specific headline at check time),
MarineLink (open on retry after one timeout, a working secondary UKMTO
route), Nikkei Asia (searched for a specific December article as
instructed; none found in several related queries, so even the meter
itself could not be tested this cycle), Korea Herald (open, still no
Hormuz item, third consecutive negative check), @UK_MTO on X (searched
again; no December post found, same dead end via a different search
approach), and Iranian officials' X posts (searched again; no December
post found, only pre-December items resurfaced). Also retried, per the
outstanding list: Fars News Agency (a fifth distinct URL pattern, still
HTTP 503 — fourth consecutive cycle with the identical signature) and
KUNA (a `site:kuna.net.kw` search for a real article URL; none surfaced,
third consecutive negative result on this exact approach — recommend the
next cycle try a genuinely different method, per the note left in KUNA's
own row). Kpler's flagged 14 Dec "Mideast Gulf freight" post was opened
directly: it gives a dated, attributed Hormuz crude-clearance figure (7.5
Mb/d, week to 12 Dec, roughly half the pre-war 13.5 Mb/d) and VLCC-freight
figures, now logged in the Active row and handed to Research via
`signal-log.md`.

**Carried-forward leads checked for new developments.** The Al Jazeera
compensation-demand lead (flagged 2026-12-19) was followed up directly:
Al Jazeera's own 18 December article (bylined Heba Habib) was opened and
read in full, confirming it is a renewal — via a fresh quote from Foreign
Ministry spokesperson Esmaeil Baghaei ("We will not let this matter go,
and they must pay compensation") — of a demand first made in April 2026,
not a new claim; no response from Bahrain, Saudi Arabia, Qatar, the UAE or
Jordan was found, either in that article or in this cycle's own search.
Used as the basis for today's third post. The *Acers* identification lead
(also flagged 2026-12-19) cleared the blog's own attribution bar this
cycle: Cyprus Mail was opened directly and independently names the vessel
with ownership/flag/insurer detail matching Maritime Executive's and
Greek City Times'/Greek Reporter's (the latter two read via search index
after both returned HTTP 403 on direct fetch) accounts, so the vessel's
identity itself is reported consistently across four outlets even though
Iran's mine claim remains unlinked to it by name in any of them. The "14
ships in three days" claim was checked again (via web search for any
corroborating count) and found no second source — still a single-sourced
lead, not used in a post.

**New source added:** Cyprus Mail (Cyprus, independent media) — see Active
sources row below; opened directly via a specific article URL found
through search, gave the most detailed single-outlet account of a named
vessel's ownership and insurance found in the registry to date.

**Also checked, prompted by today's lead stories rather than the
round-robin slice:** Al Jazeera's `/where/iran/` index (opened directly,
surfaced today's live blog and the ship-to-ship-transfers explainer, both
used in today's posts) and a fresh live blog for 20 December itself
(`iran-war-live-tehran-warns-us-of-greater-risks-if-fighting-resumes`),
which reports an unconfirmed, undated, no-detail IRGC claim of four
tankers hit by mines and a warning from Iran's top military commander, Ali
Abdollahi, of "greater risk" to US forces if the war resumes. This was
**not** written up as a post today — the live blog itself gives no time,
no location, no independent confirmation and no CENTCOM response, and a
search for Abdollahi's own wording found nothing dated to 20 December,
only earlier statements — logged here as a lead for the next cycle instead
of padding today's count with a thin item.

**2026-12-22 update (12th dispatch, 105th cycle):** polled the stale slice named at the end of the 104th cycle's entry: JMIC/MSCIO homepage (unchanged, still product names only, no dated content), MARAD (`maritime.dot.gov/msci/alerts`, still HTTP 403, unchanged), Global Times (open, re-confirmed thin — one Iran-dateline photo caption, no Hormuz/tanker/Gulf-oil item), France 24 (open, two Iran items, neither Hormuz/tanker-specific), The National (open — surfaced a new 21 Dec item, "One killed and two injured in projectile attack on Saudi Arabia's Jazan port," judged outside this blog's Hormuz-oil-flow beat and not followed up as its own story). SPA/WAM article-permalink retry: not attempted again this cycle (no new idea beyond the repeatedly-failed search-for-a-permalink approach; carried forward rather than repeating a known-null test). The outstanding Fox News video/transcript-section check and the gCaptain war-insurance piece were not reached this cycle either, superseded by the day's breaking material below — both carried forward again.

**What's new since 21 December, found via Press TV, gCaptain, Al Jazeera and the IMO's own press-briefing page rather than the stale-row slice.** gCaptain's homepage surfaced three fresh items: "Three More Ships Attacked as Gulf Shipping Security Crisis Deepens" (21 Dec) — a tanker and bulk carrier struck by unidentified projectiles in the Strait on 20 Dec, plus a third incident off Sohar, Oman, all per UKMTO, alongside JMIC's 20 Dec advisory raising its confirmed-Hormuz-strike tally to 14 since 1 December; "IMO Chief Demands Action After 15 Ships Attacked in a Single Week" (21 Dec), corroborated this cycle by opening the IMO's own press-briefing page directly (found via its literal href on the briefings index, not guessed) — Secretary-General Arsenio Dominguez's "words alone will not protect a single seafarer" quote and the global 15-ships/8-seafarers figure both verified verbatim against the primary source; and "All 23 Crew Rescued From Burning Tanker in Indian Ocean" (the tanker *Raon Teresa*, east of Sri Lanka), read and judged not Hormuz-connected (no attack claim, no Gulf linkage stated) and not used. Al Jazeera's `/where/iran/` index, re-fetched with an explicit literal-quote prompt after a first pass returned a headline combination that warranted the extra verification step given this registry's past fabrication near-misses, confirmed (via a real, literal href) a 22 Dec live blog on an IRGC Patriot-system strike claim against Kuwait's Ali Al Salem Air Base and a same-window Iraq drone strike that killed four people, three of them Iranian nationals — corroborated independently by Roya News (Jordan), which separately carries an Iranian consulate statement on the Iraq deaths. Press TV's homepage (literal hrefs extracted directly, not guessed) carried three further 21 Dec items: an Iranian army mine-strike/drone-downing claim east of the strait, the Kuwait Patriot-strike claim in Iran's own words, and a UAE/Security-Council threat — full detail and reasoning for why none of the Kuwait/Iraq material became a dedicated post (judged outside the Hormuz-oil-flow beat) is in `signal-log.md`'s 2026-12-22 entry.

**New source added: DNV** (`dnv.com/news`) — Norway, classification society/technical standards body (industry participant, a new kind not previously represented: ship classification and certification rather than media, data vendor or maritime authority). Opens directly, no login wall; checked specifically for Hormuz/Iran/war-risk content and found none at check time (its December items are IMO-committee, fuel-compliance and vessel-certification stories) — a stated gap, not evidence either way, but it gives the registry a working route to class-society reporting on IMO security-rule changes (e.g. MSC 112's counter-drone/ISPS discussion) that no existing source covers from that angle.

**Also checked and not added:** Roya News was already in the registry (added 21 Dec) and supplied genuinely new corroborating detail today rather than being a new-source find.

**2026-12-21 update (11th dispatch, 104th cycle):** polled the stale slice named at the end of the 103rd cycle's entry: Lloyd's List (homepage, still HTTP 403, unchanged), S&P Global Commodity Insights (still HTTP 403, unchanged), Sabq English (bare homepage, now HTTP 403 — a third failure signature after the 2026-12-15 JS/CAPTCHA interstitial and 2026-12-19's 403 on a different URL; unchanged from the most recent test), Intellinews (`/iran` tag page, still HTTP 403, unchanged), and the wire-service/tool-side-failure group — Reuters, AP, BBC, Kyodo, NHK World — all five still an outright fetch failure, tool-side, unchanged. KUNA: tried a plain `site:kuna.net.kw` search (no keyword qualifier, a genuinely different query shape from the three prior `Hormuz/Iran/tanker`-qualified attempts); it still did not restrict results to the domain and surfaced only third-party/reference pages, no real KUNA article URL — fourth consecutive negative result, now across two distinct query shapes. Fars News: searched for a mirror-domain pattern (the approach that worked for Press TV) rather than retrying a known URL directly; no working Fars mirror surfaced, only third-party outlets' coverage of Fars's own reporting — still no new access route found.

**New source added:** Roya News (English) — see Active sources row below; Jordan's first voice of any kind in the registry, found while specifically checking for a Jordanian outlet after noticing Jordan is one of the five Arab states named in Iran's compensation demand (a story this blog has covered twice) with no Jordanian source to check it against. Petra, Jordan's official state news agency, was tried and found blocked (HTTP 403) — logged in Candidates.

**Also checked, prompted by today's lead stories rather than the round-robin slice:** Al Jazeera's `/where/iran/` index (new 21 Dec item found: Araghchi sanctions remarks, with a subtext report of two more Hormuz mine-strike claims, consistent with Press TV's own 20-21 Dec items); Press TV's homepage (four new items found and used today: the 19 and 20 Dec mine claims, and the 21 Dec Iran/US-carrier-deployment item not used); gCaptain (surfaced the new Basra SHT2/Ophelia1 drone story and a Bloomberg-sourced Hormuz war-insurance-cost piece, the latter not used in a post today but logged below); Shafaq News (surfaced the Rubio interview item and corroborated the Basra drone story independently). The gCaptain insurance piece — war-risk premiums near 7% of a ship's value (up from ~5%), citing McGill and Partners' and Marsh's own brokers by name — was read in full and found solid but was not made into a dedicated post today for lack of cycle time among three other stories; flagged as a strong candidate for the next cycle if nothing fresher displaces it.

## Active sources

| Name | URL | Country | Language | Kind | Perspective / affiliation | Access | Polling | Last checked | Last useful item | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| International Maritime Organization (IMO) — Media Centre | https://www.imo.org/en/MediaCentre/PressBriefings/Pages/Default.aspx | International (UN specialized agency, HQ London) | English | Maritime authority / official | UN body; publishes press briefings and Secretary-General statements | Open — fetched directly, full briefing list readable, no login | Daily | 2026-12-22 | Re-checked directly 2026-12-22 (prompted by gCaptain's citation of Dominguez's remarks): newest briefing is "IMO addresses threats to shipping and sets next steps for autonomous shipping rules" (21 Dec, MSC 112), opened at its own literal-href URL — confirmed verbatim Dominguez quote ("words alone will not protect a single seafarer") and the global 15-ships/8-seafarers-killed-or-missing figure for the meeting week; MSC 112 separately condemned Russian Federation attacks on Black Sea/Sea of Azov shipping by name. Figure is global, not broken down by region. | Primary official voice; this cycle's check is a good example of the "extract the literal href from the index, don't guess the article URL" pattern working cleanly for this source. A secondary outlet's cited IMO figure should still be checked against this page directly before being treated as IMO's own statement. |
| UK Maritime Trade Operations (UKMTO) | https://ukmto.org/ (also https://www.ukmto.org/) | UK (Royal Navy-linked operations centre, Dubai office) | English | Maritime authority | The standing authority for Gulf/Indian Ocean shipping advisories and threat-level calls | **Still blocked** — `ukmto.org` direct retry 2026-12-20 again returned HTTP 403 (same signature, third confirmed attempt since 2026-12-11) | Daily (via secondary route below) | 2026-12-20 | n/a direct; via Al Jazeera's 19 Dec report (see signal-log), UKMTO verified 174 Hormuz transits in the 7 days to 16 Dec, ~80% below pre-war | The single most load-bearing maritime source for this blog and still can't be fetched directly after three tries. Work through JMIC/MSCIO-hosted PDFs (below) and news outlets that quote UKMTO advisories verbatim (Dawn, Gulf News, gCaptain, Al Jazeera all do this routinely) — attribute to "UKMTO, cited by [outlet]" when read that way, not as if read on ukmto.org. |
| JMIC (Joint Maritime Information Center) / EU Mercury-MSCIO | https://mscio.eu/ | EU (European External Action Service; coordinates with EUNAVFOR and UKMTO) | English | Maritime authority | EU maritime-security coordination body; co-publishes JMIC Advisory Notes with UKMTO | Partial — homepage open, product list visible; individual Advisory Note PDFs are reachable at found URLs (e.g. `mscio.eu/media/documents/...pdf`) via search, not by browsing; a "Private Portal"/Mercury is restricted to military/law-enforcement | Weekly | 2026-12-22 | Re-polled (round-robin slice, 2026-12-22): homepage unchanged — still no dated document content on the page itself, product/section names only. JMIC's 20 Dec advisory and its 14-vessels-since-1-Dec tally reached this blog via gCaptain's citation, not by browsing this homepage directly (see today's post). | Best available secondary route into UKMTO/JMIC content given UKMTO's own site is blocked, but only via search-found PDF URLs, not by browsing the homepage. PDFs are primary documents once found — cite them directly, don't re-host. |
| US Maritime Administration (MARAD) | https://www.maritime.dot.gov/msci/alerts | US | English | Maritime authority / official | US DOT agency; issues Maritime Security Communications with Industry (MSCI) advisories | Blocked — HTTP 403 on direct fetch | Weekly retry | 2026-12-22 | n/a | Re-polled (round-robin slice, 2026-12-22): still HTTP 403 on the MSCI alerts subpage, unchanged since 2026-12-11. |
| US Department of the Treasury — Press Releases | https://home.treasury.gov/news/press-releases | US | English | Official / government statement | US government; sanctions-enforcement actions on Iranian oil trade | Open — fetched directly, full list of Dec 2026 releases readable | Daily | 2026-12-18 | Re-polled: 10 releases listed, 9-16 Dec 2026 — none about Iran oil sanctions or shipping networks (closest: Bahamian drug-trafficking sanctions, human-trafficking network, cartel-leader network, all unrelated). No new Iran-sanctions release since the 8 Dec item already logged, and the list itself hasn't moved since 2026-12-17's check (same 10 releases). | Primary source for sanctions announcements; still headline-list level in this fetch — open an individual release page before citing its substantive claims. |
| US Central Command (CENTCOM) | https://www.centcom.mil/MEDIA/PRESS-RELEASES/ | US | English | Official / government statement (military) | US military; statements on naval escorts, transits, strikes | Blocked — HTTP 403 | Weekly retry | 2026-12-19 | n/a direct; via search/secondary (gCaptain, Shafaq News), CENTCOM's "This is FALSE" rejection of a mine claim (13 Dec, via Shafaq); a 300+-diverted/15+-disabled count attributed to CENTCOM via a photo caption in a Maritime Executive article (17 Dec), not independently verified | Re-polled 2026-12-19 (prompted by needing to verify the 300+/15+ figure directly): still HTTP 403, unchanged. Could not confirm CENTCOM's own figure directly; today's post states this plainly rather than treating the secondary citation as confirmed. |
| Al Jazeera English | https://www.aljazeera.com/ (also `/where/iran/`) | Qatar | English | State-funded media (editorially separate, Qatar government-funded) | Pan-Arab international broadcaster | Open — fetched directly, headlines readable, no login wall; individual article URLs (extracted as literal hrefs from the index page) also open directly | Daily | 2026-12-22 | "Two more ships attacked in Hormuz as Iran remains defiant" (21 Dec, used in today's post — UKMTO tanker/bulk-carrier strikes, CENTCOM's 174-redirected/7-disabled blockade figures, Araghchi/Akraminia/Abdollahi statements); "Iran attacks Kuwait air base; 3 Iranians among 4 killed in Iraq strike" (22 Dec liveblog — IRGC Patriot-strike claim on Kuwait, a separate Iraq drone strike, corroborated by Roya News; judged outside this blog's Hormuz-oil-flow beat, not written up, logged to signal-log instead). | Re-polled 2026-12-22. A first-pass fetch of this index returned a headline combination unusual enough (given this registry's past fabrication near-misses) to warrant a second, explicit literal-quote re-fetch before relying on it — the re-fetch confirmed the headlines and hrefs were genuinely on the page, not invented. Worth continuing this extra-verification step whenever a single fetch surfaces a surprising headline. |
| Al Jazeera Arabic | https://www.aljazeera.net/ | Qatar | Arabic | State-funded media | Same ownership as above, Arabic edition | Open — fetched directly, full Arabic homepage readable | Daily | 2026-12-16 | Live-coverage headline (our translation): "Iran orders its forces to break the blockade; Trump again hints at striking [location]" (16 Dec 2026); video on rising maritime incidents in the Strait of Hormuz (15 Dec 2026) | Use for Arabic-language framing and short quoted statements; mark any translated quote "(our translation)" per the editorial rule. Re-polled 2026-12-16 (round-robin slice), consistent with its 2026-12-11 access. |
| Arab News | https://www.arabnews.com/ | Saudi Arabia | English | Independent/private media (Saudi Research & Media Group, close to the Saudi state) | Saudi-aligned English-language daily | Open — fetched directly, headlines and short excerpts readable | Daily | 2026-12-16 | "Drone hits tanker near Iraq's Basra oil port, officials say" (Reuters via Arab News, 15 Dec 2026, 20:23 UTC — read directly at its own article URL, not just the index); "Iran taking concrete steps to break US blockade, top security official Rezaei says" (Reuters, 15 Dec 2026) | Re-polled 2026-12-16 (round-robin slice); supplied today's Basra drone-strike post. Useful route to Reuters wire copy given Reuters' own site is an outright fetch failure (see Candidates table). |
| Saudi Press Agency (SPA) | https://www.spa.gov.sa/en | Saudi Arabia | English/Arabic | Official state media | Saudi Arabia's official state news agency | Partial — page fetched but is a JS-rendered shell; only the title ("The official Saudi Press Agency") came back in this tool, no article text | Weekly (retry fetching individual article URLs, not the homepage) | 2026-12-17 | n/a this check | 2026-12-17 retry: searched for a `spa.gov.sa` article permalink (the standing fix-idea) — search returned only third-party outlets citing SPA, no actual SPA article URL, so the homepage was not re-fetched (would just repeat the known JS-shell result). Needs a real permalink found via search before the fix-idea can be tested. |
| Emirates News Agency (WAM) | https://wam.ae/en | UAE | English/Arabic | Official state media | UAE's official state news agency | Partial — page fetched but returned only the Arabic title despite the `/en` path; likely JS-rendered or redirecting silently | Weekly (same fix as SPA — try article permalinks) | 2026-12-17 | n/a this check | 2026-12-17 retry: same permalink search as SPA, same result — only third-party outlets (e.g. Al Jazeera, aawsat) citing WAM surfaced, no `wam.ae` article URL itself, so not re-fetched. Same open fix-idea as SPA. |
| Gulf News | https://gulfnews.com/ | UAE | English | Independent media | Dubai-based English daily, UAE's largest circulation English paper | Open — fetched directly, headlines readable | Daily | 2026-12-17 | "'Unknown projectile' strikes tanker near Oman as Hormuz tensions persist" (updated 14 Dec 2026, read directly at its own article URL, UKMTO advisory 241-26, 11nm NE of Limah, Oman, 0005 UTC) — used in today's post | Continues to be a reliable direct route to UKMTO advisory text. Used directly in the 2026-12-16 CENTCOM/mine-claims post and today's Nakilat/UKMTO post. |
| Khaleej Times | https://www.khaleejtimes.com/ | UAE | English | Independent media | UAE English daily (Galadari Printing and Publishing) | Open — fetched directly, headlines readable | Daily | 2026-12-18 | "Iran army says shot down US drone off Qeshm Island" (17 Dec 2026, live-blog headline); "Attack on Saudi power plant causes disruption to some customers; no casualties" (17 Dec 2026) — neither opened past the headline, not used today | Re-polled 2026-12-18; no tanker/blockade-specific headline on the homepage itself at check time, only live-blog entries not opened. |
| The Peninsula (Qatar) | https://thepeninsulaqatar.com/ | Qatar | English | Independent/private media | Qatari English-language daily | Open — fetched directly, headlines with dates readable | Daily | 2026-12-18 | "Oil prices rise, Brent crude hits $87.99 a barrel" (17 Dec 2026); no Nakilat/Al Kharsaah/Hormuz-attack item at check time, despite checking specifically for it | Re-polled 2026-12-18; its silence on the Al Kharsaah/Lilac/eight-tanker stories (all covered elsewhere) is itself worth noting, not treated as evidence either way. |
| gCaptain | https://gcaptain.com/ | US | English | Industry / trade press (maritime) | Maritime and offshore operational news | Open — fetched directly, headlines and summaries readable; subscription prompts present but don't block headline reading | Daily | 2026-12-22 | "Three More Ships Attacked as Gulf Shipping Security Crisis Deepens" (21 Dec, used in today's post — UKMTO/JMIC detail, 14-since-1-Dec tally); "IMO Chief Demands Action After 15 Ships Attacked in a Single Week" (21 Dec, used in today's post, cross-checked against the IMO's own briefing page directly); "All 23 Crew Rescued From Burning Tanker in Indian Ocean" (21 Dec, read, judged not Hormuz-connected, not used) | Re-polled 2026-12-22, all article URLs opened cleanly. Remains the single most productive daily source for fresh operational detail; the IMO story is a good example of using gCaptain as a lead and then verifying the quote against the primary body directly before publishing. |
| Splash247 | https://splash247.com/ | Singapore (Asia Shipping Media) | English | Industry / trade press (maritime) | Shipping/offshore industry news | **Partial** — homepage still opens directly with dated headlines (confirmed again 2026-12-20); a specific article URL guessed from a homepage headline ("Eight tankers hit as Iran escalates Hormuz campaign") returned HTTP 403, and the matching real article found via search ("Iran claims seven vessels hit in new wave of Hormuz attacks") also returned 403 on direct fetch — **individual Splash247 articles are blocked even though the homepage isn't**, a new, narrower finding this cycle | Daily | 2026-12-20 | Homepage headline "Eight tankers hit as Iran escalates Hormuz campaign" (18 Dec 2026) and "Splash Wrap: A dangerous end to a tumultuous year" (18 Dec), both headline-only | Treat as headline-level access only, like Nikkei Asia — cite the headline/date but verify article content via a different outlet before using Splash247-specific claims in a post. |
| Hellenic Shipping News | https://www.hellenicshippingnews.com/ | Greece | English | Industry / trade press (aggregator) | Aggregates wire and third-party shipping news | Open — fetched directly, headlines readable (confirmed again 2026-12-20) | Weekly | 2026-12-20 | 19 Dec 2026 page: "Goldman Sachs predicts oil shipping costs will remain high amid U.S.-Iran war"; "Beyond the Pipeline: Fujairah's Observed Crude Loadings Reach 4-5 Times Pipeline Capacity"; no headline naming the Strait of Hormuz itself at check time | **Caution unchanged**: it re-publishes other outlets' wire content. When citing, attribute to the original source if named, not to Hellenic Shipping News itself, to avoid the no-copy rule biting on a syndication layer. |
| MarineLink | https://www.marinelink.com/ | US | English | Industry / trade press (maritime) | Maritime Activity Reports Inc. | Open — fetched directly, dated headlines readable (confirmed again 2026-12-20, after one timed-out attempt that succeeded on retry) | Daily | 2026-12-20 | "LNG Tanker Hit in Hormuz as Iran Reports Two Tanker Mine Strikes" (15 Dec 2026, cites UKMTO directly on the 14 Dec LNG-tanker strike); "Two Oil Tankers Struck Near Basra Port, Third Targeted" (16 Dec); "Four intruders board a bulk carrier off Yemen, UKMTO says" (16 Dec) | Decent sanctions/shipping crossover coverage; also a working secondary route to UKMTO advisory text, same as Gulf News. |
| PortNews | https://en.portnews.ru/ | Russia | English | Industry / trade press (maritime) | IAA PortNews, Russian maritime trade outlet, English edition | Open — fetched directly, headlines readable | Weekly | 2026-12-19 | Re-polled (round-robin slice, 2026-12-19): all 15 visible headlines dated 18 Dec, general shipping/port-industry news (ship sales, port expansions, container volumes); no Strait of Hormuz, tanker-attack or Middle East-conflict item at check time. The 15 Dec "30 supertankers out of service" lead flagged last cycle was not followed up this cycle (no longer on the front page) — still unconfirmed, not used. | Thin on this beat most cycles; keep on weekly cadence. |
| Kpler (company blog) | https://www.kpler.com/blog | France/Luxembourg | English | Industry / market participant (commodity & vessel-tracking analytics) | Commercial data vendor; publishes free analysis pieces, sells the underlying terminal data | Open — fetched a specific post directly; full article text readable, only the live terminal/weekly-transit dataset itself is paywalled | Weekly | 2026-12-19 | "Strait of Hormuz crossings drop 70% as tanker traffic shifts almost entirely to the Iranian route" (23 Jul 2026, bylined Reid I'Anson): daily transits ~45→~13 after conflict resumed, ~90% of crossings on the Iranian route by late July. **2026-12-19 (round-robin slice)**: blog index re-polled, listing 101 post titles/dates; one new, not-yet-opened, potentially relevant post flagged: "Mideast Gulf freight: A correction, not a collapse" (14 Dec 2026) — titles only confirmed, body not read this cycle. **2026-12-20: that post opened directly** — full text readable (bylined Matt Wright and Panagiotis Krontiras): MEG-China VLCC freight fell to $22.31/bbl, down $6.50/bbl in the week, lowest since 9 Sep; Hormuz crude clearance averaged 7.5 Mb/d in the week to 12 Dec, roughly half the pre-war 13.5 Mb/d; the VLCC shuttle fleet grew from ~30 vessels in June to 100+; Ras Tanura loadings fell to 1.8-2.5 Mb/d from 4+ Mb/d. Not yet used in a post this cycle; flagged for Research as a dated quantitative figure distinct from UKMTO's transit counts. | Cite Kpler's own stated figures and methodology, never re-host or repackage the underlying dataset (tier-2 cite-don't-copy rule). Useful as a named quantitative voice distinct from UKMTO/JMIC, now with a directly-read, dated Hormuz-clearance figure (7.5 Mb/d, week to 12 Dec). |
| Maritime Executive | https://www.maritime-executive.com/ | US | English | Industry / trade press (maritime) | Maritime news magazine | Open — fetched directly, category/headline list readable, no login wall found; **2026-12-19: specific article URLs opened directly for the first time, also open, no paywall** | Daily | 2026-12-19 | "Iran Asserts to IMO That US Blockade Is Unlawful and Endangers Safety" (17 Dec, 15:43 GMT, read directly); "Photos: Tanker is Drifting off Djibouti as Firefight Continues" (18 Dec, 18:09, read directly, revises the *Lilac*'s earlier-reported sinking); "Product Tanker Burns After Suspected Drone-Boat Attack in Strait of Hormuz" (14 Dec, 21:10, read directly, names the tanker *Acers* via satellite/OSINT analysts); "Iranian Attacks on Shipping Hit Record Levels" (17 Dec, 23:29, read directly, a loosely-attributed "14 ships in three days" claim) | **Now a genuinely useful direct source, not just headline-level** — opening specific article URLs (not just the index) worked cleanly, unlike the 2026-12-11 check. Good source for named-vessel identification via OSINT/satellite analysts distinct from UKMTO's practice of withholding names; attribute reliability-graded claims carefully, several of its figures are single-sourced to unnamed consultancies or social-media accounts. |
| Saudi Aramco — News & Media | https://www.aramco.com/en/news-media | Saudi Arabia | English (+ Arabic, Chinese, Japanese, Korean, Polish editions linked) | Official / industry (state oil company statements) | Saudi Arabia's national oil company | Open — fetched directly, release list readable | Weekly | 2026-12-19 | Re-polled (round-robin slice): release list unchanged from Nov/Oct items (S-OIL Shaheen Project, 3Q26 results, HUMAIN transaction, France partnership); no new release and no Hormuz/shipping-disruption mention. | Still headline-list level; open an actual release before citing a figure, per the standing note. |
| Global Times | https://www.globaltimes.cn/ | China | English | State-affiliated media | Chinese state-affiliated English-language paper | Open — fetched directly, headlines/summaries readable, no login wall | Weekly | 2026-12-22 | No Hormuz/Gulf-oil/tanker item at check time (20-22 Dec 2026 homepage); only Iran-related item was a Yalda Night photo caption dated Tehran, 20 Dec | Re-polled 2026-12-22 (round-robin slice); still the thinnest Hormuz-relevant coverage of any registry source despite China's buyer exposure — four consecutive checks (11, 16, 22 Dec) with nothing Hormuz-specific. |
| Xinhua (English) | https://english.news.cn/ | China | English | State media | China's official state news agency | Open/partial — page loaded with a legacy-browser compatibility notice (in Chinese) but content was readable | Weekly | 2026-12-19 | Re-polled (round-robin slice): homepage dominated by Xi/G20 coverage and domestic China items; no Hormuz, Iran, Gulf-oil or tanker-attack item at check time. | Continues to be the thinnest Hormuz-relevant coverage of any registry source — same standing note as Global Times. |
| Nikkei Asia | https://asia.nikkei.com/ | Japan | English | Independent media (business/finance) | Japanese business publisher, Asia-wide coverage | **Still partial** — 2026-12-20 retry via WebSearch for a specific December Hormuz/Iran article (not just the homepage, per the standing instruction) found no Nikkei Asia article at all in results from that or several related queries; the meter itself was not tested this cycle because no specific article URL could be found to test it against | Weekly | 2026-12-20 | No Nikkei Asia item found on Hormuz/Iran/Japan-energy-imports at any point in December 2026 so far, despite repeated search attempts | Fourth consecutive cycle without a usable Nikkei Asia item. Treat as headline-level-only (unconfirmed even at that level this cycle) until a specific article URL actually surfaces; consider deprioritizing in favor of Kyodo/NHK retries or Japan-focused wire coverage via other outlets if this continues two more cycles. |
| The Korea Herald | https://www.koreaherald.com/ | South Korea | English | Independent media | Seoul-based English daily (Herald Corporation) | Open — fetched directly, section/headline list readable (confirmed again 2026-12-20) | Weekly | 2026-12-20 | No Gulf/Hormuz/oil item at check time (Lee-Trump reset, US troop/tariff stories, Daejeon hotel fire led the page) | Korea's own buyer-side coverage stays thin — three consecutive checks (11, 13, 20 Dec) with no Hormuz-specific item. The Korea Times' import-dependency figures remain the better Korean-voice source for now. |
| Iran International | https://www.iranintl.com/en | UK (London-headquartered; widely reported as funded via Saudi-linked investors) | English (+ Arabic, Persian editions) | Independent media, explicitly **not** Iranian state media — widely described as opposition-aligned/anti-government in its editorial stance | Open — fetched directly, full headline list with sourcing readable | Daily | 2026-12-18 | "US-sanctioned Iran-linked oil tanker exits Strait of Hormuz" (Bloomberg-sourced, ~17 Dec); "Iran widens attacks on shipping as regional oil exports prove resilient" (~17 Dec); "Iran's economy shrinks 10.8% in six months amid war" (~18 Dec, attributed mainly to falling oil production/exports) — none opened past the headline/summary level this check, not used as direct citations today | Re-polled 2026-12-18 (dates inferred from URL codes, page shows no visible dates — a standing access quirk of this site). Important counterweight to Iranian state media. Label its affiliation plainly every time it's cited, exactly as state media is labelled. |
| Press TV | https://www.presstv.co.uk/ | Iran (state broadcaster, English edition; note: `.co.uk` domain, not `.ir`) | English | State media (official broadcaster) | Iran's state English-language broadcaster, IRGC/government-aligned framing | **Open — fetched directly 2026-12-12**, homepage and at least one full article (`/Detail/...`) readable, dated headlines | Daily | 2026-12-22 | **2026-12-22**: literal hrefs extracted from the homepage surfaced "Iran Army says oil tanker hits mine east of Hormuz, downs another US MQ-1 drone" and "IRGC says missile strikes target Patriot system at US airbase in Kuwait" (both 21 Dec, 20:53 and 23:36 GMT) — read directly; note the drone is called both "MQ-1" and "MQM-170" within the same article without reconciling the two designations, and the Kuwait strike is framed by Iran as retaliation for an unconfirmed alleged US strike near Jask. Neither was independently confirmed; logged to signal-log, not written up as a dedicated post (Kuwait/Iraq land-strike material judged outside this blog's Hormuz-oil-flow beat). | Continues to be the clearest route to the IRGC/Iran Army's own framing of incidents, including ones outside pure shipping (land/airbase strikes) that this blog generally does not turn into dedicated posts given its narrower beat — but logs to signal-log regardless so the material isn't lost. Attribute as "Press TV, Iran's state broadcaster, reported..." every time. |
| Radio Farda | https://www.radiofarda.com/ | Czech Republic (RFE/RL, funded by the US Congress) | Persian | Independent media (US-government-funded international broadcaster, not Iranian state media) | Persian-language sister service of RFE/RL | Open — fetched directly, full Persian-language homepage readable | Daily | 2026-12-16 | Headlines (our translation, 16 Dec 2026 page, dated "Wednesday, 25 Azar 1405"): an LNG tanker struck by an unidentified projectile in the Strait of Hormuz; Bessent on Gulf oil-output recovery; Saudi Arabia's output cut; analysis of Iran's threat to "break" the US naval blockade; analysis of why Iran attacked a US base in Kuwait | Re-polled 2026-12-16 (round-robin slice). Mark every quote "(our translation)". The Kuwait-base item is a lead worth a fresh search next cycle (no corroborating December-dated report found today; most hits were from the 18 Nov cluster). |
| Dawn | https://www.dawn.com/ | Pakistan | English | Independent media | Pakistan's leading English-language daily | Open — fetched directly (large page, read in two parts) | Weekly | 2026-12-18 | Live-blog headline, updated 18 Dec 2026 00:09: "Baqaei urges US military officials to refuse to participate in 'unjust war of choice'"; summary line reports an Iranian drone shootdown near the Strait of Hormuz and a Saudi-led interception of two Houthi drones aimed at Riyadh — not opened past the summary, not used today | Re-polled 2026-12-18 (off its normal weekly slot, checked while chasing the day's story); page content is long and was truncated in this fetch — a second call with an offset would be needed to read the rest. |
| @UK_MTO (X/Twitter) | https://x.com/UK_MTO | UK | English | Social (official body account) | UKMTO's own account | Blocked direct (retried 2026-12-20 with a `site:x.com UK_MTO` search; the search tool did not honor the `site:` operator and returned no x.com posts for December at all — same 402-equivalent dead end as before, now confirmed via a different access attempt, not just a repeat) | Daily via WebSearch, not direct | 2026-12-20 | No December 2026 UK_MTO post found by any method this cycle; the May 2026 Blockade Reminder post (via Dawn) remains the only one ever surfaced | Same body as the UKMTO row above; logged separately because the access mechanism (search-engine indexing, not a monitorable timeline) is genuinely different and worth tracking as its own limitation. Four cycles running with zero usable December content via this route — UKMTO content keeps arriving only via outlets quoting its advisories directly (Gulf News, MarineLink, Al Jazeera), not via its X account. |
| Iranian officials' X posts (e.g. Ali Larijani) | https://x.com/ (various official handles; no single URL — reached only via search) | Iran | Persian/English/multilingual (officials often post the same statement in several languages) | Social (government officials, not private individuals) | Senior Iranian officials posting in an official capacity | Blocked direct (same x.com access issue as above); reachable only via WebSearch turning up quotes in secondary reporting | As-needed via WebSearch | 2026-12-20 | Retried this cycle: search turned up only pre-December items (Gharibabadi's August "Iranian... will remain Iranian" post, Araqchi's August warning); no December 2026 official X post found. The IRGC navy's and Baghaei's December statements used in today's posts were reported by Al Jazeera as briefing/spokesperson remarks, not as X posts specifically, so they are logged under Press TV/Al Jazeera rather than this row. | Only cite when a secondary outlet gives both a verifiable date and a direct quote/translation of the post itself; this is a lead-quality route, not a monitored feed. Officials only, per the "don't amplify private individuals" rule — never a private account. |
| ThePrint | https://theprint.in/ | India | English | Independent media | Indian digital news outlet; carries wire (Bloomberg/ANI) and original reporting | **Open — fetched directly 2026-12-12**, full article text readable, no login wall | Daily | 2026-12-12 | "Talks with Iran among potential options as India looks to secure Hormuz passage for 9 ships" (Bloomberg wire via ThePrint, 9 Jul 2026): Indian MEA statement, Oil Minister Hardeep Singh Puri quote, seafarer casualty figures | **First working Indian source (closes the gap flagged 2026-12-11).** Carries both original India-angle reporting and wire copy; attribute to the original wire service when ThePrint is just a syndication layer, per the Hellenic Shipping News caution above. |
| The Tribune (India) | https://www.tribuneindia.com/ | India | English | Independent media | Chandigarh-based English daily; also runs ANI syndicated copy | **Open — fetched directly 2026-12-12**, full article readable | Daily | 2026-12-12 | "Focus shifts to Strait of Hormuz: India rushes to evacuate 13 flagged ships amid escalating Gulf crisis" (ANI wire via Tribune, 29 May 2026): named quotes from Ministry of Shipping and MEA officials | Second working Indian source. Marks ANI-syndicated content as such; attribute to ANI when the Tribune is only republishing. |
| Oman News Agency (ONA) | https://omannews.gov.om/index.ona?GetLang=en | Oman | English | Official state news agency | Oman's official state news agency | **Open — fetched directly 2026-12-12** via the exact English-link path found last cycle (`index.ona?GetLang=en`); the earlier `/en` path still 404s | Weekly | 2026-12-12 | Domestic Omani headlines (Sultan's Armed Forces Day, local events, 10-11 Dec 2026); no Gulf/Hormuz item at check time | Closes part of the Oman/Iraq/Bahrain gap flagged 2026-12-11 — Oman now has a working official source. Iraq (INA) and Bahrain (BNA) remain blocked (see Candidates table). |
| Associated Press of Pakistan (APP) | https://www.app.com.pk/ | Pakistan | English (+ Urdu, Pashto, Sindhi, Balochi, Saraiki, Arabic, Chinese editions) | Official state news agency | Pakistan's official state news agency | **Open — fetched directly 2026-12-12**, headline list with times readable | Weekly | 2026-12-12 | Domestic Pakistani headlines (president's messages, polio campaign, 11 Dec 2026); no Gulf/Hormuz/Iran item at check time | New source this cycle — adds an official/state-media kind for Pakistan alongside Dawn (independent media), and a government voice from a country with seafarers routinely transiting Hormuz. |
| The Korea Times | https://www.koreatimes.co.kr/ | South Korea | English | Independent media | Seoul English daily (Korea Times Corporation) | **Open — fetched directly 2026-12-13**, full article text readable, no login wall | Weekly | 2026-12-13 | "Middle East conflict raises alarm on Korea's oil dependence" (3 Mar 2026, bylined Lee Gyu-lee): named figures on Korea's crude-import mix (Saudi 33.6%, UAE 11.4%, Iraq 10.4%, Kuwait 8.5%) and strategic reserve days | Second working Korean voice alongside Korea Herald; useful for Korea-specific import-dependency figures the Gulf- and Iran-focused sources don't carry. |
| Kuwait Times | https://www.kuwaittimes.com/ | Kuwait | English | Independent media | Kuwait's oldest English-language daily | **Open — fetched directly 2026-12-13**, headlines readable (page cluttered with repeated nav/listings, most headlines undated but inferable from photo-upload paths) | Weekly | 2026-12-13 | Domestic Kuwaiti headlines (Kuwait Airways transit resumption, security campaign, ~11-12 Dec 2026); one wire item on global oil demand citing the "US war against Iran" | **First working Kuwait-specific source of any kind** (KUNA, Kuwait's official agency, remains blocked — see Candidates table). Closes part of the Gulf-producer coverage gap named 2026-12-12 (Iraq, Bahrain, and Kuwait's official agency specifically still lack a working source). |
| Gulf Daily News | https://www.gdnonline.com/ | Bahrain | English | Independent media | Bahrain's oldest English-language daily (Al Hilal Group) | **Open — fetched directly 2026-12-14**, dated headlines readable across sections; some headline/tooltip metadata on the page appeared mismatched | Weekly | 2026-12-14 | "Trade and security 'crucial pillars of Gulf-EU relations'" (14 Dec 2026); "Bahrain stresses maritime security" (13 Dec 2026, no Hormuz-specific detail in the headline) | **First Bahrain-specific independent-media voice** (BNA, Bahrain's official agency, remains blocked — see Candidates table). Closes part of the "second Kuwaiti or Bahraini voice" gap named 2026-12-13. |
| Business Today (India) | https://www.businesstoday.in/ | India | English | Independent media (business press) | Indian business/economy magazine and news site (Living Media/India Today Group) | **Open — fetched directly 2026-12-14**, headlines and summaries readable; large page, dates inferred from URL slugs where not shown in visible text | Weekly | 2026-12-14 | "Markets Next Week: Crude oil, Budget hopes and IPO rush to steer sentiment; what experts say" (13 Dec 2026); past coverage (via search, not yet opened) of Hormuz-specific import-exposure figures for India | **First working Indian business-press source** (ThePrint and Tribune India, both general-interest, were the only working Indian sources before this). Closes the "business-press India" gap named 2026-12-13. |
| Shafaq News | https://shafaq.com/en | Iraq | English | Independent media | Iraqi English-language news site (Rudaw Media Network group) | **Open — fetched directly 2026-12-15**, multiple individual article URLs readable with clean dated metadata (timestamps in UTC), sections for Politics/Security/Economy/Middle East/International | Daily | 2026-12-16 | "CENTCOM rejects IRGC claim over five mined vessels" (13 Dec 2026, 23:02:27 UTC, read directly — quotes CENTCOM's "This is FALSE" X post verbatim and the IRGC's "five commercial vessels" claim verbatim); also re-confirmed its September 9 drone/tanker report on direct re-fetch does not name a vessel (useful negative-check on a name attributed to it elsewhere, see Candidates) | **First Iraq-specific voice of any kind in the registry** — INA, Iraq's official agency, has been blocked (403) on every cycle it was tested. Continues to be one of the clearest single-URL, UTC-timestamped routes to verbatim CENTCOM/IRGC quotes; used directly in both 2026-12-15 and 2026-12-16 posts. |
| Anadolu Agency (AA) | https://www.aa.com.tr/en/middle-east | Turkey | English (+ Turkish and other editions) | Official state-run wire service | Turkey's state-owned news agency | **Open — fetched directly 2026-12-15**, dated headlines with some dates inferred from image-upload paths where not shown in text | Daily | 2026-12-15 | "British maritime agency reports incident involving tanker in Strait of Hormuz" (14 Dec 2026, no crew injuries/environmental impact per UKMTO); already cited via its `anews.com.tr` mirror in the 2026-12-14 post (UKMTO's 161-transit weekly report) before being formally registered | Adds Turkey as a registry country — relevant given Turkey's own strait (Bosphorus) interest and NATO position, and because its wire copy has already supplied two of this blog's dated UKMTO readings. Label as Turkish state-run wire service every time it's cited, same as any other state media. |
| Qatar News Agency (QNA) | https://www.qna.org.qa/en | Qatar | English (+ Arabic) | Official state news agency | Qatar's official state news agency | **Open — fetched directly 2026-12-16 (twice, independently) and 2026-12-17**, homepage and "LATEST" headline list readable, no login wall | Daily | 2026-12-17 | Domestic/National Day, sports and religious-affairs headlines (15-17 Dec 2026); no Hormuz/tanker/Nakilat item in any direct-fetch pass so far, including a 17 Dec check made specifically to look for the "Al Kharsaah" incident reported elsewhere (see Al Jazeera English row and today's post) — not present on QNA's own listing | **First Qatari official-agency voice in the registry** (Al Jazeera is state-funded but editorially separate; The Peninsula is independent). Closes a real gap: Qatar is a Gulf producer named in GOVERNANCE.md's coverage list and had no official-statement-kind source before today. Its silence on the Al Kharsaah incident is itself a noted gap, not proof the incident didn't happen. |
| France 24 (English) | https://www.france24.com/en/middle-east/ | France | English | State-funded media (French government-funded international broadcaster) | France's international news channel, English edition | **Open — fetched directly 2026-12-17**, headlines and dates readable, no login wall | Weekly | 2026-12-22 | Re-polled (round-robin slice, 2026-12-22): two Iran items (a pitch-invasion human-interest video, 21 Dec; an Iraq-Iran trade-threat video, 3 Dec), neither Hormuz/tanker-specific | Still thin on this beat specifically — closes a country gap (France) rather than supplying regular Hormuz detail. |
| Al Masirah (English) | https://english.masirahtv.net/ (redirects from https://english.almasirah.net.ye/) | Yemen | English | State-aligned media (the Houthi movement's own broadcaster; de facto official for Houthi-controlled areas) | Houthi movement (Ansar Allah) | **Open — fetched directly 2026-12-19**, breaking-news ticker and headline list readable, no login wall | Daily (while the *Lilac*/Houthi-suspicion story is live) | 2026-12-19 | Headlines on IRGC mine claims in the Strait of Hormuz (18 Dec, via Iranian state media it is itself citing), Saudi/Yemen strikes and Iran-aligned regional statements; **no mention found of the *Lilac*, Djibouti or the Gulf of Aden** as of the 19 Dec check, despite the Houthis being named as suspects elsewhere | **First Yemeni voice of any kind in the registry.** Closes a real gap given the Houthi movement's direct relevance to Red Sea/Gulf of Aden shipping incidents. Label as Houthi-movement media every time it's cited, same care as Press TV's Iran-state label. |
| Saba News Agency (Aden) | https://www.sabanew.net/ | Yemen | English | Official state news agency (internationally recognised Yemeni government, Aden-based) | Yemen's internationally recognised government (as opposed to the Houthi-controlled rival Saba site, `saba.ye`) | **Open — fetched directly 2026-12-19**, headlines readable across Local/Arab-international/Economy/Sports sections, no login wall; most headlines carry no visible date | Weekly | 2026-12-19 | Domestic and regional headlines (Houthi attacks on Saudi/Yemeni land targets, a Djibouti refugee-camp item involving Yemen's ambassador); **no mention found of the *Lilac* or any Gulf of Aden tanker attack** as of the 19 Dec check | Second Yemeni voice, giving the internationally-recognised-government side distinct from the Houthi-run Al Masirah above — the two should always be labelled as opposing Yemeni authorities, never both just "Yemen." |
| The National | https://www.thenationalnews.com/gulf-news/ | UAE | English | Independent/private media (owned by International Media Investments, a UAE-government-linked holding company; editorially distinct from WAM) | Abu Dhabi-based English-language international-affairs daily | **Open — fetched directly 2026-12-18**, headlines and dates readable, no paywall or login wall blocking content (a "Get news alerts" subscribe popup appears but does not block the page) | Daily | 2026-12-22 | Re-polled (round-robin slice, 2026-12-22): "Lights go out on Iran general as he speaks of confronting superpowers" (21 Dec); "One killed and two injured in projectile attack on Saudi Arabia's Jazan port" (21 Dec, not followed up — outside this blog's Hormuz-oil-flow beat); "Iran issues threat over ship-to-ship oil transfers in Strait of Hormuz escalation" (20 Dec, already covered via Al Jazeera in our 20 Dec post) | Continues to be a useful UAE-adjacent voice; today's check found nothing Hormuz-specific not already covered via another outlet. |
| Cyprus Mail | https://cyprus-mail.com/ | Cyprus | English | Independent media | Cyprus's main English-language daily | **Open — fetched directly 2026-12-20** via a specific article URL (found via search, not the homepage), full text readable with a visible timestamp, no login or paywall | Weekly | 2026-12-20 | "Greek-managed tanker abandoned after second attack in two months" (16 Dec 2026, 09:32): named the tanker *Acers* (IMO 9301902), citing TradeWinds, the American Club, MagicPort, the Black Sea Institute of Strategic Studies, UKMTO and Reuters's account of an IRGC mine claim — used directly in today's Acers post | **New source.** A genuinely useful, detailed, well-attributed route into named-vessel reporting (ownership, flag, P&I insurer, incident history) that goes further than UKMTO's own no-name advisories or most wire coverage. Also relevant given Cyprus-flagged and Cyprus-managed tonnage's exposure to Gulf shipping generally; no Cypriot voice existed in the registry before today. |
| Roya News (English) | https://en.royanews.tv/ | Jordan | English | Independent media | Jordanian broadcaster's English-language news site, covers "Jordan, the Arab world and beyond" | **Open — fetched directly 2026-12-21**, dated and relative-timestamped headlines readable, no login wall | Weekly | 2026-12-22 | Re-polled 2026-12-22 (prompted by the day's Kuwait/Iraq story): "Three Iranian nationals killed in Iraq drone attack: Iran's consulate in Basra" and "Tehran says it can break naval blockade 'whenever we decide'" (both ~21-22 Dec), independently corroborating Al Jazeera's casualty figure for the Iraq strike | **New source, first Jordanian voice of any kind in the registry.** Found specifically because Jordan is one of the five Arab states Iran's foreign ministry has twice (per this blog's 18 and 20 Dec posts) demanded compensation from, and the registry had no way to check Jordan's own media for a response. Petra, Jordan's official state news agency, remains blocked (HTTP 403) — see Candidates. Today's check shows it is also useful as an independent corroboration route for Iran/Iraq-adjacent stories generally, not just the compensation story. |
| DNV | https://www.dnv.com/news/ | Norway | English | Industry / technical standards body (ship classification society) | Independent classification society and certification body; also participates in IMO committee work | **Open — fetched directly 2026-12-22**, dated press-release list readable, no login wall | Weekly | 2026-12-22 | "IMO MSC 112: Regulatory clarity for gas as cargo and fuel" (18 Dec 2026); checked specifically for Hormuz/Iran/war-risk content — none found at check time (list is otherwise vessel-certification and IMO-committee items) | **New source.** First classification-society voice in the registry — a kind distinct from media, data vendors (Kpler) and maritime authorities (UKMTO/JMIC/IMO), relevant given class societies' role in IMO rule-making on maritime-security measures (e.g. MSC 112's counter-drone/ISPS discussion). No Hormuz-specific item yet; worth rechecking when IMO security-rule stories recur. |

## Candidates checked this cycle and rejected or still blocked

Not dropped outright (day one of the registry; the four-week unproductive
rule hasn't had time to apply to anything) — logged here because each was
tried and failed, so the next check doesn't repeat the same dead end without
reason, and can retry with a different approach where one is suggested.

| Name | Country | Kind | What was tried | Result |
|---|---|---|---|---|
| TradeWinds | Norway/UK (NHST) | Industry trade press | `https://www.tradewindsnews.com/` | 302 redirect to an SSO login wall (`nhst.auth.zephr.com`) — paywalled, not fetched. |
| Lloyd's List | UK (Maritime Intelligence/Informa) | Industry trade press | Direct fetch of article URLs found via search (e.g. `LL1158177`). 2026-12-19 retry (round-robin slice): bare homepage `lloydslist.com`. 2026-12-21 retry: bare homepage `lloydslist.com` again | 403 Forbidden, paywalled — already established as a tier-2 constraint in `signal-log.md` (Research has hit this same wall repeatedly; date of publication for at least one article remains unconfirmed after three attempts). 2026-12-19/-21: still HTTP 403 on the homepage itself, unchanged — the site being inaccessible means the flagged holiday-pause risk (weekly-plan `2026-12-13.md`) can't be confirmed or ruled out directly from here either. |
| S&P Global Commodity Insights | US | Industry / market participant (energy data & analysis) | `https://www.spglobal.com/commodity-insights/en/news-research`. 2026-12-19 retry (round-robin slice): `.../news-research/latest-news/oil`. 2026-12-21 retry: same `.../latest-news/oil` URL | HTTP 403 (2026-12-11, -19 and -21, same signature, unchanged). |
| Sabq (English) | Saudi Arabia | Independent media | `https://sabq.org/en/article/sunken-tankers-with-no-names-and-no-wreck-locations-maritime-records-contradict` (2026-12-15). 2026-12-19 retry (round-robin slice): bare `sabq.org/en` homepage. 2026-12-21 retry: bare `sabq.org/en` homepage again | HTTP 403 all three times — the article-URL and homepage approaches both fail, a genuine site-wide block rather than a single-URL issue; unchanged on the 2026-12-21 retry. |
| Intellinews | UK (New Europe/Central Asia/Middle East business-news outlet) | Independent media (business/political news) | 2026-12-15: two specific article URLs, both returned a JS/CAPTCHA interstitial. 2026-12-19 retry (round-robin slice): `https://www.intellinews.com/iran`. 2026-12-21 retry: same `/iran` tag page | **New signature (2026-12-19): plain HTTP 403**, not the JS/CAPTCHA challenge page seen 2026-12-15. 2026-12-21: still HTTP 403, unchanged — now two consecutive cycles on this signature. |
| Saba News Agency (Houthi-controlled) | Yemen | Official state news agency (Houthi-controlled rival to the Aden-based agency) | `https://www.saba.ye/en` (2026-12-19) | HTTP 403. The internationally-recognised government's Aden-based `sabanew.net` works and was added to Active sources instead. |
| Petra (Jordan News Agency) | Jordan | Official state news agency | `https://petra.gov.jo/` (bare domain) and `https://petra.gov.jo/Include/InnerPage.jsp?ID=0&lang=en&name=en_news` (English news listing), both tried 2026-12-21 | HTTP 403 on both. Roya News (English), a Jordanian independent broadcaster's news site, works and was added to Active sources instead — see its own row. |
| Jordan Times | Jordan | Independent media | `https://jordantimes.com/` (2026-12-21) | HTTP 403. Not retried with a different path this cycle; Roya News gives a working Jordanian voice regardless. |
| Fox News | US | Independent media (commercial, widely described as conservative-leaning in editorial stance) | `https://www.foxnews.com/politics` and `https://www.foxnews.com/category/world/conflicts/iran` (2026-12-21), found while trying to source a verbatim Rubio quote directly rather than relying on Shafaq News's paraphrase of his Fox interview | **Both open, no paywall** — but neither page surfaced the specific Rubio/Hormuz interview this cycle (the Iran category page's most recent items are from mid-2025). Not added to Active sources yet since no actual Hormuz-relevant content was found to confirm the access route works for this beat specifically; worth a fresh, more targeted check (e.g. Fox's own video/transcript section) before adding. Logged as a near-miss, see this cycle's continuous-challenge writeup in `newsroom-log.md`. |
| Tasnim News Agency | Iran | State/semi-official media | 2026-12-12 retry: `https://www.tasnimnews.ir/en/news/.../amp` (specific article URL, not homepage) and `https://tasnimnews.ir/3768866` (short form); 2026-12-13 retry: same 9 Dec article's AMP URL again; 2026-12-15 retry: a new strategy, an RSS-feed endpoint on a different host (`tasnimnews.com`, not `.ir`) | **Still HTTP 503 on both the homepage domain and individual article URLs**, including the AMP variant — this is a harder block than the UKMTO/SPA/WAM "homepage-shell" pattern; the article-URL fix that worked for Press TV did not work for Tasnim. Its headlines are still reachable via `WebSearch` snippets (used, with that caveat stated, in the 2026-12-12 draft post) but not by direct read. **Third consecutive cycle (11-13) with an identical 503 on the same domain** — treated as a standing block since the 13th. 2026-12-15: the RSS attempt was on a different domain entirely (`tasnimnews.com`) and failed with DNS `ENOTFOUND`, not 503 — a different test, not a clean retry of the known-503 path, so it neither confirms nor breaks that streak on its own terms, but it's one more failed approach. **Moved to monthly retry as of 2026-12-15** (see "Standing blocks" note below) — next scheduled retry ~mid-January 2027, polled passively (via search) in the meantime. |
| Press TV | Iran | State media (English broadcaster) | 2026-12-12 retry: `https://www.presstv.co.uk/` (note: `.co.uk`, not `.ir`) and a specific article URL under `/Detail/...` | **Both now Open — moved to Active sources table.** The `.ir` domain still fails (not retried again today, already established 503 last cycle); the `.co.uk` mirror works cleanly for both the homepage and individual articles. This closes the "no Iranian state media" gap for at least one outlet. |
| IRNA (English) | Iran | Official state news agency | 2026-12-13 retry: searched for and fetched the English subdomain `https://en.irna.ir/` directly (not the bare `.ir` domain). 2026-12-15 retry: `https://en.irna.ir/rss` (RSS-feed endpoint, same host, new strategy). 2026-12-17 retry: `https://en.irna.ir/wp-json/wp/v2/posts?per_page=5` (WP-JSON REST API endpoint, new strategy — a fourth distinct path type after homepage, subdomain and RSS) | **Still HTTP 503** on every path tried, including today's API endpoint — identical signature across homepage, RSS and API paths now. IRNA content still reaches us only as reported by Al Jazeera, citing IRNA, on the 5 Dec tanker-fire claim. **Read as evidence the block is at the network/WAF layer** (rejecting this tool's requests regardless of path), not tied to any specific endpoint — worth considering for the monthly-retry list alongside Tasnim/Yonhap, since the failure signature (503, same host) has now held across 4 consecutive tested cycles (13th, 15th, 17th; not tested 14th/16th) with 4 different path types all failing identically. |
| Fars News Agency | Iran | Semi-official/hardline state-aligned media | 2026-12-13 retry: searched for and fetched `https://english.farsnews.ir/` directly (mirror-domain pattern that worked for Press TV). 2026-12-14 retry: bare domain `https://www.farsnews.ir/` (no `english.` subdomain, as planned). 2026-12-15 retry: `https://www.farsnews.ir/en/rss` (RSS-feed endpoint, new strategy). 2026-12-17 retry: `https://www.farsnews.ir/en/service/rss` (a different RSS path, new strategy — not a repeat of the 15th's exact URL). 2026-12-20 retry: `https://www.farsnews.ir/en` (bare English-section path, a new variant distinct from the bare-domain and both RSS attempts). 2026-12-21 retry: searched (not direct-fetched) for any other working Fars mirror domain, the same strategy that found Press TV's `.co.uk` mirror | 2026-12-13: **DNS resolution failure** on the mirror subdomain. 2026-12-14: bare domain resolves but **still HTTP 503**. 2026-12-15: RSS endpoint on the same bare domain **also HTTP 503**. 2026-12-17: the different RSS path **also HTTP 503**. 2026-12-20: the `/en` section path **also HTTP 503** — fifth distinct approach since the 13th, same signature every time. 2026-12-21: the mirror-domain search surfaced no working Fars mirror at all, only third-party outlets' coverage of Fars's own reporting — sixth distinct approach, still no access route found (five consecutive tested cycles: 14th, 15th, 17th, 20th, 21st). Treated as a standing block; only passive (search-engine) monitoring planned until a genuinely different access route turns up. |
| Mehr News Agency | Iran | Semi-official state-aligned media | 2026-12-13 retry: `https://en.mehrnews.com/` (its documented English address, not a guessed mirror). 2026-12-15 retry: `https://en.mehrnews.com/rss` (RSS-feed endpoint, same host, new strategy). 2026-12-17 retry: `https://en.mehrnews.com/wp-json/wp/v2/posts?per_page=5` (WP-JSON REST API endpoint, new strategy) | **Still HTTP 503** on the page, the RSS endpoint and now the API endpoint — unchanged signature across all three, same read as IRNA above (network/WAF-layer block, not path-specific). |
| The Japan Times | Japan | Independent media | `https://www.japantimes.co.jp/tag/strait-of-hormuz` and `https://www.japantimes.co.jp/` (homepage), both tried 2026-12-17 | **HTTP 402 Payment Required on both** — a hard paywall (not a JS-shell or WAF block); distinct from Nikkei Asia's metered-paywall pattern (Nikkei's homepage itself loads, only full articles are gated). Not retried without a different access path. |
| Kyodo News (English) | Japan | Official/wire service (quasi-public) | `https://english.kyodonews.net/` (2026-12-17) | Outright fetch failure, tool-side (`Claude Code is unable to fetch from...`) — not a confirmed site-side block, the same category as the Reuters/AP/BBC/NHK wire-service gap already logged below. |
| NHK World (English) | Japan | Public broadcaster, official | `https://www3.nhk.or.jp/nhkworld/en/` and `https://www3.nhk.or.jp/nhkworld/en/news/` (2026-12-17) | Outright fetch failure, tool-side, both attempts — same category as Kyodo above, added to the wire-service-gap note below rather than treated as a confirmed site block. |
| European Commission — Press corner | EU | Official / government statement | `https://ec.europa.eu/commission/presscorner/home/en?keywords=Iran` (2026-12-17) | JS-rendered shell — only the page title ("Press corner \| European Commission") returned, no press-release listings. Same pattern as SPA/WAM; would need a specific release permalink, none found via a first search. |
| Iran Ministry of Foreign Affairs | Iran | Official / government statement | 2026-12-13: flagged `en.mfa.gov.ir` as a possible direct route to Iran's Foreign Ministry after it surfaced in an Umm Slal search (503 on that attempt). 2026-12-14 retry: `https://en.mfa.gov.ir/` directly | **Still HTTP 503**, third consecutive 503 on this domain in this session. No Iranian government statement reached directly yet; Iran's official positions still reach us only via state media (Press TV, IRNA-as-cited) or officials' X posts found via search. |
| **Iran update, 2026-12-13 (third dispatch):** Press TV remains the only directly-readable Iranian state-media voice after three cycles of trying mirror domains and specific article URLs for the other four. Tasnim's 503 is now identical across three consecutive cycles (treated as a standing block, see its own row). IRNA's English subdomain 503s the same way. Mehr's documented English address also 503s. Fars's mirror domain failed DNS resolution outright rather than 503 — a new and different failure mode, worth one more try on the bare domain next cycle before concluding the same. The gap named 2026-12-11 stays **substantially, not fully, closed**: one of five named Iranian outlets is directly readable. | | | | |
| **Iran update, 2026-12-12:** Press TV now works directly (see Active sources). Tasnim, IRNA, Fars and Mehr remain blocked even on individual-article URLs, not just homepages — a harder block than most other "JS-shell" sites in this registry. The gap named 2026-12-11 ("no Iranian state-media voice at all") is **substantially, not fully, closed**: there is now one working, directly-read Iranian state broadcaster to put beside Iran International and Radio Farda, but four of five named Iranian outlets are still unreachable by direct fetch. Treat Tasnim/IRNA/Fars/Mehr content as headline-level/search-indexed only until one of them opens directly. | | | | |
| Yonhap News Agency | South Korea | Official state-linked news agency | `https://en.yna.co.kr/` and `https://en.yna.co.kr` (with and without trailing slash); 2026-12-13 retry: same URL again; 2026-12-14 retry: same URL again | Still an outright fetch failure ("unable to fetch"), not a 403 — looks like a standing bot block at the edge, not transient, four consecutive cycles (11-14) with an identical signature. The Korea Times (added 2026-12-13) gives a working independent-media voice for Korea even with Yonhap itself unreachable. **Moved to monthly retry as of 2026-12-15** (not re-tested this cycle; see "Standing blocks" note below) — next scheduled retry ~mid-January 2027. |
| Business Standard | India | Independent media (business) | `https://www.business-standard.com/topic/strait-of-hormuz` | HTTP 403 (2026-12-11). 2026-12-13 retry: a specific article URL (`.../gulf-nations-keep-oil-flowing-through-iran-war-but-costs-are-mounting-126092400297_1.html`) found via search, following the pattern that worked for Press TV/ThePrint — **still HTTP 403**. 2026-12-14 retry: a different specific article URL found via a fresh search (`.../strait-of-hormuz-vessel-transits-fall-amid-security-risks-126071400296_1.html`) — **still HTTP 403**. A genuine block, not a homepage-shell or single-URL problem; Business Today (added 2026-12-14, see Active sources) now gives a working Indian business-press voice regardless. |
| CNBC-TV18 | India | Independent media (business) | `https://www.cnbctv18.com/` | Fetch failure (2026-12-11). 2026-12-13 retry: `https://www.cnbctv18.com/energy/` — still an outright fetch failure. 2026-12-14 retry: bare domain again — still an outright fetch failure. |
| The Hindu | India | Independent media | `https://www.thehindu.com/business/` | Fetch failure (2026-12-11). Not retried. |
| Times of India | India | Independent media | `https://timesofindia.indiatimes.com/topic/strait-of-hormuz` | Fetch failure (2026-12-11). Not retried. |
| Deccan Herald | India | Independent media | `https://www.deccanherald.com/middle-east/over-17-million-tonnes-of-oil-lng-lpg-stuck-in-strait-of-hormuz-centre-3936759` (specific article URL, tried 2026-12-12) | HTTP 403 — the specific-article-URL fix did not help here, unlike ThePrint/Tribune India. |
| **India update, 2026-12-12:** ThePrint and The Tribune (India) both now work directly (see Active sources) — **this closes the India gap** named 2026-12-11. Business Standard, CNBC-TV18, The Hindu, Times of India and Deccan Herald remain blocked; not an immediate priority now that two working Indian voices exist, but worth periodic retries for business-press depth specifically (ThePrint/Tribune are general-interest, not financial dailies). |
| Oman Observer | Oman | Independent media | `https://www.oman-observer.om/` (2026-12-11); retried with the `www.` prefix 2026-12-18 per the fix proposed in the 2026-12-17 continuous-challenge audit | 2026-12-11: DNS failure, host not resolvable in this session. 2026-12-18: a *different* failure this time — the fetch tool itself reported `ENOTFOUND` with an explicit note that "a host fails to resolve like this when it is outside the session's allowed network domains," and advised not to keep trying other sites on the same pattern. Read as an environment/session-level allowlist restriction, not a site-side block or a transient DNS issue — unclear whether a future cycle's session would behave differently. Flagged for the CEO/Build rather than concluded as a dead end. |
| Iraqi News Agency (INA) | Iraq | Official state news agency | `https://www.ina.iq/eng/` (2026-12-11). 2026-12-13 retry: same URL | Still HTTP 403. |
| Bahrain News Agency (BNA) | Bahrain | Official state news agency | `https://www.bna.bh/en` (2026-12-11). 2026-12-13 retry: same URL | Still HTTP 403. |
| **Oman/Iraq/Bahrain update, 2026-12-12:** Oman News Agency (ONA) now works directly via the exact English link found last cycle (see Active sources) — closes the Oman leg of this gap. Iraq (INA) and Bahrain (BNA) remain blocked; four of seven Gulf producers (Saudi, UAE, Qatar, Oman) now have a working official or state-adjacent source, three (Iraq, Bahrain, and Kuwait only partially) do not. | | | | |
| **Iraq/Bahrain update, 2026-12-13:** both retried with the same URLs, both still HTTP 403 — no new approach found yet (no mirror domain surfaced via search for either, unlike Press TV). Kuwait now has a working independent-media voice (Kuwait Times, see Active sources) even though KUNA itself stays blocked — see its own row below. | | | | |
| Kuwait News Agency (KUNA) | Kuwait | Official state news agency | 2026-12-12 retry: `https://www.kuna.net.kw/ar/Home` (Arabic homepage directly, as planned last cycle). 2026-12-13 retry: a guessed specific-article URL (`ArticleDetails.aspx?id=...&language=en`) rather than a homepage. 2026-12-14: searched twice (general and `site:kuna.net.kw`-style queries) for a real KUNA article URL to retry with. 2026-12-20 retry: `site:kuna.net.kw Hormuz OR Iran OR tanker 2026`. 2026-12-21 retry: a plain `site:kuna.net.kw` search with no keyword qualifier at all (a genuinely different query shape, not another topic-qualified variant) | Still only a JS-shell title, no article text, on every direct-fetch path tried so far. **2026-12-21: the unqualified `site:` search still did not restrict results to the domain** and surfaced only reference/third-party pages (Wikipedia, ReliefWeb, government e-services portals), no real kuna.net.kw article URL — fourth consecutive negative result, now across two distinct query shapes (topic-qualified and unqualified). Recommend the next cycle stop retrying `site:` searches on this search tool (which appears not to honor the operator at all for this domain) and instead try browsing a Google News-style aggregator page for KUNA, or accept KUNA as JS-shell-only until some other route surfaces. |
| US Maritime Administration (MARAD) | US | Maritime authority / official | 2026-12-12 retry: bare domain `https://www.maritime.dot.gov/` (as planned last cycle, instead of the `/msci/alerts` subpage) | Still HTTP 403 — the bare-domain retry did not help; this one looks like a genuine access block, not a subpage-specific issue. |
| Reuters | US/UK (Thomson Reuters) | International wire service | `https://www.reuters.com/world/middle-east/` | Fetch failure. |
| BBC | UK | International public broadcaster | `https://www.bbc.com/news/topics/c302m85qr2yt` and `https://www.bbc.co.uk/news` | Fetch failure both times. |
| AP News | US | International wire service | `https://apnews.com/hub/strait-of-hormuz` | Fetch failure. |
| **Wire-service/tool-side-failure gap:** Reuters, AP and BBC — arguably the three most widely-relied-on international wires/broadcasters — are all unreachable by direct fetch in this session. **2026-12-17 adds Kyodo News and NHK World (both Japan) to this same category** (outright fetch failures, not HTTP error codes — see their own rows above). Their reporting still reaches us secondhand (Iran International, gCaptain, Splash247 all quote Reuters directly; Al Jazeera and others cover Japan-relevant items), but the blog can't read any of these five first-hand yet. Worth raising to Build/CEO as a possible tool/network limitation rather than treating as permanent — the pattern (outright failure, not 403/503) is consistent across all five and distinct from every confirmed site-side block in this registry. | | | | |
| S&P Global Commodity Insights | US | Industry / market participant (energy data & analysis) | `https://www.spglobal.com/commodity-insights/en/news-research` | HTTP 403. |
| Sabq (English) | Saudi Arabia | Independent media | `https://sabq.org/en/article/sunken-tankers-with-no-names-and-no-wreck-locations-maritime-records-contradict` (specific article URL, found via search while researching the 2026-12-15 mine-claims post) | HTTP 403. Content (an independent-media piece skeptical of IRGC mine/sinking claims) was only available via search-engine summary, held to a lower evidentiary bar and not used as a direct citation in the post. Worth a fresh retry with a different article URL before concluding a site-wide block. |
| Eastern Herald | India | Independent media | `https://easternherald.com/2026/12/11/irgc-says-two-more-oil-tankers-struck-mines-in-strait-of-hormuz-neither-ship-identified/` (specific article URL, found via search) | HTTP 403. A Shafaq News article on the same 11 December claim was used instead. |
| Intellinews | UK (New Europe/Central Asia/Middle East business-news outlet) | Independent media (business/political news) | Two specific article URLs tried, found via search (`.../iran-s-irgc-says-two-tankers-hit-mines-in-strait-of-hormuz-465241/` and `.../iran-says-two-tankers-hit-mines-in-strait-of-hormuz-as-us-denies-claim-455372/`) | **New failure signature**: neither returned a 403 or a clean fetch failure — both returned an interstitial bot-verification screen ("One moment, please... Please wait while your request is being verified..."), i.e. a JS/CAPTCHA challenge page rather than a server error. No circumvention attempted. Worth noting as a distinct access-control category (challenge page, not outright block) for future reference, though the practical effect — content unreadable — is the same. |
| **Tooling caution, 2026-12-16 — a fabricated headline, caught and not published.** A direct fetch of gCaptain's "Qatari LNG Tanker Damaged as Fresh Attacks Hit Hormuz Shipping" (15 Dec 2026) and, independently, of QNA's homepage both returned a specific vessel name, "Al Kharsaah," attached to a Nakilat LNG-carrier incident. A `WebSearch` for that exact name found no corroborating report anywhere (it only turned up Qatar's unrelated Al-Kharsaah solar plant/village), and a **literal re-fetch of QNA's homepage, asking for the exact text of its "LATEST" list with no inference**, showed five headlines, none of them this one — it was not actually on the page. Treated as a fetch-tool fabrication, not a real headline; not used in any post, and the real 7 December Umm Slal incident (already covered in the 2026-12-12 post) was not re-covered on this fabricated date. | Qatar/US (tooling) | n/a — process note | A loosely-worded WebFetch prompt ("list any headlines about X, Y, Z") can return content not actually present on the page, especially when the real page contains a similarly-templated item (the real 7 Dec Umm Slal headline uses near-identical wording). **Standing practice adopted this cycle**: before citing any single-pass WebFetch summary that names a specific vessel, figure or quote not independently seen elsewhere, re-fetch with an explicit "quote the literal text, do not infer" prompt, or cross-check by search, before using it in a post. | Caught before publication, not after — logged as a near-miss, not a correction. |

## Standing blocks — retried monthly

**Rule adopted 2026-12-15** (CEO direction, carried forward from a
2026-12-13/14 proposal): once a source has shown an **unchanged** failure
signature (same HTTP status, same DNS failure, same block type — not
just "still blocked" in general) across **4 or more consecutive cycles
it was actually tested**, it moves here and is retried on a monthly
cadence instead of every cycle, freeing cycle time for new-source search
and for sources whose failure mode has genuinely changed (which stay on
daily/normal retry, e.g. Fars, which has gone DNS-failure → 503 → 503
across its last three tests — unchanged for only two of those, not yet
four, so it stays off this list for now).

| Name | Country | Why it qualifies | Signature | Next retry due |
|---|---|---|---|---|
| Tasnim News Agency | Iran | 503 on `tasnimnews.ir`/AMP article URLs, unchanged across the 2026-12-11, -12 and -13 cycles (three consecutive tests of the same path); already declared a standing block internally on the 13th. The 2026-12-15 RSS test was on a different domain and doesn't extend this specific streak, but found no working alternative either. | HTTP 503 (primary domain/article paths) | ~mid-January 2027 |
| Yonhap News Agency | South Korea | Outright fetch failure (not 403) on `en.yna.co.kr`, identical across all four tests: 2026-12-11, -12 (implied, same URL), -13 and -14. | Fetch failure / no response | ~mid-January 2027 |

Both remain in the Active/Candidates tables above with their full test
history; this section just records the cadence change and its
rationale so it isn't re-litigated every cycle. A source leaves this
list immediately if a monthly retry shows any change in its failure
mode, returning it to normal cadence.

## Dropped sources

None dropped yet — the registry is one cycle old. Everything blocked above
is logged as blocked-with-reason, to be retried on the normal polling
cadence; nothing is pruned before GOVERNANCE.md's four-week
unreachable-or-unproductive threshold.

| Name | Dropped on | Reason |
|---|---|---|
