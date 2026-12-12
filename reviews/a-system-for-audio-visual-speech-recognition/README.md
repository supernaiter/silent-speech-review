# A System for Audio-Visual Speech Recognition

I. Shdaifat, R.-R. Grigat. Proc. Interspeech 2005 (Lisbon), 2005. [doi:10.21437/Interspeech.2005-367](https://doi.org/10.21437/Interspeech.2005-367)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced isolated German city names, 10 native speakers | Read speech |  | ● Standard (Office recordings.) |
| M02 Teacher signal | Word labels converted to phoneme strings (HADIFIX, BOMP) | Transcribed labels |  | ● Standard |
| M03 Train / calibrate | Speaker-dependent HTK training, 2500 words per speaker | Training on the test speakers |  | ● Standard (No speaker-independent test.) |
| M04 Use-time act | Offline isolated-word recognition | Offline recognition |  | ● Standard |
| M05 Sensing | Frontal DV video 720 x 576 at 25 frames/s; microphone at 48 kHz | Frontal camera and microphone |  | ● Standard (Constant illumination.) |
| M06 Decoding | Intensity integrated along curves swept between the mouth corners, 24 DCT coefficients; concatenation or two-stream HMM | Mouth-box pixel transforms (DCT); matched shape-against-appearance comparisons among 45 earlier decoders, combined arm ahead in all | 5 of 45 | ● Standard (Contour-guided profiles existed earlier; no DCT or shape-plus-profile arm.) |
| M07 Runtime aids | Closed 100-word vocabulary | Closed vocabulary |  | ● Standard |
| M08 Output | One of 100 words | Word labels |  | ● Standard |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word list | Prompted text |  | ● Standard |
| M12 Evaluation | Speaker-dependent split, 500 test words per speaker; audio-visual results only in figures without values | One error rate per system on a fixed split |  | ✕ Not reported (Size of the audio-visual gain not stated.) |
| M13 Hardware & limits | Offline lab recordings; no run time or cost reported | Not reported |  | ● Standard (No run time reported.) |

</details>

## Verdict

At publication the paper's headline, 41% visual-only word accuracy on 100 German city names in its own speaker-dependent ten-speaker corpus (Sec. 3.2.2), had no earlier result on the same data, and no later study reports results on that corpus (Appendix), so it neither set nor trailed a mark [[1]](#ref-1); the closest earlier multi-talker isolated-item result, 41.9-44.6% on 26 letters from ten talkers [[2]](#ref-2), is not like-for-like (26 against 100 classes). The one changed component, intensity integrated along curves swept between the mouth corners and reduced by DCT, is standard: 4 of 45 earlier lip-reading decoders already extracted appearance at positions set by a lip-contour model, among them grey-level profiles normal to the contour [[3]](#ref-3) and colour profiles along lines of a Bézier-edged lip model [[4]](#ref-4) (Appendix). In its own comparison the intensity profile sits above the Bézier shape parameters but the gradient profile below them (Fig. 7), a split like the one result in the earlier five matched comparisons that ran appearance alone against shape alone [[3]](#ref-3) (Appendix). Its claim that the hybrid "improves the recognition" (Sec. 1) has neither a mouth-box DCT arm nor a shape-plus-profile arm behind it. The abstract's "drastic" audio-visual gain is not quantified: Figs. 6-8 print no values, and the preference for concatenation over a two-stream HMM comes with no stream weights (Sec. 3.2.3).

## Against the field, component by component

### M06 Processing: contour-guided appearance features against shape parameters

**Usual approach:** The default front end was a transform of mouth-box pixels, DCT in the large-vocabulary work the paper itself cites (Sec. 1) and in [[5]](#ref-5). On shape against appearance, 5 of 45 earlier decoders ran a matched comparison, and the arm adding grey-level or colour information to shape won in all five [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7) (Appendix); only [[3]](#ref-3) also ran appearance alone, where intensity won with a double-contour model (89.58 against 81.25%) and lost with a single one (82.29 against 83.33%), and [[6]](#ref-6) reused its features. The paper departs in where the samples sit: curve end points are fixed at the mouth corners while the middle control point sweeps from -0.7w to +0.7w (Sec. 2.2; Fig. 4), so no inner contour has to be fitted.

**State of the art:** No later study reports on the paper's corpus (Appendix); the latest matched comparison read, on 100 Arabic words from 36 speakers (LRW-AR, 2024), keeps the ranking: landmarks alone 65.45%, video alone 83.45%, fused 85.85% [[8]](#ref-8) [later]; on GRID in 2009, shape 0.42, appearance 0.62, combined 0.65 word accuracy [[9]](#ref-9) [later].

Vogt reached 80% visual-only with contour plus profile against 52.5% with contour alone (one talker, 40 words) [[4]](#ref-4). Whether contour-guided appearance beats the mouth box was unsettled: in the 2000 workshop the paper cites, DCT gave 58.14% against 64.00% WER for AAM features in visual-only rescoring on one subset, where a noise feature gave 61.37% [[10]](#ref-10), while in 2009 AAM appearance gave 0.62 against 0.40 for 2D DCT [[9]](#ref-9) [later]. The Bézier lip model appeared in the group's 2003 paper, which announced the hybrid with no recognition result [[11]](#ref-11) and which the 2005 text cites for face extraction only (Sec. 2). The authors' own explanation of the weak shape score, missing teeth and tongue information (Sec. 3.2.2), matches Luettin et al.'s.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced isolated German city names, 10 native speakers | Read speech | – | standard |
| M02 Training-only supervision | Word labels converted to phoneme strings (HADIFIX, BOMP) | Transcribed labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HTK training, 2500 words per speaker | Training on the test speakers | – | standard |
| M04 Use-time action | Offline isolated-word recognition | Offline recognition | – | standard |
| M05 Sensors | Frontal DV video 720 x 576 at 25 frames/s; microphone at 48 kHz | Frontal camera and microphone | – | standard |
| M06 Processing and decoding | Intensity integrated along curves swept between the mouth corners, 24 DCT coefficients; concatenation or two-stream HMM | Mouth-box pixel transforms (DCT); matched shape-against-appearance comparisons among 45 earlier decoders, combined arm ahead in all (5) | – | standard |
| M07 Lexicon and LM | Closed 100-word vocabulary | Closed vocabulary | – | standard |
| M08 Output | One of 100 words | Word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word list | Prompted text | – | standard |
| M12 Evaluation | Speaker-dependent split, 500 test words per speaker; audio-visual results only in figures without values | One error rate per system on a fixed split | – | not reported |
| M13 Device and cost | Offline lab recordings; no run time or cost reported | Not reported | – | standard |

## Where the claims outrun the evidence

- **"Novel" and "new approach" (Sec. 2.1, 2.2).** Contour-guided profiles predate the paper by nine years and a Bézier-edged model with profiles by eight, and the paper cites neither (Appendix) [[3]](#ref-3), [[4]](#ref-4)<!--calc-->.
- **"Improves the recognition" (Sec. 1).** The visual arms are intensity, gradient, their combination and Bézier parameters (Sec. 3.2.2); none is the mouth-region DCT, and none joins shape with the profile, the arm that won in all five earlier matched comparisons (Appendix).
- **"Drastically" (Abstract), "most distinct in low SNR" (Sec. 4).** Apart from the best visual-only figure (41%, Sec. 3.2.2), all results exist only as Figs. 6-8, whose axes, bar labels and SNR ticks carry no digits in the archived paper.
- **Concatenation beats the two-stream HMM (Sec. 3.2.3).** Earlier work found two-stream decision fusion in general superior to feature fusion [[5]](#ref-5); with no stream weights given (Sec. 3.2.3), the contrary result fits untuned weights as well as any property of the streams.

## What the field needs next

- **M06:** on one split, the corner-swept profile against mouth-box DCT, against contour-normal profiles, and joined with shape parameters.
- **M06 fusion:** two-stream HMMs with weights tuned on held-out data per SNR before ranking fusion schemes.
- **M12:** accuracies tabulated per SNR with the spread over the ten speakers.
- **M03:** leave-one-speaker-out testing; each word was said 30 times and 500 of 3000 tokens per speaker were held out (Sec. 3.1, 3.2), with repetitions and sessions unstated.

## Questions for the authors

- What SNR values and accuracies lie behind Figs. 6-8?
- Which stream weights did the two-stream HMM use?
- Were the HMMs word or phoneme models, with how many states and mixtures?

## Appendix: literature search

**M06, aam-shape-versus-appearance-features.** Inclusion rule for this review: lip-reading decoders of one filtered population (the study record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; the same group's 2001 viseme recognizer added; versions and repeated reports of one experiment merged; non-decoders removed by a checked list and a recognizer-term filter; target excluded), dated against 2005-09: prior before 2005-03, [concurrent] 2005-03 to 2006-03, [later] after. Each prior decoder is labelled (a) matched shape-only against appearance-bearing comparison under one recognizer and dataset, and (b) appearance sampled at positions set by a fitted lip contour (profiles along or across the contour, or shape-normalised texture); fixed mouth boxes do not count for (b).

- Counts: 7,345 unique studies slot-filled for this component; 193 studies of the topic table's earlier population name an AAM, ASM, lip-contour or shape-only term (keyword matches, unique studies, all years). This review's population: 45 prior decoders (46 records; a 2003 thesis merged with the 2001 report of the same experiment), 8 [concurrent], 816 [later], 1 date unresolved.
- Design labels (confirmed, unique studies): (a) 5 of 45 prior, each comparing shape alone with shape plus grey-level or colour information (the AAM counted as combined); the combined arm ahead in 5 of 5; appearance alone against shape alone in 1 of 5 (Luettin 1996: intensity ahead with the double-contour model, behind with the single one); Movellan 1999 reuses Luettin's features. (b) 4 of 45 prior with their own extraction (Luettin 1996, Vogt 1997, Matthews 1998, the 2000 Johns Hopkins workshop), plus Movellan 1999 reusing Luettin's profiles. [Concurrent]: 0 matched comparisons. Every prior decoder whose main text names a lip-geometry, contour-model or shape-against-appearance term was read at the matching passage and labelled.
- Corpus search over the whole collection, all periods: the corpus name occurs in the target only; later citations of the authors concern lip modelling, not results on the corpus.
- Cited decoders: known-item recall 1.0 (3 of 3 in the collection found); Chan 2001, Chan et al. 1998 and Meier et al. 1999 have no source text and are labelled from the target's description.
- Read at the deciding passages: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[11]](#ref-11), [[10]](#ref-10) (prior); [[9]](#ref-9), [[8]](#ref-8) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shdaifat, I., Grigat, R. “A System for Audio-Visual Speech Recognition.” *Proc. Interspeech 2005*, 2005, 1197-1200. doi:[10.21437/Interspeech.2005-367](https://doi.org/10.21437/Interspeech.2005-367). Target. [wiki: isca-shdaifat05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shdaifat05_interspeech/article.md)
2. <a id="ref-2"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Proc. Auditory-Visual Speech Processing (AVSP 1998), Terrigal*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; ASM against AAM on AVLetters; conference version of the target's reference [3]. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
3. <a id="ref-3"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading Using Shape and Intensity Information.” *Proc. ICSLP 1996*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; grey-level profiles normal to the lip contour, matched shape against intensity on Tulips1. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
4. <a id="ref-4"></a>Vogt, M. “Interpreted Multi-State Lip Models for Audio-Visual Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/vogt97_avsp.html> Prior; Bezier-edged lip model with colour and intensity profiles along model-defined lines. [wiki: isca-vogt97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vogt97_avsp/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; two-stream decision fusion against feature fusion. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
6. <a id="ref-6"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 1999), Santa Cruz*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Prior; shape against shape plus contour-normal grey levels on Tulips1. [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md) [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md)
7. <a id="ref-7"></a>Wojdel, J. C., Rothkrantz, L. J. M. “Using Aerial and Geometric Features in Automatic Lip-reading.” *Proc. Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581). Prior; geometric-only against geometric plus intensity-derived features. [wiki: isca-wojdel01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wojdel01_eurospeech/article.md)
8. <a id="ref-8"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading.” *arXiv preprint*, 2024. arXiv:[2402.11520](https://arxiv.org/abs/2402.11520). Later; landmarks, video and fused features on LRW-AR. [later] [wiki: arxiv-2402.11520](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.11520/article.md)
9. <a id="ref-9"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *Proc. Auditory-Visual Speech Processing (AVSP 2009), Norwich*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Later; matched AAM shape, appearance and combined features on GRID. [later] [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
10. <a id="ref-10"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Workshop 2000 Final Report).” *Center for Language and Speech Processing, Johns Hopkins University; IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; final report of the workshop summarised in the target's reference [4]; DCT against AAM visual-only rescoring. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
11. <a id="ref-11"></a>Shdaifat, I., Grigat, R., Langmann, D. “A System for Automatic Lip Reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2003), St. Jorioz*, 2003, 121-126. <https://www.isca-archive.org/avsp_2003/shdaifat03_avsp.html> Prior, same group; five-Bezier-curve lip model, no recognition result; the target's reference [12]. [wiki: isca-shdaifat03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shdaifat03_avsp/article.md)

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
- [`components/M06/aam-shape-versus-appearance-features.csv`](../../components/M06/aam-shape-versus-appearance-features.csv): M06 topic "aam-shape-versus-appearance-features", every candidate paper with its decision (7345 slot-filled, 193 pattern match, usual design in 2, 5 read in full)


## More reviews in Lip & face video

- [A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition](../a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition/) (2005). No shared benchmark: tested only on the authors' ten-speaker digit set. Per-frame choice among audio, video and joint streams echoes earlier multi-stream rules; compared only with fixed weights.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Exploiting lower face symmetry in appearance-based automatic speechreading](../exploiting-lower-face-symmetry-in-appearance-based-automatic-speechreading/) (2005). Level with the best on the 623-utterance IBM studio digit split (28.2% vs 28.56% WER); the symmetry idea predates it, and the gain is clear only up to 50 coefficients.
- [Problems associated with current area-based visual speech feature extraction techniques](../problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/) (2005). No earlier result on its CUAVE split; 42.74% error on seen speakers trails later unseen-speaker work (17%). Mean removal and the front-end diagnosis came earlier; 'speaker independent' is a mislabel.
- [Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise](../analysis-of-correlation-between-audio-and-visual-speech-features-for-clean-audio-feature-prediction/) (2006). No matched benchmark then or now; predicts formants from face video at about 12.3% error on one speaker with an existing mixture regression, and its broad-over-fine finding repeats Berthommier (2003).
- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
