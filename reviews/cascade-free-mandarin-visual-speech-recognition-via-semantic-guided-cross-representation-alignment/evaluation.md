Evaluator: a language model separate from the writer

# Evaluation: Cascade-Free Mandarin VSR (arXiv:2603.21808)

Scope checked: the review .md, verdict.json, slots.json, the review JSON, both audits, the plan and linkedin.txt. I checked them against the target text (papers/arxiv-2603.21808/source/text.txt, v1, 23 Mar 2026, the same paper), Ma et al. 2022 (arxiv-2202.13084), SIFLip (arxiv-2506.07572), VALLR-Pin (arxiv-2512.20032), LipFormer (arxiv-2302.02141), JEP-KD, CNVSRC 2023, Dai et al., AlignVSR, LipSound2, MixSpeech, Zinonos et al. 2023, LinProVSR, CMTD and MA-LipNet. I also checked the arXiv API and Crossref. check_review.py: 0 FAIL, 0 WARN, body 6,837 characters.

What holds:
- The standing is right. No stronger matched prior on the CMLR official split turned up. The other prior results are MixSpeech 11.1%, AV-HuBERT 12.7% (as reported in MixSpeech), JEP-KD 11.97% (with extra data), Zinonos et al. 15.8% (with pre-training) and LipSound2 22.93% (with an LM). The concurrent ones are LinProVSR 23.34%, CMTD 22.79% and MA-LipNet 21.49%. All are weaker than 9.1%.
- The prior, concurrent and later labels are right: VALLR-Pin was first public 2025-12-23 and is [concurrent]; SIFLip, 2025-06-09, is prior.
- These numbers match their sources: 20.38/38.23, 24.34/42.13, 35.25/49.78, 24.47, 22.61/40.15, 24.37/41.37, the latencies 95.2/92.7/79.1/52.3, 9.1±0.05, 10.7±0.06, 7.89, 20.55/32.16, 43.18, the clip counts 71,448/10,206/20,418, and LipFormer's 20,978.
- The arithmetic is correct: 11.28, 9.68, 3.96, 35.25/10.7 = 3.3, and 20.38/9.1 = 2.24.
- All nine arXiv ids match their titles, and the LipFormer and Ma et al. DOIs match. There are no `ahead` or `behind` verdicts to test.

## Findings

1. **Major. Wrong attribution: the paper does not cite SIFLip.**
   - Text at fault: Verdict and verdict.json `position`: "The claim to outperform the state of the art (§I) fails because Table III omits SIFLip and Ma et al., whom the paper cites."
   - Evidence: the target's reference list ([1]–[26]) cites Ma et al. as [12], but SIFLip (arXiv:2506.07572) is not in it. [26] is GusLip (Li et al., Multimedia Systems 2024), a different paper by the same group.
   - Fix: "...because Table III omits Ma et al., whom the paper cites ([12]), and SIFLip, a prior preprint from the LipFormer and GusLip group that the paper does not cite."

2. **Major. The conditions behind Ma et al.'s 9.1% and 10.7% are misstated.**
   - Text at fault:
     - M12 State of the art: "9.1±0.05% over ten runs on the official split, CMLR training only".
     - Verdict: "with the same 61 hours of training video".
     - M12: "Their predictor-free video model (10.7%) meets the 'without acoustic' condition".
     - The M06 state-of-the-art line and table cell: "prior [3]: 9.1%", with no conditions given.
   - Evidence: Ma et al. decode CMLR with a Mandarin transformer LM trained on CMLR plus news2016zh, 153 million characters (Suppl. S5). The 9.1% model is also trained with auxiliary targets: features predicted from a pre-trained ASR model, which is audio-derived (§3.7, Table S6). The target's claim is "without acoustic and additional information during training" (§I). An external-text LM is additional information, so the 10.7% model meets only the "without acoustic" half. The rules require that a state-of-the-art line name the LM and the extra data.
   - Fix:
     - In the M12 and M06 state-of-the-art lines and the table cells, write "9.1±0.05% over ten runs, 61 h of CMLR video, audio-feature auxiliary targets, LM trained on CMLR + news2016zh text".
     - Change the M12 sentence to: "Their predictor-free video model (10.7%) uses no audio in training but keeps the external-text LM; the target states no LM, so the comparison is not like-for-like, yet the 9.68-point gap far exceeds any LM gain reported on CMLR."
     - Better still, cite an LM-free figure if Ma et al. report one; Suppl. Table S21 and the improved-LM ablation are places to look.
     - Carry the same condition into the Verdict's first sentence and into verdict.json `prior_best`. `basis` already does this.

