# On the Audio-visual Synchronization for Lip-to-Speech Synthesis

Niu, Z., Mak, B. 2023 IEEE/CVF International Conference on Computer Vision (ICCV), 2023, 7809-7818. doi:[10.1109/ICCV51070.2023.00721](https://doi.org/10.1109/ICCV51070.2023.00721). arXiv:[2303.00502](https://arxiv.org/abs/2303.00502); tables and sections as numbered in arXiv v1


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID-4S, TCD-TIMIT, Lip2Wav video with audio | Speech video |  | ● Standard (Offsets measured.) |
| M02 Teacher signal | Learned offset correction (DSM, SSM) | No sync objective | 21 of 23 | ▲ Ahead (0 of 23 video-to-speech priors correct offsets.) |
| M03 Train / calibrate | Per corpus, speaker one-hot | Speaker-dependent training |  | ● Standard (No repeated runs.) |
| M04 Use-time act | Overt speech, audio muted | Overt speech |  | ● Standard (Offline.) |
| M05 Sensing | Face crop, ResNet18 | Camera video |  | ● Standard (Lip-reading lineage.) |
| M06 Decoding | Conformer, joint UnivNet | Decoder plus vocoder |  | ● Standard (Carries most gain.) |
| M07 Runtime aids | Speaker identity at test | Speaker input or none |  | ● Standard (Seen speakers.) |
| M08 Output | 16 kHz waveform | Waveform |  | ● Standard (End-to-end.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline.) |
| M11 Eval reference | Self-re-timed references (Tables 5-7) | Recorded references |  | ● Standard (Departure; assessed under M12.) |
| M12 Evaluation | Time-aligned metrics, WER, MOS | No alignment | 23 of 23 | ● Standard (Alignment for SLTS only.) |
| M13 Hardware & limits | RTX 2080 Ti, a day per model | Training cost |  | ● Standard (No inference cost.) |

</details>

## Verdict

At publication SLTS [[1]](#ref-1) set the best three-speaker TCD-TIMIT STOI, 0.606 on recorded references (Table 2) against 0.584 for VCA-GAN [[2]](#ref-2) (0.661 on self-re-timed references, Table 6); today Hegde et al. [later] match it at 0.61 [[3]](#ref-3). On GRID-4S no lead is shown: 0.757 holds only after a re-timing worth 0.054 to SLTS itself, and on recorded references it scores 0.703 against 0.738 [[4]](#ref-4) (different random splits)<!--calc-->. The changed component, training-only supervision (M02), is ahead by design for video-to-speech: 0 of 23 earlier systems correct the offset of their training pairs, those with synchronization objectives take recorded pairs as in sync [[2]](#ref-2) [[5]](#ref-5), and EMG decoders align predictions only across separate recordings (Appendix) [[6]](#ref-6). Against the label-matched SLTS without it, k-WER falls 41% on GRID-4S and w-WER 24% to 25% on TCD-TIMIT-LS and chemistry, yet most of the lead over VCA-GAN is the backbone's: chemistry aligned STOI is 0.659, 0.736 without it and 0.760 with it (Table 2)<!--calc-->. The evaluation (M12) is standard: aligned scoring is the DTW practice of EMG-to-speech, whose source warns against mixing aligned and unaligned scores [[7]](#ref-7), as Tables 5 to 7 do.

## Against the field, component by component

### M02 Training-only supervision: learned offset correction of training pairs

**Usual approach:** 21 of 23 earlier video-to-speech systems use the recorded audio as an aligned target with no synchronization objective, as Lip2Wav [[8]](#ref-8) and Mira et al. [[9]](#ref-9) do; 2 of 23 add an objective that treats same-timestamp recorded pairs as positives, VCA-GAN [[2]](#ref-2) and Varshney et al. [[5]](#ref-5) (Appendix). SLTS predicts a per-clip offset from lip and audio embeddings and shifts its output before the loss (§2.2, §3.3).

**State of the art:** No [concurrent] or [later] video-to-speech system corrects training offsets (Appendix). On Lip2Wav chemistry the best score on recorded references is RobustL2S (2023) [concurrent], 0.583 STOI [[10]](#ref-10), against SLTS's 0.757 on self-re-timed references (Table 7).

Aligning predictions to targets inside the loss is older than SLTS in EMG-to-speech: Gaddy and Klein first aligned silent EMG to vocalized targets by dynamic time warping refined with a partially trained model [[11]](#ref-11), then ran the warp between prediction and target at every step [[6]](#ref-6). Both apply it only across separate silent and vocalized recordings; for co-recorded vocalized pairs the 2021 model computes the loss "without any dynamic time warping" (§2.3). New in SLTS is a learned bounded shift per clip for co-recorded pairs. Against SLTS without the mechanism (Table 2), k-WER falls from 4.92% to 2.92% on GRID-4S (w-WER 15.33% to 12.83%), and w-WER from 50.40% to 38.06% on TCD-TIMIT-LS and from 33.03% to 24.69% on chemistry, relative drops of 41% (16%), 24% and 25%<!--calc-->; with 150 ms injected offsets (ICCV version) k-WER falls from 8.67% to 4.25%. Aligned STOI gains track the data offset: 0.753 to 0.761 on GRID-4S, 0.736 to 0.760 on chemistry, which lags about 80 ms (§4.1.2). Verdict: ahead by design for video-to-speech, repeated on three corpora.

### M12 Evaluation: time-aligned scoring and the comparison tables

**Usual approach:** All 23 earlier video-to-speech systems score STOI, ESTOI and MCD against the recorded reference (Appendix); Vougioukas et al. report a SyncNet offset beside the scores [[12]](#ref-12). SLTS keeps the best of 61 shifts within 300 ms by mel-spectrogram error before scoring (§4.3).

**State of the art:** On three-speaker TCD-TIMIT, Hegde et al. (2023) [later] reach 0.61 STOI on recorded references [[3]](#ref-3), above RobustL2S [concurrent], 0.596 [[10]](#ref-10), and level with SLTS's 0.606 (Table 2).

EMG-to-speech scoring already aligned output to reference by DTW before mel-cepstral distortion, and the same work calls comparing aligned with unaligned scores unfair [[7]](#ref-7). Tables 5 to 7 re-time only SLTS's test references, with its own offset predictions (§5.6). The yardstick is SLTS's own re-timing gain: 0.054 on GRID-4S (0.703 to 0.757) and 0.055 on TCD-TIMIT-LS (0.606 to 0.661)<!--calc-->. On GRID-4S the recorded-reference 0.703 is below Kim et al.'s 0.738 [[4]](#ref-4), and PESQ, which the authors call alignment-insensitive (§5.2), is below VCA-GAN's, 1.931 against 2.008 [[2]](#ref-2). On TCD-TIMIT-LS the lead over VCA-GAN survives on recorded references, 0.022<!--calc-->. Chemistry compares only after re-timing (0.215 recorded, 0.757 re-timed, against 0.566 for Hong et al. [[13]](#ref-13)), and on two of five Lip2Wav speakers (dl, eh) SLTS is level or behind, as the authors state (§5.6). Random 90/5/5 splits [[14]](#ref-14) also make test utterances differ across papers (§4.1.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID-4S, TCD-TIMIT, Lip2Wav video with audio | Speech video | – | standard |
| M02 Training-only supervision | Learned offset correction (DSM, SSM) | No sync objective (21) | – | ahead |
| M03 Training and adaptation | Per corpus, speaker one-hot | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech, audio muted | Overt speech | – | standard |
| M05 Sensors | Face crop, ResNet18 | Camera video | – | standard |
| M06 Processing and decoding | Conformer, joint UnivNet | Decoder plus vocoder | – | standard |
| M07 Lexicon and LM | Speaker identity at test | Speaker input or none | – | standard |
| M08 Output | 16 kHz waveform | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Self-re-timed references (Tables 5-7) | Recorded references | – | standard |
| M12 Evaluation | Time-aligned metrics, WER, MOS | No alignment (23) | – | standard |
| M13 Device and cost | RTX 2080 Ti, a day per model | Training cost | – | standard |

## Where the claims outrun the evidence

- The retrained VCA-GAN (70k-iteration cap, batch 24, §4.4) scores 0.688 STOI on GRID-4S (Table 2) against 0.724 in its paper [[2]](#ref-2), so Table 2 gaps to it partly measure that budget.
- DSM accuracy rests on agreement with the frontend (R² 0.862, 0.796, 0.982, Table 2), which measures the same model's output offset; against SyncNet R² is 0.383 to 0.704, the ICCV version drops the check, and the authors concede there is no ground-truth offset (§5.3).
- Without discriminators SLTS's naturalness MOS, 1.858, is below VCA-GAN's 2.042 (Table 4).

## What the field needs next

- M02: ablate DSM and SSM apart over repeated runs; measure offset error on GRID-4S-Async.
- M12: report recorded-reference and aligned scores for every row of Tables 5 to 7.
- M11: publish the GRID-4S and TCD-TIMIT-LS test lists.

## Questions for the authors

- What is the DSM's offset error on GRID-4S-Async?
- How many runs underlie each Table 2 row, and what is their spread?

## Appendix: literature search

Population for both topics: the 188 candidates of the video-to-speech topic tables, each with an include or exclude decision; 79 candidates included and merged by real title into 54 systems, regrouped at the target's first public date (arXiv v1, 2023-03): 23 prior (first public before 2022-09), 11 [concurrent] (2022-09 to 2023-09), 19 [later] and the target; 109 candidates excluded (42 face or lip motion generation, 25 audio input at test, 17 other sensors, 12 other tasks, 6 recognition only, 6 datasets, reviews or perception studies, 1 audio-visual coding). Four further prior systems have no source text in the collection and stay unclassified: three cited by the target (Hong et al. 2021 [[13]](#ref-13), Yadav et al. 2021, Saleem et al. 2022) and VisageSynTalk 2022, giving 27 prior systems, 23 classified. Known-item recall over the 10 video-to-speech systems the target cites that are in the collection: 1.0. Counts are keyword matches on the main text (reference list removed), every hit checked, unique studies.

- M02 audio-visual-synchronization-loss-video-to-speech. Inclusion rule: video-to-speech synthesizers compared by how training treats the timing between video and paired audio: no synchronization objective; an objective that takes the recorded pair as in sync; or estimating and correcting the training pair's offset inside the loss. Offsets measured only for evaluation do not count; lip-sync detectors and speech-to-lip generation are outside the population; versions once. Boundary of the verdict: EMG-to-speech decoders that align predictions to targets by DTW inside the loss [[11]](#ref-11) [[6]](#ref-6) do so only across separate silent and vocalized recordings and use co-recorded pairs unaligned, so the design counted is offset correction of co-recorded pairs, absent from every earlier decoder read. Counts: slot-filled 31 unique studies (M02); keyword matches 165 unique studies. Usual design at the target date: no synchronization objective, 21 of 23 (keyword matches, each checked); objective on recorded pairs 2 of 23; training-offset correction 0 of 23, 0 of 11 [concurrent], 0 of 19 [later]. Read in full: [[2]](#ref-2), [[5]](#ref-5), [[9]](#ref-9), [[8]](#ref-8), [[11]](#ref-11), [[6]](#ref-6), [[10]](#ref-10) [concurrent], target.
- M12 video-to-speech-output-evaluation. Inclusion rule: the same population compared by how STOI, ESTOI and MCD are computed, against the recorded reference as is or after aligning the output in time; PESQ's built-in delay compensation does not count. Counts: slot-filled 6,960 unique studies (M12); keyword matches 165 unique studies. Usual design at the target date: recorded reference without alignment, 23 of 23 (keyword matches; 5 alignment matches checked, 2 of them PESQ's internal alignment). Known-item recall over the same 10 cited systems: 1.0. Read in full: [[12]](#ref-12), [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8), [[10]](#ref-10) [concurrent], [[3]](#ref-3) [later], target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Niu, Z., Mak, B. “On the Audio-visual Synchronization for Lip-to-Speech Synthesis.” *2023 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 7809-7818. doi:[10.1109/ICCV51070.2023.00721](https://doi.org/10.1109/ICCV51070.2023.00721). arXiv:[2303.00502](https://arxiv.org/abs/2303.00502). Target. First public as arXiv v1 (2023-03-01); ICCV 2023 version adds GRID-4S-Async. [wiki: arxiv-2303.00502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00502/article.md) [wiki: cvf-niu23-slts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-niu23-slts/article.md) [wiki: cvf-niu23-slts-avsync](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-niu23-slts-avsync/article.md)
2. <a id="ref-2"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*, 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior; the target's retrained baseline (target ref. 14); contrastive synchronization learning. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
3. <a id="ref-3"></a>Hegde, S., Mukhopadhyay, R., Jawahar, C. V., Namboodiri, V. P. “Towards Accurate Lip-to-Speech Synthesis in-the-Wild.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 5523-5531. doi:[10.1145/3581783.3611787](https://doi.org/10.1145/3581783.3611787). arXiv:[2403.01087](https://arxiv.org/abs/2403.01087). Later; best TCD-TIMIT STOI on recorded references. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-accurate-lip-to-speech-synthesis-in-the-wild) [wiki: arxiv-2403.01087](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01087/article.md)
4. <a id="ref-4"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video.” *2021 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021, 296-306. doi:[10.1109/ICCV48922.2021.00036](https://doi.org/10.1109/ICCV48922.2021.00036). arXiv:[2204.01265](https://arxiv.org/abs/2204.01265). Prior; best earlier GRID four-speaker STOI in the target's Table 5 (target ref. 13). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video) [wiki: cvf-kim21-mabm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim21-mabm/article.md) [wiki: arxiv-2204.01265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01265/article.md)
5. <a id="ref-5"></a>Varshney, M., Yadav, R., Namboodiri, V. P., Hegde, R. M. “Learning Speaker-specific Lip-to-Speech Generation.” *2022 26th International Conference on Pattern Recognition (ICPR)*, 2022, 491-498. doi:[10.1109/ICPR56361.2022.9956600](https://doi.org/10.1109/ICPR56361.2022.9956600). arXiv:[2206.02050](https://arxiv.org/abs/2206.02050). Prior, not cited by the target; synchronization by deep metric learning on same-timestamp pairs. [wiki: arxiv-2206.02050](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.02050/article.md)
6. <a id="ref-6"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 2: Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior, EMG-to-speech; DTW between prediction and target inside the loss for silent EMG; co-recorded pairs used without alignment. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md)
7. <a id="ref-7"></a>Janke, M. “EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals.” *Karlsruhe Institute of Technology (KIT), doctoral dissertation*, 2016. <https://publikationen.bibliothek.kit.edu/1000054490> Prior, EMG-to-speech; DTW alignment of synthesized and reference speech before MCD. [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
8. <a id="ref-8"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *2020 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). Prior; Lip2Wav corpus and baseline (target ref. 21). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md)
9. <a id="ref-9"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-To-Speech Synthesis using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). Prior (target ref. 19); critics and reconstruction losses, no synchronization objective. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks) [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
10. <a id="ref-10"></a>Sahipjohn, N., Shah, N., Tambrahalli, V., Gandhi, V. “RobustL2S: Speaker-Specific Lip-to-Speech Synthesis exploiting Self-Supervised Representations.” *2023 Asia Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC)*, 2023, 1492-1499. doi:[10.1109/APSIPAASC58517.2023.10317357](https://doi.org/10.1109/APSIPAASC58517.2023.10317357). arXiv:[2307.01233](https://arxiv.org/abs/2307.01233). Concurrent; best TCD-TIMIT and Lip2Wav chemistry STOI on recorded references. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robustl2s-speaker-specific-lip-to-speech-synthesis-exploiting-self-supervised-representations) [wiki: arxiv-2307.01233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.01233/article.md)
11. <a id="ref-11"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Prior, EMG-to-speech; nearest earlier design for aligning training targets. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md)
12. <a id="ref-12"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). arXiv:[1906.06301](https://arxiv.org/abs/1906.06301). Prior (target ref. 27); reports SyncNet offset of generated speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
13. <a id="ref-13"></a>Hong, J., Kim, M., Park, S. J., Ro, Y. M. “Speech Reconstruction With Reminiscent Sound Via Visual Voice Memory.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 3654-3667. doi:[10.1109/TASLP.2021.3126925](https://doi.org/10.1109/TASLP.2021.3126925). Prior; best earlier Lip2Wav values in the target's Table 7 (target ref. 10); values as listed by the target.
14. <a id="ref-14"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). Prior (target ref. 17); source of the 90/5/5 GRID four-speaker split convention. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)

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
- [`components/M02/audio-visual-synchronization-loss-video-to-speech.csv`](../../components/M02/audio-visual-synchronization-loss-video-to-speech.csv): M02 topic "audio-visual-synchronization-loss-video-to-speech", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition](../av-cpl-continuous-pseudo-labeling-for-audio-visual-speech-recognition/) (2023). Well below the best LRS3 lip-reading result of its time (45.3% vs 23.1% WER); new in relabelling unlabelled video during training, but with no shown accuracy gain over offline labelling.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation](../av-transpeech-audio-visual-robust-speech-to-speech-translation/) (2023). First direct speech-to-speech translation from lip and audio-visual input (45.2 / 33.6 BLEU), since passed by AV2AV (50.9 / 41.4); low-resource gains rest on extra audio data and pre-training.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
