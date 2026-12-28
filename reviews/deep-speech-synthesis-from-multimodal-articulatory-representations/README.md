# Deep Speech Synthesis from Multimodal Articulatory Representations

Peter Wu, Bohan Yu, Kevin Scheck, Alan W Black, Aditi S. Krishnapriyan, Irene Y. Chen, Tanja Schultz, Shinji Watanabe, Gopala K. Anumanchipalli. arXiv preprint, 2024. [arXiv:2412.13387](https://arxiv.org/abs/2412.13387)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences with audible speech in each corpus | Read speech with parallel audio |  | ● Standard (–) |
| M02 Teacher signal | Paired audio turned into speech-unit targets; enhanced audio for the MRI speaker | Paired audio of the same utterances |  | ● Standard (MRI target audio denoised as in the group's 2023 system.) |
| M03 Train / calibrate | One encoder pre-trained on separately recorded EMA, MRI and EMG datasets, then fine-tuned on one sensor; decoder trained on audio only | One articulatory sensor per model, 58 of 68 | 58 of 68 | ▲ Ahead (Ahead by design: no earlier study pools separately recorded sensor datasets; 10 of 68 fuse simultaneously recorded sensors. Gain repeats on MRI and voiced EMG but is not matched for added data volume.) |
| M04 Use-time act | Audible speech; silent EMG subset omitted | Audible speech |  | ● Standard (–) |
| M05 Sensing | Midsagittal MRI contours (one speaker), 8-speaker EMA corpus, 8-channel EMG (one speaker) | One sensor per study |  | ● Standard (–) |
| M06 Decoding | Sensor features to speech units, then a vocoder trained on audio only | Sensor features to spectral features or waveform |  | ● Standard (Path taken from EMG work [@scheck2023multi]; with the changed preprocessing it accounts for 18.6 of the 36.0 MRI WER points.) |
| M07 Runtime aids | None | None |  | ● Standard (–) |
| M08 Output | Speech waveform | Speech waveform |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Corpus transcripts; MRI single-word items dropped | Corpus transcripts |  | ● Standard (–) |
| M12 Evaluation | Whisper WER and CER, MCD, SpeechBERTScore, MOS; 12 MRI and 98 EMG test utterances; no repeated runs | Per-speaker split, objective scores |  | ● Standard (Best of four configurations scored on 12 utterances; no development-set selection stated.) |
| M13 Hardware & limits | Offline | Offline laboratory study |  | ● Standard (–) |

</details>

## Verdict

On the one-speaker MRI split of the group's 2023 system, the best model reaches 33.4% Whisper WER on the 12 sentence test utterances against 69.5% (48.2% CER) for a re-run of that system (Table 3) [[1]](#ref-1), the best of three systems in its own paper [[2]](#ref-2): the best result on this speaker at publication and still the reference for this split, while image input on held-out speakers of the same corpus now reaches 4.5-11.1% read-speech dWER [[3]](#ref-3). The changed component, pre-training one encoder on articulatory datasets recorded separately with different sensors (M03), is ahead by design: none of 68 earlier articulatory-to-speech studies trains across separately recorded sensor datasets (Appendix). The new MRI decoding path, speech units followed by a vocoder trained on audio alone (M06), is standard, taken from EMG work [[4]](#ref-4); together with the new preprocessing it carries more than half of the headline gain<!--calc-->. The abstract does not separate that share from multimodal pre-training, the claim that every multimodal model beats the unimodal one on every metric is contradicted by Table 4, and the 33.4% is the best of four configurations scored on 12 utterances.

## Against the field, component by component

### M03 Training: one encoder pre-trained across separately recorded sensors

**Usual approach:** 58 of 68 earlier systems synthesizing speech from measured articulation train each model on one sensor type (Appendix), as in the group's own EMA [[5]](#ref-5) and MRI [[2]](#ref-2) systems; the other 10 fuse sensors recorded together, mostly tongue ultrasound with lip video [[6]](#ref-6). The paper pre-trains one encoder on an 8-speaker EMA corpus, the MRI speaker and a vocalized EMG corpus that share no recordings (Sec. 4.1, 4.4), then fine-tunes on MRI or EMG alone (Sec. 3.4).

**State of the art:** On its own split the paper is the reference point: 33.4% WER with EMA and MRI pre-training against 50.9% for the same pipeline trained on MRI alone (Table 3). On the same 75-speaker corpus, image input with no second sensor reaches 4.5-11.1% read-speech dWER (recognizer transcripts of the original audio as reference) on four held-out speakers (2026) [[3]](#ref-3); one speaker of a Japanese corpus reached 0.7% WER earlier [[7]](#ref-7).

Ahead by design. EMA2S co-trains one sensor, EMA, with paired spectrogram features through a deep feature loss [[8]](#ref-8), credited and dropped by the authors because it needs paired data (Sec. 2.2); Cao et al. recorded PMA and EMA on different subjects but trained separate models [[9]](#ref-9). The gain over the unimodal row is label-matched (same 200 MRI training utterances, same decoder): 39.2% WER without and 33.4% with the deep feature loss, against 50.9% (Table 3); for voiced EMG, 21.0% and 19.6% against 24.4% (Table 4), so the gain repeats across two target sensors, each a different speaker and dataset, though with no repeated runs. It is not matched in data volume: pre-training adds the training split (85%) of a 7.9-hour EMA corpus of eight further speakers, and tri-modal runs 3.9 hours of EMG speech (Sec. 4.1): the paper shows that more articulatory-paired speech helps, not that a second sensor type does.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences with audible speech in each corpus | Read speech with parallel audio | – | standard |
| M02 Training-only supervision | Paired audio turned into speech-unit targets; enhanced audio for the MRI speaker | Paired audio of the same utterances | – | standard |
| M03 Training and adaptation | One encoder pre-trained on separately recorded EMA, MRI and EMG datasets, then fine-tuned on one sensor; decoder trained on audio only | One articulatory sensor per model, 58 of 68 (58) | – | ahead |
| M04 Use-time action | Audible speech; silent EMG subset omitted | Audible speech | – | standard |
| M05 Sensors | Midsagittal MRI contours (one speaker), 8-speaker EMA corpus, 8-channel EMG (one speaker) | One sensor per study | – | standard |
| M06 Processing and decoding | Sensor features to speech units, then a vocoder trained on audio only | Sensor features to spectral features or waveform | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Speech waveform | Speech waveform | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcripts; MRI single-word items dropped | Corpus transcripts | – | standard |
| M12 Evaluation | Whisper WER and CER, MCD, SpeechBERTScore, MOS; 12 MRI and 98 EMG test utterances; no repeated runs | Per-speaker split, objective scores | – | standard |
| M13 Device and cost | Offline | Offline laboratory study | – | standard |

## Where the claims outrun the evidence

- The abstract credits the transfer learning methods with improving MRI-to-speech "by 36% word error rate". Table 3 puts the unimodal encoder-decoder at 50.9% against 69.5% for the earlier vocoder, so 18.6 of the 36.0 points come from replacing that vocoder with the unimodal pipeline (speech-unit decoding path, decoder trained on separate audio, changed preprocessing) and 17.4 from multimodal pre-training<!--calc-->; the abstract does not say which share it means.
- "On all of our objective and subjective synthesis quality metrics, our multimodal models outperform the unimodal ones" (Sec. 5). In Table 4 the bi-modal EMG model scores MOS 3.46 against 3.51 for the unimodal one; if the plus-minus values are per-rating standard deviations over 100 ratings, no MOS gap to the unimodal row in Table 4 exceeds about 1.5 standard errors of the difference<!--calc-->.
- "Adding more modalities generally improves model performance" and the deep feature loss "generally improves synthesis quality" (Sec. 4.5). For MRI, adding EMG helps only marginally without the loss (39.0% against 39.2% WER) and hurts with it (41.3% against 33.4%, Table 3); on WER and CER the loss helps bi-modal but hurts tri-modal training. These orderings rest on 12 test utterances with no repeated runs or stated selection data; the headline 33.4% is the best of the four rows.
- Sec. 4.2 says every subset was also run with and without EMA estimated from audio, and Sec. 4.5 says it helps; neither table has those rows.

## What the field needs next

- M03: a control pre-training on the same hours of audio with estimated EMA only (Sec. 4.1.2), separating sensor diversity from data volume.
- M12: all 25 test utterances, multi-speaker training and test (the authors' own plan, Sec. 5), and repeated runs with selection on the development set.
- M04: the silent EMG subset the paper omits (Sec. 4.1.3).

## Questions for the authors

- What do the runs with and without estimated EMA score?
- Was the reported configuration chosen on the 11 development utterances or the test set, and how much does WER vary across seeds?
- Is the MOS spread a standard deviation over ratings?

## Appendix: literature search

**M03 multi-sensor-articulatory-pretraining-for-speech-synthesis.** Inclusion rule: systems that synthesize speech audio or acoustic synthesis parameters from measured articulatory signals (EMA, PMA, tongue ultrasound with or without lip video, surface EMG, vocal-tract MRI), classified by the sensor data their model is trained on: one sensor type per model; several sensors recorded simultaneously and fused; or sensor datasets recorded separately and pooled in one model. Recognizers, inversion, text-to-speech, animation, speech modification with acoustic input, neural and video-only decoders, corpora and reviews are excluded; versions merged by title; prior = first public before 2024-06, [concurrent] 2024-06 to 2025-06. Counts: 1,526 slot-filled unique studies; 187 unique studies by keyword matches (main text), 24 more records by a second keyword over the whole paper (multimodal, cross-modal or joint pre-training near a sensor name). All 251 records received a decision: 125 included, 126 excluded; five decoders cited by the target and absent from the collection added. Earlier studies 68, all classified: one sensor per model 58; simultaneously recorded sensors fused 10 (tongue ultrasound with lip video 8, EMA with face markers 1, face and tongue features in unit selection 1); separately recorded sensor datasets pooled 0. [concurrent] 11, all one sensor; [later] 12, none pooled. The 24 records found only by the second keyword are all excluded (17 video or audio-visual, 3 neural, 2 reviews, 2 recognizers). Usual design: one sensor per model, 58 of 68 (confirmed). Papers read: [[8]](#ref-8), [[6]](#ref-6), [[9]](#ref-9), [[2]](#ref-2) (deciding priors), [[3]](#ref-3) (state of the art). Known-item recall 1.0 (8 of 8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.13387](https://doi.org/10.48550/arXiv.2412.13387). arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). Target. arXiv v1 17 December 2024. [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)
2. <a id="ref-2"></a>Wu, P., Li, T., Lu, Y., Zhang, Y., Lian, J., Black, A. W., et al. “Deep Speech Synthesis from MRI-Based Articulatory Representations.” *Proc. Interspeech 2023*, 2023, 5132-5136. doi:[10.21437/Interspeech.2023-2316](https://doi.org/10.21437/Interspeech.2023-2316). arXiv:[2307.02471](https://arxiv.org/abs/2307.02471). Prior; same group, same MRI speaker and split, MRI only. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-speech-synthesis-from-mri-based-articulatory-representations) [wiki: isca-wu23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu23k_interspeech/article.md) [wiki: arxiv-2307.02471](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.02471/article.md)
3. <a id="ref-3"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data.” *Proc. Interspeech 2026*, 2026, 5429-5434. doi:[10.21437/Interspeech.2026-3379](https://doi.org/10.21437/Interspeech.2026-3379). Later; image input, held-out speakers of the 75-speaker corpus. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data) [wiki: isca-otani26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani26_interspeech/article.md)
4. <a id="ref-4"></a>Scheck, K., Schultz, T. “Multi-Speaker Speech Synthesis from Electromyographic Signals by Soft Speech Unit Prediction.” *Proc. IEEE ICASSP 2023*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10097120](https://doi.org/10.1109/ICASSP49357.2023.10097120). Prior; EMG to soft speech units, then vocoder.
5. <a id="ref-5"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). Prior; same group, EMA only. [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Prior; tongue ultrasound and lip video recorded simultaneously. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md)
7. <a id="ref-7"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speech Synthesis from Articulatory Movements Recorded by Real-time MRI.” *Proc. Interspeech 2023*, 2023, 127-131. doi:[10.21437/Interspeech.2023-286](https://doi.org/10.21437/Interspeech.2023-286). Prior; image input, one speaker of a Japanese rtMRI corpus, Azure ASR WER. [wiki: isca-otani23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani23_interspeech/article.md)
8. <a id="ref-8"></a>Chen, Y., Hung, K., Chuang, S., Sherman, J., Huang, W., Lu, X., et al. “EMA2S: An End-to-End Multimodal Articulatory-to-Speech System.” *Proc. IEEE ISCAS 2021*, 2021. doi:[10.1109/ISCAS51556.2021.9401485](https://doi.org/10.1109/ISCAS51556.2021.9401485). arXiv:[2102.03786](https://arxiv.org/abs/2102.03786). Prior; EMA co-trained with paired spectrogram features and a deep feature loss. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ema2s-an-end-to-end-multimodal-articulatory-to-speech-system) [wiki: arxiv-2102.03786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.03786/article.md)
9. <a id="ref-9"></a>Cao, B., Sebkhi, N., Mau, T., Inan, O. T., Wang, J. “Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface.” *Proc. Eighth Workshop on Speech and Language Processing for Assistive Technologies*, 2019, 17-23. doi:[10.18653/v1/W19-1703](https://doi.org/10.18653/v1/W19-1703). Prior; PMA and EMA on different subjects, separate models. [wiki: doi-10.18653-v1-w19-1703](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w19-1703/article.md)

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
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/multi-sensor-articulatory-pretraining-for-speech-synthesis.csv`](../../components/M03/multi-sensor-articulatory-pretraining-for-speech-synthesis.csv): M03 topic "multi-sensor-articulatory-pretraining-for-speech-synthesis", every candidate paper with its decision (1526 slot-filled, 187 pattern match, usual design in 58, 5 read in full)


## More reviews in Surface EMG

- [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/) (2024). Standard throughout: the LLM merge of ten seeded EMG decoders follows acoustic N-best LLM correction; crossCon and LibriSpeech gains are validation-only. Headline 12.2% is a selected ensemble.
- [Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion](../diff-ets-learning-a-diffusion-probabilistic-model-for-electromyography-to-speech-conversion/) (2024). Below the best on intelligibility (32.1% vs 25.74% WER, silent EMG benchmark), but the first EMG synthesizer to raise rated naturalness with diffusion (MOS 3.70 vs 3.19), at an intelligibility cost.
- [Geometry of orofacial neuromuscular signals: speech articulation decoding using surface electromyography](../geometry-of-orofacial-neuromuscular-signals-speech-articulation-decoding-using-surface-electromyography/) (2024). Tracking muscle activity through each silent code word improves letter shortlists. The experiment leaves first-choice accuracy and corrected typing speed open.
- [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/) (2024). Scaling curve from one participant without seeds (training, behind); EOG/EMG fed to the EEG encoder as a contamination test (evaluation, standard); headline top-10 from the unaugmented model.
- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). Below earlier silent EMG results (68% on 8 commands, one volunteer); the first worn EMG band dry throughout with reported results, but accuracy fell to 54% after re-donning.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
