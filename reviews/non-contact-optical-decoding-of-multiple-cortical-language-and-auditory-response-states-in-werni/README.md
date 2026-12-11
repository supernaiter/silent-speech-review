# Non-contact optical decoding of multiple cortical language and auditory response states in Wernicke's area

Natalya Segal, Daniel Rubinstein, Moshe Bar, Yehor Krapovnytskyi, Sergey Agdarov, Yafim Beiderman, Zeev Zalevsky. Research Square (preprint), 2026. [doi:10.21203/rs.3.rs-10789510/v1](https://doi.org/10.21203/rs.3.rs-10789510/v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to one stimulus class per 10 s clip | Listening to interleaved stimuli |  | ● Standard (One class per clip.) |
| M02 Teacher signal | Class labels; unlabelled pretraining | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Encoder pretrained on others' Broca inner speech; 2-4 s per class | Per-participant training |  | ● Standard (No run without the encoder.) |
| M04 Use-time act | Listening to native, English, Swedish, music; silence | Listening to heard sounds |  | ● Standard (–) |
| M05 Sensing | 532 nm laser speckle, defocused camera, 1000 fps | Scanner or contact sensors |  | ● Standard (Group's 2025 arrangement; origin unmeasured.) |
| M06 Decoding | Frozen video encoder, four 40 ms embeddings, boosted trees | Per-study classifier |  | ● Standard (Same pipeline as the group's preprints.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed class set.) |
| M08 Output | Five-class heard-state label | Heard-sound category label from scanner or contact sensors | 8 of 10 | ▲ Ahead (First remote decoder of three or more heard-sound classes.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No user loop.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No user loop.) |
| M11 Eval reference | Stimulus class of each clip | Stimulus identity |  | ● Standard (–) |
| M12 Evaluation | One class per clip; order and test session unreported; no control site | Classes interleaved or randomized within each run | 4 of 5 | ▼ Behind (Acoustic and clip-level causes not excluded.) |
| M13 Hardware & limits | Laboratory, head stabilization, eye protection | Laboratory |  | ● Standard (–) |

</details>

## Verdict

This is the first decoder of three or more heard-sound categories from a sensor at a distance from the head (Appendix): 96.65% macro-accuracy over five classes [[1]](#ref-1), where the best earlier decoder with languages and music among its classes reached 21.35% over six classes from fNIRS, a little above chance by its authors' account [[2]](#ref-2), and earlier remote heard-sound decoders were binary [[3]](#ref-3), [[4]](#ref-4); no later work outside the same group has repeated it (Appendix). The figures are not like-for-like: the fNIRS study decides once per 10 s trial in pseudo-randomized order; here overlapping 160 ms windows come from about nine test clips per class, one class per clip, in an unreported order<!--calc-->. Widening remote output to heard-sound categories (M08) is ahead as a first demonstration; the encoder pretrained on Broca's-area inner speech (M03) is standard, because no run without it is reported. The evaluation (M12) is behind and undoes the reading that the classes reflect language processing in Wernicke's area: sound reaching the scalp and clip-level recording differences are both left open, and no control site was analysed for the five-class data. As with the group's Broca's-area study [[5]](#ref-5), where forehead recordings also ranked classes in reverse, the evidence shows that recordings differ by class, not that the difference is cortical.

## Against the field, component by component

### M08 Output: five heard-sound categories

**Usual approach:** 8 of 10 earlier heard-sound decoders in the Appendix population use MEG, fMRI or fNIRS; the 2 remote ones are binary [[3]](#ref-3), [[4]](#ref-4); 4 of the 10 separate three or more categories, all with scanner or contact sensors [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8).

**State of the art:** 21.35% over six classes including English, non-English and music (2021, fNIRS, chance 16.7%) [[2]](#ref-2); 46.17% over four (2016) [[6]](#ref-6).

Remote multi-class decoding is not new: the group separated seen shapes from speckle over visual cortex in 2025 [[9]](#ref-9), a prior the paper cites yet omits when calling the field underexplored "beyond binary". For heard sound, the closest remote priors detect noise against none [[3]](#ref-3) or two languages [[4]](#ref-4). No earlier remote system separated three or more heard categories (Appendix): M08 is ahead as a first demonstration over 13 participants (Table 1); the four-class set adds one (Subject 14, Table 3).

### M03 Training and adaptation: borrowed encoder

**Usual approach:** per-participant training, as in the group's earlier study with 10 morning videos per class [[4]](#ref-4); here a frozen encoder pretrained on others' Broca's-area inner speech.

**State of the art:** the same encoder in the group's [concurrent] preprint (2026): 95.69% for two classes on 40 ms inputs with 20 s per class [[10]](#ref-10); here five classes on 160 ms with 4 s or 2 s per class (96.65% and 93.10%, Tables 1 and 2).

The claim that "cross-regional transfer extends from binary to multi-class decoding" (Abstract) has no comparison behind it: no run on raw frames, an untrained encoder or Wernicke's-area pretraining (Tables 1, 2 and 4). M03 is standard.

### M12 Evaluation: one class per clip, open non-cortical routes

**Usual approach:** classes interleaved or randomized within each run in 4 of 5 distinct earlier experiments (6 of 7 decoders; Appendix), e.g. randomized mini blocks that "ensured that no block and run order effects appeared" [[8]](#ref-8) and random order [[7]](#ref-7). Here each 10 s clip holds one class, and neither clip order nor test session is reported (Methods).

**State of the art:** interleaved categories (2021) [[2]](#ref-2) and test sessions recorded on another day (2025) [[11]](#ref-11).

The sensor measures surface vibration, and the group's [concurrent] preprint names "sound-pressure" artifacts as what its forehead control should exclude [[10]](#ref-10); the paper does not state how or how loud the audio was delivered (Methods), and silence, music and speech differ most in acoustic drive on the head. Second, the group found that thresholds "varied across subjects and recording sessions due to differences in lighting conditions and camera gain" [[4]](#ref-4); such clip-level differences could separate clips. The forehead was recorded (Methods) but analysed only for the earlier English-Swedish data: AUC 0.19 [[4]](#ref-4) and 0.26 [[10]](#ref-10) order 81% and 74% of pairs correctly once labels are swapped<!--calc-->. M12 is behind four read earlier studies (best comparable work [[2]](#ref-2)); with both routes open, the cortical-language conclusion does not hold.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to one stimulus class per 10 s clip | Listening to interleaved stimuli | – | standard |
| M02 Training-only supervision | Class labels; unlabelled pretraining | Class labels | – | standard |
| M03 Training and adaptation | Encoder pretrained on others' Broca inner speech; 2-4 s per class | Per-participant training | – | standard |
| M04 Use-time action | Listening to native, English, Swedish, music; silence | Listening to heard sounds | – | standard |
| M05 Sensors | 532 nm laser speckle, defocused camera, 1000 fps | Scanner or contact sensors | – | standard |
| M06 Processing and decoding | Frozen video encoder, four 40 ms embeddings, boosted trees | Per-study classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Five-class heard-state label | Heard-sound category label from scanner or contact sensors (8) | [[2]](#ref-2) (2021): 21.35%, six heard categories, fNIRS, interleaved | ahead |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Stimulus class of each clip | Stimulus identity | – | standard |
| M12 Evaluation | One class per clip; order and test session unreported; no control site | Classes interleaved or randomized within each run (4) | – | behind |
| M13 Device and cost | Laboratory, head stabilization, eye protection | Laboratory | – | standard |

## Where the claims outrun the evidence

- The authors concede unmatched native-language stimuli and a room that was not soundproof, yet read music-versus-speech separation as "distinct cortical processing states" [[1]](#ref-1).
- The four-class set is "an additional cohort" (Results), yet 13 of its 14 participants did the five-class task (Table 3)<!--calc-->.
- The authors state that the physiological origin was "not directly measured" (Discussion), yet the Abstract reports "classification of cortical responses" [[1]](#ref-1).

## What the field needs next

- M12: classes in randomized order, a later test session, the audio played to a phantom, and forehead recordings of this protocol.
- M03: the same split from raw frames and an untrained encoder.

## Questions for the authors

- In what order, and in how many sessions, were the clips recorded?
- Was the audio delivered by loudspeaker or earphones, and at what level?
- What does the pipeline give on forehead recordings, or with labels shuffled across clips?

## Appendix: literature search

- **M08 / heard-sound-category-decoder-class-set.** Inclusion rule: decoders whose classes are categories of a heard sound (speech in different languages or of different intelligibility, music, silence or rest, other sound categories), from brain or head signals with any sensor, reporting a classification result; prior = first public before 2026-03-08, [concurrent] = 2026-03-08 to 2027-03-08; versions and reports of one study once; produced, attempted or imagined speech, words, phonemes, tones or phonetic contrasts as classes, encoding or tracking analyses without a category classifier, animal recordings, reviews and datasets without their own decoder, and sensors on the face, mouth or tongue excluded. Collection counts: 3,268 studies with the slot filled; 111 unique studies from the record keyword pattern; 95 main-text keyword matches among brain-signal entries, each checked at the matching passage; every candidate decided. Prior population in the collection: 7 decoders; sensor: scanner (MEG or fMRI) 6, contact (fNIRS) 1, remote 0; classes: three or more 3, two 3, not classified 1. Prior decoders outside the collection: 3 ([[4]](#ref-4) and [[3]](#ref-3), remote, two classes; [[6]](#ref-6), fNIRS, four classes, cited by [[2]](#ref-2)). Combined prior population: 10; scanner 6, contact 2, remote 2; three or more classes 4, all scanner or contact. No scalp-EEG decoder of heard-sound categories met the rule in the collection. Remote multi-class decoding outside the heard-sound population: [[9]](#ref-9) (seen shapes). Date unresolved: 1 (MEG, two classes). [concurrent]: 2 (the group's binary speckle preprint [[10]](#ref-10); an intracranial dataset, two classes). Keyword matches for speckle outside the same group are ultrasound, radar or lip-reading entries. Known-item recall 1.0 (4 seeds). Read: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[11]](#ref-11), [[4]](#ref-4), [[3]](#ref-3).
- **M12 / heard-sound-category-decoder-class-order.** Inclusion rule: the M08 population. Design counts (confirmed): 7 decoders from 5 distinct experiments (three decoders share the audiobook recordings of [[11]](#ref-11)); classes interleaved or randomized within each run 4 of 5 experiments (6 of 7 decoders; 4 read); not classified 1; one class per clip with the order unreported 0; test sessions recorded on another day 1 of 5. Outside the collection, [[4]](#ref-4) records one class per video and tests hours later. Deciding prior outside the population on block order: [[12]](#ref-12). Known-item recall 1.0 (4 seeds). Read: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[11]](#ref-11), [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Segal, N., Rubinstein, D., Bar, M., Krapovnytskyi, Y., Agdarov, S., Beiderman, Y., et al. “Non-contact optical decoding of multiple cortical language and auditory response states in Wernicke's area.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-10789510/v1](https://doi.org/10.21203/rs.3.rs-10789510/v1). Target; Research Square preprint v1, posted 2026-09-08 [wiki: doi-10.21203-rs.3.rs-10789510-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10789510-v1/article.md)
2. <a id="ref-2"></a>Yoo, S., Santosa, H., Kim, C., Hong, K. “Decoding Multiple Sound-Categories in the Auditory Cortex by Neural Networks: An fNIRS Study.” *Frontiers in Human Neuroscience*, 2021, 15, 636191. doi:[10.3389/fnhum.2021.636191](https://doi.org/10.3389/fnhum.2021.636191). [wiki: pmc-8113416-fnirssoundcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8113416-fnirssoundcat/article.md)
3. <a id="ref-3"></a>Kalyuzhner, Z., Agdarov, S., Orr, I., Beiderman, Y., Bennett, A., Zalevsky, Z. “Remote photonic detection of human senses using secondary speckle patterns.” *Scientific Reports*, 2022, 12, 519. doi:[10.1038/s41598-021-04558-0](https://doi.org/10.1038/s41598-021-04558-0). Prior, same group; cited by the target as [18]
4. <a id="ref-4"></a>Segal, N., Kalyuzhner, Z., Agdarov, S., Beiderman, Y., Beiderman, Y., Zalevsky, Z. “AI-powered remote monitoring of brain responses to clear and incomprehensible speech via speckle pattern analysis.” *Journal of Biomedical Optics*, 2025, 30(6), 067001. doi:[10.1117/1.JBO.30.6.067001](https://doi.org/10.1117/1.JBO.30.6.067001). Prior, same group; cited by the target as [19]
5. <a id="ref-5"></a>Segal, N., Bar, M., Rubinstein, D., Agdarov, S., Beiderman, Y., Beiderman, Y., et al. “Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis.” *Journal of Physics: Photonics*, 2026, 8, 035025. doi:[10.1088/2515-7647/ae869f](https://doi.org/10.1088/2515-7647/ae869f). Prior, same group; Research Square preprint doi:10.21203/rs.3.rs-8703722/v1 posted 2026-01-30; cited by the target as [23] and [24] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/remote-optical-decoding-of-inner-speech-in-broca-s-area-via-ai-based-speckle-pattern-analysis) [wiki: doi-10.1088-2515-7647.ae869f](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-2515-7647.ae869f/article.md) [wiki: preprint-rs-8703722](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/preprint-rs-8703722/article.md) [wiki: doi-10.21203-rs.3.rs-8703722-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-8703722-v1/article.md)
6. <a id="ref-6"></a>Hong, K., Santosa, H. “Decoding four different sound-categories in the auditory cortex using functional near-infrared spectroscopy.” *Hearing Research*, 2016, 333, 157-166. doi:[10.1016/j.heares.2016.01.009](https://doi.org/10.1016/j.heares.2016.01.009). Prior; cited by Yoo et al. 2021
7. <a id="ref-7"></a>Cheng, T. Z., Chen, K., Schubert, J., Chen, Y., Brown, T., Iversen, J. “Similar Hierarchical Representation of Speech and Other Complex Sounds In the Brain and Deep Residual Networks: An MEG Study.” *Proc. Interspeech 2023*, 2023, 5182-5186. doi:[10.21437/Interspeech.2023-1347](https://doi.org/10.21437/Interspeech.2023-1347). [wiki: isca-cheng23e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cheng23e_interspeech/article.md)
8. <a id="ref-8"></a>Staib, M., Frühholz, S. “Distinct functional levels of human voice processing in the auditory cortex.” *Cerebral Cortex*, 2023, 33, 1170-1185. doi:[10.1093/cercor/bhac128](https://doi.org/10.1093/cercor/bhac128). [wiki: pmc-9930621-voiceprocessing](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9930621-voiceprocessing/article.md)
9. <a id="ref-9"></a>Kalyuzhner, Z., Agdarov, S., Beiderman, Y., Beiderman, Y., Zalevsky, Z. “Visual cortex speckle imaging for shape recognition.” *Scientific Reports*, 2025, 15, 42690. doi:[10.1038/s41598-025-26723-5](https://doi.org/10.1038/s41598-025-26723-5). Prior, same group; cited by the target as [20]
10. <a id="ref-10"></a>Segal, N., Bar, M., Rubinstein, D., Krapovnytskyi, Y., Agdarov, S., Beiderman, Y., et al. “Contactless optical decoding of cortical language responses via region-transferable speckle dynamics.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-9141990/v1](https://doi.org/10.21203/rs.3.rs-9141990/v1). Same group; cited by the target as [21] [concurrent] [wiki: doi-10.21203-rs.3.rs-9141990-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9141990-v1/article.md)
11. <a id="ref-11"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/libribrain-over-50-hours-of-within-subject-meg-to-improve-speech-decoding-methods-at-scale) [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
12. <a id="ref-12"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)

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
- [`components/M08/heard-sound-category-decoder-class-set.csv`](../../components/M08/heard-sound-category-decoder-class-set.csv): M08 topic "heard-sound-category-decoder-class-set", every candidate paper with its decision (3268 slot-filled, 111 pattern match, usual design in 7, 4 read in full)
- [`components/M12/heard-sound-category-decoder-class-order.csv`](../../components/M12/heard-sound-category-decoder-class-order.csv): M12 topic "heard-sound-category-decoder-class-order", every candidate paper with its decision (3268 slot-filled, 111 pattern match, usual design in 6, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
