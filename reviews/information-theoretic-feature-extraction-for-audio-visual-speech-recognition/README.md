# Information Theoretic Feature Extraction for Audio-Visual Speech Recognition

Mihai Gurban, Jean-Philippe Thiran. IEEE Transactions on Signal Processing 57(12), 2009. [doi:10.1109/TSP.2009.2026513](https://doi.org/10.1109/TSP.2009.2026513)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | CUAVE recordings of voiced digits | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Manual word labels; groups of HMM states as classes for the mutual-information estimates | Word or unit labels |  | ● Standard (–) |
| M03 Train / calibrate | One stream weight pair per SNR, the best on the test results (§IV-B) | Weights tuned per condition or estimated automatically |  | ● Standard (The authors state this choice is not practical and outside their focus (Sec. IV-B).) |
| M04 Use-time act | Voiced speech, audio and video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | MFCC audio with babble noise; 64 odd-column low-frequency DCT coefficients of a 128x128 mouth image, 60 frames/s after deinterlacing | Microphone plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | Greedy mutual-information selection of DCT coefficients with a redundancy term (MIFS, CMI); multi-stream HMMs | Unsupervised truncation or projection (highest-energy DCT, principal components); LDA projection in 20 of 47 | 23 of 47 | ● Standard (Two earlier designs account for redundancy: joint mutual information under LDA/MLLT, and the authors' own 2007 conference paper (Appendix).) |
| M07 Runtime aids | 10 digits, any sequence | Closed vocabulary |  | ● Standard (–) |
| M08 Output | Connected digit strings | Word sequence |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | CUAVE static part, 36 speakers x 50 digits | Small digit corpora |  | ● Standard (–) |
| M12 Evaluation | Word recognition rate, leave one speaker out over 36 speakers, mostly in figures; no spread | Same protocol family |  | ● Standard (Dimensionality and weights are read off test results (§§IV-B, V-F).) |
| M13 Hardware & limits | Cost not reported | Not reported in this era |  | ✕ Not reported (–) |

</details>

## Verdict

The headline, 92.0% audio-visual word accuracy on CUAVE connected digits at 10 dB babble noise against 85.3% audio-only, with stream weights picked on the test results<!--calc--> [[1]](#ref-1), has no matched earlier or concurrent result: the closest earlier CUAVE system, the authors' own 2007 conference paper, used white noise at -10 dB and six-speaker test sets [[2]](#ref-2), and the [concurrent] babble-noise CUAVE study of Papandreou et al. classifies isolated digits with weights tuned on held-out speakers [[3]](#ref-3). The changed component, mutual-information selection of DCT coefficients with a redundancy term (M06), is standard: of 47 classified earlier recognizers with pixel-based visual features, 2 already account for redundancy, an IBM system with joint mutual information [[4]](#ref-4) and the 2007 paper with the same conditional-mutual-information criterion on the same corpus [[2]](#ref-2) (Appendix). The 2007 paper is the work this article says it "continues and expands" (§I), yet the novelty sentences of §I and §IV-D omit both it and the joint-MI schemes of their reference 12; what is new here is the evaluation over babble noise from clean to -10 dB and 4 to 192 features. That LDA is a single projection of 192 DCT coefficients with deltas (§IV-C), not the field's intra-frame and inter-frame LDA/MLLT cascade [[4]](#ref-4), [[5]](#ref-5). The gain of the redundancy term over maximum MI is as small as 0.7 points at 20 dB (§V-F), the MIFS-CMI ranking changes with SNR (§V-G), and these differences carry no fold-level spread (§§V-B to V-G).

## Against the field, component by component

### M06 Processing: visual feature selection by mutual information with a redundancy term

**Usual approach:** Of the 47 classified earlier lip-reading and audio-visual recognizers with pixel-based visual features (Appendix), 23 truncate or project without labels and 20 apply a supervised LDA projection, in the IBM line intra-frame and inter-frame LDA/MLLT over 11 or 15 stacked frames [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4). Two rank coefficients by mutual information alone. Scanlon et al. add greedy joint-mutual-information schemes because "there may be some redundancy in the features selected using the MI criterion", and pass the selection through the LDA/MLLT cascade [[4]](#ref-4). The paper replaces the projection with greedy selection that subtracts pairwise redundancy (MIFS) or maximises a pairwise conditional mutual information (CMI), with no projection afterwards (§§IV-C, IV-D).

**State of the art:** The same CMI criterion was the first proposed method of the 2007 paper, with MIFS as a weaker comparison, on CUAVE DCT and PCA features [[2]](#ref-2). Under the LDA/MLLT cascade, joint-mutual-information selection "did not significantly change results" against relevance-only selection [[4]](#ref-4). On CUAVE isolated-digit classification with babble noise the [concurrent] Papandreou et al. reach 83% visual-only word accuracy with six shape and six texture AAM coefficients against 71% for PCA [[3]](#ref-3).

Verdict: standard. The design is rare (2 of 47 earlier, Appendix), and both instances were read; one is the authors' own conference paper on the same corpus [[2]](#ref-2). At 10 dB both MI methods beat this LDA at every dimensionality (§V-F), and with clean audio the relative error reduction from LDA to MIFS is 16.6% (§V-E). Over maximum MI the redundancy term adds 0.7 points (8% relative) at 20 dB (§V-F) and an average 5.5% (MIFS) or 4.6% (CMI) advantage in WER reduction at 15 features (§V-G).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CUAVE recordings of voiced digits | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Manual word labels; groups of HMM states as classes for the mutual-information estimates | Word or unit labels | – | standard |
| M03 Training and adaptation | One stream weight pair per SNR, the best on the test results (§IV-B) | Weights tuned per condition or estimated automatically | – | standard |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | MFCC audio with babble noise; 64 odd-column low-frequency DCT coefficients of a 128x128 mouth image, 60 frames/s after deinterlacing | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Greedy mutual-information selection of DCT coefficients with a redundancy term (MIFS, CMI); multi-stream HMMs | Unsupervised truncation or projection (highest-energy DCT, principal components); LDA projection in 20 of 47 (23) | – | standard |
| M07 Lexicon and LM | 10 digits, any sequence | Closed vocabulary | – | standard |
| M08 Output | Connected digit strings | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | CUAVE static part, 36 speakers x 50 digits | Small digit corpora | – | standard |
| M12 Evaluation | Word recognition rate, leave one speaker out over 36 speakers, mostly in figures; no spread | Same protocol family | – | standard |
| M13 Device and cost | Cost not reported | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "Outperforming even the LDA" and "significant performance gains compared to the state of the art" (§VI): the LDA's training classes are not stated (§IV-C), the field's front end stacks frames and adds MLLT [[5]](#ref-5), and in visual-only tests maximum MI beats this LDA only above 20 features (§V-B). No significance test accompanies "significant".
- The 2007 paper concluded that "computing relevant redundancy, as opposed to just redundancy, leads to better features", with MIFS among the weaker methods [[2]](#ref-2); here CMI is "a little worse" than MIFS in visual-only tests (§V-D) and MIFS is best in noise (§V-G). The reversal on the same corpus is not discussed.
- Weights are the best ones for each test condition (§IV-B), which the authors call impractical, and the best dimensionality (8 at 10 dB, §V-F) is read off test results, which the authors say should come from a held-out set (§V-F). The 92.0% and the 45.6% relative error reduction at 10 dB (§V-F) are upper bounds.

## What the field needs next

- M06: MIFS and CMI selection on CUAVE under the inter-frame LDA/MLLT cascade with held-out weights, where joint-MI selection already showed no significant change on another corpus [[4]](#ref-4).
- M12: per-fold spread over the 36 folds at 15 features, with dimensionality and weights chosen on training speakers.

## Questions for the authors

- Which class labels train the LDA baseline, and is it applied before or after the temporal derivatives?
- Are the mutual-information histograms and selected subsets recomputed in each leave-one-speaker-out fold?
- What changed between 2007 and this article to reverse the ranking of MIFS and CMI [[2]](#ref-2)?

## Appendix: literature search

- M06, avsr-visual-feature-selection-and-reduction. Inclusion rule: lip-reading or audio-visual speech recognizers whose visual features are computed from mouth-region pixels, each labelled for how the visual feature vector is reduced: supervised projection (LDA, HiLDA, LDA plus MLLT), unsupervised truncation or projection, class mutual-information ranking without a redundancy term, or mutual-information selection with a redundancy term (penalty, conditional or joint mutual information); lip-contour or geometric-only features, perception, synthesis, tracking, corpus, speaker-identification studies and overviews excluded; versions merged by title; decoders the target cites added; target excluded. Dated against 2009-06: prior before 2008-12, [concurrent] 2008-12 to 2009-12. Counts: keyword population 1,081 unique studies of all years (keyword matches), 7,345 with the processing slot filled (slot-filled). Every candidate given an include or exclude decision; those first public after 2009-12 excluded as [later]. Prior population 49: 44 in the collection plus 5 decoders the target cites (Potamianos et al. 1998, Reilly and Scanlon 2001, Patterson et al. 2002, Arsic and Thiran 2006, and Drugman et al. 2007 [[2]](#ref-2), read in full); 47 classified, 2 unclassified (Patterson et al. 2002, a 2000 lip-location study). Visual reduction among the 47 classified (confirmed, per-study labels): supervised projection 20, unsupervised truncation or projection 23, mutual-information ranking without redundancy 2 (Reilly and Scanlon 2001, Arsic and Thiran 2006, both labelled from the target's description), mutual information with a redundancy term 2 (Scanlon et al. 2004 [[4]](#ref-4), joint mutual information; Drugman et al. 2007 [[2]](#ref-2)). [Concurrent] included 6: unsupervised 5, unclassified 1. Keyword check over all main texts for mutual information within 120 characters of visual, DCT, lip or mouth: 99 files; earlier matches are one joint-mutual-information selection of DCT coefficients (Scanlon et al. 2004), papers citing it (Potamianos and Scanlon 2005; Chaloupka 2008, which selects by energy) and audio-visual correlation or speaker-identification uses; no other earlier recognizer in the collection with a redundancy term. Read in full: [[2]](#ref-2), [[4]](#ref-4); read at the matching passage: [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gurban, M., Thiran, J. “Information Theoretic Feature Extraction for Audio-Visual Speech Recognition.” *IEEE Transactions on Signal Processing*, 2009, 57(12), 4765–4776. doi:[10.1109/TSP.2009.2026513](https://doi.org/10.1109/TSP.2009.2026513). Target. [wiki: doi-10.1109-tsp.2009.2026513](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tsp.2009.2026513/article.md)
2. <a id="ref-2"></a>Drugman, T., Gurban, M., Thiran, J. “Relevant Feature Selection for Audio-Visual Speech Recognition.” *IEEE 9th Workshop on Multimedia Signal Processing (MMSP 2007)*, 2007, 179–182. doi:[10.1109/MMSP.2007.4412847](https://doi.org/10.1109/MMSP.2007.4412847). Prior; same-group mutual-information selection with a redundancy term on CUAVE visual features, cited by the target as [16].
3. <a id="ref-3"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423–435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Concurrent; CUAVE digits with babble noise, AAM and PCA visual features. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
4. <a id="ref-4"></a>Scanlon, P., Potamianos, G., Libal, V., Chu, S. M. “Mutual information based visual feature selection for lipreading.” *Interspeech 2004 (ICSLP)*, 2004, 2037–2040. doi:[10.21437/Interspeech.2004-423](https://doi.org/10.21437/Interspeech.2004-423). Prior; mutual-information ranking of DCT coefficients followed by LDA/MLLT, cited by the target as [12]. [wiki: isca-scanlon04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon04_interspeech/article.md)
5. <a id="ref-5"></a>Marcheret, E., Chu, S. M., Goel, V., Potamianos, G. “Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition.” *Interspeech 2004 (ICSLP)*, 2004, 2297–2300. doi:[10.21437/Interspeech.2004-680](https://doi.org/10.21437/Interspeech.2004-680). Prior; DCT with intra- and inter-frame LDA/MLLT visual front end. [wiki: isca-marcheret04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret04_interspeech/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293–1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; DCT, intra-frame LDA and MLLT visual front end. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)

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
- [`components/M06/avsr-visual-feature-selection-and-reduction.csv`](../../components/M06/avsr-visual-feature-selection-and-reduction.csv): M06 topic "avsr-visual-feature-selection-and-reduction", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.
- [Comparison of human and machine-based lip-reading](../comparison-of-human-and-machine-based-lip-reading/) (2009). Machine beat untrained viewers on six silent letters only with shape-only displays (74% vs 43%), on talkers it had trained on; with real video the gap was 3.6 points and not significant.
- [Multistream Articulatory Feature-Based Models for Visual Speech Recognition](../multistream-articulatory-feature-based-models-for-visual-speech-recognition/) (2009). Beats the authors’ own 2005 results on the same data (rank 125.6 vs 149.4; 79% vs 65.8%), via a teeth feature and retrained classifiers; one or two speakers, no tests.
- [Voice activity detection based on fusion of audio and visual information](../voice-activity-detection-based-on-fusion-of-audio-and-visual-information/) (2009). No shared measure: 4.7% clean and 8.0% at 0 dB detection error on its own corpus, but weights were tuned on test results and the fusion ranking shifts with noise and confounds features.
- [A robust audio-visual speech recognition using audio-visual voice activity detection](../a-robust-audio-visual-speech-recognition-using-audio-visual-voice-activity-detection/) (2010). No shared measure: an audio-visual speech detector before audio-visual digit recognition adds 3.3 and 1.4 points at 5 dB, but the pairing existed in 2009 and the gains carry no spread or test.
- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
