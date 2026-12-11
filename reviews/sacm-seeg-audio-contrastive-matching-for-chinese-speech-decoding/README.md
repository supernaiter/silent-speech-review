# SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding

Wang, Jia, Shen, Wang, Li, Shu, Hu, Wu. arXiv preprint, 2025 (v1, 26 May 2025); journal version IEEE Transactions on Biomedical Engineering, 2026. [arXiv:2505.19652](https://arxiv.org/abs/2505.19652) · [doi:10.1109/TBME.2026.3678858](https://doi.org/10.1109/TBME.2026.3678858)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading of cued words | Cued closed set |  | ● Standard (–) |
| M02 Teacher signal | Contrastive alignment to frozen HuBERT of the trial's audio | No neural-audio contrastive term |  | ● Standard (Design of a perception decoder (MEG/EEG) applied to production; the preprint has no label-trained control.) |
| M03 Train / calibrate | Per-subject training; 8:1:1 block split per session | Per-subject training |  | ● Standard (–) |
| M04 Use-time act | Overt reading, 48 Mandarin words, sEEG | Intracranial read or overt (6 of 12) | 6 of 8,995 | ● Standard (Matches Du-IN's overt word-reading design.) |
| M05 Sensing | Clinical sEEG, 38-86 channels; SMC shaft compared | Clinical sEEG or ECoG grids |  | ● Standard (SMC and full-array averages cover different subjects.) |
| M06 Decoding | 70-170 Hz envelope; dilated residual CNN | High-gamma features; CNN or RNN |  | ● Standard (–) |
| M07 Runtime aids | None | None |  | – Not applicable (–) |
| M08 Output | Retrieved audio clip among 48 test trials (top-5) | Word class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cued word labels; recorded audio | Cued class |  | ● Standard (–) |
| M12 Evaluation | Retrieval among the test block's own audio; top-5; six seeds, no spread | Label-scored held-out trials, six seeds |  | ✕ Not reported (No control with same-word audio from other blocks; no spread or top-1.) |
| M13 Hardware & limits | Offline; eight epilepsy patients; dataset on request | Offline, clinical implants |  | ● Standard (–) |

</details>

## Verdict

The headline, 16.76% top-5 among 48 read-aloud Mandarin words from sEEG within subjects, against a shuffled reference of 10.10% [[1]](#ref-1), shares no measure with earlier work on these new recordings; the nearest reference, Du-IN, reached 56.29% top-1 among 61 such words without pretraining and 62.70% with it [[2]](#ref-2), far above SACM's top-1 of at most 16.76%, though on another cohort<!--calc-->; today the best on Du-IN's recordings is 66.35% top-1 [[3]](#ref-3). The audio alignment (M02) is standard, a port of the contrastive matching of Défossez et al. [[4]](#ref-4) to sEEG production; the preprint lacks a label-trained control, which the journal version adds. The recording (M04) is standard: it matches the overt word-reading design of Du-IN [[2]](#ref-2). The main overreach is the decoding evidence itself: each test trial is matched against the 48 audio clips of its own block, its own recording among them, by a similarity that keeps within-trial timing, and the paper has no control that excludes per-trial timing as the basis of the word and initial results.

## Against the field, component by component

### M02 Training supervision: contrastive alignment to the participant's own audio

**Usual approach:** Of 5 earlier intracranial decoders found by searching contrastive and audio-model terms, none aligns neural and audio latents; one uses contrastive self-supervision on ECoG alone [[5]](#ref-5) (Appendix). Across signals, Défossez et al. aligned MEG and EEG latents with wav2vec 2.0 through a CLIP loss [[4]](#ref-4), the work the paper credits for its sEEG encoder (Sec. 4.2).

**State of the art:** The best result on the closest task, 2025, uses no audio alignment: 66.35% top-1 among 61 words on the Du-IN sEEG recordings [[3]](#ref-3) ([concurrent]).

The paper says "the impact of auxiliary modalities like audio on the decoding performance requires further investigation" (Sec. 1), then reports no decoder trained on the word labels alone on the same blocks (Sec. 5); the shuffled-audio reference only estimates chance. The journal abstract reports SEEG-only baselines across seven backbones. Verdict: standard, because the design exists in [[4]](#ref-4) on MEG and EEG.

### M04 Use-time action: overt reading of 48 Mandarin words, sEEG

**Usual approach:** Of 12 earlier Mandarin speech-production decoders, 6 record read or overt speech intracranially, 4 of them with sEEG (Appendix): articulatory classes within words [[6]](#ref-6), read sentences [[7]](#ref-7), tones of 407 read syllables [[8]](#ref-8) and 61 whole words [[2]](#ref-2); the ECoG pair includes [[9]](#ref-9).

**State of the art:** 66.35% top-1 among 61 words, sEEG, per-subject models, six seeds, 2025 [[3]](#ref-3) ([concurrent]); the prior best was 62.70%, 2024 [[2]](#ref-2).

The 48-word set balances initials, finals and tones (Sec. 3.1.2), and the authors checked acoustic contamination of the raw sEEG (Sec. 3.2.1); the paradigm matches the overt word-reading design of [[2]](#ref-2). Verdict: standard.

### M12 Evaluation: retrieval among the test block's own recordings

**Usual approach:** sEEG word decoders score held-out trials against fixed labels, e.g. with standard errors over six seeds [[2]](#ref-2); SACM averages six seeds without spread (Sec. 5.1).

**State of the art:** Label-scored, 66.35% top-1 among 61 words, 2025 [[3]](#ref-3) ([concurrent]).

The test batch is one block of 48 trials, and its negatives come from that batch (Sec. 4.2; Sec. 5.1), so the correct candidate is the trial's own audio, as in the same-trial retrieval of [[4]](#ref-4), where the audio is the stimulus. The cosine spans the flattened channel-by-time output and HuBERT frames kept at 200 Hz (code, util.py:117; wav_SEEG.py:150). Onset and duration vary by trial, and high-gamma power follows the speech rhythm (Sec. 5.2, Fig. 7); we infer that a trial's own timing can lift retrieval above chance without word identity<!--calc-->. This undoes the word-identity reading of the word and initial results (Table 4; Table 5; Sec. 5.3), not the presence of speech-related information. Verdict: not reported, for the missing control with same-word audio from other blocks.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of cued words | Cued closed set | – | standard |
| M02 Training-only supervision | Contrastive alignment to frozen HuBERT of the trial's audio | No neural-audio contrastive term | – | standard |
| M03 Training and adaptation | Per-subject training; 8:1:1 block split per session | Per-subject training | – | standard |
| M04 Use-time action | Overt reading, 48 Mandarin words, sEEG | Intracranial read or overt (6 of 12) (6) | 66.35% top-1, 61 words [[3]](#ref-3) | standard |
| M05 Sensors | Clinical sEEG, 38-86 channels; SMC shaft compared | Clinical sEEG or ECoG grids | – | standard |
| M06 Processing and decoding | 70-170 Hz envelope; dilated residual CNN | High-gamma features; CNN or RNN | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Retrieved audio clip among 48 test trials (top-5) | Word class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cued word labels; recorded audio | Cued class | – | standard |
| M12 Evaluation | Retrieval among the test block's own audio; top-5; six seeds, no spread | Label-scored held-out trials, six seeds | – | not reported |
| M13 Device and cost | Offline; eight epilepsy patients; dataset on request | Offline, clinical implants | – | standard |

## Where the claims outrun the evidence

- "A single sensorimotor cortex electrode achieved performance comparable to that of the full electrode array" (Abstract): the SMC average covers six subjects, the full-array average eight (Table 1). On the six matched subjects the full array gives 18.40% word top-5 against 16.80% for the SMC shaft, and 73.30% against 70.82% in detection (Tables 3, 4)<!--calc-->. Du-IN had found its best decoding with about 10 channels, 80% from one electrode [[2]](#ref-2).
- Sec. 2 of the preprint omits Du-IN [[2]](#ref-2), the closest earlier sEEG decoder of read-aloud Mandarin words (Appendix).
- The preprint reports only top-5 (Table 4; Table 5), although the code logs top-1 (train.py:247); no spread is given.
- The authors themselves note clinical electrode placement and no cross-subject analysis (Sec. 6).

## What the field needs next

- M12: score each test trial against audio of the same words from the training blocks, removing per-trial timing from the match.
- M02: report a label-trained decoder with the same encoder and split, and top-1.
- M05: compare the SMC shaft with the full array on the same subjects [[2]](#ref-2).

## Questions for the authors

- What is the top-1 word accuracy, and the standard deviation across the six seeds?
- Does retrieval stay above chance when the candidates are recordings of the same words from other blocks?

## Appendix: literature search

- Window: target first public 2025-05 (arXiv v1, 26 May 2025); prior = first public before 2024-11-26; [concurrent] = 2024-11-26 to 2025-11-26; later after.
- M02, contrastive-alignment-of-non-acoustic-and-audio-latents (topic table, appended). Inclusion rule: intracranial (ECoG, sEEG, depth or intracortical) speech decoders with any output that align the neural latent with a latent of the participant's recorded audio, or of a speech model run on it, through a contrastive loss; scalp-EEG, MEG and video decoders with the same design count as cross-signal precedents; contrastive self-supervision on neural data alone, related-work mentions, encoding analyses, reviews and theses are excluded; versions merged by title. Counts: topic table 31 unique studies slot-filled, 55 unique studies by keyword matches (main text); for this review a main-text keyword search over all studies matched 28 intracranial records, merged by title into 20 studies, every one decided: 5 prior intracranial decoders (brain-audio contrastive alignment 0; contrastive self-supervision on neural data only 1), 7 excluded as non-decoders or reviews, 7 not prior, and the target. Cross-signal priors: [[4]](#ref-4) (2022-08) and a 2021 video study; same group [concurrent]: [[10]](#ref-10). Read: [[4]](#ref-4), [[3]](#ref-3).
- M04, mandarin-speech-production-decoder-recording-type (topic audit, appended). Inclusion rule: decoders run on neural recordings (scalp EEG, MEG, ECoG, sEEG or intracortical) made while people produce Mandarin speech units overtly, silently or in imagery; perception, listening and silent-reading studies, reviews, handwriting decoders, analyses without a decoder and decoders run only on another group's public data are excluded; versions count once. Counts: 5,595 unique studies slot-filled; 183 unique studies by keyword matches (main text); every candidate decided. Prior population: 12 (confirmed): 11 in the collection plus [[8]](#ref-8), cited by [[3]](#ref-3); intracranial read or overt 6 (sEEG 4, ECoG 2), scalp EEG imagined 4, scalp EEG with EMG silent 1, scalp EEG overt 1, MEG 0. Read: [[2]](#ref-2), [[3]](#ref-3). Known-item recall: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, H., Jia, Z., Shen, Y., Wang, Z., Li, S., Shu, K., et al. “SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.19652](https://doi.org/10.48550/arXiv.2505.19652). arXiv:[2505.19652](https://arxiv.org/abs/2505.19652). Target. arXiv v1 26 May 2025; journal version: Wang, H., Jia, Z., Shen, Y., Wang, Z., Li, S., Tang, Z., Shu, K., Hu, F., Wu, D., IEEE Transactions on Biomedical Engineering, 2026, doi:10.1109/TBME.2026.3678858. [wiki: arxiv-2505.19652](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.19652/article.md)
2. <a id="ref-2"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Prior; not cited by the target. [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
3. <a id="ref-3"></a>Zheng, H., Wang, H., Jing, Y., Lin, P., Zhao, H., Chen, W., et al. “BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.20480](https://doi.org/10.48550/arXiv.2505.20480). arXiv:[2505.20480](https://arxiv.org/abs/2505.20480). Concurrent; arXiv v1 26 May 2025. [concurrent] [wiki: arxiv-2505.20480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.20480/article.md)
4. <a id="ref-4"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; arXiv August 2022; cited by the target as [36]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
5. <a id="ref-5"></a>Yuan, B. A., Makin, J. G. “Improving Speech Decoding from ECoG with Self-Supervised Pretraining.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2405.18639](https://doi.org/10.48550/arXiv.2405.18639). arXiv:[2405.18639](https://arxiv.org/abs/2405.18639). Prior. [wiki: arxiv-2405.18639](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.18639/article.md)
6. <a id="ref-6"></a>Wu, H., Cai, C., Ming, W., Chen, W., Zhu, Z., Feng, C., et al. “Investigation of contributions from cortical and subcortical brain structures for speech decoding.” *bioRxiv*, 2023. doi:[10.1101/2023.11.12.566678](https://doi.org/10.1101/2023.11.12.566678). Prior. [wiki: doi-10.1101-2023.11.12.566678](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.12.566678/article.md) [wiki: doi-10.3389-fnins.2024.1345308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2024.1345308/article.md)
7. <a id="ref-7"></a>Feng, C., Cao, L., Wu, D., Zhang, E., Wang, T., Jiang, X., et al. “Acoustic inspired brain-to-sentence decoder for logosyllabic language.” *Cyborg and Bionic Systems*, 2025, 6, 0257. doi:[10.34133/cbsystems.0257](https://doi.org/10.34133/cbsystems.0257). Prior; bioRxiv v1 2023-11-05, doi:10.1101/2023.11.05.562313. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language) [wiki: doi-10.1101-2023.11.05.562313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.05.562313/article.md) [wiki: doi-10.34133-cbsystems.0257](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0257/article.md) [wiki: pmc-12038182-logo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-logo/article.md) [wiki: pmc-12038182-seeg-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-seeg-mandarin/article.md)
8. <a id="ref-8"></a>Wu, D., Li, S., Feng, C., Cao, L., Zhang, Y., Yang, J., et al. “Towards Homogeneous Lexical Tone Decoding from Heterogeneous Intracranial Recordings.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2410.12866](https://doi.org/10.48550/arXiv.2410.12866). arXiv:[2410.12866](https://arxiv.org/abs/2410.12866). Prior; outside the collection; cited by BrainStratify.
9. <a id="ref-9"></a>Liu, Y., Zhao, Z., Xu, M., Yu, H., Zhu, Y., Zhang, J., et al. “Decoding and synthesizing tonal language speech from brain activity.” *Science Advances*, 2023, 9(23), eadh0478. doi:[10.1126/sciadv.adh0478](https://doi.org/10.1126/sciadv.adh0478). Prior; cited by the target as [10]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity) [wiki: doi-10.1126-sciadv.adh0478](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adh0478/article.md) [wiki: pmc-10256166-tonal-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonal-synth/article.md) [wiki: pmc-10256166-tonaldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonaldecode/article.md)
10. <a id="ref-10"></a>Jia, Z., Wang, H., Shen, Y., Hu, F., An, J., Shu, K., et al. “Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding.” *Journal of Neural Engineering*, 2025, 22(6), 066014. doi:[10.1088/1741-2552/ae1ea2](https://doi.org/10.1088/1741-2552/ae1ea2). arXiv:[2506.12817](https://arxiv.org/abs/2506.12817). Concurrent; same group; cited by the target as [44]. [concurrent] [wiki: arxiv-2506.12817](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.12817/article.md) [wiki: doi-10.1088-1741-2552-ae1ea2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae1ea2/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M02/contrastive-alignment-of-non-acoustic-and-audio-latents.csv`](../../components/M02/contrastive-alignment-of-non-acoustic-and-audio-latents.csv): M02 topic "contrastive-alignment-of-non-acoustic-and-audio-latents", every candidate paper with its decision (31 slot-filled, 55 pattern match, usual design in 1259, 3 read in full)
- [`components/M04/mandarin-speech-production-decoder-recording-type.csv`](../../components/M04/mandarin-speech-production-decoder-recording-type.csv): M04 topic "mandarin-speech-production-decoder-recording-type", every candidate paper with its decision (5595 slot-filled, 183 pattern match, usual design in 5, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing](../brain2text-decoding-model-reveals-the-neural-mechanisms-of-visual-semantic-processing/) (2025). Below the best earlier fMRI image captioner on METEOR, BLEU-4 and CIDEr, ahead on SPICE and CLIP score; its embedding-inversion route repeats a 2023 design, and its region gain rests on one run.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
