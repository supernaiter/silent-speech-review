# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | AlignDiT Table 6 gives 19.513% (Whisper-large-v3) against LipVoicer 21.164%, on its cross-speaker LRS3 test set with same-speaker reference speech (notes a5, a7). LipAdapter feeds a speaker embedding to ZMM-TTS whose source is not stated (Fig. 2; notes t32). The split still differs, so LipVoicer stays the matched comparison and the standing stays "level with the best", now worded as level with LipVoicer, with AlignDiT's lower number and its conditions stated. | Verdict sentence 1; M06 State of the art; M06 table cell; verdict.json standing and short; new question on the speaker embedding |
| 2 | accept | DiFlowDubber arXiv v1 is dated 15 Mar 2026, 6 months and 12 days before 27 Sep 2026, so it is prior. | M06 section; Appendix counts (16 prior, 7 with source text, 1 concurrent); reference note and label; slots; audit population decision |
| 3 | accept | DiFlowDubber Secs. 1, 3.4.2, 3.4.3 (notes df1-df4): a Synchronizer replaces the duration predictor of a pre-trained, partly frozen TTS and attention becomes durations by MAS; Hegde et al. 2023 already used lip-reader text. The remaining difference is lip-reader text instead of a script, and the frozen variant trails Hegde et al. (23.6% against 23.1%). | M06 verdict ahead -> standard (slots, extra, Verdict, section, audit note) |
| 4 | accept | Sec. 4.1 states the V2SFlow repository samples were used and LipVoicer and Accurate L2S were run (notes t9, t10); V2SFlow scores the SVTS unseen-speaker split (notes v5); the Accurate L2S LSE-C/LSE-D equal Hegde et al. 2023 Table 1 (notes h5); only WER matches for the V2SFlow-sourced rows. | M12 section rewritten; Verdict "seven of eight"; slots note; M12 audit target design; question on the split |
| 5 | accept | 21.2% is the Aligner+Text2Vec variant (Table 5); frozen is 23.6%. | verdict.json short |
| 6 | accept | DiFlowDubber is prior with source text and adapts a partly frozen pre-trained TTS. | M06 Usual approach 6 of 7; Appendix; audit usual_approach; slots n/matched |
| 7 | accept | The window is ±6 months by date. | Appendix dating note |
| 8 | accept in part | The 23.1% WER is the target's measurement (Hegde et al. report no speech WER), while the row's LSE values equal Hegde et al. Table 1. Added to the M12 section rather than as a parenthesis in the Verdict. | M12 section |

Counts: 6 accepted, 2 accepted in part, 0 rejected.
