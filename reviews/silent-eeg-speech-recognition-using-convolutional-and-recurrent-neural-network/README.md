# Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification

Vorontsova, Menshikov, Zubov, Orlov, Rikunov, Zvereva, Flitman, Lanikin, Sokolova, Markov, Bernadotte. Sensors 21(20):6744, 2021. [doi:10.3390/s21206744](https://doi.org/10.3390/s21206744)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued silent reproduction, no user training | Prompted imagery |  | ● Standard (Silent and vocalised sessions recorded (Sec. 2.1).) |
| M02 Teacher signal | Prompt labels: 8 commands plus pseudoword | Class labels from prompts |  | ● Standard (Binary word pair not named (Table 4).) |
| M03 Train / calibrate | Sweep over 1 to 256 individuals; split unit unstated | Per-subject only; of 33 prior | 20 of 33 | ● Standard (Pooling fails (13.39% at 256, Table 4); no spread reported for the one-individual result.) |
| M04 Use-time act | Cued single-word silent speech, offline | Cued imagined speech |  | ● Standard (No online use.) |
| M05 Sensing | 40-channel wet EEG, 268 participants | Scalp EEG |  | ● Standard (Cohort 270 (Abstract), 268 (Sec. 2.1), 258 by subgroup counts.) |
| M06 Decoding | ResNet18 + 2 GRU on a 256 × 256 tensor | Shallow classifier; of 33 prior | 22 of 33 | ● Standard (CNN and recurrent layers combined in 5 prior studies (Saha 2019a-c, Singh and Gumaste 2019, Krishna 2020); no CNN-only or shallow baseline.) |
| M07 Runtime aids | None (closed set, Softmax) | No lexicon |  | ● Standard (Closed set.) |
| M08 Output | Class labels | Class label |  | ● Standard (No command execution.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study; the no-feedback claim (Sec. 4) is untested.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt identity, light-sensor onset mark | Prompt identity as reference |  | ● Standard (No compliance check; no data-availability statement.) |
| M12 Evaluation | No chance level or test for any accuracy | Chance term; of 33 prior | 20 of 33 | ▼ Behind (Best comparable work: Suppes 1997, Deng 2010, Yoshimura 2016 and Sereshkeh 2018 bound or test chance.) |
| M13 Hardware & limits | Offline, healthy adults | Offline |  | – Not applicable (No device or patient test.) |

</details>

## Verdict

The paper changes the decoder (M06), ResNet18 plus two GRU layers on a 256 × 256 EEG tensor, and the training design (M03), a sweep from one to 256 pooled individuals of a 268-participant cohort [[1]](#ref-1). M06 is standard: CNN and recurrent layers were already combined in 5 of 33 prior decoders (Appendix), and with no CNN-only or shallow baseline the GRU is untested. M03 is standard: its 9-class results far above chance (84.51%, 82.34%) come from one or two unidentified individuals with no spread reported; with 32 or more individuals, or on unseen people, accuracy is 10.1–18.91% against 11.1% chance (inference) (Table 4). M12 is behind: no chance level or test is given for any accuracy, yet cross-population transfer is declared confirmed on 51.4–52.3% binary accuracy (Table 4, Sec. 5), which is not shown to exceed chance.

## Against the field, component by component

### M06 Processing: CNN followed by a recurrent layer

**Usual approach:** before 2021-04, imagined-speech EEG decoders mostly used hand-crafted features with a shallow classifier (22 of 33 prior studies, pattern match, unique studies, Appendix); CNNs 10, recurrent layers 8.

**State of the art:** in 2022 the best five-item Track 3 result (words and short phrases, within-subject, chance 20%) was 82.6% [[2]](#ref-2) [later]. The target's 84.51% on 9 classes (chance 11.1%, inference) is about 2 points higher at lower chance, for one person against a 15-subject benchmark (inference). An 82.4% for 8 words, leave-one-subject-out over 4 participants [[3]](#ref-3) [later], is a pilot that dropped one of five participants, used 10 weighted labels, reports macro-F1 0.70 and no chance level.

CNN and recurrent layers are combined in 5 prior studies (Appendix): Saha et al. 2019 (three papers), Singh and Gumaste 2019 and Krishna et al. 2020. Saha et al. ablated the pairing on KARA ONE: CNN alone 64.48%, CNN+LSTM 65.89% over five binary tasks (Table 2) [[4]](#ref-4). A CNN,GRU design (Jolly et al. 2019) is listed in Table IV of [[5]](#ref-5) [concurrent]. With only four deep backbones compared (Sec. 3.2), neither the GRU nor the tensor is shown to add anything. Verdict: standard.

### M03 Training: one individual versus pooled individuals

**Usual approach:** per-subject training and testing with no held-out-subject test (20 of 33 prior studies, pattern match, unique studies, Appendix); Saha et al. already tested on a held-out 14th subject [[4]](#ref-4). The paper doubles the training set from 1 to 256 individuals but reports 1, 2, 32 and 256 (Sec. 2.8, Table 4).

**State of the art:** in 2026, with 15 subjects and five classes, zero-shot leave-one-subject-out transfer is at chance and 60 calibration trials per class bring 53.71% [[6]](#ref-6) [later].

Pooling fails: 9-class limited-group test accuracy falls from 84.51% (one individual) and 82.34% (two) to 18.91% (32) and 13.39% (256), a 71.12-point (84% relative) drop (inference) (Table 4). The individual behind 84.51% is unnamed, its selection unstated, with no spread reported (Table 4). Verdict: standard.

### M12 Evaluation: chance reference and transfer claim

**Usual approach:** a chance term appears in 20 of 33 prior studies (pattern match, unique studies, Appendix); a permutation null in 1.

**State of the art:** in 2026, held-out-subject decoding is reported against an explicit chance floor, which it fails without calibration [[6]](#ref-6) [later].

The target calls 51.4–52.3% out-of-sample binary accuracy (Table 4; 53% in Sec. 3.2) better than random with no test count, class balance or test (Sec. 3.2). Read priors test or bound chance: significance tests [[7]](#ref-7), a binomial bound [[8]](#ref-8), permutation tests [[9]](#ref-9) and a 57.8% upper 95% limit of binary chance for that study's test size [[10]](#ref-10). Without the test count (Sec. 2.8) the target's transfer result is not shown to exceed chance. Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent reproduction, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Prompt labels: 8 commands plus pseudoword | Class labels from prompts | – | standard |
| M03 Training and adaptation | Sweep over 1 to 256 individuals; split unit unstated | Per-subject only; of 33 prior (pattern match 20) | LOSO: zero-shot at chance; 53.71% calibrated [[6]](#ref-6) [later] | standard |
| M04 Use-time action | Cued single-word silent speech, offline | Cued imagined speech | – | standard |
| M05 Sensors | 40-channel wet EEG, 268 participants | Scalp EEG | – | standard |
| M06 Processing and decoding | ResNet18 + 2 GRU on a 256 × 256 tensor | Shallow classifier; of 33 prior (pattern match 22) | Track 3, five items, within-subject: 82.6% [[2]](#ref-2) [later] | standard |
| M07 Lexicon and LM | None (closed set, Softmax) | No lexicon | – | standard |
| M08 Output | Class labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt identity, light-sensor onset mark | Prompt identity as reference | – | standard |
| M12 Evaluation | No chance level or test for any accuracy | Chance term; of 33 prior (pattern match 20) | Held-out subjects at chance [[6]](#ref-6) [later] | behind |
| M13 Device and cost | Offline, healthy adults | Offline | – | not applicable |

## Where the claims outrun the evidence

- "85% accuracy" in the title is one person's limited-data test (Table 4: 84.51%). Binary accuracy is 90.43% (Sec. 3.2), 88% (Abstract) and 87.9% (Sec. 4), but at most 89.5% in Table 4.
- Hypothesis 1 is declared confirmed (Sec. 5) on separable word distributions (Kolmogorov–Smirnov, Table 3) and out-of-sample binary accuracy the authors call "very modest" (Sec. 3.1); separable distributions do not show transfer to unseen people.
- The 70/20/10 split (Sec. 2.8) does not name its unit. Inputs are 2048-sample (about 4 s) windows (Sec. 2.7) against 5 s trials (Sec. 2.1); a random window split puts neighbours on both sides (inference).
- At cardinality 32 binary test accuracy (89.5%) exceeds training (70%) by 19.5 points (Table 4): a very small test set (inference).
- The cohort is 270 (Abstract), 268 (Sec. 2.1) and 258 by the Sec. 2.1 subgroup counts; no data or code release is stated.

## What the field needs next

- M03: one model per participant for all participants, with the distribution, and a calibration arm [[6]](#ref-6).
- M06: ablate the GRU and tensor against CNN-only and shallow baselines [[4]](#ref-4).
- M12: per-class test counts, a chance bound and seeds for every Table 4 cell; split by session.

## Questions for the authors

- Which participant forms the cardinality-1 sample, how was it chosen, and what is the spread over participants?
- Were splits over trials, windows or sessions; are windows aligned to word onsets?
- How many test windows per class enter each Table 4 cell? Which word pair is binary?
- What data selected ResNet18 + 2GRU?

## Appendix: literature search

Target first public 2021-10; [concurrent] window 2021-04 to 2022-04. One population for all three topics: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2021-04, the union of the ledger pattern population (167 unique studies) and the decoders listed for earlier targets in the published M12 table; reviews, synthetic data, MEG, intracranial recordings, speech-activity detection and analyses without a decoder excluded; versions merged, distinct papers of one group counted separately. Result: 33 prior unique studies. Cited by the target without a wiki folder: DaSalla 2009, Brigham and Kumar 2010, Zhao and Rudzicz 2015, Balaji 2017, Cooney 2018, Krishna 2019 (recurrent network, Refs. 7, 8, 30, 11, 13, 25). Counts are full-text pattern match (body text, upper bounds, categories overlap).

- M06, cnn-recurrent-hybrid-imagined-speech-eeg. Inclusion rule: closed-set imagined-speech decoders from scalp EEG before 2021-04; design compared is CNN and recurrent layers combined versus CNN-only, recurrent-only or a shallow classifier. Ledger: slot-filled 7,345, pattern match 167 unique studies. At target time: shallow classifier 22, CNN 10, recurrent 8, CNN and recurrent combined 5, of 33. [Concurrent]: Kumar and Scheme 2021, CNN+LSTM (ICASSP, doi:10.1109/ICASSP39728.2021.9413989) and [[5]](#ref-5). Read in full: [[4]](#ref-4), [[11]](#ref-11), [[5]](#ref-5), [[3]](#ref-3), [[2]](#ref-2). Known-item recall 0.33.
- M03, imagined-speech-eeg-cross-subject-calibration. Inclusion rule: same population; per-subject-only training and testing versus pooled training with held-out-subject testing or calibration. Ledger: slot-filled 1,526, pattern match 141 unique studies. At target time: held-out-subject term 13, none 20, of 33. Read in full: [[4]](#ref-4), [[6]](#ref-6). Known-item recall 1.0.
- M12, imagined-speech-eeg-chance-reference. Inclusion rule: same population; chance term (stated level or above-chance test) and permutation null. Ledger: slot-filled 6,960, pattern match 167 unique studies. At target time: chance term 20, none 13, permutation null 1, of 33. Read in full: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[12]](#ref-12), [[10]](#ref-10), [[6]](#ref-6). Known-item recall of the ledger pattern 0.0; its missed seeds Min 2016, Suppes 1997 and Yoshimura 2016 are among the 33.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Vorontsova, D., Menshikov, I., Zubov, A., Orlov, K., Rikunov, P., Zvereva, E., et al. “Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification.” *Sensors*, 2021, 21(20), 6744. doi:[10.3390/s21206744](https://doi.org/10.3390/s21206744). Target. [wiki: pmc-8541074-silentcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8541074-silentcnn/article.md) [wiki: doi-10.3390-s21206744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21206744/article.md)
2. <a id="ref-2"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Later; best five-class Track 3 result (M06). [later] [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
3. <a id="ref-3"></a>Milyani, A. H., Attar, E. T. “Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data.” *Frontiers in Human Neuroscience*, 2025, 19, 1668935. doi:[10.3389/fnhum.2025.1668935](https://doi.org/10.3389/fnhum.2025.1668935). Later; state of the art for M06 (8 words, LOSO). [later] [wiki: doi-10.3389-fnhum.2025.1668935](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1668935/article.md)
4. <a id="ref-4"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; deciding prior for M06 (CNN-only versus CNN+LSTM ablation). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md)
5. <a id="ref-5"></a>Tripathi, A. “Analysis of EEG frequency bands for Envisioned Speech Recognition.” *arXiv preprint*, 2022. arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). Concurrent; Table IV lists earlier CNN,GRU and CNN+LSTM designs (M06). [concurrent] [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
6. <a id="ref-6"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 144-150. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Later; state of the art for M03 and M12. [later] [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md) [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md)
7. <a id="ref-7"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; classification tested against chance (M12). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
8. <a id="ref-8"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound (M12). [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
9. <a id="ref-9"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; accuracies tested against chance with permutation tests (M12). [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
10. <a id="ref-10"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; deciding prior for M12 (confidence bound of chance). [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
11. <a id="ref-11"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; CNN decoder on the five-word Track 3 data (M06). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
12. <a id="ref-12"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; states chance levels and kappa (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/imagined-speech-eeg-cross-subject-calibration.csv`](../../components/M03/imagined-speech-eeg-cross-subject-calibration.csv): M03 topic "imagined-speech-eeg-cross-subject-calibration", every candidate paper with its decision (1526 slot-filled, 141 pattern match, usual design in 61, 3 read in full)
- [`components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv`](../../components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv): M06 topic "cnn-recurrent-hybrid-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 33, 8 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes (M05) and 10-h wear tests (M13) are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (M12, behind); all-weather rests on 4-8 word subsets.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder (M06) and word addition (M03) are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.
- [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/) (2021). Speech-latent target (M02) has a 2017 precedent and small, mixed gains with no spread reported; spectrogram-loss-only end-to-end loses to WORLD (M06); a preference test replaces listener transcription (M12).
- [High-performance brain-to-text communication via handwriting](../high-performance-brain-to-text-communication-via-handwriting/) (2021). Attempted handwriting (M04) is a new text-entry action, shown in one participant; label timing (M02) and decoder (M06) are standard and untested against alternatives.
- [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/) (2021). Sentence decoding from a person who cannot speak holds for 50 words and one participant; the decoder is standard for 2021, and an LM restricted to the test vocabulary drives the gain.
- [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/) (2021). Closed-loop sEEG word synthesis (M06) and audible-to-imagined transfer (M04) are standard; one participant; imagined output gets no word-content test (M12 behind Martin 2014).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
