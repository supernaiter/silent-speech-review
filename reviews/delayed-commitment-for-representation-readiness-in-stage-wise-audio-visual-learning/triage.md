# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Table V lists AVEC at 4.7% average on LRS2, below AD-AVSR's 4.8%. AVEC's own Table 11 (NoiseX babble: 9.7, 5, 3.4, 2.9 at -5 to 10 dB) and its clean result support about 4.7. So the LRS2 prior best is AVEC, and the lead is 0.1 point on both corpora. The copied AVEC row also puts the 15 dB value (2.8) in the 10 dB column. | Verdict sentence 1 and sentence 4; M06 State of the art; the first and third claims bullets; slots M06 sota and M12 note; verdict standing and short; Appendix; new reference AVEC |
| 2 | accept | Whisper-Flamingo abstract: 1.4% AVSR WER on LRS2 and 0.76% on LRS3. Auto-AVSR Table 5: A+V 5.6% at -7.5 dB with LRS3 babble. | Clean-audio reference replaced by Whisper-Flamingo; standing limited to systems without large-scale pre-training; Auto-AVSR noise value added to Verdict sentence 1 and the standing; short and LinkedIn limited the same way |
| 3 | accept in part | Router-gated fusion (arXiv:2508.18734) gates cross-attention per token "in each decoder layer" and does not choose a single stage. Whisper-Flamingo inserts gated cross-attention "in the beginning of each block". Both were read, cited and recorded as deciding priors, and the multi-stage count is now labelled a lower bound. DynMM is not in the collection and was not read, so it is not cited; the novelty is still restricted to AVSR, and the text says that per-input gating of fusion depth is not a new principle. | M06 Usual approach; verdict paragraph; Appendix; audit decisions, notes and read entries |
| 4 | accept | Purification Before Fusion Table 2 (babble, LRS3): 2.1, 2.6, 3.2, 4.5, 8.5 over clean, 10, 5, 0 and -5 dB. Their mean is 4.2 (own calculation). | M06 State of the art; standing today; Appendix; audit note; new reference |
| 5 | accept | 9.5/4.8 = 1.98; 0.1/4.0 = 2.5%. | "about twice" now carries the calculation marker; relative gaps are now "about 2% and 2.5%" |
| 6 | accept | AD-AVSR Sec. 4.1 describes random noise added during training; no test-noise type is named. The TBSM quote is in the Sec. 3 overview. | Noise-protocol bullet; location of note p2 corrected |
| 7 | accept | The caveat sentence is in the AVSS discussion (Sec. VI-A). The sentence was attributed to the separation results and then cut to keep the body within the limit. | M06 section |
| 8 | accept | The body was near the cap. It is now 6,804 characters after dropping the Table VI bullet, one question and the caveat sentence. | Whole body |
| 9 | accept | M06 n was null while matched was set to 229. n is now 229, and the Appendix wording is "0 of 229 prior studies match stage-selection wording". | slots.json M06; Appendix |
| 10 | accept | The LinkedIn post repeated findings 1 to 3. | linkedin.txt rewritten |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
