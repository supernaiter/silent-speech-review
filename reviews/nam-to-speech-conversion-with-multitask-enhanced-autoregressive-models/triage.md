# Triage: nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 3 decoder without heads 39.48%; MultiNAM paper Table II pooled 26.38/32.61% (one corpus, 7.96 h); target trains on 83.52 h incl. about 60 h synthetic (Secs. 3.2, 4.2); no run isolates the decoder | Verdict sentence 2 now credits decoder, heads and synthetic pairs together; M06 adds the decoder-alone comparison; M06 verdict kept `ahead` as best system of its time with more training data and no repeated runs stated |
| 2 | accept in part | Worse on MultiNAM S2 (40.10 vs 32.61); StethoText comparator is the Table 1 rerun; recognizer size unstated in the MultiNAM paper | `short`, first Verdict sentence and `standing.basis` now say three of four speakers and more training data; at_publication stays "new best" qualified in basis |
| 3 | accept in part | Lian 2019 abstract states attention sequence-to-sequence without time aligning and adaptive output length, not "autoregressive"; full paper not obtainable here | Verdict reworded to "attention sequence-to-sequence whisper converter without time alignment"; audit category renamed "attention or autoregressive decoding without input-output time correspondence"; notes l1 text qualified |
| 4 | accept | Parrotron (arXiv 1904.04169, Interspeech 2019, DOI 10.21437/Interspeech.2019-1789): encoder with spectrogram and phoneme decoders, atypical speech to one canonical voice | Named once in M02 as a precedent outside the population; reference added; counts unchanged |
| 5 | accept | MultiNAM paper Table II: pooled MFA-TTS S2 32.61% < 40.10% | M06 state-of-the-art line adds the S2 exception |
| 6 | accept | Pooled S2 comparison (2.30 h speaker, 40.10 vs 32.61) matches the paper's pooled scenario | Low-data sentence rebuilt on the S2 pooled comparison and marked as inference |
| 7 | accept | Target Sec. 4: StethoText S03-S12 "primarily intended for evaluating method performance in a zero-shot setting" | M12 state-of-the-art line credits the StethoText design (notes t49) |
| 8 | accept | Toda 2005 is a protocol, not a result on this task; CTC weights are on different main losses | M12 table cell set to "–"; M02 state of the art now the group's pooled CTC-head decoder (26.38/32.61%), weight comparison removed |
| 9 | accept | Internal rule letter | "(rule b)" deleted |
| 10 | accept | Restricted wording | Appendix: tier stated once as pattern match (keyword matches), each study labelled at its passage; per-topic parentheticals removed |

Counts: 8 accepted, 2 accepted in part, 0 rejected.
