# Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition

Prashant Borde, Amarsinh Varpe, Ramesh Manza, Pravin Yannawar. arXiv preprint, 2014; International Journal of Speech Technology 18(2):167-175, 2015. [arXiv:1407.1165](https://arxiv.org/abs/1407.1165) · [doi:10.1007/s10772-014-9257-1](https://doi.org/10.1007/s10772-014-9257-1)

## Verdict

On its own corpus of 12 Marathi city names the paper reports 63.88% visual-only word accuracy, 23 of 36 test utterances [[1]](#ref-1), a measure no earlier or later study shares (Appendix); the nearest earlier closed-vocabulary result, 90.6% on four Tulips1 digits with each of 12 speakers held out in turn [[2]](#ref-2), and the nearest later Indian-language result, 91.90% on five Kannada words from 10 subjects [[3]](#ref-3), use other vocabularies and splits. Its one changed component, Zernike moments of a binary lip mask per frame, stacked over 52 frames and matched by Euclidean distance after PCA (M06), is standard: 2 of the 104 earlier lip-reading recognisers with source text already used moments of the lip region [[4]](#ref-4), [[5]](#ref-5), and Zernike moments had already classified visemes [[6]](#ref-6), so the "new technique" of Sec. 5 is not new (Appendix). Its evaluation (M12) is behind: the conclusion that Zernike features are "more reliable and accurate" (Sec. 5) rests on no second feature, while at least 4 earlier recognisers compared features inside one recogniser on one split (Appendix). The 36-utterance test gives the 63.88% a 95% interval of roughly 48% to 78%<!--calc-->, and the audio-visual recognition of the title is never run: no fused result and no noisy audio appear (Secs. 4-5).

## Against the field, component by component

### M06 Processing: Zernike moments of a binary lip mask, whole-word matching

**Usual approach:** Before 2014, lip-reading recognisers fed pixel-transform, shape-model or contour features to a recogniser, most often an HMM; 102 of the 104 earlier recognisers with source text use no image-moment descriptor (Appendix), e.g. [[2]](#ref-2), [[7]](#ref-7). The paper takes moments up to the 9th order of a thresholded lip mask (Secs. 3.1-3.2) and matches one 468-value vector per word by Euclidean distance with no temporal model (Secs. 3.3, 4.1).

**State of the art:** No later result on this corpus exists (Appendix); the nearest later Indian-language word study (2023) reaches 91.90% on five Kannada words with a VGG16 network [[3]](#ref-3), on another corpus and vocabulary, so the gap of about 28 points<!--calc--> measures no component.

Moment descriptors of the lip region predate the paper: Czap used geometric moments as lip-shape descriptors and reached 81% on visual vowels [[4]](#ref-4); Potamianos et al. put central moments of the lip-contour interior into their geometric front end [[5]](#ref-5); Shaikh et al. classified visemes from Zernike moments of motion-history images [[6]](#ref-6), online in 2012. The paper cites none of them, and none of the eight recognisers it does cite uses moments by its own description (Appendix; Sec. 1). What is new is narrow: Zernike moments of a per-frame binary mask. The mask discards the teeth and tongue that Czap restored with an extra intensity factor [[4]](#ref-4), and the whole-word vector assumes every word fills the same 52 frames (Sec. 3.3), an alignment HMM recognisers such as [[2]](#ref-2) did not need. Verdict: standard; this variant of an existing feature family is shown once, against no alternative.

### M12 Evaluation: one feature, 36 test utterances

**Usual approach:** A paper crediting accuracy to a feature ran competing features inside one recogniser on one split; at least 4 of the 104 earlier recognisers did so (Appendix): shape against intensity [[2]](#ref-2), geometric against wavelet [[5]](#ref-5), DCT against AAM [[7]](#ref-7), PCA, DCT and optical flow [[8]](#ref-8).

**State of the art:** No study up to 2026 reports another result on this corpus (Appendix).

With no second feature on the same 36 test utterances, "more reliable and accurate" (Sec. 5) has no referent. The best comparable prior, Luettin et al., ran shape, intensity and both in the same word HMMs, each of 12 speakers held out in turn, and found the combination best at 90.6% [[2]](#ref-2). Earlier evidence on moment-type features points the other way: the moment-bearing geometric front end of Potamianos et al. lost to a DWT front end in the same recogniser [[5]](#ref-5). The split is also unclear: Sec. 2 states 70/30, yet 72 training utterances (Sec. 3.3) and 36 test make 67/33 of 108 utterances, 9% of the corpus<!--calc-->, from speakers not named. Verdict: behind, against the best comparable work, Luettin et al.; the Sec. 5 conclusion does not stand.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own corpus: 12 Marathi city names, 10 speakers, 10 repetitions each | Own laboratory corpus with a closed small vocabulary | – | standard |
| M02 Training-only supervision | Word labels only | Word labels only | – | standard |
| M03 Training and adaptation | PCA fitted on 72 training utterances; training vectors stored as templates | Models fitted on a training portion of the same corpus | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Frontal camera at 720x576, one of three recorded views | Frontal mouth-region video | – | standard |
| M06 Processing and decoding | Zernike moments (to 9th order) of a binary lip mask per frame, 52 frames stacked, PCA, Euclidean nearest match | Pixel-transform, shape-model or contour features without image moments, mostly with HMMs (102) | – | standard |
| M07 Lexicon and LM | Closed 12-word set, no language model | No language model in isolated-word studies | – | standard |
| M08 Output | One of 12 city names | One word from a closed set | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word labels | Prompted word labels | – | standard |
| M12 Evaluation | One visual feature, 72 training and 36 test utterances, speaker assignment not stated | Competing features compared in one recogniser on one split (4) | – | behind |
| M13 Device and cost | Not stated | Not stated in offline studies | – | not applicable |

## Where the claims outrun the evidence

- The title and Fig. 3.1 promise audio-visual recognition with integration (Sec. 3); Table 3.c reports audio-only and visual-only results only.
- The Abstract invokes noisy conditions and Sec. 4.2 says vision helps when audio is degraded; the 100% audio result uses 36 recorded utterances with no added noise (Sec. 4.2).
- Likening 63.88% to the 60-80% of hearing-impaired lip readers (Sec. 1; Sec. 4.2) sets a closed 12-word choice, where chance is 8.3%<!--calc-->, against an uncited human figure.

## What the field needs next

- M06: Zernike moments against DCT or PCA pixel features, and against moments of the grey-level mouth, in one recogniser on one split with a temporal model.
- M12: all 1,200 utterances with each of the 10 speakers held out in turn, and a fused audio-visual result under added acoustic noise.

## Questions for the authors

- Which speakers and repetitions form the 72 training and 36 test utterances, and do test speakers appear in training?
- How are words of different duration fitted to 52 frames before the Euclidean match?

## Appendix: literature search

Population for both topics: machine lip-reading recognisers (visual-only or audio-visual) with a recognition result, taken from the decided candidates of the topic table word-lipreading-visual-front-end-pre-lrw (7,345 slot-filled unique studies in the whole collection; 371 keyword-matched candidates; 389 decided candidates after the table's earlier additions and merging versions by real title), re-dated against arXiv v1 (2014-07): prior before 2014-01, [concurrent] 2014-01 to 2015-01, [later] after 2015-01. Result: 111 prior recognisers (104 with source text, 7 without), 11 [concurrent], 229 excluded. Same-author earlier recognisers in the collection: 0. Other mentions of this corpus in the collection: a [later] thesis restating the paper's 63.88% and a [later] citation of the corpus paper, neither with a new result.

**M06, word-lipreading-visual-front-end-pre-lrw.** Inclusion rule: each prior recogniser with source text labelled by whether image-moment descriptors of the lip region (Zernike, Hu, geometric, central or other orthogonal moments) enter its recogniser, decided by a main-text search for the word moment over all 104, every match checked; moments named only in related work do not count; recognisers the target cites without source text are labelled from the target's description. Design labels (confirmed, unique studies): image-moment lip descriptors 2 of 104 [[4]](#ref-4), [[5]](#ref-5); Zernike moments 0 of 104; moment terms in related work only 1; no image-moment descriptor 102 of 104. Outside the collection: Zernike moments of motion-history images [[6]](#ref-6), read at the abstract. Of the eight lip-reading recognisers the target cites outside the collection, none uses moments by the target's description; Matthews et al. 2002 is in the table without source text. Known-item recall: 1 of 9 cited recognisers in the collection. State of the art: no later result on this corpus; nearest later [[3]](#ref-3).

**M12, lipreading-feature-comparison-protocol.** Inclusion rule: the same 104 prior recognisers with source text, labelled by whether the study's own experiment compares two or more visual feature types inside one recogniser on one training and test split; comparisons with other papers' numbers or in related work do not count. Main-text keyword matches for a feature comparison: 26 of 104 (upper bound); checked same-split comparisons: 4, two inside the matches [[7]](#ref-7), [[8]](#ref-8) and two found outside them [[2]](#ref-2), [[5]](#ref-5); 24 matches unclassified. Keyword-matched unique studies in this topic table over the whole collection: 975.

Papers read besides the target: [[4]](#ref-4) (Secs. 2-3), [[5]](#ref-5) (Secs. 4.2, 6, Table 3), [[2]](#ref-2) (Secs. 6-7), [[7]](#ref-7) (Sec. 3), [[8]](#ref-8) (Sec. 4.2), [[3]](#ref-3) (Sec. 4); [[6]](#ref-6) read at the abstract.

## References

Numbered by first citation. BibTeX in the same order and keys: [recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition.bib](recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Borde, P., Varpe, A., Manza, R., Yannawar, P. “Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition.” *International Journal of Speech Technology*, 2015, 18(2), 167-175. doi:[10.1007/s10772-014-9257-1](https://doi.org/10.1007/s10772-014-9257-1). arXiv:[1407.1165](https://arxiv.org/abs/1407.1165). Target; arXiv v1 4 July 2014, journal version online 21 October 2014. [wiki: arxiv-1407.1165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1407.1165/article.md)
2. <a id="ref-2"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Fourth International Conference on Spoken Language Processing (ICSLP 96)*, 1996, 58-61. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; shape, intensity and combined features in the same HMMs on Tulips1, leave-one-speaker-out. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
3. <a id="ref-3"></a>Rudregowda, S., Patil Kulkarni, S., H L, G., Ravi, V., Krichen, M. “Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network.” *Acoustics*, 2023, 5(1), 343-353. doi:[10.3390/acoustics5010020](https://doi.org/10.3390/acoustics5010020). Later; five Kannada words, 10 subjects. [later] [wiki: doi-10.3390-acoustics5010020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-acoustics5010020/article.md)
4. <a id="ref-4"></a>Czap, L. “Lip Representation by Image Ellipse.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-759](https://doi.org/10.21437/ICSLP.2000-759). Prior; geometric moments as lip-shape descriptors, inner-lip ellipse plus an intensity factor. [wiki: isca-czap00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-czap00_icslp/article.md)
5. <a id="ref-5"></a>Potamianos, G., Cosatto, E., Graf, H. P., Roe, D. B. “Speaker independent audio-visual database for bimodal ASR.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 65-68. <https://www.isca-archive.org/avsp_1997/potamianos97_avsp.html> Prior; geometric front end with central moments of the lip-contour interior against a DWT front end in the same HMMs. [wiki: isca-potamianos97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos97_avsp/article.md)
6. <a id="ref-6"></a>Shaikh, A. A., Kumar, D. K., Gubbi, J. “Automatic visual speech segmentation and recognition using directional motion history images and Zernike moments.” *The Visual Computer*, 2013, 29(10), 969-982. doi:[10.1007/s00371-012-0751-7](https://doi.org/10.1007/s00371-012-0751-7). Prior; Zernike moments of directional motion history images, SVM, viseme recognition.
7. <a id="ref-7"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving visual features for lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> Prior; 2D-DCT and AAM features compared on one corpus. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
8. <a id="ref-8"></a>Cappelletta, L., Harte, N. “Phoneme-to-viseme mapping for visual speech recognition.” *International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322–329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; PCA, DCT and optical-flow features compared on one speaker-disjoint VidTimit split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
