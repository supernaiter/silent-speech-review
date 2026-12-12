# Iterative alignment discovery of speech-associated neural activity

Qinwan Rabbani, Samyak Shah, Griffin Milsap, Matthew Fifer, Hynek Hermansky, Nathan Crone. Journal of Neural Engineering 21(4):046056, 2024. [doi:10.1088/1741-2552/ad663c](https://doi.org/10.1088/1741-2552/ad663c)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued single consonant-vowel syllables, one per trial; text or auditory prompts | Cued task trials |  | ● Standard (The method requires one cued utterance per trial; self-paced speech is out of scope by the authors' statement.) |
| M02 Teacher signal | Per-trial timing learned in training (shift search, then Soft-DTW duration warping) from one median onset and duration | Audio-derived labels, among 12 classified earlier detectors | 7 of 7 | ▲ Ahead (First frame-level speech detector to learn per-trial onset and duration labels in training; CTC sentence decoders and HMM-labelled handwriting decoding learned trial alignment without frame-precise speech boundaries, and DTW target alignment in silent EMG and imagined EEG needed a separately voiced recording.) |
| M03 Train / calibrate | Per-patient models, 5-fold cross-validation, 80 epochs | Within-participant training |  | ● Standard (Phase lengths 10, 20 and 50 epochs chosen empirically.) |
| M04 Use-time act | Overt syllables from patients who could speak; missing labels simulated | Cued overt or attempted speech |  | ● Standard (No attempted or silent speech was tested.) |
| M05 Sensing | High-density ECoG grids (4 mm), 3 patients; two public datasets | Clinical ECoG grids |  | ● Standard (Grids over vSMC and STG chosen for ideal coverage.) |
| M06 Decoding | Frame-wise DenseNet on 13 causal band-power envelopes of the grid, no temporal convolution | Overt or attempted speech from ECoG, among 24 earlier detectors | 15 of 15 | ● Standard (Architecture taken from an earlier synthesis model with 2 outputs instead of 40.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon in speech detection.) |
| M08 Output | Speech or non-speech per 10 ms frame | Speech/non-speech state |  | ● Standard (Discovered per-trial onset and duration are a by-product.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Hand-annotated onsets and offsets of the microphone audio, used only for evaluation | Audio-annotated speech labels |  | ● Standard (The duration prior is the median of these same annotations.) |
| M12 Evaluation | 5 folds x 5 runs; frame accuracy, all-silence chance | Within-participant cross-validation with a chance level |  | ● Standard (No onset or offset error of the discovered labels is reported.) |
| M13 Hardware & limits | Offline; public datasets and public code | Offline |  | – Not applicable (Causal filters and 10 ms frames are compatible with real time, untested online.) |

</details>

## Verdict

When it appeared in August 2024, IAD-DTW [[1]](#ref-1) was the first frame-level speech activity detector to learn per-trial onset and duration labels during training: the authors report less than 1% absolute loss of accuracy under maximal simulated misalignment (Abstract) and near-oracle accuracy under all shifts (§ Discussion) in 3 ECoG patients, while none of the 12 earlier detectors whose label source could be classified learned timing in training (Appendix) [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); the closest alternative today, the same group's [concurrent] unsupervised detector, needs no cue timing but has a median timing error of about 0.5 s on dysarthric spoken words [[5]](#ref-5). Label timing is ahead only for detectors: CTC sentence decoders [[6]](#ref-6) and HMM-labelled handwriting decoding [[7]](#ref-7) already aligned trials without timing labels, though without frame-precise speech boundaries, and DTW targets in silent EMG [[8]](#ref-8), [[9]](#ref-9) and imagined EEG [[10]](#ref-10) needed a separately voiced recording of the same sentence; the paper cites the first two but none of the DTW work (References). The detector is standard. Training for people without audible speech is untested: all data are overt syllables, re-aligned to the true onset before perturbation, with a duration prior from the same patients' audio.

## Against the field, component by component

### M02 Training-only supervision: label timing learned during training

**Usual approach:** Of the 12 earlier speech detectors whose label source can be classified, 7 take labels from the recorded audio, including the same group's ALS study [[11]](#ref-11); 2 use fixed windows after the cue or the task state [[2]](#ref-2), [[3]](#ref-3); 3 copy or pace timing from another condition [[4]](#ref-4); none learns timing during training (Appendix).

**State of the art:** Angrick et al. 2024 [concurrent], same group, drop cue timing altogether and cluster unlabeled ECoG, with about 0.5 s median timing error against the audio on dysarthric spoken words [[5]](#ref-5); they class IAD-DTW with labels "inferred from behavioral cues".

The comparison is label-matched: all three training methods get the same perturbed labels, 25 runs per condition in each of 3 patients. Naive training lost more than 3% and up to about 10% past 100 ms onset jitter (Fig. 4); standard DTW also stayed within 1% under jitter (§ Results) but fell up to about 15% below chance under a global shift (Fig. 5), which the authors attribute to its diagonal bias (§ Discussion), so the advantage rests on the shift simulation. On P3's unperturbed reading and repetition data, IAD-DTW reached 95.1% and 95.2% against oracle 95.0% and 95.1% (one patient).

Learning alignment in training is not new: CTC decoders learn it from a transcript [[6]](#ref-6), which the authors themselves say lacks temporal precision (§ Introduction), and handwriting labels came from HMMs on neural templates [[7]](#ref-7). DTW alignment refined by the model existed for silent EMG [[8]](#ref-8), [[9]](#ref-9) and imagined EEG [[10]](#ref-10), against a separately voiced sentence. The step is explicit per-trial speech boundaries learned for a detector from timing statistics. Verdict: ahead, by design and by matched result over 3 patients.

### M06 Detection: frame-wise DenseNet on the ECoG grid

**Usual approach:** 15 of the 24 earlier speech detectors detect overt or attempted speech from ECoG (Appendix), as here (DenseNet, single 10 ms frames).

**State of the art:** No matched result: Stuart et al. 2022 reach 94.1% over 5 ECoG participants on words, scored against cue windows [[2]](#ref-2), while the paper scores syllable frames against annotated audio. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued single consonant-vowel syllables, one per trial; text or auditory prompts | Cued task trials | – | standard |
| M02 Training-only supervision | Per-trial timing learned in training (shift search, then Soft-DTW duration warping) from one median onset and duration | Audio-derived labels, among 12 classified earlier detectors (7) | No timing labels: clustering, about 0.5 s median timing error on dysarthric spoken words, one ALS participant [[5]](#ref-5) [concurrent] | ahead |
| M03 Training and adaptation | Per-patient models, 5-fold cross-validation, 80 epochs | Within-participant training | – | standard |
| M04 Use-time action | Overt syllables from patients who could speak; missing labels simulated | Cued overt or attempted speech | – | standard |
| M05 Sensors | High-density ECoG grids (4 mm), 3 patients; two public datasets | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | Frame-wise DenseNet on 13 causal band-power envelopes of the grid, no temporal convolution | Overt or attempted speech from ECoG, among 24 earlier detectors (15) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech or non-speech per 10 ms frame | Speech/non-speech state | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Hand-annotated onsets and offsets of the microphone audio, used only for evaluation | Audio-annotated speech labels | – | standard |
| M12 Evaluation | 5 folds x 5 runs; frame accuracy, all-silence chance | Within-participant cross-validation with a chance level | – | standard |
| M13 Device and cost | Offline; public datasets and public code | Offline | – | not applicable |

## Where the claims outrun the evidence

- The abstract claims the method makes training possible for patients "unable to produce audible speech"; the authors concede that the data come from patients "who could still speak and who did so" and that variable attempt latencies may defeat it (§ Discussion).
- Each trial is first re-aligned to its true response onset, then jittered and stretched (§ Simulation assumptions), so every simulated trial keeps one response shape, which attempted speech need not have<!--calc-->.
- The duration prior is each patient's median audio duration (460, 370 and 600 ms; § Model evaluation); a wrong prior is not tested.
- The motivation is phoneme-scale precision near 100 ms (§ Introduction), yet no onset error in milliseconds is reported; chance, and oracle for P1 and P2, appear only in Figs. 4-5.

## What the field needs next

- M04: run IAD-DTW on non-vocalized attempted speech with an independent timing marker, beside the concurrent clustering method [[5]](#ref-5).
- M12: report onset and offset error in milliseconds, and the accuracy of a downstream decoder trained on discovered against audio labels.
- M02: test duration priors from other speakers, and compare with DTW to a paired overt recording [[9]](#ref-9).

## Questions for the authors

- What are the chance accuracies, the P1 and P2 oracle accuracies, and the jitter and shift values of the nine conditions?
- How far, in ms, are discovered onsets and offsets from the annotated ones?
- Were the phase lengths (10, 20, 50 epochs) chosen on reported data?

## Appendix: literature search

One population serves both topics: detectors that decide speech present versus absent over time from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings, any speech mode, taken from the existing topic table (289 candidate records, each with an include or exclude decision) and re-dated to this paper (first public 2024-08; prior before 2024-02, [concurrent] 2024-02 to 2025-02, [later] after). Prior: 24 detectors, 17 with source text (Matthews 2012, Kanas et al. 2014 TBME, Lotte et al. 2015, Wang et al. 2016, Martin 2017, Bocquelet et al. 2017, Milsap et al. 2019, Moses et al. 2019, Dash et al. 2020, Sharon and Murthy 2020, Moses et al. 2021, Soroush et al. 2022, Stuart et al. 2022, Metzger et al. 2022, Metzger et al. 2023, Luo et al. 2023, Angrick et al. 2023) and 7 without. [Concurrent]: 8, including Angrick et al. 2024 (same group). Same-group earlier detectors: 5 (Kanas et al. 2014, two papers; Milsap et al. 2019; Luo et al. 2023; Angrick et al. 2023). Known-item recall 1.0 (6 of 6 detectors cited by the target that are in the collection).

**M02 neural-detector-training-label-timing.** Inclusion rule: same population; design classified by where per-frame training labels get their timing (audio-derived; fixed cue or task-state windows; copied or paced from another condition; learned during training). Counts: slot-filled 31 unique studies over the whole collection; keyword matches 22 unique studies, 289 candidate records. Prior classified 12 of 24: audio-derived 7, fixed cue or task-state windows 2, copied or paced 3, learned during training 0; 5 with source text give label timing outside the main text (Matthews 2012, Bocquelet et al. 2017, Moses et al. 2019, Moses et al. 2021, Metzger et al. 2023) and 7 have no source text. Usual design: audio-derived labels, 7 of 12. Recall sample: keyword search for dynamic time warping over the whole collection, 107 matching records; 17 earlier records that also name a neural or myographic recording checked: 0 learn per-trial timing from population statistics; 4 align training targets to a paired recording of the same utterance (Gaddy and Klein 2020 and 2021, Li et al. 2021, Lee et al. 2023), recorded as boundary priors. Further boundary priors that learn trial alignment without timing labels but are not detectors: CTC sentence decoding [[6]](#ref-6) and HMM-labelled handwriting decoding [[7]](#ref-7). Read in full: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[5]](#ref-5). Known-item recall 1.0.

**M06 neural-speech-event-detection.** Inclusion rule: as above. Counts: slot-filled 7,345 unique studies; keyword matches 22 unique studies, 289 candidate records. Prior design: overt or attempted speech from ECoG, 15 of 24; imagined 3, perceived 3, mouthed 1 of 20 mode-classified. Read in full: [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rabbani, Q., Shah, S., Milsap, G., Fifer, M., Hermansky, H., Crone, N. “Iterative alignment discovery of speech-associated neural activity.” *Journal of Neural Engineering*, 2024, 21(4), 046056. doi:[10.1088/1741-2552/ad663c](https://doi.org/10.1088/1741-2552/ad663c). Target. Published online 28 August 2024 (PMC11351572); code at github.com/cronelab/IAD-DTW. [wiki: doi-10.1088-1741-2552-ad663c](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad663c/article.md) [wiki: pmc-11351572-iad-dtw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11351572-iad-dtw/article.md) [wiki: pmc-11351572-iaddtw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11351572-iaddtw/article.md)
2. <a id="ref-2"></a>Stuart, M., Lesaja, S., Shih, J. J., Schultz, T., Manic, M., Krusienski, D. J. “An Interpretable Deep Learning Model for Speech Activity Detection Using Electrocorticographic Signals.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2022, 30, 2783-2792. doi:[10.1109/TNSRE.2022.3207624](https://doi.org/10.1109/TNSRE.2022.3207624). Prior; deciding prior for label timing (fixed windows after the word cue, Sec. II.D); best earlier ECoG overt detector accuracy (Sec. V.A). [wiki: doi-10.1109-tnsre.2022.3207624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2022.3207624/article.md)
3. <a id="ref-3"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). Prior; cited by the target; deciding prior for label timing (task-state labels for silent attempts, Methods). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md) [wiki: pmc-9643551-bravospelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospelling/article.md)
4. <a id="ref-4"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; deciding prior for label timing (mouthed and imagined labels from mean overt onset and duration, Sec. II.E); later NeuroImage 269:119913 (2023). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/the-nested-hierarchy-of-overt-mouthed-and-imagined-speech-activity-evident-in-intracranial-recording) [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
5. <a id="ref-5"></a>Angrick, M., Luo, S., Rabbani, Q., Joshi, S., Candrea, D. N., Milsap, G. W., et al. “Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant.” *medRxiv*, 2024. doi:[10.1101/2024.09.18.24313755](https://doi.org/10.1101/2024.09.18.24313755). Concurrent; same group; state of the art for label timing (no timing labels at all, one ALS participant); journal version J. Neural Eng. 22(5):056023 (2025), doi:10.1088/1741-2552/ae0965. [concurrent] [wiki: pmc-11451764-rtunlabel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11451764-rtunlabel/article.md) [wiki: pmc-11451764-angrick](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11451764-angrick/article.md) [wiki: doi-10.1088-1741-2552-ae0965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae0965/article.md) [wiki: pmc-12498269-nvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12498269-nvad/article.md) [wiki: pmc-12498269-alsvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12498269-alsvad/article.md) [wiki: pmc-12498269-ecogvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12498269-ecogvad/article.md) [wiki: pmc-12498269-rtspoken](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12498269-rtspoken/article.md)
6. <a id="ref-6"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Prior; cited by the target; boundary prior for label timing (CTC training learns alignment of silent attempts without timing labels, Methods). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
7. <a id="ref-7"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593, 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Prior; cited by the target; boundary prior for label timing (HMM forced alignment of sentence data initialised from neural templates). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
8. <a id="ref-8"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). Prior; boundary prior for label timing (DTW target transfer from vocalized to silent EMG, refined with a partially trained model). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
9. <a id="ref-9"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 2: Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior; boundary prior for label timing (DTW inside the training loss against the vocalized recording). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
10. <a id="ref-10"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior; boundary prior for label timing (DTW between EEG-predicted spectrograms and the spoken voice of the same sequence). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
11. <a id="ref-11"></a>Angrick, M., Luo, S., Rabbani, Q., Candrea, D. N., Shah, S., Milsap, G. W., et al. “Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS.” *Scientific Reports*, 2024, 14, 9617. doi:[10.1038/s41598-024-60277-2](https://doi.org/10.1038/s41598-024-60277-2). Prior (medRxiv July 2023); same group; nVAD labels from an energy-based VAD on the audio (Methods). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with) [wiki: doi-10.1038-s41598-024-60277-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-60277-2/article.md) [wiki: pmc-11053081-onlinesyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-onlinesyn/article.md) [wiki: pmc-11053081-als-ecog-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-als-ecog-synth/article.md)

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
- [`components/M02/neural-detector-training-label-timing.csv`](../../components/M02/neural-detector-training-label-timing.csv): M02 topic "neural-detector-training-label-timing", every candidate paper with its decision (31 slot-filled, 22 pattern match, usual design in 7, 10 read in full)
- [`components/M06/neural-speech-event-detection.csv`](../../components/M06/neural-speech-event-detection.csv): M06 topic "neural-speech-event-detection", every candidate paper with its decision (7345 slot-filled, 22 pattern match, usual design in 15, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
