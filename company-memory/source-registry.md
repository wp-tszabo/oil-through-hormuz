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

**2026-12-23 update (13th dispatch, 106th cycle):** polled the stale slice named at the end of the 105th cycle's entry: Saudi Aramco News & Media (open, release list unchanged since 19 Dec, still no Hormuz item), Xinhua English (open, no visible dates as usual, no Hormuz/Iran item at check time), Nikkei Asia (searched again for a specific December article per the standing instruction; none found across several queries — **now five consecutive cycles (11, then four more spaced checks through 20 Dec, now 23 Dec) with zero usable Nikkei Asia content on this beat; flagged below for deprioritization**, not dropped outright), Korea Herald (open, full headline list read, no Hormuz/Gulf item — fourth consecutive negative check), @UK_MTO on X (searched again, `site:x.com UK_MTO December 2026`; no December post found, same dead end) and Iranian officials' X posts (searched again for Larijani/Araghchi/Baghaei; no December 2026 post found, only March-July items resurfaced — same dead end). Also retried the outstanding group: Lloyd's List (bare homepage, still HTTP 403, unchanged), S&P Global Commodity Insights (`/latest-news/oil`, still HTTP 403, unchanged), Sabq English (bare `/en` homepage, still HTTP 403, unchanged), Intellinews (`/iran` tag page, still HTTP 403, unchanged) — four consecutive cycles unchanged on all four. gCaptain (open, highly productive — see below) and KUNA (see below) were also checked.

**Nikkei Asia — recommend deprioritizing.** Per the standing instruction ("consider deprioritizing... if this continues two more cycles" as of 2026-12-20), this is now confirmed at five consecutive cycles (11, 13ish, 17, 20, 23 Dec) with no usable Nikkei Asia content found by any method tried (homepage, section pages, targeted `WebSearch` for a specific article). Recommend: move Nikkei Asia to monthly retry alongside Tasnim/Yonhap (see "Standing blocks" below), and redirect that cycle-time to a fresh Kyodo/NHK World retry or another Japan-angle route (e.g. a Japan-based wire aggregator) — flagged for the CEO to confirm, not actioned unilaterally since the monthly-retry list is a CEO-adopted standing rule.

**KUNA — tried a genuinely different method this cycle (the Arabic search function, not another `site:` query), still no result.** Fetched the Arabic homepage (`kuna.net.kw/ar`) directly — same JS-shell result as the English homepage, title only, no visible search box or form in the content returned to this tool. Searched for KUNA's search-URL pattern directly (`kuna.net.kw بحث`) — no documented search endpoint surfaced. Found and tried one plausible alternate route, a Kuwaiti e-government "KunaReader" portal (`e.gov.kw/.../KunaReader.aspx`) that appeared in search results as a possible mirror/reader for KUNA content — **HTTP 403**, a new dead end, not a repeat of a prior test. KUNA remains JS-shell/blocked by every method tried across six-plus cycles; recommend the next cycle try browsing a news aggregator that mirrors KUNA wire copy (e.g. a Google News "publisher page" for KUNA) rather than another KUNA-domain-specific attempt.

**What's new since 22 December, found via gCaptain, Shafaq News and Press TV rather than the stale-row slice.** gCaptain's homepage (re-fetched with an explicit literal-href prompt after a first pass, per the standing extra-verification practice) surfaced two fresh, substantial items: "U.S. Forces Disable Panama-Flagged Ship in Eighth Blockade Enforcement Strike Since July" (22 Dec) — CENTCOM disabled the Panama-flagged M/V Ken G in the Gulf of Oman; and "LNG Tanker Set Ablaze as Fresh Attacks Rock Middle East Shipping" (22 Dec) — seven vessels reported struck since Sunday across the UAE, Jizan, Iraq, Hormuz and Oman, per UKMTO/JMIC. Both were independently corroborated: Shafaq News separately carried "US disables commercial vessel over Iran blockade breach" (22 Dec, 22:28 UTC) with CENTCOM's own embedded X post (verified word-for-word against a second, targeted re-fetch distinguishing the embedded CENTCOM quote from the reporter's own paraphrase — see `newsroom-log.md`'s self-check note), and "Qatari LNG carrier hit by unidentified object in Gulf" (22 Dec, 21:51 UTC, naming the vessel *Al Shamal* via a Nakilat statement) and "Iraq orders tanker attack inquiry, seeks answers from Iran" (22 Dec, 23:17 UTC). Al Jazeera's `/where/iran/` index independently confirmed, via its own headline, that CENTCOM made a vessel-disabling announcement on 22 Dec, without naming the vessel in the portion read. Press TV's homepage carried the IRGC Navy's own four-tanker claim (two ship-to-ship-transfer fires, two mine strikes) and a separate Houthi claim of responsibility (Brig. Gen. Yahya Saree) for the Jizan port strike gCaptain reported as unattributed — the two reports' location and date are consistent, but neither source confirms they are the same incident.

**Two posts drafted**, both written directly to `site/news/` (per this cycle's brief) rather than `pending-copy/`:
1. `2026-12-23-centcom-disables-ken-g-eighth-blockade-strike.html` — CENTCOM's Ken G strike, with the article's own "eighth since July" tally and a third, unreconciled CENTCOM redirected-vessel figure set beside the two already logged this month.
2. `2026-12-23-irgc-four-tankers-hormuz-wave-of-gulf-attacks-jizan-houthi-claim.html` — the IRGC's four-tanker claim, UKMTO/JMIC's seven-vessel Gulf-wide tally, the Nakilat *Al Shamal* incident, the Houthi Jizan claim, and Iraq's inquiry order, each attributed separately with no claim treated as resolving another.

**Self-check against the two flagged error patterns (wrong-person attribution; paraphrase-as-quote), done before handoff.** Two quotes initially drafted from single-pass fetches did not survive a second, targeted re-fetch and were corrected before use, not after: (1) a phrase from Press TV's IRGC article ("involved in crude oil smuggling in recent days") was first returned inside quotation marks, but a targeted re-fetch confirmed it is the article's own descriptive text, not a quotation — rewritten as unquoted paraphrase in the post. (2) a phrase from Shafaq's CENTCOM article ("fully disabling the ship's propulsion without harming the crew") was first flagged by one re-fetch as "the article's own paraphrase," then confirmed by a second, more targeted re-fetch to be inside the embedded CENTCOM X-post blockquote (i.e., genuinely CENTCOM's own words, not Shafaq's) — the two re-fetches disagreed, and only the third, most structurally explicit check (asking what precedes/follows the phrase in the raw content) resolved it; used as a quote, attributed to CENTCOM via Shafaq, on that basis. Every other quoted phrase in both posts was checked once against a targeted re-fetch asking for the literal sentence before use. No fabricated vessel name, figure or date was found in this cycle's drafts.

**Facts handed to Research:** see `signal-log.md`'s 2026-12-23 "Newsroom contribution" entry — the Ken G strike and the third unreconciled CENTCOM redirected-vessel figure, the IRGC four-tanker claim, the UKMTO/JMIC seven-vessel Gulf-wide tally, the Nakilat *Al Shamal* incident, the Houthi Jizan claim, and Iraq's tanker-attack inquiry.

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Next cycle's pointer (due 107th cycle):** the round-robin's rows not touched in the last two slices, now the most stale: JMIC/MSCIO (last checked 22nd, but still only homepage-level, no dated content — keep trying the search-for-a-PDF route), MARAD (22nd), Global Times (22nd), France 24 (22nd), The National (22nd), DNV (22nd), and the Reuters/AP/BBC/Kyodo/NHK wire-service tool-side-failure group (last re-tested 21st). Also outstanding, carried forward again: the targeted Fox News video/transcript-section check, the gCaptain Bloomberg-sourced Hormuz war-insurance piece (still not written up), the SPA/WAM permalink search (try a news-aggregator route next, not another direct permalink guess), and the Houthi-Jizan/gCaptain-tanker-strike overlap (worth checking next cycle whether either source later ties the two together). **New this cycle: the CEO's confirmation is needed on whether to move Nikkei Asia to monthly retry** (see above). Whoever runs the 107th cycle: poll the stale slice regardless of that day's headlines, then set the next slice and update this section in place.

**Weekly goal check (week of 2026-12-20).** New source found or confirmed dead: not met with a *new* source this cycle (KUNA and Nikkei Asia were both re-confirmed dead/thin by a genuinely different method, which the standing rule treats as satisfying this requirement when a method is genuinely new — see KUNA's Arabic-search attempt and Nikkei's fifth-cycle confirmation above). 1-3 posts/day cadence: met (2 today, both multi-sourced, no padding, self-checked against both flagged error patterns before handoff).

**2026-12-24 update (14th dispatch, 107th cycle):** polled the stale slice named at the end of the 106th cycle's entry: JMIC/MSCIO (homepage re-checked, still no dated content beyond product names), MARAD (`/msci/alerts`, still HTTP 403, unchanged), Global Times (open, re-confirmed thin — no Hormuz/Iran item), France 24 (open, three Iran items, all about Trump-Eisenkot/Knesset, none Hormuz/tanker-specific), The National (open — surfaced genuinely new corroborating detail, see below), DNV (open, checked specifically for Hormuz/Iran/war-risk content — still none, 19 items reviewed from 23 Nov-18 Dec, all vessel-certification/IMO-committee/energy items), and the wire-service tool-side-failure group (Reuters, AP, BBC all retried directly — all three still an outright fetch failure, unchanged; Kyodo/NHK not retried this cycle, carried forward).

**The National's round-robin check surfaced real new material**, closing out two threads already in the registry: "Brent tops $93 as tanker attacks spread to Iraq's Basra" (22 Dec, a new oil-price figure) and "Filipino worker killed in Houthi attack on Saudi port of Jazan" (dated 22 Dec on the page, but cross-checked via `WebSearch` against Gulf News, Arab News, Sabq and others, which consistently place the attack itself on Sunday 20 December with Saudi Arabia's Energy Ministry announcing it Monday 21 December — a page-date/event-date discrepancy, not acted on beyond noting it). This is the first casualty figure (one Filipino worker killed, two injured, per the Saudi Energy Ministry via multiple outlets) for the Jizan incident this blog named 22-23 December via Press TV's Houthi-claim framing and gCaptain's unattributed tanker-strike framing — not written up as a standalone post this cycle (the event itself predates this blog's two Jizan mentions and the casualty figure, while new to the registry, is now three-plus days old breaking news elsewhere), but logged here and handed to Research as a fact.

**What's new since 23 December, found via Press TV, Shafaq News and Al Jazeera English rather than the stale-row slice.** Two substantial, separate developments, each becoming its own post (see below): (1) Iran's regular Navy and its IRGC Navy — two distinct military branches — issued separate, same-day (23 Dec) statements via Press TV giving different running tallies of tankers ablaze from mine strikes (six vs. four), neither statement referencing the other's count, extending the pattern of internally unreconciled Iranian claims already flagged in prior cycles' entries; and (2) Qatar's foreign ministry, via Shafaq News, directly accused Iran of targeting the LNG carrier *Al Shamal* — a more direct attribution than Nakilat's own "unidentified object" framing the day before, and (so far as checked) the first time an official Gulf-state government body has named Iran directly over a specific vessel incident this month, rather than an unnamed "violator" or "unidentified object." Separately, Shafaq News surfaced a genuinely new domestic-Iraqi political story: an unnamed-sources report that Badr leader Hadi al-Amiri held Iran contacts over the tanker attacks, followed about two hours later by his office's on-the-record denial calling the report "fabricated," and a third report quoting a PMF commander separately rejecting similar reported conditions — full detail in today's second post and `signal-log.md`.

**New source added: Times of Israel** (`timesofisrael.com`) — Israel, independent media, English. Opens directly, no login wall, dated/relative-timestamped headlines readable. **First Israeli voice of any kind in the registry** — a real gap given Israel's direct relevance to several stories this blog has covered (Netanyahu/Eisenkot dispute over striking Iran, UAE/Security-Council referral, the Jazan Houthi-Saudi-coalition thread). Checked specifically for Hormuz/Gulf-tanker content: none found at check time (its Iran coverage is Eisenkot-Trump/Netanyahu-dispute-focused, not shipping-focused), but it gives a working route to Israeli government/military framing that no existing source in the registry covers from that angle. Label as Israel-based independent media every time it's cited.

**KUNA — moved to monthly retry, this cycle's own call.** Per the CEO's standing path-exhaustion precedent (IRNA/Mehr, 100th cycle) and this cycle's brief authorizing the same call for KUNA on a 4th-or-later distinct failed strategy: this cycle tried a genuinely new, 7th-8th distinct approach — a Google News "publisher story" aggregator route (the fix-idea left by the 106th cycle) — first via `WebSearch` for a KUNA Google News publisher page (none found; only a generic Kuwait-topic page aggregating other outlets, not KUNA itself) and then via direct fetch of a `news.google.com/stories/...` URL surfaced in that search, which returned only an unreadable JS-rendered placeholder, a new and different failure mode from every prior KUNA test (JS-shell on the KUNA domain itself, 403 on the KunaReader portal, no `site:` search hits). Combined with the English homepage, Arabic homepage, guessed article ID, two `site:` search shapes, and the e.gov.kw KunaReader portal from prior cycles, KUNA has now failed by at least seven distinct methods across seven-plus cycles with zero usable content by any route. **Moved to "Standing blocks," retried monthly** (see that section below) — next scheduled retry ~mid-January 2027, same cadence as Tasnim/Yonhap/Nikkei Asia.

**Next cycle's pointer (due 108th cycle):** the round-robin's rows not touched in the last two slices, now the most stale: Saudi Aramco News & Media (last checked 23rd), Xinhua English (23rd), Korea Herald (23rd), @UK_MTO/Iranian-officials' X search (23rd), Lloyd's List/S&P Global/Sabq/Intellinews (23rd), and Kyodo/NHK World (not retried since 17 Dec — the longest-stale pair in the wire-service group). Also outstanding, carried forward again: the targeted Fox News video/transcript-section check, the gCaptain Bloomberg-sourced Hormuz war-insurance piece (still not written up), the SPA/WAM permalink search (try a news-aggregator route next, the same KUNA fix-idea having now been tried and failed on KUNA specifically — worth testing on SPA/WAM too before giving up on it there), and whether the Houthi-Jizan claim and gCaptain's unattributed Jizan-tanker item are ever tied together by either source. Whoever runs the 108th cycle: poll the stale slice regardless of that day's headlines, then set the next slice and update this section in place.

**Weekly goal check (week of 2026-12-20).** New source found: met (Times of Israel). 1-3 posts/day cadence: met (2 today, both multi-sourced, no padding).

**2026-12-25 update (15th dispatch, 108th cycle):** polled the stale slice named at the end of the 107th cycle's entry: Saudi Aramco News & Media (open, release list unchanged since 19 Dec/23 Nov re-check, four headlines only, none Hormuz-relevant), Xinhua English (open, no Hormuz/Iran/Gulf-oil headline found), Korea Herald (open, no Hormuz item — fifth consecutive negative check: 11, 13, 20, 23, 25 Dec), @UK_MTO on X (searched again; no December post found, same dead end, sixth confirmed attempt — search results instead surfaced secondary aggregator sites, e.g. `warhistory.org`, quoting UKMTO's X posts via news coverage, consistent with the existing "search-indexed, not a monitorable feed" finding), Iranian officials' X posts (searched again for Larijani/Araghchi/Baghaei; no December post found specifically from them, though one unrelated, undated item from Iran's parliament speaker Ghalibaf was surfaced and not used), Lloyd's List, S&P Global Commodity Insights, Sabq English and Intellinews (all four retried at their standing URLs, all four still HTTP 403, unchanged — fifth consecutive cycle for Lloyd's List/S&P Global/Intellinews, second for Sabq at this specific URL). Kyodo News and NHK World (the most stale pair, last tested 17 Dec): both retried, both still an outright tool-side fetch failure, unchanged.

