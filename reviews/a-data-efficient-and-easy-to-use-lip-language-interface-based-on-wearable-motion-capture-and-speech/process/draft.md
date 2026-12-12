# A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction

Shiqiang Liu, Terry Fawden, Rong Zhu, George G. Malliaras, Manohar Bance. *Science Advances* 10(26), eado9576, 2024. [doi:10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576)

## Verdict

At publication this was the first wearable sentence recognizer whose decoder never saw a recorded sentence of its test users (Appendix): 92.0% on 93 spoken sentences, n = 7 [[1]](#ref-1), against 97.17% for the closest earlier closed-set result, trained on 33 recorded silent phrases [[2]](#ref-2); no later study reports a matched result. It rests on the training data (M03), sentences assembled from word recordings, which is ahead: all 33 earlier sentence-level studies train on recorded sentences (Appendix). The head-referenced inertial sensing (M05) is standard. The decoder (M06) and the speaking condition (M04) are behind: a softmax over 93 fixed sentences cannot output any other sentence, which word-sequence decoders did by 2014 [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), and every scored trial was voiced. The claim of no training load ignores the 1,860 word utterances each user records<!--calc-->.

## Against the field, component by component

### M03 Training data: sentences assembled from word recordings

**Usual approach:** All 33 earlier sentence-level silent-speech studies in the population (Appendix) train on recorded sentences or phrases; the earlier study that tests augmentation of such data masks, adds noise to and rescales the recordings [[6]](#ref-6). This paper records only words and builds every training sentence from them.

**State of the art:** This paper (2024) remains the matched reference, 92.0% with general and 96.4% with individual parameters [[1]](#ref-1); [later] Xie et al. (2025) use concatenation only to enlarge recorded data [[7]](#ref-7), and [later] Satterlee et al. (2025) find that concatenated word signals cannot reconstruct sentence signals [[8]](#ref-8).

Earlier concatenation joins acoustic segments at the output [[9]](#ref-9) or phone models in the recognizer, not training signals (Appendix). The segmentation is what makes the design work: without it accuracy falls to 25.1%, 66.9 points below general parameters<!--calc-->. Its scope is narrower than stated: the segmentation vectors were fitted against actual recordings of the test sentences (Methods). Verdict: ahead, by design.

### M05 Sensors: lip and chin IMUs referenced to a head IMU

**Usual approach:** The earlier inertial decoders the paper cites feed raw accelerometer outputs (Introduction, ref. 16); this paper adds gyroscopes and a head IMU and feeds relative attitude angles (Methods).

**State of the art:** No matched inertial result exists; the nearest is [later] Choi et al. (2026), 92.30 ± 4.64% on 100 silently mouthed words with five face and neck accelerometers [[10]](#ref-10).

Turntable tests support the fusion (error from about 39.30° to below 0.35°). The speech evidence (Fig. 3E) compares against raw accelerometer outputs, which also lack gyroscopes, so the gain is not attributable to referencing. Verdict: standard.

### M06 Decoder: one class per sentence

**Usual approach:** Earlier silent sentence recognizers decode word sequences: a mean silent word error rate of 11.2% [[3]](#ref-3), 8.9% over more than 1200 mouthed phrases from a 2200-word vocabulary [[4]](#ref-4), and 8.1% on sentences absent from training [[5]](#ref-5). This paper ends its network in a softmax over 93 sentences (Methods).

**State of the art:** For closed silent phrase sets, 97.17 ± 1.53% on 33 Chinese phrases from 15 subjects (2023) [[2]](#ref-2); for open sets, the 8.9% word error rate of 2018 [[4]](#ref-4).

Verdict: behind the best comparable work, since three earlier studies output word sequences and one scores unseen sentences.

### M04 Speaking condition: voiced trials

**Usual approach:** Earlier sentence-level studies score silent articulation [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2). This paper recorded the voice in all trials and shows silent speaking only in a movie of one participant (Methods).

**State of the art:** The subvocal closed-set result, 97.17% (2023) [[2]](#ref-2).

Verdict: behind; no accuracy is reported for silent articulation.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 93 words x 20 voiced repetitions | Recorded utterances of each user | – | standard |
| M02 Training-only supervision | Class labels | Text or class labels | – | standard |
| M03 Training and adaptation | Sentences assembled from word recordings | Recorded sentence or phrase data (33) | [[1]](#ref-1) (2024): 92.0%, general parameters, n = 7 | ahead |
| M04 Use-time action | Voiced articulation in all scored trials | Silent articulation | [[2]](#ref-2) (2023): 97.17%, subvocal phrases | behind |
| M05 Sensors | Lip, chin, head IMUs; relative angles | Raw accelerometer outputs | – | standard |
| M06 Processing and decoding | TCN softmax over 93 fixed sentences | Word-sequence decoding (HMM, CTC, attention) | [[2]](#ref-2) (2023): 97.17%, 33 phrases | behind |
| M07 Lexicon and LM | Closed set of 93 classes | Lexicon or language model | – | standard |
| M08 Output | Sentence or word class on screen | Text or labels | – | standard |
| M09 Confirmation | Result display only | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted words and sentences | Prompted text | – | standard |
| M12 Evaluation | Accuracy, mean and SD; random folds | Accuracy per participant | – | standard |
| M13 Device and cost | Headband, taped IMUs, 85.7 ms | Wearable prototype | – | standard |

## Where the claims outrun the evidence

- "No training load on users" holds only for sentences: each user records 93 words 20 times, 1,860 utterances, before any sentence exists [[1]](#ref-1)<!--calc-->.
- General parameters come from Sub. 1's recordings of the same 93 sentences (Fig. 4F, scenario 2). Transfer across 7 people holds for these sentences; "infinite" datasets of any continuous speech are untested for unrecorded sentences [[1]](#ref-1).
- The word result, 97.4% with six samples per word (Fig. 3E), uses folds drawn at random from repetitions of one sitting; the Fig. 4H contrast with earlier work needing at least 70% of data spans other vocabularies, sessions and speaking modes, so it does not establish greater data efficiency.

## What the field needs next

- M03: fit segmentation on one sentence set and test on sentences no participant recorded, against a sequence decoder trained on the same word recordings.
- M04: the same protocol, silently articulated, in a separate session.
- M06: a CTC or attention decoder trained on assembled sentences, scored by word error rate on unseen word orders.
- M05: the same channels with and without head reference and gyroscopes.

## Questions for the authors

- Which sentence samples fitted the individual parameters, given that all actual samples were used for testing (Methods)?
- Were the silent trials of Movie S2 scored?
- Which channels does the accelerometer baseline of Fig. 3E use?
- How many training runs underlie each accuracy, and how much do they vary?

## Appendix: literature search

- M03, word-concatenation-sentence-training-data (topic table extended). Inclusion rule: sentence or phrase recognition from silently articulated speech with body-worn or contact non-video sensors, classified by how sentence training data are obtained (recorded, recorded and enlarged, or assembled from word recordings); synthesis-only, review, dataset and neuroscience studies excluded; versions merged by title. Counts: 1,526 unique studies slot filled for M03; 54 unique studies keyword matches. Every candidate decided: 43 studies included besides the target (32 earlier, 2 [concurrent], 9 [later]), 7 excluded, 20 merged versions; Meltzner 2018 added from the target's references gives 33 earlier studies, all trained on recorded sentence or phrase data (confirmed design count), one with masking, noise and scaling [[6]](#ref-6). Keyword search for word concatenation over every text in the collection: 159 texts, 44 naming silent or lip speech; none earlier builds training signals from concatenated word recordings (phone-model, feature-vector or output-unit concatenation only). Known-item recall 1.0 in the population (3 seeds); the keyword search finds 2 of 3 (one text breaks the word across a line). Read: [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8), [[7]](#ref-7).
- M06, wearable-silent-sentence-decoding (topic table extended; also used for M04). Inclusion rule: the same population, classified by whether the decoder outputs word sequences or one of a fixed set of sentence classes, and by the speaking condition scored. Counts: 7,345 unique studies slot filled for M06; 54 unique studies keyword matches. Read: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2). Known-item recall 1.0.
- M05, wearable-inertial-silent-speech-sensing (topic table extended). Inclusion rule: silent-speech decoders with wearable accelerometers, gyroscopes or IMUs on the face, jaw, tongue or neck, classified by inertial quantity and head-motion handling. Counts: 7,329 unique studies slot filled for M05; 13 unique studies keyword matches. Earlier inertial decoders: one in the collection (tongue IMU in an eyeglass-generated magnetic field) and two cited by the target (raw accelerometer outputs; command interface). Read: [[10]](#ref-10). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech.bib](a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech.bib).

1. <a id="ref-1"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10(26), eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). Target. Read as the published version of record (PMC11204283). [wiki: pmc-11204283-liplang-wearable](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-liplang-wearable/article.md) [wiki: doi-10.1126-sciadv.ado9576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.ado9576/article.md) [wiki: pmc-11204283-lip-mocap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-lip-mocap/article.md) [wiki: pmc-11204283-wearlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlip/article.md) [wiki: pmc-11204283-wearlipiface](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlipiface/article.md)
2. <a id="ref-2"></a>Chen, X., Zhang, X., Chen, X., Chen, X. “Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31. doi:[10.1109/TNSRE.2023.3266299](https://doi.org/10.1109/TNSRE.2023.3266299). Prior; closest earlier closed-set result on silently articulated phrases (standing comparator) and earlier study testing silent articulation (M04). [wiki: tnsre-3266299-hdsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tnsre-3266299-hdsemg/article.md) [wiki: doi-10.1109-tnsre.2023.3266299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2023.3266299/article.md)
3. <a id="ref-3"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). Prior; deciding prior for M06 and M04 (silent-speech word error rates). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
4. <a id="ref-4"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). Prior; cited by the target; deciding prior for M06 and M04 (continuous recognition of silently mouthed phrases). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
5. <a id="ref-5"></a>Luo, J., Wang, J., Cheng, N., Jiang, G., Xiao, J. “End-to-end Silent Speech Recognition with Acoustic Sensing.” *arXiv preprint*, 2020. arXiv:[2011.11315](https://arxiv.org/abs/2011.11315). Prior; deciding prior for M06 (word-sequence decoding tested on sentences absent from training). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing) [wiki: arxiv-2011.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.11315/article.md)
6. <a id="ref-6"></a>Cao, B., Teplansky, K., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., et al. “Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees.” *Proc. Interspeech 2022*, 2022, 3653-3657. doi:[10.21437/Interspeech.2022-10868](https://doi.org/10.21437/Interspeech.2022-10868). Prior; deciding prior for M03 (augmentation of recorded silent sentence data). [wiki: isca-cao22b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao22b_interspeech/article.md)
7. <a id="ref-7"></a>Xie, Y., Han, Z., Xiao, Q., Liang, L., Tao, L., Ren, T. “Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2502.17829](https://doi.org/10.48550/arXiv.2502.17829). arXiv:[2502.17829](https://arxiv.org/abs/2502.17829). Later work; augments training sentences by word concatenation (M03). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith) [wiki: arxiv-2502.17829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17829/article.md)
8. <a id="ref-8"></a>Satterlee, N., Zuo, X., Moon, K., Lee, S. Q., Peterson, M., Kang, J. S. “Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model.” *Sensors*, 2025, 25(19), 6168. doi:[10.3390/s25196168](https://doi.org/10.3390/s25196168). Later work; reports that concatenated word signals do not reproduce sentence signals (M03). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model) [wiki: doi-10.3390-s25196168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25196168/article.md) [wiki: pmc-12526642-emg-eeg-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emg-eeg-ssi/article.md) [wiki: pmc-12526642-emgeeg-snn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emgeeg-snn/article.md)
9. <a id="ref-9"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; cited by the target; deciding prior for M03 (concatenation used for output synthesis, not for training data). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
10. <a id="ref-10"></a>Choi, H., Jung, S., Sohn, J., Im, C. “Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10442598/v1](https://doi.org/10.21203/rs.3.rs-10442598/v1). Later work; nearest inertial word result (M05). [later] [wiki: rs-10442598-accssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10442598-accssi/article.md)
