Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: arXiv:2605.28456v1 (wiki pid arxiv-2605-28456-dllmvsr; text.txt sha256 matches the manifest, v1 dated 27 May 2026). Evaluated: the .md, verdict.json, slots.json, .json, audits, claims.md, notes.json, plan.json and linkedin.txt in this folder. Gate check: check_review.py gives 0 FAIL and 1 WARN (read budget), with 6,898 body characters.

Companion review: no USR 2.0 ("Pay Attention to CTC") review is on origin/main of silent-speech-review (eae34eb, 2026-12-11 05:15). Searching every local ref found none. I compared against the work-dir version instead: /mnt/project-files/automation/work/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition/.

## Findings

1. **major. The LRS2+LRS3 label exposure of the frozen encoder is an inference, and the review states it as fact. A public checkpoint without that exposure fits every figure the paper gives.**
   Text at fault:
   - Verdict: "by its authors' account the frozen USR 2.0 Huge encoder was trained with LRS2 and LRS3 transcripts [[4]], so the "LRS3-only" state-of-the-art claim does not hold."
   - M12: "The 19.5% therefore belongs in the 656-hour row … This undoes …"
   - Table M12: "encoder saw 656".
   - LRS2 bullet: "the encoder was trained on LRS2 transcripts".
   - verdict.json `short` and `standing.basis`.
   - linkedin.txt: "Its frozen USR 2.0 Huge encoder was, by its authors' account, trained with LRS2 and LRS3 transcripts".

   Evidence:
   - The target says only "We use frozen USR 2.0 Huge" (Sec. 4.2) and "USR 2.0 Huge or AV-HuBERT" (App. A). notes t37 records that it never names the checkpoint. extra.json verification_status records the same.
   - "By its authors' account" is wrong for both sets of authors. The USR 2.0 authors describe only their own fine-tuned Huge model ("All results for USR 2.0 refer to our Huge model, trained on LRS2 and LRS3 labelled data", App. C.1). They do not describe what DLLM-VSR froze.
   - USR 2.0 also has a self-supervised Huge stage: "For Huge, we pre-train using the Large USR hyperparameters … before semi-supervised fine-tuning" (USR 2.0 App. A).
   - The official repository (github.com/ahaliassos/usr2, README, "Pretrained Models") releases two Huge checkpoints, both on "LRS2+LRS3+Vox2+AVS" data:
     - a self-supervised encoder-only checkpoint ("Use these if you want to extract representations without any supervised fine-tuning");
     - a fine-tuned checkpoint (17.6%).
   - Both checkpoints cover the same 3,305 hours (223+433+1,326+1,323). So the review's "3,305 hours equal 656 labelled plus 2,649 unlabelled hours" cannot tell them apart.
   - The target's Table 1 column is headed "Encoder Pretraining Data (h)". It counts AV-HuBERT's 1,759 hours the same way, as all video seen in pre-training.
   - The reproduced frozen-encoder baseline of 25.8% (Sec. 5.1) points toward the self-supervised checkpoint. A fresh decoder on frozen features of a model that already reaches 17.6% with its own decoder would be unexpectedly weak. The review instead reads the 25.8% as a baseline "8.2 points worse than the encoder's published system".
   - Consequence: the condition the M12 `behind` rests on (labelled hours not counted) is not established. Three priors "meeting" it does not make the target fail it.

   Fix:
   - Set M12 to `not_reported`: the paper does not say which Huge checkpoint (self-supervised or fine-tuned) it froze, so its labelled hours cannot be placed.
   - Present the 656-hour reading as conditional: "if the fine-tuned checkpoint was used, …".
   - Drop "by its authors' account" everywhere, and drop "does not hold" from the Verdict, short, standing and linkedin.txt.
   - Reword the LRS2 bullet and the 25.8% point as conditional.
   - Keep the question to the authors, naming both released checkpoints.

2. **major. USR 2.0 is labelled [concurrent], but it was public more than 6 months before the target.**
   Text at fault: Verdict "[[4]] [concurrent]"; M06 and M12 State of the art "[concurrent]"; refs.json `haliassos2026usr2.first_public: "2026-02"`; extra.json `"timing": "concurrent"`.

   Evidence:
   - The ICLR 2026 OpenReview forum for "Pay Attention to CTC" (id sSbEEHNEsL) was created 2025-09-18. ICLR 2026 submissions became public in early October 2025.
   - The companion USR 2.0 review records `first_public: "2025-10"` ("ICLR 2026 OpenReview submission public 2025-10", its notes.json).
   - 2025-10 to 2026-05 is 7 months, so under rules.txt ("first public date incl. preprints") USR 2.0 is prior. The two reviews disagree on the date.
   - With USR 2.0 as prior, the review's own reassignment of the target to the 656-hour row makes the standing at publication "below the best" (17.6% earlier, same backbone), not "level with the best".

   Fix:
   - Set first_public to 2025-10, label [4] as prior, and rerun build_refs.
   - Restate the standing at 433 labelled hours as level with BRAVEn. Note that the fine-tuned USR 2.0 Huge reached 17.6% at 656 labelled hours before the target appeared (a different label condition).
   - Remove "[concurrent]" from the Verdict and from the M06 and M12 State of the art lines.

