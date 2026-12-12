# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Label (d) means no cost reduction is described, not full scoring; the target's own independent baseline is pruned by hierarchical labeling with an absolute cutoff (§2, §5.2, Fig. 3B). | Usual approach line, M06 table cell (no selection from another stream; no cost reduction described in 32 of 35), Appendix usual design, audit usual_approach (n 32 of 35), extra.json |
| 2 | accepted | JSALT report: noisy-condition lattices come from the IBM system with noisy audio-visual HiLDA features (notes p9); rescoring was adopted for HTK memory and speed demands and fast experimentation (p4). | Verdict sentence 2, Usual approach line, M06 prior paragraph (audio-led wording removed), notes p4 text, audit candidate label |
| 3 | accepted | Kolossa 2010 is another task (coupled HMM, other corpus) and measure (wall-clock speed-up). | M06 sota cell set to "–"; prose and standing.today keep it as nearest later cost result on another task and measure |
| 4 | accepted | The authors' claim covers multi-stream HMMs generally (§1); the population is audio-visual only. | M06 paragraph bounds the claim to audio-visual recognition, multi-band systems outside the population |
| 5 | accepted | Dupont and Luettin 1998 announce a reduction at the end of §3 (notes p8) and mention, unadopted, scoring one stream's N-best list with the other (§2, notes p7). | Usual approach line splits [3] and [5]; Verdict names the unadopted N-best scheme as an earlier hypothesis-level analogue; Appendix (c) reworded; audit label |
| 6 | accepted | §5.2: the trailing-edge rise is due to absolute cutoffs; 853 is the mean. | "The 853 mean is held down by the labeler's absolute cutoff ..., so the independent baseline is itself pruned." |
| 7 | accepted | Table 1: AU+VI Co. 1.46% vs Ind. 1.61% at 19.5 dB; losses only at 11.5 and 8.5 dB. | Last M06 sentence reworded |
| 8 | accepted | Gaussian counts are a compute proxy; timing, hardware and real-time factor are what is missing. | M13 cell reworded, verdict kept not reported |
| 9 | accepted (as is) | pid set so notes p2 resolves; no public page exists. | verification_status wording |
| 10 | accepted | Process-scope phrase. | Appendix: "two same-group works" |

Counts: 10 findings; 10 accepted, 0 in part, 0 rejected.
