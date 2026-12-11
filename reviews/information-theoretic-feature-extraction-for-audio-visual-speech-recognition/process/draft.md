# Information Theoretic Feature Extraction for Audio-Visual Speech Recognition

Mihai Gurban, Jean-Philippe Thiran. IEEE Transactions on Signal Processing 57(12), 2009. [doi:10.1109/TSP.2009.2026513](https://doi.org/10.1109/TSP.2009.2026513)

## Verdict

The headline, 92.0% audio-visual word accuracy on CUAVE digits at 10 dB babble noise against 85.3% audio-only, with stream weights picked on the test results<!--calc--> [[1]](#ref-1), has no matched earlier or later result: the closest earlier CUAVE system, the authors' own 2007 paper, used white noise at -10 dB and six-speaker test sets [[2]](#ref-2), and the [concurrent] babble-noise CUAVE study of Papandreou et al. tunes weights on held-out speakers [[3]](#ref-3). The changed component, mutual-information selection of DCT coefficients with a redundancy penalty (M06), is standard: of 47 classified earlier recognizers with pixel-based visual features, 1 already penalises redundancy, Drugman, Gurban and Thiran 2007, with the same conditional-mutual-information criterion on the same corpus (Appendix). The claim of §I that such penalties "were not applied before to the AVSR problem" therefore fails against the paper's own reference 16 [[2]](#ref-2). Its main comparison, "better than LDA", uses one LDA on 192 DCT coefficients with deltas (§IV-C), not the field's intra-frame and inter-frame LDA/MLLT cascade [[4]](#ref-4), [[5]](#ref-5). The ranking of MIFS against CMI rests on differences such as 0.7 points at 20 dB (§V-F) with no fold-level spread, and dimensionality and weights are read off test results, as the authors concede (§§IV-B, V-F).

## Against the field, component by component

### M06 Processing: visual feature selection by mutual information with a redundancy penalty

**Usual approach:** Of the 47 classified earlier lip-reading and audio-visual recognizers with pixel-based visual features (Appendix), 23 truncate or project without labels (highest-energy DCT, principal components, subsampling) and 20 apply a supervised LDA projection, in the IBM line an intra-frame LDA/MLLT followed by an inter-frame LDA/MLLT over 11 or 15 stacked frames to 41 dimensions [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4). Three rank coefficients by mutual information alone, among them Scanlon et al., who still pass the selection through that cascade [[4]](#ref-4). The paper replaces the projection with greedy selection that subtracts pairwise redundancy (MIFS) or maximises a pairwise conditional mutual information (CMI), and feeds 4 to 192 selected coefficients to the HMMs with no projection afterwards (§§IV-C, IV-D).

**State of the art:** The same design was published in 2007: CMI as the first proposed method and MIFS as a comparison on CUAVE DCT and PCA features, concluding that "computing relevant redundancy, as opposed to just redundancy, leads to better features" [[2]](#ref-2). On CUAVE with babble noise the [concurrent] Papandreou et al. reach 83% visual-only word accuracy with six shape and six texture AAM coefficients against 71% for PCA [[3]](#ref-3).

Verdict: standard. The design is rare (1 of 47 earlier, Appendix), but that one instance, read in full, is the authors' own paper on the same corpus [[2]](#ref-2); this paper adds an evaluation from clean audio to -10 dB babble noise and from 4 to 192 features. At 10 dB both MI methods beat LDA at every dimensionality (§V-F), and with clean audio the relative error reduction from LDA to MIFS is 16.6% (§V-E). The redundancy penalty itself is a small effect: over maximum MI it adds 0.7 points (8% relative) at 20 dB (§V-F) and an average 5.5% (MIFS) or 4.6% (CMI) advantage in WER reduction at 15 features (§V-G).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CUAVE recordings of voiced digits | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Manual word labels; groups of HMM states as classes for the mutual-information estimates | Word or unit labels | – | standard |
| M03 Training and adaptation | One stream weight pair per SNR, the best on the test results (§IV-B) | Weights tuned per condition or estimated automatically | – | standard |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | MFCC audio with babble noise; 64 odd-column low-frequency DCT coefficients of a 128x128 mouth image, 60 frames/s after deinterlacing | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Greedy mutual-information selection of DCT coefficients with a redundancy penalty (MIFS, CMI); multi-stream HMMs | Unsupervised truncation or projection (highest-energy DCT, principal components); LDA projection in 20 of 47 (23) | – | standard |
| M07 Lexicon and LM | 10 digits, any sequence | Closed vocabulary | – | standard |
| M08 Output | Digit strings | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | CUAVE static part, 36 speakers x 50 digits | Small digit corpora | – | standard |
| M12 Evaluation | Word recognition rate, leave one speaker out over 36 speakers, mostly in figures; no spread | Same protocol family | – | standard |
| M13 Device and cost | Cost not reported | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "Outperforming even the LDA" and "significant performance gains compared to the state of the art" (§VI): the LDA's training classes are not stated (§IV-C), the field's front end stacks frames and adds MLLT [[5]](#ref-5), and in visual-only tests maximum MI beats this LDA only above 20 features (§V-B). No significance test accompanies "significant".
- Weights are the best ones for each test condition (§IV-B), which the authors call impractical, and the best dimensionality (8 at 10 dB, §V-F) is read off test results, which the authors say should come from a held-out set (§V-F). The 92.0% and the 45.6% relative error reduction at 10 dB (§V-F) are upper bounds.
- The authors note "a lot of variability in the results" (§V-E); the differences carry no spread over the 36 folds (§§V-B to V-G).

## What the field needs next

- M06: redundancy-penalised selection placed before the inter-frame LDA/MLLT cascade and compared with energy selection under it, the test Scanlon et al. ran for relevance-only selection [[4]](#ref-4).
- M12: per-fold spread over the 36 folds at 15 features, with dimensionality and weights chosen on training speakers.
- M05: the selected DCT coefficients against AAM appearance features on the same CUAVE protocol [[3]](#ref-3).

## Questions for the authors

- Which class labels train the LDA baseline, and is it applied before or after the temporal derivatives?
- Are the mutual-information histograms and selected subsets recomputed in each leave-one-speaker-out fold, or estimated once on all 36 speakers?
- How does the CMI criterion here differ from Eq. 4 of the 2007 paper [[2]](#ref-2)?
- What is the fold-level spread of the 0.7-point difference at 20 dB?

## Appendix: literature search

- M06, avsr-visual-feature-selection-and-reduction. Inclusion rule: lip-reading or audio-visual speech recognizers whose visual features are computed from mouth-region pixels, each labelled for how the visual feature vector is reduced: supervised projection (LDA, HiLDA, LDA plus MLLT), unsupervised truncation or projection, class mutual-information ranking without a redundancy term, or mutual-information selection with a redundancy penalty; lip-contour or geometric-only features, perception, synthesis, tracking, corpus, speaker-identification studies and overviews excluded; versions merged by title; decoders the target cites added; target excluded. Dated against 2009-06: prior before 2008-12, [concurrent] 2008-12 to 2009-12. Counts: keyword population 1,081 unique studies of all years (keyword matches), 7,345 with the processing slot filled (slot-filled). Every candidate given an include or exclude decision; those first public after 2009-12 excluded as [later]. Prior population 49: 44 in the collection plus 5 decoders the target cites (Potamianos et al. 1998, Reilly and Scanlon 2001, Patterson et al. 2002, Arsic and Thiran 2006, and Drugman et al. 2007 [[2]](#ref-2), read in full); 47 classified, 2 unclassified (Patterson et al. 2002, a 2000 lip-location study). Visual reduction among the 47 classified (confirmed, per-study labels): supervised projection 20, unsupervised truncation or projection 23, mutual-information ranking without redundancy 3 (Reilly and Scanlon 2001, Scanlon et al. 2004 [[4]](#ref-4), Arsic and Thiran 2006), mutual information with a redundancy penalty 1 [[2]](#ref-2). [Concurrent] included 6: unsupervised 5, unclassified 1. Keyword check over all main texts for mutual information within 120 characters of visual, DCT, lip or mouth: 99 files; earlier matches are one mutual-information ranking of DCT coefficients (Scanlon et al. 2004), papers citing it (Potamianos and Scanlon 2005; Chaloupka 2008, which selects by energy) and audio-visual correlation or speaker-identification uses; 0 earlier recognizers in the collection with a redundancy penalty. Read in full: [[2]](#ref-2); read at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [information-theoretic-feature-extraction-for-audio-visual-speech-recognition.bib](information-theoretic-feature-extraction-for-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Gurban, M., Thiran, J. “Information Theoretic Feature Extraction for Audio-Visual Speech Recognition.” *IEEE Transactions on Signal Processing*, 2009, 57(12), 4765–4776. doi:[10.1109/TSP.2009.2026513](https://doi.org/10.1109/TSP.2009.2026513). Target. [wiki: doi-10.1109-tsp.2009.2026513](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tsp.2009.2026513/article.md)
2. <a id="ref-2"></a>Drugman, T., Gurban, M., Thiran, J. “Relevant Feature Selection for Audio-Visual Speech Recognition.” *IEEE 9th Workshop on Multimedia Signal Processing (MMSP 2007)*, 2007, 179–182. doi:[10.1109/MMSP.2007.4412847](https://doi.org/10.1109/MMSP.2007.4412847). Prior; same-group mutual-information selection with a redundancy term on CUAVE visual features, cited by the target as [16].
3. <a id="ref-3"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423–435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Concurrent; CUAVE digits with babble noise, AAM and PCA visual features. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
4. <a id="ref-4"></a>Scanlon, P., Potamianos, G., Libal, V., Chu, S. M. “Mutual information based visual feature selection for lipreading.” *Interspeech 2004 (ICSLP)*, 2004, 2037–2040. doi:[10.21437/Interspeech.2004-423](https://doi.org/10.21437/Interspeech.2004-423). Prior; mutual-information ranking of DCT coefficients followed by LDA/MLLT, cited by the target as [12]. [wiki: isca-scanlon04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon04_interspeech/article.md)
5. <a id="ref-5"></a>Marcheret, E., Chu, S. M., Goel, V., Potamianos, G. “Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition.” *Interspeech 2004 (ICSLP)*, 2004, 2297–2300. doi:[10.21437/Interspeech.2004-680](https://doi.org/10.21437/Interspeech.2004-680). Prior; DCT with intra- and inter-frame LDA/MLLT visual front end. [wiki: isca-marcheret04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret04_interspeech/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293–1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; DCT, intra-frame LDA and MLLT visual front end. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
