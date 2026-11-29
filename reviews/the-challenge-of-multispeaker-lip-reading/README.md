# The challenge of multispeaker lip-reading

Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B.-J. · AVSP 2008 · 2008 · [ISCA Archive](https://www.isca-archive.org/avsp_2008/cox08_avsp.html)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read isolated letters, five speakers | Read speech |  | ● Standard (Ordinary voiced speech, AVletters lineage.) |
| M02 Teacher signal | Hand-labelled AAM landmarks | Hand-labelled shape models |  | ● Standard (Labels fitted per speaker (Sec. 2).) |
| M03 Train / calibrate | Mean normalisation and MLLR to a held-out speaker | Mean normalisation, of 79 | 19 of 79 | ● Standard (MAP+MLLR and mean normalisation of visual HMMs as in the cited [@potamianos1999speaker]; split not stated.) |
| M04 Use-time act | Segmented isolated letters, offline | Isolated words |  | ● Standard (Inherited.) |
| M05 Sensing | 1920×1080 video; mouth-only AAM | Mouth or lip RoI, of 79 | 68 of 79 | ● Standard (Full-face AAM tested but no numbers; resolution effect untested.) |
| M06 Decoding | AAM and sieve features, word HMMs | HMM with hand-crafted features |  | ● Standard (The group's own AAM and sieve features, as in the target's ref. 3 (Matthews et al. 2002).) |
| M07 Runtime aids | Closed 26-letter vocabulary, no LM | Word HMMs, no LM |  | ● Standard (Chance about 3.8% (inference).) |
| M08 Output | Isolated letter | Word classes |  | ● Standard (Inherited.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt labels | Corpus references |  | ● Standard (Inherited.) |
| M12 Evaluation | Three speaker partitions on one corpus | Speaker-independent test named, of 79 | 32 of 79 | ● Standard (Design precedes it [@meier1997preprocessing]; five speakers; two inconsistent SI figures.) |
| M13 Hardware & limits | Laboratory, near-ideal (Sec. 6) | Laboratory study |  | – Not applicable (Authors' own caveat.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes evaluation (M12), running speaker-dependent, multi-speaker and speaker-held-out tests on one five-speaker corpus, and adaptation (M03), MLLR of visual HMMs to held-out speakers; both are standard. Held-out-speaker visual-only tests were routine on Tulips1 [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), and MAP+MLLR with feature mean normalisation of visual HMMs comes from the paper's own reference [[5]](#ref-5). What lasts is the AVLetters2 five-fold speaker-held-out protocol [[6]](#ref-6), [[7]](#ref-7). The main problem is internal: Sec. 3 gives speaker-independent AAM accuracy 0.21, Table 2's held-out column averages 0.083 (inference) with no feature named, and later work quotes the lower figure [[6]](#ref-6), [[7]](#ref-7). "Red herring" (Sec. 6) rests on five speakers from one sitting and settings chosen on the test folds.

## Against the field, component by component

### M12 Evaluation: three speaker partitions on one corpus

**Usual approach:** Of 79 prior lip-reading decoders (mention counts, pattern match, Appendix), 32 name speaker-independent tests, 18 speaker-dependent and 15 multi-speaker; the authors call multi-speaker testing "widely adopted" (Sec. 3), the protocol of their group's AVletters work [[8]](#ref-8).

**State of the art:** Under this protocol Petridis et al. (2019) report 36.8% (SD 2.9), the mean of ten runs of an end-to-end model on per-subject mean-subtracted images [[6]](#ref-6) [later]; with a 3/1/1 speaker split Makar and Vashkevich (2026) report 14.3% [[7]](#ref-7) [later]. Against the paper's 0.21, a best setting chosen on the test folds, the gap is about 16 points, against the 8.3% listed for it about 28 (inference).

Luettin et al. held one of 12 Tulips1 subjects out [[2]](#ref-2), as did Vanegas et al. [[3]](#ref-3) and Movellan and Mineiro [[4]](#ref-4); Meier et al. ran within-speaker and round-robin tests on seven speakers [[9]](#ref-9), the design but not the size of the drop. The addition is the matched audio contrast, MFCC 0.87 on the same folds (Sec. 3). Standard errors cover five speakers from one sitting (Sec. 2, Sec. 3); runs are not repeated. Verdict: standard.

### M03 Adaptation: MLLR to a held-out speaker

**Usual approach:** Of the 79 prior decoders (mention counts, pattern match, Appendix), 19 name feature or speaker mean normalisation and 7 MLLR or MAP. The paper applies both, citing its source (Sec. 4): MAP+MLLR and visual mean normalisation on 49 subjects [[5]](#ref-5), with up to 160 of 182 utterances (Table 2).

**State of the art:** Luo et al. (2023) reach 90.45% on LRW-ID (500 words, 20 unseen speakers, disjoint adaptation and test sets) with 5 minutes of adaptation data, from 87.91% [[10]](#ref-10) [later]; the paper's MLLR column (0.324 to 0.894, split unstated) is not comparable (inference).

Potamianos and Neti adapted HMMs trained on 239 normal-speech subjects to one speech-impaired subject, visual-only digit WER 48.016% to 16.667% (MLLR) and 8.531% (Mat+MAP+MLLR) on separate test data [[11]](#ref-11); Lucey et al. used per-speaker MLLR on CUAVE, test speakers seen (MRDCT 42.74% to 21.03% WER) [[12]](#ref-12). The authors note that the best counts (160, 145, 160, 115, 160) are "substantial fractions" of the data (Sec. 4); the review adds that they are picked by test accuracy and no adaptation/test split is given. Verdict: standard.

### M05 Camera and region: 1920×1080 capture, mouth-only AAM

**Usual approach:** 68 of 79 prior decoders name a mouth or lip RoI; one fed whole-face AAM features to the recognizer, "with limited success" [[13]](#ref-13); 0 name high-definition capture and 11 standard-definition frame sizes (mention counts, Appendix).

**State of the art:** Zhang et al. (2022) find face better than lip input on LRS3, 34.6% against 40.3% visual-only WER, with face-and-audio pretraining targets and 433 h labelled [[14]](#ref-14) [later].

Mouth-only AAMs are reported to beat full-face AAMs, with no full-face number (Sec. 3). Features come from a native-scale AAM fit (Sec. 2), but resolution is not varied, so the value of 1920×1080 is untested. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read isolated letters, five speakers | Read speech | – | standard |
| M02 Training-only supervision | Hand-labelled AAM landmarks | Hand-labelled shape models | – | standard |
| M03 Training and adaptation | Mean normalisation and MLLR to a held-out speaker | Mean normalisation, of 79 (pattern match 19) | [[10]](#ref-10) (2023): LRW-ID 90.45%, 5 min adaptation | standard |
| M04 Use-time action | Segmented isolated letters, offline | Isolated words | – | standard |
| M05 Sensors | 1920×1080 video; mouth-only AAM | Mouth or lip RoI, of 79 (pattern match 68) | [[14]](#ref-14) (2022): LRS3 face 34.6% vs lip 40.3% WER | standard |
| M06 Processing and decoding | AAM and sieve features, word HMMs | HMM with hand-crafted features | – | standard |
| M07 Lexicon and LM | Closed 26-letter vocabulary, no LM | Word HMMs, no LM | – | standard |
| M08 Output | Isolated letter | Word classes | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Prompt labels | Corpus references | – | standard |
| M12 Evaluation | Three speaker partitions on one corpus | Speaker-independent test named, of 79 (pattern match 32) | [[6]](#ref-6) (2019): AVLetters2, speaker held out, 36.8% mean of ten runs | standard |
| M13 Device and cost | Laboratory, near-ideal (Sec. 6) | Laboratory study | – | not applicable |

## Where the claims outrun the evidence

- **Two speaker-independent figures.** Sec. 3 gives AAM (0.21, 0.05) and Sieve (0.06, 0.01); the Table 2 column (0.044 to 0.132) matches neither, so the later 8.3% [[6]](#ref-6) and 8.0% [[7]](#ref-7) rest on it (inference).
- **Selection on test folds.** States and mixtures are "varied systematically to find the best classifier" (Sec. 3) over 160 AAM and 1,440 Sieve combinations (Table 1), with no validation set.
- **"Over-estimated" (Sec. 4)** holds for multi-speaker work, not for held-out-speaker Tulips1 tests [[2]](#ref-2), though on 4 digits.
- **Visemes.** "Incorrect" static visemes (Sec. 3) rest on speaker-dependent B/P results without a confusion matrix; SOM groups are a manual segmentation (Fig. 6).
- **No chance level.** Chance is about 0.038; held-out speakers 2 and 4 score 0.0495 and 0.044 (Table 2) (inference).
- **Speaker identity** (Fig. 4) rests on one letter; Lucey et al. showed it for DCT features [[12]](#ref-12).

## What the field needs next

- M12: per-fold AVLetters2 results with chance and repeated runs, settings fixed on held-out speakers [[6]](#ref-6).
- M03: adaptation curves on disjoint utterances, as LRW-ID does [[10]](#ref-10).
- M05: full-face against mouth input, native against downsampled video.

## Questions for the authors

- Which features and HMM settings produced Table 2, and how does it relate to the 0.21 of Sec. 3?
- Which utterances adapted the HMMs and which were scored?
- What did the full-face AAMs score?
- Which data fitted the AAM normalisation?

## Appendix: literature search

Population (one for all topics): lip-reading, VSR or AVSR decoders with camera input whose ledger text or title names the task, plus 22 decoders found by a full-text check of folders dated 2009 or earlier; versions merged; non-decoders removed by a checked list (perception, neuroimaging, education, speaker identification or verification, synthesis, tracking, voice activity detection, corpora, enhancement, separation, toolboxes, surveys) and by a recognizer-term filter, hand-checked for prior and [concurrent] studies; target excluded. Dating against 2008-09: prior before 2008-03, [concurrent] 2008-03 to 2009-03, [later] after; months from arXiv ids and ISCA venues (September), six 2008–2009 journal and book items checked by hand. Result: 79 prior, 10 [concurrent], 808 [later]. Counts are full-text mention counts, related-work mentions included.

**M12, lipreading-speaker-dependence-protocol**. Inclusion rule: the population classified by the evaluation partition its full text names (speaker-independent, speaker-dependent, multi-speaker, cross-validation or round robin) and by variability reporting; prior studies naming both speaker-independent and speaker-dependent tests read by hand. Ledger: slot-filled M12 6960 unique studies; pattern match 975 unique studies. Prior (79): speaker-independent 32, speaker-dependent 18, multi-speaker 15, cross-validation or round robin 13, standard deviation, standard error, interval or significance 16; both partitions named 9, of which 2 measure visual-only held-out speakers next to within-speaker or adapted models [[9]](#ref-9), [[11]](#ref-11). [Concurrent] (10): speaker-independent 6. [Later] (808): speaker-independent 271, speaker-dependent 212, multi-speaker 182. Usual design: speaker-independent test named, 32 of 79 (pattern match). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[9]](#ref-9), [[11]](#ref-11); state of the art [[6]](#ref-6), [[7]](#ref-7). Known-item recall 1.0.

**M03, visual-speech-speaker-adaptation**. Inclusion rule: the population classified by how it adapts or normalises a visual recognizer to a speaker: MLLR or MAP, feature or speaker mean normalisation, fine-tuning on target-speaker data, speaker embeddings or adaptors, adversarial speaker removal; acoustic-only adaptation excluded. Ledger: slot-filled M03 1526 unique studies; pattern match 76 unique studies. Prior (79): mean normalisation 19, speaker adaptation named 8, MLLR or MAP 7, fine-tuning 0, embeddings or adaptors 0, adversarial 0. [Concurrent] (10): mean normalisation 5. [Later] (808): speaker adaptation named 77, embeddings or adaptors 73, adversarial 25, MLLR or MAP 18. Usual design: mean normalisation, 19 of 79 (pattern match). Read: [[11]](#ref-11), [[12]](#ref-12); cited by the target: [[5]](#ref-5); state of the art [[10]](#ref-10). Known-item recall 1.0.

**M05, visual-speech-roi-selection**. Inclusion rule: the population classified by the facial region its full text names (mouth or lip RoI, lower face, whole face) and by capture resolution named; whole-face hits read by hand. Ledger: slot-filled M05 7329 unique studies; pattern match 1108 unique studies. Prior (79): mouth or lip RoI 68, whole face 14 (whole-face features as decoder input 1 [[13]](#ref-13)), lower face 13, high definition 0, standard-definition frame sizes 11. [Concurrent] (10): whole face 1, used for tracking only. [Later] (808): high definition 92. Usual design: mouth or lip RoI, 68 of 79 (pattern match). Read: [[13]](#ref-13); state of the art [[14]](#ref-14). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
2. <a id="ref-2"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Proc. International Conference on Spoken Language Processing (ICSLP 1996)*, 1996. <https://www.isca-archive.org/icslp_1996/luettin96_icslp.html> Tulips1, one of 12 subjects held out per run. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
3. <a id="ref-3"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *Proc. International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. <https://www.isca-archive.org/icslp_1998/vanegas98_icslp.html> Tulips1, leave-one-subject-out tests. [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
4. <a id="ref-4"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Tulips1, jackknife leaving a subject out. [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md) [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md)
5. <a id="ref-5"></a>Potamianos, G., Potamianos, A. “Speaker adaptation for audio-visual speech recognition.” *Proc. 6th European Conference on Speech Communication and Technology (Eurospeech 1999)*, 1999, 1291-1294. doi:[10.21437/Eurospeech.1999-330](https://doi.org/10.21437/Eurospeech.1999-330). Cited by the target as [16] (Sec. 4; Table 2 caption); described from its published abstract.
6. <a id="ref-6"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). AVLetters2 under the target's speaker-held-out protocol; arXiv 2019, journal 2020. [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
7. <a id="ref-7"></a>Makar, D., Vashkevich, M. “Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition.” *Doklady BGUIR*, 2026, 24(1), 75-82. doi:[10.35596/1729-7648-2026-24-1-75-82](https://doi.org/10.35596/1729-7648-2026-24-1-75-82). AVLetters2, five speaker-held-out folds (three train, one validation, one test). [later] [wiki: bguir-2026-makarvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bguir-2026-makarvsr/article.md) [wiki: w7133723049-doklady](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7133723049-doklady/article.md)
8. <a id="ref-8"></a>Matthews, I., Cootes, T. F., Bangham, J. A., Cox, S., Harvey, R. “Extraction of visual features for lipreading.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2002, 24(2), 198-213. doi:[10.1109/34.982900](https://doi.org/10.1109/34.982900). Same group; cited by the target as [3] for the features, the AVLetters result and the multi-speaker protocol.
9. <a id="ref-9"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> German letter spelling; speaker-dependent and round-robin speaker-independent visual-only tests on seven speakers. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
10. <a id="ref-10"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). LRW-ID and GRID unseen-speaker adaptation. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
11. <a id="ref-11"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Speaker-independent visual-only HMMs adapted to one speech-impaired subject with MLLR and MAP. [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
12. <a id="ref-12"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Per-speaker MLLR on visual-only CUAVE digit HMMs; speaker separation in DCT features. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
13. <a id="ref-13"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Workshop 2000 Final Report).” *IDIAP Research Report IDIAP-RR 00-35*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Whole-face AAM features against mouth pixel features. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
14. <a id="ref-14"></a>Zhang, J., Wan, G., Pan, J. “Is Lip Region-of-Interest Sufficient for Lipreading?.” *Proc. International Conference on Multimodal Interaction (ICMI 2022)*, 2022, 368-372. doi:[10.1145/3536221.3556571](https://doi.org/10.1145/3536221.3556571). arXiv:[2205.14295](https://arxiv.org/abs/2205.14295). Face against lip input on LRS3 with AV-HuBERT pretraining. [later] [wiki: arxiv-2205.14295](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.14295/article.md)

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
- [`components/M05/visual-speech-roi-selection.csv`](../../components/M05/visual-speech-roi-selection.csv): M05 topic "visual-speech-roi-selection", every candidate paper with its decision (7329 slot-filled, 1108 pattern match, usual design in 133, 8 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Other sensors

- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding (M06) and F1/F2 output (M08) are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.
- [Decoding spoken words using local field potentials recorded from the cortical surface](../decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/) (2010). Micro-ECoG closed-set word decoding (M05, M06) departs from 2009 intracortical formant decoding and clinical grids but stays standard: one patient, one split, selection on test data.
- [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../modeling-coarticulation-in-emg-based-continuous-speech-recognition/) (2010). Bundled phonetic-feature streams (M06) are new among non-acoustic recognizers but transfer acoustic-ASR clustering; test-set tuning inflates the gain; speaker-independent and silent claims untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining (M05, M04, M03) are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification (M06) is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.
- [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/) (2011). Paired covert/overt vowel and consonant-class decoding on ECoG (M04) is ahead as a 2011 protocol; best-of-47–64-electrode selection and prompt-only covert labels make its gains upper bounds.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
