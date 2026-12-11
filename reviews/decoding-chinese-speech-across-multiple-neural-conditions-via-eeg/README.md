# Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization

Wang, Zhang, Xie, Qin, Zheng, et al. Frontiers in Psychology 17:1833448, 2026. [doi:10.3389/fpsyg.2026.1833448](https://doi.org/10.3389/fpsyg.2026.1833448)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued items, four conditions | Cued closed set |  | ● Standard (–) |
| M02 Teacher signal | Class labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per condition, one participant | Per-subject training |  | ● Standard (Within-subject only (Sec. 5.4).) |
| M04 Use-time act | Overt, overt under noise, attempted, imagined | One condition | 14 of 8,995 | ● Standard (Several modes earlier [@ma2025cpseed]; masked feedback new for Mandarin.) |
| M05 Sensing | 128 channels; 43-51 kept | Anatomical or data-driven subset |  | ● Standard (Rankings share 9-17 of 30.) |
| M06 Decoding | STFT-SVM; EEG-Conformer; multi-task variant | Published EEG classifiers |  | ● Standard (Multi-task below single-task (Sec. 5.2).) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed item set.) |
| M08 Output | 6 words or 24 tone vowels | Class label |  | ● Standard (Closed set.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued item labels | Cued class |  | ● Standard (Silent production unchecked.) |
| M12 Evaluation | 5-fold CV (SVM); other splits unstated | Selection off scored trials |  | ✕ Not reported (Condition order unstated.) |
| M13 Hardware & limits | Offline; one healthy male | Offline, healthy participants |  | ● Standard (Data on request.) |

</details>

## Verdict

The headline, 69.83% for six overt Mandarin words from one participant [[1]](#ref-1), had no earlier result on a shared measure; the nearest earlier figure is 45.73% for ten overt characters over 30 participants [[2]](#ref-2), with chance at 10%, and a [concurrent] study reports 69.93% for six overt single-character verbs from eight electrodes over 30 participants [[3]](#ref-3). Neither shares items, montage or protocol, so no matched result exists. The four-condition design (M04) is standard: five of 19 earlier Mandarin production studies recorded several modes (Appendix), two in scalp EEG with 20 or more participants [[2]](#ref-2) [[4]](#ref-4), and masking noise during speech was used earlier in ECoG [[5]](#ref-5); masked feedback is new for Mandarin. The electrode reduction (M05) is standard [[6]](#ref-6). Evaluation (M12) does not support two stated conclusions: that 97% condition accuracy validates the dataset, and that fewer electrodes improve decoding.

## Against the field, component by component

### M04 Use-time action: four production conditions

**Usual approach:** Of 19 earlier Mandarin production decoding studies (EEG, MEG, intracranial), 14 record one condition, most often overt speech alone (8); five record several modes, including vocalized, mimed and imagined sEEG [[7]](#ref-7) and overt, silent and imagined scalp EEG from 30 [[2]](#ref-2) and 20 participants [[4]](#ref-4). None of the 19 masks auditory feedback (Appendix), a gap the authors name (Sec. 1). The paper adds overt speech under masking noise and records one participant.

**State of the art:** No shared measure. Nearest: 69.93% for six overt verbs from eight electrodes over 30 participants [[3]](#ref-3) ([concurrent], 2026), not matched; for four imagined tones, 67.7% with six electrodes [[8]](#ref-8) against the paper's 29.17% (chance 25%), which is read out of 24-class predictions, a different protocol<!--calc-->.

Schippers et al. masked feedback with pink noise in three ECoG participants and decoding fell in all three [[5]](#ref-5); the paper's words fall from 69.83% to 57.29%, minus 18% relative<!--calc-->. That study also checked noise-evoked baseline shifts and held speaking volume with a meter; the paper does neither (Sec. 2.3), so louder speech or responses to the noise remain open causes. Verdict: standard. The paper departs from the single-condition norm, but each element has an earlier precedent [[2]](#ref-2) [[4]](#ref-4) [[7]](#ref-7) [[5]](#ref-5).

### M05 Sensors: electrode subset from importance rankings

**Usual approach:** Earlier EEG work fixes an anatomical subset in advance [[8]](#ref-8) or ranks channels from data, for example by attention weights, keeping 20 of 64 for Mandarin tones [[9]](#ref-9). The paper keeps the union of SHAP and random-forest top-30 lists, 43 to 51 of 128 channels (Table 11).

**State of the art:** 64-channel montages halved without significant loss on three imagined-speech datasets, with no electrode set stable across datasets [[6]](#ref-6) (2025, prior); the paper keeps a smaller share (34% to 40%<!--calc-->) but more electrodes (43 to 51 against 32) from a montage twice as dense.

The two rankings share 9 to 17 of their 30 electrodes<!--calc-->, not "a high degree of overlap" (Sec. 5.3), and EEG-Conformer word accuracy moves from minus 7.29 to plus 11.46 points with the subset (Table 12). Verdict: standard.

### M12 Evaluation: condition classification and electrode selection

**Usual approach:** Five of nine earlier EEG channel-subset studies fix the subset in advance or choose it inside training data [[8]](#ref-8); Rekrut et al. score reduction curves on the test set [[6]](#ref-6), and CAT-Net does not say [[9]](#ref-9). 3M-CPSEED runs its three modes in a fixed order inside every trial [[4]](#ref-4).

**State of the art:** Selection on the training set only with a chronological 70/30 split: 7.4 MEG sensors, 85.8% against 62.1% for all 203 [[10]](#ref-10) ([concurrent], 2026).

Condition accuracy averages 98.60% and 99.38% (Table 10), read as confirming "the validity of our multi-condition dataset" (Sec. 5.2). Conditions appear to have been recorded in separate blocks (two condition sets re-acquired whole, Sec. 2.4; order not stated), so condition is likely confounded with recording block and with articulation artifacts that ICA and filtering (Sec. 3.2.1) only partly remove. Where modes follow each other inside every trial, EEGNet separates mode pairs at 60.33% to 72.67% (chance 50%, one participant) [[4]](#ref-4). Electrode importance is computed "in the STFT-SVM task" (Sec. 4.4) on unstated trials, then scored on the same recordings, with no repeated runs. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued items, four conditions | Cued closed set | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | Per condition, one participant | Per-subject training | – | standard |
| M04 Use-time action | Overt, overt under noise, attempted, imagined | One condition (14) | – | standard |
| M05 Sensors | 128 channels; 43-51 kept | Anatomical or data-driven subset | – | standard |
| M06 Processing and decoding | STFT-SVM; EEG-Conformer; multi-task variant | Published EEG classifiers | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | 6 words or 24 tone vowels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued item labels | Cued class | – | standard |
| M12 Evaluation | 5-fold CV (SVM); other splits unstated | Selection off scored trials | – | not reported |
| M13 Device and cost | Offline; one healthy male | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- Section 1: "To the best of our knowledge, we were the first to develop multi-condition Chinese Mandarin EEG dataset"; earlier Mandarin EEG sets with two or three modes contradict it (Appendix) [[2]](#ref-2) [[4]](#ref-4) [[11]](#ref-11).
- "Significantly surpass chance levels across all evaluated tasks" (Sec. 5.1): Table 7 gives p = 0.067, 0.112, 0.617 and 0.584 for four STFT-SVM sets.
- Sec. 5.1 gives 69.83% against 31.67% for Intend words; Tables 7 and 8 give 61.46% and 25.62% for Intend; the quoted pair comes from Overt (EEG-Conformer) and Overt-noisy (STFT-SVM).
- Intend, called inner speech (Sec. 5.1), engages laryngeal muscles (Sec. 2.3) and scores 61.46%, above Overt-noisy at 57.29%.
- ChineseEEG is cited as overt speech (Sec. 1); it records silent reading [[12]](#ref-12).

## What the field needs next

- M04: masked-feedback trials with a noise-only baseline and volume monitoring [[5]](#ref-5), in several participants.
- M12: condition classification with conditions interleaved within sessions [[4]](#ref-4).
- M05: rankings inside training folds, tested against random subsets of equal size.

## Questions for the authors

- On which trials were the SHAP and random-forest importances computed?
- How were EEG-Conformer validation and test trials separated?
- In what order and sessions were the conditions recorded?

## Appendix: literature search

- Shared window: target first public 2026-07 (version of record, 27 July 2026); prior = first public before 2026-01; [concurrent] = 2026-01 to 2027-01.
- M04, mandarin-neural-speech-production-conditions (new topic). Inclusion rule: studies that record scalp EEG, MEG, ECoG, sEEG or intracortical activity while people produce Mandarin speech units overtly, silently or in imagery and run a decoder on it (dataset papers count when they report a decoding check), labelled by the production conditions recorded and whether auditory feedback is masked; perception, listening, silent-reading, handwriting and review papers, analyses without a decoder, and decoders run only on public data are excluded; versions count once. Counts: 5,595 unique studies slot-filled; 183 unique studies by keyword match; every candidate decided. Prior population: 19 unique studies, each labelled (confirmed): one condition 14 (overt only 8, imagined only 5, silent only 1); several conditions 5; three or more modes in scalp EEG 2; masked feedback 0. [Concurrent]: 5 studies, among them [[3]](#ref-3); date unresolved: 1; re-analyses of an included recording count once. Masked-feedback search over the main text of every paper (masking, white or pink noise near auditory or own-voice feedback, 271 papers matched): one earlier production decoder, [[5]](#ref-5). Read: [[4]](#ref-4), [[2]](#ref-2), [[11]](#ref-11), [[7]](#ref-7), [[9]](#ref-9), [[5]](#ref-5), [[8]](#ref-8), [[3]](#ref-3), [[12]](#ref-12). Known-item recall: 0.75 (3 of 4 seeds; the masked-feedback ECoG study is excluded from the Mandarin keyword set).
- M05, attention-weight-eeg-channel-subset (topic table, appended). Inclusion rule: topic-table rule, applied at 2026-01 to scalp-EEG speech decoders that decode from a channel subset; design compared: anatomical subset fixed in advance, filters, search, or ranking by a trained model's importance, attention or attribution. Counts: 7,329 unique studies slot-filled; 34 unique studies by keyword match in the table. Labelled for this review: nine earlier EEG studies (five subsets fixed in advance or embedded in training, one CSP filter, one search reported on test accuracy, one attention ranking, one best-sensor ranking); no count of the usual design is given. Read: [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8). Known-item recall: 0.5 stored with the topic table; 1.0 (3 of 3, versions merged) for this review's seeds.
- M12, neural-speech-channel-selection-validation (topic table, appended). Inclusion rule: topic-table rule, kept to scalp-EEG speech decoders at 2026-01; design compared: subset chosen in advance or inside training data versus chosen on data that include scored trials, or not stated. Counts: 6,960 unique studies slot-filled; 37 unique studies by keyword match in the table; the same nine labelled EEG studies as M05 (selection kept off scored trials or fixed in advance 5, on scored data 2, not stated 2). Read: [[10]](#ref-10), [[6]](#ref-6). Known-item recall: 0.8 stored with the topic table; 1.0 (3 of 3) for this review's seeds.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, H., Zhang, G., Xie, X., Qin, Y., Zheng, T., Zhou, C., et al. “Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization.” *Frontiers in Psychology*, 2026, 17, 1833448. doi:[10.3389/fpsyg.2026.1833448](https://doi.org/10.3389/fpsyg.2026.1833448). Target. Version of record, published 27 July 2026 (received 18 March 2026, accepted 3 July 2026); PMC13453738. [wiki: pmc-13453738-chineseds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13453738-chineseds/article.md) [wiki: pmc-13453738-chineeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13453738-chineeg/article.md) [wiki: pmc-13453738-chinese-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13453738-chinese-eeg/article.md) [wiki: pmc-13453738-cneeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13453738-cneeg/article.md) [wiki: doi-10.3389-fpsyg.2026.1833448](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fpsyg.2026.1833448/article.md) [wiki: pmcid-PMC13453738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmcid-PMC13453738/article.md)
2. <a id="ref-2"></a>Zhao, R., Bai, Y., Zhang, S., Zhu, J., Liu, H., Ni, G. “An open dataset of multidimensional signals based on different speech patterns in pragmatic Mandarin.” *Scientific Data*, 2025, 12, 1934. doi:[10.1038/s41597-025-06213-z](https://doi.org/10.1038/s41597-025-06213-z). Prior; published 8 December 2025. [wiki: pmc-12686446-mandataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12686446-mandataset/article.md) [wiki: pmc-12686446-mdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12686446-mdataset/article.md) [wiki: pmc-12686446-mdspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12686446-mdspeech/article.md) [wiki: pmc-12686446-opends2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12686446-opends2/article.md)
3. <a id="ref-3"></a>Liu, B., Chen, G., Yin, L., Liu, J. “Decoding Mandarin Action Verbs from EEG Using a Dual-LSTM Network: Towards Practical Assistive Brain-Computer Interfaces.” *Sensors*, 2026, 26(9), 2749. doi:[10.3390/s26092749](https://doi.org/10.3390/s26092749). Concurrent; published 29 April 2026. [concurrent] [wiki: pmc-13165879-mandarinverbs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13165879-mandarinverbs/article.md) [wiki: pmc-13165879-verb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13165879-verb/article.md) [wiki: pmc-13165879-verb2lstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13165879-verb2lstm/article.md) [wiki: doi-10.3390-s26092749](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s26092749/article.md)
4. <a id="ref-4"></a>Ma, X., Jiang, Y., Jiang, N. “3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech.” *Scientific Data*, 2026, 13, 34. doi:[10.1038/s41597-025-06346-1](https://doi.org/10.1038/s41597-025-06346-1). Prior; published online 8 December 2025. [wiki: pmc-12808263-3mcpseed](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12808263-3mcpseed/article.md) [wiki: pmc-12808263-3m-cpseed](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12808263-3m-cpseed/article.md) [wiki: pmc-12808263-cpseed](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12808263-cpseed/article.md)
5. <a id="ref-5"></a>Schippers, A., Berezutskaya, J., Vansteensel, M. J., Freudenburg, Z. V., Crone, N. E., Ramsey, N. F. “The effect of perceived auditory feedback on speech Brain-Computer Interface decoding performance.” *Clinical Neurophysiology*, 2025, 180, 2111403. doi:[10.1016/j.clinph.2025.2111403](https://doi.org/10.1016/j.clinph.2025.2111403). Prior; available online 26 October 2025. [wiki: doi-10.1016-j.clinph.2025.2111403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.clinph.2025.2111403/article.md)
6. <a id="ref-6"></a>Rekrut, M., Ihl, J., Jungbluth, T., Krüger, A. “How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs.” *Frontiers in Neuroergonomics*, 2025, 6, 1578586. doi:[10.3389/fnrgo.2025.1578586](https://doi.org/10.3389/fnrgo.2025.1578586). Prior; published 2 July 2025. [wiki: pmc-12263900-elecred](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12263900-elecred/article.md) [wiki: pmc-12263900-electrode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12263900-electrode/article.md) [wiki: doi-10.3389-fnrgo.2025.1578586](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2025.1578586/article.md)
7. <a id="ref-7"></a>He, T., Wei, M., Wang, R., Wang, R., Du, S., Cai, S., et al. “VocalMind: A Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language.” *Scientific Data*, 2025, 12, 657. doi:[10.1038/s41597-025-04741-2](https://doi.org/10.1038/s41597-025-04741-2). Prior; published 19 April 2025. [wiki: pmc-12009324-vocalmind](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12009324-vocalmind/article.md) [wiki: pmc12009324_vocalmind](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc12009324_vocalmind/article.md)
8. <a id="ref-8"></a>Li, H., Chen, F. “Classify Imaginary Mandarin Tones with Cortical EEG Signals.” *Proc. Interspeech 2020*, 2020, 4896–4900. doi:[10.21437/Interspeech.2020-1248](https://doi.org/10.21437/Interspeech.2020-1248). Prior. [wiki: isca-li20ma-eegtones](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li20ma-eegtones/article.md) [wiki: isca-li20ma_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li20ma_interspeech/article.md)
9. <a id="ref-9"></a>Zhuang, Y., Huang, C., Yu, Z., Zou, Y., Ju, J. “CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2511.10935](https://doi.org/10.48550/arXiv.2511.10935). arXiv:[2511.10935](https://arxiv.org/abs/2511.10935). Prior; arXiv v1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding) [wiki: arxiv-2511.10935-catnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.10935-catnet/article.md) [wiki: arxiv-2511.10935](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.10935/article.md)
10. <a id="ref-10"></a>Alba Diaz, P. A., Kwon, J., Berstis, K., Weed, M., Ferrari, P., Wang, J. “Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication.” *Frontiers in Human Neuroscience*, 2026. doi:[10.3389/fnhum.2026.1925703](https://doi.org/10.3389/fnhum.2026.1925703). Concurrent; published 23 September 2026. [concurrent] [wiki: pmc-13642280-megsensor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensor/article.md) [wiki: pmc-13642280-megsensorset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensorset/article.md) [wiki: pmc-13642280-megsensors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensors/article.md) [wiki: pmc-13642280-megopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megopt/article.md) [wiki: pmc-13642280-megspk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megspk/article.md) [wiki: fnhum-1925703-meg-sensor-set](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/fnhum-1925703-meg-sensor-set/article.md)
11. <a id="ref-11"></a>Xiong, W., Ma, L., Li, H. “Synthesizing intelligible utterances from EEG of imagined speech.” *Frontiers in Neuroscience*, 2025, 19, 1565848. doi:[10.3389/fnins.2025.1565848](https://doi.org/10.3389/fnins.2025.1565848). Prior; overt and imagined Mandarin speech EEG from the same trials, 13 participants. [wiki: pmc-12043648-eegsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-eegsynth/article.md) [wiki: pmc-12043648-ets](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-ets/article.md) [wiki: pmc-12043648-eeg-utterance-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-eeg-utterance-synth/article.md) [wiki: pmc-12043648-synthutt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-synthutt/article.md) [wiki: doi-10.3389-fnins.2025.1565848](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2025.1565848/article.md)
12. <a id="ref-12"></a>Mou, X., He, C., Tan, L., Yu, J., Liang, H., Zhang, J. “ChineseEEG: A Chinese Linguistic Corpora EEG Dataset for Semantic Alignment and Neural Decoding.” *Scientific Data*, 2024, 11, 550. doi:[10.1038/s41597-024-03398-7](https://doi.org/10.1038/s41597-024-03398-7). Prior; cited by the target (authors as given in its reference list). [wiki: pmc-11137001-chineseeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11137001-chineseeeg/article.md) [wiki: doi-10.1038-s41597-024-03398-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-03398-7/article.md)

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
- [`components/M04/mandarin-neural-speech-production-conditions.csv`](../../components/M04/mandarin-neural-speech-production-conditions.csv): M04 topic "mandarin-neural-speech-production-conditions", every candidate paper with its decision (5595 slot-filled, 183 pattern match, usual design in 14, 8 read in full)
- [`components/M05/attention-weight-eeg-channel-subset.csv`](../../components/M05/attention-weight-eeg-channel-subset.csv): M05 topic "attention-weight-eeg-channel-subset", every candidate paper with its decision (7329 slot-filled, 34 pattern match, usual design in 6, 2 read in full)
- [`components/M12/neural-speech-channel-selection-validation.csv`](../../components/M12/neural-speech-channel-selection-validation.csv): M12 topic "neural-speech-channel-selection-validation", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 5, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
