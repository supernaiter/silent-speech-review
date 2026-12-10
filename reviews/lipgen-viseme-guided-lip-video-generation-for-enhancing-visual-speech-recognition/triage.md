# Triage of the evaluation, 2026-12-10

Backup of the pre-triage state: work-aux/<slug>/pre-triage-2026-12-10/.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sahrawat 2020 trains 14 viseme classes on LRW clips ("The output size of the network is 14 for visemes"; datasets include LRW) and reports no word top-1. Fenghour 2020 (LRS2) and Peymanfard 2021 (LRS2/LRS3) use viseme targets for English sentences. A new main-text viseme search gives 241 records (169 studies). Its recall sample, the 23 prior records (20 studies) that name LRW, has no LRW/LRW-1000 word classifier with viseme targets reporting top-1. | M02 Usual approach is rewritten and cites [9]–[12]. Three new refs are added (DOIs checked). The Sahrawat exclusion reason is fixed. The M02 audit gains fulltext_pattern, fulltext_step and recall_sample, a `claim` field and three prior reads. The Appendix and extra.json are updated. |
| 2 | accepted | Removed: the strain-gauge paper, Wu 2021, 2102.06657, 2203.07996, 2202.13084 and 2308.08488, plus four other LRW-pre-training-only or no-top-1 entries. Merged: the two Ryumin records and the two MobiVSR records. Result: 56 prior, of which 48 use word labels only, 7 use audio-derived targets and 1 uses phonetic targets. 83 included and 158 excluded, out of 241. | lrw_population.json and the M02 audit (rebuilt). Also the text, the table (48), slots (n 56 / matched 48), the Appendix and extra.json. |
| 3 | accepted | Table III gives λ 0.05/0.1/0.2 = 92.6/92.8/92.5 on LRW, and §III-D picks λ from them. No validation split is named, although LRW has 25,000 validation clips. The lead over 92.4 falls to 0.2 or 0.1. | New M12 section; M12 is now `not_reported`. The Verdict notes that λ was picked on the same scores. M02 marks TAFM as best of three. New question. New notes t43–t46 and t50. |
| 4 | accepted | The Table II row contents are not stated. | M03: the 1.3 points is now an upper bound. |
| 5 | accepted | The Table II caption says "trained only on LRW" but never gives the difference from the baseline. Table II shows the same gap of 0.9 points. | Verdict: "2.3 points on LRW, 0.9 on the pose test … never explained" (note t47). |
| 6 | accepted | The cells mixed boundary conditions. | The M02, M03 and M07 cells now read "93.2% without / 95.0% with boundaries [2]". M12 is "–". |
| 7 | accepted | The 0.4–2.2 sentence was a whole-system gap. | Sentence removed. |
| 8 | accepted | The viseme map is fixed by the dictionary (Sec. II-B), but it adds knowledge of which words share mouth shapes, as SBL does. | M02 body is reworded, with "bet"/"bat" (t49). |
| 9 | accepted | SyncVSR's tokens come from vq-wav2vec (s6). LipGen uses FFHQ/VGGFace faces and AniPortrait. | Verdict sentence 1 now says "under either word-boundary condition" and "157 h of LRW video with audio tokens from a pretrained quantizer". Added: level with Ma 2022 single model (92.8%) if boundaries were used. verdict.json basis names both sides' extra resources and both gaps. |
| 10 | accepted | Rows were mis-mapped and split. | claims.md rebuilt: 36 body rows mapped by hand to notes, locations and calcs; the Appendix rows point to the audits. |
| 11 | accepted | Cheng re-renders LRW clips, which is inside the rule. | "the only generated-face entry beside re-rendered clips [7]" (compressed with finding 21). |
| 12 | accepted | The topic table lrw-word-boundary-input gives "no word-boundary input at test". | The M07 field is updated. The plan and extra now have table_only [M07] and incidental [M12]. |
| 13 | accepted | Exact text: "…validated on multiple lip reading datasets". | Claims bullet quotes it in lower case (§IV). |
| 14 | accepted | Fig. 3: "Viseme-driven frames from a reference image" (t48). | Title bullet cites Fig. 3. |
| 15 | accepted | Ma 2022 Table 3 has two 92.1 rows. | "matching two of its rows, not its best single model". |
| 16 | accepted | The date arithmetic was missing its calc mark. | Calc mark added to "seven months earlier". |
| 17 | accepted | He et al.'s 61.60→73.00 is greedy decoding. | "with greedy decoding" added. |
| 18 | accepted | Only 5 of the 9 generate faces. | "9 earlier systems train on generated visual input"; 5 are named in Usual approach. |
| 19 | accepted | The audit has 9 included, 6 named exclusions and 27 tool mentions. | Appendix: "Prior main-text keyword matches, 42, every one decided … of the 9, 1 trains and tests on LRW". The audit gains prior_matches_decided. |
| 20 | accepted | The text was a process note, and the AudioVSR role was inconsistent. | baseline_value now reads "value as reported in the target's Table I". The AudioVSR read is moved out of the M03 read_fulltext (role prior) into concurrent_decisions; notes a1 role is "concurrent". |
| 21 | accepted | Body was 6,942 characters. | The SyncVSR pair now appears once in prose plus the table cells. Removed: the two method restatements, the AudioVSR sentence, the 1.3%/1.6% point, the Table I boundary-mix bullet and one field-needs item. Body is now 6,386 characters, including the new M12 section and viseme priors. |
| 22 | accepted | The M13 cell described a gap while the verdict said standard. | M13 cell is "One RTX 4090"; note "Training hardware only." |

Accepted: 22 of 22.

Gates after triage:
- check_review: 0 FAIL, 1 WARN (papers read in full 17 against a budget of 8).
- verify_quotes: 83 found, 0 missing.
- audit_tally: both audits OK.
