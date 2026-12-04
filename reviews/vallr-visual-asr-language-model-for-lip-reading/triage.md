# Triage of the evaluation (22 findings)

Accepted 22, rejected 0. Verdicts unchanged (M06, M07, M12 standard; M03, M11 not reported); M12 matched count changed from 37 to 91 (usual approach redefined).

| # | Decision | Evidence checked | Change made |
|---|---|---|---|
| 1 | accepted | Teng et al. Table 1: "Ours(V-ASR)✓Video NLLB(1.3B) - 223 17.1 438 17.3"; Stage 1 initialized from Auto-AVSR (Sec. 3) | M06 state of the art now 17.3% LRS3 / 17.1% LRS2 with full 438 h / 223 h and Auto-AVSR initialization; slots, audit and notes (c16, c17) updated |
| 2 | accepted | SynthVSR Sec. 4.6: 16.9% (18.2% without LM), public data only; USR 2.0 "∼2500 hours" (Sec. 1) | M06 names SynthVSR 16.9% as best public-data result with its conditions; M07 USR 2.0 line states LRS2+LRS3 labels and about 2500 h; "1.1 points below VALLR" removed |
| 3 | accepted | llm_phoneme prior hits 2 (VSP-LLM; Sensors 2021 citing Fenghour 2020); arxiv-2012.07528 uses a pre-trained GPT; target ref. [15] is El-Bialy et al. 2023 | Novelty narrowed to "generative LLM fine-tuned to map phoneme strings to sentences"; Fenghour 2020 GPT scoring credited in Verdict; arxiv-2012.07528 added and cited; the 2 hits and El-Bialy (named by citation) reported in Appendix |
| 4 | accepted | strings found in extra.json, the review JSON and the appended M06 audit field | Rewritten as plain data; grep over all JSON and appended audit keys is clean |
| 5 | accepted | audit lists 7 decoders; extra.json still said 4; arxiv-2012.07528 is a separate paper | 7 used everywhere; version note corrected; arxiv-2107.00692 marked same group as Shillingford et al.; Appendix states the counts are mentions incl. surveys and dataset papers |
| 6 | accepted | USR Sec. 4.2 (rest of LRS3 unlabelled); USR Table 5/6 LM column: 21.5% and 15.4% with LM, 16.0% LRS2 without | M12 states the unlabelled data; LRS2/LRS3 ordering argument now uses 16.0% (no LM) against 21.5% (with LM), labelled as inference |
| 7 | accepted | Table 6 isolates the intermediate, Table 5 the LLM size | M12 says what Secs. 5-5.1 isolate; Verdict marks the language-stage point "(inference)" as "the remaining lever" |
| 8 | accepted | 37 of 128 is a minority; spread terms at most 37 | M12 usual approach is now "one WER per system without spread", at least 91 of 128 (slots matched 91); "tabulate" replaced by "mention" |
| 9 | accepted | Table 3 caption: "Our method achieves competitive performance with other methods" | Caption credited first in the claims-outrun bullet (notes t120) |
| 10 | accepted | rule text; Table 6 vs Table 5 | M06 reason: decomposition has read priors, Table 6 isolates the intermediate; M07 reason: no prior for the generative-LLM stage, but one dataset, no seeds, no non-LLM second stage, so ahead is not met |
| 11 | accepted | Teng et al. Stage 2 augmentation (Sec. 3); arxiv-2609.20839 abstract (30.3% to 29.7%) | M07 next-step bullet reframed as the comparison on VALLR's set-up, citing [concurrent] and [later] work |
| 12 | accepted | appended tally keys repeated the published key=value design and SynthVSR | tally_<slug> keys rewritten from this review's usual approach and state of the art; published keys untouched |
| 13 | accepted | M03/M11 cells | Cells now hold only the missing item ("ViT initialization not stated"; "No overlap check against LLM text") |
| 14 | accepted | Crossref: ICASSP 2026; arXiv 2025-07 | Text says "2025 preprint"; reference note gives both; notes c12 role set to sota |
| 15 | accepted | Verdict USR mention | [concurrent] added in Verdict |
| 16 | accepted | Crossref 10.21437/Interspeech.2019-1669, pp. 4135-4139 | Reference 2 gives Interspeech 2019 and DOI; first public kept 2018-07 |
| 17 | accepted | regexes are bare mentions | "name" changed to "mention", surveys noted |
| 18 | accepted | source is lower case | Bullet rewritten; quotes now in source case |
| 19 | accepted | t96/t97 and question entry_ids pointed to dropped code entries | Pointers and the code question removed |
| 20 | accepted | equal labelled hours only | verdict.json position rewritten ("equal labelled hours (plus unlabelled video)") |
| 21 | accepted | extra.json same_group_priors | Appendix line added |
| 22 | accepted | t25 does not support the Llama/LoRA wording | Row 4 remapped to c5, t119, t5 and the audit count (claim table numbering changed after rewrite) |
