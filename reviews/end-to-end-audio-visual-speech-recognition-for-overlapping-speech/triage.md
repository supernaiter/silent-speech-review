# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | Shao 2006 (Abstract: multistream recognizer "in the context of a simultaneous speaker task") and Barker 2007 (Abstract: video helps the decoder separate foreground from background fragments) are target-speaker recognizers and are included. Afouras 2018 is enhancement scored with an external recognizer (Google Speech Recognition) and stays excluded under the stated boundary. Yu et al. journal version (arXiv 2011.07755, 2020-11) included from its arXiv abstract. The widened terms also found Pasa 2019 (target-speaker enhancement plus phone recognition) and Nakadai 2003 (three simultaneous talkers recognized per talker with face localization and recognition). Population 8 prior, 8 of 8 per-talker, 0 of 8 joint; verdict and standing unchanged. | Verdict, M06 usual approach and verdict paragraph, Appendix, slots M06, audit slug-suffixed keys, extra.json, refs |
| 2 | accepted | Sec. 5 "first attempt at integrating the visual modality in end-to-end multi-talker ASR" holds; the Sec. 1 claim is contradicted by the per-talker priors, Nakadai 2003 included. | Verdict sentences 1-2 |
| 3 | accepted | Sec. 3.1 filler frames come from the same speaker and are out of sync; the use of asynchrony is now worded as an inference, and the test construction cites Sec. 4 ("the process of forming overlapped utterances ... is the same"). | Verdict last sentence; first bullet of the claims section |
| 4 | accepted | Rose and Siohan 2022 Sec. 3.1: new 20k-hour training set (half single-talker) with the same forward-backward filler frames. | Verdict sentence 4; M06 state of the art and verdict paragraph; slots M06 sota; standing.today |
| 5 | accepted | Rose and Siohan 2022 Abstract ("cannot assign the label strings to the correct speakers") now credited; the OneFace sentence was removed (see 6). | Attribution bullet |
| 6 | accepted | Body was close to the limit; the single-talker 6.1%/9.8% sentence and the 17%/6.7% Verdict sentence were dropped; body 6,864 characters by the gate's count. | Verdict, claims section |

Counts: 5 accepted, 1 accepted in part, 0 rejected.
