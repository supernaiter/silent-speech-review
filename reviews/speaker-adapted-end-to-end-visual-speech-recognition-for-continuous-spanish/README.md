# Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish

David Gimeno-Gómez and Carlos-D. Martínez-Hinarejos. Proc. IberSPEECH 2022, 41-45 (2022). [DOI](https://doi.org/10.21437/IberSPEECH.2022-9) · [arXiv:2311.12480](https://arxiv.org/abs/2311.12480)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Spanish, TV newscasts (LIP-RTVE) | Voiced speech video corpora |  | ● Standard (No new recording.) |
| M02 Teacher signal | Character transcripts | Text transcripts |  | ● Standard (As in the released model.) |
| M03 Train / calibrate | Released model fine-tuned on all speakers, then per speaker | No speaker adaptation, of 327 earlier lip readers | 300 of 327 | ● Standard (Two-step design as in Potamianos and Neti 2003 [@potamianos2003challenging].) |
| M04 Use-time act | Voiced speech, video only | Voiced speech |  | ● Standard (As in the field.) |
| M05 Sensing | Broadcast video, 96x96 grayscale mouth and jaw crops | Camera, mouth region crops |  | ● Standard (As in the released model.) |
| M06 Decoding | ResNet-18, Conformer, CTC/attention, beam 10 | Hybrid CTC/attention |  | ● Standard (Taken from Ma et al. [@ma2022visual].) |
| M07 Runtime aids | Released Spanish character language model, not adapted | External language model in beam search |  | ● Standard (As in the released model.) |
| M08 Output | Spanish words via characters | Word sequence |  | ● Standard (As in the field.) |
| M09 Confirmation | None | – |  | – Not applicable (Offline study.) |
| M10 Correction | None | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard (As in the field.) |
| M12 Evaluation | WER, 95% bootstrap intervals, 20 selected speakers | WER on a corpus test split |  | ● Standard (No control for the two-step system's extra epochs.) |
| M13 Hardware & limits | Offline, one 8 GB GPU, one full model copy per speaker | Offline GPU training and inference |  | ● Standard (Speaker identity assumed known (Sec. 8).) |

</details>

## Verdict

The headline, 24.9 ± 1.4% word error rate (WER) averaged over the test subsets of the 20 most talkative LIP-RTVE speakers after two-step adaptation (36.4 ± 1.3% for the shared multi-speaker model) [[1]](#ref-1), had no shared measure at publication: the only earlier speaker-dependent LIP-RTVE figure, the authors' 81.4 ± 1.2% HMM baseline [[2]](#ref-2) ([concurrent]), covers the full test set; today nothing on the same 20 speakers is lower, the authors' adapters giving 32.9% [[3]](#ref-3) and one unadapted model 32.3% (34.5% in its main configuration) on the full test set [[4]](#ref-4). The changed component, per-speaker fine-tuning (M03), is standard: training on all speakers and then adapting a copy to each seen speaker is the design of Potamianos and Neti, who cut visual-only office error from 46.1% to 30.7% that way [[5]](#ref-5), and the 32% relative gain here is of the same size<!--calc-->. What is new is the setting, broadcast Spanish with a 9,308-word vocabulary; the released Ma et al. model [[6]](#ref-6) alone gives about 78% on these speakers [[3]](#ref-3), so most of the drop comes from fine-tuning it to the corpus, about 42 points, not from speaker adaptation, 11.5<!--calc-->. The strongest overreach is the data-scarcity claim: in the development-set comparison only the two-step system had seen the 9-hour training set, which holds each test speaker's own 15 minutes, and against the multi-speaker model the speaker's development minutes add 3.6 points<!--calc-->.

## Against the field, component by component

### M03 Training and adaptation: per-speaker fine-tuning

**Usual approach:** no speaker adaptation: of 327 earlier lip-reading decoders, 27 apply an adaptation design of their own, 12 feature normalisation or speaker-adaptive training, 9 per-speaker adaptation with that speaker's transcribed data, 5 speaker vectors and 1 adversarial removal (Appendix). The paper takes the third route by whole-network fine-tuning.

**State of the art:** on the same 20 speakers nothing is below the paper's 24.9% today; the authors' adapters give 32.9% (2023) [[3]](#ref-3), and on the full speaker-dependent test set one unadapted model gives 32.3% without augmentation, 34.5% in its main configuration (2025) [[4]](#ref-4) ([later]).

Potamianos and Neti trained multi-speaker visual HMMs and adapted them "on the particular subject training data" by MAP and MLLR, lowering connected-digit visual-only WER from 46.1% to 30.7% in offices and from 66.7% to 56.8% in cars [[5]](#ref-5); Lucey et al. built speaker-dependent visual models by per-speaker MLLR of shared HMMs [[7]](#ref-7); per-speaker MLLR lowered studio large-vocabulary visual-only WER from 93.5% to 82.5% [[8]](#ref-8). Relative reductions: 33%, 15% and 12%, against 32% here<!--calc-->. Among neural lip readers, Kandala et al. used visual i-vectors [[9]](#ref-9) and Sen et al. trained LRW-pretrained models further on one speaker [[10]](#ref-10); [concurrent] work learned a per-speaker input padding for a frozen lip reader on LRW-ID words and GRID [[11]](#ref-11), not continuous broadcast speech. The authors note that earlier lip-reading adaptation used controlled recordings (Sec. 2); Potamianos and Neti's office and car data are the exception. Their own corpus baseline ended in speaker-adaptive training [[2]](#ref-2).

The paper's best evidence: adapting the released model on a speaker's 15 minutes alone beats the 9-hour multi-speaker model that contains them (29.1% against 36.4%, Table 1; Sec. 6.1), so specialisation, not new transcripts, carries the gain. It does not carry the absolute level, which comes from corpus fine-tuning (Verdict). Verdict: standard; design and gain have 2003 precedents, and the setting is a harder condition, not a new capability.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Spanish, TV newscasts (LIP-RTVE) | Voiced speech video corpora | – | standard |
| M02 Training-only supervision | Character transcripts | Text transcripts | – | standard |
| M03 Training and adaptation | Released model fine-tuned on all speakers, then per speaker | No speaker adaptation, of 327 earlier lip readers (300) | Same 20 speakers: none below 24.9%; adapters 32.9% [[3]](#ref-3) | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech | – | standard |
| M05 Sensors | Broadcast video, 96x96 grayscale mouth and jaw crops | Camera, mouth region crops | – | standard |
| M06 Processing and decoding | ResNet-18, Conformer, CTC/attention, beam 10 | Hybrid CTC/attention | – | standard |
| M07 Lexicon and LM | Released Spanish character language model, not adapted | External language model in beam search | – | standard |
| M08 Output | Spanish words via characters | Word sequence | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | WER, 95% bootstrap intervals, 20 selected speakers | WER on a corpus test split | – | standard |
| M13 Device and cost | Offline, one 8 GB GPU, one full model copy per speaker | Offline GPU training and inference | – | standard |

## Where the claims outrun the evidence

- **Data scarcity.** The claim that two-step training "could be more robust against those situations in which a speaker presents data scarcity" (Sec. 7) compares 32.8% with 52.2% and 59.6% (Table 1), but only the two-step system started from the model "estimated with the training set" (Sec. 6.6), which holds each test speaker's 15 minutes (Sec. 6.1); the others saw only development data, 4.5 times less (Sec. 7). No speaker is data-scarce in this setting (Sec. 6.1), so the smaller deterioration is a training-set effect.
- **Extra training.** The two-step system is the multi-speaker model plus 5 more epochs at batch size one (Sec. 6.5) on data it had seen; with no equally long multi-speaker run, part of the 11.5-point gain may reflect an under-trained baseline<!--calc-->.
- **State of the art.** "Comparable to the current state of the art" (Sec. 7) sets a speaker-dependent LIP-RTVE subset against Ma et al.'s 44.6 ± 0.6% on CMU-MOSEAS Spanish [[6]](#ref-6); the authors' speaker-independent figure, about 60% (Sec. 7), is the closer comparison.
- **Deployment.** The authors concede "a perfect speaker classifier was assumed" (Sec. 8).

## What the field needs next

- M03: a multi-speaker model trained for as many updates as the two-step system, with adaptation curves at 1, 3 and 15 minutes per speaker.
- M03: adaptation to speakers absent from multi-speaker training (the speaker-independent partition), the case a personal device faces.
- M12: results on the full speaker-dependent test set with repeated fine-tuning runs, since a batch size of one makes a 3.6-point difference hard to read<!--calc-->.

## Questions for the authors

- Which data picked the learning rate and the scheduler setting (Sec. 7)?
- Does the two-step gain hold for every speaker in Fig. 1, and how large is each speaker's test set?

## Appendix: literature search

**M03, topic visual-speech-speaker-adaptation.** Inclusion rule: the one filtered lip-reading decoder population (visual or audio-visual recognizers with a camera input), dated against 2022-11 (prior before 2022-05, [concurrent] 2022-05 to 2023-05), screened for any named speaker-adaptation technique (MLLR or MAP, speaker adaptation, fine-tuning to a speaker, speaker vectors or adaptors, adversarial speaker removal, unlabelled target adaptation, speaker-adaptive training), each screened study labelled by the design it applies itself; acoustic-only adaptation inside an audio-visual system is not visual adaptation; designs named only in related or future work count as none; versions count once. Window: month-granular; the Applied Sciences extension (published 26 May 2023) falls 12 days past six months by day and is [concurrent] at month granularity; it is not used as a prior. Search: slot-filled training records 1,526 unique studies; keyword matches on the study records 76 unique studies (pattern match); population 327 prior, 46 [concurrent], 339 [later] and 45 date-unresolved studies. 53 prior studies name a technique in the main text (keyword matches) and were labelled at the matching passage (confirmed, denominator 53): no adaptation design of its own 26, feature-space normalisation or speaker-adaptive training 12, per-speaker adaptation with the speaker's transcribed data 9, speaker vectors or adaptors 5, adversarial speaker removal 1; the other 274 prior studies name no technique in the main text, so 27 of 327 apply an adaptation design of their own (keyword screen, then labels). Two of the 9 adapt a model trained on all speakers to each seen speaker [[5]](#ref-5), [[7]](#ref-7); one fine-tunes a pretrained neural lip reader to one speaker [[10]](#ref-10). The date-unresolved records hold no earlier adaptation design. Every work the target cites has a decision: its lip-reading references are in the population (Kandala et al. [[9]](#ref-9), speaker vectors; Cox et al. 2008, per-speaker adaptation; Thangthai and Harvey 2017, speaker-adaptive training; Ma et al. [[6]](#ref-6) and four others, none); Fernández-López et al. 2020, unsupervised adversarial adaptation of a visual front end on controlled recordings, has no record and is outside the 53 (it would add one adversarial study); its acoustic adaptation references and non-decoder references are excluded. Usual design: no speaker adaptation, 300 of 327. State of the art: [[3]](#ref-3), 32.9% on the same 20 speakers ([concurrent]); [[4]](#ref-4), 32.3% on the full test set (34.5% main configuration, [later]). Known-item recall 1.0 (7 of 7). Papers read at the matching passage: [[5]](#ref-5), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9), [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish.” *Proc. IberSPEECH 2022*, 2022, 41-45. doi:[10.21437/IberSPEECH.2022-9](https://doi.org/10.21437/IberSPEECH.2022-9). arXiv:[2311.12480](https://arxiv.org/abs/2311.12480). Target. Published 14 November 2022; values from arXiv v1 (21 Nov 2023), the conference paper. [wiki: arxiv-2311.12480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12480/article.md) [wiki: ib22-vsr-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ib22-vsr-sat/article.md)
2. <a id="ref-2"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild.” *Proceedings of the Thirteenth Language Resources and Evaluation Conference (LREC 2022)*, 2022, 2750-2758. arXiv:[2311.12457](https://arxiv.org/abs/2311.12457). Same authors; corpus and GMM-HMM baselines, cited by the target. [concurrent] [wiki: lrec22-liprtve](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-liprtve/article.md) [wiki: arxiv-2311.12457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12457/article.md)
3. <a id="ref-3"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish.” *Applied Sciences*, 2023, 13(11), 6521. doi:[10.3390/app13116521](https://doi.org/10.3390/app13116521). The authors' extended version of the target (published 26 May 2023); adds adapters on the same 20 speakers. [concurrent] [wiki: doi-10.3390-app13116521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app13116521/article.md) [wiki: mdpi-app13116521_sa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-app13116521_sa/article.md)
4. <a id="ref-4"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions.” *Language Resources and Evaluation*, 2025, 59, 2365-2386. doi:[10.1007/s10579-025-09809-4](https://doi.org/10.1007/s10579-025-09809-4). arXiv:[2502.00464](https://arxiv.org/abs/2502.00464). Same authors; full speaker-dependent LIP-RTVE test set, no per-speaker adaptation. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-end-to-end-continuous-spanish-lipreading-in-different-data-conditions) [wiki: arxiv-2502.00464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.00464/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. 8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Multi-speaker then per-subject MAP and MLLR adaptation of visual-only HMMs, office and car recordings. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
6. <a id="ref-6"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Source of the released Spanish model and language model the target fine-tunes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
7. <a id="ref-7"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Per-speaker MLLR of visual HMMs trained with the test speakers seen. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
8. <a id="ref-8"></a>Potamianos, G., Neti, C., Deligne, S. “Joint Audio-Visual Speech Processing for Recognition and Enhancement.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/potamianos03_avsp.html> Per-speaker MLLR of visual-only large-vocabulary HMMs. [wiki: isca-potamianos03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_avsp/article.md)
9. <a id="ref-9"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-Reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors in an end-to-end lip reader, GRID; cited by the target. [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
10. <a id="ref-10"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *arXiv preprint*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). LRW-pretrained word-level lip readers trained further on one speaker; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/personalized-one-shot-lipreading-for-an-als-patient) [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
11. <a id="ref-11"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision -- ECCV 2022, Lecture Notes in Computer Science*, 2022, 576-593. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Learned per-speaker input padding for a frozen word-level lip reader; LRW-ID and GRID. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md)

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
- [`components/M03/visual-speech-speaker-adaptation.csv`](../../components/M03/visual-speech-speaker-adaptation.csv): M03 topic "visual-speech-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Lip-Reading Open Cloud-Based Speech Architecture](../end-to-end-lip-reading-open-cloud-based-speech-architecture/) (2022). No shared benchmark: 90-95% word accuracy on its own 20-command kiosk test vs 75-94% for the cloud recogniser alone; its audio baseline is not limited to the 20 words, so the lip gain is not isolated.
- [End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module](../end-to-end-multi-talker-audio-visual-asr-using-an-active-speaker-attention-module/) (2022). Level with the group's 2021 design on new encoders (14.1% vs 14.5% WER); the encoder swap, not the attention module, carries most of the gain. Face attribution is never scored.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
