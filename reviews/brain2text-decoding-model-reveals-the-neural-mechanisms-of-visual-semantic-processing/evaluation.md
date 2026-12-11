Evaluator: a language model separate from the writer

# Evaluation: Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing (arxiv-2503.22697)

Sources checked: arXiv 2503.22697 v1 (2025-03-15, sha256 c188c153…, title then "From Eye to Mind: brain2text Decoding Reveals the Neural Mechanisms of Visual Semantic Processing"), v2 (2025-10-10) and v3 (2026-06-08, sha256 270839879… = the PDF stored in the wiki folder, whose manifest wrongly says "v1"); MindFormer arXiv 2405.17720 v1 and v2; MindEye2 arXiv 2403.11207v1; MindSemantix 2405.18812v1; Neuro-Vision to Language 2404.19438v4; BrainChat 2406.07584; DreamCatcher 2306.10082v1; CorText (CCN 2024 paper 526); router 2505.10356v3 and BrainJanus 2606.30319v1 from the wiki; VLDM and DC-LDM passages from the wiki; Crossref for every DOI.

Confirmed correct: all target numbers quoted (Table 1, Table C.1, Appendix E, BOLD5000 rows) and all marked arithmetic (7.54, 3.69, 1.80, 1.91, 4.76, 11.85, 1.24, 1.8%, 2.20, 1.61); Table 1 headline rows identical in v1 and v3; target test set 1,000 averaged shared images (v3 Sec. 2.1; v1 Methods); baseline rows equal UMBRAE's 982-image table; MindFormer v2 dated 2024-10-06, adds Changsun Lee, Table 4 "Quantitative results of fMRI-to-text on Subject 1", test set "982 images" (Sec. 4.1), METEOR 0.291 / CIDEr 0.634 / SPICE 0.177; v1 sentence "Consequently, higher-level ROIs were established as the optimal input for subsequent in-depth analyses" follows the test comparison; VLDM 0.5293 / 0.5287 / 0.4722 and DC-LDM quote; all DOIs and arXiv ids match titles, venues and years. Body before the Appendix (without the table) is about 5,670 characters; no banned wording found before the Appendix.

## Findings

