Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: ijraset-77475-deeplip (IJRASET 14(2), 730-740, DOI 10.22214/ijraset.2026.77475, first registered 2026-02-17). Sources checked: the target text and PDF pages 733-737 (figures rendered), the SwinLip text and PDF (arxiv-2505.04394, Sec. 4.3, 5.1-5.3, Tables 2-7, Fig. 1), the InfoSyncNet text (arxiv-2508.02460, Tables 1-5), Ma et al. 2022 (arxiv-2209.01383), SyncVSR (arxiv-2406.12233), the M06 audit, notes.json, claims.md, the JSON files and Crossref records of all six DOIs.

## What holds

- Standing `no shared measure` is right: the target has no results table and no number for any dataset (Sec. VI-VII). "Table 1 summarizes the configuration" (p. 733) points to a table that is not in the paper.
- SwinLip is not among the 32 references, and no Swin, DC-TCN, Bi-GRU or Conformer lip reader is cited.
- Multi-SVM: the "System Architecture" figure (p. 734) shows "Classification Using Multi-SVM" with outputs WATER, GAMES and FOOD. Cross-entropy for the word-level models is stated in Sec. V.C (p. 737). The back ends are DC-TCN, Bi-GRU and Conformer, with no LSTM back end.
- 48 of 73 and 2 of 73: the audit decisions give 73 prior includes: 48 with a 3D convolution and ResNet trunk, 9+1+1+1+1+1 other CNN or other front ends (14), 7 CNN front ends described by the citing paper, 2 transformer front ends without windowed attention, and 2 Swin-type front ends (SwinLip, ST3D). A web search found no other Swin lip reader evaluated on LRW before August 2025.
- InfoSyncNet reaches 60.72% on LRW-1000 with word boundaries and without time masking (Table 5, Table 3; IJCNN 2025, arXiv v1 August 2025, prior under the 2025-08-17 cutoff). Higher than SwinLip's 59.41% (Table 3) and SyncVSR's 58.2%. No higher earlier LRW-1000 value was found.
- SwinLip values: 90.67% on LRW without word boundaries, 92.43% with them, 59.41% against 55.16% on LRW-1000 with them, and 1.29% lost without the attention module. All match the SwinLip text. The six backbones match SwinLip Sec. 5.3.
- DOIs: all six resolve to the right titles, venues and pages. The arXiv ids match their titles.
- Format: English only. The body is about 6,650 characters from Verdict to Appendix. No pipeline words before the Appendix. `short` has no slot codes. The Verdict has 4 sentences. There is no M12 section on seeds.

## Findings

1. **Major. "Every value removed" is wrong for the training details.**
   - Text at fault (Verdict and `position`): "the training details and ablations follow SwinLip's in order with every value removed (§V-VI)".
   - Evidence: Sec. V.C keeps nearly every SwinLip Sec. 4.3 value. These include 100 epochs, batch 32, AdamW with weight decay 1e-2, warm-up 8 and 12 epochs, 10 LRW pre-training epochs, 105 and 80 epochs, β1 0.9 and β2 0.98, 10,000 Noam warm-up steps, and averaging over 5 and 10 epochs. Three learning rates are changed (3e-7 for 2e-7, 4e-4 for 3e-4, 1e-4 for 1e-3). Sec. VI also keeps the (5, 7, 7) and (3, 5, 5) kernels. Only the results are stripped: accuracy, FLOPs, parameters and latency. The review's own bullet "the recipe differs in values such as…" contradicts the Verdict.
   - Fix: "the training recipe repeats SwinLip's (Sec. 4.3) value for value except three learning rates, and the results and ablations of §VI follow SwinLip's Sec. 5 in order with every accuracy, FLOPs and latency value removed".

2. **Major. The LRW half of the state-of-the-art line is wrong, and the standing omits LRW.**
   - Text at fault (M06 State of the art): "InfoSyncNet, 60.72% top-1 on LRW-1000 with word boundaries and 91.98% on LRW, visual input only (2025, prior) [2], unsurpassed in the Appendix population."
   - Evidence: the Abstract claims the state of the art on both LRW and LRW-1000. 91.98% is not the best earlier LRW value:
     - SwinLip reports 92.43% with word boundaries [3].
     - Ma et al. 2022 [5], already cited, report 92.8% for one model and 93.4% for an ensemble, with word boundaries and self-distillation (arXiv 2209.01383, p. 1).
     - SyncVSR reports 95.0% with word boundaries and audio-token targets in training (arXiv 2406.12233, Table).
   - `standing` gives no LRW prior best.
   - Fix: restrict "unsurpassed" to LRW-1000 and drop 91.98% from this line. Add the best earlier LRW value with its conditions to `standing.prior_best` and to the Verdict clause, for example 92.8% single-model with word boundaries [5], or 95.0% with audio-token supervision as a separate condition.

3. **Minor. A changed learning rate is missing from the list.**
   - Text at fault (Uncredited source bullet): "the recipe differs in values such as an initial learning rate of 3e-7 for 2e-7 and a sentence-level peak of 1e-4 for 1e-3".
   - Evidence: the word-level peak is also changed: 4e-4 in the target (p. 737) against 3e-4 in SwinLip Sec. 4.3. Notes t17 already holds it.
   - Fix: add "and a word-level peak of 4e-4 for 3e-4".