3. **major. The M06 "ahead, by matched result" claim is not a matched decoder comparison.**
   Text at fault:
   - "Against Llama-AVSR, same encoder family and 433 labelled hours (25.3%) [[5]], the gain is 3.4 points or 13% relative, about six five-seed standard deviations"
   - "Verdict: ahead, by matched result and as the first diffusion-LLM lip-reading decoder."
   - Verdict: "The decoder is ahead: … 21.9% against 25.3%".
   - linkedin.txt: "That is a real decoder gain".

   Evidence:
   - The 21.9% is the full system. Table 3 rows 4→6 show that 1.2 of the 3.4 points come from length-guided reranking plus the iteration penalty (23.1→21.9). The review rates that component (M07) `standard`. Its weights were grid-searched on validation data (Sec. 4.2).
   - The comparison also swaps the language model: Llama-3-8B for Dream-7B, which is Qwen2.5-7B with further masked-denoising training.
   - The part that isolates generation order is Table 2: the same Dream-7B with left-to-right commitment gives 24.3%, and confidence-ordered parallel decoding gives 23.1%.
   - That 1.2-point difference is about 2 of USR's Base five-seed SDs <!--calc-->. Each configuration is trained once ("each configuration is trained once", App. A).
   - The arithmetic (3.4, 13%, ×6) is correct; the attribution is not.

   Fix:
   - Keep `ahead` on rule (a): none of 529 earlier lip-reading studies uses a diffusion-LLM decoder, and the deciding priors were read.
   - Delete "by matched result" and "about six five-seed standard deviations".
   - State that the order effect at matched model and data is 1.2 points (24.3→23.1, Table 2), with no repeated runs.
   - In the Verdict, say that 3.4 points is the full-system gap, of which 1.2 comes from length reranking.
   - Change linkedin.txt to match.

4. **major. The standing misses stronger prior LRS3 lip-reading results. One of them sits in exactly the row the review moves the target into.**
   Text at fault: Verdict "level with the best earlier result at 433 labelled hours, BRAVEn's 20.1%", together with M12 "The 19.5% therefore belongs in the 656-hour row"; standing `prior_best`.

   Evidence:
   - VALLR (Thomas, Fish, Bowden, ICCV 2025, arXiv:2503.21408, first public 2025-03) reports 18.7% LRS3 VSR WER. It uses 30 labelled LRS3 hours, a visual front end trained on LRS2+LRS3 (Sec. 4.1, "trained on the LRS2 and LRS3 datasets"), no unlabelled video, and an LLM (Llama) decoder (Table 2).
   - silent-speech-review already has a published VALLR review (reviews/vallr-visual-asr-language-model-for-lip-reading). VALLR is also keyed in the M12 topic table used here.
   - Teng et al. (arXiv:2507.18863, first public 2025-07, prior) report 17.3% with an Auto-AVSR-initialised front end. That is a different labelled-data condition, but it is the kind of result the standing must exclude explicitly.
   - If the target belongs with systems trained on LRS2+LRS3 labels, as the review argues, VALLR is a prior better result with fewer labelled hours. If it stays at 433 LRS3-only hours, VALLR is excluded only because it uses LRS2 labels, and the review should say so.
   - Neither VALLR nor Teng is named. The target's own Table 1 also omits them, which is a missing-comparison finding the review could raise.

   Fix:
   - Add one sentence to the Verdict or M12 naming VALLR (18.7%, 30 LRS3 + 28 LRS2 labelled hours, LLM decoder; note the published review's reservation that the result is unexplained) and Teng et al. (17.3%, Auto-AVSR initialisation) as excluded from the 433-hour LRS3-only row, with the reason.
   - After the fix to finding 1, keep the standing at the 433-hour LRS3-only condition.

5. **minor. "Of any signal type" claims more than the search covered.**
   Text at fault: "No earlier study, of 529 in lip reading or of any signal type, uses a diffusion-LLM text decoder (Appendix)."

   Evidence: diffusion-LLM speech-recognition decoders predate the target by 8 to 10 months in audio ASR:
   - DIFFA (arXiv:2507.18452, 2025-07);
   - Whisfusion: Parallel ASR Decoding with Masked Diffusion (arXiv:2508.07048, 2025-08);
   - Audio-Conditioned Diffusion LLMs for ASR and Deliberation Processing (arXiv:2509.16622, 2025-09, LLaDA).

   The collection of 7,387 studies does not cover audio ASR.

   Fix: write "of 529 in lip reading or of 5,617 earlier silent-speech, lip-reading and neural-decoding studies (Appendix)". Optionally note that audio-ASR diffusion-LLM decoders preceded it (labelled), so the transfer of the idea to lip reading is the novelty.

6. **minor. The run spread is borrowed from a different system without saying so.**
   Text at fault: "a 0.6-point lead about one five-seed standard deviation (0.56) [[3]]"; "about six five-seed standard deviations".

   Evidence: 34.2 ± 0.56 is USR Base, high-resource VSR (USR Table 15). It is not BRAVEn, a 7B-LLM system, or a system at 20% WER.

   Fix: "about one five-seed standard deviation of USR Base (0.56 at 34.2% WER) [[3]]".

7. **minor. The M07 "State of the art" line cites an oracle, which is not a result on the task.**
   Text at fault: "**State of the art:** the paper's own oracle-length decoder (2026): 17.7% against 19.5% on LRS3 and 14.7% against 16.8% on LRS2".

   Evidence:
   - Oracle-length decoding uses ground-truth length (Table 3, "upper bound").
   - The "Usual approach" line for M07 rests on one prior study (FastLR) and no count.

   Fix: give the best non-oracle length-handling result, or "–", and move the oracle gap to the evidence paragraph. Describe FastLR as "the closest prior design" rather than the usual approach.

8. **minor. The state-of-the-art cells for M06 and M12 use a different label condition.**
   Text at fault: table cells "[[4]] 17.6% LRS3, same encoder, own decoder, 656 labelled h".

   Evidence:
   - The row's comparison condition is 433 labelled LRS3 hours.
   - After finding 1, "same encoder" is not established: the backbone is the same, the checkpoint is not known.
   - Format rule: a state-of-the-art cell must be for the same task and condition, otherwise "–".

   Fix: use "–", or a 433-hour result. Mention 17.6% at 656 hours only in the prose.

9. **minor. The M02 row contradicts the review's own position.**
   Text at fault: M02 choice "LRS3 transcripts; LRS2 transcripts for the LRS2 test" with note "Encoder also saw LRS2 labels".

   Fix: after finding 1, write "LRS3 transcripts (decoder); encoder checkpoint's labels not stated".

10. **minor. "Best earlier autoregressive LLM decoder" leaves out a row from the paper's own table.**
    Text at fault: "25.3% for the best earlier autoregressive LLM decoder [[5]]".

    Evidence: the target's Table 1 lists Yuan et al. (ICCV'25), AV-HuBERT with Llama3-8B at 433 hours, at 22.0%. It is marked † for video metadata (title, description, speaker name).

    Fix: "the best earlier autoregressive LLM decoder without video metadata". Optionally note the 22.0% metadata-assisted row, which is 0.1 points behind.

