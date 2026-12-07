# Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network

Petrosyan, Voskoboinikov, Sukhinin, Makarova, Skalnaya, Arkhipova, Sinkin, Ossadtchi · Journal of Neural Engineering 19(6), 066016 · 2022 · [doi:10.1088/1741-2552/aca1e1](https://doi.org/10.1088/1741-2552/aca1e1) · bioRxiv v1 [doi:10.1101/2022.06.07.495084](https://doi.org/10.1101/2022.06.07.495084), the version whose values are used here (journal abstract: 55% and 70%)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt sentence reading | Prompted overt speech |  | ● Standard (Prompted reading aloud by two epilepsy patients.) |
| M02 Teacher signal | Frozen log-mel stage | Joint auxiliary loss (of 3 prior) | 2 of 3 | ● Standard (Staged acoustic pretraining is prior (Krishna et al. 2019); no value for the claimed gain over concurrent training.) |
| M03 Train / calibrate | Per patient, first 70% of data | Per participant |  | ● Standard (No validation set, seeds or normalization data reported.) |
| M04 Use-time act | Overt, causal, offline | Overt speech |  | ● Standard (No online run.) |
| M05 Sensing | One shaft or strip, MI-chosen | Data-driven filter (of 24 prior) | 10 of 24 | ● Standard (Selection data not stated; Fig. 12d groups do not match the montage.) |
| M06 Decoding | Compact CNN, weight patterns | Input attribution (of 4 prior) | 4 of 4 | ● Standard (Method from the group's 2021 network; compared only with internal ResNet variants.) |
| M07 Runtime aids | None | None |  | ● Standard (No language model, by the authors' choice.) |
| M08 Output | 26 words plus silence | Closed word set |  | ● Standard (Log-mel output is not intelligible (Sec. 4.2).) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No interaction.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No interaction.) |
| M11 Eval reference | Manual plus DTW alignment | Prompt labels |  | ● Standard (No alignment error reported.) |
| M12 Evaluation | Contamination test; one test block | No contamination test (of 26 prior) | 23 of 26 | ● Standard (Target ran the test; standard because 3 priors had it. One test block, error bars of unstated origin.) |
| M13 Hardware & limits | Drill-hole clinical implants | Clinical monitoring, offline |  | ● Standard (Two presurgical epilepsy patients.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes three components, each standard: the contact subset (M05), one shaft or strip chosen by mutual information, is a data-driven filter as in 10 of 24 prior subset decoders (Appendix); the frozen log-mel stage (M02) stages acoustic targets used before as joint losses or pretraining [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); the network (M06) is the group's own compact CNN [[5]](#ref-5). Its contamination test (M12) beats the usual no-test practice, but 3 priors ran one (Appendix). The headline, 58% for 26 words plus silence from six contacts (bioRxiv v1; 55% in the journal; chance 3.7%, Sec. 4.3), rests on one sEEG patient and one test block, with error bars of unstated origin and no named test (Fig. 12). The premise held later: 66.44% on 61 words from about 11 sEEG channels, 12 subjects, six seeds [[6]](#ref-6).

## Against the field, component by component

### M05 Sensors: one shaft or strip chosen by mutual information

**Usual approach:** Of 24 prior channel-subset speech decoders from neural recordings, 10 filter channels on data, 6 take an anatomical subset, 5 rank single channels, 2 search with the decoder, 1 uses sparsity (pattern match, Appendix). Mutual information with the 60-100 Hz envelope (Sec. 4.2) is such a filter, limited to one implant, as Kellis et al. kept five of 16 electrodes within one micro-ECoG grid [[7]](#ref-7).

**State of the art:** BrainStratify (2025) [later] reaches 66.44 ± 3.65% top-1 on 61 Chinese words read aloud, 12 sEEG subjects, subject-dependent, about 11 channels grouped without labels and then selected by decoding performance [[6]](#ref-6);

Angrick et al. [[8]](#ref-8), whom the target contrasts itself with (Sec. 1), selected features from 119 contacts on 11 shafts. Stimulation mapping checks the site (Sec. 4.2); Fig. 12d's "significantly better" names no test. Verdict: standard.

### M02 Training-only supervision: frozen log-mel stage

**Usual approach:** Of 3 prior decoders with a training-only acoustic target, 2 use a joint auxiliary loss [[2]](#ref-2), [[3]](#ref-3) and 1 pretrains the regression to initialise the recognizer [[4]](#ref-4) (pattern match, Appendix). The target fixes a 40-coefficient log-mel decoder and classifies its hidden state (Sec. 3.3.1).

**State of the art:** The best later intracranial text decoder drops the acoustic target (2023): 25.5% median WER, one participant with anarthria, attempted silent sentences, real time, language model, 1,024 words [[9]](#ref-9); context only.

The staging gain (Conclusion) has no value. Fig. 12b compares six acoustic targets including MFCC, not direct classification; for Patient 2 reflection coefficients beat log-mel (about 0.82 against 0.70), and the authors note small differences (Sec. 4.4). Verdict: standard.

### M06 Decoder: compact network with weight patterns

**Usual approach:** All 4 prior speech decoders whose trained model is interpreted use input attribution, including per-electrode loss gradients [[2]](#ref-2) (pattern match, Appendix). The target turns filter weights into spatial and frequency patterns (Fig. 11) by the method of its ref. 40 [[5]](#ref-5) (Sec. 4.3.1).

**State of the art:** Maghsoudi et al. (2026) [later] patch sEEG decoder activations on held-out samples against a permutation null [[10]](#ref-10).

The patterns are matched to physiology qualitatively (Sec. 4.3.1) with no null, and "on par or better" (Abstract) rests on internal ResNet variants (Fig. 12a), with no published decoder run and no named test (Sec. 4.4). Verdict: standard.

### M12 Evaluation: acoustic-contamination test

**Usual approach:** No contamination test: of at least 26 prior intracranial overt-speech decoders, 3 ran one after Roussel et al. [[11]](#ref-11) [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14) (pattern match, Appendix). The target's 10,000 audio permutations with false-discovery-rate control (Sec. 4.1) match those three: standard, not ahead.

**State of the art:** Peterson et al. (2024) [later] remove speech artifacts by spatial filtering with consonant accuracy kept [[15]](#ref-15).

The weakness is one 20-minute test block per patient (Sec. 3.4); later sEEG work averages six seeds [[16]](#ref-16). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt sentence reading | Prompted overt speech | – | standard |
| M02 Training-only supervision | Frozen log-mel stage | Joint auxiliary loss (of 3 prior) (pattern match 2) | – | standard |
| M03 Training and adaptation | Per patient, first 70% of data | Per participant | – | standard |
| M04 Use-time action | Overt, causal, offline | Overt speech | – | standard |
| M05 Sensors | One shaft or strip, MI-chosen | Data-driven filter (of 24 prior) (pattern match 10) | [[6]](#ref-6) (2025): 66.44%, 61 words, 12 subjects | standard |
| M06 Processing and decoding | Compact CNN, weight patterns | Input attribution (of 4 prior) (pattern match 4) | [[10]](#ref-10) (2026): held-out patching, null | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | 26 words plus silence | Closed word set | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Manual plus DTW alignment | Prompt labels | – | standard |
| M12 Evaluation | Contamination test; one test block | No contamination test (of 26 prior) (pattern match 23) | [[15]](#ref-15) (2024): artifact removal | standard |
| M13 Device and cost | Drill-hole clinical implants | Clinical monitoring, offline | – | standard |

## Where the claims outrun the evidence

- "[T]he first attempt to achieve acceptable individual words decoding accuracy from cortical activity sampled with the compact non-intracortical probes" (Sec. 1) leaves "acceptable" undefined and rests on one sEEG patient.
- "This ensures that the observed accuracy will transfer to real patients with speech" deficits (Sec. 5) rests on overt speech of two epilepsy patients; the authors add that transfer depends on the case and needs patient training (Sec. 5).
- Fig. 12d's groups do not match the Sec. 2 montage, and its best (about 0.69 and 0.59) do not reproduce 58% and 72% (inference).
- Sec. 4.2 compares its correlations with ref. 4 as a multi-shaft sEEG study; ref. 4 is an ECoG study [[17]](#ref-17), the sEEG work is ref. 5 [[8]](#ref-8).
- Standardization (Sec. 3.1) and contact selection (Sec. 4.2) do not name their data, so test leakage is open.

## What the field needs next

- M05: contacts chosen on training data only, against all-contact baselines, several patients and seeds.
- M02: staged, joint and no acoustic target on identical data.
- M06: weight patterns tested against a null.
- M12: a held-out session as test set.

## Questions for the authors

- Which data chose the contacts, and which configuration and run produced 58% and 72%?
- What do the Fig. 12 error bars and the abstract's "on average" summarise?
- Was one hour recorded per patient or in total, given 30 and 65 repetitions (Sec. 2)?
- Were standardization statistics fit on training data only?

## Appendix: literature search

Prior means first public before 2021-12; [concurrent] 2021-12 to 2022-12 (target first public 2022-06, bioRxiv). Each topic keeps the population of its reused topic table, redrawn at that cutoff; M12 is limited to intracranial overt-speech decoders because the confound exists only there.

- M05, neural-speech-channel-subset-selection. Inclusion rule: decoders of produced, attempted, imagined or covert speech from EEG, MEG, ECoG, sEEG or intracortical recordings that decode from a channel subset smaller than the recorded array, or decode or rank single channels; perception-only, reviews, artifact-only removal, non-neural sensors and hardware-fixed montages excluded; versions once. Counts: 7,329 unique studies slot-filled for M05; 37 unique studies pattern match. Prior: 24 unique studies; data-driven filter 10, anatomical subset 6, single-channel ranking or decoding 5, wrapper search 2, embedded sparsity 1 (pattern match, designs read). Read: [[8]](#ref-8), [[7]](#ref-7); state of the art [[6]](#ref-6), [[16]](#ref-16). Known-item recall 0.71.
- M02, auxiliary-speech-feature-regression. Inclusion rule: text or unit decoders from a non-acoustic signal whose training regresses acoustic or articulatory features of the paired speech from an intermediate layer discarded at use, jointly or in an earlier stage; synthesis, pretrained-encoder targets and inversion excluded. Counts: 31 unique studies slot-filled for M02; 16 unique studies pattern match. Prior: 3; joint auxiliary loss 2, staged pretraining 1. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); state of the art [[9]](#ref-9). Known-item recall 0.0.
- M06, decoder-internal-interpretability. Inclusion rule: speech decoders from any signal whose trained model is analysed by input attribution (including weight-to-pattern transforms), hidden-layer probing or internal interventions; architecture ablations and interpretable features without analysis excluded. Counts: 7,345 unique studies slot-filled for M06; 38 unique studies pattern match. Prior: 4; input attribution 4, hidden-layer probing 1, neural recordings 1. Read: [[2]](#ref-2); state of the art [[10]](#ref-10).
- M12, intracranial-overt-speech-acoustic-contamination-control. Inclusion rule: intracranial decoders of overt speech with an explicit audio-neural contamination test or artifact removal; a confound named only in related work does not count; assessment studies without a decoder are not counted. Counts: 6,960 unique studies slot-filled for M12; 618 unique studies pattern match. Prior: at least 26 decoders (20 before 2020, 0 with a test; 6 more to 2021-11, 3 with a test, 1 naming it only) (pattern match, read). Read: [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14); state of the art [[15]](#ref-15). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Petrosyan, A., Voskoboinikov, A., Sukhinin, D., Makarova, A., Skalnaya, A., Arkhipova, N., et al. “Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network.” *Journal of Neural Engineering*, 2022, 19(6), 066016. doi:[10.1088/1741-2552/aca1e1](https://doi.org/10.1088/1741-2552/aca1e1). Target. First public as bioRxiv 10.1101/2022.06.07.495084 (2022-06); journal version online 2022-11. [wiki: doi-10.1101-2022.06.07.495084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.06.07.495084/article.md)
2. <a id="ref-2"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior, cited by the target as ref. 31; joint auxiliary MFCC loss. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
3. <a id="ref-3"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). Prior, cited by the target as ref. 48; joint speech-feature regularisation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md) [wiki: pmc-9591243-brain2char](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9591243-brain2char/article.md)
4. <a id="ref-4"></a>Krishna, G., Tran, C., Carnahan, M., Han, Y., Tewfik, A. H. “Improving EEG based Continuous Speech Recognition.” *arXiv preprint*, 2019. arXiv:[1911.11610](https://arxiv.org/abs/1911.11610). Prior; recognizer initialised from an acoustic and articulatory regression network (EEG). [wiki: arxiv-1911.11610-impeegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11610-impeegasr/article.md)
5. <a id="ref-5"></a>Petrosyan, A., Sinkin, M., Lebedev, M., Ossadtchi, A. “Decoding and interpreting cortical signals with a compact convolutional neural network.” *Journal of Neural Engineering*, 2021, 18(2), 026019. doi:[10.1088/1741-2552/abe20e](https://doi.org/10.1088/1741-2552/abe20e). Prior, same group, cited by the target as ref. 40; motor ECoG.
6. <a id="ref-6"></a>Zheng, H., Wang, H., Jing, Y., Lin, P., Zhao, H., Chen, W., et al. “BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics.” *arXiv preprint*, 2025. arXiv:[2505.20480](https://arxiv.org/abs/2505.20480). Later; state of the art for M05 on the 61-word sEEG benchmark. [later] [wiki: arxiv-2505.20480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.20480/article.md)
7. <a id="ref-7"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; five of 16 micro-ECoG electrodes for ten words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)
8. <a id="ref-8"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior, cited by the target as ref. 5 (bioRxiv 2020-12); sEEG decoder with features from 119 contacts on 11 shafts. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
9. <a id="ref-9"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Later; state of the art for M02. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
10. <a id="ref-10"></a>Maghsoudi, M., Mishra, A., Dutta, S. “Mechanistic Interpretability Reveals Shared Causal Subspaces in Brain-to-Speech Decoders.” *arXiv preprint*, 2026. arXiv:[2609.31992](https://arxiv.org/abs/2609.31992). Later; state of the art for M06. [later] [wiki: arxiv-2609-31992-mechinterp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-31992-mechinterp/article.md) [wiki: arxiv-2609.31992](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31992/article.md)
11. <a id="ref-11"></a>Roussel, P., Le Godais, G., Bocquelet, F., Palma, M., Hongjie, J., Zhang, S., et al. “Observation and assessment of acoustic contamination of electrophysiological brain signals during speech production and sound perception.” *Journal of Neural Engineering*, 2020, 17(5), 056028. doi:[10.1088/1741-2552/abb25e](https://doi.org/10.1088/1741-2552/abb25e). Prior, cited by the target as refs. 42-43; contamination assessment without a decoder. [wiki: jne-17-abb25e-acoustic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/jne-17-abb25e-acoustic/article.md)
12. <a id="ref-12"></a>Wilson, G. H., Stavisky, S. D., Willett, F. R., Avansino, D. T., Kelemen, J. N., Hochberg, L. R., et al. “Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus.” *Journal of Neural Engineering*, 2020, 17(6), 066007. doi:[10.1088/1741-2552/abbfef](https://doi.org/10.1088/1741-2552/abbfef). Prior; contamination analysis and removal. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus) [wiki: doi-10.1088-1741-2552-abbfef](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abbfef/article.md) [wiki: pmc-8293867-dorsal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8293867-dorsal/article.md)
13. <a id="ref-13"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13(1), 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Prior (bioRxiv 2021-01); datasets checked for contamination. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md)
14. <a id="ref-14"></a>Kohler, J., Ottenhoff, M. C., Goulis, S., Angrick, M., Colon, A. J., Wagner, L., et al. “Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework.” *arXiv preprint (Neurons, Behavior, Data analysis, and Theory)*, 2022. arXiv:[2111.01457](https://arxiv.org/abs/2111.01457). Prior; Roussel test on sEEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework) [wiki: arxiv-2111.01457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01457/article.md)
15. <a id="ref-15"></a>Peterson, V., Vissani, M., Luo, S., Rabbani, Q., Crone, N. E., Bush, A., et al. “A supervised data-driven spatial filter denoising method for speech artifacts in intracranial electrophysiological recordings.” *Imaging Neuroscience*, 2024, 2. doi:[10.1162/imag_a_00301](https://doi.org/10.1162/imag_a_00301). Later (bioRxiv 2023-04); state of the art for M12. [later] [wiki: pmc-12290705-spfilt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12290705-spfilt/article.md) [wiki: pmc-10104030-spatiallfilter](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10104030-spatiallfilter/article.md)
16. <a id="ref-16"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Later; 61-word sEEG benchmark, top 10 training-set channels. [later] [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
17. <a id="ref-17"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Prior, cited by the target as ref. 4; ECoG grids. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)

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
- [`components/M02/auxiliary-speech-feature-regression.csv`](../../components/M02/auxiliary-speech-feature-regression.csv): M02 topic "auxiliary-speech-feature-regression", every candidate paper with its decision (31 slot-filled, 16 pattern match, usual design in 5, 3 read in full)
- [`components/M05/neural-speech-channel-subset-selection.csv`](../../components/M05/neural-speech-channel-subset-selection.csv): M05 topic "neural-speech-channel-subset-selection", every candidate paper with its decision (7329 slot-filled, 37 pattern match, usual design in 7, 8 read in full)
- [`components/M06/decoder-internal-interpretability.csv`](../../components/M06/decoder-internal-interpretability.csv): M06 topic "decoder-internal-interpretability", every candidate paper with its decision (7345 slot-filled, 38 pattern match, usual design in 32, 1 read in full)
- [`components/M12/intracranial-overt-speech-acoustic-contamination-control.csv`](../../components/M12/intracranial-overt-speech-acoustic-contamination-control.csv): M12 topic "intracranial-overt-speech-acoustic-contamination-control", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 20, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention (M06) standard: no attention-free baseline. Channel subset (M05) standard: 4 of 33 priors. Evaluation (M12) behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling (M04), closed-lexicon beam search (M07) and a hand-squeeze stop (M09) are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding (M06); CFC effect unshown: 12 of 144 uncorrected tests.
- [Inner speech recognition through electroencephalographic signals](../inner-speech-recognition-through-electroencephalographic-signals/) (2022). M06 standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 55 priors, pattern match). M12 standard; four-class trial counts exceed the inner-speech trials (inference).
- [Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification](../open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification/) (2022). Fine-tuned BART decoder (M06) and 50,265-token output (M08) standard; evaluation (M12) behind: teacher-forced scores, and without it EEG equals random input (BLEU-1 11.6 vs 11.8).
- [Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework](../synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework/) (2022). Attention encoder-decoder for sEEG (M06) is standard: the design preceded it in EEG and video and the baseline is handicapped; evaluation (M12) is behind, with no null for r or MSE.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
