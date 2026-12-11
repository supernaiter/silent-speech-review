# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Papandreou et al. 2009, Sec. VI-A/B: 30 training and 6 test speakers rotated over six groups; visemic AAM 83% WACC, PCA 71% (source text checked). | M06 State of the art; Verdict sentence 1; verdict.json standing.today; audit and extra.json state_of_the_art (83%, later). Wu 2007 kept only in the Appendix list. |
| 2 | accept | Kumaravel 2015, Secs. 4.1.3 and 4.2: per-speaker models, 40 training and 10 test words per fold, 81.03% over 33 speakers. Tao and Busso 2014, Sec. 4: Gowdy et al. 2004 reported 53.3% speaker-independent on CUAVE; Sec. 2: Benhaim et al. 2013 85% on 36 speakers. | Verdict sentence 1; State of the art; standing.prior_best, today and basis rewritten; "no shared measure" kept for the exact partition; the open item in verification_status was resolved and removed. |
| 3 | accept | Notes l1: the 2008 result is connected-digit decoding. | The 46.88% figure was dropped from the Verdict and from the standing. |
| 4 | accept in part | Ngiam et al. 2011, Table 1b, lists 77.08% for Lucey and Sridharan 2006 (fused holistic and patch, setting of the cited work); Lucey et al. 2008: fusion 26.76% against 27.66% WER. This partly supports the proposal; it is still not a result of this paper. | M06 free-parts paragraph; the Verdict sentence now says only that this paper and the companion abstract give no result. |
| 5 | accept | Relative reductions 28%, 45%, 48%, 51% (calculated). | Claims bullet: "over 20 points for two of four features, over 20% relative for all four". |
| 6 | accept | Target Sec. 1 cites [10, 11, 12, 13] as DCT work. | M06 Heckmann sentence. |
| 7 | accept | All eight are IBM pipelines (Potamianos, Neti, Huang, Marcheret, Scanlon) or the IBM-led JSALT 2000 report. | Usual approach and Verdict; the audit note. |
| 8 | accept | Target Sec. 5 compares with [10, 11], which use other corpora; the earlier CUAVE unseen-speaker figure (53.3%) exceeds 57.26% on seen speakers. | New claims bullet "Parity with other work". |

Counts: 7 accepted, 1 accepted in part, 0 rejected. The body was trimmed to stay under 7,000 characters: the small-test-set bullet and some wording were removed.
