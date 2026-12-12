# Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding

Lindy Comstock, Vinícius Rezende Carvalho, Claudia Lainscsek, Aria Fallah, Terrence J. Sejnowski. Brain Sciences 14(9):895, 2024. [doi:10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895)

## Verdict

No earlier study shares the paper's measure: its strongest decoding result is a Bayes factor of 3.166 for a site-specific gain on alveolar categories in the 2021 cohort, one of six category tests<!--calc-->, with no absolute accuracy stated [[1]](#ref-1), while the group's own earlier analysis of the 2019 cohort reported 70-100% per consonant as the best of three conditions [[2]](#ref-2), and today a rerun on the released data finds no significant effect of TMS condition [[3]](#ref-3). Recording under TMS (M05) is standard: the group's 2021 preprint decoded heard consonants under the same two-pulse protocol [[2]](#ref-2), the only one of 22 earlier heard-speech decoders to do so (Appendix), and the new tests do not show that stimulation helps. Evaluation (M12) is behind: three earlier decoders read for this point state an absolute single-trial score, while this paper tests only differences of relative accuracy between stimulation sites, which undoes the title's claim that TMS facilitates decoding. The "causal link" of the Abstract rests on a regression whose predictor is a condition-level average of task accuracy, available for 8 of the 16 participants of 2021 (Fig. 2).

## Against the field, component by component

### M05 Measurement: TMS during the decoded recording

**Usual approach:** 21 of 22 earlier closed-set decoders of heard speech from scalp EEG or MEG record during plain listening (Appendix) [[4]](#ref-4), [[5]](#ref-5); the one exception is the group's 2021 preprint on the 2019 cohort of this paradigm [[2]](#ref-2). The paper keeps that two-pulse protocol (Sec. 2.4) and adds a 2021 cohort.

**State of the art:** a 2026 rerun on the released data of this paradigm finds no significant effect of TMS condition on decoding [[3]](#ref-3) [later].

One strength: 40 control trials are interleaved with 80 TMS trials in every run (Sec. 2.5), so relative accuracy subtracts run-matched trials. The evidence for a gain is thin. In category decoding, the 2021 alveolar test gives 3.166, the bilabial tests 0.444 to 0.495 and the 2019 alveolar CV test 0.307 (Table 3); in phoneme decoding, /t/ gives 3.629 and /p/ 0.187 (Table 4). The authors concede that no sham coil was available and the control condition was "objectively easier" (Sec. 4), that the coil may have drifted off target (Sec. 3.2.2), and that decoding results "were not as pronounced as those for the behavioral task". With the design in the group's 2021 preprint [[2]](#ref-2) and no gain beyond these Bayes factors, M05 is standard.

### M12 Evaluation: absolute score and the facilitation test

**Usual approach:** the three earlier heard-speech decoders read for this point state an absolute single-trial score: a one-against-all AUC of 0.729 for four vowel stimuli on held-out trials [[4]](#ref-4), a peak of 95.16% for two vowel categories [[5]](#ref-5), and 70-100% per consonant on this paradigm [[2]](#ref-2) (Appendix). This paper states no absolute decoding accuracy, number of classes or chance level in its text or Tables 3-5; Figs. 5 and 6 plot relative accuracy.

**State of the art:** the only later absolute score on this paradigm's data is a 2026 leakage-audited 21.474% for five heard vowels across listeners against 20% chance [[6]](#ref-6) [later]; another task, but decoding on these recordings can sit near chance.

Without an absolute score, a site difference in relative accuracy (Tables 3-4) does not show facilitation: both sides may lie at chance. Two of the 14 decoding Bayes factors reach 3<!--calc-->, the level the authors equate with p = 0.05 (Sec. 3.1.1), with no adjustment across tests. Three earlier comparable decoders meet the condition the paper misses, the group's own preprint among them; M12 is behind against the best comparable work, and the conclusion that TMS "exerts a task-relevant facilitatory effect" (Sec. 5) is not supported by these tests.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Heard CV and VC syllables in white noise, button-press identification | Passive or attentive listening | – | standard |
| M02 Training-only supervision | Presented phoneme or category labels | Stimulus labels | – | standard |
| M03 Training and adaptation | One model per participant and TMS condition | Per-participant models | – | standard |
| M04 Use-time action | Listening with paired TMS pulses or control trials, offline | Listening, offline | – | standard |
| M05 Sensors | Two TMS pulses over lip or tongue motor cortex before the syllable; 64-channel EEG | Listening only, no stimulation (21) | No significant TMS effect on the released data [[3]](#ref-3) [later] | standard |
| M06 Processing and decoding | DDA coefficients on 20 channel triples, SVD classifier | Linear signal features or templates | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Phoneme or category label | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Presented phoneme | Stimulus identity | – | standard |
| M12 Evaluation | Bayes factors on relative accuracy between sites; no absolute accuracy or chance level | Absolute single-trial score stated (3) | Five heard vowels across listeners: 21.474%, chance 20% [[6]](#ref-6) [later] | behind |
| M13 Device and cost | Laboratory TMS-EEG with neuronavigation | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- The regression (Table 5, F(1,135) = 11.51) models decoding accuracy "as a function of the average task accuracy across participants" (Sec. 3.3); task responses exist for 8 participants per year while decoding uses 16 in 2021 (Fig. 2). It relates condition means, not each listener's behaviour to that listener's decoding, so it does not carry the "causal link" of the Abstract.
- The 2021 dissociation is credited to more participants (Sec. 3.2.1), but the white-noise level was also raised in 2021 (Sec. 2.5); the two cohorts are not replicates of one protocol.
- The Discussion presents the EEG decoding result as a new contribution (Sec. 4) without the group's 2021 preprint, which claimed a TMS advantage on the 2019 cohort [[2]](#ref-2) and is the one earlier stimulation study in the Appendix.

## What the field needs next

- M05: an active control, sham coil or vertex stimulation, randomized within runs, so that TMS and no-TMS trials differ only in the targeted pulse.
- M12: held-out absolute accuracy per condition with a label-permutation null on the released datasets [[7]](#ref-7), and the behavioural predictor taken per participant.

## Questions for the authors

- How many classes does each category and phoneme classifier separate, and what is its chance level?
- What absolute decoding accuracies per condition underlie Figs. 5 and 6?
- Which task accuracy entered the regression for the 2021 participants without task responses?

## Appendix: literature search

One population serves both topics. Inclusion rule: closed-set decoders that identify heard speech (phonemes, syllables, vowels, consonants, words, sentences or segments, including match-mismatch of heard segments) from scalp EEG or MEG, first public before 2025-03-02; imagined, produced, read or typed speech, intracranial or animal recordings, reconstruction scored by correlation, text generation, attention decoding, neurophysiology without a decoder, datasets and reviews excluded; versions merged; works the target cites screened by the same rule. Prior = before 2024-03-02, [concurrent] 2024-03-02 to 2025-03-02. Candidates: 316 unique studies by keyword matches over the recorded method fields, joined with the heard-speech identification topic table and a title search, every candidate decided; 22 prior unique studies.

- M05 heard-speech-eeg-decoding-with-brain-stimulation. Inclusion rule as above. Slot filled for 7329 unique studies; keyword matches 316 unique. Usual design: no brain stimulation during the decoded recording, 21 of 22 prior (confirmed); stimulation in 1 of 22, the group's 2021 preprint [[2]](#ref-2). A main-text search for TMS, tDCS or tACS within 300 characters of decoding or classification over the whole collection returns 133 entries; no other entry first public before 2024-03-02 is a speech decoder recorded under stimulation. Read: [[2]](#ref-2), [[3]](#ref-3).
- M12 heard-speech-eeg-decoder-absolute-score-reported. Inclusion rule as above. Slot filled for 6960 unique studies; keyword matches 316 unique. Absolute single-trial score stated in 3 of 3 prior studies read at the passage that states it (the other 19 of 22 not labelled for this design). Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [transcranial-magnetic-stimulation-facilitates-neural-speech-decoding.bib](transcranial-magnetic-stimulation-facilitates-neural-speech-decoding.bib).

1. <a id="ref-1"></a>Comstock, L., Carvalho, V. R., Lainscsek, C., Fallah, A., Sejnowski, T. J. “Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding.” *Brain Sciences*, 2024, 14(9), 895. doi:[10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895). Target. [wiki: doi-10.3390-brainsci14090895](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14090895/article.md) [wiki: pmc-11430724-tmsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsdecode/article.md) [wiki: pmc-11430724-tmsfacil](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsfacil/article.md)
2. <a id="ref-2"></a>Comstock, L., Lainscsek, C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J. “Exploratory methods for high-performance EEG speech decoding.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876). Prior; same group, 2019 cohort of the same paradigm, decoded under TMS. [wiki: doi-10.1101-2021.11.16.468876](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.11.16.468876/article.md)
3. <a id="ref-3"></a>Madishetty, V. “CIPHER: Conformer-based Inference of Phonemes from High-density EEG Representations.” *arXiv preprint*, 2026. arXiv:[2604.02362](https://arxiv.org/abs/2604.02362). Later; ERP and DDA features on the released data of this paradigm. [later] [wiki: arxiv-2604.02362-cipher](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.02362-cipher/article.md) [wiki: arxiv-2604.02362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.02362/article.md)
4. <a id="ref-4"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7(6), e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). Prior; four heard vowel stimuli, single-trial FFR, held-out trials. [wiki: pmc-5474698-voweldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-voweldecode/article.md)
5. <a id="ref-5"></a>Mahmud, M. S., Yeasin, M., Bidelman, G. M. “Data-driven machine learning models for decoding speech categorization from evoked brain responses.” *bioRxiv preprint*, 2020. doi:[10.1101/2020.08.03.234997](https://doi.org/10.1101/2020.08.03.234997). Prior; heard vowel categories, unseen test data. [wiki: doi-10.1101-2020.08.03.234997-megcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2020.08.03.234997-megcat/article.md) [wiki: pmc-8738965-speechcatdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8738965-speechcatdecode/article.md) [wiki: pmc-pmc8738965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc8738965/article.md)
6. <a id="ref-6"></a>Li, X., Tao, Z. “Leakage-audited benchmarking reveals limited evidence for cross-subject auditory-evoked EEG vowel perception decoding.” *Journal of Neural Engineering*, 2026, 23(5), 056023. doi:[10.1088/1741-2552/aea4f7](https://doi.org/10.1088/1741-2552/aea4f7). Later; leave-one-subject-out benchmark of heard vowels. [later] [wiki: doi-10.1088-1741-2552-aea4f7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aea4f7/article.md)
7. <a id="ref-7"></a>Moreira, J. P. C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Lainscsek, C., et al. “An open-access EEG dataset for speech decoding: Exploring the role of articulation and coarticulation.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.11.15.516461](https://doi.org/10.1101/2022.11.15.516461). Prior; the group's open datasets from the paradigm. [wiki: biorxiv-2022.11.15.516461](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.11.15.516461/article.md) [wiki: pmc-12174370-eegdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-eegdataset/article.md) [wiki: pmc-12174370-opends](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-opends/article.md) [wiki: pmc-pmc12174370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc12174370/article.md)
