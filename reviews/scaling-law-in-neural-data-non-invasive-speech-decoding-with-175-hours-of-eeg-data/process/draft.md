# Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data

Motoshige Sato, Kenichi Tomeoka, Ilya Horiguchi, Kai Arulkumaran, Ryota Kanai, Shuntaro Sasai. arXiv preprint, 2024. [arXiv:2407.07595](https://arxiv.org/abs/2407.07595)

## Verdict

The paper [[1]](#ref-1) changes training (M03: 175 h of read-aloud EEG from one participant, with EOG or lip EMG mixed into training EEG) and evaluation (M12: decoding from the EOG or EMG reference alone). M03 is behind: the scaling curve has one participant, one test set and no repeated seeds, while 3 earlier non-invasive decoders measured training-amount effects across participants (Appendix). M12 is standard: no earlier articulated-speech EEG or MEG decoder decodes from the muscle reference alone (Appendix), but an imagined-speech study had run an EMG-only bias check [[2]](#ref-2), and here the test covers one participant and only the lip muscles. The headline 48.5% top-1 and 76.0% top-10 come from the unaugmented model, whose EOG input alone reaches 28.8% top-10 (Table 4). The 2.9-h comparison with listening decoders gives different values in Table 5 and Section 6.

## Against the field, component by component

### M03 Training: 175 h from one participant, with artifact mixing

**Usual approach:** Of 27 earlier non-invasive speech or language decoders that state their training amount, 20 do not analyse decoding against it (Appendix). Of the other 7, the three read here span participants: Tang et al. [[3]](#ref-3) added fMRI sessions in 3 subjects; scores rose "by an equal amount each time the size of the training dataset was doubled" (Fig. 4b) and plateaued after 7 sessions (7.5 h) (Extended Data Fig. 7). Défossez et al. [[4]](#ref-4) varied the number of training subjects (Fig. 3C); Accou et al. [[5]](#ref-5) trained on 1 to 80 subjects and tested on 26 held-out ones. The 2 earlier non-invasive decoders with augmentation do not mix in recorded artifact signals (Appendix).

**State of the art:** Inoue et al. (2026) [[6]](#ref-6) [later], from the same group, show accuracy rising with training data in 24 healthy participants and one with incomplete locked-in syndrome (282.4 h in total; 56.6% on 64 mouthed words for healthy users, Abstract). Ballyk et al. (2026) [[7]](#ref-7) [later] re-inject artifact projections into MEG.

Here the curve rests on one participant, a "common test set" (Section 4.2) and a "best linear fit" (Fig. 3); the SD runs over 16 test batches, not seeds (Section 3.3). The subset rule is unstated; early sessions lie further from a chronological test set (inference). The authors' Appendix E ties accuracy to test-word overlap, which grows with duration (Fig. 7). Mixing costs 3.7 to 7.0 points of EEG top-10 (Table 4) (inference); top-1 after mixing is not reported. Verdict: behind; the best comparable work, Tang et al., repeats its curve in 3 subjects. The mixing is new among the 2 earlier non-invasive decoders (Appendix) but shown once: standard.

### M12 Evaluation: decoding from the muscle reference alone

**Usual approach:** Of 20 earlier articulated-speech decoders from EEG or MEG, 11 state no muscle control, 5 only remove artifacts, 3 decode before articulation, and 1 compares an EMG-only decoder (Appendix): Li et al. [[8]](#ref-8), 38.85% CER from EEG and 10.52% from sEMG on mouthed sentences (Table 3). In imagined speech, Bhadra et al. [[2]](#ref-2) computed CV accuracy "considering exclusively data recorded from the two EMG electrodes" (Methods).

**State of the art:** Inoue et al. (2026) [[6]](#ref-6) [later], same group: around-ear EEG orthogonalized against facial EMG still decodes 64 mouthed words at 24.5% (EMG alone 26.9%), 11 participants (Fig. 5); facial electrodes "did not capture all possible muscle activity near the ear" (Section 4.6). The group's [concurrent] Sato et al. (2024) [[9]](#ref-9) report electrode contributions to five-word decoding that EMG does not explain.

Without mixing, the reference channels alone reach 13.8% to 28.8% top-10 against 1.95% chance (Table 4; Section 4.1): the reported model uses eye and lip signals. After mixing, they fall to 2.69% to 7.04% while EEG keeps 69.0% to 72.3% (Table 4). The authors concede "the influence of EMG artifacts cannot be completely denied" (Section 4.4). EMG covers only the orbicularis oris (Section 3.1.2); jaw, tongue and neck are untested (inference). Verdict: standard; new in the setting, earlier in imagined speech, one participant.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud dialogue, fiction and text games | Read or cued speech | – | standard |
| M02 Training-only supervision | CLIP alignment to frozen wav2vec 2.0 latents | Contrastive alignment to speech features | – | standard |
| M03 Training and adaptation | 175 h, one participant; EOG or EMG mixed into training EEG | Training amount stated, not analysed (confirmed 20) | 282.4 h over 25 participants, 56.6% on 64 mouthed words [[6]](#ref-6) | behind |
| M04 Use-time action | Overt speech, offline | Overt or perceived speech | – | standard |
| M05 Sensors | 128-channel EEG over left language areas, EOG, lip EMG | Scalp EEG or MEG | – | standard |
| M06 Processing and decoding | HTNet and Conformer encoder; diffusion vocoder | Convolutional or transformer encoder | – | standard |
| M07 Lexicon and LM | No language model | No language model | – | standard |
| M08 Output | Segment identity; vocoded waveform | Segment retrieval | – | standard |
| M09 Confirmation | Offline study | Offline study | – | not applicable |
| M10 Correction | Offline study | Offline study | – | not applicable |
| M11 Reference construction | Chronological 80/10/10 split; 85% test word types seen | Held-out segments of seen vocabulary | – | standard |
| M12 Evaluation | Top-10 from the EOG or EMG reference alone | No muscle control stated (confirmed 11) | 24.5% after EMG orthogonalization, 11 participants [[6]](#ref-6) | standard |
| M13 Device and cost | One healthy seated participant | Healthy participants | – | standard |

## Where the claims outrun the evidence

- "while mitigating the effects of myopotential artifacts" (Abstract): the 48% and 76% model is unaugmented (Table 2 equals Table 4, first row).
- "a scaling law between performance and data" (Section 6): one participant, one test set, no seeds (Fig. 3; Section 3.3).
- The 48% top-1 is called without precedent for EEG (Section 5), but it sets speaking against listening, with 85% of test word types seen in training (Table 1).
- At 2.9 h, Section 6 gives 10.5% (190 segments) and 1.40% (1842), Table 5 gives 23.9% and 3.64%, and Table 5's hours (1.01, 2.20) and citation labels do not match Table 1.
- The MCD of 4.68 dB is called "comparable" to invasive decoding, though the authors say "a direct comparison is not feasible" (Section 4.3).

## What the field needs next

- M03: scaling curves over participants and seeds, with test-word overlap held fixed.
- M12: reference-only decoding with jaw, tongue and neck EMG on several participants; headline results from the augmented model.

## Questions for the authors

- How were the training subsets drawn, and which 2.9-h values are correct?
- What top-1 do the augmented models reach?
- How is EMG fed to the 128-channel encoder (Appendix D)?

## Appendix: literature search

- Setting: speech or language decoders from non-invasive brain recordings (EEG, MEG, fMRI, fNIRS), any task, because the paper benchmarks itself against listening decoders; M12 uses the subset recorded during articulation. Target first public 2024-07; prior before 2024-01, [concurrent] 2024-01 to 2025-01, [later] after 2025-01. Versions merged by real title. Same group: no earlier paper in the searched collection; [concurrent] [[9]](#ref-9); [later] [[6]](#ref-6) and an Interspeech 2025 paper. Target reference list: [[4]](#ref-4) is the comparison; [[3]](#ref-3) is not cited.
- M03 noninvasive-language-decoder-training-data-scale (new topic table). Inclusion rule: non-invasive speech or language decoders (production, perception, reading, attention to speech) whose text states the training amount; design: analysis of decoding against training amount. Slot-filled 1,526 unique studies (M03, field-wide); pattern match 131 unique studies (143 folders): 27 prior included, 54 prior excluded (non-speech decoders 30, reviews 11, no decoder 10, non-neural signals 2, animal 1), [concurrent] 11, [later] 38, target 1; 0 unclassified. Prior (classified design counts, n = 27): amount stated without analysis 20, training-amount analysis 7. Usual design: amount stated only, 20 of 27. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) [later], target.
- M03 neural-signal-training-augmentation (published topic table, appended). Inclusion rule: decoders that perturb or remix real training recordings, including injected artifact or reference signals. Slot-filled 1,526 unique studies; pattern match 45 unique studies (53 folders, intracranial included): 2 prior non-invasive decoders included, 2 prior excluded (no decoder), [concurrent] 6, [later] 42, target 1. Prior with artifact-signal mixing: 0 of 2. A search of all texts for augmentation near EMG, EOG or artifact terms matched 21 studies; none before the target mixes recorded artifact signals into training data. Usual design (published, pattern match): masking or channel dropout, 12 of 45. Known-item recall 1.0.
- M12 articulated-speech-noninvasive-muscle-artifact-control (new topic table). Inclusion rule: decoders of speech content or activity from scalp EEG or MEG recorded during overt, read-aloud or mouthed speech, where that condition is decoded; design: the muscle-contamination control. Slot-filled 6,960 unique studies (M12, field-wide); pattern match 407 unique studies (520 folders): 20 prior included, 147 prior excluded (no decoder of the articulated condition 70, imagined or inner speech only 29, reviews 25, perception decoded 13, intracranial 5, datasets 3, speaker identification 1, attempted without articulation 1), [concurrent] 52, [later] 187, target 1; 0 unclassified. Prior (classified design counts, n = 20): none stated 11, artifact removal only 5, window before articulation 3, EMG-only decoder as a modality comparison 1, reference-only contamination test 0. Usual design: none stated, 11 of 20. Read in full: [[8]](#ref-8), [[2]](#ref-2), [[6]](#ref-6) [later], target.

## References

Numbered by first citation. BibTeX in the same order and keys: [scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data.bib](scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data.bib).

1. <a id="ref-1"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). Target; arXiv v1. [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
2. <a id="ref-2"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). Prior (bioRxiv 10.1101/2023.09.11.557181, 2023-09); deciding prior for M12. [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)
3. <a id="ref-3"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; best comparable work for M03. Preprint bioRxiv 10.1101/2022.09.29.509744. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
4. <a id="ref-4"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
5. <a id="ref-5"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
6. <a id="ref-6"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). Later; same group; state of the art for M03 and M12. [later] [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)
7. <a id="ref-7"></a>Ballyk, B., Kwon, T., Özdogan, M., Parker Jones, O. “Physiological Noise Augmentation Improves Non-Invasive Brain-to-Speech.” *arXiv preprint*, 2026. arXiv:[2607.05165](https://arxiv.org/abs/2607.05165). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/physiological-noise-augmentation-improves-non-invasive-brain-to-speech) [wiki: arxiv-2607.05165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.05165/article.md)
8. <a id="ref-8"></a>Li, H., Wang, M., Gao, H., Zhao, S., Li, G., Wang, Y. “Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography.” *Proc. Interspeech 2023*, 2023, 1184-1188. doi:[10.21437/Interspeech.2023-805](https://doi.org/10.21437/Interspeech.2023-805). Prior; deciding prior for M12. [wiki: isca-li23l-eegemgssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23l-eegemgssi/article.md) [wiki: isca-li23l_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23l_interspeech/article.md)
9. <a id="ref-9"></a>Sato, M., Kabe, Y., Nobe, S., Yoshida, A., Inoue, M., Shimizu, M., et al. “Delineating neural contributions to electroencephalogram-based speech decoding.” *bioRxiv preprint*, 2024. doi:[10.1101/2024.05.09.591996](https://doi.org/10.1101/2024.05.09.591996). Concurrent; same group. [concurrent] [wiki: doi-10.1101-2024.05.09.591996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.05.09.591996/article.md)
