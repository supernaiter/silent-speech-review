# Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments

Hengshun Zhou, Jun Du, Hang Chen, Zijun Jing, Shifu Xiong, Chin-Hui Lee. Interspeech, 2021. [doi:10.21437/Interspeech.2021-592](https://doi.org/10.21437/Interspeech.2021-592)

## Verdict

The headline, 95.73% frame accuracy and 99.16% AUC on an in-house 6-hour car test set against 94.74% and 98.85% for the authors' own audio-only detector [[1]](#ref-1), has no shared measure with the field at publication or today: no other system reports on this set, and the earlier audio-visual detectors report on public corpora such as CRSS-4ENGLISH-14 (87.2% F-score on noisy tablet data) [[2]](#ref-2). The paper changes two components, fusion (M06) and training-only supervision (M02), and both are standard. Factorized bilinear pooling is new among the 13 earlier audio-visual detectors (Appendix), but it was borrowed from visual question answering [[3]](#ref-3) and lifts accuracy over concatenation by 0.55 points on one test set with no run spread<!--calc-->. The teacher-student loss, cross entropy plus KL divergence to an audio-only teacher, is the loss Afouras et al. used for lip reading [[4]](#ref-4); it adds 0.19 and 0.07 accuracy points (Table 2)<!--calc-->. The 24.15% CER reduction is almost entirely removed insertions, and the KL-only baseline it is compared against ends 6.71 points below its own teacher, which says more about the re-implementation than about the method<!--calc-->.

## Against the field, component by component

### M06 Fusion: factorized bilinear pooling of audio and lip encodings

**Usual approach:** Of the 13 earlier audio-visual detectors (Appendix), 9 combine unimodal decisions (logical rules, boosting, Bayesian networks) and 5 concatenate features or hidden states, as in the bimodal RNN of Tao and Busso [[2]](#ref-2); the nearest multiplicative design is a product of per-modality kernels [[5]](#ref-5). The paper replaces concatenation, its baseline from AVA Active Speaker [[6]](#ref-6), with factorized bilinear pooling.

**State of the art:** No detector reports on the in-house car set, so there is no gap to state; the closest read public result (2018) is 87.2% F-score on noisy tablet recordings of CRSS-4ENGLISH-14 [[2]](#ref-2), a different corpus.

None of the 13 earlier detectors uses bilinear pooling (Appendix); the [concurrent] fusion of Hou et al. uses attention [[7]](#ref-7). The gain is small: FBP over concatenation is 0.55 accuracy points (95.54% vs 94.99%) and 0.06 AUC points, about 11% fewer frame errors<!--calc-->. It repeats with teacher-student training (95.73% vs 95.06%) and in CER (18.00% vs 18.71%), on one in-house test set with no significance test, which Tao and Busso apply to gaps of this size [[2]](#ref-2). Verdict: standard; a design new to the task, shown once.

### M02 Training-only supervision: KL distillation from a 60,000-hour audio teacher

**Usual approach:** None of the 13 earlier audio-visual detectors trains against a teacher; all use frame labels only (Appendix). Outside detection, audio-teacher distillation into visual or audio-visual students was established: Li et al. for audio-visual recognition [[8]](#ref-8) and Afouras et al., who weight a supervised loss against KL to the teacher posteriors exactly as Eq. 6 does [[4]](#ref-4).

**State of the art:** As of 2021 and today no detector reports a distilled result on a shared set; TS-FBP (95.73%) is 0.19 points above FBP without the teacher term<!--calc-->.

The transfer of the 60,000-hour teacher is counted twice. Sec. 2.2 says the student's audio stream "initially copies from the teacher model", so the non-distilled Concat and FBP students already start from the teacher, and the KL term adds 0.07 (Concat) and 0.19 (FBP) accuracy points<!--calc-->. The comparison with Li et al. rests on a re-implementation at 88.03% accuracy and 92.48% AUC, below the video-only detector (88.59%) and 6.71 points below its own teacher<!--calc-->, whereas Afouras et al. report that in Li et al.'s setting the audio-visual student surpasses its teacher [[4]](#ref-4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in TV, phone and car recordings | Voiced speech | – | standard |
| M02 Training-only supervision | CE plus KL to a frozen 60,000 h audio-only teacher (weight 0.7) | Frame labels only; no teacher in 13 of 13 (13) | – | standard |
| M03 Training and adaptation | 520 h in-house audio-visual data; audio stream copied from the teacher | Supervised training on labelled frames | – | standard |
| M04 Use-time action | Voiced speech in realistic noise | Voiced speech with noise | – | standard |
| M05 Sensors | One microphone plus 64x64 grayscale lip crop | Microphone plus face or lip camera | – | standard |
| M06 Processing and decoding | Factorized bilinear pooling of audio and lip encodings | Decision-level combination, 9 of 13 (9) | – | standard |
| M07 Lexicon and LM | None for detection; 3-gram LM in the downstream recogniser | None | – | standard |
| M08 Output | Frame speech/non-speech posteriors; segments for a Mandarin recogniser | Frame decisions | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | In-house 6 h car test set | Public or in-house corpus with stated labels | – | not reported |
| M12 Evaluation | One value per system and metric | One value per system | – | standard |
| M13 Device and cost | Lightness claimed, no compute figure | Not measured | – | not reported |

## Where the claims outrun the evidence

- "Consistent and significant improvements over other state-of-the-art techniques" (Abstract): no earlier audio-visual detector [[2]](#ref-2), [[5]](#ref-5) is run; the comparators are the authors' own concatenation and a KL-only baseline taken from recognition, and no significance test is given (Secs. 3.2-3.3).
- The 24.15% CER reduction (Table 3) is a segmentation effect: insertions fall from 6.90% to 1.54% while deletions rise from 6.26% to 7.30%, so 5.36 of the 5.44 points come from rejecting non-target sound<!--calc-->. The KL-only baseline gives 22.49% CER, level with the audio teacher's 22.53%, despite frame accuracy 6.71 points lower, so the frame metrics and the downstream result disagree for that row<!--calc-->.
- The target-lip robustness argument (Sec. 3.3) rests on one utterance (Fig. 4); non-speech lip motion, which Tao and Busso score on 7,397 frames [[2]](#ref-2), is not tested.

## What the field needs next

- M06: bilinear pooling against concatenation and attention fusion on a public audio-visual detection corpus, with repeated runs and a significance test.
- M02: the KL term against a student initialised from the teacher without it, and against a teacher-free student trained from scratch, to separate the two transfers.
- M11: a test set with stated reference-label provenance, speaker split and noise conditions, beyond the car domain.

## Questions for the authors

- How were the frame-level speech/non-speech reference labels for training and testing produced?
- Does the student's audio stream copy the teacher's weights or only its structure?
- How many speakers are in the car test set, are any in training, and which threshold sets accuracy, precision and recall?

## Appendix: literature search

- M06, audio-visual-speech-activity-fusion. Inclusion rule: audio-visual speech-activity detectors, systems that output speech/non-speech or active-speaker decisions from a microphone signal and face or lip video together; visual-only, audio-only and non-camera detectors, recognisers, enhancement and separation systems, datasets, toolkits, challenge descriptions, perception studies and surveys removed; versions merged by title; target excluded; audio-visual detectors the target cites added. Dated against 2021-08: prior before 2021-02, [concurrent] 2021-02 to 2022-02, [later] after. Counts: 7,345 unique studies slot-filled for M06; 72 unique studies pattern match on speech-activity wording with camera input, plus 2 keyword matches from the whole collection; after the filter 17 detectors: prior 13, [concurrent] 2 [[7]](#ref-7), [later] 2. Prior fusion designs (13, 0 unclassified): decision-level combination 9, feature or hidden-state concatenation 5 (2 also decision-level), kernel product 1 [[5]](#ref-5), bilinear pooling 0. Three more audio-visual detectors cited by the target lie outside the collection: diffusion-map kernels (Dov et al. 2015), SNR-dependent weights (Buchbinder et al. 2017) and concatenation [[6]](#ref-6). Main-text bilinear keyword matches: 3 among the candidates (target versions and an emotion recogniser), 2 in the whole-collection recall sample (an emotion recogniser and a keyword spotter); none is an audio-visual detector. Read: [[2]](#ref-2) (reference result and prior), [[5]](#ref-5) (prior). Known-item recall 1.0 (8 audio-visual detectors).
- M02, audio-teacher-distillation-for-speech-activity-detection. Inclusion rule: the same 17-detector population (13 prior), labelled for training against a separately trained audio-only teacher (teacher-student training, knowledge distillation, KL divergence to teacher posteriors); initialisation from a pre-trained audio network without a teacher loss does not count. Counts: 31 unique studies slot-filled for M02; 72 unique studies pattern match (same population pattern); teacher or distillation keyword matches 6 among the candidates (target versions and excluded non-detectors), and 16 in the whole-collection recall sample, none a detector trained against a teacher. Prior designs: teacher-student 0 of 13, frame labels only 13 of 13, 0 unclassified. Nearest designs outside the population: audio-teacher distillation for audio-visual recognition [[8]](#ref-8) and for lip reading [[4]](#ref-4). Read: [[4]](#ref-4), [[2]](#ref-2) (prior). Known-item recall 1.0 (8 audio-visual detectors).

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect.bib](audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect.bib).

1. <a id="ref-1"></a>Zhou, H., Du, J., Chen, H., Jing, Z., Xiong, S., Lee, C. “Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments.” *Interspeech*, 2021. doi:[10.21437/Interspeech.2021-592](https://doi.org/10.21437/Interspeech.2021-592). Target. Interspeech 2021, pp. 341-345. [wiki: isca-zhou21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhou21_interspeech/article.md) [wiki: isca-zhou21-cmts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhou21-cmts/article.md)
2. <a id="ref-2"></a>Tao, F., Busso, C. “Audiovisual Speech Activity Detection with Advanced Long Short-Term Memory.” *Interspeech*, 2018. doi:[10.21437/Interspeech.2018-2490](https://doi.org/10.21437/Interspeech.2018-2490). Prior; bimodal RNN with concatenated modality states; z-tested differences. [wiki: isca-tao18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao18_interspeech/article.md) [wiki: isca-tao18-advlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao18-advlstm/article.md) [wiki: isca-tao18_avsad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao18_avsad/article.md)
3. <a id="ref-3"></a>Yu, Z., Yu, J., Fan, J., Tao, D. “Multi-modal Factorized Bilinear Pooling with Co-attention Learning for Visual Question Answering.” *IEEE International Conference on Computer Vision (ICCV)*, 2017. doi:[10.1109/ICCV.2017.202](https://doi.org/10.1109/ICCV.2017.202). Prior; source of the factorized bilinear pooling layer (target reference [33]).
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior; supervised loss plus KL to an audio-only ASR teacher. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
5. <a id="ref-5"></a>Dov, D., Talmon, R., Cohen, I. “Kernel-Based Sensor Fusion With Application to Audio-Visual Voice Activity Detection.” *IEEE Transactions on Signal Processing*, 2016. doi:[10.1109/TSP.2016.2605068](https://doi.org/10.1109/TSP.2016.2605068). arXiv:[1604.02946](https://arxiv.org/abs/1604.02946). Prior; product of per-modality kernels. [wiki: arxiv-1604.02946](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1604.02946/article.md)
6. <a id="ref-6"></a>Roth, J., Chaudhuri, S., Klejch, O., Marvin, R., Gallagher, A., Kaver, L., et al. “AVA Active Speaker: An Audio-Visual Dataset for Active Speaker Detection.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9053900](https://doi.org/10.1109/ICASSP40776.2020.9053900). Prior; the target's reference [30], source of its concatenation baseline.
7. <a id="ref-7"></a>Hou, Y., Yu, Z., Liang, X., Du, X., Zhu, B., Ma, Z., et al. “Attention-based cross-modal fusion for audio-visual voice activity detection in musical video streams.” *Interspeech*, 2021. doi:[10.21437/Interspeech.2021-37](https://doi.org/10.21437/Interspeech.2021-37). [concurrent]; attention-based audio-visual fusion for voice activity detection. [concurrent] [wiki: isca-hou21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hou21_interspeech/article.md) [wiki: isca-hou21-avvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hou21-avvad/article.md)
8. <a id="ref-8"></a>Li, W., Wang, S., Lei, M., Siniscalchi, S. M., Lee, C. “Improving Audio-visual Speech Recognition Performance with Cross-modal Student-teacher Training.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019. doi:[10.1109/ICASSP.2019.8682868](https://doi.org/10.1109/ICASSP.2019.8682868). Prior; the target's reference [28], re-implemented as its TS baseline.
