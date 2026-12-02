# Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram

Beomjun Min, Jongin Kim, Hyeong-jun Park, Boreom Lee. BioMed Research International, vol. 2016, article 2618265, 2016. [doi:10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265)

## Verdict

The paper changes the decoder (M06) to segment statistics, Lasso, an extreme learning machine (ELM) and a 30-segment vote [[1]](#ref-1). ELM is new to imagined-speech EEG at the time (0 of 4 prior decoders, Appendix), but the advantage rests on an SVM that sits at chance and on a pooled gain over LDA of about 2.4 points (inference, Table 3), so M06 is standard. Evaluation (M12) is behind the best comparable work: 3 of 4 prior decoders test accuracy against chance, led by Yoshimura et al. [[2]](#ref-2); this paper states 50% chance and tests only classifiers against each other. The strongest results are vowel-versus-mute contrasts, 18 of the 25 top pairs in Table 2 (inference), and the mute cue carries no sound and nothing to imagine, so they contrast imagery with no imagery, not vowels. The gamma-band signal (§3.3) is not separated from muscle activity.

## Against the field, component by component

### M06 Decoder: segment statistics, Lasso, ELM and segment vote

**Usual approach:** All 4 prior imagined-speech EEG decoders use hand-crafted features with a shallow classifier (pattern match, Appendix): least-squares prototypes [[3]](#ref-3), Hilbert spectra with LDA [[4]](#ref-4), wavelets with RF, NB or SVM [[5]](#ref-5), sparse logistic regression [[2]](#ref-2); the paper's reference point is CSP with SVM [[6]](#ref-6), about 82% best and 73% average (§3.3). The paper keeps this template with ELM, which the same group had used on structural MRI (its ref. 17); none of the 4 priors uses ELM or a segment vote, 1 uses sparse selection (Appendix).

**State of the art:** A 2020 [later] kernel ELM reaches 80.17–85.57% on the best word pair per subject (four covert words, 6 subjects, 50 trials per word, settings picked on CV accuracy, chance 50%) [[7]](#ref-7). On five imagined vowels a 2021 [later] CNN reports 85.66% (50 subjects, chance 20%) on a random 70/30 split of 85%-overlapping windows [[8]](#ref-8). With all segments of a trial kept in one fold, a 2026 [later] re-analysis finds /i/ versus /u/ near chance on 15 subjects [[9]](#ref-9).

The comparison does not support "ELM and its variants showed better performance" (§4). SVM and linear SVM were dropped for non-convergence (§3.2) and SVM-R labels 96% of trials positive (inference, Table 3), as the authors note (§3.2), so the remaining comparator is LDA. Pooled over all pairs and subjects, Table 3 gives ELM-R 67.8%, ELM-L 68.5% and LDA 65.4% (inference): +2.4 points absolute, 3.7% relative, for ELM-R. The segmentation gain over whole trials (§3.3) has no numbers; the authors call it an assumption still to be proved. Credit: test segments come only from test trials (§2.3.1), avoiding the leakage shown in [[9]](#ref-9). Verdict: standard.

### M12 Evaluation: within-subject CV and chance

**Usual approach:** 3 of the 4 prior decoders test accuracy against chance (pattern match, Appendix): significance per word set [[3]](#ref-3), a binomial model [[4]](#ref-4), and significance and permutation tests on covert /a/, /i/ and no-imagery with 50 trials per task [[2]](#ref-2), the closest design. The paper states 50% chance (§3.2) and runs paired t-tests between classifiers only.

**State of the art:** The 2026 [later] re-analysis groups trial segments into folds and adds a post-imagery window: median pairwise accuracy falls from 0.89 to 0.74 with grouping and to 0.55 after imagery [[9]](#ref-9).

With 100 trials per pair, about 59% is needed to beat chance at 5% one-sided (inference), so pairs such as /e/ versus /u/ at 58.36% for subject 2 (Table 1) are not shown above chance. Verdict: behind; yardstick, the best comparable work [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued vowel imagery, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class-label supervision | – | standard |
| M03 Training and adaptation | Per subject and pair; λ by CV (§3.3); Lasso fold placement unstated | Per-subject calibration; nested selection 1 of 4 prior | – | standard |
| M04 Use-time action | Five vowels plus a silent mute cue; 50 trials per class | Cued imagined speech | – | standard |
| M05 Sensors | 64-channel EEG, 1–100 Hz; gamma best (§3.3) | Scalp EEG | – | standard |
| M06 Processing and decoding | Segment statistics + Lasso + ELM variants + segment vote | Hand-crafted features + shallow classifier, of 4 prior (pattern match 4) | Best word pair 85.57%, kernel ELM [[7]](#ref-7) [later] | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | standard |
| M08 Output | Binary label per pair | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cued class label | Cue as reference | – | standard |
| M12 Evaluation | 10 × 10-fold CV over whole trials, one day; chance stated, not tested | Accuracy tested against chance, of 4 prior (pattern match 3) | Trial-grouped CV, post-imagery window [[9]](#ref-9) [later] | behind |
| M13 Device and cost | Offline laboratory analysis | Offline | – | standard |

## Where the claims outrun the evidence

- Table 3 cannot be read as labelled: each classifier's rows sum to 3750 trials (15 pairs × 5 subjects × 50), so rows are true classes and the printed "sensitivity" and "specificity" are predictive values (inference). Read so, SVM-R has 98.0% sensitivity and 6.0% specificity (inference), the reverse of "higher specificity" (§3.2).
- Tables disagree for subject 2: /a/ versus /i/ is 100% in §3.2 and 99.02% in Table 1; /i/ versus mute is 99.30% in Table 2 and 99.01% in Table 1, and Table 2 omits /i/ versus /u/ (97.07%) from the top five.
- Fig. 6 is subject 1 in §3.3, subject 2 in its caption.
- Gamma (30–70 Hz) gives the results and the other bands stay near chance (§3.3), with gamma raised over both temporal regions (Fig. 4); no artifact rejection or EMG reference is described (§2.3.1). The authors concede the link to intracranial high gamma "is not easy" (§3.3); a [later] study reads sustained peripheral high-frequency power as muscle tension [[9]](#ref-9).
- "Single trial" (Abstract) means one 3 s trial voted over 30 segments and decided between two classes (§2.3.1).

## What the field needs next

- M12: per-pair tests against chance (binomial or permutation), trial-grouped folds and a post-imagery window, as in [[9]](#ref-9).
- M04: vowel contrasts with an auditory-only control instead of a silent mute class.
- M05: EMG channels before gamma features are credited.
- M06: ELM against tuned SVM and LDA, Lasso and λ fit inside training folds.

## Questions for the authors

- Was the Lasso selection, and the λ in Fig. 6, fit inside each training fold or on all segments of a subject?
- Which hidden-neuron count, kernel widths and seeds did ELM use, and how were SVM-R and LDA tuned?
- Which frequency band fed the reported features: 1–100 Hz (§2.3.1) or 30–70 Hz (§3.3)?
- Over which units were the paired t-tests run, with what correction?

## Appendix: literature search

Target-time population for both topics: imagined, covert, unspoken or internal speech decoders from scalp EEG (one EEG and MEG study) first public before 2016-06 (target published 2016-12-19), found by a full-text pattern over the whole wiki and triaged by hand; ECoG, fMRI, perception, ERP-only and review papers excluded; versions once. 4 prior unique studies [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2); 2 [concurrent], [[10]](#ref-10) and arXiv 1705.07771; 0 unclassified. Cited by the paper but outside the wiki and the counts: DaSalla et al. 2009 [[6]](#ref-6), Brigham and Kumar 2010, Riaz et al. 2014, Idrees and Farooq 2016. Same-group priors: Kim, Lee and Lee 2014 (EEG vowel perception, outside the production population) and Qureshi, Min, Jo and Lee 2016 (hierarchical ELM, structural MRI).

M06, elm-classifier-imagined-speech-eeg. Inclusion rule: closed-set imagined-speech decoders from scalp EEG; design compared is the classifier family (ELM and kernel variants against SVM, LDA, sparse logistic regression and others), sub-trial segmentation with a majority vote, and sparse feature selection. Ledger population, all years: 167 unique studies (pattern match); ELM term in 45 (mention count, upper bound). Among the 4 prior (pattern match, checked in body text): hand-crafted features with a shallow classifier 4; ELM 0; segment vote 0; sparse selection 1; SVM 1; LDA 1. Read: [[2]](#ref-2) (prior), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9) ([later]). Known-item recall 0.4.

M12, imagined-speech-eeg-chance-reference (published table, reused). Inclusion rule: closed-set imagined-speech decoders from scalp EEG; design compared is whether accuracy is tested against chance, chance is stated without a test, or chance is not referenced. Ledger population, all years: 167 unique studies (pattern match). Among the 4 prior (pattern match, checked in body text): tested against chance 3; stated without a test 1; no chance reference 0. Read: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2) (prior), [[9]](#ref-9) ([later]). Known-item recall 0.25.

## References

Numbered by first citation. BibTeX in the same order and keys: [vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram.bib](vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram.bib).

1. <a id="ref-1"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Target. Published version read. [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
2. <a id="ref-2"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; deciding prior for M12 (tests against chance) and M06 (sparse logistic regression). [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md)
3. <a id="ref-3"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; test against chance (M12). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
4. <a id="ref-4"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial test against chance (M12). [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
5. <a id="ref-5"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; chance stated without a test (M12). [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
6. <a id="ref-6"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334–1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior; cited by the target (ref. 9) and described there (Sec. 3.3); not in the wiki.
7. <a id="ref-7"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10(2), 217–226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). Later; kernel ELM on covert words; state of the art for M06. [later] [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md) [wiki: pmc-7235109-elm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7235109-elm/article.md)
8. <a id="ref-8"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Later; five imagined vowels (M06). [later] [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md) [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md)
9. <a id="ref-9"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press)*, 2026. <https://repository.essex.ac.uk/43678/> Later; trial-grouped CV and post-imagery window (M12); vowel contrast (M06). [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
10. <a id="ref-10"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1(1), 3. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). Concurrent; cited by the target. [concurrent] [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
