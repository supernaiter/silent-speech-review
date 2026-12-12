# Audio-Visual Speech Recognition in Challenging Environments

Gerasimos Potamianos, Chalapathy Neti. Proc. Eurospeech 2003, Geneva, pp. 1293-1296. 2003. DOI: [10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read connected-digit strings, ordinary voiced speech | Voiced speech corpora |  | ● Standard (–) |
| M02 Teacher signal | Word transcripts; manual facial-feature annotation for the face tracker | Transcripts |  | ● Standard (–) |
| M03 Train / calibrate | ML HMMs per corpus; SI, MS and MAP plus MLLR adaptation | Supervised training per corpus, speaker adaptation |  | ● Standard (Adaptation gain shrinks in the car.) |
| M04 Use-time act | Overt speech, offline | Overt speech, offline |  | ● Standard (–) |
| M05 Sensing | Studio camera; office laptop webcam; car visor camera at 0-60 mph | Studio or laboratory video, of 49 earlier recognizers | 27 of 49 | ▲ Ahead (First office-webcam and moving-car video against a studio baseline (Appendix).) |
| M06 Decoding | DCT and LDA/MLLT lip features; feature or two-stream decision fusion | Stream-weighted decision fusion |  | ● Standard (One weight per database; time-varying weights left out of scope.) |
| M07 Runtime aids | 11-word digit vocabulary, stack decoder | Closed vocabulary with grammar |  | ● Standard (–) |
| M08 Output | Digit word strings | Words |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Prompted digit transcripts; manual face annotation | Prompted transcripts |  | ● Standard (–) |
| M12 Evaluation | WER per corpus and paradigm; added babble; no significance tests | WER per condition, additive noise |  | ● Standard (Car trains on less data; a concurrent matched-size run shows this explains little.) |
| M13 Hardware & limits | Webcam and laptop; no cost or latency figures | No cost figures |  | ● Standard (–) |

</details>

## Verdict

This is the first audio-visual recognizer measured on office-webcam and moving-car video against a studio baseline: in babble noise, speaker-adapted digit WER falls from 22.01% to 5.71% in the studio, 21.47% to 8.42% in offices and 20.54% to 13.10% in the car (Table 2) [[1]](#ref-1), with no earlier office-webcam or in-car recognizer among 49 priors, 17 of them with undetermined recording conditions (Appendix); the closest later in-car result uses a different corpus, speaker folds, an accuracy metric and an enhanced-audio baseline [[2]](#ref-2), so no later number is directly comparable. The recording environment is ahead as a first demonstration; the closest earlier systems let light or head pose vary within one room, with one speaker or visual-only output [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). The visual losses hold up: a concurrent same-group run at near-car training size moves studio visual-only WER only from 29.46% to 31.68% [[6]](#ref-6), and car visual-only WER varies by 16 points across speeds at fixed training data (Table 3)<!--calc-->. On the original car audio, which carries real driving noise, the visual benefit is small and inconsistent: none for multi-speaker overall, a loss at 30 mph and gains at 0 and 60 mph (Table 3); the large car gain appears only under added babble. The clean-condition ranking of visual benefit across domains rests on a handful of word errors.

## Against the field, component by component

### M05 Sensors and recording environment

**Usual approach:** 27 of 49 earlier audio-visual or visual-only recognizers used studio or laboratory video, and 5 allowed uncontrolled light or head movement within one room (Appendix). The paper adds a laptop webcam in 109 subjects' own offices and a visor camera in a car at 0, 30 and 60 mph with 87 subjects [[1]](#ref-1).

**State of the art:** the closest later result on the same task, connected digits in a car, comes from AVICAR (2004) [[7]](#ref-7): video adds 10.2% relative word accuracy on top of 7-channel beamformed audio, speaker-independent over five folds (2011) [[2]](#ref-2). That study uses a different corpus, metric and baseline, so it is not directly comparable with this paper.

None of the 49 earlier recognizers used office-webcam or in-vehicle video, and none compared one system across recording environments (Appendix). The deciding priors are smaller: Meier et al. track a moving speaker in a room but test one speaker on 30 sequences [[3]](#ref-3); Lee and Kim record 70 talkers "in a natural environment" with visual-only output (53.5% word accuracy) [[4]](#ref-4); Daubias and Deléglise recognize from images without lighting control, for one speaker [[5]](#ref-5). Verdict **ahead** (first demonstration). The office set also appears in a concurrent same-group paper [[6]](#ref-6), and a concurrent in-vehicle corpus paper found no earlier audio-visual in-car corpus [[8]](#ref-8). The car condition trains on 1,209 utterances against 5,403 in the studio, with a smaller model (Table 1, Sec. 4.1). However, the concurrent matched-size studio run (1,540 utterances, 101 states) [[6]](#ref-6) and the spread across car speeds show that training size does not explain the car loss.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read connected-digit strings, ordinary voiced speech | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Word transcripts; manual facial-feature annotation for the face tracker | Transcripts | – | standard |
| M03 Training and adaptation | ML HMMs per corpus; SI, MS and MAP plus MLLR adaptation | Supervised training per corpus, speaker adaptation | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech, offline | – | standard |
| M05 Sensors | Studio camera; office laptop webcam; car visor camera at 0-60 mph | Studio or laboratory video, of 49 earlier recognizers (27) | – | ahead |
| M06 Processing and decoding | DCT and LDA/MLLT lip features; feature or two-stream decision fusion | Stream-weighted decision fusion | – | standard |
| M07 Lexicon and LM | 11-word digit vocabulary, stack decoder | Closed vocabulary with grammar | – | standard |
| M08 Output | Digit word strings | Words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted digit transcripts; manual face annotation | Prompted transcripts | – | standard |
| M12 Evaluation | WER per corpus and paradigm; added babble; no significance tests | WER per condition, additive noise | – | standard |
| M13 Device and cost | Webcam and laptop; no cost or latency figures | No cost figures | – | standard |

## Where the claims outrun the evidence

- "All audio-visual ASR work has concentrated on visually clean data" (Abstract; Sec. 3) is contradicted by earlier recognizers under uncontrolled light or movement [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5).
- The clean ranking of visual benefit, 15% relative in the studio against 10% in offices (Sec. 4.3), compares 0.84% to 0.71% and 2.54% to 2.28% on 623 and 587 test utterances; if utterances average ten digits or fewer, the studio gain is about eight word errors or fewer<!--calc-->. No significance tests are given; the authors flag the small test sets (Sec. 4.2).
- "Visual speech remains beneficial to ASR in both challenging environments" (Sec. 5) is overstated for the car's original audio. The multi-speaker gain there is zero (2.83% both). Decision fusion is worse than audio alone at 30 mph, 2.87% against 2.05% (Table 3). Clean feature fusion is worse than audio alone in all three car paradigms (Table 2).
- Controlled-SNR testing uses artificial babble decoded with clean-trained models (Sec. 4.1), not recorded cabin noise at set levels.

## What the field needs next

- M12: test studio-trained models on office and car video, and match car training size to the studio; the concurrent paper did the matched-size comparison for studio and office only [[6]](#ref-6).
- M05: record in-car video with real driving noise at matched SNRs and enough data per speed.
- M06: the authors leave a time-varying stream weight out of scope (Sec. 2.2); applying the group's earlier stream-confidence weighting to the 30 mph car data, where one weight lets fusion fall below audio alone (Table 3), is the obvious test.

## Questions for the authors

- How many words does each test set contain, and how many errors separate audio-only and audio-visual results in the clean condition?
- How were speaker-independent test subjects chosen in each corpus?
- Which stream weight was selected per database?
- What is face-detection accuracy at each car speed?

## Appendix: literature search

Target first public 2003-09 (Eurospeech 2003, Geneva, 1-4 September 2003). Prior before 2003-03; [concurrent] 2003-03 to 2004-03; [later] after.

- M05, topic av-recognition-recording-environment. Inclusion rule: automatic speech recognizers that take video of the speaker's face or mouth (audio-visual or visual-only), output speech units and report a recognition result, first public up to 2004 and dated against the target; one label per study for where the evaluated video was recorded. Excluded: perception studies, synthesis, corpora without a recognition result, lip tracking or analysis without recognition, speaker identification and systems without face video; artificial distortion of laboratory video counts as controlled recording. Population: records with camera input and audio-visual, lip-reading, speechreading or bimodal terms first public up to 2004 (records with an empty year dated from venue or identifier), the early entries of the M06 topic table avsr-posterior-level-fusion-network and every recognizer the target cites (slot-filled 7,329 unique studies; keyword matches 212 candidate studies after merging versions, every one decided). Included: 49 prior, 6 [concurrent], 7 [later]; 6 prior without source text. Per-study labels, prior: controlled studio or laboratory recording 27 of 49; uncontrolled lighting or head movement within one indoor setting 5 [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), plus Gao et al. 2000 and CUAVE (Patterson et al. 2002, deliberate speaker movement in a studio, no source text); real-use environments compared with a studio baseline by one system 0; not determined 17. Usual design: controlled studio or laboratory recording, 27 of 49 (pattern match tier). [concurrent]: [[6]](#ref-6); excluded [concurrent] corpora without a recognizer [[8]](#ref-8) and Daubias and Deléglise 2003. [later]: [[7]](#ref-7), [[2]](#ref-2). Target references: 9, all decided (6 included, 3 excluded). Read: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2). Known-item recall 0.67 (2 of 3 cited recognizers held in the collection found by the record search; Dupont and Luettin 2000 added from the reference list).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. 8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Target. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
2. <a id="ref-2"></a>Navarathna, R., Kleinschmidt, T., Dean, D., Sridharan, S., Lucey, P. “Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment?.” *Proc. Interspeech 2011*, 2011, 2241-2244. doi:[10.21437/Interspeech.2011-596](https://doi.org/10.21437/Interspeech.2011-596). Later; in-car audio-visual recognition with real driving noise on AVICAR. [later] [wiki: isca-navarathna11-dsb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-navarathna11-dsb/article.md) [wiki: isca-navarathna11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-navarathna11_interspeech/article.md)
3. <a id="ref-3"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; face tracking for free movement in a room, one speaker. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
4. <a id="ref-4"></a>Lee, J., Kim, J. “An Efficient Lipreading Method Using the Symmetry of Lip.” *Proc. 7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-292](https://doi.org/10.21437/Eurospeech.2001-292). Prior; 70 talkers recorded in a natural environment, visual-only. [wiki: isca-lee01b_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee01b_eurospeech/article.md)
5. <a id="ref-5"></a>Daubias, P., Deléglise, P. “Lip-reading Based on a Fully Automatic Statistical Model.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002. doi:[10.21437/ICSLP.2002-122](https://doi.org/10.21437/ICSLP.2002-122). Prior; audio-visual recognition on natural images without lighting control, one speaker. [wiki: isca-daubias02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-daubias02_icslp/article.md)
6. <a id="ref-6"></a>Huang, J., Potamianos, G., Neti, C. “Improving Audio-Visual Speech Recognition with an Infrared Headset.” *Proc. International Conference on Audio-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/huang03_avsp.html> Concurrent; same group, studio and office data against a head-mounted infrared camera. [concurrent] [wiki: isca-huang03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang03_avsp/article.md)
7. <a id="ref-7"></a>Lee, B., Hasegawa-Johnson, M., Goudeseune, C., Kamdar, S., Borys, S., Liu, M., et al. “AVICAR: Audio-Visual Speech Corpus in a Car Environment.” *Proc. Interspeech 2004 (ICSLP)*, 2004. doi:[10.21437/Interspeech.2004-424](https://doi.org/10.21437/Interspeech.2004-424). Later; public in-car audio-visual corpus. [later] [wiki: isca-lee04m_avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee04m_avicar/article.md) [wiki: isca-lee04m_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee04m_interspeech/article.md)
8. <a id="ref-8"></a>Železný, M., Císař, P. “Czech Audio-Visual Speech Corpus of a Car Driver for In-Vehicle Audio-Visual Speech Recognition.” *Proc. International Conference on Audio-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/zelezny03_avsp.html> Concurrent; in-vehicle corpus without recognition results. [concurrent] [wiki: isca-zelezny03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zelezny03_avsp/article.md)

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
- [`components/M05/av-recognition-recording-environment.csv`](../../components/M05/av-recognition-recording-environment.csv): M05 topic "av-recognition-recording-environment", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images](../audio-visual-speech-recognition-using-lip-movement-extracted-from-side-face-images/) (2003). First reported speech recognition from a side camera on the lips, as a phone would see them; it beat audio alone in noise, but no frontal camera or hand-held phone was ever tested.
- [Improving Audio-Visual Speech Recognition with an Infrared Headset](../improving-audio-visual-speech-recognition-with-an-infrared-headset/) (2003). A worn infrared mouth camera cut lip-reading digit error from 31.68% to 22.08% against studio video, but speakers, light and resolution changed too; the authors' later study found it only comparable.
- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.
- [Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition](../efficient-likelihood-computation-in-multi-stream-hmm-based-audio-visual-speech-recognition/) (2004). First audio-visual recognizer to pick visual Gaussians from another stream: 45 instead of 853 per frame at equal WER. Works only when that stream already holds the video features; speed never timed.
- [Mutual Information Based Visual Feature Selection for Lipreading](../mutual-information-based-visual-feature-selection-for-lipreading/) (2004). Level with the best on the IBM studio digit test set (28.88% vs 29.46% WER); ranking DCT coefficients by mutual information helps only for tiny feature sets, where LDA was already preferred.
- [Audio-Visual Continuous Speech Recognition Using a Coupled Hidden Markov Model](../audio-visual-continuous-speech-recognition-using-a-coupled-hidden-markov-model/) (2002). First on its XM2VTS digit split (24.6% error at 0 dB); a 2007 system reached about 5% on the same split and noise. Coupled audio-visual HMMs predate it and are never tested against simpler fusion.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
