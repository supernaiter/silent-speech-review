# SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding

Wang, Jia, Shen, Wang, Li, Shu, Hu, Wu. IEEE Transactions on Biomedical Engineering, 2026 (early access); arXiv preprint May 2025 (v1 reviewed). [doi:10.1109/TBME.2026.3678858](https://doi.org/10.1109/TBME.2026.3678858) · [arXiv:2505.19652](https://arxiv.org/abs/2505.19652)

## Verdict

The headline, 16.76% top-5 among 48 read-aloud Mandarin words from sEEG within subjects, against a shuffled reference of 10.10% [[1]](#ref-1), was below the best earlier comparable result: Du-IN reached 56.29% top-1 among 61 read-aloud Mandarin words from sEEG without pretraining and 62.70% with it [[2]](#ref-2), and a top-1 rate cannot exceed the top-5 rate of the same decoder<!--calc-->; today the best on Du-IN's recordings is 66.35% top-1 [[3]](#ref-3). The audio alignment (M02) is standard, a port of the contrastive matching of Défossez et al. [[4]](#ref-4) to sEEG production, with no label-trained control showing that the audio helps. The recording (M04) is standard: it follows Du-IN's overt Mandarin word reading under sEEG [[2]](#ref-2). The main overreach is the decoding evidence itself: each test trial is matched against the 48 audio clips of its own block, its own recording among them, by a similarity that keeps within-trial timing, so above-chance retrieval does not establish that words were decoded.

## Against the field, component by component

### M02 Training supervision: contrastive alignment to the participant's own audio

**Usual approach:** None of the 5 earlier intracranial speech decoders whose main text names a contrastive objective with audio terms aligns neural and audio latents; one uses contrastive self-supervision on ECoG alone [[5]](#ref-5) (Appendix). Across signals, Défossez et al. aligned MEG and EEG latents with wav2vec 2.0 through a CLIP loss [[4]](#ref-4), the work the paper credits for its sEEG encoder (Sec. 4.2).

**State of the art:** The best result on the closest task, 2025, uses no audio alignment: 66.35% top-1 among 61 words on the Du-IN sEEG recordings [[3]](#ref-3) ([concurrent]).

The paper motivates audio by stating that "the impact of auxiliary modalities like audio on the decoding performance requires further investigation" (Sec. 1), then reports no decoder trained on the word labels alone on the same blocks (Sec. 5); the shuffled-audio reference estimates chance, not that control. Verdict: standard.

### M04 Use-time action: overt reading of 48 Mandarin words, sEEG

**Usual approach:** Of 11 earlier Mandarin speech-production decoders, 5 record overt speech intracranially, 3 of them with sEEG (Appendix): articulatory classes within words [[6]](#ref-6), read sentences [[7]](#ref-7) and 61 whole words [[2]](#ref-2); the ECoG pair includes [[8]](#ref-8).

**State of the art:** 66.35% top-1 among 61 words, sEEG, per-subject models, six seeds, 2025 [[3]](#ref-3) ([concurrent]); the prior best was 62.70%, 2024 [[2]](#ref-2).

The 48-word set balances initials, finals and tones (Sec. 3.1.2), and the authors checked acoustic contamination of the raw sEEG (Sec. 3.2.1); the paradigm is that of [[2]](#ref-2). Verdict: standard.

### M12 Evaluation: retrieval among the test block's own recordings

**Usual approach:** sEEG word decoders score held-out trials against fixed labels, over six seeds [[2]](#ref-2).

**State of the art:** Label-scored, 66.35% top-1 among 61 words, 2025 [[3]](#ref-3) ([concurrent]).

The test batch is one block of 48 trials, and its negatives come from that batch (Sec. 4.2; Sec. 5.1), so the correct candidate is the trial's own audio. The cosine is taken over the flattened channel-by-time output against HuBERT frames kept at 200 Hz (code, util.py:117; wav_SEEG.py:150). Onset and duration vary by trial, and high-gamma power follows the speech rhythm (Sec. 5.2, Fig. 7); we infer that a trial's own timing can lift retrieval above chance without word identity<!--calc-->. This undoes observation 1 of Sec. 5.3, that the neural data "contain discriminative information for fine-grained speech-related activities". Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of cued words | Cued closed set | – | standard |
| M02 Training-only supervision | Contrastive alignment to frozen HuBERT of the trial's audio | No neural-audio contrastive term (5 of 5) (5) | – | standard |
| M03 Training and adaptation | Per-subject training; 8:1:1 block split per session | Per-subject training | – | standard |
| M04 Use-time action | Overt reading, 48 Mandarin words, sEEG | Intracranial overt (5 of 11) (5) | 66.35% top-1, 61 words [[3]](#ref-3) | standard |
| M05 Sensors | Clinical sEEG, 38-86 channels; SMC shaft compared | Clinical sEEG or ECoG grids | – | standard |
| M06 Processing and decoding | 70-170 Hz envelope; dilated residual CNN | High-gamma features; CNN or RNN | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Retrieved audio clip among 48 test trials (top-5) | Word class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cued word labels; recorded audio | Cued class | – | standard |
| M12 Evaluation | Retrieval among the test block's own audio; top-5; no spread | Label-scored held-out trials, six seeds | – | not reported |
| M13 Device and cost | Offline; eight epilepsy patients; dataset on request | Offline, clinical implants | – | standard |

## Where the claims outrun the evidence

- "A single sensorimotor cortex electrode achieved performance comparable to that of the full electrode array" (Abstract): the SMC average covers six subjects, the full-array average eight (Table 1). On the six matched subjects the full array gives 18.40% word top-5 against 16.80% for the SMC shaft, and 73.30% against 70.82% in detection (Tables 3, 4)<!--calc-->. Du-IN had already found the best decoding with about 10 channels, 80% from one electrode [[2]](#ref-2).
- Sec. 2 omits Du-IN [[2]](#ref-2), the closest earlier sEEG decoder of read-aloud Mandarin words (Appendix).
- Only top-5 is reported (Table 4; Table 5), although the code logs top-1 (train.py:247); no spread is given.
- The pronunciation account of Subjects 2 and 7 (Sec. 5.3) rests on two confusion matrices; the authors themselves note clinical electrode placement and no cross-subject analysis (Sec. 6).

## What the field needs next

- M12: score each test trial against audio of the same words from the training blocks, removing per-trial timing from the match.
- M02: report a label-trained decoder with the same encoder and split, and top-1.
- M05: compare the SMC shaft with the full array on the same subjects, with a channel count matched to Du-IN's selection [[2]](#ref-2).

## Questions for the authors

- What is the top-1 word accuracy, and the standard deviation across the six seeds?
- Does retrieval stay above chance when the candidates are recordings of the same words from other blocks?
- How are HuBERT features aligned in time with the sEEG window, and is any time pooling applied?

## Appendix: literature search

- Window: target first public 2025-05 (arXiv v1, 26 May 2025); prior = first public before 2024-11-26; [concurrent] = 2024-11-26 to 2025-11-26; later after.
- M02, contrastive-alignment-of-non-acoustic-and-audio-latents (topic table, appended). Inclusion rule: intracranial (ECoG, sEEG, depth or intracortical) speech decoders with any output that align the neural latent with a latent of the participant's recorded audio, or of a speech model run on it, through a contrastive loss; scalp-EEG, MEG and video decoders with the same design count as cross-signal precedents; contrastive self-supervision on neural data alone, related-work mentions, encoding analyses, reviews and theses are excluded; versions merged by title. Counts: topic table 31 unique studies slot-filled, 55 unique studies by keyword matches (main text); for this review a main-text keyword search over all studies matched 28 intracranial records, merged by title into 20 studies, every one decided: 5 prior intracranial decoders (brain-audio contrastive alignment 0; contrastive self-supervision on neural data only 1), 7 excluded as non-decoders or reviews, 7 not prior, and the target. Cross-signal priors: [[4]](#ref-4) (2022-08) and a 2021 video study; same group [concurrent]: [[9]](#ref-9). Read: [[4]](#ref-4), [[3]](#ref-3).
- M04, mandarin-speech-production-decoder-recording-type (topic audit, appended). Inclusion rule: decoders run on neural recordings (scalp EEG, MEG, ECoG, sEEG or intracortical) made while people produce Mandarin speech units overtly, silently or in imagery; perception, listening and silent-reading studies, reviews, handwriting decoders, analyses without a decoder and decoders run only on another group's public data are excluded; versions count once. Counts: 5,595 unique studies slot-filled; 183 unique studies by keyword matches (main text); every candidate decided. Prior population: 11 (confirmed): intracranial overt 5 (sEEG 3, ECoG 2), scalp EEG imagined 4, scalp EEG with EMG silent 1, scalp EEG overt 1, MEG 0. Read: [[2]](#ref-2), [[3]](#ref-3). Known-item recall: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [sacm-seeg-audio-contrastive-matching-for-chinese-speech-decoding.bib](sacm-seeg-audio-contrastive-matching-for-chinese-speech-decoding.bib).

1. <a id="ref-1"></a>Wang, H., Jia, Z., Shen, Y., Wang, Z., Li, S., Shu, K., et al. “SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding.” *IEEE Transactions on Biomedical Engineering*, 2026, 1–11. doi:[10.1109/TBME.2026.3678858](https://doi.org/10.1109/TBME.2026.3678858). arXiv:[2505.19652](https://arxiv.org/abs/2505.19652). Target. arXiv v1 26 May 2025 (reviewed text); journal version early access 2026. [wiki: arxiv-2505.19652](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.19652/article.md)
2. <a id="ref-2"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Prior; not cited by the target. [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
3. <a id="ref-3"></a>Zheng, H., Wang, H., Jing, Y., Lin, P., Zhao, H., Chen, W., et al. “BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.20480](https://doi.org/10.48550/arXiv.2505.20480). arXiv:[2505.20480](https://arxiv.org/abs/2505.20480). Concurrent; arXiv v1 26 May 2025. [concurrent] [wiki: arxiv-2505.20480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.20480/article.md)
4. <a id="ref-4"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; arXiv August 2022; cited by the target as [36]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
5. <a id="ref-5"></a>Yuan, B. A., Makin, J. G. “Improving Speech Decoding from ECoG with Self-Supervised Pretraining.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2405.18639](https://doi.org/10.48550/arXiv.2405.18639). arXiv:[2405.18639](https://arxiv.org/abs/2405.18639). Prior. [wiki: arxiv-2405.18639](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.18639/article.md)
6. <a id="ref-6"></a>Wu, H., Cai, C., Ming, W., Chen, W., Zhu, Z., Feng, C., et al. “Investigation of contributions from cortical and subcortical brain structures for speech decoding.” *bioRxiv*, 2023. doi:[10.1101/2023.11.12.566678](https://doi.org/10.1101/2023.11.12.566678). Prior. [wiki: doi-10.1101-2023.11.12.566678](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.12.566678/article.md) [wiki: doi-10.3389-fnins.2024.1345308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2024.1345308/article.md)
7. <a id="ref-7"></a>Feng, C., Cao, L., Wu, D., Zhang, E., Wang, T., Jiang, X., et al. “Acoustic inspired brain-to-sentence decoder for logosyllabic language.” *Cyborg and Bionic Systems*, 2025, 6, 0257. doi:[10.34133/cbsystems.0257](https://doi.org/10.34133/cbsystems.0257). Prior; bioRxiv v1 2023-11-05, doi:10.1101/2023.11.05.562313. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language) [wiki: doi-10.1101-2023.11.05.562313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.05.562313/article.md) [wiki: doi-10.34133-cbsystems.0257](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0257/article.md) [wiki: pmc-12038182-logo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-logo/article.md) [wiki: pmc-12038182-seeg-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-seeg-mandarin/article.md)
8. <a id="ref-8"></a>Liu, Y., Zhao, Z., Xu, M., Yu, H., Zhu, Y., Zhang, J., et al. “Decoding and synthesizing tonal language speech from brain activity.” *Science Advances*, 2023, 9(23), eadh0478. doi:[10.1126/sciadv.adh0478](https://doi.org/10.1126/sciadv.adh0478). Prior; cited by the target as [10]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity) [wiki: doi-10.1126-sciadv.adh0478](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adh0478/article.md) [wiki: pmc-10256166-tonal-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonal-synth/article.md) [wiki: pmc-10256166-tonaldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonaldecode/article.md)
9. <a id="ref-9"></a>Jia, Z., Wang, H., Shen, Y., Hu, F., An, J., Shu, K., et al. “Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding.” *Journal of Neural Engineering*, 2025, 22(6), 066014. doi:[10.1088/1741-2552/ae1ea2](https://doi.org/10.1088/1741-2552/ae1ea2). arXiv:[2506.12817](https://arxiv.org/abs/2506.12817). Concurrent; same group; cited by the target as [44]. [concurrent] [wiki: arxiv-2506.12817](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.12817/article.md) [wiki: doi-10.1088-1741-2552-ae1ea2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae1ea2/article.md)
