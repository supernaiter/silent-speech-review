Evaluator: a language model separate from the writer

# Evaluation: Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer (arxiv-2504.03762)

Source checked: wiki papers/arxiv-2504.03762/source/text.txt (arXiv v1, sha256 d65e3ec8..., matches the target). Comparators were checked against their wiki copies (arxiv-2012.03632, doi-10.1109-tnsre.2021.3096874, pmc-9354666-bcicomp, pmc-8791746-persian, zenodo-mdrg, arxiv-2607.03844, doi-10.1016-j.imu.2024.101491, pmc-11595501-hybriddl), the EUSIPCO 2024 PDF (Rousis et al.), Crossref and the arXiv API.

Numbers that check out against v1: 54.8 ± 9.1 and the Table VII values (EEGNet 40.6, Lee 2021 48.1, TSception 52.2); Table II fine-tune 34.7 ± 10.7 against TSception 31.2 ± 8.3 with no significance mark; Table VI temporal-only 34.2 (fine-tune) and 27.4 (pretrain) against 26.9; the pretraining spread of 6.9 (Tables II, VI) against 6.3 (Tables III, V); Table III 28.4 → 34.7; 100 covert trials per subject (5 blocks × 20); "1000 utterances per word" (Sec. VII); the Supp. F and Supp. H quotes; Lee 2020's 59.47 and EEGNet 58.27; Lee 2021's 48.10 under per-subject 5-fold (56/14); 82.6% in Jeong 2022. The calc-marked arithmetic is correct (17.67, 3.5, 0.5).

## Findings

