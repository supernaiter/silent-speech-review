# Lip-Reading via Deep Neural Networks Using Hybrid Visual Features

Fatemeh Vakhshiteh, Farshad Almasganj, Ahmad Nickabadi. Image Analysis & Stereology, 2018. [DOI 10.5566/ias.1859](https://doi.org/10.5566/ias.1859)

## Verdict

The headline speaker-independent result, 76.91% word recognition on CUAVE digits [[1]](#ref-1), sat between the two earlier AAM + HMM figures on the same 30/6 six-fold speaker scheme, 75.7% (2007, as listed in [[2]](#ref-2)) and 83% [[3]](#ref-3), and below the best earlier CUAVE figure on any protocol, 85.0% with 9-fold cross-validation (as listed in [[4]](#ref-4)); today the best video-only figure is 87.3%, a mean of ten runs on the odd/even split [[4]](#ref-4). The 83% comes from pre-segmented still-speaker digits and the best point of a coefficient sweep, so the 6.09-point gap likely overstates the matched difference<!--calc-->. The one changed component, the visual front end (M06), is standard: PCA appearance plus ASM landmarks and lip geometry, then the LDA, MLLT and fMLLR chain "inspired from" Almajai and colleagues [[5]](#ref-5), while 4 of 17 earlier CUAVE recognizers already combine shape and appearance (Appendix). The 61.5% against 40.9% phone recognition gain over DCT, ASM and geometric features (Table 1) does not isolate the hybrid features, because only the hybrid input gets the supervised projection and speaker adaptation. The claim to "compete well" with the state of the art rests on a 78.6% comparator on another split [[2]](#ref-2), whose own table also lists 75.7%, 77.1% and 83.0% for HMM systems that the target does not report.

## Against the field, component by component

### M06 Processing: hybrid shape-and-appearance front end with speaker adaptation

**Usual approach:** For CUAVE digits, 12 of 17 earlier recognizers use hand-engineered visual features with HMM or SVM classifiers (7 appearance only, 4 shape and appearance combined) and 5 learned network features (Appendix); typical is 2DPCA with LDA and an HMM, 58.21% with 12 held-out speakers [[6]](#ref-6). The paper concatenates 32 PCA coefficients with 38 ASM and geometric values, then adds LDA, MLLT and fMLLR (Sec. Hybrid visual feature extraction).

**State of the art:** At publication the best video-only CUAVE figures were 85.0% (9-fold) and, on the 30/6 six-fold scheme, 83% from speaker-adapted visemic AAM coefficients [[3]](#ref-3); today it is 87.3% (s.d. 0.7, ten runs) from a 2019 end-to-end network on the odd/even split [[4]](#ref-4), 10.39 points above the target on a different split and metric<!--calc-->.

Both halves precede the paper. The best six-fold CUAVE prior already combines shape and appearance and normalises per speaker [[3]](#ref-3), and Almajai and colleagues applied MLLT and SAT to CSAM, a PCA over concatenated AAM shape and appearance, as the target's related-work section says [[5]](#ref-5); the authors themselves credit Lan et al. 2009 for combined features being more informative. The claimed contribution (Introduction) thus reduces to substituting PCA plus ASM coordinates for CSAM. The authors credit "the greatest influence" to the geometric features, but no run removes them or the adaptation. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced digits spoken to camera (CUAVE) | Voiced speech recorded for the corpus | – | standard |
| M02 Training-only supervision | Audio-aligned frame phone labels | Phone or word labels aligned with audio | – | standard |
| M03 Training and adaptation | CUAVE only; fMLLR speaker-adaptive training | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Mouth box from ASM landmarks | Mouth crops from face video | – | standard |
| M06 Processing and decoding | PCA + ASM + lip geometry; LDA, MLLT, fMLLR; DBN-HMM | Hand-engineered features, HMM or SVM (12 of 17); shape and appearance in 4 (4) | 87.3%, odd/even split [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Phone-pair bigram model; 10-word lexicon | Small grammar or n-gram model | – | standard |
| M08 Output | 19 phonemes and silence to digit words | Words or phones | – | standard |
| M09 Confirmation | None (offline study) | None in offline studies | – | not applicable |
| M10 Correction | None (offline study) | None in offline studies | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Own splits; no run spread | Own CUAVE splits | 83%, same scheme, still speakers [[3]](#ref-3) | standard |
| M13 Device and cost | Offline, one GPU | Offline processing | – | standard |

## Where the claims outrun the evidence

- **The Table 1 gain is not a feature comparison.** The DCT, ASM and geometric rows get only deltas and z-score normalisation (Sec. Baseline model; Fig. 1); the hybrid row adds supervised LDA, MLLT and fMLLR. The 20.6-point gap therefore mixes the feature combination with a transform the baselines never get<!--calc-->.
- **The state-of-the-art comparison omits stronger CUAVE figures.** The target explains its gap to 78.6% by a "more complicated recognizer" (Discussion), yet that table lists 75.7% and 83.0% for AAM features with HMMs under six-fold cross-validation and 77.1% for patch features with HMMs [[2]](#ref-2), all with simpler HMM back ends, though Petridis and colleagues flag the visemic AAM front end as more complicated than theirs; the 83.0% is the result of Papandreou and colleagues on the same 30/6 six-fold scheme [[3]](#ref-3). The authors concede CUAVE has no standard partition (Discussion).
- **Cross-corpus comparisons favour the target.** Phone rates use 19 phonemes and a phone-pair bigram from a 10-word lexicon (Sec. Baseline model) [[1]](#ref-1), yet 73.40% is set against 30.64% on IBM's large-vocabulary corpus and 76.91% against 54% on the 1,000-word Resource Management task (Discussion). The authors concede that lexicon and phoneme counts explain part of the 42.76-point difference.
- **The tuning gains have no spread.** The step from 75.1% to 77.65% is called "significant" (Multi-speaker task) with no repeated runs. The architecture was picked from multi-speaker results in Fig. 3, scored on data not named, and kept for the speaker-independent task, so data from the speakers later held out informed it.
- **The borrowed blocks are also called new.** The MLLT and SAT blocks are "inspired from" Almajai and colleagues, yet the same section says they add value "which had not been considered in this manner before" (Hybrid visual feature extraction) [[1]](#ref-1).
- **The test set is filtered.** Utterances with incomplete facial crops are dropped with no count (Database) [[1]](#ref-1).

## What the field needs next

- M06: an ablation passing DCT, ASM, PCA-only and hybrid inputs through the same adaptive chain and DBN-HMM.
- M12: results on a published CUAVE protocol (the still-speaker six-fold scheme [[3]](#ref-3) or the odd/even split [[4]](#ref-4)), with repeated runs.

## Questions for the authors

- Were the Fig. 3 selection accuracies scored on development or test parts?
- How many utterances were discarded for incomplete facial crops?
- How does this pipeline differ from the same group's uncited earlier DNN-HMM lip reader on combined image- and model-based features [[7]](#ref-7)?

## Appendix: literature search

Target first public 2018-07 (Image Analysis & Stereology, online 2018-07-09; received 2017-11-18); prior means first public before 2018-01, [concurrent] 2018-01 to 2019-01.

- M06, avletters-cuave-learned-visual-features. Inclusion rule: speech recognizers that report a CUAVE digit result with a visual stream (visual-only or audio-visual), one record per study, decided over every record of the topic table plus every CUAVE recognizer the target cites and every CUAVE recognizer listed in the result tables of the read CUAVE studies; AVLetters-only studies excluded here; each included prior study labelled by its visual front end (appearance only; shape and appearance combined; learned network features); result compared: CUAVE digit accuracy with video only at test and no test speaker in training. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 91 unique AVLetters or CUAVE studies, every one decided, plus one cited record added (Ngiam et al.). A second keyword pass for the split spelling "CUA VE" over main texts matched 112 records, 55 of them outside the topic table; all 55 were decided (versions of included studies, mentions in related work, corpus overviews, surveys or reference lists), and two studies excluded in the topic table were included: Petridis et al. 2017 (prior) and Petridis et al. 2019 ([later]), both reporting CUAVE digits in their Table 2. Included: 17 prior CUAVE recognizers (three known only from the result tables of [[2]](#ref-2) and [[4]](#ref-4): AAM + HMM 2007, patch features + HMM 2006, SVM + MKL 2013), 0 [concurrent], 2 [later]. Design labels over the 17 prior CUAVE recognizers (confirmed): appearance features only 7; shape and appearance combined 4 (AAM in three, mouth geometry with tongue appearance in one); hand-engineered with type not stated 1; learned network features 5; three of the 17 have no source text in the collection. Known-item recall over the CUAVE recognizers the target cites that are in the collection (Ngiam et al., Petridis and Pantic, Petridis et al.): 1.0. Other target references are not CUAVE recognizers or have no record in the collection; the same group's 2017 DNN-HMM lip-reading paper [[7]](#ref-7) has no record and is not counted. Read in full or at the matching passage: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Vakhshiteh, F., Almasganj, F., Nickabadi, A. “Lip-Reading via Deep Neural Networks Using Hybrid Visual Features.” *Image Analysis & Stereology*, 2018, 37(2), 159-171. doi:[10.5566/ias.1859](https://doi.org/10.5566/ias.1859). [wiki: w2812118123-iasiss](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2812118123-iasiss/article.md)
2. <a id="ref-2"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-visual-speech-recognition-with-lstms) [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
3. <a id="ref-3"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
4. <a id="ref-4"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
5. <a id="ref-5"></a>Almajai, I., Cox, S., Harvey, R., Lan, Y. “Improved speaker independent lip reading using speaker adaptive training and deep neural networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2722-2726. doi:[10.1109/ICASSP.2016.7472172](https://doi.org/10.1109/ICASSP.2016.7472172). Cited by the target with pages 272-6.
6. <a id="ref-6"></a>Wu, G., Zhu, J. “An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition.” *Interspeech*, 2007, 714-717. doi:[10.21437/Interspeech.2007-297](https://doi.org/10.21437/Interspeech.2007-297). [wiki: isca-wu07d-2dpca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d-2dpca/article.md) [wiki: isca-wu07d_2dpca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d_2dpca/article.md)
7. <a id="ref-7"></a>Rahmani, M. H., Almasganj, F. “Lip-reading via a DNN-HMM hybrid system using combination of the image-based and model-based features.” *International Conference on Pattern Recognition and Image Analysis (IPRIA)*, 2017, 195-199. doi:[10.1109/PRIA.2017.7983045](https://doi.org/10.1109/PRIA.2017.7983045).
