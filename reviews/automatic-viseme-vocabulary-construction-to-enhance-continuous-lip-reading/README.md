# Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading

Adriana Fernandez-Lopez, Federico M. Sukno. VISAPP 2017 (VISIGRAPP 2017, Volume 5), pp. 52-63, 2017. [doi:10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063) · [arXiv:1704.08035](https://arxiv.org/abs/1704.08035)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read Spanish phrases, AV@CAR session 2 | Read speech |  | ● Standard (25 phonetically balanced phrases per speaker.) |
| M02 Teacher signal | Frame-level phoneme labels | Forced-alignment labels |  | ✕ Not reported (How frame labels were obtained is not stated.) |
| M03 Train / calibrate | Bagged LDA, retrained on merged classes | Supervised training on the target corpus |  | ● Standard (100 LDA classifiers per bagging run.) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard (No audio at test.) |
| M05 Sensing | Frontal camera, mouth region | Camera mouth region |  | ● Standard (Region normalised to 48 x 64 pixels.) |
| M06 Decoding | DCT and SIFT features, bagged LDA, likelihood-weighted Viterbi | Classifier posteriors into an HMM decoder |  | ● Standard (Classifier likelihoods in the Viterbi search credited with up to 20% (Sec. 3.3.4).) |
| M07 Runtime aids | Word decoding not stated | Lexicon and word network stated |  | ✕ Not reported (The 23% word rate has no stated lexicon or language model.) |
| M08 Output | Automatic 20-viseme vocabulary from training confusions | Fixed map, tied with data-driven grouping | 8 of 18 | ● Standard (Same merging scheme as [@bear2015finding], which used held-out confusions; confusion-derived maps in [@bear2014which].) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | SAMPA transcriptions, 28 phonemes | Corpus transcripts |  | ● Standard (Two phonemes dropped for lack of samples.) |
| M12 Evaluation | Same 19 speakers in training and test | Speaker-dependent split |  | ● Standard (AV@CAR has 20 speakers; one left out without reason. Vocabulary-size selection data not stated.) |
| M13 Hardware & limits | Offline laboratory | Offline |  | – Not applicable (No device or cost claim.) |

</details>

## Verdict

The paper [[1]](#ref-1) reports 58% viseme, 47% phoneme and 23% word recognition on continuous Spanish read speech (AV@CAR session 2, the same 19 speakers in training and test), a corpus on which no other group has reported a visual-only result (Appendix; the authors extended the study in 2019 [[2]](#ref-2)), so it had no shared measure at publication and has none today; the closest protocol now, VLRF (AV@CAR-based sentences, 20/5 per-speaker split), reaches 21.8% WER with characters, 1,021 hours of training video and a character language model [[3]](#ref-3) [later], a scale unlike the target's word recognition rate. The one changed component, the output vocabulary (M08), is standard: merging the most confused pair step by step, vowels and consonants nominally apart, over a sweep of set sizes is the algorithm Bear, Harvey and Lan ran on continuous English sentences in 2015 [[4]](#ref-4), and confusion-derived maps were already in Bear et al. 2014 [[5]](#ref-5), which the target cites for other points only, so its claimed contrast with the literature does not hold. The "optimal viseme vocabulary for Spanish" of 20 visemes rests on five candidate sizes, one corpus and selection data the paper does not name (Sec. 3.3.2). The 23% word rate has no stated decoding (no lexicon, word network or language model in Sec. 2.2.3 or 3.3), yet it is set beside 17.49% on English IBM ViaVoice (Sec. 4). What survives is a data point: a Spanish vocabulary of 20 classes from 28, which the authors leave unassigned between language and method (Sec. 4).

## Against the field, component by component

### M08 Output: viseme vocabulary from recognizer confusions

**Usual approach:** the 18 earlier recognisers with grouped visual classes split evenly: 8 take a fixed linguistic or perceptual map, as in Cappelletta and Harte's comparison of published maps [[6]](#ref-6), and 8 derive the grouping from data, 4 of them from recognizer confusions, all from one group (Appendix). The paper takes the data-driven route, merging on its training-set confusions (Sec. 2.2.3).
**State of the art:** the best continuous Spanish lip reading today (2025) uses no visemes: a character-output model reaches 21.8% WER on VLRF's speaker-dependent partition, against 59.7% for the same authors' earlier HMM system on that partition (Table II) [[3]](#ref-3).

Bear et al. 2014 built talker-dependent maps "based upon phoneme confusion matrices generated by a visual-only automated recognition system", with a variant that keeps vowels and consonants apart (Sec. 5) [[5]](#ref-5). Bear, Harvey and Lan 2015 "merge phonemes by looking for the two most confused phonemes", forbid vowel-consonant merges and test every set size from 45 down to two on continuous sentences (Sec. 3.2) [[4]](#ref-4); the ICASSP 2016 follow-up builds on those sets [[7]](#ref-7), and on English sentences intermediate units beat both visemes and phonemes [[4]](#ref-4). The target differs mainly in pooling over 19 speakers, in language, in a coarser sweep of 28, 23, 20, 16 and 14 classes (Fig. 5), and in taking confusions from the training set's own classification (Sec. 2.2.3) rather than from ten held-out folds [[4]](#ref-4). Pooling runs against the 2015 finding that the 10-20 range was optimal for only 3 of 12 speakers (Sec. 4) [[4]](#ref-4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read Spanish phrases, AV@CAR session 2 | Read speech | – | standard |
| M02 Training-only supervision | Frame-level phoneme labels | Forced-alignment labels | – | not reported |
| M03 Training and adaptation | Bagged LDA, retrained on merged classes | Supervised training on the target corpus | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Frontal camera, mouth region | Camera mouth region | – | standard |
| M06 Processing and decoding | DCT and SIFT features, bagged LDA, likelihood-weighted Viterbi | Classifier posteriors into an HMM decoder | – | standard |
| M07 Lexicon and LM | Word decoding not stated | Lexicon and word network stated | – | not reported |
| M08 Output | Automatic 20-viseme vocabulary from training confusions | Fixed map, tied with data-driven grouping (8) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | SAMPA transcriptions, 28 phonemes | Corpus transcripts | – | standard |
| M12 Evaluation | Same 19 speakers in training and test | Speaker-dependent split | – | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- Sec. 1.1 sets the method against literature where visemes were defined "manually" or "semi-automatically"; the same confusion-driven merging appears in [[5]](#ref-5) (Sec. 5), which the paper cites, and in [[4]](#ref-4), which it does not.
- "The optimal viseme vocabulary for Spanish is composed by 20 visemes" (Abstract) rests on one corpus, one speaker pool and five sizes; whether Figs. 5-6 were scored on training folds or on the 95 test sentences is not stated (Sec. 3.3.2).
- The headline 0.58 viseme and 0.47 phoneme accuracies appear in the results only in the feature comparison, which Sec. 3.3.3 runs as 4-fold cross-validation on the training set; no separate figure for the held-out sentences is given.
- The 23% word rate is set beside 17.49% on IBM ViaVoice (Sec. 4) across language, corpus and speaker regime, with no stated word decoding; the authors note that language differences hinder comparison (Sec. 4).
- AV@CAR has 20 speakers (Sec. 1.1, 3.1); the split uses 19 without saying why one was left out. All test speakers are training speakers (Sec. 3.1), so "multi-speaker" means a pooled speaker-dependent test.
- The vowel-consonant merge ban of Sec. 2.2.3 sits beside a class "o,u,w" (Table 2); the class of the glides /j/ and /w/ is not stated (Sec. 3.2).

## What the field needs next

- M08: per-speaker and pooled confusion vocabularies on one AV@CAR split, against phoneme and character units, set size chosen on held-out folds.
- M07: word scores with a stated lexicon and language model, comparable with character-output systems on VLRF.
- M12: a leave-speakers-out split of AV@CAR session 2, where a pooled vocabulary would matter.

## Questions for the authors

- How were phoneme sequences turned into words for the 23% figure: which lexicon, grammar or language model?
- On which data were the vocabulary sizes in Figs. 5 and 6 compared?
- Are the 0.58 and 0.47 accuracies cross-validation results on the training set or results on the 95 test sentences?
- How were frame-level phoneme labels obtained?
- Can a test sentence occur in another speaker's training data?
- Were /j/ and /w/ treated as vowels or consonants?

## Appendix: literature search

Target dated 2017-02 (VISAPP 2017, Porto, 27 February 2017; arXiv v1 2017-04): prior before 2016-08, [concurrent] 2016-08 to 2017-08, [later] after 2017-08.

- M08 lipreading-data-driven-visual-class-grouping (topic table, appended). Inclusion rule: studies that recognise, or derive for recognition, grouped visual speech classes from lip video or lip-shape features, merged by real title; design = fixed linguistic or perceptual map versus data-driven grouping (visual features or models, or recognizer confusions); synthesis, perception studies, reviews, compiling theses and decoders of ungrouped words, phrases or digits excluded; every work the target cites decided. Collection counts: slot-filled 3261, keyword matches 49 unique studies, plus the target's cited works and one same-group study without the title keywords [[4]](#ref-4). Dated population: 18 prior, 1 [concurrent], 13 [later]. Prior design counts (confirmed): fixed map 8, data-driven 8 (recognizer confusions 4, all one group; visual features or models 4, Hazen et al. 2004 as described in [[6]](#ref-6)), decision-tree mixture 1, not located 1; iterative pairwise confusion merging with a sweep over set sizes 1 [[4]](#ref-4). Usual design: none in the majority; fixed map 8 of 18. Target's reference list: 47 works decided, 7 included. Read: [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6) (prior), [[3]](#ref-3) (later). Known-item recall 1.0 (3 of 3 cited grouping recognisers held in the collection). Corpus search: 23 records, 16 unique studies name AV@CAR (one false hit); none reports a visual-only result on it besides the target; the authors' extended 2019 chapter [[2]](#ref-2) has no record in the collection.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fernandez-Lopez, A., Sukno, F. M. “Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading.” *Proceedings of the 12th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications (VISIGRAPP 2017), Volume 5: VISAPP*, 2017, 52-63. doi:[10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063). arXiv:[1704.08035](https://arxiv.org/abs/1704.08035). Target. [wiki: arxiv-1704.08035](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08035/article.md)
2. <a id="ref-2"></a>Fernandez-Lopez, A., Sukno, F. M. “Optimizing Phoneme-to-Viseme Mapping for Continuous Lip-Reading in Spanish.” *Computer Vision, Imaging and Computer Graphics - Theory and Applications (VISIGRAPP 2017 revised selected papers), Communications in Computer and Information Science 983*, 2019, 305-328. doi:[10.1007/978-3-030-12209-6_15](https://doi.org/10.1007/978-3-030-12209-6_15). Later; same authors; extended version of the target. [later]
3. <a id="ref-3"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Later; best continuous Spanish video-only result on a speaker-dependent split (VLRF). [later] [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
4. <a id="ref-4"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Prior; not cited by the target; deciding prior for M08. [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md) [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
5. <a id="ref-5"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014)*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Prior; cited by the target; deciding prior for M08. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading) [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
6. <a id="ref-6"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322-329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; fixed published maps compared on continuous speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
7. <a id="ref-7"></a>Bear, H. L., Harvey, R. “Decoding Visemes: Improving Machine Lip-reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2016)*, 2016, 2009-2013. doi:[10.1109/ICASSP.2016.7472029](https://doi.org/10.1109/ICASSP.2016.7472029). arXiv:[1710.01169](https://arxiv.org/abs/1710.01169). Prior; same group as Bear, Harvey and Lan 2015. [wiki: arxiv-1710.01169](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01169/article.md)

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
- [`components/M08/lipreading-data-driven-visual-class-grouping.csv`](../../components/M08/lipreading-data-driven-visual-class-grouping.csv): M08 topic "lipreading-data-driven-visual-class-grouping", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Combining Multiple Views for Visual Speech Recognition](../combining-multiple-views-for-visual-speech-recognition/) (2017). Below the best when published: 83.3% of OuluVS2 phrases with fused camera views, against 86.4% from one view before and 96.8% today. Its word-level scores contradict their own definitions.
- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM, which became the field default, and per-step training are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units and DNN-HMM are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [End-To-End Visual Speech Recognition With LSTMs](../end-to-end-visual-speech-recognition-with-lstms/) (2017). Top result on the standard CUAVE speaker split (78.6% vs 68.7%) and first on the OuluVS2 12-speaker split; the large gain from its difference-image stream rests on one run per setting.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
