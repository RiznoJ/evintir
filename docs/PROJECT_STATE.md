# Evintir — Project State

Maintained per CLAUDE.md operating notes. Overwrite stale entries, don't append forever.

## Works now that didn't before
- **Dec 4, 2026 batch (live)**: applied with apply_dec4.py (supersedes apply_dec2.py).
  - Published the Dec 2 batch after a consistency/depth edit: ai-002, lat-001,
    pqc-002, prov-001; 18 updates; December sections in eco-01/03/04 and off-01;
    6 explainers; map +Diraq, +EU Quantum Act; glossary +13; posts p19-p23
    (Canada, Taiwan, Germany, South Korea, Saudi Arabia); Canada + Taiwan on the map.
  - Findability: scripts/build_pages.py generates read/<id>.html for every
    published piece, library.html (search + filters), data/library.json and
    sitemap.xml; .github/workflows/build-pages.yml reruns it on content pushes.
    Map page has a "Latest from Evintir" strip; all pages have a Library tab and
    description/Open Graph tags.
  - Tech Watch: new topics "Combat Aircraft & Air Power" and "Quantum & Advanced
    Computing" (Sandboxx aircraft videos were being filtered out as irrelevant);
    13 curated clusters approved (curated_key field marks them).
  - Next: verify the site in Google Search Console and submit sitemap.xml.
- **Dec 2, 2026 batch (all drafts, localhost only until flipped)**: applied with
  apply_dec2.py.
  - Cryptologic: 4 new entries (ai-002 ARTEX + Canada breach, lat-001 AI lattice
    cryptanalysis, pqc-002 EU Quantum Act + allied PQC dates, prov-001 EU AI
    marking rule, the first Track 7 entry); draft updates on pqc-001, qc-001,
    qn-001, pnt-001, seab-001, kc-001, tel-001, ai-001; "December 2026" sections
    in eco-01, eco-03, eco-04, off-01; 6 explainers (fd-prepos, fd-cable-faults,
    fd-provenance, fd-dod-buys, fd-naming-thieves, fd-patch-window); map +Diraq,
    +EU Quantum Act; glossary +13.
  - Map: Canada and Taiwan added to countries.js and fetch_feeds.py keywords.
    Deep Analysis posts p19-p23 (Canada, Taiwan, Germany, South Korea, Saudi Arabia).
  - Code: index.html and analyst.html hide notes with "draft": true on the live
    site; cryptologic.html also hides draft deep-dive sections, map items/links,
    and sources inside published items.
  - Known limits: Taiwan coat-of-arms filename unconfirmed (badge falls back to
    "TA" if wrong); Canada/Taiwan have no risk history until the feed runs.
  - Not done on purpose: rework of fd-lawful-intercept (would change published
    text); anonymous-only stories (IC OSINT system, Air Force Cloud One, tanker
    probe) left out per the on-record rule.
- **Cryptologic Watch backlog catch-up (2026-11-23)**: every open morning-brief
  item from Nov 11–23, plus 4 stories Evin brought (Google GTIG autonomous
  exploitation, NVIDIA QEC decoder, DeepMind Signal verification, Anduril),
  added as **drafts** (localhost only).
  - 5 new draft entries: pre-001 (France/IRGC Shahid Kaveh sabotage, track 5),
    tel-001 (CISA 2022 SS7 report via EPIC FOIA, track 4), ver-001 (DeepMind
    verifies libsignal, track 1), ai-001 (GTIG exploit_agent, new track 10),
    st-001 (Anduril profile, track 8).
  - 21 dated updates on existing entries (pqc-001 5, qc-001 4, qn-001 2,
    kc-001 4 incl. FaceStealer, seab-001 3, pnt-001 3). Updates on published
    entries carry `"draft": true` and are hidden live.
  - Deep dives eco-01..04 and off-01: new "November 2026" section each.
    Map: +7 nodes. Glossary: +9 terms (SS7, Diameter, Global Title, IPX,
    n-day, formal verification, Lean, IRGC, IDIQ).
  - New track 10 "AI-Enabled Cyber Operations" (`"draft": true`).
  - `cryptologic.html`: `updates` and `tracks` now respect `draft`
    (two one-line filters). Verified: headless render on localhost shows
    18 drafts; simulated live host shows only the 4 published entries.
  - To publish an update on a published entry: remove its `"draft": true`
    and bump the entry's `updated` date.
  - Not done: the 6 suggested evergreen explainers (Tracks 5–8); Track 7
    still has no entry.
