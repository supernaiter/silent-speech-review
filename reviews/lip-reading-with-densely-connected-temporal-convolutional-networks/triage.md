# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | 88.36% (target Table 3) exceeds 88.08% (100 - 11.92, Stafylakis et al. 2018 Table 6, with boundary indicators); no prior LRW value is higher. The "only without boundaries" wording was wrong. | Verdict s3; M12 paragraph; verdict.short; row summary and takes; M12 audit `record_claim` |
| 2 | applied | arxiv-1810.06990 Sec. V-A (D3D, 3D DenseNet front end), arxiv-1908.11618 Sec. 3.2 (52-layer 3D-DenseNet), doi-10.1101-478644 Fig. 3 (dense blocks over electrodes x time). Novelty narrowed to dense connections in a 1-D temporal back end; the whole-collection count is now stated over all years. | Verdict s2; M06 usual approach and paragraph; Appendix M06; slots M06; M06 audit; notes p6-p8; refs yang2019lrw1000, angrick2019speech |
| 3 | applied | arxiv-2502.04834 Table II: Ghost front end MS-TCN 87.69% (28.02 M) vs DC-TCN (Ghost) 87.58% (29.48 M); GhostV2 front end MS-TCN 87.51% (39.07 M) vs DC-TCN (Ghost) 87.82% (40.53 M). The back-end variants in each pair differ (plain vs Ghost), so the pairs are near-matched in size, not identical designs; this is stated. | Verdict s2; M06 paragraph and verdict reason; verdict.short; notes l9, l10; M06 audit |
| 4 | applied | arxiv-2007.06504 Table 2 (public, mouth-cropped LRW-1000): teacher 43.2%, student 45.3%, ensemble 46.6%; Table 1 teacher 85.3% on LRW. [Concurrent], so not a missed citation, but the LRW-1000 record claim (§5) does not hold and the lead over the group's own baseline is 0.45 points. The Feng 48.0% clause was dropped. | Verdict s4; M12 paragraph; slots M12 note; notes c4-c7; extra.json; M12 audit |
| 5 | applied | arxiv-2406.12233 Table 1 lists Feng et al. at 55.7 (their boundary-fed value) in the unflagged CAS-VSR-W1K column; the 14.6-point gap is dropped and audio-token training is named. | M12 state of the art; Verdict s6; notes s7; SOTA metric text in audits |
| 6 | applied | Target Table 5: FD 88.0 to 73.8 (14.2), lead 2.7 to 2.3. | Outrun bullet 2 |
| 7 | applied | The verdict reason now names the failing condition (effect not shown at matched size) and the repetition condition that is met. | M06 closing sentence |
| 8 | applied | Process wording ("published table reused", "recorded in the audit", "every ... hit was classified") removed from the Appendix; counts kept as data. | Appendix |
| 9 | partly applied | (a) applied: CVIU volume moved to its own field. (b) rejected: the IEEE ICMEW 2021 record found is a two-page software paper with a different title ("An Efficient Software for Building LIP Reading Models Without Pains"), not a version of the arXiv paper, so the reference stays an arXiv preprint. (c) applied: notes.json venue pages aligned to 2856-2865. | refs.json, .bib; notes.json target venue |

Counts: 9 findings; 8 applied, 1 partly applied (one of three sub-points rejected), 0 rejected outright.
