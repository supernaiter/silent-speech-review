# Alternative Visual Units for an Optimized Phoneme-Based Lipreading System

Helen L. Bear, Richard Harvey. Applied Sciences 9(18), 3870, 2019. [doi:10.3390/app9183870](https://doi.org/10.3390/app9183870) · [arXiv:1909.07147](https://arxiv.org/abs/1909.07147)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | RM sentences read by 12 RMAV speakers | Read sentences, small speaker sets |  | ● Standard |
| M02 Teacher signal | Phoneme transcripts from the BEEP dictionary, flat start | Dictionary-derived labels |  | ● Standard |
| M03 Train / calibrate | Viseme HMMs copied into phoneme HMMs and retrained | Flat start in own unit; viseme-to-phoneme copy among 242 prior | 1 of 242 | ● Standard (The authors' 2016 method, new then.) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard |
| M05 Sensing | Lip AAM features | Camera mouth region |  | ● Standard (Group's AAM lineage.) |
| M06 Decoding | HTK HMMs, three states, five mixtures | HMM recognisers |  | ● Standard |
| M07 Runtime aids | Bigram viseme, phoneme or word networks | Word bigram or n-gram |  | ● Standard (Unit table mislabels scores.) |
| M08 Output | Per-speaker confusion-derived units, 2 to 45 per set | Fixed map or phoneme set; data-driven size sweep among 242 prior | 2 of 242 | ● Standard (Repeats the 2015 sweep.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | RM transcripts via BEEP pronunciations | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Ten folds with replacement, HTK correctness | Folds or fixed splits, accuracy or error rate |  | ● Standard (Mixed scoring units.) |
| M13 Hardware & limits | Offline laboratory recordings | Offline |  | – Not applicable (No device claim.) |

</details>

## Verdict

Judged at its 2019 date as an extended journal version, the paper's headline [[1]](#ref-1), 0.09-0.10 mean word correctness for phoneme models initialised from visual-unit models against 0.059 for flat-started ones (12 RMAV speakers, speaker-dependent, word bigram network), was level with the best matched result only because it repeats the authors' ICASSP 2016 figure of 0.0905-0.0995 for the same system and speakers [[2]](#ref-2), where the design was new; no later study reports this protocol (Appendix). Two comparators sit far higher but are not on the same footing: a speaker-independent deep-network result of about 53% word accuracy on the same corpus, listed by [[3]](#ref-3), and the authors' own 26.67-41.53% "word correctness" for viseme classifiers on the same speakers [[4]](#ref-4), scored against a viseme transcription and irreconcilable with their 0.03-0.06 here and 4.74-8.04% in 2018 [[5]](#ref-5). Both changed components are standard: the unit-size sweep (M08) is the 2015 experiment [[6]](#ref-6) and the viseme-to-phoneme model copy (M03) the 2016 method [[2]](#ref-2). The strongest overreach is the phoneme-network gain of 0.17-0.18 (Sec. 10), whose figures fit a phoneme-correctness score minus a word-correctness baseline<!--calc-->. The word-network gain of 0.031-0.040 holds as measured, but no control separates it from the doubled number of re-estimation passes (Sec. 8).

## Against the field, component by component

### M03 Training: viseme-initialised phoneme models

**Usual approach:** models trained from a flat start in their own unit; 1 of 242 earlier lip-reading decoders copies trained viseme models into phoneme models, the authors' 2016 paper, re-reported twice [[7]](#ref-7) [[8]](#ref-8) (Appendix). HMM recipes already clone trained monophone models into context-dependent models [[9]](#ref-9).

**State of the art:** the best result with this design is the 2016 one, 0.0905-0.0995 mean word correctness [[2]](#ref-2), which this article repeats; none of the 549 [later] decoders uses the design (Appendix).

Every step in Sec. 8 matches the 2016 method [[2]](#ref-2), and Table 9 is the 2016 Table 2 rounded, with one row misprinted: 0.26 (min) and 0.24 (max) for 0.2253 and 0.2367. Verdict: standard; the method was first shown in 2016, and in 2019 it is a repeat. With a word network the gain is +0.031 to +0.040 over 0.059 (Sec. 10), about 53-68% relative<!--calc-->, which Sec. 10 overstates as "almost double". The hierarchical models get 22 re-estimation passes against 11 for the baseline<!--calc-->. Sec. 4.1 asserts that more than 11 passes overfit, but shows no flat-started phoneme model at 22 passes, so the gain is not shown to come from the visual units.

### M08 Output units: size sweep of confusion-derived units

**Usual approach:** one viseme map or phoneme set fixed in advance; 2 of 242 earlier decoders sweep a data-driven unit inventory over its size: this group's 2015 sweep [[6]](#ref-6) and Spanish vocabularies of 28, 23, 20, 16 and 14 classes [[10]](#ref-10) (Appendix).

**State of the art:** no later matched number exists on RMAV (Appendix); by 2017 unit comparisons had moved to deep-network recognisers, where phoneme units beat viseme units [[11]](#ref-11).

Sections 3-6 restate the 2015 experiment, down to the ten-unit map of Speaker 1 (Table 4) [[6]](#ref-6); the 11-to-36 sweet spot is already in the 2016 paper [[2]](#ref-2). Verdict: standard. The claimed optimum "not related to any of the conventional viseme definitions" (Sec. 6) rests on word correctness of 0.05-0.07 at the phoneme end (Table 6), and the authors concede that phoneme superiority "has not been shown in our results with significance" (Sec. 6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | RM sentences read by 12 RMAV speakers | Read sentences, small speaker sets | – | standard |
| M02 Training-only supervision | Phoneme transcripts from the BEEP dictionary, flat start | Dictionary-derived labels | – | standard |
| M03 Training and adaptation | Viseme HMMs copied into phoneme HMMs and retrained | Flat start in own unit; viseme-to-phoneme copy among 242 prior (1) | 0.0905-0.0995 word correctness, same system [[2]](#ref-2) | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Lip AAM features | Camera mouth region | – | standard |
| M06 Processing and decoding | HTK HMMs, three states, five mixtures | HMM recognisers | – | standard |
| M07 Lexicon and LM | Bigram viseme, phoneme or word networks | Word bigram or n-gram | – | standard |
| M08 Output | Per-speaker confusion-derived units, 2 to 45 per set | Fixed map or phoneme set; data-driven size sweep among 242 prior (2) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | RM transcripts via BEEP pronunciations | Corpus transcripts | – | standard |
| M12 Evaluation | Ten folds with replacement, HTK correctness | Folds or fixed splits, accuracy or error rate | – | standard |
| M13 Device and cost | Offline laboratory recordings | Offline | – | not applicable |

## Where the claims outrun the evidence

- Fig. 9's caption ties the scoring unit to the network unit, and the 2016 paper measures phoneme correctness for its phoneme-network series [[2]](#ref-2). The 0.17-0.18 gain in Sec. 10 equals 0.2253-0.2367 minus the 0.059 word-correctness baseline<!--calc-->, while Table 9's own effect for the phoneme network is 0.02. Table 6, the baseline's source, is captioned phoneme correctness although the sentence before it calls the values word correctness.
- Table 8 heads all six cells Cw, but the 2016 source measured each in the classifier's unit [[2]](#ref-2): only the word-classifier row is word correctness, and the phoneme-classifier, word-network cell (0.20) is phoneme correctness, against 0.059 for that pairing in Sec. 10. The Sec. 11 conclusion that phoneme and word networks give "without significantly different accuracy" therefore compares unlike units; the table carried the same label in 2018 [[12]](#ref-12).
- Sec. 4.3 says reusing the folds prevents "mixing the training and test data", but the map tested on each fold is built from the summed test-sample confusions of all ten folds (Secs. 4.1-4.2), so the size curve and the 11-35 range (Sec. 7) can favour sizes fitted to test data.
- "More than random chance" for three of 12 speakers with an optimum at 11-20 units (Sec. 6) has no test.

## What the field needs next

- M03: phoneme models trained for the same 22 passes<!--calc--> and phoneme models initialised from one pooled model, scored in word correctness.
- M08: units derived from confusions on an inner split of the training folds, then a size sweep on untouched test folds with a paired test across speakers.

## Questions for the authors

- Should the Table 9 row "Phonemes + phoneme net 0.26 0.24" read 0.23 and 0.24<!--calc-->?
- What scoring unit and network give the 26.67-41.53% of the 2017 paper [[4]](#ref-4)?

## Appendix: literature search

Population for both topics: one filtered lip-reading decoder population (optical-camera input with lip reading, VSR or AVSR in the record or a lip-reading title; non-decoders removed by a checked list and a recognizer-term filter; versions merged by key, real title and a checked pair list; target excluded), dated against 2019-09: 238 prior with source text, 40 [concurrent], 549 [later], 21 date unresolved; six decoders the target cites that the collection lacks are added as prior with no source text, giving 244 prior; 242 after counting the thesis and 2017 summary that re-report the ICASSP 2016 experiment with it. Known-item recall over the 20 lip-reading decoders the target cites: 14 of 20 (0.7). Keyword counts cover the main text only. Later decoders reporting results on RMAV or LiLiR: 0 of 549.

**M03, viseme-initialised phoneme model training.** Inclusion rule: the decoder's own experiment trains coarse visual-unit models and copies them as the start of finer phoneme models that are retrained; monophone-to-context-dependent cloning is recorded as a related design. Slot-filled 1,526 unique studies; keyword matches 91 unique studies. Keyword matches among 238 prior decoders: viseme initialisation 6, hierarchical or two-pass training 5, model cloning 1, context-dependent units 31; [concurrent] 0, 0, 0, 5. All 9 prior matches read at the matching passage: the design in 1 of 242 (arxiv-1710.01169, re-reported in arxiv-1710.01288 and arxiv-1710.01351), related monophone cloning in 1 [[9]](#ref-9), future-work mention 1 [[11]](#ref-11), 4 unrelated. Later: 0 of 549 with the design; 14 hierarchical or two-pass keyword matches checked, none copies viseme models. Read in full: [[2]](#ref-2) [[7]](#ref-7) [[8]](#ref-8) [[9]](#ref-9).

**M08, viseme-map recognition units (topic table).** Inclusion rule: the decoder's own experiment derives a data-driven unit inventory between visemes and phonemes and recognises speech with it at several sizes; fixed-map comparisons and reuse of a size range are related designs. Keyword matches among 238 prior decoders: viseme units 43, phoneme units 41, data-driven visemes 27, inventory size 14; [concurrent] 0 for all four. All 14 size matches read at the matching passage: the design in 2 of 242 (arxiv-1710.01142, whose sweep arxiv-1710.01169, arxiv-1710.01288 and arxiv-1710.01351 reuse; arxiv-1704.08035), 3 fixed-map comparisons, 1 reuse of the range [[5]](#ref-5), 5 passing mentions. Read in full: [[6]](#ref-6) [[10]](#ref-10) [[3]](#ref-3) [[12]](#ref-12) [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bear, H. L., Harvey, R. “Alternative Visual Units for an Optimized Phoneme-Based Lipreading System.” *Applied Sciences*, 2019, 9(18), 3870. doi:[10.3390/app9183870](https://doi.org/10.3390/app9183870). arXiv:[1909.07147](https://arxiv.org/abs/1909.07147). Target. [wiki: arxiv-1909.07147](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1909.07147/article.md)
2. <a id="ref-2"></a>Bear, H. L., Harvey, R. “Decoding Visemes: Improving Machine Lip-Reading.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2009-2013. doi:[10.1109/ICASSP.2016.7472029](https://doi.org/10.1109/ICASSP.2016.7472029). arXiv:[1710.01169](https://arxiv.org/abs/1710.01169). Prior; same authors; same two-pass training and same Table 2 values. [wiki: arxiv-1710.01169](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01169/article.md)
3. <a id="ref-3"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Prior; its Table 1 lists about 53% word accuracy for LiLiR (12 talkers, 1000 words), citing the speaker-independent SAT and DNN result of Almajai et al. (ICASSP 2016). [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
4. <a id="ref-4"></a>Bear, H. L., Harvey, R. “Phoneme-to-viseme mappings: the good, the bad, and the ugly.” *Speech Communication*, 2017, 95, 40-67. doi:[10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001). arXiv:[1805.02934](https://arxiv.org/abs/1805.02934). Prior; same authors; same 12 RMAV speakers and recipe; reports 26.67-41.53% word correctness for speaker-dependent viseme classifiers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mappings-the-good-the-bad-and-the-ugly) [wiki: arxiv-1805.02934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02934/article.md)
5. <a id="ref-5"></a>Bear, H. L., Harvey, R. “Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals.” *Computer Speech & Language*, 2018, 52, 165-190. doi:[10.1016/j.csl.2018.05.001](https://doi.org/10.1016/j.csl.2018.05.001). arXiv:[1805.02948](https://arxiv.org/abs/1805.02948). Prior; same authors; RMAV word correctness 4.74-8.04% for same-speaker viseme classifiers; keeps unit sets within the 11-35 range. [wiki: arxiv-1805.02948](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02948/article.md)
6. <a id="ref-6"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Prior; same group; the 2-to-45 unit sweep. [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md) [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
7. <a id="ref-7"></a>Bear, H. L. “Decoding visemes: improving machine lip-reading.” *PhD thesis, University of East Anglia*, 2016. arXiv:[1710.01288](https://arxiv.org/abs/1710.01288). Prior; same author; hierarchical training chapter. [wiki: arxiv-1710.01288](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01288/article.md)
8. <a id="ref-8"></a>Bear, H. L. “Understanding the visual speech signal.” *arXiv preprint*, 2017. arXiv:[1710.01351](https://arxiv.org/abs/1710.01351). Prior; same author; summarises viseme-initialised phoneme training. [wiki: arxiv-1710.01351](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01351/article.md)
9. <a id="ref-9"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-visual speech recognition (Johns Hopkins CLSP Summer Workshop 2000 final report).” *IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; cited by the target; monophone models cloned into context-dependent models. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
10. <a id="ref-10"></a>Fernandez-Lopez, A., Sukno, F. M. “Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading.” *Proceedings of the 12th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications (VISIGRAPP 2017), Volume 5: VISAPP*, 2017, 52-63. doi:[10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063). arXiv:[1704.08035](https://arxiv.org/abs/1704.08035). Prior; data-driven viseme vocabularies of five sizes, Spanish. [wiki: arxiv-1704.08035](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08035/article.md)
11. <a id="ref-11"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Prior; cited by the target; phoneme units beat viseme units with DNN-HMMs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
12. <a id="ref-12"></a>Bear, H. L. “Visual speech language models.” *arXiv preprint*, 2018. arXiv:[1809.06800](https://arxiv.org/abs/1809.06800). Prior; same author; the classifier and language-model unit table. [wiki: arxiv-1809.06800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.06800/article.md)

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
- [`components/M03/viseme-initialised-phoneme-model-training.csv`](../../components/M03/viseme-initialised-phoneme-model-training.csv): M03 topic "viseme-initialised-phoneme-model-training", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M08/viseme-map-recognition-units.csv`](../../components/M08/viseme-map-recognition-units.csv): M08 topic "viseme-map-recognition-units", every candidate paper with its decision (3268 slot-filled, 139 pattern match, usual design in 14, 7 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.
- [Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images](../lip-reading-using-committee-networks-with-two-different-types-of-concatenated-frame-blocks/) (2019). Not above the best earlier result: 90.9% on the OuluVS2 phrases against 91.8% for an uncited 2017 model; its landmark-patch gain rests on choices tuned on reported test accuracies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
