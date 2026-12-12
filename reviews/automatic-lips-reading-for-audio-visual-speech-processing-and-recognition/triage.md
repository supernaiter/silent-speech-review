# Triage: Automatic Lips Reading for Audio-Visual Speech Processing and Recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Vanegas et al. 2000, Abstract and Sec. 4.1-4.2: 74.5% on the ten M2VTS digits, 37 speakers, leave-one-out, 1480 test utterances. Movellan and Mineiro 1999, Table 1: 91.7% (diffusion, shape and intensity) on Tulips1 under the same leave-one-speaker-out protocol. The suggested DOI 10.1093/ietisy/e83-d.11.1969 returns 404 at doi.org, so the reference uses the publisher PDF URL. | Verdict first sentence, M06 evidence, `short`, `standing.prior_best`, refs, Appendix papers read and state of the art, audit (slug keys) |
| 2 | accepted | Luettin et al. 1996, Table 1: intensity 82.29 / 89.58, shape 83.33 / 81.25, both 86.46 / 90.62; Sec. 8 "slightly higher for intensity features". Movellan and Mineiro 1999, Table 1: shape only 85.4% (diffusion) and 82.3% (HMM) against 91.7% and 90.6% with intensity. Potamianos et al. 1997 is not cited: its source text is a scan that does not support a checkable quote. Behind kept on the corrected comparison (shape plus intensity beats shape alone in both matched comparisons read). Boundary cases added to the Appendix (30 of 43 if counted as geometry). | M06 evidence and verdict line, Verdict, Appendix design labels, audit note |
| 3 | accepted | The file is not part of this review's outputs. | linkedin.txt deleted |
| 4 | accepted | Chaloupka et al. 2008 use another corpus (35 speakers, 20 commands; Sec. 6). | M06 table cell "–"; `standing.today`; State of the art line; audit state of the art set to no matched result |
| 5 | accepted | Lee and Kim 2001, Sec. 5: 18 of the 52 training speakers recaptured for test. | `standing.prior_best` |
| 6 | accepted | The paper has one author. | Verdict, claims section |
| 7 | accepted | §3 sentence continues "for robust speech recognition [6]". | Verdict quote extended; claims bullet names the author's own test and Wiggers et al. |
| 8 | accepted | §3 wording is ambiguous; §4 "has found 91.4 % of pixels of the lips" points to recall; no false-positive count. | Lip-detection bullet, Verdict, M12 table cell |
| 9 | accepted | Localisation was not labelled in the population; support is Meier et al. 1997 and the target's own §2 statement. | Verdict and M06 "had precedent" |
| 10 | accepted | Heckmann et al. 2002, Sec. 5: 28.1% WER with DCT against 22.1% with chroma-keyed geometric features. | M06 evidence |

Counts: 10 accepted, 0 accepted in part, 0 rejected.
