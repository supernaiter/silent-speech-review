Evaluator: a language model separate from the writer

# Evaluation: FastLR (arXiv 2008.02516, ACM MM 2020)

Checked against the source text of arxiv-2008.02516 (it is the target article, arXiv v2, MM '20 camera-ready layout), arxiv-1809.02108, arxiv-1806.06053, arxiv-1611.01599, arxiv-1611.05358, arxiv-2602.19316 and arxiv-2605.28456, plus a web search for earlier non-autoregressive lip or audio-visual recognisers.

## What holds

- Standing. "Below the best" is correct. 67.2% (NPD9) and 73.2% (no NPD) are in Tables 4-6. 48.3% (TM-seq2seq + LM) and 49.8% / 65.0% (TM-seq2seq / TM-CTC, no LM) are in Table 4 of arXiv 1809.02108. FC-15 has 64.8% greedy and 55.0% with the T2 LM in Table 1 of arXiv 1806.06053. I found no stronger LRS2 visual-only result before 2020-08: the others I know, such as spatio-temporal fusion (ICCV 2019) at about 51.7%, are weaker than 48.3%. The label-matching caveat is stated correctly in `standing.basis` and in M06. FastLR's footnote 5 confirms that the authors lacked MV-LRS, and Sec. 4.2 confirms the frozen front end pretrained on MV-LRS.
- Today. USR 2.0 reaches 12.6% V-WER on LRS2 with 656 h labelled and 2,649 h unlabelled data (arXiv 2602.19316, Table 8). Yeo et al. give 16.8% / 17.7% / 24.7% with RTF 0.86 / 0.14 / 0.09 (arXiv 2605.28456, Table 4 and Sec. 5.4). The arithmetic 67.2 − 16.8 = 50.4 is correct.
- M07 numbers. Table 5 gives 73.2% → 67.2%, which is 6.0 points, and 11.94x → 5.81x, a ratio of 0.49, so "halving" is correct. Sec. 3.4 calls NPD rescoring "a common practice in non-autoregressive neural machine translation".
- Quotes. "all without exception suffer from high inference latency" is in Sec. 1. "slight WER absolute increase of 1.5% and 5.5%" is in the Abstract. "other datasets beyond GRID and LRS2" is in Sec. 4.6. "does not require auto-regression" is in arXiv 1809.02108, Sec. on inference time. The CTC models are listed under "Autoregressive Models" in Tables 3-4, and the CTC decoder is "thrown away" at inference (Sec. 4.5). Latency excludes the front end and uses batch size 1 (Sec. 4.7.1).
- Counterexample hunt for M06. I found no lip-reading or audio-visual recogniser before 2020-08 that predicts the output length and fills the positions in parallel without CTC. That covers mask-predict, CIF/integrate-and-fire and NAT-style length-token variants. The 37 integrate-and-fire or non-autoregressive matches in the collection's lip/face video papers are all the target or later. The only one inside the concurrent window (arXiv 2101.03149) is a separation paper, and its "mask-prediction" is a spectral-mask loss. The web search turned up only FastLR itself, length-predicting ASR (Chen et al., arXiv 1911.04908; CIF, arXiv 1905.11235) and later work. The design-novelty sentence is therefore correct as a statement of fact.
- Citations. All DOIs, arXiv ids, venues, years and pages match their titles: 10.1145/3394171.3413740, 10.1109/TPAMI.2018.2889052 (vol. 44(12), 2022), 10.21437/Interspeech.2018-1943, 10.1109/CVPR.2017.367, 10.1109/SLT.2018.8639643, 10.1109/ICASSP40776.2020.9054250 / 1905.11235, 1611.01599, 2602.19316 (ICLR 2026) and 2605.28456. The prior, concurrent and later labels are correct.
- Format. The body is 6,813 characters by the gate's count. It is in English, and I found no pipeline words before the Appendix. `short` has no slot codes. There is no M12 section. The state-of-the-art cells hold "–" except where the task and condition match.
- linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/fastlr-non-autoregressive-lipreading-model-with-integrate-and-fire, as required.

## Findings

1. **Major. M06 `ahead` rests on rule (a), but the component is transferred, and neither (b) nor (c) holds.**
   - Text at fault (Verdict): "The decoder (M06) is ahead by design: none of the 13 earlier sentence-level lip readers in the Appendix predicts the output length and then fills every position without CTC." The same claim appears in the M06 section ("The design is ahead"), the table row and `slots.json` M06.
   - Evidence: the integrate-and-fire length mechanism comes from audio ASR, and the authors credit it (CIF, arXiv 1905.11235, Sec. 1 and 3.4). Length-predicted parallel decoding also already existed in MT (NAT-FT, cited in Sec. 1) and in ASR (arXiv 1911.04908). SKILL.md step 4 says a component that existed elsewhere and is first made to work for this task is judged under (b) or (c), not (a).
   - (b) fails. The review itself says FastLR at 73.2% is worse than the earlier parallel decoders FC-15 (64.8%) and TM-CTC (65.0%).
   - (c) fails. Parallel, single-pass sentence decoding of lip video was already shown by every CTC lip reader. The review cites LipNet, FC-15 and TM-CTC, and arXiv 1809.02108 states the latency benefit explicitly. The only thing that is new is a different way of being parallel, and no matched result shows it gains anything.
   - The writer's lessons also say "A novel component shown once is 'standard'".
   - Fix: set M06 to `standard` in the Verdict, the M06 section, the table and `slots.json`. Keep the sentence that no earlier lip reader predicts length without CTC as a statement of novelty with no demonstrated gain. Rewrite the second Verdict sentence, for example: "The decoder (M06) is new to lip reading, since no earlier lip reader predicts the output length and fills every position without CTC, but it is standard by result: it trails the earlier parallel CTC decoders and is never compared with the CTC head it trains on its own encoder." `standing.at_publication` stays "below the best". The LinkedIn line "new to lip reading" can stay.

2. **Minor. The M06 state-of-the-art cell gives the wrong condition.**
   - Text at fault: "16.8% LRS2 WER, non-autoregressive decoder, 223 h LRS2 (2026)". The same wording is in `slots.json` M06 `sota`.
   - Evidence: the 223 h is only the LRS2 fine-tuning set. Table 4 of arXiv 2605.28456 says all its models use "the USR 2.0 visual encoder", which Sec. 4.2 identifies as USR 2.0 Huge. That encoder was trained on LRS2+LRS3+VoxCeleb2+AVSpeech (arXiv 2602.19316, Sec. B), and the decoder is the 7B diffusion LLM Dream-7B.
   - Fix: "16.8% LRS2 WER, diffusion-LLM decoder (7B) on the self-supervised USR 2.0 Huge encoder, fine-tuned on 223 h LRS2 (2026)".

3. **Minor. An inference is marked as a calculation.**
   - Text at fault: "FastLR is 50.4 points behind, a gap carried mostly by encoder and pretraining data<!--calc-->."
   - Evidence: only 50.4 is arithmetic. The attribution of the gap is an inference. It is supportable from the papers: on the same encoder, Yeo's autoregressive Transformer reaches 24.7%, while FastLR's own autoregressive reproduction reaches 61.7%.
   - Fix: "FastLR is 50.4 points behind<!--calc-->; most of the gap lies outside the decoder, since the autoregressive Transformer on Yeo's encoder already reaches 24.7% [5] against 61.7% for the authors' own (Table 4)."

4. **Minor. "Cheaper" is unsupported.**
   - Text at fault (M07): "The cheaper alternative goes untested: an external language model takes FC-15 from 64.8% to 55.0% [3]."
   - Evidence: no source times LM beam search on a CTC lip reader against nine parallel teacher scorings. The 55.0% uses a beam search with shallow fusion (arXiv 1806.06053, Sec. 3.2).
   - Fix: "The obvious alternative goes untested: …".

5. **Minor. The authors' novelty claim for NPD is not addressed.**
   - Text at fault (M07): "Standard: the authors describe the rescoring as common practice in non-autoregressive translation (Sec. 3.4)."
   - Evidence: the Abstract and Sec. 1 claim "a novel Noisy Parallel Decoding (NPD) for I&F". The new part is generating candidates by scaling the integrate-and-fire weights with a length bias (Eq. 2). The rescoring itself is taken from NAT.
   - Fix: add one clause, for example: "…; what the authors call novel is only the length-bias scaling of the integrate-and-fire weights (Eq. 2), a length-beam analogue of NAT's length candidates."

6. **Minor. The GRID comparison with WAS leaves out its conditions.**
   - Text at fault: "and trails WAS at 3.0% [6]".
   - Evidence: WAS was pretrained on the large BBC LRS data before being fine-tuned on GRID (arXiv 1611.05358, Sec. 5.4 and Table 8). FastLR's GRID model is trained from scratch on the split of Assael et al. (Sec. 4.1, 4.2). WAS's GRID split is not stated to be the same.
   - Fix: "…and trails WAS at 3.0%, a model pretrained on BBC sentences [6]."

7. **Minor. The source for "faster CTC decoder" is weak.**
   - Text at fault: "times no CTC decoder, though one was reported faster than the Transformer [3]".
   - Evidence: [3] reports per-batch processing time for a batch of 100 (Table 1: FC-15 0.34 s, TM 0.41 s). That is not decoding latency at batch size 1. The explicit statement is in [2] (Inference time: "Decoding of the TM-CTC model does not require auto-regression…").
   - Fix: cite [2], or write "one was reported faster per batch than the Transformer (0.34 s vs 0.41 s for 100 samples) [3]".

8. **Minor. The LinkedIn text overstates the similarity of the 2026 reranking.**
   - Text at fault (linkedin.txt): "a 2026 non-autoregressive decoder reaches 16.8% with the same kind of length-candidate reranking."
   - Evidence: Yeo et al. rerank with sequence-confidence and length-prediction scores plus an iteration penalty (arXiv 2605.28456, Sec. 5.3). They use no autoregressive teacher.
   - Fix: "…reaches 16.8% by reranking length candidates with confidence and length scores instead of an autoregressive teacher."

Count: 8 findings (1 major, 7 minor).
