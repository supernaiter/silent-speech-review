# Response to the evaluation of adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | AVGER Table 1 gives 3.7% at MUSAN babble 0 dB; MMS-LLaMA Table 1 gives 1.9% (1,759 h) and 2.4% (433 h) at NOISEX babble 0 dB. DoubleHelix names no better value and is dropped. | Verdict; M06 and M03 State of the art lines and table cells; verdict.json `standing.today`; slots; extra.json; refs (AVGER, MMS-LLaMA added, DoubleHelix removed); linkedin.txt |
| 2 | accept in part | The target cites Multilingual DistilWhisper and Octavius (input-dependent experts outside AVSR), and Dai et al. switch a LoRA set when video is missing (Sec. 4). The verdict stays ahead, relabelled as a first demonstration in AVSR with these priors named; the boundary (selection by acoustic noise condition) is stated in the Appendix. The repetition sentence is not added for length. | Verdict; M06 section; Appendix M06 boundary sentence; M06 audit `target_cited_outside_avsr`; refs |
| 3 | accept | Table I, small, babble 0 dB: 6.4 / 6.3 / 6.1; one shared set is lowest. | Verdict; verdict.json `standing.paper`; en row |
| 4 | accept in part | CMA Table 1 lists UniVPM noisy at 4.0%; MMS-LLaMA Table 1 lists LP Conformer at 1.9% with 100k h. Both go into `standing.prior_best`; the Verdict keeps CMA 4.0% with its noise source to stay within length. | verdict.json `standing.prior_best`; notes s9, s10 |
| 5 | accept | Table I caption: only one adapter set is used for inference; Sec. IV.B: each set has a full training schedule. | Verdict confound sentence; Capacity item; notes t49, t51 |
| 6 | accept | Small classifier row equals the LowNoise row at -10 dB and the HighNoise row at 20 dB, so the labels are reversed. | Table I labels item |
| 7 | accept | The four-class classifier is defined in Sec. IV.C, p. 3. | Untested advantages item; note t50 |
| 8 | accept | 173 + 30 + 56 + 55 = 314<!--calc-->; population corrected to 314 with 34 excluded. | Appendix M03 and M06; both audits; extra.json |
| 9 | accept | Whisper-Flamingo Sec. 2: frozen Whisper, new layers "can therefore be seen as a (large) set of adaptors". | M03 section |
| 10 | accept | Llama-AVSR Sec. 2 trains only projectors and LoRA modules with frozen encoders ([concurrent]); Dai et al. use LoRA in AVSR (Sec. 5). | M03 Usual approach; Appendix M03; M03 audit `concurrent_designs`; refs |
| 11 | accept | Adaptive AVSR (Interspeech 2026, same group, [later]) conditions one model on noise scenario embeddings (Abstract). | What the field needs next; Appendix M06 Read list; refs |

Counts: 9 accepted, 2 accepted in part, 0 rejected.
