Evaluator: a language model separate from the writer

# Evaluation: arxiv-2106.14016 (Wang et al., Interspeech 2021)

Version check: the source text in the paper folder (arXiv 2106.14016v1, 2021-06-26, pypdf extraction) is the target article. Every Table 2-4 figure in the review matches it.

Checks that pass:
- Arithmetic. Table 2 label-matched gains are 2.07 (LM), 5.88, 8.01, 4.96, 5.95 and 8.63 (VK), so "2.07 to 8.63" is right. Table 3 LM 84.92-83.99 = 0.93; Table 4 LM 23.27-20.37 = 2.90. Against 38.5: 38.5-20.37 = 18.13 and 38.5-23.27 = 15.23. Ablation gaps: 84.92-84.88 = 0.04 and 84.92-84.81 = 0.11.
- 20.37% counts insertions. Sec. 4.2.3 defines Te = (ni+nd+ns)/N and Tc = 1-Te.
- Liu 2018's 38.5% is right. It is 1-61.5% Acc ("which takes into account the insertion errors", Table 2, S3CNN). Liu 2018 also removed each test sentence's repetition from training and repeated 10 random partitions (Sec. 3.2). Liu 2020 (TMM) reports only correctness without insertions (Tcorr = (N-D-S)/N), so it cannot replace 38.5 on this metric.
- 24.8% (Liu 2024, Table IV, "randomly split as 4 : 1 without repeated sentences") is right. Within the paper collection, no later result on the same one-cuer French corpus is lower. Papadimitriou 2025 uses an "official split" of 1,195 videos, and Cued-Agent and Lend-a-Hand report only Mandarin results. CMML (24.9) and Liu 2024 both list the distillation paper (JLF 25.8) and not 20.37, as the review says.
- The DOIs checked against the title registry match: 2021-440, 2018-2434, TASLP.2024.3363446, TMM.2020.2976493 (vol. 23, 292-305, 2021), 2009-427, ICASSP43922.2022.9746976, ICASSP49357.2023.10095271, 2021-432, EUSIPCO47968.2020.9287365, 2023-1669, 3581783.3612134, aaai.v34i04.6174, and the first version EUSIPCO.2019.8903053.
- linkedin.txt matches the review: the venue is Interspeech 2021 (arXiv 2106.14016, June 2021), and it carries the same figures (20.37, 38.5, 23.27, "2 to 9 points", the 8-point shuffling effect). It inherits the problems in findings 1 and 2.

## Findings

1. **Major: the main prior is labelled concurrent, so the standing uses the wrong prior best.**
   - Text at fault: verdict.json `prior_best` "38.5% phoneme error ... [@liu2018tandem]"; Verdict "against 38.5% for the best earlier system"; M12 "The headline comparison is with a [concurrent] system [9]"; Appendix "[[9]](#ref-9) (2021-01, no source text, excluded from the count)".
   - Evidence: Papadimitriou & Potamianos, EUSIPCO 2020, was first public before the 6-month window.
     - Its DOI record was created 2020-12-18.
     - Its PDF on the EURASIP proceedings site (eurasip.org/Proceedings/Eusipco/Eusipco2020/pdfs/0000326.pdf) has HTTP Last-Modified 2020-10-01.
     - The target was first public 2021-06-26, and 6 months earlier is 2020-12-26. The paper is therefore prior, not concurrent, under any reading of the window. The review's own Appendix boundary ("first public before 2020-12") also puts a 2020-10/12 paper on the prior side.
   - Evidence: the paper has an open source. It reports 29.12% PER on the same French corpus, with "randomly partitioned into 10 equal sized subsets" and no statement on repetitions. It is the target's own state-of-the-art comparator (Table 4; the abstract's "8.75%" is 29.12-20.37).
   - Consequence: the best earlier result is 29.12%, not 38.5%. The "about 15 of the 18 points of nominal lead" framing is measured against the wrong anchor. The decisive comparison is 20.37 vs 29.12 (8.75 points), and 23.27 vs 29.12 for the noisy-label baseline (5.85 points <!--calc-->).
     - Both papers draw random partitions of the 476 recordings without saying where repetitions go.
     - Sankar et al. 2022 (Table 1) classify Papadimitriou as shuffled.
     - So this pair is the closest to a shared measure. If "no shared measure" is kept, its basis must say that neither paper states repetition handling.
   - Fix:
     - Relabel [9] as prior (2020-10/12, EUSIPCO 2020 proceedings).
     - Count it in the population; the lessons say known studies without source text still count, and here the text is openly available.
     - Set `prior_best` to "29.12% PER (random 10-subset partition, repetitions not stated) [@papadimitriou2020fully]".
     - Rewrite the Verdict's opening and "15 of 18" sentence against 29.12, keeping 38.5 as the best sentence-disjoint figure.
     - Fix "[concurrent]" in M12, in the References and in linkedin.txt ("against 38.5% for the best earlier system").

