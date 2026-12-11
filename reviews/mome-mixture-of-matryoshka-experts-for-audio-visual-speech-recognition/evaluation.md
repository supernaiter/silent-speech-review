Evaluator: a language model separate from the writer

Evaluation of the MoME review (`mome-mixture-of-matryoshka-experts-for-audio-visual-speech-recognition.md`, verdict.json, slots.json, audits, linkedin.txt). Date: 2026-12-11.
Sources checked: target text `papers/arxiv-2510-04136-mome/source/text.txt` (arXiv v1, 5 Oct 2025; the target itself) and its PDF page 7 (Table 1, Table 2, Fig. 3); comparator texts arxiv-2503.06362 (Llama-MTSK), arxiv-2409.12319 (Llama-AVSR), arxiv-2503.11315 (MMS-LLaMA), arxiv-2511.07253 (Omni-AVSR), arxiv-2409.12370, arxiv-2502.10447, arxiv-2505.14336, arxiv-2606.29632; Crossref for all six DOIs.

Checks that passed: every Table 1 / Table 6 / Table 7 / Table 8 number quoted in the review matches the target; 8 of 8 (Table 1) and 7 of 8 plus one tie (Table 6, LRS3 (4,2) 0.9 = Llama-MTSK SS 0.9) are correct, so 15 of 16 holds; 2.1 points / 33% and 0.6 points / 17% are correct; Table 7 DR deltas (+0.7 at LRS2 (16,2), 0.0 to 0.3 elsewhere) are correct; the Table 8 WER column (4.1, 3.6, 2.9) does equal the LRS3 (16,5) values of Llama-AVSR, Llama-MTSK SS and MoME-23/4-MHSA in Table 1; the recipe match (10 epochs AdamW; babble-noise training in both) holds; chronology labels are right (Llama-MTSK 2025-03, MMS-LLaMA 2025-03, MoHAVE 2025-02, EVA 2024-09 prior; Llama-SMoP 2025-05 and Omni-AVSR 2025-11 concurrent); all six DOIs and four arXiv ids resolve to the stated titles, venues and years; no later wiki study (e.g. VIB-AVSR, 2606.29632) reports a matched one-model four-rate result, so "still the lowest under that condition" stands; body 6,825 characters by the gate; `short` has no slot codes; no pipeline words before the Appendix.

## Findings

1. **Major. "Full resolution" / "full rate" mislabels both sides of the second standing comparison, and hides that the prior is ahead on tokens.**
   Text: Verdict "at full resolution (Whisper-medium, Llama 3.1-8B) it is only level, 0.9% at (4,2), as MMS-LLaMA [3] with the same 433 h"; M03 State of the art "for full-rate LRS3 AVSR with an LLM recogniser, MMS-LLaMA [3] (2025) reports 0.9% with 433 h"; M03 table cell "0.9% LRS3 at 433 h, full rate"; verdict.json `basis` "at full resolution".
   Evidence: (4,2) is a compressed setting (audio pooled by 4, video by 2; target Sec. 4.1), and the target itself reports a separate "no-compression case" (Sec. 4.x, Table 5). MMS-LLaMA is the opposite of full rate: "achieves state-of-the-art performance with a WER of 0.72% while using only 3.5 tokens per second" (arxiv-2503.11315 abstract), and its 433-h 0.9% row uses Llama 3.2-3B ("Whisper AV-HuBERT LLaMA 3.2 3B 433 2.4 0.9", Table 1). With 50 Hz Whisper and 25 Hz AV-HuBERT features, MoME's (4,2) is about 25 tokens per second and even (16,5) about 8, while MoME at (16,5) with the 8B LLM gives 1.4-1.5% (Table 6) (evaluator's inference from the encoders' frame rates). So the prior reaches 0.9% with a smaller LLM and fewer tokens than any MoME rate pair, which bears directly on MoME's efficiency premise.
   Fix: replace "full resolution / full rate" with "at its finest rate pair (4,2)"; state MMS-LLaMA's conditions (Llama 3.2-3B, about 3.5 tokens per second, one fixed adaptive rate); add one sentence (marked `<!--calc-->`) that on tokens per second the prior single-rate system is ahead of every MoME pair, and carry the same change into the table cell, verdict.json `basis`, and linkedin.txt.

