Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: arxiv-2511-07253-omniavsr (wiki text is v3, 26 Jan 2026; notes record v1 Tables I-III identical). Sources checked: target text (wiki), USR (arxiv-2411.02256, Sec. 5.1 and Table 4), UASR-LLM (arxiv-2510.22961, Sec. IV-A and Table II), Llama-MTSK (arxiv-2503.06362, Appendix Table IV), Llama-AVSR (arxiv-2409.12319, Sec. III), MoME (arxiv-2510.04136), MultiAVSR (mdpi-e14122310_multiavsr, received 2 May 2025, published 6 June 2025), Zero-AVSR (arxiv-2503.06273), the released Omni-AVSR README (raw.githubusercontent.com, main), Crossref for all six DOIs, arXiv API for all ten arXiv ids. Mechanical gate (check_review.py, run read-only): 0 FAIL, 1 WARN (papers read beyond budget), body 6,878 characters.

Checked and correct: every Table I, III and IV number quoted in the body; USR Large 22.3/1.2/1.1 and USR Base LRS3-only 34.3/1.9/1.6 (USR Table 4); UASR-LLM-L 21.4/0.87/0.80 in the 1759h/433h group; USR 2.0 21.5/1.3/1.0; "eight" passes (CA+CV+CACV = 2+2+4); LRS2 Llama-MTSK 9.3 vs 9.4-9.8 and 3.9 vs 4.5-5.0; the "-S and -T ... 7.9" text-table mismatch; the README facts (AV-HuBERT Large "pretrained on LRS3 + VoxCeleb2", `--rank 32 --alpha 4`, `--val-file lrs3_test_transcript.csv`); prior/concurrent labels (Llama-MTSK 2025-03 prior; UASR-LLM 2025-10, USR 2.0 2026-02, MultiAVSR 2025-06 concurrent); all arXiv ids and DOIs match their titles.

## Findings

1. **Major. The standing and the Table IV critique omit the audio encoder's and LLM's pre-training, and misstate which encoder was pre-trained on LRS3 plus VoxCeleb2.**
   Text at fault: Verdict "4.5 VSR points behind the best earlier one-model system at the same pre-training data, USR at 22.3/1.2/1.1% [2], and level on ASR and AVSR"; "today the [concurrent] UASR-LLM reaches 21.4/0.87/0.80% with the same hours"; claims section "though its encoders were pre-trained on LRS3 plus VoxCeleb2"; verdict.json `standing.basis` "Same labelled and pre-training hours"; M03 "USR 2.0 ... with the same hours".
   Evidence: Omni-AVSR's audio encoder is Whisper medium (Sec. III-A; README command uses `openai/whisper-medium.en`), weakly supervised on hundreds of thousands of hours, and the decoder is a pre-trained Llama 3.2-1B. Only the video encoder (AV-HuBERT Large) carries the LRS3 plus VoxCeleb2 pre-training. USR uses no external audio data. So the hours are matched only for the VSR path; the "level on ASR and AVSR" comparison sets a Whisper-plus-Llama system against one trained on 1,759 hours in total. UASR-LLM likewise uses WavLM-large as its speech model, Qwen 2.5-7B as LLM and full-face images (UASR-LLM Sec. IV-A "Model configurations", "without cropping to the lip region-of-interest"), so "with the same hours" is wrong for it too. The review's own Table IV critique (433 hours) is therefore right in direction but understated: the larger unlisted pre-training is the audio encoder's.
   Fix: restrict "same pre-training data" to the visual path ("at the same audio-visual pre-training for the video encoder"); say ASR/AVSR ties set a Whisper medium audio encoder and a pre-trained LLM against USR's 1,759 hours; change "its encoders were" to "its video encoder was ... and its audio encoder is Whisper medium"; rewrite `standing.basis` and the UASR-LLM/USR 2.0 "same hours" phrases to "same LRS3 labelled hours and LRS3 plus VoxCeleb2 audio-visual data, with different pre-trained audio models and LLMs" (UASR-LLM: WavLM-large, Qwen 2.5-7B). Ask the reader for the Whisper training-hours sentence in a named source before stating a figure.

2. **Major. The M06 state-of-the-art sentence is contradicted by a prior result read for this review.**
   Text at fault: "**State of the art:** no one-model, multi-rate system with the same encoders reports lower LRS3 WER than the paper's own 1.9% AVSR at (16,5) (2025), level with the per-rate multi-task Llama-MT and 0.1 below Llama-MTSK (Table I)".
   Evidence: Llama-MTSK [4], prior (arXiv 2025-03), one model over all four rate pairs, Whisper medium plus AV-HuBERT Large, Llama 3.1-8B, reports LRS3 AVSR 1.6% at (16,5) for its MS and MSS variants (Llama-MTSK Appendix Table IV: "Llama MS 1.0 1.1 1.5 1.6"; caption "We employ Whisper medium and Llama 3.1-8B"). That is lower than 1.9% with the same encoders. The 2.0% Llama-MTSK row in Omni-AVSR Table I is the authors' re-run at Llama 3.2-1B. The line also names the target itself as the state of the art, a known defect.
   Fix: "**State of the art:** Llama-MTSK [4] (2025), one model over the same four rate pairs with the same encoders and Llama 3.1-8B, reports 1.6% LRS3 AVSR WER at (16,5) (Appendix Table IV); Omni-AVSR reaches 1.9% at Llama 3.2-1B, where the authors' re-run of Llama-MTSK gives 2.0% (Table I)." Keep the table cell "–" or fill it with this result and its LLM-size condition.

