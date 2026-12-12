# A System for Audio-Visual Speech Recognition

I. Shdaifat, R.-R. Grigat. Proc. Interspeech 2005 (Lisbon), 2005. [doi:10.21437/Interspeech.2005-367](https://doi.org/10.21437/Interspeech.2005-367)

## Verdict

At publication the paper's headline, 41% visual-only word accuracy on 100 German city names in its own speaker-dependent ten-speaker corpus (Sec. 3.2.2), had no earlier result on the same data to stand against, and no later decoder in the collection reports on that corpus (Appendix), so it neither set nor trailed a mark [[1]](#ref-1). The one changed component, intensity integrated along curves swept between the mouth corners and reduced by DCT, is standard: 5 of 45 earlier lip-reading decoders already sampled appearance at positions set by a lip-contour model, among them grey-level profiles normal to the contour [[2]](#ref-2) and colour profiles along lines of a Bézier-edged lip model [[3]](#ref-3) (Appendix). Its own result, profiles above Bézier shape parameters (Fig. 7), repeats the direction of all five earlier matched comparisons (Appendix), and its claim that the hybrid "improves the recognition" (Sec. 1) has neither a mouth-box DCT arm nor a shape-plus-profile arm behind it. The abstract's "drastic" audio-visual gain is not quantified anywhere: Figs. 6-8 print no values, and the preference for concatenation over a two-stream HMM comes with no stream weights (Sec. 3.2.3).

## Against the field, component by component

### M06 Processing: contour-guided appearance features against shape parameters

**Usual approach:** 5 of 45 earlier lip-reading decoders compared shape-only lip features with features carrying grey-level or colour information under one recognizer, and appearance won in all five [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) (Appendix); 5 of 45 sampled appearance at positions given by a fitted lip contour (Appendix). The paper departs only in where the samples sit: curve end points are fixed at the mouth corners while the middle control point sweeps from -0.7w to +0.7w (Sec. 2.2; Fig. 4), so no inner contour has to be fitted.

**State of the art:** No later study reports on the paper's corpus (Appendix), so no matched number exists today; the latest matched shape-against-appearance comparison read (2009, GRID, 15 speakers, speaker-independent) keeps the ranking: shape 0.42, appearance 0.62, combined 0.65 word accuracy [[7]](#ref-7) [later].

Luettin et al. sampled grey-level profiles perpendicular to the contour and found intensity parameters "considerably higher" than shape, with the combination best at 90.6% (Tulips1, speaker-independent) [[2]](#ref-2). Vogt measured colour and intensity profiles along lines between nodes of a Bézier-edged lip model: 80% visual-only with the profile against 52.5% without (one talker, 40 words) [[3]](#ref-3). The paper's Bézier lip model appeared in the same group's 2003 paper, which announced the hybrid as under investigation with no recognition result [[8]](#ref-8); the 2005 text cites it for face extraction only (Sec. 2). The authors' own explanation of the weak shape score, missing teeth, tongue and mouth-region information (Sec. 3.2.2), is the one Luettin et al. gave. Not shown to beat the usual mouth-box DCT, the variant is standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced isolated German city names, 10 native speakers | Read speech | – | standard |
| M02 Training-only supervision | Word labels converted to phoneme strings (HADIFIX, BOMP) | Transcribed labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HTK training, 2500 words per speaker | Training on the test speakers | – | standard |
| M04 Use-time action | Offline isolated-word recognition | Offline recognition | – | standard |
| M05 Sensors | Frontal DV video 720 x 576 at 25 frames/s; microphone at 48 kHz | Frontal camera and microphone | – | standard |
| M06 Processing and decoding | Intensity integrated along curves swept between the mouth corners, 24 DCT coefficients; concatenation or two-stream HMM | Matched shape-against-appearance comparisons among 45 earlier decoders, appearance ahead in all (5) | – | standard |
| M07 Lexicon and LM | Closed 100-word vocabulary | Closed vocabulary | – | standard |
| M08 Output | One of 100 words | Word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word list | Prompted text | – | standard |
| M12 Evaluation | Speaker-dependent split, 500 test words per speaker; audio-visual results only in figures without values | One error rate per system on a fixed split | – | not reported |
| M13 Device and cost | Offline lab recordings; no run time or cost reported | Not reported | – | standard |

## Where the claims outrun the evidence

- **"Novel" and "new approach" (Sec. 2.1, 2.2).** Contour-guided profiles predate the paper by nine years and a Bézier-edged model with profiles by eight, and the paper cites neither (Appendix) [[2]](#ref-2), [[3]](#ref-3)<!--calc-->.
- **"Improves the recognition" (Sec. 1).** The visual arms are intensity, gradient, their combination and Bézier parameters (Sec. 3.2.2); none is the mouth-region DCT the paper itself names for large-vocabulary work (Sec. 1), and none joins shape with the profile, the best arm in 3 of 5 earlier matched comparisons (Appendix).
- **"Drastically" (Abstract), "most distinct in low SNR" (Sec. 4).** Audio-only, visual and audio-visual results exist only as Figs. 6-8, whose axes, bar labels and SNR ticks carry no digits in the archived paper (Figs. 6-8).
- **Concatenation beats the two-stream HMM (Sec. 3.2.3).** Earlier work found two-stream decision fusion in general superior to feature fusion [[9]](#ref-9); with no stream weights given (Sec. 3.2.3), the contrary result fits untuned weights as well as any property of the streams.
- **Repeated words in a speaker-dependent split.** Each word was said 30 times and 500 of 3000 tokens per speaker were held out (Sec. 3.1, 3.2), with the choice of repetitions and sessions unstated.

## What the field needs next

- **M06:** on one split, the corner-swept profile against mouth-box DCT, against contour-normal profiles, and joined with shape parameters.
- **M06 fusion:** two-stream HMMs with weights tuned on held-out data per SNR before ranking fusion schemes.
- **M12:** accuracies tabulated per SNR with the spread over the ten speakers.
- **M03:** leave-one-speaker-out over the ten speakers, the condition of [[2]](#ref-2).

## Questions for the authors

- What SNR values and accuracies lie behind Figs. 6-8?
- Which stream weights did the two-stream HMM use, chosen on which data?
- Were the HMMs word or phoneme models, with how many states and mixtures?
- Which repetitions and sessions form the 500 test words per speaker?

## Appendix: literature search

**M06, aam-shape-versus-appearance-features.** Inclusion rule for this review: lip-reading decoders of one filtered population (the study record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; the same group's 2001 viseme recognizer added; versions and repeated reports of one experiment merged; non-decoders removed by a checked list and a recognizer-term filter; target excluded), dated against 2005-09: prior before 2005-03, [concurrent] 2005-03 to 2006-03, [later] after. Each prior decoder is labelled (a) matched shape-only against appearance-bearing comparison under one recognizer and dataset, and (b) appearance sampled at positions set by a fitted lip contour (profiles along or across the contour, or shape-normalised texture); fixed mouth boxes do not count for (b).

- Counts: 7,345 unique studies slot-filled for this component; 193 studies of the topic table's earlier population name an AAM, ASM, lip-contour or shape-only term (keyword matches, unique studies, all years). This review's population: 45 prior decoders (46 records; a 2003 thesis merged with the 2001 report of the same experiment), 8 [concurrent], 816 [later], 1 date unresolved.
- Design labels (confirmed, unique studies): (a) 5 of 45 prior, appearance-bearing features ahead in 5 of 5; 3 of the 5 also test shape and appearance together. (b) 5 of 45 prior (Luettin 1996, Vogt 1997, Movellan 1999, Matthews 1998, the 2000 Johns Hopkins workshop). [Concurrent]: 0 matched comparisons. Every prior decoder whose main text names a lip-geometry, contour-model or shape-against-appearance term was read at the matching passage and labelled.
- Corpus search over the whole collection, all periods: the corpus name occurs in the target only; later citations of the authors concern lip modelling, not results on the corpus.
- Cited decoders: known-item recall 1.0 (3 of 3 in the collection found); Chan 2001, Chan et al. 1998 and Meier et al. 1999 have no source text and are labelled from the target's description.
- Read at the deciding passages: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8) (prior); [[7]](#ref-7) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-system-for-audio-visual-speech-recognition.bib](a-system-for-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Shdaifat, I., Grigat, R. “A System for Audio-Visual Speech Recognition.” *Proc. Interspeech 2005*, 2005, 1197-1200. doi:[10.21437/Interspeech.2005-367](https://doi.org/10.21437/Interspeech.2005-367). Target. [wiki: isca-shdaifat05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shdaifat05_interspeech/article.md)
2. <a id="ref-2"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading Using Shape and Intensity Information.” *Proc. ICSLP 1996*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; grey-level profiles normal to the lip contour, matched shape against intensity on Tulips1. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
3. <a id="ref-3"></a>Vogt, M. “Interpreted Multi-State Lip Models for Audio-Visual Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/vogt97_avsp.html> Prior; Bezier-edged lip model with colour and intensity profiles along model-defined lines. [wiki: isca-vogt97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vogt97_avsp/article.md)
4. <a id="ref-4"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Proc. Auditory-Visual Speech Processing (AVSP 1998), Terrigal*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; ASM against AAM on AVLetters; conference version of the target's reference [3]. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
5. <a id="ref-5"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 1999), Santa Cruz*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Prior; shape against shape plus contour-normal grey levels on Tulips1. [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md) [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md)
6. <a id="ref-6"></a>Wojdel, J. C., Rothkrantz, L. J. M. “Using Aerial and Geometric Features in Automatic Lip-reading.” *Proc. Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581). Prior; geometric-only against geometric plus intensity-derived features. [wiki: isca-wojdel01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wojdel01_eurospeech/article.md)
7. <a id="ref-7"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *Proc. Auditory-Visual Speech Processing (AVSP 2009), Norwich*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Later; matched AAM shape, appearance and combined features on GRID. [later] [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
8. <a id="ref-8"></a>Shdaifat, I., Grigat, R., Langmann, D. “A System for Automatic Lip Reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2003), St. Jorioz*, 2003, 121-126. <https://www.isca-archive.org/avsp_2003/shdaifat03_avsp.html> Prior, same group; five-Bezier-curve lip model, no recognition result; the target's reference [12]. [wiki: isca-shdaifat03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shdaifat03_avsp/article.md)
9. <a id="ref-9"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; two-stream decision fusion against feature fusion. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
