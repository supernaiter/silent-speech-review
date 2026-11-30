# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Target §I cites [13] (arXiv 2407.18541, 2024-07) and [14] (StethoSpeech, IMWUT, 2024-08) as existing methods and reuses them as HuBERT-HiFi and MFA-TTS (§III-A/B). Counted as same-group earlier designs: 23 earlier converters, 2 synthesized targets (both same group), 0 video-derived. Verdict stays standard: Diff-NAM, the paper's own step, loses to the inherited pooled MFA-TTS (Table II). References keep the date label [concurrent] set by the date rule. | Verdict; M02 usual approach and evidence; Appendix M02; M02 audit `dated_counts` (same_group_earlier); slots M02; refs notes; row `canon_before`, `delta_from_canon` |
| 2 | applied | isca-shah25_interspeech Sec. 4.2 and Table 2: 83.52 h incl. synthetic pairs, TTS targets without alignment; pooled StethoSpeech 75.89/135.30 vs 26.38/32.61 in the target's Table II. Better/worse sentence removed; conditions named. | M02 state of the art; slots M02 sota |
| 3 | applied | Tran 2008 §4.1 (142 beads, face markers) and Heracleous 2010 (112 beads); Zhou 2019 has no NAM channel. Wording limited to conversion methods; 0 of 23 earlier converters build the target from video now credited in M02 and Verdict. | Verdict; M05 evidence |
| 4 | applied | StethoText introduced in StethoSpeech; sizes from isca-shah25_interspeech Sec. 4. | M05 state of the art; slots M05 |
| 5 | applied | isca-shah25_interspeech Sec. 2: "best solution for simulating speaker-specific aligned ground-truth speech". | Verdict |
| 6 | applied | Mspec-Net appears only as a Table II row in the target. | Claims bullet 4 |
| 7 | applied | CSTR README: 421 newspaper + 460 TIMIT sentences + 18 words; target §II uses 421 sentences, 40 minutes. | M05 usual approach; notes p13, t40 |
| 8 | applied | arxiv-2407.18541 Sec. 5 gives the simulated-target rates without naming the set; the 13% random test split is defined in Sec. 4. | M12 evidence |
| 9 | applied | Target §I "conditioned on simulated NAMs and video"; §IV-B "unable to murmur or whisper"; Table II modality "Lip, NAM, text". | Verdict; claims bullet 1; notes t38, t39 |
| 10 | applied | Process wording removed from `review_confidence`. | fix_row.py, row JSON |
| 11 | rejected (no text change) | The read-budget WARN comes from read entries already in the reused published M02 and M12 tables (append-only); this review read 7 papers besides the target. | hand-off |