1. **major — M06 "ahead by design" is refuted by an earlier decoder with the same design.**
   Text at fault: "Its text route (M06) is ahead by design: inverting a predicted caption sentence embedding with a trained inverter, which none of 13 earlier text decoders of viewed scenes does (Appendix)." Also the M06 section ("Ahead by design: the closest earlier designs … use no trained inverter"), slots.json M06 note "No earlier decoder inverts a predicted sentence embedding", the Appendix "trained inverter of a predicted sentence embedding 0 of 13", and `short` ("its caption-embedding inverter is new").
   Evidence: DreamCatcher (Chatterjee & Samanta, arXiv 2306.10082, June 2023, 21 months before the target) maps NSD fMRI to the 1536-D OpenAI GPT embedding of the COCO captions ("the RSE takes in the fMRI neural response and generates a 1536-D GPT Embedding", Fig. 3; captions "undergo conversion into GPT Embeddings via the Embedding API provided by OpenAI", Sec. 4.1) and then inverts it with a trained decoder ("the RevEmbedding Decoder … takes the GPT Embedding and produces a caption", Fig. 3; LSTM trained on embedding–caption pairs, Sec. 4.2). It has the same chain: fMRI regressed to a caption-only text embedding of the same family and dimension, then a trained embedding-to-text inverter, with no image features. The only difference in the target is the inverter (pretrained general Vec2Text with 20 correction steps versus a task-trained LSTM). The search missed it because it is not in the collection and is not cited by the target.
   Fix: add DreamCatcher to the M06 population as a prior with the same design (trained inverter of a predicted sentence embedding: 1 of N). Change M06 to `standard` (a new inverter, shown once, without a matched swap against DreamCatcher's route or a captioner on the same encoder). Rewrite the Verdict sentence, the M06 section, the slots note and `short`. If novelty is kept at all, limit it to "first use of a general-purpose pretrained iterative inverter (Vec2Text) on fMRI of viewed scenes", label it as standard under the shown-once rule, and name DreamCatcher as the closest prior. Also cite DreamCatcher in "Decoding 'without visual information' is not new" (it becomes 5 earlier decoders, with the denominator updated).

2. **major — the standing misses a strictly earlier matched result: MindEye2, METEOR 24.8 on NSD subject 1, on the same 1,000 test images.**
   Text at fault: Verdict sentence 1 and verdict.json `standing.prior_best` (MindFormer and UMBRAE only), and the Appendix population of 13.
   Evidence: MindEye2 (Scotti et al., arXiv 2403.11207v1, March 2024) Table 2: "Results were calculated exclusively on NSD subject 1", COCO-caption references, METEOR 0.248, ROUGE-L 0.326; its scorer is "the same code as Ferrante et al." (BrainCap), and its UniBrain value (0.170) matches the 16.90 in UMBRAE's table. It reports on "1,000 test samples", which is the target's own test set and closer to it than the 982-image tables. MindEye2 is a decoder that generates captions from fMRI of viewed images, so it falls under the inclusion rule. BrainChat, which the writer read, prints the 0.248 value in its Table III. The target does not cite MindEye2 either. Neuro-Vision to Language (Shen et al., arXiv 2404.19438, April 2024, NeurIPS 2024) is a further missing prior in UMBRAE's scoring (METEOR 18.60, CIDEr 49.51, CLIP-S 65.49, Table 1). It does not change the ranking but belongs in the population. Caveat for the fix: BrainJanus re-scores MindEye2 at METEOR 18.53, so METEOR depends on the scorer. Name the scorer for each anchor.
   Fix: add MindEye2 (and Neuro-Vision to Language) to the population and recount the design labels (MindEye2 uses an image-embedding bridge with GIT and the whole visual cortex: vision bridge 10 or 11 of 15, whole visual cortex 7 of 15, roughly). Name MindEye2's 24.8 as the strictly-prior METEOR anchor on the same 1,000 images and add it to `prior_best`. Add it to "The state-of-the-art claim (Abstract) omits …".

3. **major — the "prior best" for METEOR and SPICE is dated to a revision that falls inside the review's own concurrent window.**
   Text at fault: "trail the 29.1 and 17.7 that MindFormer reported five months earlier", `standing.prior_best` "(MindFormer, October 2024 revision)", the M06 state-of-the-art timing "prior (text table added 2024-10)", and ref [2] "Prior".
   Evidence: MindFormer v1 (2024-05-28, titled "MindFormer: A Transformer Architecture for Multi-Subject Brain Decoding via fMRI") has no METEOR/SPICE table (0 METEOR hits). The fMRI-to-text Table 4 first appears in v2 on 2024-10-06, 5.3 months before the target's v1 (2025-03-15). The review's own window ("concurrent 2024-09 to 2025-09", extra.json) and the format rule (±6 months) make this result concurrent, although the paper's earliest version is prior. Under a strictly-prior reading, the best earlier SPICE is MindSemantix 12.5 (May 2024, MindFormer Table 4 row / MindSemantix Table 1) or UMBRAE 12.27, and the target's 14.01 is higher. The METEOR lead goes to MindEye2's 24.8 (finding 2), not MindFormer.
   Fix: say explicitly that the MindFormer text result appeared 5 months before the target (inside ±6 months) and label it [concurrent] for this result, or give the reason for treating it as prior. Base "below the best" on MindEye2 (METEOR, prior) and UMBRAE (BLEU-4 17.17, CIDEr 53.87, prior), state that the target's SPICE 14.01 was above every strictly earlier value (MindSemantix 12.5), and keep MindFormer's 29.1 / 17.7 as the concurrent and today values. The `at_publication` label "below the best" still holds (METEOR, BLEU-4, CIDEr). Update `standing.basis`.

4. **minor — the CLIP-S lead uses UMBRAE's cross-subject row, but UMBRAE's own table has a higher earlier value.**
   Text at fault: "only its CLIP-S of 69.14 beats every earlier value in UMBRAE's scoring (66.10)".
   Evidence: notes.json b1 records UMBRAE-S1 CLIP-S 66.44 in the same UMBRAE Table 1 (also reproduced by the router paper, Table 1).
   Fix: write "(best earlier 66.44, UMBRAE single-subject)". The lead still holds: 69.14 vs 66.44, and concurrent or later values (router 63.13) stay below.

5. **minor — the "today" BLEU-4 anchor comes from another scorer.**
   Text at fault: "BLEU-4 has risen to 22.45 [[4]]"; `standing.today`.
   Evidence: BrainJanus Table 2 re-scores UMBRAE at BLEU-4 19.03 and METEOR 19.45 (UMBRAE itself reports 17.17 and 18.70), names no subject for the table, and re-scores MindEye2 at METEOR 18.53. So it does not use UMBRAE's scorer or the subject-1 condition. The router paper (concurrent, NSD subject 1, UMBRAE row 16.76) gives BLEU-4 21.92.
   Fix: either cite the router's 21.92 on subject 1 as the like-for-like value, or keep BrainJanus and state that its table re-scores the baselines (UMBRAE 19.03 there), so that the gap is about 3.4 points on that scorer.

6. **minor — "chosen on the test images" is stated for the current paper but holds only for v1.**
   Text at fault: Verdict "its 'significant' 1.24 CLIP-S gain rests on one run per input set chosen on the test images".
   Evidence: v3 Sec. 2.4 gives an a-priori reason (prior findings: S. Lin et al. 2022; Takagi & Nishimoto 2023: "Therefore, we excluded low-level visual features and used the higher-level ROIs as model inputs"). v3 Sec. 2.3 tunes hyperparameters on "the validation set containing 300 images from subj01". Only v1 says the choice followed the test comparison. The "claims outrun" bullet already says "In v1".
   Fix: "… one run per input set; in the first version the input set was chosen from this test comparison".

7. **minor — the population misses CorText, a further earlier decoder trained on text only, from the authors of one included prior.**
   Text at fault: Appendix population "13 prior studies"; "4 of 13 earlier decoders trained on text-only targets".
   Evidence: Bosch, Gütlin, Doerig, …, Kietzmann, "CorText: large language models for cross-modal transformations from visually evoked brain responses to text captions", CCN 2024 (August 2024, 7 months before the target, so prior). It decodes NSD captions from HCP-MMP parcels with a partly frozen language decoder "without any access to the underlying stimulus materials", and analyses regions with attention. Same group as Doerig et al. [7]. It counts as an earlier text-only decoder and, for M05, as an earlier region-resolved analysis of caption decoding with the same atlas.
   Fix: add it as a prior. With DreamCatcher it makes about 6 text-only-target decoders, and the denominators change accordingly.

8. **minor — the "most of the gain" inference is worded as fact.**
   Text at fault: "The upper-bound (CLIP-S 80.27) and linear RidgeCV (57.28) rows of Table 1 put most of the gain in the nonlinear encoder, not the text route."
   Evidence: RidgeCV is a weaker encoder on the same route, and the upper bound uses ground-truth embeddings. Neither row isolates the route against a captioner on the same encoder, so the attribution is an inference.
   Fix: "suggest that most of the gain comes from the nonlinear encoder; no row swaps the route on a fixed encoder".

9. **minor — the reference details for the target and Doerig are incomplete.**
   Text at fault: ref [1] (no note that v1 carried a different title); ref [7] (arXiv id only).
   Evidence: v1 is titled "From Eye to Mind: brain2text Decoding Reveals the Neural Mechanisms of Visual Semantic Processing". Doerig et al. has DOI 10.1038/s42256-025-01072-0 (Nature Machine Intelligence 7(8):1220–1234, 2025, confirmed).
   Fix: add "v1 titled 'From Eye to Mind: …'" to ref [1] and the DOI to ref [7].

10. **minor — the SHAP baseline point is an inference worded as fact.**
    Text at fault: "an input the encoder was not trained on".
    Evidence: Sec. 2.6 says only that absent ROIs are replaced with the training-set mean. Whether this is outside the training distribution is the reviewer's inference.
    Fix: "a mean-filled input unlike any training sample, so attributions may reflect distribution shift".

Count: 10 findings (3 major, 7 minor).
