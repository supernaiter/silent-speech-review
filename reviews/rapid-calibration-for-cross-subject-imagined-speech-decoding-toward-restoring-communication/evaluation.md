Evaluator: a language model separate from the writer

# Evaluation: Rapid Calibration for Cross-Subject Imagined Speech Decoding (isca-belfrouh26-xcalib / isca-belfrouh26_odyssey)

Version check: the wiki source (isca-belfrouh26-xcalib/source/text.txt, ISCA archive PDF, DOI 10.21437/Odyssey.2026-21, pp. 144-150) is the target article itself. No arXiv version was found, so 2026-06 as first public is right. Checked against the source: every number in the Verdict, M03, M12, "claims outrun" and Questions (53.71 ± 9.75, 19.43-21.37%, 33.7 pp, r = 0.94/0.93/0.92, 28.69/34.91%, +15.3 pp, 15% validation split, Sec. 4.1 concession, Sec. 4.4 limitations). Comparators checked: Lee et al. 2020 (Table II, Sec. III), Jiang et al. 2025 (Suppl. G, Table VII; Sec. VI, Fig. 8), Lee et al. 2021 (Sec. III.D), Ko et al. 2025 (Table I), Jeong et al. 2022 (Sec. 2.3.4-2.3.5), Duhair et al. 2026 (results, comparison table), Panachakel & Ganesan 2021 (Sec. I on Cooney 2019), plus Rousis et al. 2024 (EURASIP open proceedings PDF) and Tamm et al. 2020 (MDPI HTML).

## Findings

1. **Major: the standing misses the strongest matched per-subject prior.**
   Text at fault: Verdict s1 "per-subject decoders on the same data had reached 59.47% with 48 training trials per class [2]"; M03 State of the art "Without pooled pretraining, the best earlier Track 3 result with similar labelled data is 59.47% (2020; 48 trials per class, released validation trials) [2], 5.76 pp above the paper"; slots.json M03 `sota`; verdict.json `standing.prior_best`.
   Evidence: Rousis, Kalaganis, Nikolopoulos, Kompatsiaris, Petrantonakis, "Combining EEGNet with SPDNet Towards an End-To-End Architecture for Imagined Speech Decoding", EUSIPCO 2024, pp. 1531-1535, doi:10.23919/EUSIPCO63174.2024.10715364 (published 2024-08, prior). They trained per subject on "300 ... for training, 50 for validation and the remaining 50 for testing" (Sec. II), which is the released test trials, and report 66.93% mean (Table I). In-paper per-subject baselines: EEGNet 50.26%, MFCC-SVM 37.86%. Training count: 60 trials per class plus 10 for validation, against the target's 60 calibration trials per class, so it matches the target's 60-shot budget better than Lee 2020's 48. The study is already in this review's own M12 audit (per-subject 5 of 15, 66.93%) and is in the published M12 topic table with a passage quote. Even so, it is never named in the body, and the M03 "best earlier ... 59.47%" claim is false. The gap is 13.22 pp<!--calc-->, beyond the subject-level SDs (9.75 target; Rousis reports a per-subject range of about 60-80%).
   Fix: anchor "below the best" for per-subject decoding on Rousis et al. 2024 (66.93%, 60 training and 10 validation trials per class, released test trials), with 82.6% as the competition best. Change the M03 SOTA cell and line, `standing.prior_best`, and the M12 Usual-approach citation list to name it. Add it to References as a prior.

