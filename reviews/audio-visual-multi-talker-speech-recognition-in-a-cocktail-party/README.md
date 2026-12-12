# Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party

Yifei Wu, Chenda Li, Song Yang, Zhongqin Wu, Yanmin Qian. Interspeech 2021, pp. 3021-3025. DOI: [10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video (LRS2 BBC broadcasts) summed into two-talker overlaps | Voiced audio-visual corpora |  | ● Standard (Simulated overlaps of single-talker recordings.) |
| M02 Teacher signal | Transcripts of both talkers; visual front end from a lip-reading model trained on LRW words | Paired transcripts; pretrained lip front end |  | ● Standard (Word-labelled front end the baseline lacks.) |
| M03 Train / calibrate | Joint CTC/attention; permutation-invariant training only for audio-only encoders | Permutation-invariant training for multi-talker output |  | ● Standard (Dropping it follows from the fusion design (M06).) |
| M04 Use-time act | Overt speech, two fully overlapping talkers, offline | Overt speech, offline |  | ● Standard (–) |
| M05 Sensing | Single-channel audio; one mouth crop per talker at 25 fps | Per-talker lip video with single- or multi-channel audio |  | ● Standard (–) |
| M06 Decoding | Audio queries every talker's lip features inside one encoder; dual-attention or dual-decoder variants | One target face per pass, with or without a separation stage | 5 of 5 | ▲ Ahead (0 of 5 prior recognizers; fusion from separation [@ephrat2018looking] [@li2020listen]; concurrent [@rose2021overlapping].) |
| M07 Runtime aids | RNN language model trained on the training transcripts | External language model in decoding |  | ● Standard (–) |
| M08 Output | One transcript per talker, output order fixed by the face streams | One transcript per queried target face |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Two LRS2 utterances summed at -10 to 10 dB; no noise or reverberation | Simulated mixtures of benchmark recordings |  | ● Standard (–) |
| M12 Evaluation | CER and WER, fixed and minimum permutation, own mixtures, one run each | WER on simulated mixtures |  | ● Standard (No released mixture list.) |
| M13 Hardware & limits | No parameter counts; Concat at 768 dimensions against 256 | Model size stated where architectures are compared |  | ✕ Not reported (–) |

</details>

## Verdict

The headline 9.10% WER on two-talker LRS2 mixtures [[1]](#ref-1) had no matched comparator at publication: the best earlier LRS2 overlap result, 10.31% averaged over -5 to 10 dB with one target face and a hybrid recognizer [[2]](#ref-2), comes from differently prepared mixtures, as the authors note (Sec. 4.3), and none of the 12 later overlapped-speech systems in the Appendix reports on these mixtures. The one changed component is the fusion: a single encoder takes the mixture and every talker's lip stream, so the faces fix the output order, an idea carried over from separation [[3]](#ref-3) [[4]](#ref-4); none of the 5 earlier audio-visual recognizers of overlapped speech transcribed this way (Appendix), so the component is ahead as a first demonstration in recognition, level with Rose et al. [[5]](#ref-5) [concurrent]. Against its own audio-only baseline the gain holds even under the permutation-minimised score: 17.49% to 9.10% WER, a 48% relative reduction<!--calc-->. Decoder-side fusion helps by 0.4 points at best and hurts by up to 1.4 (Table 1)<!--calc-->. The strongest confound is that the audio-visual models also receive a front end trained on word-labelled LRW video (Sec. 4.1), absent from the baseline, and no shuffled-face control separates lip content from the face-order cue.

## Against the field, component by component

### M06 Fusion: one encoder over the mixture and all lip streams

**Usual approach:** all 5 earlier audio-visual recognizers of overlapped speech work on one target face per pass (Appendix): Barker and Shao match masker fragments against "the target video features" [[6]](#ref-6), Chao et al. feed "the mouth ROI images of the target speaker" to a hybrid recognizer [[7]](#ref-7), Yu et al. gate the audio with the target face [[2]](#ref-2), and their multi-channel system steers separation with "the lip region of the target speaker" [[8]](#ref-8), also in its journal extension [[9]](#ref-9). The paper instead lets audio frames query every talker's lip stream inside the speaker-differentiating encoder (Query Vision, Sec. 3.1) and trains with the label order fixed by the faces (Sec. 4.2).

**State of the art:** no later system reports on these mixtures. Of the 12 later overlapped-speech audio-visual recognizers (Appendix), 2 keep one encoder over the mixture and all faces, first Makishima et al. in 2025 [[10]](#ref-10) [later]; the rest still separate or decode per target face, as in Rose and Siohan's 2022 pass per mouth track [[11]](#ref-11) [later].

With vision only in the decoder and permutation-invariant training kept, WER moves from 17.49% to 17.20% (Table 1). With vision in the encoder, fixed-order and minimum-permutation scores agree (Concat 15.49% and 15.48%; Query Vision 9.47% for both), so the faces resolve which output belongs to whom. Query Vision beats concatenation by 6.0 points<!--calc-->, although concatenation runs at 768 dimensions against 256 (Sec. 4.2). Face-ordered outputs from all faces in one network came from separation: Ephrat et al. output "a separate mask for each speaker" [[3]](#ref-3), and the same group's separator computes "MA, MB = Net(|Y|, VA, VB)" [[4]](#ref-4). What is new is a recognizer built this way (Appendix); separation is scored on signals, not transcripts. Rose et al. claim "the paper is the ﬁrst to present techniques for exploiting both audio and visual features for decoding overlapping utterances from multiple speakers" [[5]](#ref-5) [concurrent], which [[6]](#ref-6), [[7]](#ref-7) and [[2]](#ref-2) predate. Ahead as a first demonstration: 0 of 5 prior recognizers transcribe with all faces in one encoder, shown on one dataset without repeated runs. The dual-attention decoder is from Afouras et al. [[12]](#ref-12).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video (LRS2 BBC broadcasts) summed into two-talker overlaps | Voiced audio-visual corpora | – | standard |
| M02 Training-only supervision | Transcripts of both talkers; visual front end from a lip-reading model trained on LRW words | Paired transcripts; pretrained lip front end | – | standard |
| M03 Training and adaptation | Joint CTC/attention; permutation-invariant training only for audio-only encoders | Permutation-invariant training for multi-talker output | – | standard |
| M04 Use-time action | Overt speech, two fully overlapping talkers, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; one mouth crop per talker at 25 fps | Per-talker lip video with single- or multi-channel audio | – | standard |
| M06 Processing and decoding | Audio queries every talker's lip features inside one encoder; dual-attention or dual-decoder variants | One target face per pass, with or without a separation stage (5) | – | ahead |
| M07 Lexicon and LM | RNN language model trained on the training transcripts | External language model in decoding | – | standard |
| M08 Output | One transcript per talker, output order fixed by the face streams | One transcript per queried target face | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Two LRS2 utterances summed at -10 to 10 dB; no noise or reverberation | Simulated mixtures of benchmark recordings | – | standard |
| M12 Evaluation | CER and WER, fixed and minimum permutation, own mixtures, one run each | WER on simulated mixtures | – | standard |
| M13 Device and cost | No parameter counts; Concat at 768 dimensions against 256 | Model size stated where architectures are compared | – | not reported |

## Where the claims outrun the evidence

- The "almost ∼50.0%" reduction (Abstract) also buys an LRW-trained front end (Sec. 4.1) and an extra visual encoder. With no shuffled- or missing-face run, the share owed to lip content is unknown; the decoder-only rows put it near 0.3 points<!--calc-->.
- The abstract invokes "noise and reverberation", yet each mixture is two clean utterances summed at -10 to 10 dB (Sec. 4.1).
- The ranking of Dual Decoder over Dual Attention reverses with the Concat encoder (16.30% against 16.84%), and the gaps run from 0.1 to 0.6 points with no spread reported<!--calc-->; the authors offer their explanation only as a possibility (Sec. 4.3).

## What the field needs next

- M06: shuffled, frozen and missing faces on the same mixtures, to split the face-order cue from lip content.
- M11: mixtures with noise, reverberation, partial overlap and silent on-screen faces.
- M12: repeated runs and a released mixture list.

## Questions for the authors

- How many test mixtures and speakers are there, and are both utterances drawn from the LRS2 test set?
- What is the WER per level difference, at -10 dB against +10 dB?
- What are the parameter counts per configuration, and is the LRW front end frozen?
- What is the clean single-talker LRS2 WER of the back end?

## Appendix: literature search

M06 / multi-talker-av-recognition-fusion-of-all-faces. Inclusion rule: audio-visual speech recognizers whose test input contains two or more simultaneously transcribed talkers and whose transcripts are tied to talkers, merged by real title, plus every decoder the target cites; separation without transcription, diarization, active speaker detection, single-target systems that treat interfering speech as noise, synthesis, datasets, perception studies and audio-only systems are excluded. Counts: 7,403 slot-filled unique studies at M06; 101 unique candidate studies by pattern match over all titles and main texts, every one decided. Dated for this target (first public 2021-08; prior before 2021-03): 5 prior, 1 [concurrent], 12 [later]. Usual design at the time: one target face per pass, 5 of 5 prior (pattern match; target-face features without separation 3, separation conditioned on one face 2); joint encoder over the mixture and all lip streams 0 of 5. Two prior recognizers lack the title terms: Barker and Shao 2007 [[6]](#ref-6) and the 2020-11 journal extension of the multi-channel system [[9]](#ref-9), a distinct report with no source text in the collection; recognizer terms include speech fragment decoding, target speaker and masker. All-face fusion with face-ordered outputs in separation, outside the recognizer boundary: [[3]](#ref-3), [[4]](#ref-4) (same group). Later: joint encoder over the mixture and all faces 2 of 12. Target reference list: all 37 entries decided, 1 included [[2]](#ref-2); the same group's earlier audio-visual separation work and its audio-only baseline lineage are excluded as non-recognizers or audio-only. Papers read: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5), [[11]](#ref-11). Known-item recall 1.0 (1 of 1 cited overlapped-speech recognizer found).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party.” *Interspeech 2021*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Target. [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md) [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md)
2. <a id="ref-2"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; cited by the target as [31]; best earlier LRS2 overlap result; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
3. <a id="ref-3"></a>Ephrat, A., Mosseri, I., Lang, O., Dekel, T., Wilson, K., Hassidim, A., et al. “Looking to Listen at the Cocktail Party: A Speaker-Independent Audio-Visual Model for Speech Separation.” *ACM Transactions on Graphics*, 2018, 37(4), 1-11. doi:[10.1145/3197517.3201357](https://doi.org/10.1145/3197517.3201357). arXiv:[1804.03619](https://arxiv.org/abs/1804.03619). Prior; cited by the target as [29]; separation with every detected face. [wiki: arxiv-1804.03619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1804.03619/article.md)
4. <a id="ref-4"></a>Li, C., Qian, Y. “Listen, Watch and Understand at the Cocktail Party: Audio-Visual-Contextual Speech Separation.” *Interspeech 2020*, 2020, 1426-1430. doi:[10.21437/Interspeech.2020-2028](https://doi.org/10.21437/Interspeech.2020-2028). Prior; same group; separation with both talkers' lip streams in one network. [wiki: isca-li20q-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li20q-cocktail/article.md)
5. <a id="ref-5"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-End Audio-Visual Speech Recognition for Overlapping Speech.” *Interspeech 2021*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Concurrent; same conference; all mouth tracks as input to a multi-talker RNN-T. [concurrent] [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
6. <a id="ref-6"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *International Conference on Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; target-talker recognition against one masker with the target's video. [wiki: isca-barker07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07_avsp/article.md) [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
7. <a id="ref-7"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). arXiv:[1906.05962](https://arxiv.org/abs/1906.05962). Prior; deciding prior for M06; not cited by the target. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
8. <a id="ref-8"></a>Yu, J., Wu, B., Gu, R., Zhang, S., Chen, L., Xu, Y., et al. “Audio-Visual Multi-Channel Recognition of Overlapped Speech.” *Interspeech 2020*, 2020, 3496-3500. doi:[10.21437/Interspeech.2020-2346](https://doi.org/10.21437/Interspeech.2020-2346). arXiv:[2005.08571](https://arxiv.org/abs/2005.08571). Prior; deciding prior for M06; not cited by the target. [wiki: arxiv-2005.08571](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08571/article.md) [wiki: isca-yu20f-avmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f-avmc/article.md) [wiki: isca-yu20f_avmcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f_avmcs/article.md)
9. <a id="ref-9"></a>Yu, J., Zhang, S., Wu, B., Liu, S., Hu, S., Geng, M., et al. “Audio-Visual Multi-Channel Integration and Recognition of Overlapped Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2067-2082. doi:[10.1109/TASLP.2021.3078883](https://doi.org/10.1109/TASLP.2021.3078883). arXiv:[2011.07755](https://arxiv.org/abs/2011.07755). Prior; journal extension of the multi-channel system; one target face.
10. <a id="ref-10"></a>Makishima, N., Kawata, N., Yamane, T., Ihori, M., Tanaka, T., Suzuki, S., et al. “Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video.” *Interspeech 2025*, 2025, 1838-1842. doi:[10.21437/Interspeech.2025-451](https://doi.org/10.21437/Interspeech.2025-451). Later; one encoder over the mixture and all faces. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-audio-visual-modeling-for-recognizing-which-face-spoke-when-and-what-in-multi-talker-overlap) [wiki: isca-makishima25b-unifiedav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima25b-unifiedav/article.md) [wiki: isca-makishima25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima25b_interspeech/article.md)
11. <a id="ref-11"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Interspeech 2022*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). Later; one decoding pass per mouth track. [later] [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md) [wiki: isca-rose22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22_interspeech/article.md)
12. <a id="ref-12"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior (online 2018); source of the dual-attention decoder; cited by the target as [24]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)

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
- [`components/M06/multi-talker-av-recognition-fusion-of-all-faces.csv`](../../components/M06/multi-talker-av-recognition-fusion-of-all-faces.csv): M06 topic "multi-talker-av-recognition-fusion-of-all-faces", every candidate paper with its decision (7403 slot-filled, 101 pattern match, usual design in 6, 4 read in full)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.
- [Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement](../correlating-subword-articulation-with-lip-shapes-for-embedding-aware-audio-visual-speech-enhancement/) (2021). No shared test exists; over its own word-level lip-reading baseline the audio-visual embedding adds 0.13 PESQ at -5 dB. Its place labels and fusion had precursors; the early-fusion test is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
