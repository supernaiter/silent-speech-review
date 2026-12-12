# End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module

Richard Rose, Olivier Siohan. Interspeech 2022, pp. 2828-2832. DOI: [10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). arXiv: [2204.00652](https://arxiv.org/abs/2204.00652)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced YouTube video, two utterances mixed with 1-5 s overlap | Voiced audio-visual corpora |  | ● Standard (Simulated overlap of single-talker recordings.) |
| M02 Teacher signal | A transcript per talker | Paired transcripts |  | ● Standard (Standard supervision.) |
| M03 Train / calibrate | 20k hours, half mixtures, half single-talker with a silent second face | Supervised training on simulated mixtures |  | ● Standard (Sec. 2.2 cites a two-pass training procedure that Sec. 2.1 does not describe.) |
| M04 Use-time act | Overt speech, two talkers, offline | Overt speech, offline |  | ● Standard (Two talkers only.) |
| M05 Sensing | Single-channel audio; one mouth track per face | Per-talker lip video |  | ● Standard (Face tracking done offline.) |
| M06 Decoding | Mask-based transducer decoded once per mouth track, audio attends over that track's frames | One pass per talker conditioned on its face | 8 of 10 | ● Standard (Recombines the group's 2021 mask model with per-face passes; 0.4-point gain over the rerun attention-weighted model, direct-input variant not rerun.) |
| M07 Runtime aids | Transducer prediction network; no external LM stated | Recognizer's own decoder |  | ● Standard (No language model stated.) |
| M08 Output | One transcript per mouth track; frame activity from attention weights | One transcript per queried face | 8 of 10 | ● Standard (Activity read-out extends Braga and Siohan 2021 from one transcribed talker to two; attribution not scored.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Pairwise YouTube mixtures; silent stretches filled with unsynchronized frames | Simulated mixtures of single-talker recordings |  | ● Standard (Filler frames define the silent faces used for activity scoring.) |
| M12 Evaluation | WER, one run each; two-talker scoring rule not stated | WER with a stated scoring rule |  | ✕ Not reported (Permutation or face-attributed matching not stated.) |
| M13 Hardware & limits | No cost figures | Cost figures where deployment is implied |  | ✕ Not reported (None given.) |

</details>

## Verdict

On the group's two-talker YouTube overlap test the visual context attention model reaches 14.1% WER against 14.5% for the group's 2021 audio-visual multi-talker design rebuilt with the same transformer encoders [[1]](#ref-1), [[2]](#ref-2), a 3% relative lead from one run each that this review counts as level with the best; the test set is unreleased (Sec. 3.2), so no later system can report on it. Most of the gain over the 2021 design, rerun here with LSTM encoders at 17.4%, is the encoder swap to 14.5%, with the attention module adding the last 0.4 points (Tables 1-2)<!--calc-->. Both changed components are standard: one decoding pass per mouth track ties transcripts to faces as 8 of the 10 earlier audio-visual recognizers of simultaneous talkers already did (Appendix), and frame-level selection of the speaking face from a recognizer's attention was measured by the same group in 2021 [[3]](#ref-3), uncited. The closest control is missing: the 2021 direct-input variant, an ideal case assuming error-free active speaker detection by its authors' account, also gives each channel one face and beat attention weighting, 16.2% against 17.2% on the 2021 test set with LSTM encoders [[2]](#ref-2); it is not rebuilt, so how much of the 0.4 points comes from per-face conditioning is unknown. The title claim, text assigned to the correct face, goes unscored in Secs. 3-4, which give no wrong-face rate and no rule for matching hypotheses to references.

## Against the field, component by component

### M06 Processing and decoding: attention over one mouth track per pass

**Usual approach:** of 10 earlier audio-visual recognizers of simultaneous talkers (Appendix), 8 run one pass per talker conditioned on its lips or location [[4]](#ref-4), [[5]](#ref-5), and 2 train one model on the mixture with a label sequence per talker [[2]](#ref-2), [[6]](#ref-6). The paper decodes the 2021 mask model once per mouth track, each audio frame attending over all frames of that track (Sec. 2.2).

**State of the art:** the test set is unreleased (Sec. 3.2), so the paper's 14.1% WER (2022) stands unchallenged. Later face-attributed work reports 27.9% face-attributed WER on two-utterance LRS3 mixtures (2026) [[7]](#ref-7) [later], not comparable.

In 2021 the direct-input variant, an oracle-assignment case on another test set, beat attention across faces by about 6% relative [[2]](#ref-2)<!--calc-->; VCAM also conditions each pass on one face (Sec. 1), so its 3% gain over the rerun attention model (Table 1) may come from per-face conditioning rather than attention across time. The encoder swap, about 16 percent relative by the authors' figure (Table 2), is about five times that gain<!--calc-->. Verdict: standard, a recombination of two earlier designs whose margin is not shown to exceed run-to-run spread.

### M08 Output: transcripts tied to faces, activity per frame

**Usual approach:** 8 of the 10 earlier systems return one transcript per queried face or location [[4]](#ref-4), [[5]](#ref-5), Wu et al. fix the output order by the lip streams [[6]](#ref-6), and only the group's 2021 model left transcripts unassigned [[2]](#ref-2) (Appendix). The addition is a per-face, per-frame activity score thresholded from attention: 95.8% mAP, 27.7% of frames overlapped (Sec. 4).

**State of the art:** nothing later on this test set; on LRS3 mixtures one model emits face tags and timestamps with the transcripts, 27.9% face-attributed WER (2026) [[7]](#ref-7) [later].

None of the 10 earlier recognizers scores per-face activity (Appendix), but the group found in 2020 that a recognizer's attention learns the speaking face [[8]](#ref-8), and Braga and Siohan measured that selection frame by frame, 0.88 top-1 accuracy with two face tracks when another utterance overlapped the target [[3]](#ref-3). The target extends this from one transcribed talker to two, with no reference detector; the authors call the task "far more constrained than other ASD tasks" (Sec. 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced YouTube video, two utterances mixed with 1-5 s overlap | Voiced audio-visual corpora | – | standard |
| M02 Training-only supervision | A transcript per talker | Paired transcripts | – | standard |
| M03 Training and adaptation | 20k hours, half mixtures, half single-talker with a silent second face | Supervised training on simulated mixtures | – | standard |
| M04 Use-time action | Overt speech, two talkers, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; one mouth track per face | Per-talker lip video | – | standard |
| M06 Processing and decoding | Mask-based transducer decoded once per mouth track, audio attends over that track's frames | One pass per talker conditioned on its face (8) | 14.1% WER, this paper, 2022; only result on this unreleased test set [[1]](#ref-1) | standard |
| M07 Lexicon and LM | Transducer prediction network; no external LM stated | Recognizer's own decoder | – | standard |
| M08 Output | One transcript per mouth track; frame activity from attention weights | One transcript per queried face (8) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Pairwise YouTube mixtures; silent stretches filled with unsynchronized frames | Simulated mixtures of single-talker recordings | – | standard |
| M12 Evaluation | WER, one run each; two-talker scoring rule not stated | WER with a stated scoring rule | – | not reported |
| M13 Device and cost | No cost figures | Cost figures where deployment is implied | – | not reported |

## Where the claims outrun the evidence

- **Credit for the module.** The abstract claims gains over "previously reported audio-only and audio-visual multi-talker ASR systems", which used LSTM encoders (Table 2); with matched encoders the gain is 0.4 points<!--calc-->.
- **Attribution unmeasured.** Tables 1-2 do not say whether hypotheses meet references by permutation, as in 2021 [[2]](#ref-2), or by face.
- **Activity on built video.** Silent stretches are repeated frames "not synchronized with the audio" (Sec. 3.1), so the 95.8% mAP, and the diarization claim of Sec. 5, can be earned by detecting asynchrony in constructed mixtures; no genuinely silent face is tested, as the authors partly concede (Sec. 4).
- **Inconsistency.** Sec. 2.2 cites a "two pass training procedure described in Section 2.1"; Sec. 2.1 has none.

## What the field needs next

- M06: VCAM against the direct-input variant with the same encoders, mouth tracks assigned without an oracle, and repeated runs.
- M08: face-attributed WER, a wrong-face rate, and a standard active speaker detector on the same frames.
- M11: recorded overlapped meetings with silent visible faces, as planned (Sec. 5).

## Questions for the authors

- Is the overlap WER scored by minimum permutation or against the decoded face's reference?
- What is the run-to-run spread of the 0.4-point gap?
- Are test speakers disjoint from the 20k training hours?

## Appendix: literature search

**M06, multi-talker-av-recognition-fusion-of-all-faces.** Inclusion rule: audio-visual speech recognizers whose test input contains two or more simultaneous talkers and that transcribe at least one of them as a named talker, with visual input from the talkers (lips, face position or identity), merged by real title, plus every decoder the target cites; classified by one pass per talker conditioned on that talker's face or location against one model trained on the mixture with a label sequence per talker; separation or enhancement scored only with an external recognizer, separation without transcription, recognition in non-speech noise, multi-person video with one talker at a time, audio-only multi-talker recognizers and datasets excluded. Counts: 101 unique studies with keyword matches in titles or main text (reference lists removed), every one with an include or exclude decision. Dated against 2022-04 (arXiv v1; prior up to 2021-09, [concurrent] 2021-10 to 2022-10): 10 included studies are prior, 1 [concurrent] [[9]](#ref-9), 10 [later]. Usual design before the target: per-talker recognition, 8 of 10 (pattern match, all matches classified; 7 conditioned on lips, 1 on face location and identity); joint model over the mixture, 2 of 10 [[2]](#ref-2), [[6]](#ref-6). Read at the matching passage: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5) (prior); [[7]](#ref-7) (later, other data). The target's 28 references were decided in full: its four overlapped-speech audio-visual recognizers are included; audio-only multi-talker recognizers, single-talker audio-visual recognizers, separation work, datasets and the active speaker dataset are excluded. Known-item recall: 1.0 (4 of 4 cited recognizers with a record in the collection).

**M08, multi-talker-av-recognition-face-attributed-output.** Inclusion rule: the M06 population for this target, classified by how each transcript is tied to a talker (queried face or location, output order fixed by the face streams, or minimum-permutation scoring without a face) and by whether the recognizer also reports frame-level activity per face; active speaker detection without transcription and multi-person video with one talker at a time excluded and named when they decide a verdict. Counts: 101 unique studies with keyword matches, as above. Usual design before the target: one transcript per queried face or location, 8 of 10 (pattern match); output order fixed by lip streams, 1 of 10; permutation-scored without a face, 1 of 10; frame-level activity per face from the recognizer, 0 of 10. Main-text keyword check over the whole collection (active speaker, speaker detection, speaking face or speaker selection terms with overlap and recognition terms): 261 records, 165 dated up to 2022 or undated, each decided; the recognizers among them are the group's 2021 paper, single-talker recognizers that use speaking-face selection for data curation, and one multi-person recognizer with one talker at a time [concurrent]; none scores activity of two transcribed talkers. Outside the population, read at Sec. 1, Sec. 3.1 and Table 1: [[3]](#ref-3) (prior), whose Sec. 1 credits the finding to [[8]](#ref-8) (prior). Known-item recall: 1.0, as above.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Proc. Interspeech*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). arXiv:[2204.00652](https://arxiv.org/abs/2204.00652). Target. [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md) [wiki: isca-rose22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22_interspeech/article.md)
2. <a id="ref-2"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-end audio-visual speech recognition for overlapping speech.” *Proc. Interspeech*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Prior; same group, the design the target extends. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-for-overlapping-speech) [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
3. <a id="ref-3"></a>Braga, O., Siohan, O. “A Closer Look at Audio-Visual Multi-Person Speech Recognition and Active Speaker Selection.” *Proc. IEEE ICASSP*, 2021, 6863-6867. doi:[10.1109/ICASSP39728.2021.9414160](https://doi.org/10.1109/ICASSP39728.2021.9414160). arXiv:[2205.05684](https://arxiv.org/abs/2205.05684). Prior; same group, frame-level face selection from the recognizer's attention, one transcribed talker.
4. <a id="ref-4"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Proc. Interspeech*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). Prior; one transcript per queried face. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-targeted-audio-visual-models-for-speech-recognition-in-cocktail-party-environments) [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
5. <a id="ref-5"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; one transcript per queried face. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
6. <a id="ref-6"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Proc. Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Prior; joint model, output order fixed by the lip streams. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-multi-talker-speech-recognition-in-a-cocktail-party) [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
7. <a id="ref-7"></a>Makishima, N., Yamada, S., Yamane, T., Ihori, M., Tanaka, T., Suzuki, S., et al. “Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants.” *Proc. Interspeech*, 2026, 6229-6233. doi:[10.21437/Interspeech.2026-1592](https://doi.org/10.21437/Interspeech.2026-1592). Later; face-tagged transcripts with timestamps on LRS3 mixtures. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-audio-visual-modeling-to-recognize-which-face-spoke-when-and-what-in-scenarios-with-on-and-o) [wiki: isca-makishima26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima26b_interspeech/article.md)
8. <a id="ref-8"></a>Braga, O., Makino, T., Siohan, O., Liao, H. “End-to-End Multi-Person Audio/Visual Automatic Speech Recognition.” *Proc. IEEE ICASSP*, 2020, 6994-6998. doi:[10.1109/ICASSP40776.2020.9053974](https://doi.org/10.1109/ICASSP40776.2020.9053974). Prior; same group, attention over several face tracks learns the speaking face, one talker at a time; cited through Braga and Siohan 2021.
9. <a id="ref-9"></a>Li, G., Yu, J., Deng, J., Liu, X., Meng, H. “Audio-Visual Multi-Channel Speech Separation, Dereverberation and Recognition.” *Proc. IEEE ICASSP*, 2022, 6042-6046. doi:[10.1109/ICASSP43922.2022.9747237](https://doi.org/10.1109/ICASSP43922.2022.9747237). arXiv:[2204.01977](https://arxiv.org/abs/2204.01977). Concurrent; one transcript per queried face. [concurrent] [wiki: arxiv-2204.01977](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01977/article.md)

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
- [`components/M08/multi-talker-av-recognition-face-attributed-output.csv`](../../components/M08/multi-talker-av-recognition-face-attributed-output.csv): M08 topic "multi-talker-av-recognition-face-attributed-output", every candidate paper with its decision (3271 slot-filled, 101 pattern match, usual design in 6, 7 read in full)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Lip-Reading Open Cloud-Based Speech Architecture](../end-to-end-lip-reading-open-cloud-based-speech-architecture/) (2022). No shared benchmark: 90-95% word accuracy on its own 20-command kiosk test vs 75-94% for the cloud recogniser alone; its audio baseline is not limited to the 20 words, so the lip gain is not isolated.
- [End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC](../end-to-end-sentence-level-multi-view-lipreading-architecture-with-spatial-attention-module-integrate/) (2022). Claims the best OuluVS2 ten-phrase result, but its 97.55% is a character-level score set against earlier phrase accuracies (best 93.6% frontal); every new block had a lip-reading precedent.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