3. **Minor. A novelty claim with no count behind it, and a counterexample to it.**
   - Text at fault: "New here is the phoneme-to-viseme mask inside the contrastive window and dropping the branches at inference."
   - Evidence: "new" is a novelty claim but cites no Appendix count. Dropping auxiliary phonetic heads at test time is the default for auxiliary-task designs: Dai et al.'s subword classifier is a pre-training head, and CNVSRC T238 uses a "separate decoder for phoneme recognition" as supplementary units.
   - Fix: keep only the mask: "None of the 32 classified earlier Mandarin decoders (Appendix) uses a phoneme-to-viseme mask inside a local contrastive window." Drop "dropping the branches at inference".

4. **Minor. Dai et al. is a pre-training design, not a parallel one.**
   - Text at fault: Dai et al. labelled "parallel phonetic supervision", in M06 and in the Appendix.
   - Evidence: Dai et al. place "a frame-level subword unit classification task" inside "a pre-training and fine-tuning training framework" (Abstract). The syllable task is a separate pre-training stage, not trained jointly with the recognizer.
   - Fix: rename the design class "phonetic supervision of the visual encoder without a cascade (joint or pre-training)", or describe Dai et al. as "syllable-classification pre-training". The count of 2 can stay.

5. **Minor. The source of Table III's baseline rows is unsupported.**
   - Text at fault: "The paper's LipNet, CSSMCM, LCSNet and LipFormer rows equal SIFLip's Table 1 [2], minus SIFLip's own row."
   - Evidence: the same values appear in LipFormer's own table, which the target cites as [25]: LipNet 52.18/33.41, CSSMCM 50.08/32.48, LCSNet 46.98/30.03, LipFormer 43.18/27.79, WAS 38.93 and CALLip 31.18. SIFLip is not cited (see finding 1), so it cannot be inferred as the source.
   - Fix: "equal the values in LipFormer's table [5] (also repeated in SIFLip's [2])". Drop "minus SIFLip's own row".

6. **Minor. The latency rebuttal names only the one cascade that is faster.**
   - Text at fault: "The configuration behind 20.38% takes 95.2 ms against 92.7 ms for the dual-stage CTCH-LipNet..."
   - Evidence: Table VI also lists CSSMCM at 137.2 ms and CT-MIR-Net at 160.9 ms, and the full model beats both. So the claim fails against one of the three cascades, not all of them.
   - Fix: add "it is faster than CSSMCM (137.2 ms) and CT-MIR-Net (160.9 ms), so the general claim fails only against CTCH-LipNet, which is also more accurate than the visual-only path".

7. **Minor. The Appendix overstates how much of two papers was read.**
   - Text at fault: Appendix "Read in full: ... [6] ... [8]".
   - Evidence: in the M06 audit, the `read_fulltext` locations for arxiv-2308.08488 and arxiv-2410.16438 are "Abstract" only.
   - Fix: either read the method sections and update the locations, or list [6] and [8] as "read at the matching passage".

8. **Minor. Two citations give the wrong venue or DOI.**
   - Text at fault: ref 6 and ref 8.
   - Evidence: ref 6 (Dai et al.) gives ICME 2023 as the venue but links the arXiv DOI. ICME 2023 is the right venue for that paper; its ICME DOI is 10.1109/ICME55011.2023.00447 (Crossref). Ref 8 (AlignVSR) is labelled an arXiv preprint (2024), but Crossref lists it in the Proceedings of the 2025 11th International Conference on Communication and Information Processing (doi 10.1145/3784833.3784842).
   - Fix: use the publisher DOIs and venues, and keep the arXiv ids.

9. **Minor. An unclear coined term.**
   - Text at fault: "In label-matched Tables IV and V (§II-A)".
   - Evidence: §II-A describes how the labels are generated (pypinyin). "Label-matched" has no meaning a reader can check.
   - Fix: "In Tables IV and V, which use the same training data and transcript-derived labels (§II-A)".

10. **Minor. linkedin.txt does not match the review.**
    - Text at fault:
      - "replaces the usual pinyin cascade in Mandarin lip reading".
      - "more than twice the 9.1% Ma et al. reported in 2022 from the same 61 hours of training video".
    - Evidence: the review's own count makes direct character output the usual design (22 of 32) and cascades a minority (6 of 32). The 9.1% also carries the conditions in finding 2. The other LinkedIn numbers match the review and the paper: 20.38, 20.55, 7.89, 38.23/32.16, 35.25→24.47, about 4 points, 95.2 vs 92.7 ms. The LinkedIn text names neither SIFLip as cited nor uncited, so finding 1 does not carry over.
    - Fix:
      - "replaces the pinyin cascade used by several Mandarin lip readers".
      - "...the 9.1% Ma et al. reported in 2022 on the same 61 hours of video (with audio-derived auxiliary targets and an external-text language model)".
      - Optionally add "and 10.7% without the audio targets" so that the "far weaker baseline" point stays supported.

Count: 10 findings (2 major, 8 minor).