2. **Major: the standing compares numbers whose conditions differ, and the review applies its own spread rule unevenly.**
   Text at fault: Verdict s1 "per-subject decoders on the same data had reached 59.47% ... and 82.6% on the released test trials"; M12 "Lee et al. 2020 (59.47%), Lee et al. 2021 (48.10%) and Jiang et al. 2025 (54.8%), all on these trials"; `standing.basis` "the per-subject priors use as many or fewer labelled trials".
   Evidence:
   (a) The review calls Jiang's 1.09 pp "level ... inside one subject-level standard deviation". By the same rule, Lee 2020's 5.76 pp is also inside the SDs (6.86 for Lee, 9.75 for the target)<!--calc-->. Lee 2020 is therefore level by the review's own standard, not evidence of "below".
   (b) Lee 2020 trains on 48 per class from a 5-fold split of the 60 training trials. Its test set is the released validation trials or the 12-per-class fold ("we used validation dataset as a test dataset ... 48 trials per class and the validation dataset consists of 12 trials per class"), which is ambiguous. The target scores a random 10-per-class remainder of the merged 350 trials (Sec. 2.1, 2.5). Jiang and Lee 2021 use 5-fold over 350 trials (56 train / 14 test per class). So "all on these trials" is wrong: three different partitions are involved.
   (c) Jeong et al. 2022 do not say that entries trained per subject. Entrants could combine the 60 training and 10 validation trials per class, and the test set is a separate later release of 10 per class (Sec. 2.3.4). This review's own audit says "training scope per entry not stated". Calling the 82.6% a "per-subject decoder" is unsupported.
   Fix: rewrite s1 roughly as follows: "below the best: on the released test trials, per-subject training with 60 trials per class reached 66.93% [Rousis 2024] and the best competition entry 82.6% [3]; per-subject results under 5-fold splits of the same 350 trials (54.8% [4]; 59.47% with 48 trials per class [2]) are level with it". In M12 replace "all on these trials" with the partitions named per study. In `standing.basis`, drop "per-subject" for the competition entries.

3. **Major: a misreported benchmark in the target was missed, and the review misstates what the paper compares with.**
   Text at fault: M12 "the paper compares its 53.71% only with a binary speech-versus-idle result (Sec. 4.3)"; "Where the claims outrun the evidence" has no entry on this.
   Evidence: the target's Introduction says "On the BCI Competition 2020 Track 3 dataset ... the top competition entries achieved subject-dependent accuracies in the range of 40–60% for five-class imagined word classification [9]". Its own source [9] reports 82.6% for the winner and 75.5% for second place (Jeong et al. 2022, Sec. 2.3.5). That misstatement puts 53.71% inside the "top entries" range. It is the strongest overreach about standing in the paper, and it bears directly on the review's "below the best" verdict.
   Fix: add a bullet to "claims outrun". It should quote the Introduction sentence in full and set [3]'s 82.6% / 75.5% against it. In M12, say the paper places its result against a misquoted competition range (Sec. 1) and against a binary detection result (Sec. 4.3), and does not run its own per-subject baseline.

4. **Minor: the M03 calibration count misses an earlier calibration study that had the missing control.**
   Text at fault: Verdict s2 and M03 Usual approach, "3 of 17 earlier held-out-subject EEG imagined-speech decoders already calibrate"; Appendix "calibration 3 (Cooney et al. 2019, ...; Jiang et al. 2025; Ko et al. 2025)".
   Evidence: Tamm, Muller, Kuusik, "Classification of Vowels from Imagined Speech with Convolutional Neural Networks", Computers 9(2):46, 2020, doi:10.3390/computers9020046. In it, "All methods first train a model with the data from all subjects but one, and then ... optimise the model for that one subject by fine tuning ... with that one person's data" (Sec. 3, TL methods 1-3). Fig. 12 compares the three methods with no transfer learning. The study is outside the collection, like Cooney 2019, which the review admits through a citing paper; the same inclusion rule admits Tamm. The verdict (standard) does not change.
   Fix: count 4 of 18, with zero-shot 13 of 18. Name Tamm et al. 2020, read at the matching passage, and update slots.json M03 n/matched (n 18, matched 13) and the Appendix.