2. **Major: the M03 population of 6 is incomplete, and a prior counterexample undercuts "none pretrains the hand encoder without labels".**
   - Text at fault: "None of the 6 earlier systems (Appendix) pretrains the hand encoder without labels"; Appendix "self-supervised pretraining 0 of 6"; slots M03 note "Absent from all 6 earlier cued speech systems"; linkedin.txt "Label-free pretraining of the hand encoder is new for cued speech".
   - Evidence, Papadimitriou 2020 (prior, see finding 1), Sec. III:
     - The handshape stream uses "a pretrained 3D ResNet-34 [16] trained on the Kinetics dataset".
     - It compares a 2D-CNN "based on a pretrained ResNet-18 network ... (trained on the ImageNet database)".
     - It also compares a "Vanilla auto-encoder (AE) image feature learner", a label-free reconstruction learner applied to the hand-shape and lip crops (Table I: AE 42.03% PER French).
     - Liu 2018 [2], which the review read, already compares an unsupervised PCA ("EigenFaces") hand-image feature (S3PCA).
     - So pretrained hand encoders and label-free hand representations both predate the target.
   - Evidence, missing priors: further prior cued-speech recognisers cited in [2]'s own reference list are absent from the population.
     - Heracleous, Beautemps & Aboutabit, Speech Communication 52 (2010) 504-512: isolated phonemes, markers.
     - Heracleous, Beautemps & Hagita, EUSIPCO 2012, 2090-2093: continuous phonemes, markers.
     - The hand-shape classifiers Burger et al. 2005 (glove; target ref. [15]) and Caplier et al. 2004.
     - None uses contrastive self-supervision, so the narrow design claim survives. The denominator and the "usual approach" split do not: markers become 3 or more, not 1, and the 3 lip-only Aboutabit systems have no bearing on how a hand-shape encoder is trained.
   - Fix:
     - Narrow the novelty to "contrastive self-supervised pretraining on the corpus's own hand crops followed by fine-tuning on manually relabelled frames".
     - Recount the population with Papadimitriou 2020, Heracleous 2010 and Heracleous 2012 (about 9 systems; restrict it to systems with a hand-shape stream if the slot is about the hand encoder).
     - Report "label-free or pretrained hand features: 2 of N (PCA in [2]; Kinetics/ImageNet pretraining and an auto-encoder in Papadimitriou 2020)" and "contrastive pretraining then manual labels: 0 of N".
     - Change linkedin.txt to "Contrastive self-supervised pretraining of the hand encoder ...".
     - "Ahead by design" can stand on the narrowed claim.

3. **Minor: M12's usual approach ignores the prior random-partition system.**
   - Text at fault: "Both earlier recognisers on this corpus kept each sentence and its repetition on one side and averaged ten partitions [2], [5]".
   - Evidence: there are three earlier recognisers on this corpus. Papadimitriou 2020 used ten random subsets without stating repetition handling, and Sankar 2022 lists it as shuffled.
   - Fix: "2 of 3 earlier recognisers on this corpus kept repetitions together; the third [9] split at random".

4. **Minor: the ±1.6 uncertainty has an unstated basis and is applied to a different token set.**
   - Text at fault: "about 2,350 French test phonemes give one test set roughly ±1.6 points of binomial uncertainty, more than the French hand-shape effects ... (0.04) and ... (0.11) (Table 3)".
   - Evidence: the arithmetic holds as a 95% interval at p ≈ 0.8 (1.96·sqrt(0.8·0.2/2354) = 1.62) <!--calc-->. However:
     - The 11,770-phoneme total comes from Liu 2018 (Sec. 3.1), not the target, and is not cited.
     - The 0.04 and 0.11 differences are hand-shape Tc at about 85%. Hand-shape tokens (one per cue) are fewer than phonemes, so the interval for them is wider than ±1.6, which strengthens the point.
     - Liu 2018 itself states "Confidence interval ∆95% is about 4%" for this corpus (Table 2), an author-stated anchor the review could cite instead.
   - Fix: write "about 2,350 test phonemes (20% of the 11,770 in [2]) give a 95% binomial interval of roughly ±1.6 points at 80% accuracy, wider for the fewer hand-shape tokens; [2] reports about ±4% for its test sets <!--calc-->".

5. **Minor: the M03 state-of-the-art cell names a different protocol.**
   - Text at fault: slots M03 sota "24.8% French phoneme error, another protocol [@liu2024ecocued]".
   - Evidence: the format admits state-of-the-art cells only for the same task and condition, otherwise "–". The cell itself says "another protocol".
   - Fix: set the cell to "–", or keep the figure in the prose and verdict.json `today` only.

6. **Minor: the M03 usual-approach cell is uninformative for a hand-encoder slot.**
   - Text at fault: table cell "No hand-shape stream (3)"; slots M03 `field` "No hand-shape stream", matched 3 of 6.
   - Evidence: the slot judges how the hand-shape encoder is trained. Lip-only vowel and CV classifiers say nothing about that, and among systems with a hand-shape stream the plurality is marker coordinates (Heracleous 2009, 2010, 2012).
   - Fix: after the recount in finding 2, state the usual approach over systems with a hand stream, for example "Marker coordinates or CNN on audio-derived labels (n of N)".

7. **Minor: body length is over the cap.**
   - Text at fault: the body before "## Appendix".
   - Evidence: with citation links collapsed to [n] and calc comments removed, the text before the Appendix is about 7,150 characters (title, bibliographic line and table included). The cap is 7,000.
   - Fix: trim about 200 characters. The second sentence of the M12 "State of the art" line and the British clause "British gains are larger ... without run spread" are candidates.

8. **Minor: reference [9]'s label and dating.**
   - Text at fault: References entry 9 "[concurrent]"; Appendix "(2021-01 ...)".
   - Evidence: as in finding 1, the proceedings PDF was online by 2020-10 and the DOI was registered 2020-12-18. The conference was held 2021-01-18/21, but that is not the first public date.
   - Fix: give the date as 2020-10 (proceedings online) and drop the "[concurrent]" tag.

Count: 8 findings (2 major, 6 minor).
