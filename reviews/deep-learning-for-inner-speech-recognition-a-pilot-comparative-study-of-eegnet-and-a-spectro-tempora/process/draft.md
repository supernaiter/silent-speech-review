# Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data

Ahmad H. Milyani, Eyad Talal Attar. Frontiers in Human Neuroscience 19:1668935, 2025 (published 21 October 2025). DOI: [10.3389/fnhum.2025.1668935](https://doi.org/10.3389/fnhum.2025.1668935)

## Verdict

Read as stated, 82.4% leave-one-subject-out accuracy on eight inner-speech words [[1]](#ref-1) would be almost four times the best earlier EEG result on the same recordings, 22.19% for eight words within each participant [[2]](#ref-2), and no later study reports a matched eight-word figure; but the classifier has ten output labels and keeps 680 to 940 epochs per participant against 320 word trials, so the headline is not an eight-word score and there is no shared measure<!--calc-->. The one changed component, a transformer over wavelet tokens, is standard: an imagined-speech EEG transformer appeared in 2021 [[3]](#ref-3), and the target cites it. Evaluation is behind the three earlier studies on these recordings, which score word classes only [[4]](#ref-4), [[5]](#ref-5); the paper scores ten labels and states no chance level. The recordings carry ten event codes, fixation, rest and the eight words [[2]](#ref-2), and our reading of the epoch counts is that fixation and rest epochs, two thirds of the data, carry much of the accuracy<!--calc-->. The transformer's lead over EEGNet (82 against 36 to 42 percent) and its ablation drops (13.4 and 21.4 points) are measured on that ten-label problem, so they show no advantage on inner-speech words.

## Against the field, component by component

### M06 Decoder: transformer over wavelet tokens

**Usual approach:** On these recordings all three earlier decoders use hand-crafted EEG features with a shallow classifier; one also trains EEGNet [[4]](#ref-4) and one adds attention-based fusion [[5]](#ref-5) (Appendix). The paper feeds 645 wavelet tokens to four self-attention blocks.

**State of the art:** The best matched result remains 22.19% for eight words within each participant, chance 12.5% (2022) [[2]](#ref-2); the best [concurrent] subject-independent figure is 52.19% for the four social words with all participants pooled (2025) [[6]](#ref-6). The paper's 82.4% is on neither task.

The design is not new for inner speech: the 2021 EEG-Transformer classified 12 imagined words plus rest at 35.07% over 13 classes [[3]](#ref-3), and the target cites it (Introduction), so the Conclusion's "first demonstration" does not hold. On the same recordings EEGNet did not exceed the baseline for any participant within-subject [[4]](#ref-4); here it reaches 36% across participants (Fig. 1), which fits an easier label set. The internal comparison is uncontrolled: 513-sample windows against 359, different epoch sets (3,227 against 3,104), and an EEGNet-lite (42%, Fig. 1) absent from Methods. Verdict: standard.

### M12 Evaluation: label set and chance

**Usual approach:** All three earlier studies on these recordings score word classes only, and two state chance, 12.5% for eight words [[2]](#ref-2), [[4]](#ref-4) (Appendix). The paper scores ten labels and states no chance level (Secs. 2-4).

**State of the art:** Within participants, 22.19% for eight words from EEG (2022) [[2]](#ref-2); for four words per category, the EEG random-forest baseline reaches 30.2% (social) and 19.5% (numeric) in 5-fold tests (2024) [[5]](#ref-5). No later eight-word figure exists on these recordings (Appendix).

The counts identify the label set. Four participants give 1,280 word trials, yet the paper keeps 3,227 epochs, 680 to 940 per participant (Fig. 5)<!--calc-->. Each trial has a fixation, a word and a rest event [[2]](#ref-2), so epoching all three gives at most 960 per participant, the ceiling the counts sit under<!--calc-->. With fixation and rest a third each, always predicting one scores about 33%, near EEGNet's 36%<!--calc-->. These events differ in gaze, and 73 input channels exceed the 64 scalp electrodes, so the eye electrodes are likely inputs [[2]](#ref-2)<!--calc-->. The claim that attention models "outperform standard CNNs" rests on this unnamed label set. Verdict: behind the best comparable work: all three earlier studies score words only, and the best was read.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent repetition of a visually presented word | Silent repetition of a cued word | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | Train on three participants, test on the fourth | Of 3 prior on these recordings: within-participant folds | – | standard |
| M04 Use-time action | Offline inner speech, 8 words, 4 participants | Offline inner speech, closed word set | – | standard |
| M05 Sensors | 73 recorded channels (64 scalp plus external) | 64-channel scalp EEG | – | not reported |
| M06 Processing and decoding | Morlet wavelet tokens into a 4-block transformer | Of 3 prior on these recordings: shallow classifier on EEG features (3) | 22.19% for 8 words, within participants [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | 10 labels; the task is described as 8 words | One of the presented words | – | not reported |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Event codes of the recordings | Event codes | – | standard |
| M12 Evaluation | 10-label accuracy, held-out participants, no chance level | Of 3 prior on these recordings: word classes only (3) | 22.19% for 8 words, within participants [[2]](#ref-2) | behind |
| M13 Device and cost | Offline; parameter and MAC counts; no code | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Eight words in the Abstract, ten labels in Sec. 2 and Fig. 2; the ten are not named.
- Dataset identity: the text names OpenNeuro ds003626 and ds003657 and the University of Alberta, the data statement ds006033. The recordings described (BioSemi files, 73 channels, sub-04 dropped) match the Luleå dataset ds004196 [[2]](#ref-2); ds006033 is a simultaneous recording of three participants with a 64-channel MR cap [[7]](#ref-7). The stated mean age, 27.8 years (Sec. 2), falls outside the dataset's 33 to 51.
- Table 2 gives p < 0.01 without a test or unit; with four folds an exact sign test cannot go below 0.125<!--calc-->.
- The −0.2 to 0.5 s window (Sec. 2) covers reading the word, not the 2 s inner-speech period; the authors concede that fixed windows may miss the imagined word (Discussion).
- Table 2 lists 10 Morlet bands; Sec. 2 and Table 1 give five.

## What the field needs next

- M12: re-run on the eight word codes only, held-out participants, stated 12.5% chance and a label-permutation baseline.
- M05: repeat with scalp channels only.
- M06: compare EEGNet and the transformer on identical windows and epochs, with repeated runs.
- M04: move the window into the 2 s task period after the reading response.

## Questions for the authors

- Which ten labels does the classifier output? Are fixation and rest among them?
- Which OpenNeuro accession, which four participants, and which 73 channels?
- What test gives p < 0.01 in Table 2, over which unit, and how many runs?
- What is EEGNet-lite (Fig. 1)?

## Appendix: literature search

Window: prior = first public before 2025-04; [concurrent] 2025-04 to 2026-04 (target first public 2025-10, version of record); [later] after 2026-04. Both topics use one population: word-level decoders evaluated on the Luleå eight-word social and numerical inner-speech recordings (separately recorded EEG and fMRI, OpenNeuro ds004196, and the simultaneous EEG-fMRI set, ds006033), any modality and class subset, versions merged; dataset descriptors without a decoding result, reviews and analyses without a decoder excluded. Candidates: 16 unique studies by keyword match on dataset names and the word categories, plus 30 records from a main-text search for the dataset names and descriptors; 52 records (29 unique titles) screened, each included or excluded, unclassified 0. Known-item recall 1.0 (3 of 3). Prior population: 3 unique studies, all read: Simistira Liwicki et al., bioRxiv 2022-05, published as the dataset descriptor in 2023 [[2]](#ref-2); Wilson et al. 2023 [[4]](#ref-4); Qin et al. 2024 [[5]](#ref-5). [Concurrent]: the target and Abdalla et al. 2025 [[6]](#ref-6). [Later]: one thesis with pairwise word classification (2026). The target's reference list cites none of the three prior studies; the decoders it cites use other recordings, among them the EEG-Transformer [[3]](#ref-3), read as the deciding prior for the transformer claim. Read in full or at the deciding passage besides the target: the four cited prior works, the [concurrent] decoder and the simultaneous dataset descriptor [[7]](#ref-7).

- M06, luleaa-inner-speech-word-set-decoder-family. Inclusion rule: the population above; design compared: EEG decoder family: hand-crafted features with a shallow classifier, convolutional network, or a network with an attention or transformer layer (fusion-only attention counts). Slot-filled: 7,345 unique studies; keyword match: 16 unique studies. Prior designs (of 3, labelled study by study): shallow classifier 3, EEGNet 1, attention layer 1 (fusion), transformer over EEG tokens 0.
- M12, luleaa-inner-speech-word-set-class-set-and-chance. Inclusion rule: the population above; design compared: class set scored and whether chance is stated. Slot-filled: 6,960 unique studies; keyword match: 16 unique studies. Prior designs (of 3, labelled study by study): word classes only 3 (eight words 2, four words per category 1, two categories 1; overlapping), chance stated 2, held-out participants 1, words plus non-word events 0. Behind rule: all three earlier studies score words only; best comparable work: Simistira Liwicki et al., read.

## References

Numbered by first citation. BibTeX in the same order and keys: [deep-learning-for-inner-speech-recognition-a-pilot-comparative-study-of-eegnet-and-a-spectro-tempora.bib](deep-learning-for-inner-speech-recognition-a-pilot-comparative-study-of-eegnet-and-a-spectro-tempora.bib).

1. <a id="ref-1"></a>Milyani, A. H., Attar, E. T. “Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data.” *Frontiers in Human Neuroscience*, 2025, 19, 1668935. doi:[10.3389/fnhum.2025.1668935](https://doi.org/10.3389/fnhum.2025.1668935). Target. Version of record, 21 October 2025. [wiki: doi-10.3389-fnhum.2025.1668935](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1668935/article.md) [wiki: fhn-41209398-eegnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/fhn-41209398-eegnet/article.md) [wiki: pmc-12589180-egx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12589180-egx/article.md) [wiki: pmc-12589180-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12589180-innersp/article.md)
2. <a id="ref-2"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Abid, N., Rakesh, S., et al. “Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition.” *Scientific Data*, 2023, 10, 378. doi:[10.1038/s41597-023-02286-w](https://doi.org/10.1038/s41597-023-02286-w). bioRxiv v1 (10.1101/2022.05.24.492109, May 2022), titled 'Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI', reports the decoding baselines; the 2023 journal version describes the dataset. [wiki: doi-10.1038-s41597-023-02286-w](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-023-02286-w/article.md) [wiki: pmc-10264396-bimodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10264396-bimodal/article.md) [wiki: pmc-10264396-bimodal-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10264396-bimodal-innerspeech/article.md) [wiki: biorxiv-2022.05.24.492109](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.05.24.492109/article.md)
3. <a id="ref-3"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). arXiv v1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
4. <a id="ref-4"></a>Wilson, H., Wellington, S., Simistira Liwicki, F., Gupta, V., Saini, R., De, K., et al. “Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models.” *arXiv preprint*, 2023. arXiv:[2306.10854](https://arxiv.org/abs/2306.10854). arXiv v1. [wiki: arxiv-2306.10854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10854/article.md)
5. <a id="ref-5"></a>Qin, J., Zong, L., Liu, F. “Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI.” *Applied Sciences*, 2024, 14(17), 7720. doi:[10.3390/app14177720](https://doi.org/10.3390/app14177720). Published 31 August 2024. [wiki: doi-10.3390-app14177720](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app14177720/article.md) [wiki: applsci-14177720-crossperc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/applsci-14177720-crossperc/article.md)
6. <a id="ref-6"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Version 3 (5 October 2026); first published 7 November 2025 (10.12688/openresafrica.16257.1). [concurrent] [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md)
7. <a id="ref-7"></a>Simistira Liwicki, F., Saini, R., Chakladar, D. D., Rakesh, S., Gupta, V., Liwicki, M., et al. “Simultaneous electroencephalography (EEG) and functional magnetic resonance imaging (fMRI) data during an inner speech task.” *Data in Brief*, 2025, 63, 112258. doi:[10.1016/j.dib.2025.112258](https://doi.org/10.1016/j.dib.2025.112258). Dataset descriptor for OpenNeuro ds006033. [concurrent] [wiki: doi-10.1016-j.dib.2025.112258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.dib.2025.112258/article.md) [wiki: pmc-12681749-eegfmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12681749-eegfmri/article.md) [wiki: pmc-12681749-eegfmriis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12681749-eegfmriis/article.md)
