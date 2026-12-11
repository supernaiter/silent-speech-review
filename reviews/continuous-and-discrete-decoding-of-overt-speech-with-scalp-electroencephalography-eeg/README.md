# Continuous and discrete decoding of overt speech with scalp electroencephalography (EEG)

Alexander Craik, Heather Dial, Jose Luis Contreras-Vidal. Journal of Neural Engineering 22(2), 026017, 2025; first public as a bioRxiv preprint, May 2024. [doi:10.1088/1741-2552/ad8d0a](https://doi.org/10.1088/1741-2552/ad8d0a) · [bioRxiv:10.1101/2024.05.23.595510](https://doi.org/10.1101/2024.05.23.595510)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read-aloud passages prompted on screen | Prompted overt speech |  | ● Standard (No auditory cues.) |
| M02 Teacher signal | Audio for phoneme onsets and MFCC targets | Parallel audio as target |  | ● Standard (Onsets come from the produced audio.) |
| M03 Train / calibrate | Per-participant models; leave-one-out pooling | Per-participant training |  | ● Standard (Pooled gains not separated from added data.) |
| M04 Use-time act | Three balanced passages read aloud | Read or repeated sentences or words |  | ● Standard (Same sentences recur in every block.) |
| M05 Sensing | 61 EEG sites plus 2 paralabial EMG (of a 63-channel system), 4 EOG | Laboratory scalp EEG |  | ● Standard (EMG channels recorded but not decoded.) |
| M06 Decoding | ICA-ICLabel, EEMD-ICA, EEMD-CCA vs uncleaned; compact CNN | One removal pipeline, 5 of 7 | 5 of 8,995 | ● Standard (Uncleaned data decode best.) |
| M07 Runtime aids | None | No language model |  | – Not applicable (Frame-level output.) |
| M08 Output | Phoneme classes and 25 MFCCs | Spectral acoustic features, 6 of 7 | 6 of 8,995 | ● Standard (MCD scale not comparable.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No online use.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Forced-aligned phoneme labels | Stimulus or alignment labels |  | ● Standard (Onsets known at test time.) |
| M12 Evaluation | Dummy-model chance; leave-one-out; no EMG-only control | No EMG-only decoder, 7 of 7 | 7 of 8,995 | ● Standard (EMG recorded, never decoded alone in the preprint.) |
| M13 Hardware & limits | Offline laboratory | Offline laboratory |  | ● Standard (Real-time use untested.) |

</details>

## Verdict

The continuous headline, a mel-cepstral distortion (MCD) of 25.91 against 28.37 for a mean predictor across nine people reading aloud (preprint Table 4) [[1]](#ref-1), shares no measure with earlier scalp-EEG work on spoken MFCCs, 5.737 [[2]](#ref-2) and as low as 0.433 [[3]](#ref-3) on 13 coefficients, since scaling differs; today [later] work reports 4.18 from overt-speech EEG alone on 30 unseen sentences and 3.81 with facial EMG added [[4]](#ref-4). Both changed components are standard: 6 of 7 earlier overt-speech EEG decoders of acoustic or articulatory output already regress spectral acoustic features, and 5 of 7 already removed muscle artifacts with one pipeline (Appendix). The paper's addition, three removal pipelines tested against uncleaned data, cuts against its own conclusion: uncleaned data decode best in the discrete tasks (Sec. 4.2.1), and in the continuous task the mildest cleaner beats uncleaned data by only 0.07 (Table 4)<!--calc-->. The preprint's claim that acoustic features "can be decoded from non-invasive EEG" (Sec. 4.2.6) rests on an 8.7% gain over chance<!--calc--> not separated from the two lip EMG channels it recorded.

## Against the field, component by component

### M08 Output: continuous MFCCs beside discrete phoneme classes

**Usual approach:** 6 of 7 earlier decoders of acoustic or articulatory output from overt-speech EEG regress spectral acoustic features: MFCCs in three [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), several acoustic features with a waveform in one [[6]](#ref-6), vocoder parameters [[7]](#ref-7) and a mel spectrogram [[8]](#ref-8); one predicts tongue images [[9]](#ref-9) (Appendix).

**State of the art:** [later] MFCC reconstruction from 128-channel overt-speech EEG alone reaches an MCD of 4.18 on 30 unseen sentences across 15 participants (2025) [[4]](#ref-4); the paper's 25.91 sits on another scale.

The paper compares itself only with intracranial decoding at 5.5 to 7.1 MCD [[10]](#ref-10) (Sec. 4.2.6), not with the scalp-EEG values of 0.433 [[3]](#ref-3) or 5.737 [[2]](#ref-2) from work in its reference list. Neither comparison holds: the formula of Sec. 3.9 averages over 25 coefficients with no decibel factor, and even the mean predictor spans 24.23 to 32.47 across participants (Table 4). Verdict: standard.

### M06 Processing: muscle-artifact removal before decoding

**Usual approach:** 5 of 7 earlier decoders apply one removal pipeline, ICA in four [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6) or blind source separation referenced to EMG [[8]](#ref-8), and 2 state none [[7]](#ref-7), [[9]](#ref-9); 0 of 7 compare pipelines on decoding (Appendix).

**State of the art:** [later] work keeps facial EMG as an input instead of removing it (2025) [[4]](#ref-4).

The comparison does not show that cleaning helps. In the architecture search every cleaned version scores below uncleaned data, 11.32% to 12.24% against 12.69% above chance (Table 1); the authors themselves suggest "that the still-present EMG contamination" helped (Sec. 4.1.1). The cleaners that removed up to 99% of upper-gamma power (Sec. 4.2.2) give the worst continuous scores, 26.85 and 26.73 against 25.91 (Table 4). Verdict: standard; the comparison yields no cleaner that improves decoding.

### M12 Evaluation: no control isolates the brain signal

**Usual approach:** 0 of 7 earlier decoders train a model on muscle channels alone (Appendix); an EMG-only classifier had already served as a bias check for imagined syllables [[11]](#ref-11).

**State of the art:** in [later] work, adding facial EMG as an input lowers MCD from 4.18 to 3.81 (2025) [[4]](#ref-4): muscle activity carries acoustic information in this task.

This undoes the conclusion of Sec. 4.2.6. In the preprint, the two paralabial EMG channels, relocated from EEG sites O1 and O2 (Sec. 3.1), get no decoder of their own, and whether they enter the all-channel input is not stated (Sec. 4.2.3). The centred 0.3 s window also lets each MFCC frame see 150 ms of EEG after the sound<!--calc-->. Dropping FP1 and FP2 raised the best all-phoneme accuracy from 15.9% to 18.5% (chance 2.8%) (Sec. 4.2.3), but no test sets the remaining channels against an EMG-only decoder. Verdict: standard, since the earlier studies lack the control too.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud passages prompted on screen | Prompted overt speech | – | standard |
| M02 Training-only supervision | Audio for phoneme onsets and MFCC targets | Parallel audio as target | – | standard |
| M03 Training and adaptation | Per-participant models; leave-one-out pooling | Per-participant training | – | standard |
| M04 Use-time action | Three balanced passages read aloud | Read or repeated sentences or words | – | standard |
| M05 Sensors | 61 EEG sites plus 2 paralabial EMG (of a 63-channel system), 4 EOG | Laboratory scalp EEG | – | standard |
| M06 Processing and decoding | ICA-ICLabel, EEMD-ICA, EEMD-CCA vs uncleaned; compact CNN | One removal pipeline, 5 of 7 (5) | – | standard |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | Phoneme classes and 25 MFCCs | Spectral acoustic features, 6 of 7 (6) | MCD 4.18 from EEG alone, 80 MFCCs, unseen sentences, other scale [[4]](#ref-4) | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Forced-aligned phoneme labels | Stimulus or alignment labels | – | standard |
| M12 Evaluation | Dummy-model chance; leave-one-out; no EMG-only control | No EMG-only decoder, 7 of 7 (7) | – | standard |
| M13 Device and cost | Offline laboratory | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- **"Tackling the issue of EMG interference" (preprint Sec. 5).** Uncleaned data outperformed every cleaned version in discrete decoding (Sec. 4.2.1), and the authors note the models may still use "channels that could be contaminated with EMG noise" (Sec. 5). The conclusion drops these caveats.
- **Cleaning helps MFCC decoding (Sec. 4.2.6).** The authors write that decoding MFCCs benefits "from some level of cleaning" on a lead of 0.07 MCD (25.91 against 25.98, Table 4)<!--calc-->, the mean of three runs with no spread.

## What the field needs next

- M12: EMG-only and audio-envelope decoders through the same pipeline and splits, with the EEG gain reported over both.
- M06: cleaning judged by the EMG-predictable variance left in the EEG.
- M08: MCD in decibels on a stated coefficient set and on held-out sentences, comparable with [[3]](#ref-3) and [[4]](#ref-4).

## Questions for the authors

1. Were the training, validation and test sets formed by block, by sentence or by random windows, given that the same 52 sentences recur in every block?
2. Were the two paralabial EMG channels part of the decoder input, and what do they score alone?
3. Was the architecture search scored on test or on validation data?
4. Does the MCD of Sec. 3.9 include the energy coefficient, and what is it in decibels on 13 coefficients?
5. Do the continuous results hold with an EEG window that ends at the acoustic frame?

## Appendix: literature search

Section, table and quotation locations of the target refer to its bioRxiv v1.

M08 overt-speech-eeg-continuous-acoustic-output. Inclusion rule: decoders that output a continuous acoustic or articulatory representation (MFCC, mel spectrogram, vocoder parameters, waveform or tongue images) from scalp EEG recorded while the participant speaks aloud, with the overt condition decoded; perception-only, imagined-only, mouthed or whispered-only decoders, intracranial, MEG and fMRI recordings, classifiers and text decoders whose acoustic features serve only as a training target, fusion decoders with no EEG-only result, datasets, reviews and neurophysiology without a decoder are excluded; versions count once; works the target cites and works cited by included studies are screened by the same rule. Prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11; [later] after 2024-11 (target bioRxiv v1 2024-05-23). One population for M06, M08 and M12.

- Counts: 3,268 slot-filled studies for the output slot; 56 unique studies (64 records) with keyword matches. Every record screened: 48 excluded, 1 target, 2 [concurrent], 6 [later], 7 included (4 unique prior studies after merging versions). Three prior studies by the same group without keyword matches are added, [[3]](#ref-3), [[5]](#ref-5) and [[6]](#ref-6), giving 7 unique prior studies.
- Designs among the 7 prior studies (confirmed, unique studies): MFCC 3, several acoustic features with waveform 1, vocoder parameters 1, mel spectrogram 1, ultrasound tongue images 1. Usual design: spectral acoustic features, 6 of 7.
- Read at the matching passage: [[2]](#ref-2) (Sec. 3, Table 11), [[3]](#ref-3) (arXiv 2002.12756v2, Secs. 1-4), [[5]](#ref-5) (arXiv 2004.04731v2, Secs. 2-4), [[6]](#ref-6) (Abstract, Sec. 3), [[7]](#ref-7) (Secs. 2.4, 5.3, Table 5), [[8]](#ref-8) (Pre-processing, Results), [[9]](#ref-9) (Secs. 2.1-3.2), [[4]](#ref-4) [later] (Sec. IV.A).
- Known-item recall of the keyword matches: 1.0 (4 of 4).

M12 overt-speech-eeg-muscle-contamination-control. Inclusion rule: the same population and rule as above.

- Counts: 6,960 slot-filled studies for the evaluation slot; the same 56 unique studies with keyword matches, plus 4 records from a search of the source texts for muscle contamination near decoding of overt speech (one imagined-syllable study, excluded); the same 7 unique prior studies.
- Designs among the 7 prior studies (confirmed, unique studies): artifact removal with one pipeline 5, none stated 2, comparison of removal pipelines on decoding 0, EMG-only decoder 0.
- Read at the matching passage: the seven studies above and [[11]](#ref-11) (Methods, Electromyography analysis; outside the population).
- Known-item recall: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Craik, A., Dial, H., Contreras-Vidal, J. L. “Continuous and discrete decoding of overt speech with scalp electroencephalography (EEG).” *Journal of Neural Engineering*, 2025, 22(2), 026017. doi:[10.1088/1741-2552/ad8d0a](https://doi.org/10.1088/1741-2552/ad8d0a). Target. First public as bioRxiv preprint 10.1101/2024.05.23.595510 (v1, 23 May 2024, titled without 'scalp'); journal version online 2025-03-14. Section, table and quotation locations in this review refer to bioRxiv v1. [wiki: doi-10.1088-1741-2552-ad8d0a](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad8d0a/article.md)
2. <a id="ref-2"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv*, 2019. doi:[10.48550/arXiv.1908.05743](https://doi.org/10.48550/arXiv.1908.05743). arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior. Listed in the target references as [81]. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
3. <a id="ref-3"></a>Krishna, G., Tran, C., Han, Y., Carnahan, M., Tewfik, A. H. “Speech Synthesis Using EEG.” *ICASSP 2020 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2020, 1235-1238. doi:[10.1109/ICASSP40776.2020.9053340](https://doi.org/10.1109/ICASSP40776.2020.9053340). arXiv:[2002.12756](https://arxiv.org/abs/2002.12756). Prior. Cited by the target as [11]; arXiv 2002.12756.
4. <a id="ref-4"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *arXiv*, 2025. doi:[10.48550/arXiv.2510.27247](https://doi.org/10.48550/arXiv.2510.27247). arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
5. <a id="ref-5"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Advancing Speech Synthesis using EEG.” *2021 10th International IEEE/EMBS Conference on Neural Engineering (NER)*, 2021, 199-204. doi:[10.1109/NER49283.2021.9441306](https://doi.org/10.1109/NER49283.2021.9441306). arXiv:[2004.04731](https://arxiv.org/abs/2004.04731). Prior. Listed in the target references as [80]; arXiv 2004.04731.
6. <a id="ref-6"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Predicting Different Acoustic Features from EEG and towards direct synthesis of Audio Waveform from EEG.” *arXiv*, 2020. doi:[10.48550/arXiv.2006.01262](https://doi.org/10.48550/arXiv.2006.01262). arXiv:[2006.01262](https://arxiv.org/abs/2006.01262). Prior.
7. <a id="ref-7"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset.” *Interspeech 2020*, 2020. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Prior. [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
8. <a id="ref-8"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior (NeuroTalk); spoken-EEG condition used here. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
9. <a id="ref-9"></a>Csapó, T. G., Arthur, F. V., Nagy, P., Boncz, Á. “Towards Ultrasound Tongue Image prediction from EEG during speech production.” *Interspeech 2023*, 2023. doi:[10.21437/Interspeech.2023-40](https://doi.org/10.21437/Interspeech.2023-40). arXiv:[2306.05374](https://arxiv.org/abs/2306.05374). Prior. [wiki: isca-csapo23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo23_interspeech/article.md) [wiki: arxiv-2306.05374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.05374/article.md)
10. <a id="ref-10"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior; intracranial comparison used by the target ([3]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md)
11. <a id="ref-11"></a>Bhadra, K., Giraud, A. L., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *bioRxiv*, 2023. doi:[10.1101/2023.09.11.557181](https://doi.org/10.1101/2023.09.11.557181). Prior; imagined syllables; journal version Communications Biology 8 (2025), doi 10.1038/s42003-025-07464-7. [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md) [wiki: doi-10.1038-s42003-025-07464-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-025-07464-7/article.md)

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
- [`components/M08/overt-speech-eeg-continuous-acoustic-output.csv`](../../components/M08/overt-speech-eeg-continuous-acoustic-output.csv): M08 topic "overt-speech-eeg-continuous-acoustic-output", every candidate paper with its decision (3268 slot-filled, 56 pattern match, usual design in 3, 6 read in full)
- [`components/M12/overt-speech-eeg-muscle-contamination-control.csv`](../../components/M12/overt-speech-eeg-muscle-contamination-control.csv): M12 topic "overt-speech-eeg-muscle-contamination-control", every candidate paper with its decision (6960 slot-filled, 56 pattern match, usual design in 4, 7 read in full)


## More reviews in Surface EMG

- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). A fully dry wearable EMG neckband with ultra-low-power BioGAP-Ultra classifies 8 silently articulated words for one healthy user at 68% accuracy, dropping to 54% on an unseen re-wearing session; acquisition plus BLE uses 22.2 mW.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (training, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.
- [DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets](../diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe/) (2025). First multi-voice silent-EMG synthesis trained on text-to-speech targets: .842 similarity to unseen voices vs .809 for the authors' SU-E2S run; intelligibility unchanged (45.8% CER), one speaker.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
