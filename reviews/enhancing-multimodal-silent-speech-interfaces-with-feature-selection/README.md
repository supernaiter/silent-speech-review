# Enhancing Multimodal Silent Speech Interfaces with Feature Selection

Freitas, Ferreira, Figueiredo, Teixeira, Dias. Proc. Interspeech 2014, 1169–1173. [doi:10.21437/Interspeech.2014-297](https://doi.org/10.21437/Interspeech.2014-297)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 1 0   d i g i t s   x   6   r e p e t i t i o n s   x   3   s p e a k e r s | Small closed vocabulary |  | ● Standard (Speakers pooled across folds (Sec. 3.4).) |
| M02 Teacher signal | D i g i t   c l a s s   l a b e l s | Class labels |  | ● Standard (No auxiliary training target.) |
| M03 Train / calibrate | F o l d - w i s e   f i l t e r   f i t t i n g   n o t   s t a t e d | Speaker-dependent training |  | ✕ Not reported (Whether relevance ranking and threshold use training folds only is not stated (Secs. 4.2-4.3).) |
| M04 Use-time act | S p e a k i n g   m o d e   n o t   s t a t e d | Silent or vocalized named |  | ✕ Not reported (Mouthed or audible digits not stated (Sec. 3.1).) |
| M05 Sensing | V i d e o ,   d e p t h ,   5   s E M G   p a i r s ,   u l t r a s o n i c   D o p p l e r | One or two sensors |  | ● Standard (Four-stream corpus from the group's 2013 work (Sec. 2.1).) |
| M06 Decoding | R e l e v a n c e - r e d u n d a n c y   f i l t e r s   p e r   s t r e a m   a n d   b e f o r e   f u s i o n | Projection (PCA, LDA, eigen-images, MLLT), of 38 prior | 23 of 38 | ● Standard (Relevance selection known for lip, audio-visual and sEMG features; gain only for video.) |
| M07 Runtime aids | C l o s e d   1 0 - c l a s s   s e t ,   n o   L M | Closed vocabulary |  | ● Standard (Isolated-word classification.) |
| M08 Output | D i g i t   l a b e l | Class label |  | ● Standard (No text or speech output.) |
| M09 Confirmation | O f f l i n e | Offline |  | – Not applicable (Offline classification.) |
| M10 Correction | O f f l i n e | Offline |  | – Not applicable (Offline classification.) |
| M11 Eval reference | P r o m p t e d   d i g i t s | Prompt labels |  | ● Standard (Random prompt order (Sec. 3.1).) |
| M12 Evaluation | S t r a t i f i e d   9 - f o l d   C V ,   p o o l e d   s p e a k e r s | Pooled or per-speaker CV |  | ● Standard (Reported values are the best over thresholds 0.1-0.9 and four filters; no validation split described (Sec. 4.2).) |
| M13 Hardware & limits | L a b o r a t o r y | Laboratory |  | ● Standard (No cost, latency or wearability measured.) |

</details>

## Verdict

The best result, 34.3% word error on ten European Portuguese digits from three pooled speakers (video plus ultrasonic Doppler, SVM) [[1]](#ref-1), stood below the best earlier recognizer: surface EMG with PCA and SVMs had reached 95.13% accuracy on 65 mouthed words with per-speaker, per-session models [[2]](#ref-2), and the group's own one-speaker EMG had 22.50% error on eight words [[3]](#ref-3); today radar reaches 99.17% within and 88.87% across sessions on 50 words spoken aloud by two speakers [[4]](#ref-4) [later]. The changed component, relevance-redundancy feature selection (M06), is standard: such selection had been shown for lip features [[5]](#ref-5), against LDA in audio-visual recognition [[6]](#ref-6) and for surface EMG [[7]](#ref-7). With SVM the gain sits in video (53.9% to 34.4%, Tables 1–2), while EMG and Doppler change within the reported intervals, and each Table 2–3 value is the best over thresholds 0.1–0.9 and four filters with no validation split described (Sec. 4.2). On Video+Depth, the pair that gave the group 72.1% in 2013 [[8]](#ref-8), selection moves error from 69.4% to 56.1% (Table 3), and the authors concede that fused and single-stream errors end up similar (Sec. 5).

## Against the field, component by component

### M06 Processing: relevance-redundancy feature selection per stream and before fusion

**Usual approach:** Of 38 earlier recognizers of non-acoustic speech signals, 23 name PCA, LDA, eigen-images or MLLT as a projection step before the classifier (Appendix), e.g. PCA before SVMs on mouthed EMG words [[2]](#ref-2), two-stage LDA on Kinect video and depth [[9]](#ref-9) and PCA in the group's EMG work [[3]](#ref-3); the authors say the same (Sec. 1). The paper instead keeps original features ranked by four relevance measures and pruned for redundancy, per stream and before concatenation.

**State of the art:** A 2022 radar recognizer reaches 99.17% multi-session and 88.87% inter-session accuracy on 50 German words spoken aloud by two speakers, with a BiLSTM on fixed spectral feature sets, not ranked features [[4]](#ref-4) [later].

Scanlon et al. kept the lip DCT coefficients of highest mutual information, cutting digit error by up to 20% relative [[5]](#ref-5); Gurban and Thiran added a redundancy penalty and beat LDA [[6]](#ref-6). For surface EMG, Sridhar et al. chose feature types and a 5-sensor subset by mutual information, 80.6% against 79.6% with all 11 sensors [[7]](#ref-7), the only one of the 38 to select by relevance (Appendix). Verdict: standard. The one robust gain is on video, where those priors predict it (Table 2).

The claim that selection beats feature reduction (Sec. 5) rests on an LDA of unstated dimension trained on 160 utterances per fold (Secs. 3.4, 4.1), with no LDA error rate tabulated; the authors themselves blame the small training set and a sparse within-class scatter matrix (Sec. 5). On Kinect digits, intra- and inter-frame LDA raised video accuracy from 36.91% to 43.60% and depth from 18.20% to 20.72% [[9]](#ref-9); that pipeline, or PCA before the classifier [[2]](#ref-2), is the comparison the conclusion needs.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 10 digits x 6 repetitions x 3 speakers | Small closed vocabulary | – | standard |
| M02 Training-only supervision | Digit class labels | Class labels | – | standard |
| M03 Training and adaptation | Fold-wise filter fitting not stated | Speaker-dependent training | – | not reported |
| M04 Use-time action | Speaking mode not stated | Silent or vocalized named | – | not reported |
| M05 Sensors | Video, depth, 5 sEMG pairs, ultrasonic Doppler | One or two sensors | – | standard |
| M06 Processing and decoding | Relevance-redundancy filters per stream and before fusion | Projection (PCA, LDA, eigen-images, MLLT), of 38 prior (23) | 99.17%, 50 words aloud, radar, 2 speakers [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Closed 10-class set, no LM | Closed vocabulary | – | standard |
| M08 Output | Digit label | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Prompted digits | Prompt labels | – | standard |
| M12 Evaluation | Stratified 9-fold CV, pooled speakers | Pooled or per-speaker CV | – | standard |
| M13 Device and cost | Laboratory | Laboratory | – | standard |

## Where the claims outrun the evidence

- Fusion. After selection, Video+UDS gives 34.3% against 34.4% for video alone, Video+EMG and EMG+UDS 45.0% as EMG alone, and all four streams 46.1% (Tables 2–3), as the authors grant (Sec. 5); yet the Abstract calls selection "useful as pre-processing for feature fusion", and Sec. 6 headlines Video+UDS against a fused baseline of 53.7%. Fused Video+Depth (69.4%) is worse than video alone (53.9%), as Kinect concatenation had been before (41.29% against 43.60% for video; two-stream HMM 44.39%) [[9]](#ref-9).
- Selection on the test folds. With SVM, EMG goes from 46.7% to 45.0% and UDS from 50.6% to 47.8%, inside intervals of ±3.7 to ±5.3 points. The authors grant "a few exceptions" (Sec. 4.2), yet "FS techniques improve the results of all considered modalities" (Sec. 5) is clearly supported only for video.
- Wording against the tables. Sec. 4.3 credits fusion with improving EMG by 2.4%, but Table 1 to Table 3 before selection is 46.7% to 46.1%, 1.3%<!--calc-->; the 2.4% is the selection gain. Sec. 4.1 calls 55.5% and 64.9% "accuracy"; they are error rates, and the kNN row of Table 1 averages 64.0%<!--calc-->.
- Speaking mode. The Abstract speaks of "silent speech data", while Sec. 3.1 says only that each utterance "was pronounced individually". With ultrasound and lips, silent articulation scored 65.3% against 81% vocalized [[10]](#ref-10); the comparisons above depend on it.

## What the field needs next

- M06: compare the filters with PCA and with intra- and inter-frame LDA, choosing threshold and filter inside the training folds.
- M05 and M06: normalize and weight each stream; report fused against the best selected single stream with a paired test.
- M04 and M12: report silent and audible digits separately and test on a held-out speaker.

## Questions for the authors

- Were the threshold and filter in Tables 2–3 chosen on the test folds, and was the ranking computed on training utterances only?
- Were the digits articulated silently or aloud?
- How were frame sequences turned into utterance vectors for kNN and SVM, and were features ranked per frame or per utterance?
- What LDA dimension and error rates were obtained, and were streams scaled before concatenation?

## Appendix: literature search

- M06, non-acoustic-recognizer-feature-selection-and-reduction. Inclusion rule: recognizers or classifiers of words, digits, phones or sentences from non-acoustic speech signals measured on the speaker (surface EMG, ultrasound imaging with or without lip video, ultrasonic Doppler, EMA or permanent-magnet articulography, palatography, depth video) that report a recognition score; design compared: projection (PCA, LDA, eigen-images, MLLT), relevance-based selection of features or sensors, or no reduction step; systems decoding with the acoustic signal at test, synthesis or mapping without a recognizer, phonetic and perception studies, reviews and device papers excluded; lip-video-only and audio-visual recognizers excluded from the count, read only as deciding priors for the video stream, except depth-video recognizers reporting video-only or depth-only results [[9]](#ref-9); versions merged by title; dated against 2014-09 (prior before 2014-03, [concurrent] 2014-03 to 2015-03). Counts: 1,086 records with such sensors up to 2015 (948 unique, 938 slot-filled); 63 unique studies are keyword matches for a recognition task, plus 6 decoders the target cites, counted with the design the target attributes to them (Secs. 1, 2.1, 3.1); every one has a decision. Prior: 38 unique recognizers; projection 23 (keyword matches), no reduction step named 9, design not described in the target's citation 4, sensor subset only 1, mutual-information selection of feature types and sensors 1 [[7]](#ref-7). Selection keywords hit 6 prior studies; in the other 5<!--calc--> they name segmentation, future work, energy ranking of DCT coefficients before LDA [[9]](#ref-9) or sensor subsets. [Concurrent]: 8; later: 6; excluded: 23, among them the target's cited ultrasonic Doppler plus audio recognizer, whisper-to-speech conversion and two reviews. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[3]](#ref-3), [[11]](#ref-11), [[10]](#ref-10), [[2]](#ref-2), [[12]](#ref-12) (prior); [[4]](#ref-4) (state of the art). Known-item recall 0.75 (3 of 4 cited decoders with a record were reached by the search).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Freitas, J., Ferreira, A., Figueiredo, M., Teixeira, A., Dias, M. S. “Enhancing Multimodal Silent Speech Interfaces with Feature Selection.” *Proc. Interspeech 2014*, 2014, 1169-1173. doi:[10.21437/Interspeech.2014-297](https://doi.org/10.21437/Interspeech.2014-297). Target. [wiki: isca-freitas14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14_interspeech/article.md) [wiki: isca-freitas14-featselect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14-featselect/article.md)
2. <a id="ref-2"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi Resolution Discriminative Models for Subvocalic Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; best mouthed sEMG word result on the 65-word corpus. [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md) [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md)
3. <a id="ref-3"></a>Freitas, J., Teixeira, A., Dias, M. S. “Towards a Silent Speech Interface for Portuguese: Surface Electromyography and the Nasality Challenge.” *Proc. International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 91-100. doi:[10.5220/0003786100910100](https://doi.org/10.5220/0003786100910100). Prior, same group; one-speaker sEMG word recognizer with PCA, 22.50% WER; cited by the target (ref. 27). [wiki: doi-10.5220-0003786100910100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003786100910100/article.md)
4. <a id="ref-4"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports 12*, 2022, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). Later; 50 words spoken aloud, radar, 2 speakers. [later] [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md) [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md)
5. <a id="ref-5"></a>Scanlon, P., Potamianos, G., Libal, V., Chu, S. M. “Mutual Information Based Visual Feature Selection for Lipreading.” *Proc. Interspeech 2004 (ICSLP)*, 2004, 2037-2040. doi:[10.21437/Interspeech.2004-423](https://doi.org/10.21437/Interspeech.2004-423). Prior; deciding prior for selection of lip features. [wiki: isca-scanlon04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon04_interspeech/article.md) [wiki: isca-scanlon04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon04-interspeech/article.md)
6. <a id="ref-6"></a>Gurban, M., Thiran, J. “Information Theoretic Feature Extraction for Audio-Visual Speech Recognition.” *IEEE Transactions on Signal Processing*, 2009, 57(12), 4765-4776. doi:[10.1109/TSP.2009.2026513](https://doi.org/10.1109/TSP.2009.2026513). Prior; relevance-redundancy selection of visual features against LDA; cited by the target. [wiki: doi-10.1109-tsp.2009.2026513](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tsp.2009.2026513/article.md)
7. <a id="ref-7"></a>Sridhar, V. K. R., Prasad, R., Natarajan, P. “Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition.” *Proc. Interspeech 2010*, 2010, 1205-1208. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). Prior; mutual-information selection for sEMG recognition; deciding prior. [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md) [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md)
8. <a id="ref-8"></a>Freitas, J., Teixeira, A., Dias, M. S. “Multimodal Silent Speech Interface based on Video, Depth, Surface Electromyography and Ultrasonic Doppler: Data Collection and First Recognition Results.” *Proc. Int. Workshop on Speech Production in Automatic Speech Recognition (SPASR 2013)*, 2013. <https://www.isca-archive.org/spasr_2013/freitas13_spasr.html> Prior, same group; its 72.1% result is given in the target (Sec. 2.1, ref. 14).
9. <a id="ref-9"></a>Galatas, G., Potamianos, G., Makedon, F. “Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect.” *Proc. 20th European Signal Processing Conference (EUSIPCO 2012)*, 2012, 2714-2717. doi:[10.5281/zenodo.43183](https://doi.org/10.5281/zenodo.43183). Prior; Kinect video and depth with two-stage LDA; cited by the target. [wiki: doi-10.5281-zenodo.43183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.43183/article.md)
10. <a id="ref-10"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; ultrasound plus lip video isolated-word recognition, silent against vocalized. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
11. <a id="ref-11"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). Prior; sEMG ten-digit classification, spoken aloud, PCA-reduced wavelet features, LDA and HMM classifiers, segmentation triggered by the audio. [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
12. <a id="ref-12"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior; same 65-word corpus, 86.7% mouthed. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)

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
- [`components/M06/non-acoustic-recognizer-feature-selection-and-reduction.csv`](../../components/M06/non-acoustic-recognizer-feature-selection-and-reduction.csv): M06 topic "non-acoustic-recognizer-feature-selection-and-reduction", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Surface EMG

- [Towards a Practical Silent Speech Recognition System](../towards-a-practical-silent-speech-recognition-system/) (2014). Window and sensor-subset changes are standard; per-speaker window gain conflicts with Table 2; one session per speaker (evaluation, behind); no stated LM.
- [Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation](../towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation/) (2014). Unlabelled MLLR session adaptation is standard, not ahead: Maier-Hein et al. 2005 adapted without labels; confidence weighting is not ablated and the adaptation list comes from corpus text.
- [Deep Neural Network Frontend for Continuous EMG-based Speech Recognition](../deep-neural-network-frontend-for-continuous-emg-based-speech-recognition/) (2016). Level with the best earlier EMG-UKA recognizer on held-out sessions (23.8% vs about 23.3% WER). First neural acoustic model for EMG word recognition; baseline weaker than the group 2014 one.
- [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/) (2017). Only new mapping work is a BLSTM and a 4-way ranking, standard; direct route unchanged; no silent test or listener transcription, behind; identity/mood retention unmeasured.
- [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/) (2017). Tests seven laryngectomees where 0 of 35 earlier laryngectomy-motivated decoders did (evaluation, ahead); subset search standard; 10.3% WER rests on a test-sentence grammar (language model, behind).
- [AlterEgo: A Personalized Wearable Silent Speech Interface](../alterego-a-personalized-wearable-silent-speech-interface/) (2018). Wearable headset that recognizes silently articulated words from face and jaw neuromuscular signals and answers through bone-conduction audio; abstract reports 92% median word accuracy in user studies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
