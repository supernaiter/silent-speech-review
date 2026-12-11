Evaluator: a language model separate from the writer

# Evaluation: DELTA: Language Diffusion-based EEG-to-Text Architecture (arxiv-2511.21746)

Version check: the source text is arXiv 2511.21746v1 (22 Nov 2025), the target article itself. Gate run by the evaluator: check_review.py 0 FAIL, 1 WARN (13 papers read besides the target, budget 8); body 6,942 characters.

Verified as correct: every quote from the target (Sec. 1 "first EEG-to-Text framework...", "conditions identical to real-world inference", "significant performance improvements over existing SOTA models"; Sec. 3.1 split sentence; Sec. 3.2 "also trained on our RVQ-tokenized EEG data"); all Table 1 values used; 5.37 and 5.29 margins; 1,407 = 456 + 350 + 601 (Jo et al. sample table); Jo et al. random-input rows (BART 14.2, T5 15.5) and the "no significant differences" quote (Sci Rep version); Yin et al. Table 6 values 22.02/18.33 and 14.02/11.95 (split (d) and (f), UniCoRN, without teacher forcing, ZuCo 1.0); SemKey 2.71% vs 0.04%, prior model 2.04% for both inputs, 7 seeds, sentence-disjoint split, 8.98 standard BLEU-1; Mind Captioning quote; DOIs of refs 4-7 and 9 match their titles. A counterexample search on arXiv (EEG + diffusion + text/sentence decoding, first public before 2025-11-22) found no earlier EEG text decoder with a diffusion or iterative masked text decoder, so the M06 novelty sentence holds.

## Findings

1. **Major. Missed earlier EEG decoder with the exact control DELTA lacks (GLIM).**
   Text at fault: M12 "Of the 18 earlier EEG text decoders, 2 test shuffled or random input, Yin et al. [2] and Jo et al. [4]; 15 report none and 1 is unclassified"; Verdict "four earlier decoders test noise, null or shuffled input"; Appendix window "prior = first public before 2025-05; [concurrent] 2025-05 to 2026-05".
   Evidence: Liu, Shen, Liu, "Learning Interpretable Representations Leads to Semantically Faithful EEG-to-Text Generation" (GLIM), arXiv 2505.17099v1, first public 21 May 2025. It decodes ZuCo EEG to text without teacher forcing, uses a split on unique stimulus texts ("no text appears in more than one of the train/val/test sets", App. A.4, 17908/2200/2227), and runs a "noise input test" for each run, "replacing each EEG input with Gaussian noise at test time", following Jo et al. (Sec. 4.1; Table 1). DELTA's first public date is 22 Nov 2025, so the ±6-month boundary is 22 May 2025; GLIM is prior by one day (the month-level window in the Appendix hides this). SemKey [3], which the review read, names GLIM "PREVIOUS SOTA" in its noise-test table.
   Fix: add GLIM to the population (19 prior studies) and to the references as a prior; M12 count becomes 3 of 19 with an input control (Yin, Jo, GLIM); state the window with exact dates (prior = before 2025-05-22).

2. **Major. The `behind` rule for M12 is met only by leaving the declared setting.**
   Text at fault: "Behind on the best comparable work, Jo et al. [4]; Makin et al. [5], Tang et al. [6] and Yin et al. [2] also test brain-free or shuffled input" and the Appendix "Behind rule: 4 earlier brain-signal text decoders".
   Evidence: the review's own population for both topics is scalp-EEG decoders (Appendix), in which only 2 have an input control; the third and fourth works counted are ECoG (Makin) and fMRI (Tang), which the same Appendix lists as excluded ("Excluded: ... ECoG and fMRI decoders"). One setting definition must apply across slots.
   Fix: with GLIM (finding 1) the rule is met inside the EEG setting: Yin et al., Jo et al., GLIM, best comparable work Jo et al. (same three baselines, ZuCo). Keep Makin and Tang only as cross-signal context, labelled as outside the population, and say so in the Appendix.