2. **Major. The M03 usual-approach count is a keyword hit count, not a design count, and the keyword does not measure the training regime.**
   Text: "of 510 earlier VSR and AVSR studies, 252 name end-to-end training or full fine-tuning"; table cell "End-to-end or full fine-tuning (252)" (slots.json `matched: 252`, tier "pattern match").
   Evidence: the audit's `design_regex` for this class is "end-to-end | fine-tune the whole or entire model | full fine-tuning"; "end-to-end" is used in most VSR/AVSR papers to describe the architecture (an end-to-end recogniser), not whether a pretrained backbone is fully fine-tuned, and related-work mentions are included. The writer brief (2026-11-25) and rules require a design count with denominator in the table, or `matched: null`. For the target's actual peer group (LLM recognisers) the usual approach is LoRA on a frozen LLM, which the text names but the count does not measure.
   Fix: set M03 `matched` to null (or to a read design count of LLM-recogniser adaptation regimes, e.g. LoRA among the prior LLM-decoder studies after reading), change the cell to "LoRA on a frozen LLM (Llama-AVSR, Llama-MTSK)", and reword the sentence to "252 of 510 mention end-to-end training (keyword matches, Appendix)" or drop the number.

3. **Major. The `ahead` by design omits priors the target itself cites for experts beside a frozen backbone, including the same group's earlier design.**
   Text: "neither has an LLM or several token rates, and none of the 510 shares a router across rates (Appendix)"; Verdict "neither earlier mixture-of-experts AVSR model ... uses an LLM or several rates".
   Evidence: the target's reference list cites parameter-efficient expert mixtures attached to frozen pretrained models: [54] Zadouri et al. 2023 ("Pushing mixture of experts to the limit: extremely parameter efficient MoE for instruction tuning", arXiv:2309.05444), [55] Cappellazzo, Falavigna, Brutti, "Efficient fine-tuning of audio spectrogram transformers via soft mixture of adapters", Interspeech 2024 (same first author), [13] Omni-SMoLA (CVPR 2024), [7] MoE-LLaVA (arXiv:2401.15947), and shared experts from [38] DeepSeekMoE. Rules require checking the target's reference list for priors missing from the population, naming them, and counting the same group's earlier designs. Without them a reader takes "sparse experts beside a frozen LLM" as new; it is new only within AVSR and in sharing one router across token rates.
   Fix: add one sentence to M03 naming these priors through the target's citation (labelled outside the VSR/AVSR population; [55] same group), bound the design novelty to "the first AVSR use, and the first router shared across token rates", and rest `ahead` explicitly on rule (b), the matched-result lead, which the evidence supports.

4. **Minor. Table 2 baseline described with the wrong cell.**
   Text: "Noise robustness (Table 2) is tested against Llama-MTSK MS, the weakest variant on clean LRS2 (8.9% against 6.4% for SS at (16,5), Table 1)".
   Evidence: at LRS2 (16,5) Llama-MTSK MSS has 9.0%, worse than MS 8.9% (Table 1); MS is the weakest variant only at (4,2), (4,5), (16,2) (4.8/5.9/6.4). Table 2 also includes Llama-AVSR, which the sentence omits.
   Fix: "the weakest variant in three of four clean LRS2 cells (4.8% against 3.4% for SS at (4,2), Table 1); the only other row is fixed-rate Llama-AVSR".

