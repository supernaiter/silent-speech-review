# Triage: Multistream Articulatory Feature-Based Models for Visual Speech Recognition

Comparators read from open author copies: ICASSP 2005 (sha256 66515555...e88e) and ICCV 2005 (sha256 b701b4ca...ec13).

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | ICASSP 2005 Sec. 4.1 uses the same single AVTIMIT speaker, a 10/11 utterance split and a 70-word test set, and its Table 2 oracle rows (113.0/109.7) match TPAMI Table 2; the manual-label async result was 149.4. ICCV 2005 Table 6 covers the same 20 commands and two speakers; its best result was 65.8%. | Standing changed to "new best" against the authors' own figures (125.6 vs 149.4; 79% vs 65.8%), with prior_best filled; Verdict sentence 1 rewritten; LRW kept as context only. |
| 2 | accepted | ICCV 2005 Sec. 4.4 already has whole-word feature+GM models, a soft-evidence vs Gaussian comparison and dictionary vs whole-word models. TPAMI Table 3's 3-feature columns are ICCV Table 6 rounded. | The list of new elements is corrected (teeth feature, 8-viseme and PCA baselines, multi-speaker experiment, retrained classifiers). The 2005 papers are cited from their own text with locations, added as read priors in the audit, and the "labelled from the target's description" wording is dropped. |
| 3 | accepted | Lower rank is better, so 232.7 vs 232.8 is a negligible improvement. | The "contradicts" bullet is replaced by: the claim rests on a 0.1-rank difference (p 0.5), plus the poor-speaker reversal. |
| 4 | accepted | Table 2 p 5e-05 with hand labels; Sec. 5.2.2 p 0.02 on five speakers. | Verdict now says the word-task claim holds only with hand labels for one speaker or for the five selected speakers. |
| 5 | accepted | Gains over the 2005 figures come from the teeth feature and retrained classifiers, each shown once without a test. | M06 stays standard; the verdict reason and the slots note are revised. |
| 6 | accepted | ICASSP 2005 Table 2: forced-train features 216.9 vs viseme 281.6 (p .03); TPAMI canonic results are 232.7 vs 232.8. | New claims bullet. |
| 7 | accepted | ICCV Table 6, med-fast/slow fold: 27 vs 25 and 24 of 40; the authors say "the baseline does better than the AF models". | New claims bullet; the question now asks only about the 4-feature models. |
| 8 | accepted | ICCV gives 30.8, which rounds to 31. | The 30%/31% bullet and its question are deleted. |
| 9 | accepted | ICASSP Sec. 4.1: "70-word test set". | 70 test words appear in the standing and the Verdict; the question is kept only for the eight-speaker set. |
| 10 | accepted | Sec. 5.2.1 drops speakers 01 and 07; the non-significance is the authors' own statement. | The claims bullet now credits the authors and states the ten-to-eight drop. |
| 11 | accepted | Rule: a state-of-the-art cell must be for the same task. | M06 sota cell set to "–". |
| 12 | accepted | The target describes ref. 34 only as frame-level classification (Sec. 1), with no recognition result. | Ref. 34 excluded; counts now 72 prior, 68 classified, 5 with a feature intermediate (4 by the authors). The ICMI 2004 reference is removed from the review. |
| 13 | accepted | The asynchronous manual-label result 125.6 (Table 2) is the figure that matches the 2005 best of 149.4. | The standing uses 125.6; 135.8 is kept only in the 42% calculation. |
| 14 | accepted | — | verification_status rewritten without process notes. |
| 15 | accepted | — | Body 6,990 characters. |

Counts: 15 accepted, 0 in part, 0 rejected.
