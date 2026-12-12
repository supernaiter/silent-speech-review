# Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition

Prashant Borde, Amarsinh Varpe, Ramesh Manza, Pravin Yannawar. arXiv preprint, 2014; International Journal of Speech Technology 18(2):167-175, 2015. [arXiv:1407.1165](https://arxiv.org/abs/1407.1165) · [doi:10.1007/s10772-014-9257-1](https://doi.org/10.1007/s10772-014-9257-1)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Own corpus: 12 Marathi city names, 10 speakers, 10 repetitions each | Own laboratory corpus with a closed small vocabulary |  | ● Standard (–) |
| M02 Teacher signal | Word labels only | Word labels only |  | ● Standard (–) |
| M03 Train / calibrate | PCA fitted on 72 training utterances; training vectors stored as templates | Models fitted on a training portion of the same corpus |  | ● Standard (–) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Frontal camera at 720x576, one of three recorded views | Frontal mouth-region video |  | ● Standard (–) |
| M06 Decoding | Zernike moments (to 9th order) of a binary lip mask per frame, 52 frames stacked, PCA, Euclidean nearest match | Pixel-transform, shape-model or contour features without image moments, mostly with HMMs | 102 of 104 | ● Standard (Moment lip descriptors in Czap 2000 and Potamianos et al. 1997; Zernike moments of mouth images in Yau et al. 2006 and Shaikh et al. 2012.) |
| M07 Runtime aids | Closed 12-word set, no language model | No language model in isolated-word studies |  | ● Standard (–) |
| M08 Output | One of 12 city names | One word from a closed set |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Prompted word labels | Prompted word labels |  | ● Standard (–) |
| M12 Evaluation | One visual feature, 72 training and 36 test utterances, speaker assignment not stated | One feature set reported; feature claims tested in one recogniser on one split (at least 4) | 4 of 104 | ▼ Behind (No second feature on the same split; 72 training and 36 test utterances imply 108 of 1,200 used; Table 3.a leaves six test utterances unassigned.) |
| M13 Hardware & limits | Not stated | Not stated in offline studies |  | – Not applicable (–) |

</details>

## Verdict

On its own corpus of 12 Marathi city names the paper reports 63.88% visual-only word accuracy, 23 of 36 test utterances [[1]](#ref-1), a frontal-view task no other study reports (Appendix); an earlier small-vocabulary result, 90.6% on four Tulips1 digits (chance 25% against 8.3% here) with each of 12 speakers held out in turn [[2]](#ref-2), and a later Indian-language result, 91.90% on five Kannada words [[3]](#ref-3), use other vocabularies and splits<!--calc-->. Its changed component, Zernike moments of a binary lip mask (M06), is standard: 2 of the 104 earlier lip-reading recognisers with source text already used moments of the lip region [[4]](#ref-4), [[5]](#ref-5), and Zernike moments of mouth images had been used since 2006 [[6]](#ref-6), [[7]](#ref-7), so the "new technique" of Sec. 5 is not new (Appendix). Its evaluation (M12) is behind: the conclusion that Zernike features are "more reliable and accurate" (Sec. 5) rests on no second feature, while at least 5 earlier recognisers compared features inside one recogniser on one split (Appendix), one of them setting Zernike against geometric and Hu moments [[6]](#ref-6). The 63.88% does not follow from the stated nearest-match classifier, since Table 3.a leaves six test utterances unassigned, and the title's audio-visual recognition is never run (Secs. 4-5).

## Against the field, component by component

### M06 Processing: Zernike moments of a binary lip mask, whole-word matching

**Usual approach:** Before 2014, lip-reading recognisers fed pixel-transform, shape-model or contour features to an HMM or similar recogniser; 102 of the 104 earlier recognisers with source text use no image-moment descriptor (Appendix), e.g. [[2]](#ref-2), [[8]](#ref-8). The paper takes moments to the 9th order of a thresholded lip mask (Secs. 3.1-3.2) and matches one 468-value vector per word with no temporal model (Secs. 3.3, 4.1).

**State of the art:** No later result on this task exists (Appendix); a 2023 VGG16 network reaches 91.90% on five Kannada words [[3]](#ref-3), another corpus and vocabulary, so that gap measures no component.

Moment descriptors of the lip region predate the paper: Czap used geometric moments as lip-shape descriptors [[4]](#ref-4); Potamianos et al. put central moments of the lip-contour interior into their geometric front end [[5]](#ref-5); Yau et al. compared Zernike, geometric and Hu moments of mouth motion-history images [[6]](#ref-6), and Shaikh et al. classified visemes from Zernike moments [[7]](#ref-7). The paper cites none of them (Appendix; Sec. 1); what is new is Zernike moments of a per-frame binary mask. The mask drops the teeth and tongue that Czap restored with an intensity factor [[4]](#ref-4), and the frame-by-frame match of a fixed 52-frame clip (Secs. 2, 3.3) compares words at different onsets and speeds, which HMM recognisers such as [[2]](#ref-2) absorb. Verdict: standard; a variant of an existing family, shown once against no alternative.

### M12 Evaluation: one feature, 36 test utterances

**Usual approach:** Most earlier recognisers report one feature set, as this paper does; the studies that claim a feature advantage tested it inside one recogniser on one split, at least 4 of the 104 (Appendix): shape against intensity [[2]](#ref-2), geometric against wavelet [[5]](#ref-5), DCT against AAM [[8]](#ref-8), PCA, DCT and optical flow [[9]](#ref-9).

**State of the art:** No later study (to 2026) reports a result on this task (Appendix).

Without a second feature on the same 36 test utterances, "more reliable and accurate" (Sec. 5) has no referent. The best comparable prior, Luettin et al., ran shape, intensity and both in the same word HMMs and found the combination best [[2]](#ref-2). Earlier evidence on moments does not favour Zernike: Yau et al. report that all three moment types reach high rates on three consonants [[6]](#ref-6), and the moment-bearing geometric front end of Potamianos et al. lost to a DWT front end [[5]](#ref-5). The 72 training (Sec. 3.3) and 36 test utterances (Table 3.a) imply that only 108 of the 1,200 entered the experiment, split 67/33 rather than the stated 70/30, from speakers not named<!--calc-->. Verdict: behind, against the best comparable work, Luettin et al.; the Sec. 5 conclusion falls.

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
| M12 Evaluation | One visual feature, 72 training and 36 test utterances, speaker assignment not stated | One feature set reported; feature claims tested in one recogniser on one split (at least 4) (4) | – | behind |
| M13 Device and cost | Not stated | Not stated in offline studies | – | not applicable |

## Where the claims outrun the evidence

- The title and Fig. 3.1 promise audio-visual integration (Sec. 3); Table 3.c reports single-modality results only.
- The Abstract invokes noisy conditions and Sec. 4.2 says vision helps when audio is degraded; no noisy-audio condition is reported (Sec. 4.2).
- Table 3.a leaves the six Latur and Solapur test utterances in no class, impossible for a nearest match (Sec. 4.1), so 23 of 36 does not follow from the method; Sec. 4.1 also names Jalna, outside the vocabulary (Sec. 2).
- Likening 63.88% to the uncited 60-80% of hearing-impaired lip readers (Sec. 1; Sec. 4.2) ignores that chance here is 8.3%<!--calc-->.

## What the field needs next

- M06: Zernike moments against DCT or PCA pixel features in one recogniser on one split, with a temporal model.
- M12: all 1,200 utterances, each speaker held out in turn, and a fused result under acoustic noise.

## Questions for the authors

- Which speakers form the 72 training and 36 test utterances, and do test speakers appear in training?
- How is each word aligned within the fixed 52-frame window before the frame-by-frame match?
- Where did the six Latur and Solapur test utterances go in Table 3.a?

## Appendix: literature search

Population for both topics: machine lip-reading recognisers (visual-only or audio-visual) with a recognition result, taken from the decided candidates of the topic table word-lipreading-visual-front-end-pre-lrw (7,345 slot-filled unique studies in the whole collection; 371 keyword-matched candidates; 389 decided candidates after the table's earlier additions and merging versions by real title), re-dated against arXiv v1 (2014-07): prior before 2014-01, [concurrent] 2014-01 to 2015-01, [later] after 2015-01. Result: 111 prior recognisers (104 with source text, 7 without), 11 [concurrent], 229 excluded. Same-author earlier recognisers in the collection: 0. Other mentions of this corpus in the collection: a [later] thesis restating the paper's 63.88% and a [later] citation of the corpus paper, neither with a new result. The corpus also holds 45-degree and side views (Sec. 2); later same-group work on those poses or on other words is a different task and is not counted.

**M06, word-lipreading-visual-front-end-pre-lrw.** Inclusion rule: each prior recogniser with source text labelled by whether image-moment descriptors of the lip region (Zernike, Hu, geometric, central or other orthogonal moments) enter its recogniser, decided by a main-text search for the word moment over all 104, every match checked; moments named only in related work do not count; recognisers the target cites without source text are labelled from the target's description. Design labels (confirmed, unique studies): image-moment lip descriptors 2 of 104 [[4]](#ref-4), [[5]](#ref-5); Zernike moments 0 of 104; moment terms in related work only 1; no image-moment descriptor 102 of 104. Outside the collection: Zernike moments of motion-history images [[6]](#ref-6), [[7]](#ref-7), both read at the abstract. Of the eight lip-reading recognisers the target cites outside the collection, none uses moments by the target's description; Matthews et al. 2002 is in the table without source text. Known-item recall: 1 of 9 cited recognisers in the collection. State of the art: no later result on this corpus; nearest later [[3]](#ref-3).

**M12, lipreading-feature-comparison-protocol.** Inclusion rule: the same 104 prior recognisers with source text, labelled by whether the study's own experiment compares two or more visual feature types inside one recogniser on one training and test split; comparisons with other papers' numbers or in related work do not count. Main-text keyword matches for a feature comparison: 26 of 104 (upper bound); checked same-split comparisons: 4, two inside the matches [[8]](#ref-8), [[9]](#ref-9) and two found outside them [[2]](#ref-2), [[5]](#ref-5); 24 matches unclassified. Outside the collection, one more compares Zernike, geometric and Hu moments in one network [[6]](#ref-6). Keyword-matched unique studies in this topic table over the whole collection: 975.

Papers read besides the target: [[4]](#ref-4) (Secs. 2-3), [[5]](#ref-5) (Secs. 4.2, 6, Table 3), [[2]](#ref-2) (Secs. 6-7), [[8]](#ref-8) (Sec. 3), [[9]](#ref-9) (Sec. 4.2), [[3]](#ref-3) (Sec. 4); [[6]](#ref-6) and [[7]](#ref-7) read at the abstract.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Borde, P., Varpe, A., Manza, R., Yannawar, P. “Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition.” *International Journal of Speech Technology*, 2015, 18(2), 167-175. doi:[10.1007/s10772-014-9257-1](https://doi.org/10.1007/s10772-014-9257-1). arXiv:[1407.1165](https://arxiv.org/abs/1407.1165). Target; arXiv v1 4 July 2014, journal version online 21 October 2014. [wiki: arxiv-1407.1165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1407.1165/article.md)
2. <a id="ref-2"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Fourth International Conference on Spoken Language Processing (ICSLP 96)*, 1996, 58-61. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; shape, intensity and combined features in the same HMMs on Tulips1, leave-one-speaker-out. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
3. <a id="ref-3"></a>Rudregowda, S., Patil Kulkarni, S., H L, G., Ravi, V., Krichen, M. “Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network.” *Acoustics*, 2023, 5(1), 343-353. doi:[10.3390/acoustics5010020](https://doi.org/10.3390/acoustics5010020). Later; five Kannada words, 10 subjects. [later] [wiki: doi-10.3390-acoustics5010020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-acoustics5010020/article.md)
4. <a id="ref-4"></a>Czap, L. “Lip Representation by Image Ellipse.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-759](https://doi.org/10.21437/ICSLP.2000-759). Prior; geometric moments as lip-shape descriptors, inner-lip ellipse plus an intensity factor. [wiki: isca-czap00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-czap00_icslp/article.md)
5. <a id="ref-5"></a>Potamianos, G., Cosatto, E., Graf, H. P., Roe, D. B. “Speaker independent audio-visual database for bimodal ASR.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 65-68. <https://www.isca-archive.org/avsp_1997/potamianos97_avsp.html> Prior; geometric front end with central moments of the lip-contour interior against a DWT front end in the same HMMs. [wiki: isca-potamianos97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos97_avsp/article.md)
6. <a id="ref-6"></a>Yau, W. C., Kumar, D. K., Arjunan, S. P., Kumar, S. “Visual speech recognition using wavelet transform and moment based features.” *Proceedings of the Third International Conference on Informatics in Control, Automation and Robotics (ICINCO 2006)*, 2006, 2, 340-345. doi:[10.5220/0001209903400345](https://doi.org/10.5220/0001209903400345). Prior; Zernike, geometric and Hu moments of mouth motion-history images compared in one MLP, 3 consonants.
7. <a id="ref-7"></a>Shaikh, A. A., Kumar, D. K., Gubbi, J. “Automatic visual speech segmentation and recognition using directional motion history images and Zernike moments.” *The Visual Computer*, 2013, 29(10), 969-982. doi:[10.1007/s00371-012-0751-7](https://doi.org/10.1007/s00371-012-0751-7). Prior; Zernike moments of directional motion history images, SVM, viseme recognition.
8. <a id="ref-8"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving visual features for lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> Prior; 2D-DCT and AAM features compared on one corpus. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
9. <a id="ref-9"></a>Cappelletta, L., Harte, N. “Phoneme-to-viseme mapping for visual speech recognition.” *International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322–329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; PCA, DCT and optical-flow features compared on one speaker-disjoint VidTimit split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)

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
- [`components/M06/word-lipreading-visual-front-end-pre-lrw.csv`](../../components/M06/word-lipreading-visual-front-end-pre-lrw.csv): M06 topic "word-lipreading-visual-front-end-pre-lrw", every candidate paper with its decision (7345 slot-filled, 371 pattern match, usual design in 101, 6 read in full)
- [`components/M12/lipreading-feature-comparison-protocol.csv`](../../components/M12/lipreading-feature-comparison-protocol.csv): M12 topic "lipreading-feature-comparison-protocol", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 3, 0 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (decoding standard); no decoding, unlike earlier IBM work (evaluation behind).
- [Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition](../determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r/) (2015). EMA-only phoneme error on MOCHA-TIMIT (38.24% four coils, 35.20% five, female) is level with earlier results; coil gaps match the spread between the group's own reports, so "optimal" is unshown.
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (evaluation behind).
- [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/) (2015). Level with the authors' earlier 67.8% on AusTalk digits (69.1%, no fold spread, comparison protocol unstated); audio-trained visual features date from 2011, and no video-only control is given.
- [Reconstructing intelligible audio speech from visual speech features](../reconstructing-intelligible-audio-speech-from-visual-speech-features/) (2015). Visual-feature regression and noise excitation are standard; listener scores lack the spread 4 earlier tests report (evaluation, behind); audio-only peaks at 40.0% without oracle excitation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
