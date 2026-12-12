# A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction

Shiqiang Liu, Terry Fawden, Rong Zhu, George G. Malliaras, Manohar Bance. *Science Advances* 10(26), eado9576, 2024. [doi:10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 93 words x 20 voiced repetitions | Recorded utterances of each user |  | ● Standard (No sentence recordings from test users.) |
| M02 Teacher signal | Class labels | Text or class labels |  | ● Standard (Labels from prompts.) |
| M03 Train / calibrate | Sentences assembled from word recordings | Recorded sentence or phrase data | 33 of 33 | ▲ Ahead (Ahead within body-worn sensing; no sentence held out.) |
| M04 Use-time act | Voiced in all scored trials | Silent articulation |  | ▼ Behind (Silent speaking only in a movie.) |
| M05 Sensing | Lip, chin, head IMUs; relative angles | Raw accelerometer outputs |  | ● Standard (Baseline lacks gyroscopes; figure-only.) |
| M06 Decoding | TCN softmax over 93 fixed sentences | Phrase classes (closed); word sequences (open) |  | ▼ Behind (Behind open-vocabulary decoders.) |
| M07 Runtime aids | Closed set of 93 classes | Lexicon or language model |  | ● Standard (Set fixed by the classifier.) |
| M08 Output | Sentence or word class on screen | Text or labels |  | ● Standard |
| M09 Confirmation | Result display only | None |  | – Not applicable (Offline scoring.) |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | Prompted words and sentences | Prompted text |  | ● Standard |
| M12 Evaluation | Accuracy, mean and SD; random folds | Accuracy per participant |  | ● Standard (One sitting; no repeated runs.) |
| M13 Hardware & limits | Headband, taped IMUs, 85.7 ms | Wearable prototype |  | ● Standard (Lab prototype.) |

</details>

## Verdict

At publication this was the first sentence decoder trained only on sentences spliced from isolated word recordings (Appendix): 92.0% on 93 spoken sentences, n = 7 [[1]](#ref-1). The closest earlier closed-set results trained on recorded phrases: 97.17% on 33 silently read phrases with HD-sEMG and CTC decoding [[2]](#ref-2), and 96.67% to 100% on 60 mouthed phrases, 3 participants [[3]](#ref-3); no later study reports a matched result. It rests on the training data (M03), ahead within body-worn sensing, where all 33 earlier sentence-level studies train on recorded sentences (Appendix); intracortical work had built synthetic sentences earlier [[4]](#ref-4). The head-referenced inertial sensing (M05) is standard. The decoder (M06) and the speaking condition (M04) are behind the best comparable work: a softmax over 93 fixed sentences outputs no other sentence, which word-sequence decoders did by 2014 [[5]](#ref-5), [[6]](#ref-6), and every scored trial was voiced. The no-training-load claim covers sentences only, since each user records 1,860 word utterances<!--calc-->.

## Against the field, component by component

### M03 Training data: sentences assembled from word recordings

**Usual approach:** All 33 earlier sentence-level studies with body-worn or contact sensors (Appendix) train on recorded sentences or phrases, enlarged by time scaling [[7]](#ref-7) or by masking, noise and scaling [[8]](#ref-8). This paper records only words and builds every training sentence from them.

**State of the art:** Nothing else trains a sentence decoder only on assembled sentences (Appendix); [later] Xie et al. (2025) use concatenation to enlarge recorded data [[9]](#ref-9), and [later] Satterlee et al. (2025) show in EMG and EEG that plain concatenation does not reproduce sentence signals [[10]](#ref-10), as this paper's 25.1% without segmentation also shows.

Outside body-worn sensing the idea is older: Willett et al. (2021) rearranged pieces cut from recorded sentences into synthetic ones [[4]](#ref-4), and Moses et al. (2021) decoded sentences with a word model fitted on isolated words, at 25.6% median word error rate [[11]](#ref-11). Within the population, concatenation joins output speech [[12]](#ref-12) or phone models, not training signals (Appendix). Segmentation carries the design: 66.9 points separate general parameters from none<!--calc-->. Verdict: ahead, by design within body-worn sensing.

### M05 Sensors: lip and chin IMUs referenced to a head IMU

**Usual approach:** The earlier inertial decoders the paper cites feed raw accelerometer outputs (Introduction, ref. 16); this paper adds gyroscopes, a head IMU and relative attitude angles.

**State of the art:** No matched inertial result; nearest is [later] Choi et al. (2026), 92.30 ± 4.64% on 100 mouthed words with five accelerometers [[13]](#ref-13).

A head-motion test supports the fusion: relative pitch stayed below 0.23° while the head pitched from −25.60° to 19.33° (Results). The speech evidence (Fig. 3E) compares against raw accelerometer outputs without gyroscopes, so the gain is not attributable to referencing. Verdict: standard.

### M06 Decoder: one class per sentence

**Usual approach:** Earlier closed-set studies classify whole phrases, for example 60 mouthed phrases [[3]](#ref-3); open-set studies decode word sequences: 11.2% mean silent word error rate [[5]](#ref-5), 8.9% over more than 1200 mouthed phrases from a 2200-word vocabulary, unseen words included [[6]](#ref-6). This paper ends its network in a softmax over 93 sentences (Methods).

**State of the art:** For closed silent phrase sets, 97.17 ± 1.53% on 33 Chinese phrases from 15 subjects with CTC syllable decoding (2023) [[2]](#ref-2); for open sets, 8.9% word error rate (2018) [[6]](#ref-6).

The design is common among closed-set studies, but a new sentence needs a new class, retraining and a recording to fit its segmentation, whereas a handheld acoustic system scored sentences absent from training over 29 words [[7]](#ref-7). Verdict: behind the best comparable work (open-vocabulary decoders).

### M04 Speaking condition: voiced trials

**Usual approach:** The earlier studies read here score silent articulation [[6]](#ref-6), [[5]](#ref-5), [[2]](#ref-2). This paper recorded the voice in all trials; silent speaking appears only in a movie of one participant (Results).

**State of the art:** 97.17% on subvocal phrases (2023) [[2]](#ref-2).

Verdict: behind; no accuracy is reported for silent articulation.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 93 words x 20 voiced repetitions | Recorded utterances of each user | – | standard |
| M02 Training-only supervision | Class labels | Text or class labels | – | standard |
| M03 Training and adaptation | Sentences assembled from word recordings | Recorded sentence or phrase data (33) | – | ahead |
| M04 Use-time action | Voiced in all scored trials | Silent articulation | [[2]](#ref-2) (2023): 97.17%, subvocal phrases | behind |
| M05 Sensors | Lip, chin, head IMUs; relative angles | Raw accelerometer outputs | – | standard |
| M06 Processing and decoding | TCN softmax over 93 fixed sentences | Phrase classes (closed); word sequences (open) | [[2]](#ref-2) (2023): 97.17%, 33 phrases | behind |
| M07 Lexicon and LM | Closed set of 93 classes | Lexicon or language model | – | standard |
| M08 Output | Sentence or word class on screen | Text or labels | – | standard |
| M09 Confirmation | Result display only | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted words and sentences | Prompted text | – | standard |
| M12 Evaluation | Accuracy, mean and SD; random folds | Accuracy per participant | – | standard |
| M13 Device and cost | Headband, taped IMUs, 85.7 ms | Wearable prototype | – | standard |

## Where the claims outrun the evidence

- "No training load on users" covers sentences only; the authors themselves rely on "a limited training word corpus", 93 words 20 times per user [[1]](#ref-1).
- General parameters were fitted on Sub. 1's recordings of the same 93 test sentences (Fig. 4F); "infinite" datasets of any speech are untested for unrecorded sentences [[1]](#ref-1).
- Fig. 4H says all earlier work needed at least 70% of data, yet 60 mouthed phrases were recognized online with at least two training samples each [[3]](#ref-3); the word result, 97.4% with six samples per word (Fig. 3E), uses random folds over repetitions of one sitting.

## What the field needs next

- M03: fit segmentation on one sentence set and test on sentences no participant recorded, against a sequence decoder trained on the same word recordings.
- M04: the same protocol, silently articulated, in a new session.
- M06: a CTC decoder trained on assembled sentences, scored by word error rate on unseen word orders.

## Questions for the authors

- Which sentence samples fitted the individual parameters, given that all actual samples were used for testing (Methods)?
- Were the silent trials of Movie S2 scored?
- Which channels does the accelerometer baseline of Fig. 3E use?
- How many training runs underlie each accuracy?

## Appendix: literature search

- M03, word-concatenation-sentence-training-data (topic table extended). Inclusion rule: sentence or phrase recognition intended for silent use with body-worn, contact or handheld non-video sensors (the target is included although its scored trials are voiced; the speaking condition is recorded per study for M04), classified by how sentence training data are obtained (recorded, recorded and enlarged, or assembled from word recordings); synthesis-only, review, dataset and neuroscience studies excluded; versions merged by title. Counts: 1,526 unique studies slot filled for M03; 54 unique studies keyword matches. Every candidate decided: 43 studies included besides the target (32 earlier, 2 [concurrent], 9 [later]), 7 excluded, 20 merged versions; Meltzner 2018 added from the target's references gives 33 earlier studies, all trained on recorded sentence or phrase data (confirmed design count), one with masking, noise and scaling [[8]](#ref-8). Keyword search for word concatenation over every text in the collection: 159 texts, 44 naming silent or lip speech; none earlier builds training signals from concatenated word recordings (phone-model, feature-vector or output-unit concatenation only). Synonym search (splice, stitch, cut-and-rearrange libraries, artificial or synthetic sentences) over every text: 78 texts, 54 naming silent speech or speech decoding; only Willett 2021 builds synthetic training sentences from cut recordings. Known-item recall 1.0 in the population (3 seeds); the keyword search finds 2 of 3 (one text breaks the word across a line). Read: [[8]](#ref-8), [[12]](#ref-12), [[7]](#ref-7), [[4]](#ref-4), [[11]](#ref-11), [[10]](#ref-10), [[9]](#ref-9).
- M06, wearable-silent-sentence-decoding (topic table extended; also used for M04). Inclusion rule: the same population, classified by whether the decoder outputs word sequences or one of a fixed set of sentence classes, and by the speaking condition scored. Counts: 7,345 unique studies slot filled for M06; 54 unique studies keyword matches. Read: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[2]](#ref-2). Luo 2020 uses a handheld phone. Known-item recall 1.0.
- M05, wearable-inertial-silent-speech-sensing (topic table extended). Inclusion rule: silent-speech decoders with wearable accelerometers, gyroscopes or IMUs on the face, jaw, tongue or neck, classified by inertial quantity and head-motion handling. Counts: 7,329 unique studies slot filled for M05; 13 unique studies keyword matches. Earlier inertial decoders: one in the collection (tongue IMU in an eyeglass-generated magnetic field) and two cited by the target (raw accelerometer outputs; command interface). Read: [[13]](#ref-13). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10(26), eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). Target. Read as the published version of record (PMC11204283). [wiki: pmc-11204283-liplang-wearable](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-liplang-wearable/article.md) [wiki: doi-10.1126-sciadv.ado9576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.ado9576/article.md) [wiki: pmc-11204283-lip-mocap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-lip-mocap/article.md) [wiki: pmc-11204283-wearlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlip/article.md) [wiki: pmc-11204283-wearlipiface](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlipiface/article.md)
2. <a id="ref-2"></a>Chen, X., Zhang, X., Chen, X., Chen, X. “Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31. doi:[10.1109/TNSRE.2023.3266299](https://doi.org/10.1109/TNSRE.2023.3266299). Prior; closest earlier closed-set result on silently articulated phrases (standing comparator) and earlier study testing silent articulation (M04). [wiki: tnsre-3266299-hdsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tnsre-3266299-hdsemg/article.md) [wiki: doi-10.1109-tnsre.2023.3266299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2023.3266299/article.md)
3. <a id="ref-3"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proc. 5th Workshop on Speech and Language Processing for Assistive Technologies*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Prior; closed-set comparator (60 mouthed phrases, two or more training samples each) for the standing, M06 and the training-load claim. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul) [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
4. <a id="ref-4"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Prior; deciding prior for M03 (recorded sentences cut apart and rearranged into synthetic training sentences, intracortical). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md)
5. <a id="ref-5"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). Prior; deciding prior for M06 and M04 (silent-speech word error rates). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
6. <a id="ref-6"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). Prior; cited by the target; deciding prior for M06 and M04 (continuous recognition of silently mouthed phrases). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
7. <a id="ref-7"></a>Luo, J., Wang, J., Cheng, N., Jiang, G., Xiao, J. “End-to-end Silent Speech Recognition with Acoustic Sensing.” *arXiv preprint*, 2020. arXiv:[2011.11315](https://arxiv.org/abs/2011.11315). Prior; deciding prior for M06 (word-sequence decoding tested on sentences absent from training). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing) [wiki: arxiv-2011.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.11315/article.md)
8. <a id="ref-8"></a>Cao, B., Teplansky, K., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., et al. “Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees.” *Proc. Interspeech 2022*, 2022, 3653-3657. doi:[10.21437/Interspeech.2022-10868](https://doi.org/10.21437/Interspeech.2022-10868). Prior; deciding prior for M03 (augmentation of recorded silent sentence data). [wiki: isca-cao22b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao22b_interspeech/article.md)
9. <a id="ref-9"></a>Xie, Y., Han, Z., Xiao, Q., Liang, L., Tao, L., Ren, T. “Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2502.17829](https://doi.org/10.48550/arXiv.2502.17829). arXiv:[2502.17829](https://arxiv.org/abs/2502.17829). Later work; augments training sentences by word concatenation (M03). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith) [wiki: arxiv-2502.17829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17829/article.md)
10. <a id="ref-10"></a>Satterlee, N., Zuo, X., Moon, K., Lee, S. Q., Peterson, M., Kang, J. S. “Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model.” *Sensors*, 2025, 25(19), 6168. doi:[10.3390/s25196168](https://doi.org/10.3390/s25196168). Later work; reports that concatenated word signals do not reproduce sentence signals (M03). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model) [wiki: doi-10.3390-s25196168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25196168/article.md) [wiki: pmc-12526642-emg-eeg-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emg-eeg-ssi/article.md) [wiki: pmc-12526642-emgeeg-snn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emgeeg-snn/article.md)
11. <a id="ref-11"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; deciding prior for M03 (sentence decoding from a word model fitted on isolated-word data, ECoG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
12. <a id="ref-12"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; cited by the target; deciding prior for M03 (concatenation used for output synthesis, not for training data). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
13. <a id="ref-13"></a>Choi, H., Jung, S., Sohn, J., Im, C. “Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10442598/v1](https://doi.org/10.21203/rs.3.rs-10442598/v1). Later work; nearest inertial word result (M05). [later] [wiki: rs-10442598-accssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10442598-accssi/article.md)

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
- [`components/M03/word-concatenation-sentence-training-data.csv`](../../components/M03/word-concatenation-sentence-training-data.csv): M03 topic "word-concatenation-sentence-training-data", every candidate paper with its decision (1526 slot-filled, 54 pattern match, usual design in 17, 3 read in full)
- [`components/M05/wearable-inertial-silent-speech-sensing.csv`](../../components/M05/wearable-inertial-silent-speech-sensing.csv): M05 topic "wearable-inertial-silent-speech-sensing", every candidate paper with its decision (7329 slot-filled, 13 pattern match, usual design in 14, 3 read in full)
- [`components/M06/wearable-silent-sentence-decoding.csv`](../../components/M06/wearable-silent-sentence-decoding.csv): M06 topic "wearable-silent-sentence-decoding", every candidate paper with its decision (7345 slot-filled, 54 pattern match, usual design in 30, 6 read in full)


## More reviews in Lip & face video

- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.
- [Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization](../landmark-guided-cross-speaker-lip-reading-with-mutual-information-regularization/) (2024). On held-out GRID speakers its 10.21% word error trailed the best earlier 5.059% and LipFormer's 9.64%, which its comparison table omits; the crop-free landmark patches are untested beyond GRID.
- [Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition](../learning-video-temporal-dynamics-with-cross-modal-attention-for-robust-audio-visual-speech-recogniti/) (2024). Best noisy-LRS3 result at publication (4.6% vs 5.2% word error averaged over noise types) via video direction, speed and order targets; part of the lead may come from always-on training noise.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
