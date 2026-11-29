# Volume II, The Road to 1948: audit (28 November 2026)

Ron's question: is Volume II complete, documented and properly cited, and do the PDFs need regenerating?

## 1. Bottom line

- **Complete.** 12 chapters and 220 sections, about 314,000 words, with 1,412 distinct sources and about 6,400 inline citations. No placeholders, drafting marks or empty sections. Every chapter has an intro and a closing summary.
- **Every citation resolves.** All 6,400 citations point to a source with a live URL. Every cross-reference goes to a real book section or simulation scene; 38 of them open the simulation rather than another book section.
- **Problems found and fixed in this pass** are listed in section 2. The most serious was one anonymous Medium post carrying claims about FBI and Justice Department files. Those claims also named the wrong man ("William Bernstein" instead of Nahum Bernstein).
- **The PDFs had a real gap, now closed.** The PDF cache keyed only on the book's own text. Each printed section also carries its simulation scene's "what you were told / what the record shows" box and entity list, plus note labels. So a change made only in the simulation could leave a stale PDF. The cache key now includes those parts, and every PDF is being reprinted once.

## 2. Fixed in batch 1 (v189)

| Problem | Where | Fix |
|---|---|---|
| Anonymous Medium post ("The Zionist formula…") cited for FBI/DOJ, Rekhesh and Shai claims; a co-cited JPS article (Clarke 1997, economic espionage) did not support them | rd4 fa_s01, rd5 s07d | Rewritten from Calhoun, "Arming David" (JPS); Rockaway, "Gangsters for Zion" (Tablet); FBI files posted by IRmep, labeled as an advocacy group; Ynet on FBI file 65-58700 (Nov 2026); Wikipedia on Rekhesh and the Shai |
| "William Bernstein … trained Mossad agents" | rd5 s07d, simulation | Corrected to Nahum Bernstein, who trained OSS agents; claims limited to what the files show |
| Shai "branches in New York and Detroit", "Mossad's North American foundation" | rd4, rd5, simulation | Not traceable to a document; now stated as such and not used as findings |
| Kenen "moved the lobbying function to the newly created AIPAC" in 1963 | rd5 s07d | Corrected: Kenen founded the committee in 1953–54, and it became AIPAC (as s07g already says) |
| Personal blog (jwatte.com) as the only source for Rothschild Archive quotes | rd0 bc_s02, bc_s07, outro | Replaced with the Rothschild Archive's own pages (Cathcart essay, Waterloo commission page, 1818 Prussian loan ledger) |
| "Ferguson: any quick profit at most about £7,000" | rd0 bc_s02, simulation | Not found in any checked source; replaced with the archive's "very considerably less than a million pounds" and Ferguson's view as Wikipedia reports it |
| Metabunk forum and ohuiginn blog for City of London claims; "rather like a trade body" quote; Huw Edwards anecdote; Shaxson quote | rd0 bc_s01, bc_s06, bc_s07, simulation | Replaced with NPR (2013) and Wikipedia; unverifiable quotes and anecdote removed |
| Podcast source (Leonardo English) | rd0 bc_s02 | Removed |
| Unsourced present-day figures listed in a paragraph that admitted it | rd5 s10 | Cited (Golan, Peace Now, ICJ, ICC, Amnesty, HRW, B'Tselem, UNSC 478); uncitable figures dropped |
| Walid Khalidi "documents some 500 depopulated villages" | rd2 s06 | Corrected to 418, cited |
| Gaza toll figures, with no date or source | rd2 s06 | Pointed to the Gaza volumes, where they are dated and sourced |
| Unsourced figures (Deloitte family offices; Edmond's $5–6m and 40%; Rishon 300,000; 5.3 million under occupation; 250,000 DPs) | rd0 s01, bc_s04, s03; rd6 pn_s01 | Removed or replaced with cited figures |
| Paragraphs carrying figures with no citation in the section | rd3 rd3_aliyot, rd4 br_s01, ab_s01, rd5 intro, rd5_britain_exits, rd6 pn_s01 | Cited (FRUS 1939 memo, US consul's 1939 report, 1922 census, Mandate immigration, Hansard, end-of-Mandate statement) |
| 243 Wikipedia sources showing raw link text in the notes | whole volume | Given readable labels (book/research/rd_labels_wiki.json) |

New sources: book/research/rd_audit.json. They are also added to the simulation's citation data, so the corrected scene text links properly there.

## 3. Checked and left as they are

- **642 paragraphs with no citation.** After the fixes, all but 19 are transitions, summaries, "what the record leaves open" passages or labeled readings. The 19 that still carry figures all draw on the library's funding ledger or the map's own model (Appendix One). The ledger and map figures they rely on carry their sources in the panels and dashboards beside them.
- **Jargon.** The four hits are ordinary English: "Claude Montefiore", "behind the scenes", "mid-tier".
- **Institutional blogs** (National Library of Israel, UK National Archives, Bank of England Museum, Brookings) are kept as reputable. The Times of Israel opinion blogs (Sonneborn, Wineman, the secret diplomacy post) are kept where the text attributes them.
- **99 URLs filed under more than one source key.** This is cosmetic: the reader still gets the right link.

## 4. Open, for Ron to decide

1. **Stage Seven, "What the Founding Set in Motion" (1949–2026)**, has 9 sections of 150 to 300 words each. It is a bridge into the later volumes, not a full stage. It could stay a bridge, or be written to the Road standard.
2. **Appendix Two, "The Other Homelands"**, has ten sections of 300 to 470 words: Argentina, El Arish, East Africa, Birobidzhan, Madagascar, Alaska, Sosúa and Suriname. These are thin against the volume's standard and could each be doubled.
3. **The same weak sources in other volumes.** The Divine 3+1 (dv2) still uses the blog and forum sources replaced here. The Cold War volume (cw2_angleton) cites the same JPS espionage article. Both need the same check.
4. **Five Wikipedia keys point to wikiwand mirrors.** They live in the simulation's own data and would be fixed there.

## 5. Pass 2, across the library (29 November 2026, v190)

The same check was run on every volume's book text. All citations in all 48 volumes resolve.

| Problem | Where | Fix |
|---|---|---|
| An AI-generated encyclopedia (Grokipedia) cited for Betar's size and its link to Likud | Volume II, rd2 s06a2 | Replaced with Wikipedia and the Encyclopaedia Judaica (70,000 in 1934; nearly 90,000 in 1938); the Smotrich map now cited to Haaretz |
| Angleton "met future Israeli intelligence leaders in wartime Rome" and "passed CIA source identities to the Mossad", cited to four sources that do not say so | The Cold War Architecture, cw2_angleton | Rewritten from Kollek's own account (Jerusalem Post, 1991) and Wikipedia; both charges stated as untraced and not used |
| A personal WordPress blog as the main source for the NUMEC case (9 citations) | The Cold War Architecture, fis_s07a, cw4_dimona_december | Replaced with Wikipedia's "Apollo affair" and the FAS report on the 1978 GAO study; corrected: Senator Specter made the 2009 request at the lawyer's prompting; the GAO report is dated December 1978; Shapiro's death date dropped as unsourced |
| Forum and blog sources (metabunk, jwatte) | The Divine 3+1, dv2 | Removed or replaced (Wikipedia on Nathan Rothschild) |
| Medium post for Luntz's 2009 dictionary | Volume I, s00a | Cited to the dictionary itself |
| Newsletter posts for the ancient record, the Mizrahi exodus, the aid share, the TikTok rule, Rabbi Sacks and King Abdullah | Volume I and Volume II | Replaced with the Mesha and Merneptah inscriptions, CRS, TikTok's own newsroom (2 Oct 2024), the Rabbi Sacks Legacy site and the Jerusalem Post (26 Jul 2021); the Sacks quotation, which had been cut short, is now given in full |
| A genetics blog in a library archive, alongside the study itself | Volume I | The study alone is cited |
| 28 Wikiwand mirror links | Library-wide | Pointed at Wikipedia |

New sources: book/research/lib_audit2.json and cw2_audit.json.

Kept, and why:
- Newsletters by named scholars or reporters, cited for their own analysis or reporting: Alan Dowty, Mouin Rabbani, Ariel Hessayon, Lahav Harkov, Jack Poulson, Austin Kocher, ITEP and Alex Stein's summary of Morris.
- Curtis Yarvin's own 2010 Moron Lab essay, a primary source.
- Vincent Lê's essay, used in the Dark Enlightenment volumes for quotations of Yarvin's 2007–08 posts. It is labeled as quoting them. A later upgrade would cite the archived posts directly.

Still open:
- The simulation's own entity notes, which the books do not print, still cite Grokipedia, metabunk, ohuiginn and jwatte in a few places, mostly in the City of London, Fox News, Qatar and espionage scenes. That needs a separate pass on the simulation.
