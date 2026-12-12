# A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient

Wu, J., Zhang, Y., Xie, L., Yan, Y., Zhang, X., Liu, S., An, X., Yin, E., Ming, D. · Frontiers in Neurorobotics 16:971446 · 2022 · [doi:10.3389/fnbot.2022.971446](https://doi.org/10.3389/fnbot.2022.971446)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 28 subjects x 10 sessions, 28,078 samples | Cued repetitions per word |  | ● Standard (28 pooled subjects, large for closed-set sEMG.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No audio or text target.) |
| M03 Train / calibrate | Pooled training; fine-tuning on 1-8 sessions of 4 new subjects | Held-out-speaker test, sometimes with adaptation |  | ● Standard (Speaker-adaptive training since 2008 [@wand2008speakeradaptive]; accuracies only in Fig. 6.) |
| M04 Use-time act | 100 Mandarin phrases uttered in a low voice, plus a rest class | Silent or voiced articulation |  | ● Standard (Low voice (voiced), though titled silent.) |
| M05 Sensing | 6 bipolar channels, face and neck | Several facial and neck channels |  | ● Standard (Fixed muscle set.) |
| M06 Decoding | MFSC per channel, one inception branch per channel, CNN | Hand-crafted features and a classical classifier | 26 of 39 | ● Standard (PICNN, log MFSC and the 100-class corpus already in 2021 (88.44%) [@wu2021picnn].) |
| M07 Runtime aids | None (closed 101-class decision) | Lexicon or LM |  | – Not applicable (Isolated phrases.) |
| M08 Output | Class label | Word or phrase label |  | ● Standard (–) |
| M09 Confirmation | No confirmation step | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | No correction step | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels; misspoken trials deleted | Cue labels |  | ● Standard (–) |
| M12 Evaluation | One shuffled 80/20 split of pooled samples | Test trials from the training recordings | 16 of 39 | ● Standard (Called cross-subject; every subject is in training; no spread.) |
| M13 Hardware & limits | Offline; wet bipolar electrodes | Offline evaluation |  | ● Standard (No online test.) |

</details>

## Verdict

At publication the paper's 90.76% on 101 classes (low-voiced Mandarin phrases plus a rest class, 28 subjects pooled, one shuffled 80/20 split) [[1]](#ref-1) was a new best on its own task, 2.32 points above the 88.44% the same group reported in 2021 for PICNN with MFSC on a 100-class daily-demand corpus [[2]](#ref-2) (subject count and split unstated)<!--calc-->; later figures such as 95.2% on 96 words [[3]](#ref-3) use per-subject models. The decoder (M06) is standard: PICNN, log MFSC on sEMG and the 100-class corpus were all in that 2021 paper [[2]](#ref-2). MFSC beats MFCC by 6.4 to 8.4 points in every network, PICNN beats Inception by 0.96 points on one split<!--calc-->. The authors state the pooled shuffle (Sec. 4.3, Sec. 5.2) but call it cross-subject, though every test subject is in training; fine-tuning on four new subjects (M03), standard since 2008 [[4]](#ref-4), is shown only in Fig. 6. Nor is it silent speech: subjects speak in a low voice (Sec. 2.2).

## Against the field, component by component

### M06 Decoder: per-channel inception branches on MFSC

**Usual approach:** hand-crafted features with a classical or shallow classifier, in 26 of 39 earlier closed-set surface-EMG classifiers (Appendix), e.g. LDA [[5]](#ref-5) or a feature SVM [[6]](#ref-6); 5 of 39 use deep networks, two of them with one branch per channel [[7]](#ref-7), [[2]](#ref-2). The paper uses one inception branch per channel on MFSC (Sec. 3.1).

**State of the art:** the matched prior is the same group's 88.44% on its 100-class corpus [[2]](#ref-2) (2021). Others differ in condition: 92.64% on 110 silent ASL-list words, one LDA model, tenfold cross-validation [[5]](#ref-5) (2021), and 95.2% on 96 words, per-subject, EMG and IMU [[3]](#ref-3) (2024, [later]).

The authors' 2021 paper already proposed PICNN with log MFSC on facial sEMG [[2]](#ref-2), and Wang et al. encoded each channel's spectrogram separately [[7]](#ref-7). Earlier mel features on sEMG were root-compressed mel cepstra [[8]](#ref-8) and MFCCs with 15 filter banks [[9]](#ref-9); MFSC uses log compression and no DCT (Sec. 4.1). In Table 2, MFSC instead of MFCC lifts the CNN from 80.93% to 87.34%, Inception from 81.36% to 89.80% and PICNN from 82.67% to 90.76%, while PICNN adds 0.96 points over Inception on MFSC. Even that comparison is confounded: MFCC keeps 12 coefficients plus two derivatives, MFSC all 36 filters (Sec. 4.1), so resolution and the DCT change together. Verdict standard: architecture, feature and corpus design existed [[2]](#ref-2).

### M12 Evaluation: a pooled shuffle reported as cross-subject

**Usual approach:** test trials drawn from the training recordings, in 16 of 39 earlier closed-set classifiers (Appendix), e.g. tenfold cross-validation [[5]](#ref-5) or a random split of pooled subjects [[7]](#ref-7); one held out a session (Appendix). The paper follows it.

**State of the art:** per-subject models with cross-validation, reported per subject and as 97.2 ± 1.3% on 30 words [[10]](#ref-10) (2026, [later]).

The protocol undoes two named conclusions. The authors state that they shuffled the pooled data before the 80/20 split (Sec. 4.3, Sec. 5.2), yet say it tests "the cross-subject recognition ability of our model" (Sec. 4.3); every test subject, and almost certainly every session, also contributes training samples, so the 90.76% is a subject-dependent figure from one model pooled over seen subjects<!--calc-->. The claim that PICNN is "more effective than previous and commonly used CNN architectures" (Sec. 6.2) rests on a 0.96-point lead, about 54 of roughly 5,600 test samples, from one split with no spread (Table 2)<!--calc-->; the 1.19-point lead of 2021 [[2]](#ref-2) points the same way but is not a repeated run on the same data. Verdict standard: usual protocol, wrong wording.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 28 subjects x 10 sessions, 28,078 samples | Cued repetitions per word | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Pooled training; fine-tuning on 1-8 sessions of 4 new subjects | Held-out-speaker test, sometimes with adaptation | – | standard |
| M04 Use-time action | 100 Mandarin phrases uttered in a low voice, plus a rest class | Silent or voiced articulation | – | standard |
| M05 Sensors | 6 bipolar channels, face and neck | Several facial and neck channels | – | standard |
| M06 Processing and decoding | MFSC per channel, one inception branch per channel, CNN | Hand-crafted features and a classical classifier (26) | – | standard |
| M07 Lexicon and LM | None (closed 101-class decision) | Lexicon or LM | – | not applicable |
| M08 Output | Class label | Word or phrase label | – | standard |
| M09 Confirmation | No confirmation step | Mostly absent | – | not applicable |
| M10 Correction | No correction step | Mostly absent | – | not applicable |
| M11 Reference construction | Cue labels; misspoken trials deleted | Cue labels | – | standard |
| M12 Evaluation | One shuffled 80/20 split of pooled samples | Test trials from the training recordings (16) | – | standard |
| M13 Device and cost | Offline; wet bipolar electrodes | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- The title claims silent speech, but subjects "utter the Chinese phrases in a low voice" (Sec. 2.2): voiced rather than silent articulation, unlike the 110-word result [[5]](#ref-5)<!--calc-->.
- MFSC "is used for sEMG signal feature extraction for the first time" (Sec. 4.1) and PICNN is "newly proposed" (Sec. 3.1), yet both appear in the authors' 2021 paper [[2]](#ref-2), cited only for feature combinations (Sec. 4.1; Appendix).
- "Steady performance" for new users (Abstract) rests on four subjects shown only in Fig. 6 (Sec. 5.3); the authors themselves note that results differed across subjects (Sec. 6.3).
- "Outperforms state-of-the-art" (Abstract) compares only the authors' own baseline implementations (Sec. 4.2).
- The authors themselves blame "the curse of dimensionality for spectral features" for the weak classical results (Sec. 6.1); no classical baseline received a reduced spectral input (Sec. 4.2).

## What the field needs next

- M12: the 101-class task with held-out subjects and sessions, with spread over repeated splits.
- M06: MFCC with 36 coefficients against MFSC, over repeated splits.
- M04: the same corpus also mouthed, as recorded in 2009 [[8]](#ref-8).
- M03: zero-shot and fine-tuned accuracy for new subjects, against training from scratch.

## Questions for the authors

- What do the four new subjects reach before and after each fine-tuning step (Fig. 6)?
- Which data scored the window-length experiments (Sec. 4.1), and how much of the 80% was validation?
- Is the PICNN-MFCC cell "f82.67" (Table 2) meant as 82.67%?

## Appendix: literature search

**Population (one setting for M06 and M12).** Surface-EMG closed-set classifiers of isolated words, phrases, syllables, vowels or commands (silent or voiced), first public before 2022-03 (target first public 2022-09-02; [concurrent] 2022-03 to 2023-03); continuous recognizers, EMG-to-speech synthesis, non-EMG sensors, non-decoders and reviews excluded; versions merged by title; same-group papers count separately. Members, 39 unique studies, each labelled per member: the 23 members of the earlier population of the topic table emg-command-classifier-family (cutoff 2020-01); the seven table members first public from 2020-01 to 2021-08, among them [[7]](#ref-7) and [[5]](#ref-5); and nine closed-set classifiers the target cites that have no source text in the collection, eight labelled from the target's own description (Zhou et al. 2009; Kubo et al. 2013; Lyu et al. 2014; Srisuwan et al. 2018; Khan and Jahan 2018; Jong and Phukpattaranont 2019; Rameau 2020; Zhang et al. 2020) and [[2]](#ref-2) from its own abstract. Excluded from the target's references: continuous recognizers (Jou et al. 2006; Wand et al. 2014; Meltzner et al. 2017 and 2018), Meltzner et al. 2011 (task not resolved from the target), and magnetic, articulograph, ultrasound and optical systems.

- M06, topic emg-command-classifier-family. Inclusion rule: the population above; design compared is the classifier family and whether channels get separate branches. Keyword matches, main text: 95 unique studies (pattern match; not used for any count); slot-filled: 7345 unique studies. Features with a classical or shallow classifier 26 of 39; learned deep network 5 of 39, one branch per channel in 2 of the 5 ([[7]](#ref-7), [[2]](#ref-2)); not resolved 8. Mel filter-bank sEMG features found by a keyword search of all paper texts with an EMG term: [[8]](#ref-8), [[9]](#ref-9). Read: [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[7]](#ref-7), abstract of [[2]](#ref-2); later results named: [[3]](#ref-3).
- M12, topic emg-command-evaluation-reporting. Inclusion rule: the population above; design compared is test separation. Keyword matches, main text: 95 unique studies (pattern match; not used for any count); slot-filled: 6960 unique studies. Test trials from the training recordings 16 of 39; held-out recording session 1 of 39; not resolved 22. Read: [[5]](#ref-5); state of the art: [[10]](#ref-10).
- M03, topic emg-cross-speaker-training-and-calibration. Inclusion rule: surface-EMG speech decoders that train on several speakers and test on a speaker held out of that pool, with or without target-speaker calibration. Keyword matches: 64 unique studies (pattern match); slot-filled: 1526 unique studies. Read: [[4]](#ref-4). Known-item recall for three seeds: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, J., Zhang, Y., Xie, L., Yan, Y., Zhang, X., Liu, S., et al. “A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient.” *Frontiers in Neurorobotics*, 2022, 16, 971446. doi:[10.3389/fnbot.2022.971446](https://doi.org/10.3389/fnbot.2022.971446). Target. [wiki: doi-10.3389-fnbot.2022.971446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnbot.2022.971446/article.md) [wiki: pmc-9478652-picnn-semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9478652-picnn-semg/article.md)
2. <a id="ref-2"></a>Wu, J., Zhao, T., Zhang, Y., Xie, L., Yan, Y., Yin, E. “Parallel-Inception CNN Approach for Facial sEMG based Silent Speech Recognition.” *2021 43rd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2021, 554-557. doi:[10.1109/EMBC46164.2021.9630373](https://doi.org/10.1109/EMBC46164.2021.9630373). Prior; same group: PICNN, log MFSC, 100-class corpus, 88.44%.
3. <a id="ref-3"></a>Shafiq, U., Waris, A., Iqbal, J., Gilani, S. O. “A Fusion of EMG and IMU for an Augmentative Speech Detection and Recognition System.” *IEEE Access*, 2024, 12, 14027-14039. doi:[10.1109/ACCESS.2024.3356597](https://doi.org/10.1109/ACCESS.2024.3356597). Later; 96 words, per-subject classifiers, EMG and IMU. [later] [wiki: doi-10.1109-access.2024.3356597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2024.3356597/article.md)
4. <a id="ref-4"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2008*, 2008, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). Prior; speaker-adaptive training on all but the test speaker. [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
5. <a id="ref-5"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). Prior; best earlier large closed set (110 silent words). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
6. <a id="ref-6"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; 65 mouthed words. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
7. <a id="ref-7"></a>Wang, Y., Zhang, M., Wu, R., Gao, H., Yang, M., Luo, Z., et al. “Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities.” *Brain Sciences*, 2020, 10(7), 442. doi:[10.3390/brainsci10070442](https://doi.org/10.3390/brainsci10070442). Prior; per-channel encoding, pooled random split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities) [wiki: doi-10.3390-brainsci10070442](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci10070442/article.md) [wiki: pmc-7407985-spectrogram-emg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7407985-spectrogram-emg/article.md)
8. <a id="ref-8"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Prior; Mel-scale filter bank on sEMG. [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md) [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md)
9. <a id="ref-9"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). Prior; sEMG MFCC with 15 filterbanks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
10. <a id="ref-10"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). Later; per-user models, 30 words. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md)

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
- [`components/M03/emg-cross-speaker-training-and-calibration.csv`](../../components/M03/emg-cross-speaker-training-and-calibration.csv): M03 topic "emg-cross-speaker-training-and-calibration", every candidate paper with its decision (1526 slot-filled, 64 pattern match, usual design in 40, 3 read in full)
- [`components/M06/emg-command-classifier-family.csv`](../../components/M06/emg-command-classifier-family.csv): M06 topic "emg-command-classifier-family", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/emg-command-evaluation-reporting.csv`](../../components/M12/emg-command-evaluation-reporting.csv): M12 topic "emg-command-evaluation-reporting", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Surface EMG

- [Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language](../sequence-to-sequence-voice-reconstruction-for-silent-speech-in-a-tonal-language/) (2022). Duration-regulated seq2seq with toneme loss voices silent Mandarin EMG; gains rest on the auxiliary loss, not the architecture, and prompt grouping in the utterance split is unreported.
- [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/) (2023). Ensemble-to-student distillation is standard: same-modality distillation predates it; 85.9% is one unseeded split of unstated unit, and 7x smaller is against six models.
- [Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network](../multiclass-classification-of-imagined-speech-eeg-using-noise-assisted-multivariate-empirical-mode-de/) (2023). No matched comparison: 73.09% on five imagined vowels plus rest has no rival on its data; its multivariate EMD and multi-scale CNN came earlier, and no control isolates either gain.
- [An Improved Model for Voicing Silent Speech](../an-improved-model-for-voicing-silent-speech/) (2021). Conv-plus-Transformer EMG encoder is reused by the 2026 state of the art; the phoneme loss follows 2018 ultrasound work. No spread; ablations explain 16.3 of 25.8 points.
- [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/) (2024). Standard throughout: the LLM merge of ten seeded EMG decoders follows acoustic N-best LLM correction; crossCon and LibriSpeech gains are validation-only. Headline 12.2% is a selected ensemble.
- [Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion](../diff-ets-learning-a-diffusion-probabilistic-model-for-electromyography-to-speech-conversion/) (2024). Below the best on intelligibility (32.1% vs 25.74% WER, silent EMG benchmark), but the first EMG synthesizer to raise rated naturalness with diffusion (MOS 3.70 vs 3.19), at an intelligibility cost.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