- **Cryptologic Watch deep layer (2026-11-06)**: Purpose box at the top of
  `cryptologic.html`; three new page sections below the entries: Foundations
  explainers, Deep dives (two series: The Quantum Ecosystem, Offense &
  Counterintelligence), and an Ecosystem map (v1: grouped directory plus a
  table of documented connections).
  - New `data/cryptologic-ecosystem.json` (6 deep dives + map).
  - `data/cryptologic-tracks.json`: a track's `foundations` may now be a list;
    items with `sections` render as explainer cards (tracks 1, 2, 4: 5 pieces).
  - New entry seab-001 (Fitburg verdict, Nov 5) mapped to the Seabed track.
  - pqc-001: Alice & Bob resource estimate update, with corrected bit-flip
    figures (44 min single qubit; 189–252 min on Helium 2).
  - Glossary +14 terms.
  - **Drafts**: anything with `"draft": true` renders only on localhost and is
    hidden on the live site. All new pieces start as drafts; flip to false
    after review. (Changes old behavior: draft entries used to show live with
    a badge; none existed.)
  - Next: review each draft, then publish; real network-graph version of the map.
- **Cryptologic Watch track layout (2026-11-05)**: `cryptologic.html` now groups
  entries into 9 numbered tracks defined in new `data/cryptologic-tracks.json`
  (track -> entry ids, angle, planned Foundations piece, open question). Track
  cards show freshness: Current (<=21 days), Update due, Stale, or Coverage
  planned. New "Latest across all tracks" strip. Entries can carry an
  `updates` log (dated notes shown at top of card) and an `updated` date.
  - New `data/glossary.json` (30 terms): first use of each term per card gets
    a hover/tap definition with an example. Reusable on other pages.
  - New entry qn-001 (NASA air-to-ground quantum link, Oct 21 flight).
  - kc-001 (Binance) updated: FBI attribution (Oct 31), Binance root cause
    (Nov 3), KCNA denial, new debate section.
  - pqc-001 (CNSA 2.0) updated: NSA Oct 1, 2026 PQC measures / Resource Hub.
  - Weekday morning research brief (scheduled Claude task, 7:37 AM CT) scans
    all 9 tracks and proposes entries; nothing publishes without approval.
  - Known gap: 6 of 9 tracks have no entries yet (shown as Coverage planned).
    Next: HNDL Foundations piece for track 1.
- **Cryptologic Watch tab (2026-10-29)**: new `cryptologic.html` +
  `data/cryptologic.json` (hand-curated). Covers cryptography/PQC,
  cryptanalysis, SIGINT, steganography/covert channels, quantum. Entries
  open to title + bottom line; sections are drop-downs, including "The
  Debate" (competing positions + open question). First entry: CNSA 2.0.
  Future entries ~1/3 the length; other countries' developments go on the
  Situation Map as a layer linking back to this tab.
- **Tech Watch channels (2026-10-29)**: Cappy Army retired (`"active": false`
  in config; skipped by watcher/indexer/clusterer; published items untouched).
  Tracking DARPAtv + Sandboxx.
- **Two Deep Analysis posts (2026-10-29)**: p16 (United States — biology as
  a defense platform: Warhound, HUBBLE, O-Circuit) and p17 (Iran — captured
  Dive-LD and the Pueblo cryptologic lesson).
- **Basemap restored (2026-10-29)**: CARTO `dark_all` began serving
  "API KEY REQUIRED" placeholder tiles, so the situation map showed markers
  over a blank/watermarked background. `index.html` now uses Esri World Dark
  Gray Base + Reference (labels) tiles, no key needed. Markers, clustering,
  data, and China-layer zoom logic untouched.
  - Return check after ~2 months idle: both scheduled workflows
    (`update-feeds.yml`, `techwatch.yml`) kept running in CI the whole time
    (476 bot commits); all data JSON/GeoJSON parses; `node --check` passes.
  - Not yet re-checked: local Tech Watch extraction (yt-dlp version,
    Anthropic API key). Run a single-video test before the next batch.