5. **Minor: the M12 "behind" rests on priors that lack the design at issue.**
   Text at fault: M12 "Verdict: behind, against the best comparable work. A decoder trained only on the test subject's trials is reported by Lee et al. 2020 ..., Lee et al. 2021 ... and Jiang et al. 2025 ..."
   Evidence: the claim itself is correct. The target reports only zero-shot (Table 2) and calibrated (Tables 3-4) results, with no network trained from scratch on the calibration trials and no per-subject baseline at any budget. But the three named works are per-subject decoders, not calibration evaluations that include a no-pretraining comparator. Some earlier calibration studies do carry that control:
   - Jiang et al. 2025, own covert-word data: an ablation without pretraining (Sec. VI, Fig. 8; already read).
   - Ko et al. 2025: a subject-dependent row next to the calibrated LOSO rows (Table I; already read, and cited by the target as [13]).
   - Tamm et al. 2020: no-transfer-learning versus transfer-learning (Fig. 12).
   These are the ≥3 comparable earlier works the rule needs. The best one read is Jiang 2025.
   Fix: restate the basis as "3 of 4 earlier calibration studies report a no-pretraining or subject-dependent comparator (Jiang 2025, Ko 2025, Tamm 2020); the target, which cites Ko, does not". Keep the Lee and Jiang Track 3 numbers as the values such a baseline would have to beat. The M12-undoes-Sec.-5 link is valid.

6. **Minor: wording implies Jiang's calibration was on Track 3.**
   Text at fault: Verdict s2 "3 of 17 ... already calibrate on the new subject's labelled trials (Appendix), one of them on Track 3, where pooled pretraining was dropped as ineffective [4]".
   Evidence: Jiang et al. calibrated on their own covert-word data (LOSO pretraining, then LOBO fine-tuning, Sec. V). On Track 3 they state that pretraining "being ineffective" led them to train per subject (Suppl. G) and report no pretrained number.
   Fix: "... one of which also tried pooled pretraining on Track 3 and dropped it as ineffective, reporting per-subject results only [4]".

7. **Minor: the references cite preprints that have since appeared in published venues.**
   Text at fault: refs [2], [4], [7] are listed as "arXiv preprint" only.
   Evidence (DOIs resolved): [2] appeared at the 2021 9th International Winter Conference on Brain-Computer Interface (BCI), doi:10.1109/BCI51272.2021.9385347. [4] appeared as "Decoding Covert Speech From EEG by Functional Areas Spatio-Temporal Transformer", IEEE Journal of Biomedical and Health Informatics, 2026, doi:10.1109/JBHI.2026.3653025. [7] appeared at the 2026 14th International Conference on Brain-Computer Interface (BCI), doi:10.1109/BCI69045.2026.11435045 (2026-02). The arXiv ids and titles match. The prior labels stay, since they follow the arXiv v1 dates: 2020-12-07, 2025-04-02 and 2025-11-11.
   Fix: add the published venue and DOI to each entry in the .md and .bib, keeping the arXiv ids.

8. **Minor: the next-steps section omits an existing design to follow.**
   Text at fault: "What the field needs next", first bullet, "at every budget, train the same network from scratch on the calibration trials alone".
   Evidence: Inoue et al. 2025 (Interspeech 2025, arXiv 2506.13835, EEG+EMG silent speech) already report calibration curves for a novel participant with pretrained models against "random initialization (scratch)" at each calibration amount (Sec. 3.3, 4.2). It is outside the imagined-EEG population, but it is a concrete template.
   Optional fix: cite it as the design to follow.

Checks with no finding:
- Body length: 6,917 characters with links counted as [n], within 2,500-7,000.
- No banned or pipeline wording before the Appendix. "slot-filled" and "topic table" appear only in the Appendix.
- `<!--calc-->` marks are present on own arithmetic.
- `short` has no slot codes.
- Concurrent label on Duhair et al. 2026 is right (print 2026-05; 91.37% vs 57.33% verified).
- Ko 2025 as prior is right (2025-11-11, more than 6 months before 2026-06).
- DOIs for [3], [5], [6], [8], [9] and the target resolve to the stated titles.
- Ko Table I values (0.817 / 0.781) and Jiang values (34.7%, 54.8 ± 9.1) are correct.

Count: 8 findings (3 major, 5 minor).