11. **minor. The Appendix design label is muddled.**
    Text at fault: "same design in 2 prior studies [[8]], [[6]] and 1 [concurrent] [[9]]".

    Evidence: FastLR [[6]] is an integrate-and-fire non-autoregressive decoder with length-offset rescoring, not confidence-ordered mask re-prediction. LipsFlow [[9]] is OT-CFM flow matching.

    Fix: name the design shared by each, for example "confidence-ordered masked re-prediction: [[8]]; length-candidate rescoring: [[6]]; iterative non-autoregressive generation: [[9]] [concurrent]".

12. **minor. linkedin.txt inherits findings 1 to 3.**
    Text at fault:
    - "by its authors' account, trained with LRS2 and LRS3 transcripts (656 labelled hours)";
    - "That is a real decoder gain";
    - "the same encoder with its own decoder reports 17.6%".

    Fix: reword as conditional (finding 1). State the 1.2-point order effect separately from the 3.4-point full-system gap (finding 3).

13. **minor. Reference 9's venue disagrees with the published LipsFlow row.**
    Text at fault: "*arXiv preprint*, 2026" for [[9]].

    Evidence: the reviews.jsonl row on origin/main gives "Computer Vision – ECCV 2026, Lecture Notes in Computer Science".

    Fix: use the published venue, or justify keeping the preprint.

## What checked out

- Every target number checked against text.txt matches: 19.5, 21.9, 24.9, 24.3, 23.1, 25.8, 17.7, 20.2, 14.7, 17.8, 16.8, RTF 0.09 / 0.27 / 0.34 / 0.12 / 0.14 / 1.53, 11 candidates, 8 RTX 3090, single training run (App. A).
- The comparator numbers also match: Llama-AVSR 25.3 (its Table 1); BRAVEn 20.1 and USR 2.0 17.6 / 12.6 (USR 2.0 Tables 7 and 8); USR 21.5 / 16.0 and 34.2 ± 0.56.
- The arithmetic is correct: 0.6, 1.9, 3.4, 13%, 1.2, 8.2, 3,305 = 656 + 2,649.
- FastLR's length-candidate rescoring (Sec. 3.4) and the IberSPEECH Mask-CTC passage (Sec. 3.2) are as the review describes.
- Every DOI and arXiv id resolves to its title (Crossref and arXiv API), with the right venue and year.
- No banned or pipeline vocabulary appears before the Appendix. The body is in range (6,898 characters) and English only. `short` has no slot codes.
- Consistency with the companion USR 2.0 review: the two agree on 656 labelled hours against 2,649 unlabelled, and that the Huge run "adds LRS2 labels". They disagree on USR 2.0's first-public date (finding 2). The companion review describes the target only as putting a diffusion decoder "on its Huge encoder"; it does not assert that the target's encoder carries label exposure.

Count: 13 findings (4 major, 9 minor).