4. **Minor. The review misses a distortion in the copied ablation.**
   - Text at fault (M06 section): "Where SwinLip reports a 1.29% loss without the attention module [3], DeepLip says it 'made the accuracy go down a lot' (Sec. VI)."
   - Evidence: DeepLip adds that "moving it to a different post-processing block made the performance go down even more" (p. 738). SwinLip Table 6 shows the opposite order: 89.94% with the module moved outside against 89.38% with it removed.
   - Fix: add one sentence saying that the target reverses SwinLip's ordering. This is evidence that the ablation text was paraphrased, not measured.

5. **Minor. The copied architecture figure is not mentioned, and the Verdict's figure reference is ambiguous.**
   - Text at fault (Verdict): "the architecture figure shows a Multi-SVM classifier (p. 734)".
   - Evidence: the paper has two architecture figures. The "Overview of DeepLip Architecture" figure (p. 735) reproduces SwinLip's Figure 1: the 3D Spatio-Temporal Embedding Module, Stages 1-4 with ×2/×2/×6/×2 blocks, the 1D Convolution Attention Module with half-step feed-forward layers, and the Swin Transformer Block inset. This is the most direct evidence of the uncredited source, and the review does not use it.
   - Fix: write "the System Architecture figure (p. 734)". In "Uncredited source", add that the p. 735 overview figure reproduces SwinLip's Figure 1, and that the "Table 1" named on p. 733 is absent (SwinLip Table 1 is its configuration table).

6. **Minor. "Each design element of Sec. IV" overstates.**
   - Text at fault: "Each design element of Sec. IV and each ablation of Sec. VI is SwinLip's".
   - Evidence: Sec. IV.1-6 also gives generic 2D and 3D convolution, RNN, LSTM, attention and CTC equations, which are not in SwinLip. Sec. IV.3 even calls RNNs "Residual neural networks" (p. 736).
   - Fix: "Each element of the Swin encoder in Sec. IV".

7. **Minor. The CTC point needs one qualification.**
   - Text at fault (Verdict): "The title's CNN-RNN-LSTM trained with CTC is not the system the paper trains: no back end is an LSTM, word-level models use cross-entropy".
   - Evidence: Sec. IV (p. 733) says that frame-wise predictions are "aligned with target transcriptions under the guide of Connectionist Temporal Classification (CTC) loss". Sec. V.C gives no sentence-level loss, and SwinLip used CTC at sentence level (notes p2). The mismatch holds, but CTC is plausibly present at sentence level.
   - Fix: "word-level models use cross-entropy, and CTC appears only as a statement in Sec. IV, with no sentence-level loss given in Sec. V.C".

8. **Minor. The audio-visual contradiction has a source the review does not give.**
   - Text at fault: "Sec. VI states the experiments excluded 'any configurations that included additional auditory inputs', then reports that 'in the audio-visual mode, it got even better'".
   - Evidence: the first sentence paraphrases SwinLip Sec. 5, "Studies that used supplementary audio information [18] or KD [38] were excluded from our experiments", which excluded comparison studies, not the paper's own audio-visual runs. The contradiction is real in the target's text, but it comes from rewording.
   - Fix: keep the bullet and add "a misrendering of SwinLip's exclusion of comparison studies (SwinLip Sec. 5)".

9. **Minor. The 48 count is described more narrowly than what was counted.**
   - Text at fault (M06 Usual approach): "48 use a 3D convolution stem with a ResNet trunk feeding a temporal back end such as a TCN or DC-TCN".
   - Evidence: the audit labels front ends only. The back end was not counted, and the population includes audio-visual LRW decoders ("visual or audio-visual" in the decision reasons). The 48 rests on keyword matches of the named front end (an upper bound, stated in the Appendix).
   - Fix: "48 use a 3D convolution stem with a ResNet trunk" and move the back-end examples to a separate clause without a count. Alternatively, say "word-level visual or audio-visual decoders".

10. **Minor. The December 2024 date for SwinLip has no locator.**
    - Text at fault: "SwinLip (December 2024)" and the reference note "SSRN preprint 14 December 2024".
    - Evidence: no SSRN record was found. Crossref created the Neurocomputing record on 2025-04-26, and arXiv v1 is dated 7 May 2025. SwinLip is prior either way.
    - Fix: give the SSRN URL in refs.json, or date SwinLip "April 2025 (Neurocomputing online)".

11. **Minor. ST3D is listed as read at a passage, but only its title was read.**
    - Text at fault (Appendix): "Read at the matching passage: [3], [6], [2]".
    - Evidence: the audit `read_fulltext` entry for doi-10.3390-s25082366 has loc "Title". Notes p14 is the title only.
    - Fix: read ST3D's method passage (PMC 12031098) and record it, or list [6] separately as "front end taken from the title".

12. **Minor. A process note remains in the JSON.**
    - Text at fault (`verification_status.open_items`): "The System Architecture figure (Multi-SVM classifier) is described from the PDF image."
    - Evidence: this is a note about how the review was made, which is not allowed in JSON values.
    - Fix: drop the item, or rewrite it as a fact about the paper: "The System Architecture figure (p. 734) shows a Multi-SVM classifier."

Count: 12 findings (2 major, 10 minor).
