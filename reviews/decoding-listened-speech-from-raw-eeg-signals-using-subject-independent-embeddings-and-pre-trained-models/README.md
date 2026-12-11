# Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models

Aman Kapoor. Master's thesis, University of Eastern Finland, 2026 (first public June 2026). URN: [urn:nbn:fi:uef-20261375](https://urn.fi/urn:nbn:fi:uef-20261375)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to synthesized sentences | Listening to speech stimuli |  | ● Standard (Same corpus and splits as FESDE.) |
| M02 Teacher signal | Stimulus audio; phoneme CTC labels | Stimulus audio |  | ● Standard (Phoneme head kept from the ICASSP 2025 baseline.) |
| M03 Train / calibrate | LaBraM encoder, full or DoRA fine-tuning; gradient-reversal subject discriminator | Encoder trained on the target corpus (15 of 17 prior); no subject adversary (17 of 17) |  | ▲ Ahead (Ahead on the matched held-out-sentence result for the LaBraM encoder; the subject adversary alone is a standard device.) |
| M04 Use-time act | Listening | Listening |  | ● Standard (Offline perception task.) |
| M05 Sensing | 128-channel scalp EEG | Research-grade scalp EEG |  | ● Standard (FESDE preprocessing.) |
| M06 Decoding | FESDE modules, LaBraM encoder | Neural encoder with decoder or vocoder |  | ● Standard (Architecture otherwise as in the baseline.) |
| M07 Runtime aids | None | None for acoustic output |  | ● Standard (Waveform output.) |
| M08 Output | Speech waveform | One output modality |  | ● Standard (Phoneme head used for training only.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus audio | Stimulus audio or text |  | ● Standard (Synthesized N400 sentences.) |
| M12 Evaluation | Copied baseline; interval unit, runs, ASR unstated | Baselines retrained on the same split |  | ✕ Not reported (Held-out-subject sentences are heard in training.) |
| M13 Hardware & limits | Offline, public data | Offline |  | ● Standard (No device.) |

</details>

## Verdict

On the N400 held-out-sentence split the thesis reports 9.87 dB MCD with a fine-tuned LaBraM encoder (Table 7.2) [[1]](#ref-1) against 10.18 dB for the best prior system [[2]](#ref-2), a new best on reported numbers by more than the ±0.06 dB five-seed spread measured on that split; today no later result is lower, the [concurrent] SENSE reporting 10.44 dB with retrained baselines [[3]](#ref-3)<!--calc-->. That gain belongs to the foundation-model encoder (M03), ahead: none of 17 classified earlier listened-speech decoders starts from a checkpoint pretrained on other neural recordings, and none of the 9 earlier speech decoders built on such a checkpoint outputs audio (Appendix) [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6). The subject adversary in the same component is standard, used on lip, EMG and EEG-EMG speech encoders since 2017 [[7]](#ref-7), [[8]](#ref-8). The lead rests on a baseline copied rather than retrained, one reported run and a Mel-Corr that rises 1.6 to 2.6 times in every variant, which casts doubt on the scoring code<!--calc-->. The headline 41% MCD reduction (Abstract) comes from held-out subjects who heard the training sentences, while the subject-adversary model is 0.69 dB worse than the baseline on new sentences (Table 6.2), so the claim that subject entanglement is "the primary bottleneck" (Sec. 8.2) is unsupported<!--calc-->.

## Against the field, component by component

### M03 Training and adaptation: EEG foundation model and subject adversary

**Usual approach:** Earlier listened-speech decoders from EEG or MEG train the brain encoder on the target corpus (15 of 17 classified studies; two start from Whisper) and none adds a subject adversary; 5 of 17 add subject-specific layers, the opposite design (Appendix). On other speech tasks both devices are older: LaBraM or CBraMod fine-tuning for imagined and silent speech [[4]](#ref-4), [[5]](#ref-5), a 367-hour pretrained intracortical encoder for sentences [[6]](#ref-6), gradient reversal for lipreading [[7]](#ref-7) and EEG-EMG tone decoding [[8]](#ref-8).

**State of the art:** The thesis's 9.87 dB is the lowest held-out-sentence MCD reported on N400; SENSE (2026) [concurrent] reaches 10.44 dB and 28.50 Mel-Corr over five seeds with all baselines retrained, and reruns the thesis's baseline at 10.73 dB [[3]](#ref-3).

The foundation model is ahead on a matched result: same split and metric, 0.31 dB below the best prior value, beyond that spread, and repeated by the DoRA variant (9.91 dB) and on new sentences from new subjects (10.07 against 10.29 dB, within the intervals) (Table 7.2)<!--calc-->. It is the first such checkpoint made to synthesise heard speech (Appendix); the copied baseline and missing run count are separate reservations. A longer schedule does not explain the lead, since SENSE found "extended training providing no further gains" for this baseline [[3]](#ref-3). NeuroTTT found LoRA the weakest adaptation [[4]](#ref-4); here DoRA wins only on held-out subjects (6.44 dB).

The subject adversary's gain is confined to held-out subjects: 5.63 against 9.58 dB there, but 10.87 against 10.18 dB on new sentences and 10.19 against 10.29 dB on new sentences from new subjects (Table 6.2). In the FESDE split, 800 of the 1,600 test pairs are new subjects hearing training sentences [[9]](#ref-9), so recognising the training sentence suffices; the 65.99% WER there against 107.35% on new sentences (Table 6.4) fits that reading<!--calc-->. Standard.

### M12 Evaluation: copied baseline, held-out subjects who heard the training sentences

**Usual approach:** Both earlier N400 decoders retrain their comparison system on the split: FESDE its VLAAI baseline [[9]](#ref-9) and the ICASSP paper FESDE, at matched iterations [[2]](#ref-2).

**State of the art:** SENSE (2026) [concurrent] retrains every baseline over five seeds and reruns the thesis's baseline at 10.65 dB on held-out subjects, not the copied 9.58 dB [[3]](#ref-3).

The baseline row is copied (Sec. 6.4), the 95% intervals have no stated unit, and no run count or ASR system is given. Mel-Corr is defined as in the baseline paper (Sec. 6.4), and SENSE's rerun reproduces it at 26.53, yet every thesis variant lifts it from 27.10-32.03 to 50.78-83.48, including one whose MCD is 0.69 dB worse, whereas SENSE's MCD gains move it from 19.14 to 28.50 [[3]](#ref-3); we infer different scoring code<!--calc-->. That leaves the Mel-Corr comparisons uninterpretable and the MCD comparison in some doubt. Not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to synthesized sentences | Listening to speech stimuli | – | standard |
| M02 Training-only supervision | Stimulus audio; phoneme CTC labels | Stimulus audio | – | standard |
| M03 Training and adaptation | LaBraM encoder, full or DoRA fine-tuning; gradient-reversal subject discriminator | Encoder trained on the target corpus (15 of 17 prior); no subject adversary (17 of 17) | Thesis 9.87 dB lowest reported; SENSE 10.44 dB, five seeds, 2026 [[3]](#ref-3) | ahead |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 128-channel scalp EEG | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | FESDE modules, LaBraM encoder | Neural encoder with decoder or vocoder | – | standard |
| M07 Lexicon and LM | None | None for acoustic output | – | standard |
| M08 Output | Speech waveform | One output modality | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus audio | Stimulus audio or text | – | standard |
| M12 Evaluation | Copied baseline; interval unit, runs, ASR unstated | Baselines retrained on the same split | – | not reported |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- The Abstract's 41% and 33% MCD reductions are both held-out-subject figures, 9.58 to 5.63 dB and 9.58 to 6.44 dB (Table 6.2; Table 7.2)<!--calc-->; neither holds on new sentences.
- The thesis states no split of its own and calls the baseline's training data "around 15 subjects" (Sec. 6.1), so the match with the copied split is assumed, not shown.
- LaBraM's pretraining is about 2,500 hours in Sec. 5.8 and 700+ hours in Sec. 7.3; Sec. 8.1 credits DoRA, yet full fine-tuning gives the best MCD on new sentences (Sec. 7.4).
- The authors concede the small corpus (20 subjects, 442 sentences) and monotone stimuli (Sec. 8.3).

## What the field needs next

- M12: retrain the baseline with the same schedule and seeds, and lead with held-out sentences, scored with a named ASR, as SENSE does [[3]](#ref-3).
- M03: ablate the subject adversary and LaBraM against a randomly initialised encoder at matched seeds, and test whether subject identity remains decodable from the embeddings.

## Questions for the authors

- Which training and test split was used, and over what unit are the 95% intervals computed?
- Which ASR system produced the WER in Table 6.4?
- Is Mel-Corr computed with the baseline paper's code? Why does it double for a variant whose MCD worsens?

## Appendix: literature search

Window: prior = first public before 2025-12; [concurrent] 2025-12 to 2026-12; [later] after 2026-12 (target first public 2026-06, repository record issued 28 June 2026; title page May 2026). Setting population: decoders of listened speech from scalp EEG or MEG whose output is generated language or acoustic speech; classification, retrieval, envelope-only, attention and match-mismatch tasks, reading, production, imagery, intracranial and fMRI studies, datasets and reviews are excluded; versions merged. It is the population of the earlier N400 review (245 records screened, 28 unique studies) re-dated to this target, plus two EEG-to-speech works the target cites, Guo et al. (Knowledge-Based Systems 2023, first public on arXiv October 2021) [[10]](#ref-10) and Ma et al. (Neurocomputing 2025, online November 2024) [[11]](#ref-11), included with no source text in the collection. Clayton et al. 2020 stays in: its regression model predicts vocoder features. Prior unique studies: 20, of which 17 are classified (main text checked) and 3 unclassified (no source text); [concurrent] 10, SENSE among them; [later] 0. Read in full besides the target: [[2]](#ref-2), [[9]](#ref-9), [[3]](#ref-3), [[8]](#ref-8), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6).

- M03, neural-foundation-model-speech-transfer (topic table, appended). Inclusion rule: speech or language decoders from EEG, MEG or intracranial recordings that start from a checkpoint pretrained on large neural corpora and fine-tune it; speech-audio and video foundation models excluded. Topic counts: slot filled 1,526 unique studies; keyword matches 40 unique studies, usual design 28 of 40 (all years). Prior to the target: 9 unique decoders, single-dataset fine-tuning 8 of 9, outputs word or class labels 6, text sequences 2, unlisted task heads 1, acoustic speech 0 (main text of all 9 checked for spectrogram, vocoder and synthesis terms); deciding priors read [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); earlier topic entries include Du-IN [[12]](#ref-12); 12 [concurrent]. Setting population: encoder pretrained on other neural recordings 0 of 17, Whisper initialisation 2 of 17, target corpus only 15 of 17, unclassified 3. Known-item recall 1.0 (3 of 3). Verdict ahead on the matched result against [[2]](#ref-2).
- M03, adversarial-speaker-removal-from-signal-encoder (topic table, appended). Inclusion rule: decoders of speech or text from a non-acoustic speech signal that train the signal encoder against a speaker, subject or session classifier; GAN discriminators on generated audio and plain multi-speaker training excluded. Topic counts: slot filled 1,526 unique studies; keyword matches 18 unique studies, usual design gradient reversal 6 of 18 (all years). Prior to the target, 8 studies name the design (lip video 5, EMG 1, ultrasound 1, EEG-EMG 1), earliest [[7]](#ref-7), others include [[13]](#ref-13), closest [[8]](#ref-8) (read); an earlier unsupervised EMG adaptation [[14]](#ref-14); 3 [concurrent]. Setting population: subject adversary 0 of 17, subject-specific modules 5 of 17, neither 12 of 17, unclassified 3. Known-item recall 1.0 (2 of 2). Standard.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kapoor, A. “Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models.” *Master's thesis, University of Eastern Finland*, 2026. <https://urn.fi/urn:nbn:fi:uef-20261375> Repository record issued 28 June 2026 (erepo.uef.fi/handle/123456789/38525); title page dated May 2026. [wiki: uef-20261375-listenss](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/uef-20261375-listenss/article.md) [wiki: uef-kapoor26_thesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/uef-kapoor26_thesis/article.md)
2. <a id="ref-2"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). Prior; the thesis's baseline, numbers copied. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)
3. <a id="ref-3"></a>Park, J., Lee, S., Park, H., Kwon, J. “SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2026. arXiv:[2609.37601](https://arxiv.org/abs/2609.37601). Accepted at NeurIPS 2026 (arXiv comment); N400 reruns of FESDE and the ICASSP 2025 model, five seeds. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sense-semantic-neural-speech-synthesis-from-brain-dynamics-via-spatial-graph-encoding) [wiki: arxiv-2609.37601-sense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.37601-sense/article.md)
4. <a id="ref-4"></a>Wang, S., Deng, Y., Bao, Z., Zhan, X., Duan, Y. “NeuroTTT: Bridging Pretraining-Downstream Task Misalignment in EEG Foundation Models via Test-Time Training.” *arXiv preprint*, 2025. arXiv:[2509.26301](https://arxiv.org/abs/2509.26301). Prior; LaBraM and CBraMod fine-tuned for imagined speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim) [wiki: arxiv-2509.26301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26301/article.md) [wiki: arxiv-2509-26301-neurottt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-26301-neurottt/article.md)
5. <a id="ref-5"></a>Zhou, J., Cao, Z., Duan, Y., Barkley, C., Leong, D., Jiang, X., et al. “Pretraining Large Brain Language Model for Active BCI: Silent Speech.” *arXiv preprint*, 2025. arXiv:[2504.21214](https://arxiv.org/abs/2504.21214). Prior; LaBraM-Base fine-tuned as a silent-speech baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pretraining-large-brain-language-model-for-active-bci-silent-speech) [wiki: arxiv-2504.21214](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.21214/article.md)
6. <a id="ref-6"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A Cross-Species Neural Foundation Model for End-to-End Speech Decoding.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). Prior; pretrained intracortical encoder fine-tuned for sentence decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
7. <a id="ref-7"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Interspeech*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Prior; gradient reversal against speaker identity, lip video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md)
8. <a id="ref-8"></a>Zhuang, Y., Huang, C., Yu, Z., Zou, Y., Ju, J. “CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding.” *arXiv preprint*, 2025. arXiv:[2511.10935](https://arxiv.org/abs/2511.10935). Prior; gradient-reversal subject discriminator on EEG-EMG speech features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding) [wiki: arxiv-2511.10935](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.10935/article.md) [wiki: arxiv-2511.10935-catnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.10935-catnet/article.md)
9. <a id="ref-9"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Interspeech*, 2024, 1500-1504. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Prior; FESDE, defines the N400 splits. [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
10. <a id="ref-10"></a>Guo, Y., Liu, T., Zhang, X., Wang, A., Wang, W. “End-to-end translation of human neural activity to speech with a dual-dual generative adversarial network.” *Knowledge-Based Systems*, 2023, 277, 110837. doi:[10.1016/j.knosys.2023.110837](https://doi.org/10.1016/j.knosys.2023.110837). arXiv:[2110.06634](https://arxiv.org/abs/2110.06634). Prior; cited by the target; no source text in the collection.
11. <a id="ref-11"></a>Ma, C., Zhang, Y., Guo, Y., Liu, X., Shangguan, H., Wang, J., et al. “Fully end-to-end EEG to speech translation using multi-scale optimized dual generative adversarial network with cycle-consistency loss.” *Neurocomputing*, 2025, 616, 128916. doi:[10.1016/j.neucom.2024.128916](https://doi.org/10.1016/j.neucom.2024.128916). Prior; cited by the target; no source text in the collection.
12. <a id="ref-12"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Prior; sEEG speech-specific pretraining, word classification. [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
13. <a id="ref-13"></a>Oneata, D., Stan, A., Cucu, H. “Speaker disentanglement in video-to-speech conversion.” *arXiv preprint*, 2021. arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). Prior; speaker adversary on a lip-video encoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
14. <a id="ref-14"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Interspeech*, 2014. <https://www.isca-archive.org/interspeech_2014/wand14_interspeech.pdf> Prior; unsupervised session adaptation of an EMG recognizer. [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)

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
- [`components/M03/adversarial-speaker-removal-from-signal-encoder.csv`](../../components/M03/adversarial-speaker-removal-from-signal-encoder.csv): M03 topic "adversarial-speaker-removal-from-signal-encoder", every candidate paper with its decision (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- [`components/M03/neural-foundation-model-speech-transfer.csv`](../../components/M03/neural-foundation-model-speech-transfer.csv): M03 topic "neural-foundation-model-speech-transfer", every candidate paper with its decision (1526 slot-filled, 40 pattern match, usual design in 28, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
