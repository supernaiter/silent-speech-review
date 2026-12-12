# Audio-Visual Speech Recognition with a Hybrid SVM-HMM System

Mihai Gurban, Jean-Philippe Thiran. EUSIPCO 2005, Antalya. [doi:10.5281/zenodo.38970](https://doi.org/10.5281/zenodo.38970)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Tulips1 recordings of voiced digits | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Viseme labels on frames, assigned by eye for half the corpus | Frame or unit labels |  | ● Standard (Which half is labelled is not stated (Sec. 3).) |
| M03 Train / calibrate | One fusion weight per noise level, tuned manually | Weights set automatically or trained (15 of 26 stating a rule) | 15 of 40 | ▼ Behind (15 of the 26 earlier systems that state a rule set weights automatically (Appendix).) |
| M04 Use-time act | Voiced speech, audio and video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | 11 kHz audio with added white noise; 100x75 mouth video, 30 frames/s | Microphone plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | RBF SVM frame posteriors feeding word HMMs; weighted posterior product | Generative HMM or Gaussian-mixture scoring | 29 of 40 | ▲ Ahead (SVM in 0 of 40 earlier systems (Appendix); no Gaussian-mixture baseline (Secs. 5-6).) |
| M07 Runtime aids | Closed set of 4 words | Closed vocabulary |  | ● Standard (–) |
| M08 Output | Isolated word | Word label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Tulips1, 12 speakers x 4 digits x 2 | Small isolated-word corpora |  | ● Standard (–) |
| M12 Evaluation | Word accuracy, leave one speaker out, mostly in figures | Same protocol on Tulips1 |  | ● Standard (Weight tuned per noise level; no held-out split described (Sec. 5).) |
| M13 Hardware & limits | Lip points hand-marked; cost not given | Not reported in this era |  | ✕ Not reported (Mouth normalization uses hand-marked lip points (Sec. 3).) |

</details>

## Verdict

The headline, 91% word accuracy on Tulips1 digits at 10 dB white noise with audio and video near 80% each [[1]](#ref-1), was below the best earlier Tulips1 audio-visual result under added noise, Movellan and Mineiro's HMM fusion with 94.80% at 6 dB and 97.92% at 12 dB car noise and 84.37% video-only under the same leave-one-speaker-out protocol [[2]](#ref-2); the noise types differ, and it stands below that result today, a later Tulips1 system reporting only other conditions (72% at -12 dB [[3]](#ref-3)). The changed component, SVM frame scoring for word HMMs in an audio-visual recognizer (M06), is ahead by design: none of the 40 classified earlier systems uses SVMs (Appendix), and the closest, Heckmann et al.'s MLP hybrid [[4]](#ref-4), already fuses audio and video frame posteriors with a weighted product of the same kind. The paper runs no Gaussian-mixture baseline (Secs. 5-6), so its conclusion that the hybrid beats plain HMMs (Sec. 6) rests on citations, not on its own data. Setting the fusion weight manually for each noise level (M03) is behind: earlier systems set it automatically [[5]](#ref-5), [[4]](#ref-4), [[2]](#ref-2), and on Tulips1 the automatic version holds 89.58% against 84.37% video-only at -6 dB [[2]](#ref-2), where this paper's fusion falls to video level (Sec. 5). With α tuned manually per SNR and no tuning split separate from the test speaker described (Sec. 5, Fig. 8), the 91% is best read as an upper bound.

## Against the field, component by component

### M06 Processing: SVM posteriors as HMM emissions in an audio-visual recognizer

**Usual approach:** Of the 40 classified earlier audio-visual recognizers (Appendix), 29 score frames with generative HMM or Gaussian-mixture models, 11 with neural networks (time-delay networks [[5]](#ref-5) or MLP hybrids [[4]](#ref-4)), and 0 with SVMs. SVM hybrids existed for audio alone [[6]](#ref-6) and lip-reading alone [[7]](#ref-7), both cited by the paper.

**State of the art:** The strongest comparable fusion before 2005 is Heckmann et al.'s MLP hybrid (2001): with babble noise at -6 dB its audio-visual error, 20.9% with hand-set and 21.4% with automatic weights, stays below the 22.1% video-only error [[4]](#ref-4). On Tulips1 the best result is still Movellan and Mineiro's generative fusion (1998) [[2]](#ref-2).

Verdict: ahead by design, with results averaged over 12 leave-one-speaker-out folds (Sec. 5). The paper's novelty sentence (Sec. 1) holds against the Appendix population, and the deciding prior [[4]](#ref-4) differs mainly in the classifier: MLP phoneme posteriors fused by a weighted product and decoded by HMMs, as here. The design shows no benefit of its own: no GMM-HMM runs on the same folds, and the video stream reaches about 80%, under the 84.37% of earlier Gaussian-mixture video HMMs on the same corpus [[2]](#ref-2) and about 11 points under the 90.6% of Gordan et al.'s SVM lip-reader<!--calc--> [[7]](#ref-7), [[3]](#ref-3), whose feature type it follows (Sec. 3).

### M03 Calibration: one fusion weight per noise level, set manually

**Usual approach:** Of the 26 classified earlier recognizers that state a rule, 15 set stream weights automatically, from posterior entropy [[5]](#ref-5), [[4]](#ref-4), stream confidence [[8]](#ref-8), test-time reliability estimates [[2]](#ref-2) or discriminative training [[9]](#ref-9); 6 set them manually per condition and 5 use fixed weights or none; 14 state no rule (Appendix).

**State of the art:** On Tulips1, Movellan and Mineiro's test-time reliability adjustment (1998) keeps 89.58% at -6 dB car noise against 84.37% video-only and 67.70% audio-only [[2]](#ref-2); Heckmann et al.'s entropy weight (2001) comes within 0.5 points<!--calc--> of the hand-set one at -6 dB (21.4% against 20.9% error) [[4]](#ref-4).

Verdict: behind, against the best comparable work: at least 3 earlier systems estimate the weight from the data [[5]](#ref-5), [[4]](#ref-4), [[2]](#ref-2), and the same-corpus one was read; it stays above video-only at low SNR, where this paper's fusion does not (Sec. 5). The authors found dispersion, taken from Adjoudani and Benoit [[10]](#ref-10), "a poor measure of confidence" (Sec. 5); entropy, which worked for the earlier hybrids, is not tried.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Tulips1 recordings of voiced digits | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Viseme labels on frames, assigned by eye for half the corpus | Frame or unit labels | – | standard |
| M03 Training and adaptation | One fusion weight per noise level, tuned manually | Weights set automatically or trained (15 of 26 stating a rule) (15) | 89.58% at -6 dB car noise vs 84.37% video-only, Tulips1, leave one speaker out, automatic adjustment (1998) [[2]](#ref-2) | behind |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | 11 kHz audio with added white noise; 100x75 mouth video, 30 frames/s | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | RBF SVM frame posteriors feeding word HMMs; weighted posterior product | Generative HMM or Gaussian-mixture scoring (29) | – | ahead |
| M07 Lexicon and LM | Closed set of 4 words | Closed vocabulary | – | standard |
| M08 Output | Isolated word | Word label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Tulips1, 12 speakers x 4 digits x 2 | Small isolated-word corpora | – | standard |
| M12 Evaluation | Word accuracy, leave one speaker out, mostly in figures | Same protocol on Tulips1 | – | standard |
| M13 Device and cost | Lip points hand-marked; cost not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "This certainly proves the validity of the multimodal approach" (Sec. 5) rests on 91% at 10 dB with α tuned manually for each SNR and plotted against leave-one-speaker-out accuracy (Fig. 8), with no tuning split separate from the test speaker. The error fall from about 20% to 9% (55% relative)<!--calc--> is large, but it uses the best weight on the reported scores.
- "Hybrid speech recognition systems perform better than simple HMM-based ones" (Sec. 6) is untested here (Figs. 6-8).

## What the field needs next

- M06: SVM and GMM emissions on identical 36-dimensional audio and pixel features, labels and folds.
- M03: an automatic weight (posterior entropy or an SNR estimate) chosen on training speakers and scored on the held-out speaker at every SNR.

## Questions for the authors

- Which half of Tulips1 carries the hand-assigned viseme labels, and does the test speaker of each fold ever contribute labelled frames?
- On which data was α tuned for each SNR?
- Why is the 91% not set against the earlier Tulips1 audio-visual results under noise [[2]](#ref-2)?

## Appendix: literature search

- M06, avsr-frame-classifier-hybrid. Inclusion rule: recognizers that take both audio and mouth video and output words or speech units; perception, synthesis, enhancement, separation, lip-tracking-only, speaker-identification and corpus-only studies, overviews, and visual-only or audio-only recognizers excluded; versions and repeated reports of one system merged; recognizers the target cites added; target excluded. Dated against 2005-09: prior before 2005-03, [concurrent] 2005-03 to 2006-03. Counts: keyword population 1,011 unique studies of all years (pattern match), 7,345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision, those first public after 2006-03 excluded as [later]. Prior population 41: 38 in the collection<!--calc--> plus Adjoudani and Benoit 1996 [[10]](#ref-10), labelled from the target's description, Movellan and Mineiro 1998 [[2]](#ref-2), and Movellan and Chadderdon 1996 [[11]](#ref-11), unclassified. Frame scorer among the 40 classified: SVM 0, neural network 11, generative HMM or Gaussian mixture 29 (confirmed, per-study labels). [Concurrent] included 5, none with SVMs. Keyword check over all main texts for support vector or SVM together with audio-visual wording: 332 files, 3 earlier: an IBM overview citing a visual-only SVM recognizer, an acoustic SVM feature detector with no audio-visual result (Niyogi et al. 1999, excluded), and SVM mouth detection in a coupled-HMM recognizer (Liu et al. 2002, included as generative); 0 earlier audio-visual SVM recognizers. Deciding prior read: [[4]](#ref-4); read at the matching passage: [[5]](#ref-5). Known-item recall 1.0 (3 of 3).
- M03, avsr-stream-weight-setting. Inclusion rule: the same population, each labelled for how stream weights are set. Counts: keyword population 1,011 unique studies (pattern match), 7,345 slot-filled. Of the 40 classified priors: automatic or trained 15 (Duchnowski 1994, Adjoudani 1996, Jourlin 1997, Meier 1997, Rogozan 1997, Matthews 1998, Movellan 1998, Miyajima 2000, Nakamura 2000, Potamianos 2000, the 2000 workshop report, Berthommier 2001, Heckmann 2001 in two papers, Heckmann 2003); manually per condition 6; none or fixed 5; not stated 14; 15 of the 26 that state a rule (confirmed, per-study labels). Read: [[2]](#ref-2), [[4]](#ref-4); at the matching passage [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9), [[12]](#ref-12).
- Tulips1 results used for the standing: audio-visual with added car noise, leave-one-speaker-out, prior 97.92% at 12 dB, 94.80% at 6 dB, video-only 84.37% [[2]](#ref-2) (Table 1); visual-only, prior 94.8% [[13]](#ref-13) (Sec. 5) and 90.6% [[7]](#ref-7) as tabulated in [[3]](#ref-3) (Table 5.7); later, 72% at -12 dB with NOISEX noise [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gurban, M., Thiran, J. “Audio-Visual Speech Recognition with a Hybrid SVM-HMM System.” *13th European Signal Processing Conference (EUSIPCO 2005)*, 2005. doi:[10.5281/zenodo.38970](https://doi.org/10.5281/zenodo.38970). Target. [wiki: doi-10.5281-zenodo.38970](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.38970/article.md)
2. <a id="ref-2"></a>Movellan, J. R., Mineiro, P. “Robust Sensor Fusion: Analysis and Application to Audio Visual Speech Recognition.” *Machine Learning*, 1998, 85–100. doi:[10.1023/A:1007468413059](https://doi.org/10.1023/A:1007468413059). Prior; Tulips1 audio-visual under car noise, leave-one-speaker-out.
3. <a id="ref-3"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Later; Tulips1 audio-visual under NOISEX noise, leave-one-speaker-out. [later] [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
4. <a id="ref-4"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Prior; hybrid MLP/HMM audio-visual recognizer with hand-set and automatic fusion weights. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; MS-TDNN audio-visual recognizer with entropy weights. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Ganapathiraju, A., Hamaker, J., Picone, J. “Hybrid SVM/HMM architectures for speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-859](https://doi.org/10.21437/ICSLP.2000-859). Prior; audio-only hybrid SVM/HMM, cited by the target.
7. <a id="ref-7"></a>Gordan, M., Kotropoulos, C., Pitas, I. “A Support Vector Machine-Based Dynamic Network for Visual Speech Recognition Applications.” *EURASIP Journal on Applied Signal Processing*, 2002, 1248–1259. doi:[10.1155/S1110865702207039](https://doi.org/10.1155/S1110865702207039). Prior; visual-only SVM recognizer on Tulips1, cited by the target.
8. <a id="ref-8"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; stream exponents from confidence measures. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
9. <a id="ref-9"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; discriminatively trained stream weights. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
10. <a id="ref-10"></a>Adjoudani, A., Benoît, C. “On the Integration of Auditory and Visual Parameters in an HMM-based ASR.” *Speechreading by Humans and Machines (NATO ASI Series)*, 1996, 461–471. doi:[10.1007/978-3-662-13015-5_35](https://doi.org/10.1007/978-3-662-13015-5_35). Prior; weighted product with dispersion weights at word level, cited by the target.
11. <a id="ref-11"></a>Movellan, J. R., Chadderdon, G. “Channel Separability in the Audio-Visual Integration of Speech: A Bayesian Approach.” *Speechreading by Humans and Machines (NATO ASI Series)*, 1996, 473–487. doi:[10.1007/978-3-662-13015-5_36](https://doi.org/10.1007/978-3-662-13015-5_36). Prior; audio-visual integration study, unclassified.
12. <a id="ref-12"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Auditory-Visual Speech Processing (AVSP 98)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; late integration with an entropy-derived weight. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
13. <a id="ref-13"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *5th International Conference on Spoken Language Processing (ICSLP 98)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Prior; 94.8% visual-only on Tulips1, leave-one-speaker-out. [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)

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
- [`components/M03/avsr-stream-weight-setting.csv`](../../components/M03/avsr-stream-weight-setting.csv): M03 topic "avsr-stream-weight-setting", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 15, 7 read in full)
- [`components/M06/avsr-frame-classifier-hybrid.csv`](../../components/M06/avsr-frame-classifier-hybrid.csv): M06 topic "avsr-frame-classifier-hybrid", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 29, 4 read in full)


## More reviews in Lip & face video

- [A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition](../a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition/) (2005). No shared benchmark: tested only on the authors' ten-speaker digit set. Per-frame choice among audio, video and joint streams echoes earlier multi-stream rules; compared only with fixed weights.
- [Exploiting lower face symmetry in appearance-based automatic speechreading](../exploiting-lower-face-symmetry-in-appearance-based-automatic-speechreading/) (2005). Level with the best on the 623-utterance IBM studio digit split (28.2% vs 28.56% WER); the symmetry idea predates it, and the gain is clear only up to 50 coefficients.
- [Problems associated with current area-based visual speech feature extraction techniques](../problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/) (2005). No earlier result on its CUAVE split; 42.74% error on seen speakers trails later unseen-speaker work (17%). Mean removal and the front-end diagnosis came earlier; 'speaker independent' is a mislabel.
- [Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise](../analysis-of-correlation-between-audio-and-visual-speech-features-for-clean-audio-feature-prediction/) (2006). No matched benchmark then or now; predicts formants from face video at about 12.3% error on one speaker with an existing mixture regression, and its broad-over-fine finding repeats Berthommier (2003).
- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.
- [Lip Localization and Viseme Classification for Visual Speech Recognition](../lip-localization-and-viseme-classification-for-visual-speech-recognition-alife/) (2007). No shared measure: 72.73% on three French lip-read syllables from 33 test tokens. The dark-mouth feature credited for the result had a 2001 precedent and is never tested by removal.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