- **China Strategic Reference Layer — Phase 2** (extends Phase 1, doesn't
  replace it): the strategic panel opened from China's country popup now has
  a Major/All tier toggle, 7 category-filter checkboxes, a live context
  summary, a text search, per-feature "View area on Wen's map" links, mapped
  verification labels, and a theater-level disclaimer — on top of everything
  Phase 1 already did (lazy load, own markerClusterGroup, own hexagon
  markers, Exit).
  - **Dataset expanded** from 14 to 31 features (`data/reference/china.geojson`
    fully replaced with the new set — theater commands, all 6 fleet HQs
    including a new North Sea Fleet, Dalian shipyard, 7 Rocket Force bases
    by number, 5 space/satellite sites, ASF/CSF/ISF, and 4
    cyber/technical-reconnaissance entries). Every feature now carries
    `importance` (major/secondary) and `verification_status`
    (verified/source-reported).
  - **Major/All tier toggle**: radio buttons, defaults to Major (28 of 31
    features); All shows all 31.
  - **7 category filter checkboxes** (Navy, Air, Ground, Rocket,
    Joint/Command, Information/Intelligence, Central/Political-Military),
    all on by default, combine with the tier toggle. Ground and
    Political-Military have styling/checkboxes ready but 0 matching entries
    in the current dataset — by design, not a bug (see "Known limitations").
  - **Context summary** at the top of the panel: curated-site count + a
    per-category breakdown (both recompute live off the actual filtered set,
    never hard-coded), plus China's CURRENT risk/events/analyst-note counts
    — computed once by `index.html` from the existing `DATA`/`NOTES`
    globals (via `window.activateChinaStrategic()`, mirroring the
    `window.cpTab` convention) and handed to the module as a read-only
    display value. `strategic-china.js` never reads `DATA`/`NOTES`/
    `COUNTRIES` itself.
  - **Search**: matches name/branch/category/location substrings against
    the currently-visible (tier+filter-respecting) set, shows up to 8
    results, selecting one uses `markerClusterGroup.zoomToShowLayer()` to
    un-cluster and focus that exact feature and open its popup. Empty
    query hides results; no-match shows an escaped "No matches for ..."
    note.
  - **Popup additions**: verification_status mapped to "Verified" /
    "Source-reported (single public source)"; a `/theater[- ]level/i` regex
    on `short_description` triggers an explicit "approximate theater-level
    area, not a precise facility" note; a "View area on Wen's map ↗" link
    built from that feature's own coordinates (never a specific pin of
    his), validated with the same `safeUrl()` helper as `source_url`.
  - **Panel footer**: small Wen attribution + "thousands more sites" credit
    line, linking to his base map (new tab, `noopener noreferrer`).
  - `china.geojson` load failure still fully non-fatal (re-tested by
    renaming the file again this session) — panel shows the unavailable
    note with no filter/search UI, Exit still works, rest of Evintir
    unaffected.

## Files changed this session
- **Rewrote**: `data/reference/china.geojson` (14 → 31 features, new schema
  fields `importance`/richer `verification_status` usage — same 12-key
  schema as Phase 1, nothing invented beyond what was provided).
- **Rewrote**: `js/strategic-china.js` (Phase 1's fetch/cache/marker/control
  scaffolding kept; added tier+category filter state, live summary/search
  rendering, Wen link + verification-label + theater-level popup additions).
- **Modified**: `index.html` — replaced the Phase 1 legend CSS with the
  Phase 2 panel CSS (summary/toggle/filters/search/credit + a sticky Exit
  button, see below), added `window.activateChinaStrategic()` next to
  `window.cpTab`, changed the popup button's `onclick` to call it.
