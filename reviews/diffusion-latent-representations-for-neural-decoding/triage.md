# Triage: diffusion-latent-representations-for-neural-decoding

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target uses 7,879/1,409 pairs (Sec. II-D); official partition 8,072/1,426 (LightBeam App. A.2); Card et al. decode phonemes with language models (Methods); Table II 6.3% has no split detail. BIT reports holdout, not this subset, so no matched prior beats 6.3% on these trials. | Verdict sentences 1-2; standing rewritten (one task, conditions named, today null, voice results moved to basis); "same split" removed; LightBeam added |
| 2 | accept | Population labels end in 2024-08 apart from three older decoders; Jo et al. is an evaluation study; free-running is not a majority; target does report free-running WER | M12 verdict behind -> standard; usual line gives 6 / 5 / 4 of 15 with no majority; Jo excluded from count; Appendix states the date limit |
| 3 | accept | Sec. II-F: both encoders generate autoregressively from a BOS token, so latent model 3 ran free-running inside the complete system | Claims bullet reworded: no component run free-running in isolation |
| 4 | accept | The 218 are a keyword population with reviews, non-neural and undated or later records | Verdict and section state the absence without the 218 denominator; Appendix labels the 218 as a keyword population |
| 5 | accept | Rule: single participant and runs do not veto ahead; rule (c) fails on 125.3% | M06 verdict reason rewritten |
| 6 | accept in part | Intracortical boundary kept for the usual count (target's recording type and participants); ECoG design-sharing noted with Metzger 2023 | M06 usual approach line; Appendix boundary note; audit usual_approach.boundary |
| 7 | accept | Table I: conditioning model 3.5%; Table II: complete framework 4.6% teacher-forced | Verdict sentence 4 |
| 8 | accept | Sec. II-C: "placing greater emphasis on the conditioning factor" | M12 evidence and claims bullet credit the authors |
| 9 | accept | Jo's ratio is on overlap scores, not error rates | Ratio of 27 removed; absolute 4.6% vs 125.3% given |
| 10 | accept | Brain2Speech-Net uses a CTC phoneme interface on T12 data; brain2voice 5.24% is an average, 43.75% a median | M12 table cell "–", prose keeps only the reference-WER practice; M06 cell and text say average; median labelled |
| 11 | accept | Voice synthesizers use no language model | M07 field changed to "No language model in voice synthesizers" |
| 12 | accept | Table II column and Sec. IV call [10] autoregressive; Card et al. decode phonemes with language models | New claims bullet |
| 13 | accept | Card et al. use explicit language models | Asymmetry folded into the Verdict wording (ASR of audio without language model vs phoneme decoding with language models) |
| 14 | accept | Seeds were the classified studies | Circular 1.0 dropped; topic recall 0.89 (8 of 9) kept |
| 15 | accept | Process wording | "in the classified population" removed |

Counts: 14 accepted, 1 accepted in part, 0 rejected.
