# Triage of the evaluation (11 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Target Table 1 marks both LRW-1000 single-branch cells "[23]"; Yang et al. crop to 112 x 112 and pretrain all networks on LRW (Sec. V-B); the authors' own 3D+2D run is 33.78% (Table 2(b)). Only the Bi-ConvLSTM loss (36.48 to 36.12) compares two of the authors' runs. | Verdict sentence 2; M06 paragraph 3 (1.71 below the copied 38.19%, 2.70 above the authors' 33.78%); M06 verdict line; verdict.json short and position; notes p14, p15 |
| 2 | applied | SyncVSR Table 1 gives 58.2% on CAS-VSR-W1K with the same audio-token condition as its 93.2% on LRW; SwinLip Table 10 lists that 58.2% among methods that used audio data and its own 48.09% without audio or word boundaries. | Verdict last sentence; M12 State of the art (9.86 and 21.29 points, SwinLip as the audio-free value); slots M12 sota; reference notes for SyncVSR and SwinLip; M12 audit state_of_the_art_lrw1000_audio_tokens; notes s6 |
| 3 | applied | Petridis et al. 2017 fuse raw and difference-image streams with a BLSTM (Fig. 1 caption); the broad parallel-stream term search returns 69 of 179 prior decoders; none pairs a 2D with a 3D trunk. | M06 paragraph 3 and verdict line ("the 2D/3D pairing and the ConvLSTM were new"); Verdict sentence 2 ("paired 2D and 3D trunks"); Appendix front-end entry (69 hits, per-frame towers excluded); new reference [7]; notes p17; front-end audit |
| 4 | applied | Fig. 1 caption: "a spatio-temporal convolution module followed by a two-branch structure"; the 3D stem is shared. | M06 Usual approach last sentence; verdict.json position; notes t37 |
| 5 | applied | Sec. 4.2 states the two-branch schedule only; the single-branch schedule is not given. | slots.json M03 note |
| 6 | applied | Both models are scored on the same clips, so a one-proportion standard error does not test a paired difference. | M06 paragraph 4 ("with no test or spread"); the separate "Significantly improve" bullet merged into that sentence to save length |
| 7 | applied | In arXiv:1810.06990 the quoted sentence is in Sec. V-C and the Bi-GRU sentence in Sec. V-A; 38.19% is in Table IV. | M06 paragraph 3 (Sec. V-C; the 38.19% now cited through the target's Table 2(b)); notes p3, p4 |
| 8 | applied | The target's Table 2(a) lists "Chung18 [6] 71.50%"; the collection holds only papers citing it. | Appendix shared-population entry; notes t38; front-end audit; extra.json open item |
| 9 | applied | The three usual-approach tier values used a non-neutral name for the search method. | Audits (suffix fields), extra.json and the row JSON now read "term search (mention count)" |
| 10 | applied in part | §2 names two-stream action recognition (t26); §4.4 concedes the mixed 3D-2D architecture stays strong (t36). | §2 credited in M06 paragraph 3; the §4.4 concession left out for length (body limit 7,000) |
| 11 | applied | Yang et al. Table I gives the LRW state of the art as "83.0% [20]", the Stafylakis and Tzimiropoulos value; Table III repeats 83.0% for 3D+2D. | Appendix M12 entry ("83.0% (also listed for 3D+2D by [3])"); M12 audit |

Counts: 10 applied, 1 applied in part, 0 rejected.
