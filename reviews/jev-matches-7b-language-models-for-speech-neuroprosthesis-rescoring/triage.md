# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Sec. 4: lists come from the Kaldi decoder with an OpenWebText 3-gram. 7.80/7.20 are the target's own arms (Table 1), not Card et al. BIT Table 2 gives "RNN (Baseline) 6.67%" (5-gram, '25 public); LightBeam Table 1 gives "WFST-Based (Orig.) ... 6.67 7.00". | Standing set to "no shared measure"; prior_best set to 6.67% public / 7.00% private; Verdict sentence 1 rewritten (7.80/7.20 cited to the target only); M06 table note (3-gram lists); new question on the 5-gram lists. |
| 2 | accept | Lessons Sec. 5 (ensemble of 10 RNNs), DCoND, TMT (10 seeds), BIT (29 models) and LISA's benchmark entry (10x LSTM) all merge several decoders' outputs generatively; LISA's top-10-beam prompt was on silent EMG. | M07 Usual approach, Verdict sentence 2, table field, M07 audit design labels and Appendix; standard now rests on the repetition rule. |
| 3 | accept | Cost accounting is an evaluation practice, not a design; LISA, DCoND, Lessons and BIT already use hosted LLM calls; LightBeam Table 1 reports RTF, RAM and VRAM; at full use the GPU costs $0.029 and wins above 43% utilisation (Sec. 5.3). | M13 verdict changed to standard; State of the art names LightBeam's measurements; absence claim limited to money cost; Verdict sentence 3, table note, M13 audit and Appendix (hosted call 4 of 11). |
| 4 | accept | Repository material belongs to no public version of the paper; the two inconclusive T12 point estimates lean against Jev. | T12 clause removed from the M07 verdict; repository items moved to Questions with both point estimates; reference dropped; M11 note gives the paper's 83. |
| 5 | accept | Table 3: Laya 69% on A, 2.3% truth when departing; Sec. 5.2 counts it among the open models. | Claims section bullet rewritten. |
| 6 | accept | Table 3: 68.0% is the decoder's top candidate being right; Jev picks A in 72%. | M07 evidence sentence. |
| 7 | accept | LISA App. A.4.1: the 3% noncompliance belongs to the chain-of-reasoning prompt. | M07 evidence sentence; notes entry n5. |
| 8 | accept | Sec. 4: Laya is a typed-decision model, not a general language model. | M07 evidence sentence. |
| 9 | accept | Table 4 lists only 282/346 ms for Jev; 62 ms is in Sec. 5.3. | M13 evidence sentence. |
| 10 | accept | Sec. 5.3 and Table 4: $0.029 at full GPU use against $0.069. | verdict.json short. |
| 11 | accept in part | LightBeam v1 dates from 14 Mar 2026; the month-level window is the stated rule, so the label stays [concurrent]. | Appendix states the month rule; LightBeam's measurements named in M13 (finding 3). |
| 12 | accept | Follows findings 1-4 and 10. | linkedin.txt regenerated. |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
