# Triage of the evaluation (17 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Sec. 3.3 gives a CTC interval [−0.154, −0.014] excluding zero, as well as the projector interval | M03 paragraph now names both factors, both with the residual adapter |
| 2 | applied | The zero-layer row still uses the Qwen3-ASR decoder, adapter and beam 8; the native baseline is not in Table 2 | Verdict, verdict position, row and LinkedIn now say the two bridge layers account for 0.11 of the 3.81 points (inference) and that no run separates decoder from interface, as Sec. 3.2 and Sec. 4 concede |
| 3 | applied | Sec. 3.2: 40 million hours belong to AuT; the audio encoder is unused; Omni pretraining is 3 trillion tokens | M03 paragraph; notes t10 text and new entries t52-t54 |
| 4 | applied | Sec. 3.2 and Sec. 4 state the beam difference; Sec. 3.2 disclaims data-matched superiority | Claims bullets now target the Abstract and Conclusion and credit Sec. 3.2/Sec. 4; Table 1 bullet notes the Sec. 3.2 disclaimer |
| 5 | applied | VALLR-Pin Sec. III-A (Paraformer-based SANM encoder) with LLM refinement through N-best text; JEP-KD uses a pretrained ASR model as teacher | Verdict novelty sentence reworded and VALLR-Pin's interface named; JEP-KD added to M03 and Appendix as same-group prior; M06 table note now says none uses CIF outputs as queries into a separate pretrained decoder; Lip2Vec LRS3 figure removed |
| 6 | applied | Ma et al. Table 3: 1,520 h row 8.1±0.05 mean, 8.0 best of ten runs | M06 state of the art gives best of ten and mean; M12 notes that Table 1 quotes best runs |
| 7 | applied | Speaker-split leg meets the three-paper rule (LipFormer, SIFLip, Cascade-free); variability leg rests on Ma et al. alone; bootstrap intervals count as variability | M12 table cell now shows the seen-speaker-split design (8 of 14); verdict stated as behind on speaker split, crediting the bootstrap intervals; the two unseen-speaker values are labelled as different splits; Verdict wording fixed |
| 8 | applied | Per-review tally entries carried table-wide state of the art and usual approach with older timing | The tally entries under this review's key now carry this review's usual approach and state of the art (VALLR-Pin 7.89% prior; SIFLip 32.16% prior); "earlier entry" changed to "also prior"; published tally and ledger_tally untouched |
| 9 | applied | Kim et al. Sec. 4 calls ASR Pre-train a baseline | M03 now says Kim et al. test an ASR-pretrained decoder as a baseline |
| 10 | applied | "lightweight" appears in the Abstract alone; dimensions are given in Sec. 2.2 | Bullet relocated to the Abstract, credits Sec. 2.2 dimensions; M13 cell "No parameter count, GPU time or latency" |
| 11 | applied | "consistent bridge-depth trend" is in Sec. 5; Sec. 3.3 and Sec. 4 note the interval includes zero | Bullet now aims at the Conclusion against the authors' own caveat |
| 12 | applied | Fig. 2 caption: paired 95% utterance-bootstrap CIs | M06 interval labelled paired bootstrap 95% |
| 13 | applied | VALLR-Pin Sec. IV-D integrates dual decoding and LLM refinement into Ma's model; CMLR-only training follows from the matching 9.10 | M06 state of the art and M03/M06 table cells reworded; LinkedIn says "on CMLR" |
| 14 | applied | Sec. 3.1 normalizes references but not hypotheses | New question on rescoring Table 1 priors; CIF-drift question dropped (raised by the authors in Sec. 4); M11 note |
| 15 | applied | Appendix listed CMLR paper as read without a table entry; recall values come from the published tables' seed sets | CMLR read entry added to the M12 table; recall values labelled with their seed set |
| 16 | applied | The projector pattern counts mentions | M06 usual approach says pattern match, mentions, upper bound |
| 17 | applied | The target gives bootstrap intervals for ablation differences but none for the 7.97% headline | "neither headline value carries a seed spread or interval" |

Accepted 17, rejected 0.
