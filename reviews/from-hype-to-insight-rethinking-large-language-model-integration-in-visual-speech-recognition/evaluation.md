Evaluator: a language model separate from the writer

# Evaluation: From Hype to Insight (arxiv-2509.14880)

Date: 2026-12-11. Sources: the target's source text (v3; arXiv v1 abstract checked, same 24.7% / 47.0% figures, v1 dated 18 Sep 2025), source texts of arxiv-2605.28456 (DLLM-VSR), arxiv-2411.02256 (USR, 2024), arxiv-2302.10915 (Chang et al.), arxiv-2602.19316 (USR 2.0), notes.json, both audits, Crossref and the arXiv API for every DOI and arXiv id.

Checked and correct: every target number quoted (Tables 1-5, Sec. 2, 4.1, 4.2, 4.4); 3.6 points / 12.7% relative, 7.1 vs 3.0, 3.1, 4.2 arithmetic; Table 5 AV-HuBERT rows equal the AV-HuBERT* row of Table 2 (38.0 / 28.7); WildVSR ordering in Table 1; prior / [concurrent] / [later] labels for refs 2-8 (Llama-AVSR 2024-09-18, Personalized lip reading 2024-09-02, Liu et al. 2025-05-27, USR 2.0 2026-02-22, DLLM-VSR 2026-05-27); all five DOIs resolve to the stated titles, venues and pages. Body from Verdict to Appendix is 6,838 characters (within 7,000).

## Findings

1. **Major. M06 state of the art compares unmatched conditions.**
   Text: "an LLM decoder now reaches 19.4% on LRS3 (DLLM-VSR, 2026 [7] [later]), 5.3 points below the paper"; slots M06 sota "19.4% LRS3 with an LLM decoder".
   Evidence: DLLM-VSR Table 1 gives 19.4% only with the USR 2.0 encoder (3,305 pretraining hours, 433 labelled) and validation-tuned reranking; the paper's 24.7% uses 657 labelled and 1,759 unlabelled hours. The matched row is in the same table: "Ours – AV-HuBERT Dream-7B 1,759 433 21.9". The 5.3-point gap mixes encoder, pretraining hours and labelled hours.
   Fix: state 21.9% (AV-HuBERT, 1,759 / 433 h, later) against the paper's 25.7% at the same hours (3.8 points<!--calc-->), and give 19.4% with its conditions (USR 2.0 encoder, 3,305 h). Change the slot cell accordingly.