3. **Major. The central baseline-duplication finding cites a version published after DELTA and understates the match.**
   Text at fault: "all 24 word-level baseline values equal, to rounding, those Jo and colleagues published" (Verdict); "the 13.7/3.0/0.8/0.3 and 108.4 that Jo and colleagues report for BART on continuous word-level EEG (their Table 1)" (M12); linkedin.txt "equal, to rounding".
   Evidence: the cited Table 1 is in the Scientific Reports version (Crossref issued 2025-12-01, after DELTA's 2025-11-22 v1), which rounds to one decimal. The arXiv version DELTA itself cites (Jo et al. 2024, arXiv 2405.06459, identical in v1 of 10 May 2024 and v4 of 26 Oct 2024), Table 2, gives BART 13.69 2.97 0.82 0.32 11.98 13.43 11.87 108.43; Pegasus 8.47 2.48 0.81 0.25 0.00 0.00 0.00 99.69; T5 16.64 5.80 1.96 0.81 12.28 12.88 11.85 111.13: identical to DELTA's Table 1 word-level rows to two decimals in all 24 cells. Its Table 1 gives the same test counts (SR 456, NR 350, TSR 601).
   Fix: "all 24 word-level baseline values are identical, to two decimals, to Table 2 of Jo et al.'s 2024 arXiv version [4], which DELTA cites"; change "(their Table 1)" to "(Table 2 of the arXiv version; Table 1 of the journal version)". Apply the same wording in linkedin.txt.

4. **Minor. Standing omits the sentence-disjoint free-running reference points that make the leak inference concrete.**
   Text at fault: standing "level with, not above, the best earlier free-running result, 22.02 and 18.33 ..." and `standing.today` (content recall, a different measure from the headline).
   Evidence: on a split with no sentence shared, free-running BLEU-1 against standard references is 14.02 (Yin, UniCoRN), 11.90 for the BART-family prior model and 7.84 for GLIM (SemKey, MTV table, standard column), 8.98 for SemKey. DELTA's 21.93 is at least 7.9 points above every sentence-disjoint value<!--calc--> and inside the leaky-split range of Yin et al.
   Fix: add one clause in the M12 split paragraph naming these values; in `standing.today` give the same-measure value (standard BLEU-1 on a sentence-disjoint split, 8.98 SemKey / 11.90 prior model) beside the noise result, or say the shared measure is content recall.

5. **Minor. Selective leaky-split range.**
   Text at fault: "Yin and colleagues found 20.41-22.02 BLEU-1 falling to 13.52-14.02 on unseen sentences".
   Evidence: Yin Table 6, without teacher forcing, leaky splits: UniCoRN (a) 19.47, (c) 19.70, (d) 22.02; EEG2Text (a) 21.99, (c) 20.41, (d) 19.80. The quoted lower bound picks one split per model.
   Fix: "19.47-22.02 on the splits that share sentences, 13.52-14.02 on the split that does not".

6. **Minor. Reference 2 venue.**
   Text at fault: "Yin, C., ... *arXiv preprint*, 2023."
   Evidence: arXiv 2312.10987 journal reference "EMNLP 2025 main conference"; the values used come from v4 (Aug 2025).
   Fix: venue "Proceedings of EMNLP 2025 (main conference)", 2025, keeping "first public 2023-12" and the arXiv id; update bib, refs.json.

7. **Minor. Reference 4 pairs a DOI and an arXiv id of differently titled versions.**
   Text at fault: ref 4 "Evaluating EEG-to-text models through noise-based performance analysis ... arXiv:2405.06459".
   Evidence: arXiv 2405.06459 is titled "Are EEG-to-Text Models Working?"; the journal version was issued 2025-12-01 (vol. 16, 2026).
   Fix: add "arXiv version: 'Are EEG-to-Text Models Working?' (2024)" to the note, since the baseline comparison rests on that version (finding 3).

8. **Minor. M06 state-of-the-art cell and line are not on the M06 step.**
   Text at fault: M06 table cell "SemKey 2.71% vs 0.04% noise, 2026" and the M06 **State of the art** line.
   Evidence: content recall against noise is an evaluation-control result (the M12 measure); it says nothing about decoder class under matched conditions. SemKey's decoder is a frozen Flan-T5 with about 799M parameters in total (SemKey implementation details: "total parameter count of the model is approximately 799M", reconstruction loss "derived from the frozen Flan-T5"), so "an autoregressive LLM" also overstates it.
   Fix: M06 cell "–" (no matched decoder-class comparison exists), or state the line as "best free-running decoder on a sentence-disjoint split: SemKey, Flan-T5 decoder steered by EEG-decoded attributes, 8.98 standard BLEU-1"; keep the noise result for M12 only.

9. **Minor. Population misses near-precedents for discrete codes.**
   Text at fault: "Vector-quantized EEG codes before the text decoder: 1 of 18 (DeWave, read)"; "one, DeWave, first quantizes EEG".
   Evidence: SEE (arXiv 2409.16312, 2024-09; BART with a "Cross-Modal Codebook") and BrainECHO (arXiv 2410.14971, 2024-10; EEG/MEG embeddings mapped into a vector-quantized spectrogram space, free-running decoding) are earlier EEG text decoders absent from the 18 with no include/exclude decision.
   Fix: record decisions for SEE, BrainECHO and GLIM; count codebook-based designs as 1-3 of 19-21 with the boundary stated (codebook over EEG features vs over another modality). The diffusion-decoder absence still holds.

10. **Minor. Appendix wording and stored recall.**
    Text at fault: "688 unique studies by pattern match" (twice); "Known-item recall stored with the shared table: 0.89 (its earlier population)"; "Known-item recall: 0.89 for the shared topic tables (their earlier populations)".
    Evidence: writer lessons require "keyword matches" and known-item recall from this review's own run only.
    Fix: "688 unique studies by keyword match"; delete both 0.89 statements and keep the own-run 2 of 4 (0.5).

11. **Minor. "Onset-free" overstates the sentence-level condition.**
    Text at fault: "DELTA's onset-free condition reaches 14.82 (Table 1)" and "make the onset-free sentence-level condition primary".
    Evidence: the word-level features need eye-tracking fixations (Jo et al. arXiv: features "segmented based on eye fixations for each" word); sentence-level features still need sentence start and end markers.
    Fix: "the condition without word fixations (sentence-level features)".

12. **Minor. linkedin.txt states the novelty without its bound.**
    Text at fault: "The diffusion decoder is new for EEG text decoding".
    Evidence: the review bounds the claim to earlier EEG text decoders in its population (Appendix); a post should not be stronger than the review.
    Fix: "No earlier EEG text decoder we found uses a diffusion text decoder"; also apply finding 3's wording to the first bullet. Everything else in linkedin.txt matches the review (21.93/17.24; 22.02/18.33 and 14.02/11.95; 14.2 and 15.5 random-input BLEU-1).

13. **Minor. `short` and Verdict say "earlier free-running ZuCo results" without the split condition.**
    Text at fault: verdict.json `short` "Level with, not above, earlier free-running ZuCo results (21.9 BLEU-1)".
    Evidence: the level-with comparison holds only against a split that shares sentences (22.02); against sentence-disjoint results DELTA is far above, which signals leakage, not strength (finding 4).
    Fix: "Level with earlier free-running ZuCo results on splits that share sentences (21.9 vs 22.0 BLEU-1); its baseline rows repeat an earlier paper's numbers and no noise-input control shows the text comes from EEG."

Count: 13 findings (3 major, 10 minor).
