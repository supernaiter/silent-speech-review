# Audio-Visual Speech Recognition with a Hybrid SVM-HMM System

Mihai Gurban, Jean-Philippe Thiran. EUSIPCO 2005, Antalya. [doi:10.5281/zenodo.38970](https://doi.org/10.5281/zenodo.38970)

## Verdict

The headline, 91% word accuracy on Tulips1 digits at 10 dB white noise with audio and video near 80% each [[1]](#ref-1), has no earlier match, since none of the 31 classified earlier audio-visual recognizers reports Tulips1 with added noise (Appendix); the measure it shares with earlier work, video-only accuracy near 80%, trails 94.8% [[2]](#ref-2) and the 90.6% of the SVM lip-reader whose features it adopts [[3]](#ref-3), [[4]](#ref-4); today a later Tulips1 system holds 72% against 64% video-only at -12 dB [[4]](#ref-4), where this paper's fusion falls to video level. The changed component, SVM frame scoring for word HMMs in an audio-visual recognizer (M06), is ahead by design: none of the 31 classified earlier systems uses SVMs (Appendix), and the closest, Heckmann et al.'s MLP hybrid [[5]](#ref-5), already fuses audio and video frame posteriors with a weighted product of the same kind. The paper runs no Gaussian-mixture baseline (Secs. 5-6), so its conclusion that the hybrid beats plain HMMs (Sec. 6) rests on citations, not on its own data. Setting the fusion weight manually for each noise level (M03) is behind: earlier systems set it automatically from posterior entropy or stream confidence [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7), and in the closest of them the automatic weight comes within 0.5 points of the hand-set one<!--calc--> [[5]](#ref-5). With no held-out speakers described (Sec. 5, Fig. 8), the 91% reflects a weight chosen with the test scores in view and is best read as an upper bound.

## Against the field, component by component

### M06 Processing: SVM posteriors as HMM emissions in an audio-visual recognizer

**Usual approach:** Of the 31 classified earlier audio-visual recognizers (Appendix), 22 score frames with generative HMM or Gaussian-mixture models, 9 with neural networks (time-delay networks [[6]](#ref-6) or MLP hybrids [[5]](#ref-5)), and 0 with SVMs. SVM hybrids existed for audio alone [[8]](#ref-8) and lip-reading alone [[3]](#ref-3), both cited by the paper.

**State of the art:** The strongest comparable fusion before 2005 is Heckmann et al.'s MLP hybrid (2001): with babble noise at -6 dB its audio-visual error, 20.9% with hand-set and 21.4% with automatic weights, stays below the 22.1% video-only error [[5]](#ref-5). On Tulips1 the later best under noise is 72% at -12 dB (2007) [[4]](#ref-4).

Verdict: ahead by design, with results averaged over 12 held-out speakers (Sec. 5). The paper's novelty sentence (Sec. 1) holds against the Appendix population, and the deciding prior [[5]](#ref-5) differs mainly in the classifier: MLP phoneme posteriors fused by a weighted product and decoded by HMMs, as here. The design shows no benefit of its own: no GMM-HMM runs on the same folds, and the video stream with Gordan-style pixel features reaches about 80%, about 11 points under Gordan et al.'s 90.6%<!--calc--> on the same corpus [[4]](#ref-4). The authors report that decision fusion drops to video-only level at low SNR (Sec. 5); Heckmann et al.'s hybrid stays below video-only error at -6 dB [[5]](#ref-5).

### M03 Calibration: one fusion weight per noise level, set manually

**Usual approach:** 13 of the 31 classified earlier recognizers set stream weights automatically, from posterior entropy [[6]](#ref-6), [[5]](#ref-5), stream-confidence measures [[7]](#ref-7) or discriminative training [[9]](#ref-9); 4 set them manually per condition and 5 use none (Appendix).

**State of the art:** Heckmann et al.'s entropy-driven weight (2001) comes within 0.5 points<!--calc--> of the hand-set one at -6 dB (21.4% against 20.9% error) [[5]](#ref-5); on Tulips1, automatic weights hold 72% against 64% video-only at -12 dB (2007) [[4]](#ref-4).

Verdict: behind, against the best comparable work: at least 3 earlier systems estimate the weight from the data [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7), the best of them read. The authors found dispersion, taken from Adjoudani and Benoit [[10]](#ref-10), "a poor measure of confidence" (Sec. 5); entropy, which worked for the earlier hybrids, is not tried.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Tulips1 recordings of voiced digits | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Viseme labels on frames, assigned by eye for half the corpus | Frame or unit labels | – | standard |
| M03 Training and adaptation | One fusion weight per noise level, tuned manually | Weights set automatically or trained (13) | 72% at -12 dB, Tulips1, leave one speaker out, automatic weights (2007) [[4]](#ref-4) | behind |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | 11 kHz audio with added white noise; 100x75 mouth video, 30 frames/s | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | RBF SVM frame posteriors feeding word HMMs; weighted posterior product | Generative HMM or Gaussian-mixture scoring (22) | – | ahead |
| M07 Lexicon and LM | Closed set of 4 words | Closed vocabulary | – | standard |
| M08 Output | Isolated word | Word label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Tulips1, 12 speakers x 4 digits x 2 | Small isolated-word corpora | – | standard |
| M12 Evaluation | Word accuracy, leave one speaker out, mostly in figures | Same protocol on Tulips1 | – | standard |
| M13 Device and cost | Lip points hand-marked; cost not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "This certainly proves the validity of the multimodal approach" (Sec. 5) rests on 91% at 10 dB with α tuned manually for each SNR and plotted against leave-one-speaker-out accuracy (Fig. 8), with no held-out speakers described. The error fall from about 20% to 9% (55% relative)<!--calc--> is large, but it uses the best weight on the reported scores.
- "Hybrid speech recognition systems perform better than simple HMM-based ones" (Sec. 6) is untested here (Figs. 6-8).
- The abstract says fusion beats either modality; feature concatenation on clean audio (Fig. 6) and decision fusion at low SNR (Sec. 5) do not, and the conclusion softens this to "most of the time" (Sec. 6).

## What the field needs next

- M06: SVM and GMM emissions on identical 36-dimensional audio and pixel features, labels and folds.
- M03: an automatic weight (posterior entropy or an SNR estimate) chosen on training speakers and scored on the held-out speaker at every SNR.

## Questions for the authors

- Which half of Tulips1 carries the hand-assigned viseme labels, and does the test speaker of each fold ever contribute labelled frames?
- On which data was α tuned for each SNR?
- How does the 91% compare with Movellan and Chadderdon's Bayesian audio-visual integration [[11]](#ref-11), published in the same volume as the Adjoudani and Benoit chapter the paper cites [[10]](#ref-10)?

## Appendix: literature search

- M06, avsr-frame-classifier-hybrid. Inclusion rule: recognizers that take both audio and mouth video and output words or speech units; perception, synthesis, enhancement, separation, lip-tracking-only and corpus-only studies, overviews, and visual-only or audio-only recognizers excluded; versions and repeated reports of one system merged; recognizers the target cites added; target excluded. Dated against 2005-09: prior before 2005-03, [concurrent] 2005-03 to 2006-03. Counts: keyword population 1,011 unique studies of all years (pattern match), 7,345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision, those first public after 2006-03 excluded as [later]. Prior population 32: 30 in the collection plus Adjoudani and Benoit 1996 [[10]](#ref-10), labelled from the target's description, and Movellan and Chadderdon 1996 [[11]](#ref-11), unclassified. Frame scorer among the 31 classified: SVM 0, neural network 9, generative HMM or Gaussian mixture 22 (confirmed, per-study labels). [Concurrent] included 2, both generative. Keyword check over all main texts for support vector or SVM together with audio-visual wording: 320 files, 1 earlier (an IBM overview that cites a visual-only SVM recognizer), 0 earlier audio-visual SVM recognizers. Deciding prior read: [[5]](#ref-5); read at the matching passage: [[6]](#ref-6). Known-item recall 1.0 (3 of 3).
- M03, avsr-stream-weight-setting. Inclusion rule: the same population, each labelled for how stream weights are set. Counts: keyword population 1,011 unique studies (pattern match), 7,345 slot-filled. Of the 31 classified priors: automatic or trained 13 (Duchnowski 1994, Adjoudani 1996, Jourlin 1997, Meier 1997, Rogozan 1997, Matthews 1998, Miyajima 2000, Nakamura 2000, Potamianos 2000, the 2000 workshop report, Heckmann 2001 in two papers, Heckmann 2003); manually per condition 4; none or fixed 5; not stated 9 (confirmed, per-study labels). Read: [[5]](#ref-5); at the matching passage [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[12]](#ref-12).
- Tulips1 results used for the standing: visual-only, leave-one-speaker-out, prior 94.8% [[2]](#ref-2) and 90.6% [[3]](#ref-3) as tabulated in [[4]](#ref-4); audio-visual with added noise, later 72% at -12 dB [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system.bib](audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system.bib).

1. <a id="ref-1"></a>Gurban, M., Thiran, J. “Audio-Visual Speech Recognition with a Hybrid SVM-HMM System.” *13th European Signal Processing Conference (EUSIPCO 2005)*, 2005. doi:[10.5281/zenodo.38970](https://doi.org/10.5281/zenodo.38970). Target. [wiki: doi-10.5281-zenodo.38970](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.38970/article.md)
2. <a id="ref-2"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *5th International Conference on Spoken Language Processing (ICSLP 98)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Prior; 94.8% visual-only on Tulips1, leave-one-speaker-out. [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
3. <a id="ref-3"></a>Gordan, M., Kotropoulos, C., Pitas, I. “A Support Vector Machine-Based Dynamic Network for Visual Speech Recognition Applications.” *EURASIP Journal on Applied Signal Processing*, 2002, 1248–1259. doi:[10.1155/S1110865702207039](https://doi.org/10.1155/S1110865702207039). Prior; visual-only SVM recognizer on Tulips1, cited by the target.
4. <a id="ref-4"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Later; Tulips1 audio-visual under NOISEX noise, leave-one-speaker-out. [later] [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
5. <a id="ref-5"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Prior; hybrid MLP/HMM audio-visual recognizer with hand-set and automatic fusion weights. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)
6. <a id="ref-6"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; MS-TDNN audio-visual recognizer with entropy weights. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; stream exponents from confidence measures. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
8. <a id="ref-8"></a>Ganapathiraju, A., Hamaker, J., Picone, J. “Hybrid SVM/HMM architectures for speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-859](https://doi.org/10.21437/ICSLP.2000-859). Prior; audio-only hybrid SVM/HMM, cited by the target.
9. <a id="ref-9"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; discriminatively trained stream weights. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
10. <a id="ref-10"></a>Adjoudani, A., Benoît, C. “On the Integration of Auditory and Visual Parameters in an HMM-based ASR.” *Speechreading by Humans and Machines (NATO ASI Series)*, 1996, 461–471. doi:[10.1007/978-3-662-13015-5_35](https://doi.org/10.1007/978-3-662-13015-5_35). Prior; weighted product with dispersion weights at word level, cited by the target.
11. <a id="ref-11"></a>Movellan, J. R., Chadderdon, G. “Channel Separability in the Audio-Visual Integration of Speech: A Bayesian Approach.” *Speechreading by Humans and Machines (NATO ASI Series)*, 1996, 473–487. doi:[10.1007/978-3-662-13015-5_36](https://doi.org/10.1007/978-3-662-13015-5_36). Prior; audio-visual integration study not cited by the target.
12. <a id="ref-12"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Auditory-Visual Speech Processing (AVSP 98)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; late integration with an entropy-derived weight. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