2. **Major. False claim about the best LRS3 result without an external language model.**
   Text: "the best figure without an external language model is 17.6% with a hybrid CTC/attention decoder (2026) [3]."
   Evidence: Chang et al. (arXiv 2302.10915, ICASSP 2024; the target's own reference [2]) report 12.8% LRS3 WER and state no external LM was used ("new state-of-the-art word error rate of 12.8%"); USR (2024) Table 5 also lists ViT3D-CM 17.0% and SynthVSR 16.9%. All are prior.
   Fix: qualify the condition ("with public data under about 3,300 hours", or "with at most 656 labelled hours") or name 12.8% (100,000 labelled hours) as the overall best.

3. **Major. Later and concurrent evidence against the central conclusion is missed.**
   Text: Verdict and "Where the claims outrun the evidence" argue the encoder-bottleneck conclusion only from the paper's own tables and Llama-AVSR.
   Evidence: DLLM-VSR keeps the same AV-HuBERT encoder at 1,759 / 433 h and changes only the decoder: "Replacing the LLM decoder with a DLLM decoder further reduces WER from 24.9% to 21.9%" (Sec. 5.1), against 28.6% for the S2S decoder. Its Table 1 also lists the [concurrent] Omni-AVSR (Cappellazzo et al., ICASSP 2026, Qwen2.5-7B) at 24.9% under the same hours. A decoder-only change of 3 points at matched encoder and data contradicts the paper's statement that "decoder-focused strategies alone offer limited potential" (Sec. 5). The review never cites this, though it cites DLLM-VSR for its 19.4%.
   Fix: add one bullet under "Where the claims outrun the evidence" citing DLLM-VSR [later] and Omni-AVSR [concurrent], labelled as such (they do not count as missed citations, but they bear on whether the conclusion holds today).

4. **Major. Standing "today" is not on the declared task.**
   Text: verdict.json standing.task "... no pseudo-labels, self-training or language-model rescoring (the paper's Sec. 2 rule)"; standing.today "17.6% LRS3 ... and in-training pseudo-labels [@haliassos2026usr2]"; Verdict sentence 1 "USR 2.0 now reaches 17.6% with in-training pseudo-labels".
   Evidence: USR 2.0's result uses pseudo-labels, which the declared task excludes. Under the declared rule the best today is DLLM-VSR's 21.9% (AV-HuBERT, 1,759 / 433 h, [later]); the 19.4% row uses the USR 2.0 encoder, itself trained with pseudo-labels.
   Fix: give 21.9% [later] as today's best under the rule, and keep 17.6% as a second figure explicitly labelled as the pseudo-label condition.

5. **Major. M06 usual-approach count is a keyword mention count shown as a design count.**
   Text: "198 of 514 sentence-level lip-reading studies name an attention decoder and 193 a CTC decoder"; table "Attention encoder-decoder (198)"; slots M06 matched 198.
   Evidence: the audit key for this review says "mentions; ... related-work mentions included (upper bounds)"; the 198, 193 and 91 overlap (a hybrid CTC/attention paper matches all three), and the audit's earlier topic key gives hybrid CTC/attention as the usual design. The brief requires table counts to be design counts with denominators, or matched=null.
   Fix: set M06 matched to null (or classify designs), name the usual approach as "trained CTC, attention or hybrid CTC/attention decoder", and keep the mention counts only in the Appendix, labelled as such. If a count is shown, use the design count "3 of 3 prior LLM-decoder designs use VSP-LLM-style projection + LoRA/QLoRA".

6. **Minor. VALLR not addressed in the LLM-decoder state of the art.**
   Text: "an LLM decoder now reaches 19.4% on LRS3".
   Evidence: VALLR (arXiv 2503.21408, 27 Mar 2025, ICCV 2025; target reference [32]; [concurrent]) reports "lowest WER on the LRS3 dataset at 18.7%" with an LLM stage at 30 labelled hours (notes c27), while its Table 2 caption says 22.1% (notes c29).
   Fix: mention VALLR's 18.7% with its internal inconsistency, or state why it is excluded (phoneme-to-LLM pipeline, inconsistent reporting).

7. **Minor. Prior pseudo-label result attributed only to concurrent work.**
   Text: M03 "**State of the art:** USR 2.0 (2026) [3] reaches 21.5% at the paper's 1,759 pretraining and 433 labelled hours with in-training pseudo-labels".
   Evidence: USR (Haliassos et al., NeurIPS 2024, arXiv 2411.02256, prior) already reports 22.3% VSR at 433 labelled + 1,326 unlabelled hours without LM ("Our top model obtains 22.3% WER for VSR"; 21.5% only with LM shallow fusion, Sec. 5.2).
   Fix: name USR (2024) as the prior 22.3% under that condition; keep USR 2.0 as [concurrent].

8. **Minor. "than it admits" is unfair to Sec. 4.1.**
   Text: "the paper's own matched rows at 657 hours (28.3% against 24.7%) show a larger decoder gain than it admits."
   Evidence: Sec. 4.1: "Training on the combined 657h corpus yields the largest gains: even the 1B decoder outperforms AV-HuBERT". The conflict is with the abstract ("scaling and adaptation yield limited improvements") and Sec. 5 ("only small WER improvements").
   Fix: "... show a larger decoder gain than the abstract and conclusion (Sec. 5) convey, although Sec. 4.1 reports it."

9. **Minor. The paper's own frozen-encoder test is omitted from the Verdict.**
   Text: "the encoder is updated in the Table 2 and Table 4 runs and never swapped or probed".
   Evidence: Sec. 4.4 runs Table 5 "with the encoder frozen", which is the authors' direct test of the claim, and Sec. 3.2 says unfreezing is reported explicitly. The review addresses Table 5 only in a later bullet.
   Fix: add "the one frozen-encoder comparison (Table 5, 7B) yields a 0.2-point gap and an AV-HuBERT row identical to the released checkpoint".

10. **Minor. State-of-the-art cells under different conditions.**
    Text: slots M12 sota "17.6% LRS3 [@haliassos2026usr2]"; M02 "17.6% at 656 labelled h"; M03 "21.5% at 433 labelled h".
    Evidence: M12 is the evaluation protocol, not a recognition result; M02 and M03 values use pseudo-labels and 2,649 or 1,326 extra unlabelled hours, not the paper's supervision.
    Fix: M12 "–"; M02 and M03 either "–" or labelled "with pseudo-labels".

11. **Minor. M07 verdict versus cell.**
    Text: M07 choice "No external language model stated", verdict not_reported.
    Evidence: SKILL.md frequent errors: no not_reported with a filled cell. The paper gives no decoding or LM settings at all.
    Fix: cell "Decoding and LM settings not reported" (verdict unchanged), or verdict standard if absence of an LM is taken as stated.

12. **Minor. Process note in the Appendix and JSON.**
    Text: md Appendix "BRAVEn (target reference 5) is not in the collection and is described from the target's Table 1"; extra.json and <slug>.json verification_status "BRAVEn is not in the collection."
    Evidence: rules ban scope notes about the collection in published text and JSON.
    Fix: "BRAVEn values are those listed in the target's Table 1."

13. **Minor. Reference 7 venue.**
    Text: "*arXiv preprint*, 2026. arXiv:2605.28456".
    Evidence: arXiv record comment: "Accepted to EMNLP 2026".
    Fix: venue "Proc. EMNLP 2026 (accepted); arXiv:2605.28456".

13 findings: 5 major, 8 minor.