- **Modified**: `NOTICE.md` (new "China Strategic Reference Layer" section:
  Joseph Wen attribution with title/date-accessed/non-mirror statement, plus
  the institutional source list), `README.md` (new "China Strategic
  Reference Layer" section: what it is, Major/All tiers, Wen attribution,
  explicit "static context, not real-time force disposition" framing
  matching the rest of the doc's honesty conventions).
- `docs/PROJECT_STATE.md` (this file).

## Verification performed (real, not assumed)
- `node --check` on both JS files (extracted index.html's inline script
  separately) — pass. `china.geojson` parses and every feature's property
  keys match the fixed schema — checked programmatically: 31 features, all
  unique ids, categories `{central-command:1, joint-command:2, navy:6,
  air:2, rocket:8, information-intelligence:12}`, importance `{major:28,
  secondary:3}`, verification `{verified:26, source-reported:5}`.
  Regex-scanned every `short_description` for "Strategic Support Force" —
  the two hits are both explicitly historical/lineage framing ("former...
  passed through the... to today's..."), not a reintroduction of SSF as a
  current entity.
- Reused the Chromium install from the Phase 1 session and ran real browser
  automation against `python3 -m http.server`:
  - global map unchanged (0 strategic markers, existing markers/badges
    still render); China popup → Explore Strategic Map still opens the view
  - Major default correctly shows 28; switching to All shows 31; summary
    breakdown line matches the programmatic category counts above exactly
  - unchecking the Rocket filter drops the total by exactly 8 (23) and
    zeroes just the Rocket count in the breakdown — filters and tier
    combine correctly
  - all 7 category checkboxes present
  - search for "Rocket Force Headquarters" returns it, selecting it opens
    its popup (title confirmed); a nonsense query shows an escaped
    "No matches for ..." note
  - switched to All, searched a theater-level entry (`csf-trb-east`),
    selected it: popup HTML captured and checked field-by-field — the
    theater-level disclaimer, "Source-reported (single public source)"
    verification label, and a correctly-coordinate-built Wen link
    (`&ll=32.06,118.797&z=11`) were all present
  - panel footer credit HTML confirmed present and correctly linked
  - **Bug found and fixed during testing**: exiting shortly after a search
    selection (which pans/zooms via `zoomToShowLayer`) left the map
    stranded at the search location instead of resetting to the global
    view — a Leaflet animation race between the in-flight zoom and the
    exit's own `setMaxZoom`/`setView`. Fixed in `deactivate()` by calling
    `map.stop()` first and reordering `setView` (non-animated) before
    `setMaxZoom`. Reproduced before the fix (raw center/zoom logged), then
    confirmed fixed (`[25,30]`, zoom 2, exactly) both with and without a
    prior search selection.
  - renamed `china.geojson` again: unavailable note shown, no filter/search
    UI leaks through while data is missing, Exit still works, rest of the
    page (cards, feed) unaffected. Restored the file, reconfirmed it parses.
  - `pageerror` listener stayed empty across every run — zero JS runtime
    errors.
  - **Second bug found and fixed on mobile (390×844)**: Phase 2's panel
    content is much taller than Phase 1's; the Exit button scrolled out of
    the panel's capped-height view along with everything else, with no
    visible affordance suggesting a user should scroll a small floating
    panel to find it. Fixed by making `.strategic-exit-btn`
    `position: sticky; bottom: -1px` within the panel's own scroll
    container — confirmed via bounding-box coordinates that Exit now stays
    inside the panel's visible box regardless of scroll position, and via a
    real (non-forced) click that it's genuinely reachable.

## Known limitations / unfinished pieces
- **31 features delivered, not the 32 described**: the task described "28
  core + a separate CWO/info-warfare block = 32," but only one JSON block
  was actually provided, and it already contained all the CWO-labeled
  entries (`cn-csf-3pla-legacy`, `cn-csf-cyber-ops-base`,
  `cn-csf-trb-east`, `cn-csf-trb-south`) — 31 total, no duplicates. Used
  exactly what was given rather than inventing a 32nd entry; see NEEDS MY
  REVIEW in the chat response.
- **Category-filter grouping**: the spec listed 7 checkbox labels against 8
  category values, with the last label ("Central/Political-Military")
  covering two category values. Implemented as one combined checkbox/count
  for `central-command` + `political-military` — consistent with the
  spec's own context-summary line, which likewise shows one combined
  "Central XX" rather than two separate counts. Flagged in case a literal
  8th checkbox is preferred instead.
- `ground` and `political-military` have full marker styling and their own
  filter checkboxes, but 0 entries in the current dataset use them — the
  checkboxes currently filter nothing, exactly as the brief said was fine.
- Search is a simple substring match over name/branch/category/location
  text, capped at 8 results — intentionally not a real search engine, per
  scope.
- All work this session is uncommitted, matching this project's "commit
  locally, review, then push" pattern.

## Next logical step
User review of the diff (`index.html`, `NOTICE.md`, `README.md`) plus the
two rewritten files (`data/reference/china.geojson`,
`js/strategic-china.js`) — see the chat response's "NEEDS MY REVIEW" list
(feature count discrepancy, category-checkbox grouping). Local preview:
`cd ~/Desktop/evintir && python3 -m http.server`, open
`http://localhost:8000`, click China's badge → "Explore Strategic Map" →
try the Major/All toggle, a category checkbox, and the search box. Commit
only on explicit request.
