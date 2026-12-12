# Lip-Reading via Deep Neural Networks Using Hybrid Visual Features

Fatemeh Vakhshiteh, Farshad Almasganj, Ahmad Nickabadi. Image Analysis & Stereology, 2018. [DOI 10.5566/ias.1859](https://doi.org/10.5566/ias.1859)

## Verdict

The headline speaker-independent result, 76.91% word recognition on CUAVE digits [[1]](#ref-1), was below the best earlier visual-only CUAVE figure on the same six-fold rotation of six held-out speakers, 83% word accuracy from speaker-adapted visemic AAM features with HMMs [[2]](#ref-2), which still stands today (Appendix); that figure scores still speakers only, while the target keeps moving segments, so the 6.09-point gap is an upper bound<!--calc-->. The one changed component, the visual front end (M06), is standard: PCA appearance joined with ASM landmarks and lip width and height, followed by the LDA, MLLT and fMLLR chain the authors take from Almajai and colleagues [[3]](#ref-3), while 3 of 14 earlier CUAVE recognizers already combine shape and appearance (Appendix). The 61.5% against 40.9% phone recognition gain over DCT, ASM and geometric features (Table 1) does not isolate the hybrid features, because only the hybrid input gets the supervised projection and speaker adaptation. The claim to "compete well" with the state of the art rests on a 78.6% comparator on another split [[4]](#ref-4), whose own table lists 83.0% and 77.1% for HMM systems that the target does not report.

## Against the field, component by component

### M06 Processing: hybrid shape-and-appearance front end with speaker adaptation

**Usual approach:** For CUAVE digits, 9 of 14 earlier recognizers use hand-engineered visual features with HMM or SVM classifiers (6 appearance only, 3 shape and appearance combined) and 5 learned network features (Appendix); typical is 2DPCA with LDA and an HMM, 58.21% word accuracy with 12 held-out speakers [[5]](#ref-5). The paper concatenates 32 PCA coefficients with 38 ASM and geometric values, then adds LDA, MLLT and fMLLR (Sec. Hybrid visual feature extraction).

**State of the art:** The best visual-only CUAVE result on held-out speakers is still the 2009 figure of 83% word accuracy from visemic AAM shape and texture coefficients with per-speaker mean updates [[2]](#ref-2), on the target's own speaker rotation; the target sits 6.09 points below it, at publication and today<!--calc-->. With audio used in feature learning, CorrRNN (2017) reaches 96.22% with video at test on the odd/even split [[6]](#ref-6), a different condition.

Both halves precede the paper: AAM features already put shape and appearance in one vector, and the CUAVE prior that does so also normalises per speaker and scores higher [[2]](#ref-2). The LDA, MLLT and SAT chain is borrowed, as the authors state, from Almajai and colleagues (Sec. Hybrid visual feature extraction) [[3]](#ref-3). The claimed contribution, "the arrangement and newly inclusion of some function blocks" (Introduction), thus reduces to feeding PCA plus ASM landmarks instead of AAM parameters into that chain. The authors credit "the greatest influence" to the geometric features, but no run removes them, the PCA block or the adaptation. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced digits spoken to camera (CUAVE) | Voiced speech recorded for the corpus | – | standard |
| M02 Training-only supervision | Audio-aligned frame phone labels | Phone or word labels aligned with audio | – | standard |
| M03 Training and adaptation | CUAVE only; fMLLR speaker-adaptive training | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Mouth box from ASM landmarks | Mouth crops from face video | – | standard |
| M06 Processing and decoding | PCA + ASM landmarks + lip geometry; LDA, MLLT, fMLLR; DBN-HMM | Hand-engineered features, HMM or SVM (9 of 14); shape and appearance in 3 (3) | 83% word accuracy, held-out speakers [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Phone-pair bigram model; 10-word lexicon | Small grammar or n-gram model | – | standard |
| M08 Output | 19 phonemes and silence to digit words | Words or phones | – | standard |
| M09 Confirmation | None (offline study) | None in offline studies | – | not applicable |
| M10 Correction | None (offline study) | None in offline studies | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Own splits, six-fold held-out-speaker rotation; no run spread | Own CUAVE splits | 83% on the same rotation, still speakers [[2]](#ref-2) | standard |
| M13 Device and cost | Offline, one GPU | Offline processing | – | standard |

## Where the claims outrun the evidence

- **The Table 1 gain is not a feature comparison.** The DCT, ASM and geometric rows get only deltas and z-score normalisation (Sec. Baseline model); the hybrid row adds the label-supervised LDA, MLLT and fMLLR adaptation. The 20.6-point gap therefore mixes the feature combination with a transform the baselines never get<!--calc-->.
- **The state-of-the-art comparison omits stronger CUAVE figures.** The target explains the gap to 78.6% by a "more complicated recognizer" (Discussion), yet the same table of that paper lists 83.0% for visemic AAM with HMMs under six-fold cross-validation and 77.1% for patch features with HMMs [[4]](#ref-4), simpler recognizers than either; the first is the result of Papandreou and colleagues on the target's own speaker rotation [[2]](#ref-2). The authors concede CUAVE has no standard partition (Discussion).
- **Cross-corpus comparisons favour the target by task size.** Phone rates here use 19 phonemes and a phone-pair bigram from a 10-word lexicon (Sec. Baseline model) [[1]](#ref-1), yet 73.40% is set against 30.64% on IBM's large-vocabulary corpus and 76.91% against 54% on the 1,000-word Resource Management task (Discussion). The authors concede that lexicon and phoneme counts explain part of the 42.76-point difference, but still read both as evidence for the features.
- **The tuning gains have no spread.** The learning-rate step from 75.1% to 77.65% is called "significant" (Multi-speaker task) with no repeated runs. The choices come from multi-speaker results in Fig. 3, scored on data not named, and the speaker-independent task reuses them (Speaker-independent task), so the held-out speakers' second video parts informed the choice.
- **The test set is filtered.** Utterances with incomplete facial crops are dropped with no count (Database) [[1]](#ref-1).

## What the field needs next

- M06: an ablation passing DCT, ASM, PCA-only and hybrid inputs through the same LDA, MLLT and fMLLR chain and DBN-HMM.
- M12: results on a published CUAVE protocol (the still-speaker rotation [[2]](#ref-2) or the odd/even split [[4]](#ref-4)), with repeated runs.

## Questions for the authors

- Were the Fig. 3 selection accuracies scored on development or test parts?
- How many utterances were discarded for incomplete facial crops?
- What are the rates on still segments alone?
- How does this pipeline differ from the same group's earlier DNN-HMM lip reader on combined image-based and model-based features [[7]](#ref-7), which the paper does not cite?

## Appendix: literature search

Target first public 2018-07 (Image Analysis & Stereology, online 2018-07-09; received 2017-11-18); prior means first public before 2018-01, [concurrent] 2018-01 to 2019-01.

- M06, avletters-cuave-learned-visual-features. Inclusion rule: speech recognizers that report a CUAVE digit result with a visual stream (visual-only or audio-visual), one record per study, decided over every record of the topic table plus every CUAVE recognizer the target cites; AVLetters-only studies excluded here; each included prior study labelled by its visual front end (appearance only; shape and appearance combined; learned network features); result compared: CUAVE digit accuracy with video only at test and no test speaker in training. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 91 unique AVLetters or CUAVE studies, every one decided, plus one cited record added (Ngiam et al.). Included: 14 prior CUAVE recognizers, 0 [concurrent], 1 [later] (an audio-visual recognizer in noise); the rest excluded (AVLetters-only studies, speaker identification, voice activity detection, tracking, mentions only, surveys, the target). Petridis et al. 2017, excluded in the topic table as a reference-list mention, is included here because its Table 2 reports CUAVE digits. Design labels over the 14 prior CUAVE recognizers (confirmed): appearance features only 6; shape and appearance combined 3 (visemic AAM, AAM with HMM or DP matching, mouth geometry with tongue appearance); learned network features 5; three of the 14 have no source text in the collection. Known-item recall over the CUAVE recognizers the target cites that are in the collection (Ngiam et al., Petridis and Pantic, Petridis et al.): 1.0. Other target references are not CUAVE recognizers or have no record in the collection; the same group's 2017 DNN-HMM lip-reading paper [[7]](#ref-7) has no record and is not counted. Read in full or at the matching passage: [[2]](#ref-2) (state of the art), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-via-deep-neural-networks-using-hybrid-visual-features.bib](lip-reading-via-deep-neural-networks-using-hybrid-visual-features.bib).

1. <a id="ref-1"></a>Vakhshiteh, F., Almasganj, F., Nickabadi, A. “Lip-Reading via Deep Neural Networks Using Hybrid Visual Features.” *Image Analysis & Stereology*, 2018, 159-171. doi:[10.5566/ias.1859](https://doi.org/10.5566/ias.1859). [wiki: w2812118123-iasiss](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2812118123-iasiss/article.md)
2. <a id="ref-2"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
3. <a id="ref-3"></a>Almajai, I., Cox, S., Harvey, R., Lan, Y. “Improved speaker independent lip reading using speaker adaptive training and deep neural networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2722-2726. doi:[10.1109/ICASSP.2016.7472172](https://doi.org/10.1109/ICASSP.2016.7472172). Cited by the target with pages 272-6.
4. <a id="ref-4"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-visual-speech-recognition-with-lstms) [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
5. <a id="ref-5"></a>Wu, G., Zhu, J. “An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition.” *Interspeech*, 2007, 714-717. doi:[10.21437/Interspeech.2007-297](https://doi.org/10.21437/Interspeech.2007-297). [wiki: isca-wu07d-2dpca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d-2dpca/article.md) [wiki: isca-wu07d_2dpca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d_2dpca/article.md)
6. <a id="ref-6"></a>Yang, X., Ramesh, P., Chitta, R., Madhvanath, S., Bernal, E. A., Luo, J. “Deep Multimodal Representation Learning from Temporal Data.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 5066-5074. doi:[10.1109/CVPR.2017.538](https://doi.org/10.1109/CVPR.2017.538). arXiv:[1704.03152](https://arxiv.org/abs/1704.03152). [wiki: arxiv-1704.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.03152/article.md)
7. <a id="ref-7"></a>Rahmani, M. H., Almasganj, F. “Lip-reading via a DNN-HMM hybrid system using combination of the image-based and model-based features.” *International Conference on Pattern Recognition and Image Analysis (IPRIA)*, 2017, 195-199. doi:[10.1109/PRIA.2017.7983045](https://doi.org/10.1109/PRIA.2017.7983045).