**1. (major) Standing: the "best earlier per-subject result" is wrong, and four earlier Track 3 decoders are missing.**
Text at fault (Verdict, sentence 1; verdict.json `standing.prior_best`; M12 **State of the art**; Appendix M12 "4 prior decoder studies"; M12 **Usual approach** "Three of four earlier Track 3 decoder studies"; linkedin.txt): "below the best earlier per-subject result on held-out released trials, 59.47% [2]".
Evidence: the later CNN-SNN paper (arxiv-2607.03844, Table II, already among this review's candidates) lists earlier per-subject Track 3 results that the review leaves out: Ko, Jeon and Suk, "Spectro-Spatio-Temporal EEG Representation Learning for Imagined Speech Recognition", ACPR 2021 (Springer 2022, doi:10.1007/978-3-031-02444-3_25), 70.19%; Li et al., "Enhancing Word-Level Imagined Speech BCI Through Heterogeneous Transfer Learning", EMBC 2024, 69.00%; Rousis et al., "Combining EEGNet with SPDNet Towards an End-To-End Architecture for Imagined Speech Decoding", EUSIPCO 2024 (August 2024), 66.93%; Zheng et al., BSPC 86:105324, 2023, 58.51%. All four are prior under the review's own window (before 2024-10). I checked Rousis et al. in full: "Training and validation took place separately for each subject", with 300 training, 50 validation and "the remaining 50 for testing" of 400 trials per subject, so these are the released test trials, and Table I gives 66.93%. That beats 59.47% on the competition's own test trials. I could not get the full texts of Ko 2022 and Li 2024, so their protocols are unconfirmed.
Fix: rebuild the M12 prior population with these four studies (8 or more prior decoders, not 4), read Ko 2022 and Li 2024, and restate the standing as follows. Best earlier per-subject result outside the competition: 66.93% on the released test trials (Rousis 2024). If Ko 2022 is per-subject on held-out trials, the best is 70.19% instead. The competition best is 82.6%. Correct the usual-design count and its denominator, the table cell "(3)", `short`, and linkedin.txt ("59.47%"). The verdict "below the best" survives; the gap widens.

**2. (major) The comparisons with 82.6% and 59.47% are not on the same condition, and the one exactly matched prior is not named as such.**
Text at fault: Verdict sentence 1 "far below the 82.6% competition winner on the test trials … though above the 48.10% it cites"; `standing.basis`.
Evidence: FAST scores per-subject 5-fold cross-validation over the 350 released training and validation trials (Supp. G: "performing a 5-fold cross-validation on each subject's 350 trials"). Lee 2021 uses exactly this protocol ("56 and 14 trials were used for training and testing", Sec. III.D), so 48.10% is the only prior under the same split, and FAST leads it by 6.7 points<!--calc-->. The 82.6% entries trained on the 350 trials and were scored once on 50 test trials that were later released ("The test data were released as 10 trials per class"). The method behind 82.6% is reported only in the organisers' review. Lee 2020 trained on 5-fold splits of the 300 training trials, used cropped decoding (1-s crops, 125-ms stride), and scored the 50 validation trials (all per-subject values are even percentages, which fits 50 trials). All three are per-subject, five-class and on the same subjects, but the trials scored and the amount of training data differ. These are near-matched comparisons, not matched ones.
Fix: in sentence 1, say that FAST leads the only same-split prior (48.10%, 5-fold over 350 trials) and is below the per-subject results on fixed held-out trials (66.93% test trials, 59.47% validation trials, 82.6% competition test trials), and that those results use a different split. Put the same wording in `standing.basis`.

**3. (major) The EEGNet 40.6% vs 58.27% comparison is presented as like-for-like, and it is not.**
Text at fault (M12 section): "The baselines are weaker than their sources: Table VII gives EEGNet 40.6%, while Lee et al. report 58.27% for EEGNet on the same data [2], 17.67 points higher".
Evidence: Lee 2020's EEGNet used cropped decoding and scored the validation trials (Sec. III), not 5-fold cross-validation over 350 trials. Rousis 2024 reports EEGNet at 50.26% per-subject on the test trials. "Their sources" is also inaccurate, because EEGNet's source is Lawhern et al., not Lee et al. The rules say numbers from different protocols must not be compared as if like-for-like.
Fix: write it as an inference. Two other per-subject evaluations on Track 3 put EEGNet at 50.26% (test trials [Rousis]) and 58.27% (validation trials, cropped training [2]), both above the 40.6% in Table VII, which suggests the baselines were not tuned for Track 3. Keep the calc mark on any difference you state. Change the related question to ask about tuning, without implying the protocols match.

**4. (minor) The later-work line picks a weak record and slightly misquotes it.**
Text at fault: M12 "A later study scored once on the test trials reports 31.3% (2026) [8]: cross-validated and test-trial numbers here are not interchangeable"; `standing.today`.
Evidence: 31.3% belongs to the "Pretrained encoder, LoRA" baseline in the MDRG README. The proposed fusion scores 30.5%. Rousis 2024 reaches 66.93% on the same test trials, so the low MDRG score does not show that test-trial scoring is intrinsically harder. Later per-subject results are also missing: CNN-SNN 2026 reports 80.13% on the validation trials (arxiv-2607.03844, [later]).
Fix: report MDRG as 30.5% (fusion), or label 31.3% as its best baseline. Drop the "not interchangeable" inference, or rest it on a matched pair. In `today`, name the strongest later per-subject result (80.13%, validation trials) alongside 82.6%.

**5. (minor) The M04 precedent is described loosely, and an older precedent may exist.**
Text at fault: "a 2022 Persian-word study asked for at least three silent repetitions per trial [6]".
Evidence: in Asghari Bejestani 2022 a "trial" holds one instance of each word. The repetitions happen within one 4-s word instance ("repeat the word silently for at least 3 times"), and 2.5 s of it is decoded. The cue was a sound heard with the eyes closed. That is exactly the cue-by-sound control the review asks for under "What the field needs next", and it is worth crediting as the design that avoids the visual confound. A likely older precedent is Deng, Srinivasan, Lappas and D'Zmura, J. Neural Eng. 7:046006, 2010 (imagined syllables repeated in rhythm within a trial), which appears in the wiki only as a reference in other papers. I could not check its trial structure.
Fix: write "within each decoded 4-s word instance", note the auditory, eyes-closed cue, and check Deng 2010 as the earliest precedent.

**6. (minor) The State of the art cell for M06 cites the target itself.**
Text at fault (table, M06): "34.7% in-house; 54.8% Track 3 cross-validated (this paper)"; slots.json M06 `sota`.
Evidence: state-of-the-art cells are only for results on the same task and condition from the best work. The target's own result is not state of the art on Track 3 (see 1), and the in-house set has no outside comparator.
Fix: use "–", or the best matched Track 3 per-subject result with its condition.

**7. (minor) The code-coverage claim has no source.**
Text at fault: "and the released code covers only Track 3 [1]".
Evidence: the paper only gives the repository URL (Abstract; Sec. III). The supporting claim (t31) is the writer's own note, located at "Sec. I-VII; Supp.", which says nothing about what the repository contains.
Fix: cite the repository README with its access date, or delete the clause.

**8. (minor) There is process wording before the Appendix.**
Text at fault (M06 **Usual approach**): "none found by the region-grouping search uses region-specific encoders (Appendix)".
Fix: state the finding with its count, e.g. "no earlier imagined-speech EEG decoder among the 167 studies uses region-specific encoders", and leave the search details to the Appendix.

**9. (minor) The body is at the length cap, and the fixes will add text.**
Evidence: the body before the Appendix is about 6,990 characters without the calc marks, against a 7,000 cap that is not meant to be filled.
Fix: trim. Candidates are the in-house state-of-the-art line in M06 and the duplicated TSception sentence (Verdict and M06).

**10. (minor) The Appendix names a study it does not cite, and the target's title changed.**
Text at fault: "the fourth (Shah et al. 2024)" has no reference entry. Ref 1 "Later version: IEEE Journal of Biomedical and Health Informatics" omits the retitle.
Evidence: Crossref gives the JBHI title as "Decoding Covert Speech From EEG by Functional Areas Spatio-Temporal Transformer". Shah et al. 2024 (doi:10.1016/j.imu.2024.101491) reports 73% under 10-fold cross-validation over 6,000 trials, with no per-subject scope stated.
Fix: add Shah 2024 as a reference, and give the JBHI title in ref 1.

Citations checked against Crossref and the arXiv API, all correct: LGGNet (TNNLS 35(7):9773-9786, 2024), TSception (TAFFC 14(3):2238-2250, 2023), Lee 2021 (TNSRE 29:1363-1374), Jeong 2022 (Front. Hum. Neurosci. 16:898300), Asghari Bejestani 2022 (BioMed Res. Int. 8333084, January 2022), arXiv 2012.03632, 2105.02786, 2104.02935 and 2504.03762, and JBHI 30(6):4974-4984. The Zenodo record 22807204 is titled "MDRG: Graph-Riemannian Multi-View Fusion for EEG Imagined Speech Decoding" (2026-09-17). "(code and results record)" is the writer's addition, which is acceptable as a descriptor. There are no banned words before the Appendix and no non-English text.

linkedin.txt: it repeats the 59.47% "best earlier per-subject result on held-out trials" (finding 1) and needs the same correction. Everything else in it matches the review.

Count: 10 findings (3 major, 7 minor).