3. **Major. M06 verdict `standard` does not follow the verdict rule given the review's own evidence.**
   Text at fault: "None of the 564 combines several rates with one model for three inputs (Appendix), so the scoped first claim holds." followed by "Verdict: standard"; slots M06 `"verdict": "standard"`.
   Evidence: rule (a) of the verdict table: `ahead` when none of the N earlier studies on the topic has the same design and the deciding priors were read and lack it. The M06 topic's inclusion rule explicitly asks "whether it also serves three input types"; the Appendix gives 0 of 564, the deciding priors ([4], [5]) were read, and the result is shown on two datasets (LRS2, LRS3), which meets the repetition condition. The review's reason ("Llama-MTSK's rate grid trained with one sampled rate per step as in the MultiRate Ensemble") is a recombination argument the rule does not provide for; under the rule a recombination that no prior has is a design difference. The accuracy cost (finding 2) belongs in the State of the art line, not in the design verdict.
   Fix: either set M06 to `ahead` (rule a: design; one set of weights serving three input types at selectable rates, 0 of 564 prior, priors [4] and [5] read) while keeping the cost and the 0.1-point margins in the prose, or add one sentence stating why rule (a) is not met (for example, that the topic boundary treats the combination as two existing components and why). Update `short`/Verdict wording if changed.

4. **Minor. The "consistently outperform Llama-AVSR" contradiction is understated.**
   Text at fault: "is contradicted on LRS2 (Table I)".
   Evidence: Table I LRS3 also contradicts it: Llama-AVSR ASR(4) 1.1 vs T and ST 1.2; ASR(16) 2.0 vs S 2.4; AVSR(4,2) 1.1 vs T 1.2; AVSR(16,5) 2.1 vs T 2.2.
   Fix: "is contradicted on both datasets (Table I): on LRS2 ... ; on LRS3 Llama-AVSR's 1.1% ASR at rate 4 beats T and ST at 1.2%, and its 2.0% ASR at rate 16 beats S at 2.4%."

5. **Minor. A Table V / Table I inconsistency bearing on the selection question is missed.**
   Evidence: Table V row λ = (1, 1.5, 1) on LRS2 reads 2.7, 4.4, 26.8, 28.3, 2.6, 4.0; Table I LRS2 Omni-AVSR-T reads 2.7, 4.5, 26.8, 28.3, 2.6 (4,2), 4.0 (16,5). Five of six cells match; ASR(16) differs (4.4 vs 4.5). That the ablation reproduces the reported LRS2 test cells suggests the weights were chosen on the reported LRS2 test set (inference).
   Fix: add to "claims outrun": "Table V's chosen row repeats the LRS2 Omni-AVSR-T test results of Table I in five of six cells (ASR at rate 16: 4.4 vs 4.5), so the loss weights appear to be selected on the reported test set<!--calc-->." Sharpen the question: "Were the loss weights of Table V chosen on the LRS2 test set, and why does its ASR(16) cell differ from Table I?"

6. **Minor. Wrong pages for Koumparoulis et al.**
   Text at fault: reference 5 "*Interspeech*, 2020, 3652–3656".
   Evidence: Crossref for 10.21437/Interspeech.2020-3003 gives pages 3510-3514.
   Fix: change to 3510–3514 in refs.json, .bib and the References.

7. **Minor. "one run each" is stated as fact.**
   Text at fault: Verdict "Margins over the same group's per-task baselines are 0.1-point averages from one run each"; LinkedIn "from one run each".
   Evidence: the paper reports no run count (notes t26); the README commands show one fixed `--seed 7`, which does not establish one run per cell.
   Fix: "0.1-point averages with no repeated runs or spread reported".

8. **Minor. The USR Large comparison omits that USR used the VoxCeleb2 data in semi-supervised fine-tuning.**
   Evidence: USR Sec. 5.1: "with semi-supervised fine-tuning (Section 3.2) when using extra unlabelled data"; Omni-AVSR uses VoxCeleb2 only through the video encoder's self-supervised pre-training. The two sides see the same raw audio-visual data but USR also pseudo-labels it.
   Fix: add the condition to the M03 paragraph: "USR Large also pseudo-labels VoxCeleb2 during fine-tuning; Omni-AVSR fine-tunes on the 433 labelled hours only."

9. **Minor. Process note in the Appendix.**
   Text at fault: "Known-item recall 0.857 (6 of 7; u-HuBERT added)."
   Evidence: writer lessons forbid process notes in Appendix parentheticals.
   Fix: "Known-item recall 0.857 (6 of 7)." and list u-HuBERT among the five designs only.

10. **Minor. LinkedIn text repeats findings 1 and 7 and mislabels the baselines.**
    Text at fault: "The best earlier one-model system at the same pre-training data, USR Large ... Level on audio"; "now reports 21.4/0.87/0.80% with the same hours"; "the authors' own per-task baselines ... from one run each".
    Evidence: findings 1 and 7; Llama-MT is a per-rate multi-task baseline, not per-task (Sec. III-A "Baselines").
    Fix: "USR Large, with the same audio-visual data for the video encoder, had 22.3/1.2/1.1%; Omni-AVSR is 4.5 points behind on lip reading and level on audio, where it adds a Whisper audio encoder"; drop "with the same hours" for UASR-LLM; "the authors' own per-task and per-rate baselines are 0.1-point averages with no repeated runs reported". Otherwise the LinkedIn numbers (26.8/1.2/1.0, 22.3/1.2/1.1, 21.4/0.87/0.80, five earlier models, 2020 multi-rate model, 433 hours, USR Base row) match the review and the sources.

Count: 10 findings (3 major, 7 minor).
