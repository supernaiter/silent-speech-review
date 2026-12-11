# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Makino 2019 (arXiv 1911.04890, Sec. 4.5, Table 7) scores YouTube-trained models zero-shot on LRS3-TED in all three modes; Serdyuk 2022 (arXiv 2201.10439, Abstract) reports 17.0% video-only on LRS3-TED. Both added as prior includes; population 8, design counts recounted (WildVSR 4, zero-shot LRS3-TED 2, audio-visual out of domain 3, all three modes 2). The LSVSR version in the collection reports no LRS3-TED WER, so it stays excluded. Ahead verdict unchanged; Makino added as deciding prior. | Usual approach line, Verdict, Appendix, slots M12 (n 8, matched 4), audit, refs |
| 2 | accept | Makino 2019 Sec. 3 reports a video-ID check of the evaluation sets against training data. | Verdict sentence 5, claims bullet on Auto-AVSR, next-steps M12 bullet |
| 3 | accept | Sec. 2.1 says segmentation follows the LRS3 curation; only the punctuation source (WhisperX) differs. Sec. 9.3 concedes accent, style, occlusion and lexicon, not source or labeller. | Verdict sentence 3, claims bullet 2, linkedin.txt |
| 4 | accept | WildVSR's 19.1 to 38.6 is Auto-AVSR's visual-only model; the target's 0.95 to 14.0 is audio-visual. | State of the art line |
| 5 | accept in part | Values are standard deviations (Table 1 caption). The narrowest rank gap is 2.0 points (USR 21.5 vs AV-HuBERT 23.5), not 2.1 as the evaluation states. | M12 section |
| 6 | accept | Sec. 5.1: "this token limit artificially truncates the output". | Duration bullet, slots M06 note |
| 7 | accept | Ma 2019 and USR are from the target's group. | Reference note for Ma 2019 and Lin 2024; Appendix states 2 of 8 same-group priors |
| 8 | accept | AVSRBench (Sept 2026, concurrent) cites the LRS3-matched MultiVSR subsets and reports no result on them. | Appendix, refs |
| 9 | accept | A main-text keyword search of the whole collection for MV2LRS3 returns only this paper and its doctoral-consortium summary. | Appendix line, audit key |
| 10 | accept in part | WildVSR verified every clip (Sec. 3.2). Usual approach changed to clip-verified pseudo-transcripts or human transcripts, State of the art cell set to "–". Verdict kept standard, with the reason that the difference is not supported well enough to call (no audit for this slot). | slots M11, next-steps M11 bullet |
| 11 | accept | DOIs resolve to the stated titles: WACV 2024, ICASSP 2025, Interspeech 2019. | refs.json, References, bib |
| 12 | accept | Sec. 4.1 flags domain familiarity. | linkedin.txt |
| 13 | accept in part | The reading note was removed from verification_status and fixed_version was simplified. The source manifest is read-only, so it was left as it is. | extra.json, row |
| 14 | accept | The target cites ImageNet replication as its model (Sec. 1). | M12 section |

Counts: 10 accepted, 4 accepted in part, 0 rejected.