5. **Minor. VSR comparison mixes conditions.**
   Text: "the LRS3 VSR curves of Fig. 3 stay above about 29% WER, while Llama-AVSR reported 25.3% with the same 433 labelled hours [6] (Table I)."
   Evidence: Llama-AVSR's 25.3% is with Llama 3.1-8B and a LoRA-tuned encoder ("AV-HuBERT LLM + enc 28.3 25.3", Llama-AVSR ablation table) and no Matryoshka pooling; in Fig. 3 the target's own Llama-AVSR curve sits near 39% at rate 1, so Fig. 3 uses a different (unstated) LLM. The point that Fig. 3 gives no evidence for state-of-the-art VSR holds, but the numbers are not like-for-like; a stronger prior at 433 h also exists (BRAVEn 20.1%, listed in Llama-AVSR Table I).
   Fix: "Fig. 3 compares only the authors' own LoRA baselines under an unstated LLM; its lowest VSR value, about 29%, is above Llama-AVSR's 25.3% (Llama 3.1-8B, encoder tuned, 433 h) [6], so no VSR state-of-the-art claim is shown."

6. **Minor. "Two model sizes" undercounts the configurations.**
   Text: "over two datasets and two model sizes" (Verdict, M03 verdict line).
   Evidence: Table 1 uses Llama 3.2-1B (LRS3) and 3.2-3B (LRS2) with Whisper-small; Table 6 uses Llama 3.1-8B with Whisper-medium: three LLM sizes, two audio encoders.
   Fix: "over two datasets and three LLM sizes (1B, 3B, 8B)".

7. **Minor. FFN comparison cites a non-best baseline cell.**
   Text: "MoME-23/4-FFN has 4.0% on LRS3 at (16,2) and (16,5), against 3.3% (SS) and 3.5% (MSS)".
   Evidence: at LRS3 (16,2) the best Llama-MTSK value is MSS 3.2% (SS 3.3%) (Table 1).
   Fix: "against 3.2% and 3.5% (Llama-MTSK MSS) at (16,2) and (16,5)".

8. **Minor. "Only against the Matryoshka baselines" is too narrow.**
   Text: Verdict "the abstract's 'state-of-the-art performance across AVSR, ASR, and VSR tasks' holds only against the Matryoshka baselines."
   Evidence: Tables 1, 2, 6 and Fig. 3 also beat fixed-rate Llama-AVSR; against external systems (Fig. 1) the authors claim only "competitive WER results" (Sec. 4.2).
   Fix: "holds only against the authors' own LoRA baselines (Llama-AVSR, Llama-MTSK); against other systems the paper itself claims only 'competitive WER results' (Sec. 4.2)."

9. **Minor. Process wording in the Appendix.**
   Text: "M06, llm-avsr-token-rate-elasticity (topic table, appended)" and "Inclusion rule: the published rule (...)".
   Evidence: writer lessons ban process notes in the Appendix ("published table", "reused"); "appended" and "published rule" are the same kind.
   Fix: "M06, llm-avsr-token-rate-elasticity. Inclusion rule: the same VSR and AVSR population classified by how the main text sets ...".

10. **Minor. linkedin.txt overstates two points relative to the review.**
    Text: "At full resolution with an 8B LLM it is level with the best LLM systems trained on the same data (0.9%)" and "one inference-cost table reports WERs from a different rate than it states".
    Evidence: the first inherits finding 1 (MMS-LLaMA uses a 3B LLM at about 3.5 tokens per second; (4,2) is not full resolution). The second asserts provenance; the review only shows that the column equals the Table 1 LRS3 (16,5) values and that the timed model (MoME-15/3-MHSA) differs from the one whose WER matches (MoME-23/4-MHSA). Other LinkedIn statements (2.9% vs 3.5%, 433 h, 15 of 16 cells, 0 to 0.2 points at 8B, memory not measured) match the review and the paper.
    Fix: "At its finest rate pair with an 8B LLM it ties earlier LLM systems on the same data (0.9%), one of which needs far fewer tokens" and "one inference-cost table, stated at the finest rate, shows WERs identical to the coarsest-rate results of the main table".

Count: 10 findings (3 major, 7 minor).