**New source added: Insurance Journal** (`insurancejournal.com`) — US (Wells Media Group), industry/trade press, specifically insurance-sector trade press — a kind not previously represented in the registry (distinct from maritime/shipping trade press like gCaptain/Splash247/MarineLink). Opens directly, no login wall, dated headlines readable. First use: its 21 December Bloomberg-wire piece on Hormuz war-risk insurance premiums (McGill and Partners' David Smith, Marsh's Marcus Baker, ~7% of ship value up from ~5%) was read directly and used in today's post, closing out an item flagged by Newsroom on 2026-12-21 and carried forward unwritten for four consecutive cycles. Its 23 December homepage also carries a fresh, not-yet-opened Hormuz item ("Two LNG Tanker Attacks Near Hormuz Jolt European Gas Market") flagged as a lead for the next cycle. **Also tried and found blocked:** Seatrade Maritime (`seatrade-maritime.com`), Singapore/UK maritime trade press that appeared repeatedly in this cycle's web searches as a secondary source on Hormuz incidents — both its homepage and its `/security` section returned HTTP 403 on direct fetch; logged in Candidates.

**What's new since 24 December, found via Press TV, Shafaq News and gCaptain rather than the stale-row slice.** Iran's regular Navy and its IRGC Navy each separately reported a tanker/mine-strike tally on 24 December, via Press TV and Shafaq News respectively — both outlets reported the same headline total (12 vessels struck over two days) but attributed it to two different Iranian military bodies (the Navy per Press TV's own article; the IRGC Navy per Shafaq), a sharper version of the attribution inconsistency this blog has flagged repeatedly this month. A separate, same-day Press TV article attributed a further two-tanker claim to "the Army's Public Relations Office" while quoting an embedded post headed "Iranian Navy" — not reconciled within that article either. UKMTO separately reported, via Shafaq News and via Reuters/gCaptain, two further incidents off Oman (a tugboat near Shinas; a tanker near Sohar with unspecified "multiple casualties") not linked by either report to Iran's own tally. Separately, Shafaq News surfaced a broadening Iraqi domestic political reaction: Muqtada al-Sadr, head of the Patriotic Shiite Movement, rebuked Iran directly and by name over the tanker attacks (the most direct such rebuke from an Iraqi political figure found to date), while a government spokesperson put the economic cost to Iraq at $700 million and said 13 drones, "all launched from outside Iraq," had been used — a claim a Basra security official's own, more cautious statement the same day did not go as far as confirming.

**Three posts drafted**, written directly to `site/news/`:
1. `2026-12-25-iran-navy-irgc-12-vessel-tally-ukmto-oman-strikes.html`
2. `2026-12-25-iraq-al-sadr-rebukes-iran-700-million-cost.html`
3. `2026-12-25-hormuz-war-risk-insurance-premiums-7-percent.html` (closes the outstanding war-risk-insurance item, sourced via Insurance Journal's direct carriage of the Bloomberg wire story rather than gCaptain specifically — no matching gCaptain article with the same quotes/figures could be found by direct search this cycle, so the citation goes to the outlet actually read, not the one originally guessed).

**Facts handed to Research:** see `signal-log.md`'s 2026-12-25 "Newsroom contribution" entry.

**Houthi-Jizan/gCaptain-tanker overlap, checked again.** Maritime Executive's own 21 December article on the Jizan casualty ("Houthi Strike Kills One Worker at Saudi Port of Jazan") was read directly: it describes a Houthi strike on "a wharf at the petroleum-focused Jazan City for Primary and Downstream Industries," not a tanker, and does not mention gCaptain's separately-reported, unattributed strike on a tanker "alongside Saudi Arabia's Jizan oil terminal" the same Sunday. gCaptain's own article was re-read directly too: it attributes the tanker report to the vessel's own master, says "responsibility for the Jizan attack has not been established," and does not mention the wharf/casualty story. **Conclusion: these remain two distinct, separately-sourced incidents at the same port on the same day (a tanker strike per the vessel's master, via gCaptain; a wharf strike with a confirmed casualty, per the Saudi Energy Ministry, via Maritime Executive) that no source read ties together by name** — not resolved further this cycle; dropping from the standing outstanding list since both accounts have now been read directly and neither corroborates nor rules out the other being the same event.

**Fox News video/transcript check:** not attempted again this cycle for lack of time; carried forward.

**Next cycle's pointer (due 109th cycle):** the round-robin's rows not touched in the last two slices, now the most stale: IMO Media Centre (last checked 22nd), UKMTO direct retry (20th), JMIC/MSCIO (24th, keep trying the search-for-a-PDF route), MARAD (24th), US Treasury (18th — now the most stale in the official/government group), and CENTCOM (19th). Also outstanding, carried forward: the Fox News video/transcript-section check, the SPA/WAM permalink search (a news-aggregator route is tested-and-failed for KUNA specifically; still worth trying on SPA/WAM), and Insurance Journal's un-opened 23 December Hormuz LNG-tanker item (flagged above as a fresh lead). Whoever runs the 109th cycle: poll the stale slice regardless of that day's headlines, then set the next slice and update this section in place.

**Weekly goal check (week of 2026-12-20, closing this cycle).** New source found: met (Insurance Journal). 1-3 posts/day cadence: met (3 today, all multi-sourced or directly read against primary quotes, no padding). Continuous-challenge deep audit: done this cycle (see `newsroom-log.md`'s 2026-12-25 entry) after four consecutive misses (22, 23, 24 Dec) — audited today's 12-vessel-tally post and found the same Oman gap first flagged 2026-12-17 recurring: Oman's own state news agency (ONA, re-checked live this cycle) carries nothing on the Shinas or Sohar incidents named in its own waters in today's post, despite both being cited via Shafaq/gCaptain.

**Proposed process change this cycle (per "Being challenged"):** the continuous-challenge deep-audit-of-one-post item was skipped for three consecutive cycles (22, 23, 24 Dec) before this cycle picked it back up, while cycle time went to breaking stories and new-source search instead. The same failure mode this registry already named and fixed once for the registry-rotation pointer (99th cycle, "update the pointer in place... hard requirement") is recurring for this other weekly item: a good practice that isn't tracked with its own explicit "last done" pointer quietly decays under daily pressure. Recommend treating the continuous-challenge audit the same way as the round-robin slice: track its own "last done" date in this log explicitly every cycle (not just when someone remembers to flag it missing), and treat a second consecutive miss, not a fourth, as the trigger to actually do it that cycle before anything else. Evidence: the rotation pointer has not been missed once since the hard-requirement proposal was adopted (99th cycle onward); the audit, with no equivalent discipline, was missed three times running before this cycle.

## 2026-12-26 (109th cycle, 16th dispatch)

**Task this cycle:** poll the stale slice named at the end of the 108th
cycle's entry (IMO Media Centre, UKMTO direct retry, JMIC/MSCIO, MARAD,
US Treasury, CENTCOM); also the carried-forward leads (the Fox News
video/transcript-section route, the SPA/WAM permalink search, and
Insurance Journal's un-opened 23 December Hormuz LNG-tanker item); seek
at least one new source; check for developments since 25 December and
draft 1-3 posts if the material supports it.

**Registry slice polled, full detail in each row above.** IMO Media
Centre: open, no new briefing since the already-logged 21 Dec item.
UKMTO direct: still HTTP 403, fourth confirmed attempt. JMIC/MSCIO:
homepage unchanged, but search surfaced press coverage (Gulf News, 20
Dec) of JMIC's "Update 124" citing a UKMTO assessment for 10-16 Dec
(174 corroborated crossings) — flagged to Research as a possible
sighting of the overdue 20th UKMTO weekly report's data (see
`newsroom-log.md` and `signal-log.md`). MARAD: still HTTP 403,
unchanged. US Treasury: re-polled (now the most stale in its group),
10 releases listed 15-23 Dec, none Iran/oil-sanctions related. CENTCOM:
still HTTP 403 direct; Fox News search surfaced CENTCOM's own Dec-20
figures (174 redirected/7 disabled/122 humanitarian) via a dated
article, consistent with — not contradicting — this blog's existing
22 December post; the standing 300+/15+ Maritime Executive photo-caption
figure still couldn't be re-located or reconciled.

**Fox News video/transcript check: superseded by a working alternative.**
The video/transcript-section route itself wasn't tried directly, but a
direct article-URL fetch (found via search) surfaced genuinely
Hormuz/Iran-blockade-relevant, dated, attributed content for the first
time — **Fox News moved from Candidates to Active sources this cycle.**

**SPA/WAM permalink search: retried, still mostly unproductive.** SPA:
fourth consecutive cycle with no usable `spa.gov.sa` permalink found.
WAM: one genuine `wam.ae` article URL surfaced this time, but dated July
2026, not current — the fix-idea works in principle but hasn't yet
found anything timely.

**Insurance Journal's 23 December LNG-tanker lead: opened and used.**
Read Bloomberg's full "Two LNG Tanker Attacks Near Hormuz Jolt European
Gas Market" piece directly — closes this lead, used in today's second
post.

**New sources added: Times of Oman** (Oman, independent media — opens
directly, no Hormuz content at check time, but a genuinely independent
Omani voice distinct from ONA) and **LNG Prime** (Singapore, LNG-specific
trade press — opens directly, used today for the Khor Fakkan incident).
Both logged above with full detail.

**What's new since 25 December, found via Press TV, Shafaq News,
gCaptain, Dawn, LNG Prime and Insurance Journal rather than the
stale-row slice alone.** Iran's Army entered the running tanker-tally
dispute for the first time this cycle: Shafaq News, citing Mehr News
Agency, reported a 14-tankers-in-72-hours figure attributed to the
Army's public relations office (25 Dec), while Press TV's own two 25
December articles gave two further, mutually inconsistent breakdowns
across the Navy, IRGC Navy and Army. UKMTO separately reported, per
Shafaq, a new strike off Jubail on Saudi Arabia's Gulf coast (25 Dec) —
a different stretch of coastline from this month's other incidents, with
no Saudi government response found. Separately, a Bloomberg report
(via Insurance Journal) tied the 22 December Khor Fakkan and Al Shamal
LNG strikes to a measurable European gas-futures reaction, the first
time this blog has covered a market-price consequence rather than just
the incidents themselves.

**Two posts drafted**, written directly to `site/news/`:
1. `2026-12-26-iran-army-navy-irgc-diverge-tanker-tally-jubail-strike.html`
2. `2026-12-26-twin-lng-tanker-strikes-european-gas-market.html`

Both had `site/news/index.html`, `site/news/feed.xml` and
`site/sitemap.xml` updated in the same cycle, and
`python3 scripts/update_latest_news.py` was run, moving the homepage's
"Latest news" line to the newer of today's two posts. **Drafted on
branch `newsroom-2026-12-26-draft`, not merged to main** — pending CEO
rubric review, per this cycle's brief (the CEO normally merges
Newsroom's direct-to-`site/news/` commits after review; this cycle
specifically asked for a branch rather than a main-branch commit).

**Facts handed to Research:** see `signal-log.md`'s 2026-12-26 "Newsroom
contribution" entry — the Army/Navy/IRGC Navy tanker tallies, the Jubail
strike, the JMIC Update 124/UKMTO 10-16 Dec figures (flagged specifically
as a possible sighting of the overdue 20th weekly report), and the
European gas-futures figures (flagged as a market-cost signal, not a flow
proxy).

**Spend:** $0. No logins, paywalls or CAPTCHAs circumvented.

**Weekly goal check (week of 2026-12-20, closing today).** New source
found: met (Times of Oman, LNG Prime — two, exceeding the one-per-week
goal). 1-3 posts/day cadence: met (2 today, both multi-sourced or
directly read against primary quotes, no padding). Continuous-challenge
deep audit: not repeated this cycle (last done 2026-12-25); per the
"second consecutive miss" rule proposed last cycle, this is only the
first miss since the 25th, so not yet a trigger — worth doing next
cycle regardless to avoid a second miss.

**Proposed process change this cycle (per "Being challenged"):** this is
the third time in a week a US body's own reported figures have failed to
reconcile across outlets on the same day (CENTCOM's 174/7 vs 300+/15+;
Iran's Navy/IRGC Navy 12-vessel split on the 24th; now Iran's Navy/IRGC
Navy/Army three-way split on the 25th, plus a fourth unreconciled
72-hour figure from Shafaq/Mehr). Recommend the registry formalize the
per-claimant running tally proposed in the 107th cycle's entry (a dated
table of each body's own figures, by claimant, in `signal-log.md` or a
new registry section) now that a third Iranian military branch (the
Army) has entered the pattern — the observation is now frequent and
clear enough that a structured table would save real time re-deriving
it from scratch each post, and would let future posts cite "the Nth
unreconciled figure from this claimant this month" with a citation
trail rather than a fresh ad hoc comparison.

**Next cycle's pointer (due 110th cycle):** the round-robin's rows not
touched in the last two slices, now the most stale: Saudi Aramco News &
Media, Xinhua English, Korea Herald, Lloyd's List/S&P Global/Sabq/
Intellinews (five-plus consecutive 403s each; consider whether the
four-week unproductive-source pruning rule should start applying to any
of these), and Al Jazeera Arabic. Also outstanding: the WAM permalink
search (now partially working — worth trying again for a *current*
article, not just confirming the route exists), the per-claimant tally
table proposed above, and watching whether Iran's Army keeps giving its
own independent tanker-fire figures or this was a one-off. Whoever runs
the 110th cycle: poll the stale slice regardless of that day's
headlines, then set the next slice and update this section in place.

## Active sources

| Name | URL | Country | Language | Kind | Perspective / affiliation | Access | Polling | Last checked | Last useful item | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| International Maritime Organization (IMO) — Media Centre | https://www.imo.org/en/MediaCentre/PressBriefings/Pages/Default.aspx | International (UN specialized agency, HQ London) | English | Maritime authority / official | UN body; publishes press briefings and Secretary-General statements | Open — fetched directly, full briefing list readable, no login | Daily | 2026-12-26 | Re-polled (round-robin slice, 2026-12-26): no new briefing since the 21 Dec MSC 112 item already logged — list unchanged (newest is still 21 Dec; next-newest 14 Dec Bravery Awards items). No Hormuz-specific content beyond what's already cited. | Primary official voice; this cycle's check is a good example of the "extract the literal href from the index, don't guess the article URL" pattern working cleanly for this source. A secondary outlet's cited IMO figure should still be checked against this page directly before being treated as IMO's own statement. |
| UK Maritime Trade Operations (UKMTO) | https://ukmto.org/ (also https://www.ukmto.org/) | UK (Royal Navy-linked operations centre, Dubai office) | English | Maritime authority | The standing authority for Gulf/Indian Ocean shipping advisories and threat-level calls | **Still blocked** — `ukmto.org` direct retry 2026-12-26 again returned HTTP 403 (same signature, fourth confirmed attempt since 2026-12-11) | Daily (via secondary route below) | 2026-12-26 | n/a direct; via secondary outlets this cycle (Shafaq News, Dawn, gCaptain, LNG Prime), UKMTO reported fresh strikes off Khor Fakkan (UAE, 22 Dec) and Jubail (Saudi Arabia, 25 Dec) — see today's two posts | Re-polled (round-robin slice, 2026-12-26): unchanged, fourth straight HTTP 403 on this exact path. The single most load-bearing maritime source for this blog and still can't be fetched directly. Work through JMIC/MSCIO-hosted PDFs (below) and news outlets that quote UKMTO advisories verbatim (Dawn, Gulf News, gCaptain, LNG Prime, Shafaq News, Al Jazeera all do this routinely) — attribute to "UKMTO, cited by [outlet]" when read that way, not as if read on ukmto.org. |
| JMIC (Joint Maritime Information Center) / EU Mercury-MSCIO | https://mscio.eu/ | EU (European External Action Service; coordinates with EUNAVFOR and UKMTO) | English | Maritime authority | EU maritime-security coordination body; co-publishes JMIC Advisory Notes with UKMTO | Partial — homepage open, product list visible; individual Advisory Note PDFs are reachable at found URLs (e.g. `mscio.eu/media/documents/...pdf`) via search, not by browsing; a "Private Portal"/Mercury is restricted to military/law-enforcement | Weekly | 2026-12-26 | Re-polled (round-robin slice, 2026-12-26): homepage still unchanged, no dated document content browsable. Separately found via search this cycle: press coverage (Gulf News, 20 Dec) of JMIC's "Update 124" citing a UKMTO assessment for 10-16 Dec (174 corroborated crossings, ~80% below pre-conflict) — the primary PDF itself was not located, only secondhand press citation; flagged to Research as a possible sighting of the overdue 20th UKMTO weekly report's underlying data (see newsroom-log.md). | Best available secondary route into UKMTO/JMIC content given UKMTO's own site is blocked, but only via search-found PDF URLs, not by browsing the homepage. PDFs are primary documents once found — cite them directly, don't re-host. |
| US Maritime Administration (MARAD) | https://www.maritime.dot.gov/msci/alerts | US | English | Maritime authority / official | US DOT agency; issues Maritime Security Communications with Industry (MSCI) advisories | Blocked — HTTP 403 on direct fetch | Weekly retry | 2026-12-26 | Re-polled (round-robin slice, 2026-12-26): bare domain `https://www.maritime.dot.gov/` also retried — still HTTP 403, unchanged since 2026-12-11/-12/-24. | Still a genuine access block on every path tried; no change in signature across four tested cycles. |
| US Department of the Treasury — Press Releases | https://home.treasury.gov/news/press-releases | US | English | Official / government statement | US government; sanctions-enforcement actions on Iranian oil trade | Open — fetched directly, full list of Dec 2026 releases readable | Daily | 2026-12-26 | Re-polled (round-robin slice, 2026-12-26, now the most stale in this group): 10 releases listed, 15-23 Dec 2026 — none about Iran oil sanctions or shipping networks (closest: a GENIUS Act rule, IRS/whistleblower items, a Bahamian drug-trafficking sanctions action, and three bilateral meeting readouts). No Iran-sanctions release since the 8 Dec item already logged. | Primary source for sanctions announcements; still headline-list level in this fetch — open an individual release page before citing its substantive claims. |
| US Central Command (CENTCOM) | https://www.centcom.mil/MEDIA/PRESS-RELEASES/ | US | English | Official / government statement (military) | US military; statements on naval escorts, transits, strikes | Blocked — HTTP 403 | Weekly retry | 2026-12-26 | Re-polled (round-robin slice, 2026-12-26): still HTTP 403, unchanged. Separately found via search this cycle: Fox News (US, 20 Dec, bylined Emma Bussey) reported CENTCOM's own Dec-20 figures of 174 vessels redirected, 7 disabled and 122 allowed through for humanitarian reasons — consistent with, not contradicting, the 174/7 figure this blog already reported via Al Jazeera in its 22 December post; the earlier 300+/15+ figure (sourced only to a Maritime Executive photo caption, 17 Dec) still could not be re-located or reconciled this cycle. | Could not confirm CENTCOM's own figures by direct fetch; the running tally (58→61→78→129→170→174/175→8-disabled) read across outlets this cycle looks like a plausible steady climb, which makes the single 300+/15+ outlier look more likely to be a miscite than a genuine CENTCOM figure — flagged as a hypothesis, not a verdict. |
| Al Jazeera English | https://www.aljazeera.com/ (also `/where/iran/`) | Qatar | English | State-funded media (editorially separate, Qatar government-funded) | Pan-Arab international broadcaster | Open — fetched directly, headlines readable, no login wall; individual article URLs (extracted as literal hrefs from the index page) also open directly | Daily | 2026-12-24 | "Iran war live: Iran says 4 tankers on fire in Strait of Hormuz, US drone downed near Qeshm" (23 Dec liveblog headline, used in today's post as independent corroboration that Iran made this specific claim — matching the IRGC Navy's count via Press TV, not the regular Navy's higher count); "Are the US and Israel shifting strategy in the war on Iran?" (23 Dec explainer, not used). | Re-polled 2026-12-24 with an explicit literal-href prompt (standing practice). |
| Al Jazeera Arabic | https://www.aljazeera.net/ | Qatar | Arabic | State-funded media | Same ownership as above, Arabic edition | Open — fetched directly, full Arabic homepage readable | Daily | 2026-12-16 | Live-coverage headline (our translation): "Iran orders its forces to break the blockade; Trump again hints at striking [location]" (16 Dec 2026); video on rising maritime incidents in the Strait of Hormuz (15 Dec 2026) | Use for Arabic-language framing and short quoted statements; mark any translated quote "(our translation)" per the editorial rule. Re-polled 2026-12-16 (round-robin slice), consistent with its 2026-12-11 access. |
| Arab News | https://www.arabnews.com/ | Saudi Arabia | English | Independent/private media (Saudi Research & Media Group, close to the Saudi state) | Saudi-aligned English-language daily | Open — fetched directly, headlines and short excerpts readable | Daily | 2026-12-16 | "Drone hits tanker near Iraq's Basra oil port, officials say" (Reuters via Arab News, 15 Dec 2026, 20:23 UTC — read directly at its own article URL, not just the index); "Iran taking concrete steps to break US blockade, top security official Rezaei says" (Reuters, 15 Dec 2026) | Re-polled 2026-12-16 (round-robin slice); supplied today's Basra drone-strike post. Useful route to Reuters wire copy given Reuters' own site is an outright fetch failure (see Candidates table). |
| Saudi Press Agency (SPA) | https://www.spa.gov.sa/en | Saudi Arabia | English/Arabic | Official state media | Saudi Arabia's official state news agency | Partial — page fetched but is a JS-rendered shell; only the title ("The official Saudi Press Agency") came back in this tool, no article text | Weekly (retry fetching individual article URLs, not the homepage) | 2026-12-26 | n/a this check | 2026-12-26 retry: searched again for an `spa.gov.sa` article permalink (`site:spa.gov.sa Iran OR Hormuz OR tanker`) — still returned only third-party outlets (Al Jazeera, Asharq Al-Awsat, Arab News, Marine Link, etc.) citing or reporting on SPA/Saudi government statements, no actual `spa.gov.sa` article URL surfaced, so the homepage was not re-fetched. Fourth consecutive cycle this exact fix-idea has failed to find a usable permalink. | No Saudi state-media voice directly reachable on the 25 Dec Jubail incident either (see today's post); this remains the registry's clearest Gulf-producer access gap. |
| Emirates News Agency (WAM) | https://wam.ae/en | UAE | English/Arabic | Official state media | UAE's official state news agency | Partial — page fetched but returned only the Arabic title despite the `/en` path; likely JS-rendered or redirecting silently | Weekly (same fix as SPA — try article permalinks) | 2026-12-26 | n/a this check | 2026-12-26 retry: same permalink search as SPA (`site:wam.ae Hormuz OR tanker OR Iran`) — surfaced one genuine `wam.ae` article URL this time (a July 2026 condemnation of an attack on the Saudi tanker Wedyan), but nothing newer; the rest of the results were third-party outlets (Al Jazeera, Khaleej Times, aawsat) reporting on WAM statements, not WAM's own pages. Same open fix-idea as SPA, now partially working (one old permalink found) but not for current content. | |
| Gulf News | https://gulfnews.com/ | UAE | English | Independent media | Dubai-based English daily, UAE's largest circulation English paper | Open — fetched directly, headlines readable | Daily | 2026-12-17 | "'Unknown projectile' strikes tanker near Oman as Hormuz tensions persist" (updated 14 Dec 2026, read directly at its own article URL, UKMTO advisory 241-26, 11nm NE of Limah, Oman, 0005 UTC) — used in today's post | Continues to be a reliable direct route to UKMTO advisory text. Used directly in the 2026-12-16 CENTCOM/mine-claims post and today's Nakilat/UKMTO post. |
| Khaleej Times | https://www.khaleejtimes.com/ | UAE | English | Independent media | UAE English daily (Galadari Printing and Publishing) | Open — fetched directly, headlines readable | Daily | 2026-12-18 | "Iran army says shot down US drone off Qeshm Island" (17 Dec 2026, live-blog headline); "Attack on Saudi power plant causes disruption to some customers; no casualties" (17 Dec 2026) — neither opened past the headline, not used today | Re-polled 2026-12-18; no tanker/blockade-specific headline on the homepage itself at check time, only live-blog entries not opened. |
| The Peninsula (Qatar) | https://thepeninsulaqatar.com/ | Qatar | English | Independent/private media | Qatari English-language daily | Open — fetched directly, headlines with dates readable | Daily | 2026-12-18 | "Oil prices rise, Brent crude hits $87.99 a barrel" (17 Dec 2026); no Nakilat/Al Kharsaah/Hormuz-attack item at check time, despite checking specifically for it | Re-polled 2026-12-18; its silence on the Al Kharsaah/Lilac/eight-tanker stories (all covered elsewhere) is itself worth noting, not treated as evidence either way. |
| gCaptain | https://gcaptain.com/ | US | English | Industry / trade press (maritime) | Maritime and offshore operational news | Open — fetched directly, headlines and summaries readable; subscription prompts present but don't block headline reading | Daily | 2026-12-26 | "LNG Tanker Set Ablaze as Fresh Attacks Rock Middle East Shipping" (22 Dec, Mike Schuler, read directly, used in today's LNG/gas-market post) — reports seven vessels struck since 20 Dec across the UAE, Jizan, Iraq, Hormuz and Oman, a running industry-press tally distinct from any Iranian or CENTCOM count; homepage re-checked, newest items still dated 24 Dec at check time | Re-polled 2026-12-26 (round-robin slice). | |
| Dawn | https://www.dawn.com/ | Pakistan | English | Independent media | Pakistan's leading English-language daily | Open — fetched directly | Weekly | 2026-12-26 | "LNG tanker struck by unknown projectile off UAE's Khor Fakkan, UKMTO says" (22 Dec, read directly via its own article URL, not the live-blog): UKMTO advisory, fire extinguished, crew accounted for, vessel not named — used in today's LNG/gas-market post | Re-polled off its normal weekly slot while chasing the Khor Fakkan item; a clean, specific-article-URL read this time, unlike the 18 Dec live-blog check which needed a second call to finish. |
| LNG Prime | https://lngprime.com/ | Singapore | English | Industry / trade press (LNG-specific, distinct from general maritime trade press) | Specialist LNG shipping and markets news site | **Open — fetched directly 2026-12-26** via a specific article URL, full text readable, no login wall | Weekly | 2026-12-26 | "UKMTO reports LNG carrier incident off UAE" (22 Dec, read directly): UKMTO reported the Khor Fakkan strike; no vessel name or attribution given — used in today's LNG/gas-market post | **New source.** First LNG-specific trade-press voice in the registry, a narrower kind than gCaptain/MarineLink's general maritime coverage; relevant given this month's run of LNG-carrier incidents (Umm Slal, Al Kharsaah, Al Shamal, the unnamed Khor Fakkan carrier) and their market-price angle. |
| Splash247 | https://splash247.com/ | Singapore (Asia Shipping Media) | English | Industry / trade press (maritime) | Shipping/offshore industry news | **Partial** — homepage still opens directly with dated headlines (confirmed again 2026-12-20); a specific article URL guessed from a homepage headline ("Eight tankers hit as Iran escalates Hormuz campaign") returned HTTP 403, and the matching real article found via search ("Iran claims seven vessels hit in new wave of Hormuz attacks") also returned 403 on direct fetch — **individual Splash247 articles are blocked even though the homepage isn't**, a new, narrower finding this cycle | Daily | 2026-12-20 | Homepage headline "Eight tankers hit as Iran escalates Hormuz campaign" (18 Dec 2026) and "Splash Wrap: A dangerous end to a tumultuous year" (18 Dec), both headline-only | Treat as headline-level access only, like Nikkei Asia — cite the headline/date but verify article content via a different outlet before using Splash247-specific claims in a post. |
| Hellenic Shipping News | https://www.hellenicshippingnews.com/ | Greece | English | Industry / trade press (aggregator) | Aggregates wire and third-party shipping news | Open — fetched directly, headlines readable (confirmed again 2026-12-20) | Weekly | 2026-12-20 | 19 Dec 2026 page: "Goldman Sachs predicts oil shipping costs will remain high amid U.S.-Iran war"; "Beyond the Pipeline: Fujairah's Observed Crude Loadings Reach 4-5 Times Pipeline Capacity"; no headline naming the Strait of Hormuz itself at check time | **Caution unchanged**: it re-publishes other outlets' wire content. When citing, attribute to the original source if named, not to Hellenic Shipping News itself, to avoid the no-copy rule biting on a syndication layer. |
| MarineLink | https://www.marinelink.com/ | US | English | Industry / trade press (maritime) | Maritime Activity Reports Inc. | Open — fetched directly, dated headlines readable (confirmed again 2026-12-20, after one timed-out attempt that succeeded on retry) | Daily | 2026-12-20 | "LNG Tanker Hit in Hormuz as Iran Reports Two Tanker Mine Strikes" (15 Dec 2026, cites UKMTO directly on the 14 Dec LNG-tanker strike); "Two Oil Tankers Struck Near Basra Port, Third Targeted" (16 Dec); "Four intruders board a bulk carrier off Yemen, UKMTO says" (16 Dec) | Decent sanctions/shipping crossover coverage; also a working secondary route to UKMTO advisory text, same as Gulf News. |
| PortNews | https://en.portnews.ru/ | Russia | English | Industry / trade press (maritime) | IAA PortNews, Russian maritime trade outlet, English edition | Open — fetched directly, headlines readable | Weekly | 2026-12-19 | Re-polled (round-robin slice, 2026-12-19): all 15 visible headlines dated 18 Dec, general shipping/port-industry news (ship sales, port expansions, container volumes); no Strait of Hormuz, tanker-attack or Middle East-conflict item at check time. The 15 Dec "30 supertankers out of service" lead flagged last cycle was not followed up this cycle (no longer on the front page) — still unconfirmed, not used. | Thin on this beat most cycles; keep on weekly cadence. |
| Kpler (company blog) | https://www.kpler.com/blog | France/Luxembourg | English | Industry / market participant (commodity & vessel-tracking analytics) | Commercial data vendor; publishes free analysis pieces, sells the underlying terminal data | Open — fetched a specific post directly; full article text readable, only the live terminal/weekly-transit dataset itself is paywalled | Weekly | 2026-12-19 | "Strait of Hormuz crossings drop 70% as tanker traffic shifts almost entirely to the Iranian route" (23 Jul 2026, bylined Reid I'Anson): daily transits ~45→~13 after conflict resumed, ~90% of crossings on the Iranian route by late July. **2026-12-19 (round-robin slice)**: blog index re-polled, listing 101 post titles/dates; one new, not-yet-opened, potentially relevant post flagged: "Mideast Gulf freight: A correction, not a collapse" (14 Dec 2026) — titles only confirmed, body not read this cycle. **2026-12-20: that post opened directly** — full text readable (bylined Matt Wright and Panagiotis Krontiras): MEG-China VLCC freight fell to $22.31/bbl, down $6.50/bbl in the week, lowest since 9 Sep; Hormuz crude clearance averaged 7.5 Mb/d in the week to 12 Dec, roughly half the pre-war 13.5 Mb/d; the VLCC shuttle fleet grew from ~30 vessels in June to 100+; Ras Tanura loadings fell to 1.8-2.5 Mb/d from 4+ Mb/d. Not yet used in a post this cycle; flagged for Research as a dated quantitative figure distinct from UKMTO's transit counts. | Cite Kpler's own stated figures and methodology, never re-host or repackage the underlying dataset (tier-2 cite-don't-copy rule). Useful as a named quantitative voice distinct from UKMTO/JMIC, now with a directly-read, dated Hormuz-clearance figure (7.5 Mb/d, week to 12 Dec). |
| Maritime Executive | https://www.maritime-executive.com/ | US | English | Industry / trade press (maritime) | Maritime news magazine | Open — fetched directly, category/headline list readable, no login wall found; **2026-12-19: specific article URLs opened directly for the first time, also open, no paywall** | Daily | 2026-12-19 | "Iran Asserts to IMO That US Blockade Is Unlawful and Endangers Safety" (17 Dec, 15:43 GMT, read directly); "Photos: Tanker is Drifting off Djibouti as Firefight Continues" (18 Dec, 18:09, read directly, revises the *Lilac*'s earlier-reported sinking); "Product Tanker Burns After Suspected Drone-Boat Attack in Strait of Hormuz" (14 Dec, 21:10, read directly, names the tanker *Acers* via satellite/OSINT analysts); "Iranian Attacks on Shipping Hit Record Levels" (17 Dec, 23:29, read directly, a loosely-attributed "14 ships in three days" claim) | **Now a genuinely useful direct source, not just headline-level** — opening specific article URLs (not just the index) worked cleanly, unlike the 2026-12-11 check. Good source for named-vessel identification via OSINT/satellite analysts distinct from UKMTO's practice of withholding names; attribute reliability-graded claims carefully, several of its figures are single-sourced to unnamed consultancies or social-media accounts. |
| Saudi Aramco — News & Media | https://www.aramco.com/en/news-media | Saudi Arabia | English (+ Arabic, Chinese, Japanese, Korean, Polish editions linked) | Official / industry (state oil company statements) | Saudi Arabia's national oil company | Open — fetched directly, release list readable | Weekly | 2026-12-25 | Re-polled (round-robin slice, 2026-12-25): four headlines listed (25 Nov Shaheen Project, 3 Nov 3Q26 results, 1 Nov HUMAIN transaction, 24 Aug France partnership), unchanged content, no Hormuz/shipping-disruption mention. | Still headline-list level; open an actual release before citing a figure, per the standing note. |
| Global Times | https://www.globaltimes.cn/ | China | English | State-affiliated media | Chinese state-affiliated English-language paper | Open — fetched directly, headlines/summaries readable, no login wall | Weekly | 2026-12-24 | No Hormuz/Gulf-oil/tanker item at check time; closest item is a China-Iraq oilfield gas-to-power story, not Hormuz/Iran/tanker-specific | Re-polled 2026-12-24 (round-robin slice); still the thinnest Hormuz-relevant coverage of any registry source despite China's buyer exposure — five consecutive checks (11, 16, 22, 24 Dec) with nothing Hormuz-specific. |
| Xinhua (English) | https://english.news.cn/ | China | English | State media | China's official state news agency | Open/partial — page loaded with a legacy-browser compatibility notice (in Chinese) but content was readable | Weekly | 2026-12-25 | Re-polled (round-robin slice, 2026-12-25): no Hormuz, Iran, Gulf-oil or tanker-attack headline found; closest items were G20-summit and unrelated Asia-regional stories. | Continues to be the thinnest Hormuz-relevant coverage of any registry source — same standing note as Global Times. |
| Nikkei Asia | https://asia.nikkei.com/ | Japan | English | Independent media (business/finance) | Japanese business publisher, Asia-wide coverage | **Still partial** — 2026-12-23 retry via WebSearch for a specific December Hormuz/Iran article (not just the homepage, per the standing instruction) again found no Nikkei Asia article at all in results from that or several related queries; the meter itself was not tested this cycle because no specific article URL could be found to test it against | Weekly | 2026-12-23 | No Nikkei Asia item found on Hormuz/Iran/Japan-energy-imports at any point in December 2026, across five separate cycles of trying | **Fifth consecutive cycle without a usable Nikkei Asia item — now meets the standing deprioritization threshold named 2026-12-20.** Recommend moving to monthly retry (see "Standing blocks") and redirecting cycle time to Kyodo/NHK World retries or another Japan-angle route; flagged for CEO confirmation, not actioned unilaterally. |
| The Korea Herald | https://www.koreaherald.com/ | South Korea | English | Independent media | Seoul-based English daily (Herald Corporation) | Open — fetched directly, section/headline list readable (confirmed again 2026-12-25) | Weekly | 2026-12-25 | No Gulf/Hormuz/oil item at check time (page has no visible dates in this fetch) | Korea's own buyer-side coverage stays thin — fifth consecutive negative check (11, 13, 20, 23, 25 Dec). The Korea Times' import-dependency figures remain the better Korean-voice source for now. |
| Iran International | https://www.iranintl.com/en | UK (London-headquartered; widely reported as funded via Saudi-linked investors) | English (+ Arabic, Persian editions) | Independent media, explicitly **not** Iranian state media — widely described as opposition-aligned/anti-government in its editorial stance | Open — fetched directly, full headline list with sourcing readable | Daily | 2026-12-18 | "US-sanctioned Iran-linked oil tanker exits Strait of Hormuz" (Bloomberg-sourced, ~17 Dec); "Iran widens attacks on shipping as regional oil exports prove resilient" (~17 Dec); "Iran's economy shrinks 10.8% in six months amid war" (~18 Dec, attributed mainly to falling oil production/exports) — none opened past the headline/summary level this check, not used as direct citations today | Re-polled 2026-12-18 (dates inferred from URL codes, page shows no visible dates — a standing access quirk of this site). Important counterweight to Iranian state media. Label its affiliation plainly every time it's cited, exactly as state media is labelled. |
| Press TV | https://www.presstv.co.uk/ | Iran (state broadcaster, English edition; note: `.co.uk` domain, not `.ir`) | English | State media (official broadcaster) | Iran's state English-language broadcaster, IRGC/government-aligned framing | **Open — fetched directly 2026-12-12**, homepage and at least one full article (`/Detail/...`) readable, dated headlines | Daily | 2026-12-26 | **2026-12-26**: literal hrefs from the homepage surfaced two 25 December articles read directly for today's post — "IRGC: Two violating oil tankers suffer explosions after striking naval mines in Strait of Hormuz" (10:50 GMT, IRGC Navy, two tankers, one east of the strait and one north of Ghanam Island) and "Six oil tankers catch fire in single day after striking naval mines in Persian Gulf" (21:53 GMT, giving a different same-day breakdown across the Navy, IRGC Navy and Army that doesn't cleanly add up). | Continues to be the clearest route to Iran's own military/IRGC/Army framing, and continues to surface internally unreconciled attributions within its own reporting on the same day, not just between Iran's branches and outside sources — now a recurring finding across at least four consecutive days (23-26 Dec). |
| Radio Farda | https://www.radiofarda.com/ | Czech Republic (RFE/RL, funded by the US Congress) | Persian | Independent media (US-government-funded international broadcaster, not Iranian state media) | Persian-language sister service of RFE/RL | Open — fetched directly, full Persian-language homepage readable | Daily | 2026-12-16 | Headlines (our translation, 16 Dec 2026 page, dated "Wednesday, 25 Azar 1405"): an LNG tanker struck by an unidentified projectile in the Strait of Hormuz; Bessent on Gulf oil-output recovery; Saudi Arabia's output cut; analysis of Iran's threat to "break" the US naval blockade; analysis of why Iran attacked a US base in Kuwait | Re-polled 2026-12-16 (round-robin slice). Mark every quote "(our translation)". The Kuwait-base item is a lead worth a fresh search next cycle (no corroborating December-dated report found today; most hits were from the 18 Nov cluster). |
| @UK_MTO (X/Twitter) | https://x.com/UK_MTO | UK | English | Social (official body account) | UKMTO's own account | Blocked direct (retried 2026-12-25 with a `site:x.com UK_MTO December 2026` search; still did not surface an x.com post directly — same dead end, now a sixth confirmed attempt) | Daily via WebSearch, not direct | 2026-12-25 | No December 2026 UK_MTO post found directly; search results instead surfaced secondary aggregator sites (e.g. `warhistory.org`) quoting UKMTO's X posts via their own news coverage, consistent with the standing "search-indexed, not a monitorable feed" finding. The May 2026 Blockade Reminder post (via Dawn) remains the only one ever surfaced as a direct post. | Same body as the UKMTO row above; logged separately because the access mechanism (search-engine indexing, not a monitorable timeline) is genuinely different and worth tracking as its own limitation. Six cycles running with zero usable December content via this route — UKMTO content keeps arriving only via outlets quoting its advisories directly (Gulf News, MarineLink, Al Jazeera, gCaptain, Shafaq News), not via its X account. |
| Iranian officials' X posts (e.g. Ali Larijani) | https://x.com/ (various official handles; no single URL — reached only via search) | Iran | Persian/English/multilingual (officials often post the same statement in several languages) | Social (government officials, not private individuals) | Senior Iranian officials posting in an official capacity | Blocked direct (same x.com access issue as above); reachable only via WebSearch turning up quotes in secondary reporting | As-needed via WebSearch | 2026-12-25 | Retried this cycle (Larijani/Araghchi/Baghaei): no December 2026 X post from any of the three found; one unrelated, undated item attributed to parliament speaker Mohammad Bagher Ghalibaf surfaced and was not used (not independently dated to December). | Only cite when a secondary outlet gives both a verifiable date and a direct quote/translation of the post itself; this is a lead-quality route, not a monitored feed. Officials only, per the "don't amplify private individuals" rule — never a private account. |
| ThePrint | https://theprint.in/ | India | English | Independent media | Indian digital news outlet; carries wire (Bloomberg/ANI) and original reporting | **Open — fetched directly 2026-12-12**, full article text readable, no login wall | Daily | 2026-12-12 | "Talks with Iran among potential options as India looks to secure Hormuz passage for 9 ships" (Bloomberg wire via ThePrint, 9 Jul 2026): Indian MEA statement, Oil Minister Hardeep Singh Puri quote, seafarer casualty figures | **First working Indian source (closes the gap flagged 2026-12-11).** Carries both original India-angle reporting and wire copy; attribute to the original wire service when ThePrint is just a syndication layer, per the Hellenic Shipping News caution above. |
| The Tribune (India) | https://www.tribuneindia.com/ | India | English | Independent media | Chandigarh-based English daily; also runs ANI syndicated copy | **Open — fetched directly 2026-12-12**, full article readable | Daily | 2026-12-12 | "Focus shifts to Strait of Hormuz: India rushes to evacuate 13 flagged ships amid escalating Gulf crisis" (ANI wire via Tribune, 29 May 2026): named quotes from Ministry of Shipping and MEA officials | Second working Indian source. Marks ANI-syndicated content as such; attribute to ANI when the Tribune is only republishing. |
| Oman News Agency (ONA) | https://omannews.gov.om/index.ona?GetLang=en | Oman | English | Official state news agency | Oman's official state news agency | **Open — fetched directly 2026-12-12** via the exact English-link path found last cycle (`index.ona?GetLang=en`); re-confirmed open 2026-12-25 | Weekly | 2026-12-25 | Re-checked 2026-12-25 as this cycle's continuous-challenge audit (prompted by today's Shinas/Sohar incidents, both in Omani waters): no mention of either incident, or of any tanker/tugboat strike, found on the page — domestic/cultural/economic headlines only (25 Dec check). This repeats the same gap first flagged 2026-12-17: Oman's own state voice stays silent on incidents named in its own waters by other outlets. | Closes part of the Oman/Iraq/Bahrain gap flagged 2026-12-11 — Oman now has a working official source, but its silence on incidents in its own waters is now a recurring, specific finding (17, 25 Dec), not a one-off. Iraq (INA) and Bahrain (BNA) remain blocked (see Candidates table). |
| Associated Press of Pakistan (APP) | https://www.app.com.pk/ | Pakistan | English (+ Urdu, Pashto, Sindhi, Balochi, Saraiki, Arabic, Chinese editions) | Official state news agency | Pakistan's official state news agency | **Open — fetched directly 2026-12-12**, headline list with times readable | Weekly | 2026-12-12 | Domestic Pakistani headlines (president's messages, polio campaign, 11 Dec 2026); no Gulf/Hormuz/Iran item at check time | New source this cycle — adds an official/state-media kind for Pakistan alongside Dawn (independent media), and a government voice from a country with seafarers routinely transiting Hormuz. |
| The Korea Times | https://www.koreatimes.co.kr/ | South Korea | English | Independent media | Seoul English daily (Korea Times Corporation) | **Open — fetched directly 2026-12-13**, full article text readable, no login wall | Weekly | 2026-12-13 | "Middle East conflict raises alarm on Korea's oil dependence" (3 Mar 2026, bylined Lee Gyu-lee): named figures on Korea's crude-import mix (Saudi 33.6%, UAE 11.4%, Iraq 10.4%, Kuwait 8.5%) and strategic reserve days | Second working Korean voice alongside Korea Herald; useful for Korea-specific import-dependency figures the Gulf- and Iran-focused sources don't carry. |
| Kuwait Times | https://www.kuwaittimes.com/ | Kuwait | English | Independent media | Kuwait's oldest English-language daily | **Open — fetched directly 2026-12-13**, headlines readable (page cluttered with repeated nav/listings, most headlines undated but inferable from photo-upload paths) | Weekly | 2026-12-13 | Domestic Kuwaiti headlines (Kuwait Airways transit resumption, security campaign, ~11-12 Dec 2026); one wire item on global oil demand citing the "US war against Iran" | **First working Kuwait-specific source of any kind** (KUNA, Kuwait's official agency, remains blocked — see Candidates table). Closes part of the Gulf-producer coverage gap named 2026-12-12 (Iraq, Bahrain, and Kuwait's official agency specifically still lack a working source). |
| Gulf Daily News | https://www.gdnonline.com/ | Bahrain | English | Independent media | Bahrain's oldest English-language daily (Al Hilal Group) | **Open — fetched directly 2026-12-14**, dated headlines readable across sections; some headline/tooltip metadata on the page appeared mismatched | Weekly | 2026-12-14 | "Trade and security 'crucial pillars of Gulf-EU relations'" (14 Dec 2026); "Bahrain stresses maritime security" (13 Dec 2026, no Hormuz-specific detail in the headline) | **First Bahrain-specific independent-media voice** (BNA, Bahrain's official agency, remains blocked — see Candidates table). Closes part of the "second Kuwaiti or Bahraini voice" gap named 2026-12-13. |
| Business Today (India) | https://www.businesstoday.in/ | India | English | Independent media (business press) | Indian business/economy magazine and news site (Living Media/India Today Group) | **Open — fetched directly 2026-12-14**, headlines and summaries readable; large page, dates inferred from URL slugs where not shown in visible text | Weekly | 2026-12-14 | "Markets Next Week: Crude oil, Budget hopes and IPO rush to steer sentiment; what experts say" (13 Dec 2026); past coverage (via search, not yet opened) of Hormuz-specific import-exposure figures for India | **First working Indian business-press source** (ThePrint and Tribune India, both general-interest, were the only working Indian sources before this). Closes the "business-press India" gap named 2026-12-13. |
| Shafaq News | https://shafaq.com/en | Iraq | English | Independent media | Iraqi English-language news site (Rudaw Media Network group) | **Open — fetched directly 2026-12-15**, multiple individual article URLs readable with clean dated metadata (timestamps in UTC), sections for Politics/Security/Economy/Middle East/International | Daily | 2026-12-26 | "Iran: 14 tankers hit naval mines near Hormuz in 72 hours" (25 Dec, 09:28 UTC, citing Mehr News Agency on an Army claim); "UKMTO: Tanker hit off Saudi Arabia's Jubail" (25 Dec, 15:43 UTC, citing UKMTO advisory 270-26); "Iran reports fires on two oil tankers near Hormuz" (25 Dec, 22:43 UTC, IRGC claim plus the Jubail item) — all three read directly and used in today's Army/Navy/IRGC post; also "Qatari LNG carrier hit by unidentified object in Gulf" (22 Dec, 21:51 UTC) re-read and used in today's LNG/gas-market post | Remains the single richest UTC-timestamped Iraq-angle source, and now also the first source this cycle to surface Iran's Army (not just Navy/IRGC Navy) giving its own running tally — a third branch now in the same unreconciled-figures pattern this blog has tracked since 22 Dec. |
| Anadolu Agency (AA) | https://www.aa.com.tr/en/middle-east | Turkey | English (+ Turkish and other editions) | Official state-run wire service | Turkey's state-owned news agency | **Open — fetched directly 2026-12-15**, dated headlines with some dates inferred from image-upload paths where not shown in text | Daily | 2026-12-15 | "British maritime agency reports incident involving tanker in Strait of Hormuz" (14 Dec 2026, no crew injuries/environmental impact per UKMTO); already cited via its `anews.com.tr` mirror in the 2026-12-14 post (UKMTO's 161-transit weekly report) before being formally registered | Adds Turkey as a registry country — relevant given Turkey's own strait (Bosphorus) interest and NATO position, and because its wire copy has already supplied two of this blog's dated UKMTO readings. Label as Turkish state-run wire service every time it's cited, same as any other state media. |
| Qatar News Agency (QNA) | https://www.qna.org.qa/en | Qatar | English (+ Arabic) | Official state news agency | Qatar's official state news agency | **Open — fetched directly 2026-12-16 (twice, independently) and 2026-12-17**, homepage and "LATEST" headline list readable, no login wall | Daily | 2026-12-17 | Domestic/National Day, sports and religious-affairs headlines (15-17 Dec 2026); no Hormuz/tanker/Nakilat item in any direct-fetch pass so far, including a 17 Dec check made specifically to look for the "Al Kharsaah" incident reported elsewhere (see Al Jazeera English row and today's post) — not present on QNA's own listing | **First Qatari official-agency voice in the registry** (Al Jazeera is state-funded but editorially separate; The Peninsula is independent). Closes a real gap: Qatar is a Gulf producer named in GOVERNANCE.md's coverage list and had no official-statement-kind source before today. Its silence on the Al Kharsaah incident is itself a noted gap, not proof the incident didn't happen. |
| France 24 (English) | https://www.france24.com/en/middle-east/ | France | English | State-funded media (French government-funded international broadcaster) | France's international news channel, English edition | **Open — fetched directly 2026-12-17**, headlines and dates readable, no login wall | Weekly | 2026-12-24 | Re-polled (round-robin slice, 2026-12-24): three Iran items (23 Dec Trump/Eisenkot "no immediate plan" pieces x2, 22 Dec Knesset-probe item), none Hormuz/tanker-specific | Still thin on this beat specifically — closes a country gap (France) rather than supplying regular Hormuz detail. |
| Al Masirah (English) | https://english.masirahtv.net/ (redirects from https://english.almasirah.net.ye/) | Yemen | English | State-aligned media (the Houthi movement's own broadcaster; de facto official for Houthi-controlled areas) | Houthi movement (Ansar Allah) | **Open — fetched directly 2026-12-19**, breaking-news ticker and headline list readable, no login wall | Daily (while the *Lilac*/Houthi-suspicion story is live) | 2026-12-19 | Headlines on IRGC mine claims in the Strait of Hormuz (18 Dec, via Iranian state media it is itself citing), Saudi/Yemen strikes and Iran-aligned regional statements; **no mention found of the *Lilac*, Djibouti or the Gulf of Aden** as of the 19 Dec check, despite the Houthis being named as suspects elsewhere | **First Yemeni voice of any kind in the registry.** Closes a real gap given the Houthi movement's direct relevance to Red Sea/Gulf of Aden shipping incidents. Label as Houthi-movement media every time it's cited, same care as Press TV's Iran-state label. |
| Saba News Agency (Aden) | https://www.sabanew.net/ | Yemen | English | Official state news agency (internationally recognised Yemeni government, Aden-based) | Yemen's internationally recognised government (as opposed to the Houthi-controlled rival Saba site, `saba.ye`) | **Open — fetched directly 2026-12-19**, headlines readable across Local/Arab-international/Economy/Sports sections, no login wall; most headlines carry no visible date | Weekly | 2026-12-19 | Domestic and regional headlines (Houthi attacks on Saudi/Yemeni land targets, a Djibouti refugee-camp item involving Yemen's ambassador); **no mention found of the *Lilac* or any Gulf of Aden tanker attack** as of the 19 Dec check | Second Yemeni voice, giving the internationally-recognised-government side distinct from the Houthi-run Al Masirah above — the two should always be labelled as opposing Yemeni authorities, never both just "Yemen." |
| The National | https://www.thenationalnews.com/gulf-news/ | UAE | English | Independent/private media (owned by International Media Investments, a UAE-government-linked holding company; editorially distinct from WAM) | Abu Dhabi-based English-language international-affairs daily | **Open — fetched directly 2026-12-18**, headlines and dates readable, no paywall or login wall blocking content (a "Get news alerts" subscribe popup appears but does not block the page) | Daily | 2026-12-24 | Re-polled (round-robin slice, 2026-12-24): "Brent tops $93 as tanker attacks spread to Iraq's Basra" (22 Dec); "Filipino worker killed in Houthi attack on Saudi port of Jazan" (page-dated 22 Dec, cross-checked via search against Gulf News/Arab News/Sabq, which place the attack itself on 20 Dec and the Saudi Energy Ministry's announcement on 21 Dec — a page/event date discrepancy, noted not resolved); "IRGC claim they struck US Patriot system at Kuwait airbase" (22 Dec, corroborating Al Jazeera/Press TV) | First casualty figure for the Jizan incident (one Filipino worker killed, two injured per Saudi Energy Ministry) found in the registry; handed to Research, not yet its own post (event predates this blog's two Jizan mentions). |
| Cyprus Mail | https://cyprus-mail.com/ | Cyprus | English | Independent media | Cyprus's main English-language daily | **Open — fetched directly 2026-12-20** via a specific article URL (found via search, not the homepage), full text readable with a visible timestamp, no login or paywall | Weekly | 2026-12-20 | "Greek-managed tanker abandoned after second attack in two months" (16 Dec 2026, 09:32): named the tanker *Acers* (IMO 9301902), citing TradeWinds, the American Club, MagicPort, the Black Sea Institute of Strategic Studies, UKMTO and Reuters's account of an IRGC mine claim — used directly in today's Acers post | **New source.** A genuinely useful, detailed, well-attributed route into named-vessel reporting (ownership, flag, P&I insurer, incident history) that goes further than UKMTO's own no-name advisories or most wire coverage. Also relevant given Cyprus-flagged and Cyprus-managed tonnage's exposure to Gulf shipping generally; no Cypriot voice existed in the registry before today. |
| Roya News (English) | https://en.royanews.tv/ | Jordan | English | Independent media | Jordanian broadcaster's English-language news site, covers "Jordan, the Arab world and beyond" | **Open — fetched directly 2026-12-21**, dated and relative-timestamped headlines readable, no login wall | Weekly | 2026-12-22 | Re-polled 2026-12-22 (prompted by the day's Kuwait/Iraq story): "Three Iranian nationals killed in Iraq drone attack: Iran's consulate in Basra" and "Tehran says it can break naval blockade 'whenever we decide'" (both ~21-22 Dec), independently corroborating Al Jazeera's casualty figure for the Iraq strike | **New source, first Jordanian voice of any kind in the registry.** Found specifically because Jordan is one of the five Arab states Iran's foreign ministry has twice (per this blog's 18 and 20 Dec posts) demanded compensation from, and the registry had no way to check Jordan's own media for a response. Petra, Jordan's official state news agency, remains blocked (HTTP 403) — see Candidates. Today's check shows it is also useful as an independent corroboration route for Iran/Iraq-adjacent stories generally, not just the compensation story. |
| DNV | https://www.dnv.com/news/ | Norway | English | Industry / technical standards body (ship classification society) | Independent classification society and certification body; also participates in IMO committee work | **Open — fetched directly 2026-12-22**, dated press-release list readable, no login wall | Weekly | 2026-12-24 | "IMO MSC 112: Regulatory clarity for gas as cargo and fuel" (18 Dec 2026); checked specifically for Hormuz/Iran/war-risk content — none found at check time (list is otherwise vessel-certification and IMO-committee items) | **New source.** First classification-society voice in the registry — a kind distinct from media, data vendors (Kpler) and maritime authorities (UKMTO/JMIC/IMO), relevant given class societies' role in IMO rule-making on maritime-security measures (e.g. MSC 112's counter-drone/ISPS discussion). Re-polled 2026-12-24 (round-robin slice): still no Hormuz-specific item across 19 items reviewed, 23 Nov-18 Dec — worth rechecking when IMO security-rule stories recur. |
| Times of Israel | https://www.timesofisrael.com/ | Israel | English | Independent media | Israeli English-language news site | **Open — fetched directly 2026-12-24**, headlines with relative timestamps readable, no login wall | Weekly | 2026-12-24 | Multiple Iran items (23 Dec): Eisenkot-Trump meeting on Iran "red lines," Hegseth/Carlson dispute over Iran-strike motives, Nvidia-chip-in-Iranian-drones report (NYT-sourced); no Hormuz/Gulf-shipping/tanker item at check time | **New source, first Israeli voice of any kind in the registry.** Closes a real gap given Israel's direct relevance to several stories covered here (Netanyahu/Eisenkot Iran-strike dispute, UAE Security Council referral, Jazan). Label as Israel-based independent media every time it's cited. |
| Insurance Journal | https://www.insurancejournal.com/ | US (Wells Media Group) | English | Industry / trade press (insurance sector, distinct from maritime/shipping trade press) | Property-casualty insurance news site; carries Bloomberg and other wire copy | **Open — fetched directly 2026-12-25**, dated headlines readable, no login wall; a specific article URL also opens directly | Weekly | 2026-12-26 | **2026-12-26**: opened the 23 Dec item flagged last cycle, "Two LNG Tanker Attacks Near Hormuz Jolt European Gas Market" (Bloomberg News wire, bylined Elena Mazneva and Stephen Stapczynski, read directly in full): the 22 Dec Khor Fakkan and Al Shamal LNG strikes, European gas futures up as much as 2.6% to EUR71.94/MWh, Wood Mackenzie's Tom Marzec-Manser and Engie's EnergyScan quoted, Qatar's force-majeure extension to Edison SpA — used in today's LNG/gas-market post, closing out this lead. | First insurance-sector trade-press voice in the registry; this cycle's use shows it also carries general Bloomberg wire copy beyond strictly insurance-angle stories, making it a useful secondary route to Bloomberg's Gulf-shipping coverage specifically. |
| Fox News | https://foxnews.com/ | US | English | Independent media (commercial, widely described as conservative-leaning in editorial stance) | US cable-news network's news site | **Open — fetched directly 2026-12-26** via a specific article URL found through search, no paywall | Weekly | 2026-12-26 | **Moved from Candidates to Active this cycle.** "US Lets 122 Humanitarian Ships Through, Iran Undercutting Tehran's Aid-Blockade Claims" (20 Dec 2026, 8:51pm ET, bylined Emma Bussey, read directly): CENTCOM's own Dec-20 figures (174 vessels redirected, 7 disabled, 122 allowed through for humanitarian reasons), Adm. Brad Cooper's $35bn Iranian lost-oil-sales estimate, Iranian Deputy FM Kazem Gharibabadi's blocked-medicine accusation, and a Bessent/Araghchi exchange on X — used in today's CENTCOM cross-check (see US Central Command's row) | Promoted from a 2026-12-21 near-miss (no Hormuz content found that cycle) once a direct article fetch, found via search rather than browsing the site's category pages, surfaced genuinely relevant, dated, attributed content. The video/transcript-section route itself still wasn't tried directly; this works via ordinary article URLs instead. |
| Times of Oman | https://timesofoman.com/ | Oman | English | Independent media | Omani English-language daily, distinct in kind from Oman News Agency (state agency) and from the still-unreachable Oman Observer | **Open — fetched directly 2026-12-26**, dated headlines readable, no login wall | Weekly | 2026-12-26 | First check: domestic Omani, regional and lifestyle headlines (26 Dec); no Hormuz, Shinas, Sohar or UKMTO item at check time | **New source.** A genuinely independent (non-state) Omani voice, which this registry has lacked — ONA (state agency) is the only working Omani source to date, and this cycle's continuous-challenge audit (25 Dec) again found ONA silent on incidents in its own waters. Times of Oman gives a second, editorially distinct route to check for an Omani perspective on the next Shinas/Sohar/Khor Fakkan-type incident; today's check found nothing, but it's now in weekly rotation. |

## Candidates checked this cycle and rejected or still blocked

Not dropped outright (day one of the registry; the four-week unproductive
rule hasn't had time to apply to anything) — logged here because each was
tried and failed, so the next check doesn't repeat the same dead end without
reason, and can retry with a different approach where one is suggested.

| Name | Country | Kind | What was tried | Result |
|---|---|---|---|---|
| TradeWinds | Norway/UK (NHST) | Industry trade press | `https://www.tradewindsnews.com/` | 302 redirect to an SSO login wall (`nhst.auth.zephr.com`) — paywalled, not fetched. |
| Lloyd's List | UK (Maritime Intelligence/Informa) | Industry trade press | Direct fetch of article URLs found via search (e.g. `LL1158177`). 2026-12-19 retry (round-robin slice): bare homepage `lloydslist.com`. 2026-12-21 retry: bare homepage `lloydslist.com` again. 2026-12-23 retry: bare homepage again. 2026-12-25 retry: bare homepage again | 403 Forbidden, paywalled — already established as a tier-2 constraint in `signal-log.md` (Research has hit this same wall repeatedly; date of publication for at least one article remains unconfirmed after three attempts). 2026-12-19/-21/-23/-25: still HTTP 403 on the homepage itself, unchanged — five consecutive cycles on this exact signature; the site being inaccessible means the flagged holiday-pause risk (weekly-plan `2026-12-13.md`) still can't be confirmed or ruled out directly from here. Note: Research separately re-confirmed this same page open via direct `curl` on 2026-12-23 (`signal-log.md`), so the block is tool- or session-specific, not a confirmed site-wide outage. |
| S&P Global Commodity Insights | US | Industry / market participant (energy data & analysis) | `https://www.spglobal.com/commodity-insights/en/news-research`. 2026-12-19 retry (round-robin slice): `.../news-research/latest-news/oil`. 2026-12-21 retry: same `.../latest-news/oil` URL. 2026-12-23 retry: same URL again. 2026-12-25 retry: same URL again | HTTP 403 (2026-12-11, -19, -21, -23 and -25, same signature, unchanged — five consecutive cycles). |
| Sabq (English) | Saudi Arabia | Independent media | `https://sabq.org/en/article/sunken-tankers-with-no-names-and-no-wreck-locations-maritime-records-contradict` (2026-12-15). 2026-12-19 retry (round-robin slice): bare `sabq.org/en` homepage. 2026-12-21 retry: bare `sabq.org/en` homepage again. 2026-12-23 retry: same bare `/en` homepage again. 2026-12-25 retry: same bare `/en` homepage again | HTTP 403 every time — the article-URL and homepage approaches both fail, a genuine site-wide block rather than a single-URL issue; unchanged on the 2026-12-25 retry, now five consecutive cycles. |
| Intellinews | UK (New Europe/Central Asia/Middle East business-news outlet) | Independent media (business/political news) | 2026-12-15: two specific article URLs, both returned a JS/CAPTCHA interstitial. 2026-12-19 retry (round-robin slice): `https://www.intellinews.com/iran`. 2026-12-21 retry: same `/iran` tag page. 2026-12-23 retry: same `/iran` tag page again. 2026-12-25 retry: same `/iran` tag page again | **New signature (2026-12-19): plain HTTP 403**, not the JS/CAPTCHA challenge page seen 2026-12-15. 2026-12-21/-23/-25: still HTTP 403, unchanged — now four consecutive cycles on this signature. |
| Saba News Agency (Houthi-controlled) | Yemen | Official state news agency (Houthi-controlled rival to the Aden-based agency) | `https://www.saba.ye/en` (2026-12-19) | HTTP 403. The internationally-recognised government's Aden-based `sabanew.net` works and was added to Active sources instead. |
| Petra (Jordan News Agency) | Jordan | Official state news agency | `https://petra.gov.jo/` (bare domain) and `https://petra.gov.jo/Include/InnerPage.jsp?ID=0&lang=en&name=en_news` (English news listing), both tried 2026-12-21 | HTTP 403 on both. Roya News (English), a Jordanian independent broadcaster's news site, works and was added to Active sources instead — see its own row. |
| Jordan Times | Jordan | Independent media | `https://jordantimes.com/` (2026-12-21) | HTTP 403. Not retried with a different path this cycle; Roya News gives a working Jordanian voice regardless. |
| Seatrade Maritime | Singapore/UK (Informa) | Industry / trade press (maritime) | `https://www.seatrade-maritime.com/` (bare homepage) and `https://www.seatrade-maritime.com/security` (section page), both tried 2026-12-25 after the outlet appeared repeatedly in this cycle's web searches as a secondary source on Hormuz/Jizan incidents | HTTP 403 on both. Not added; the registry's existing maritime trade-press coverage (gCaptain, Splash247, MarineLink, Maritime Executive) already covers this kind. |
| Tasnim News Agency | Iran | State/semi-official media | 2026-12-12 retry: `https://www.tasnimnews.ir/en/news/.../amp` (specific article URL, not homepage) and `https://tasnimnews.ir/3768866` (short form); 2026-12-13 retry: same 9 Dec article's AMP URL again; 2026-12-15 retry: a new strategy, an RSS-feed endpoint on a different host (`tasnimnews.com`, not `.ir`) | **Still HTTP 503 on both the homepage domain and individual article URLs**, including the AMP variant — this is a harder block than the UKMTO/SPA/WAM "homepage-shell" pattern; the article-URL fix that worked for Press TV did not work for Tasnim. Its headlines are still reachable via `WebSearch` snippets (used, with that caveat stated, in the 2026-12-12 draft post) but not by direct read. **Third consecutive cycle (11-13) with an identical 503 on the same domain** — treated as a standing block since the 13th. 2026-12-15: the RSS attempt was on a different domain entirely (`tasnimnews.com`) and failed with DNS `ENOTFOUND`, not 503 — a different test, not a clean retry of the known-503 path, so it neither confirms nor breaks that streak on its own terms, but it's one more failed approach. **Moved to monthly retry as of 2026-12-15** (see "Standing blocks" note below) — next scheduled retry ~mid-January 2027, polled passively (via search) in the meantime. |
| Press TV | Iran | State media (English broadcaster) | 2026-12-12 retry: `https://www.presstv.co.uk/` (note: `.co.uk`, not `.ir`) and a specific article URL under `/Detail/...` | **Both now Open — moved to Active sources table.** The `.ir` domain still fails (not retried again today, already established 503 last cycle); the `.co.uk` mirror works cleanly for both the homepage and individual articles. This closes the "no Iranian state media" gap for at least one outlet. |
| IRNA (English) | Iran | Official state news agency | 2026-12-13 retry: searched for and fetched the English subdomain `https://en.irna.ir/` directly (not the bare `.ir` domain). 2026-12-15 retry: `https://en.irna.ir/rss` (RSS-feed endpoint, same host, new strategy). 2026-12-17 retry: `https://en.irna.ir/wp-json/wp/v2/posts?per_page=5` (WP-JSON REST API endpoint, new strategy — a fourth distinct path type after homepage, subdomain and RSS) | **Still HTTP 503** on every path tried, including today's API endpoint — identical signature across homepage, RSS and API paths now. IRNA content still reaches us only as reported by Al Jazeera, citing IRNA, on the 5 Dec tanker-fire claim. **Read as evidence the block is at the network/WAF layer** (rejecting this tool's requests regardless of path), not tied to any specific endpoint — worth considering for the monthly-retry list alongside Tasnim/Yonhap, since the failure signature (503, same host) has now held across 4 consecutive tested cycles (13th, 15th, 17th; not tested 14th/16th) with 4 different path types all failing identically. |
| Fars News Agency | Iran | Semi-official/hardline state-aligned media | 2026-12-13 retry: searched for and fetched `https://english.farsnews.ir/` directly (mirror-domain pattern that worked for Press TV). 2026-12-14 retry: bare domain `https://www.farsnews.ir/` (no `english.` subdomain, as planned). 2026-12-15 retry: `https://www.farsnews.ir/en/rss` (RSS-feed endpoint, new strategy). 2026-12-17 retry: `https://www.farsnews.ir/en/service/rss` (a different RSS path, new strategy — not a repeat of the 15th's exact URL). 2026-12-20 retry: `https://www.farsnews.ir/en` (bare English-section path, a new variant distinct from the bare-domain and both RSS attempts). 2026-12-21 retry: searched (not direct-fetched) for any other working Fars mirror domain, the same strategy that found Press TV's `.co.uk` mirror | 2026-12-13: **DNS resolution failure** on the mirror subdomain. 2026-12-14: bare domain resolves but **still HTTP 503**. 2026-12-15: RSS endpoint on the same bare domain **also HTTP 503**. 2026-12-17: the different RSS path **also HTTP 503**. 2026-12-20: the `/en` section path **also HTTP 503** — fifth distinct approach since the 13th, same signature every time. 2026-12-21: the mirror-domain search surfaced no working Fars mirror at all, only third-party outlets' coverage of Fars's own reporting — sixth distinct approach, still no access route found (five consecutive tested cycles: 14th, 15th, 17th, 20th, 21st). Treated as a standing block; only passive (search-engine) monitoring planned until a genuinely different access route turns up. |
| Mehr News Agency | Iran | Semi-official state-aligned media | 2026-12-13 retry: `https://en.mehrnews.com/` (its documented English address, not a guessed mirror). 2026-12-15 retry: `https://en.mehrnews.com/rss` (RSS-feed endpoint, same host, new strategy). 2026-12-17 retry: `https://en.mehrnews.com/wp-json/wp/v2/posts?per_page=5` (WP-JSON REST API endpoint, new strategy) | **Still HTTP 503** on the page, the RSS endpoint and now the API endpoint — unchanged signature across all three, same read as IRNA above (network/WAF-layer block, not path-specific). |
| The Japan Times | Japan | Independent media | `https://www.japantimes.co.jp/tag/strait-of-hormuz` and `https://www.japantimes.co.jp/` (homepage), both tried 2026-12-17 | **HTTP 402 Payment Required on both** — a hard paywall (not a JS-shell or WAF block); distinct from Nikkei Asia's metered-paywall pattern (Nikkei's homepage itself loads, only full articles are gated). Not retried without a different access path. |
| Kyodo News (English) | Japan | Official/wire service (quasi-public) | `https://english.kyodonews.net/` (2026-12-17, retried unchanged 2026-12-25) | Outright fetch failure, tool-side (`Claude Code is unable to fetch from...`) — not a confirmed site-side block, the same category as the Reuters/AP/BBC/NHK wire-service gap already logged below. Unchanged on the 2026-12-25 retry, now two tested cycles (17th, 25th) with an identical signature. |
| NHK World (English) | Japan | Public broadcaster, official | `https://www3.nhk.or.jp/nhkworld/en/` and `https://www3.nhk.or.jp/nhkworld/en/news/` (2026-12-17); `https://www3.nhk.or.jp/nhkworld/en/news/` retried 2026-12-25 | Outright fetch failure, tool-side, both attempts — same category as Kyodo above, added to the wire-service-gap note below rather than treated as a confirmed site block. Unchanged on the 2026-12-25 retry. |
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
| Kuwait News Agency (KUNA) | Kuwait | Official state news agency | See "Standing blocks" below — **moved to monthly retry 2026-12-24** after an 8th distinct approach (Google News publisher/story route) also failed. Full test history (English/Arabic homepages, guessed article ID, two `site:` search shapes, e.gov.kw KunaReader portal, Google News) preserved there. | Blocked by every method tried across seven-plus cycles; see "Standing blocks." |
| US Maritime Administration (MARAD) | US | Maritime authority / official | 2026-12-12 retry: bare domain `https://www.maritime.dot.gov/` (as planned last cycle, instead of the `/msci/alerts` subpage) | Still HTTP 403 — the bare-domain retry did not help; this one looks like a genuine access block, not a subpage-specific issue. |
| Reuters | US/UK (Thomson Reuters) | International wire service | `https://www.reuters.com/world/middle-east/` | Fetch failure. |
| BBC | UK | International public broadcaster | `https://www.bbc.com/news/topics/c302m85qr2yt` and `https://www.bbc.co.uk/news` | Fetch failure both times. |
| AP News | US | International wire service | `https://apnews.com/hub/strait-of-hormuz` | Fetch failure. |
| **Wire-service/tool-side-failure gap:** Reuters, AP and BBC — arguably the three most widely-relied-on international wires/broadcasters — are all unreachable by direct fetch in this session. **2026-12-17 adds Kyodo News and NHK World (both Japan) to this same category** (outright fetch failures, not HTTP error codes — see their own rows above). Their reporting still reaches us secondhand (Iran International, gCaptain, Splash247 all quote Reuters directly; Al Jazeera and others cover Japan-relevant items), but the blog can't read any of these five first-hand yet. **2026-12-24 retry: Reuters, AP and BBC all re-tested directly — still an outright fetch failure, identical signature, unchanged.** **2026-12-25 retry: Kyodo and NHK World both re-tested directly (the most stale pair per the 107th cycle's pointer) — still an outright fetch failure, identical signature, unchanged.** Worth raising to Build/CEO as a possible tool/network limitation rather than treating as permanent — the pattern (outright failure, not 403/503) is consistent across all five and distinct from every confirmed site-side block in this registry. | | | | |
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
| Nikkei Asia | Japan | Zero usable content found by any method (homepage, section pages, targeted `WebSearch` for a specific article) across five consecutive cycles testing it: 11, 13, 17, 20 and 23 Dec. **CEO-approved move, 106th cycle (2026-12-23)**, per the standing deprioritization threshold named 2026-12-20. | No usable content found (not a hard block — the homepage loads; a metered paywall is the suspected cause, per `rubric`/registry's Splash247-style "headline-level only" note) | ~mid-January 2027 |
| Kuwait News Agency (KUNA) | Kuwait | Zero usable content (JS-shell title only, or outright block/unreadable) by at least eight distinct methods across seven-plus cycles: English homepage, guessed article ID, two `site:` search-query shapes, Arabic homepage/search, the e.gov.kw "KunaReader" government portal (403), and (2026-12-24) a Google News publisher/story-page route. **Newsroom's own call, 107th cycle (2026-12-24)**, per the path-exhaustion precedent the CEO set for IRNA/Mehr (100th cycle) and explicitly extended to KUNA in this cycle's brief. | No usable content by any tested method (JS-shell on the KUNA domain; 403 on the KunaReader mirror; unreadable JS placeholder on the Google News story page) | ~mid-January 2027 |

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
