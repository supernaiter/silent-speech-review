# Audiovisual speech recognition using multiscale nonlinear image decomposition

Iain Matthews, J. Andrew Bangham, Stephen Cox. Proc. 4th International Conference on Spoken Language Processing (ICSLP 96), Philadelphia, October 1996, pp. 38-41. DOI: [10.21437/ICSLP.1996-10](https://doi.org/10.21437/ICSLP.1996-10)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced letters A-Z from an autocue, four talkers | Read voiced speech |  | ● Standard |
| M02 Teacher signal | Hand segmentation on video; silence-letter-silence audio labels | Transcribed labels |  | ● Standard |
| M03 Train / calibrate | Training on repetitions 1-2 of the four test talkers | Training on the test talkers |  | ● Standard (No unseen-talker test.) |
| M04 Use-time act | Offline isolated-letter recognition | Offline recognition |  | ● Standard |
| M05 Sensing | Full-face camera, 376x288 at 25 Hz; tie-clip microphone | Frontal camera and microphone |  | ● Standard |
| M06 Decoding | Sieve scale histogram of a manual mouth window (30 bins or 10 PCs), HMM; concatenation fusion | Mouth pixels or a projection of them | 6 of 8 | ▲ Ahead (No sieve or scale histogram in 8 classifiable earlier decoders or in descriptions of the other 8; no pixel baseline on the same split; PCA fitted on all data.) |
| M07 Runtime aids | Closed 26-letter vocabulary, no language model | Closed vocabulary |  | ● Standard |
| M08 Output | One of 26 letters | Closed-set label |  | ● Standard |
| M09 Confirmation | None | – |  | – Not applicable (Offline study.) |
| M10 Correction | None | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Autocue prompts | Prompted text |  | ● Standard |
| M12 Evaluation | One repetition split, 104 test tokens; weights compared on the test repetition | Fixed train/test split |  | ✕ Not reported (No held-out rule for the audio/visual weight; "about 10%" not stated as absolute or relative.) |
| M13 Hardware & limits | Studio recording, manually placed mouth window, offline | Laboratory recording |  | ● Standard |

</details>

## Verdict

At publication the headline, 50.00% visual-only accuracy on 26 isolated letters from four talkers (Table 1) [[1]](#ref-1), had no earlier result on the same data (the closest earlier letter lipreader reported 45-55% on continuous spelling by one speaker [[2]](#ref-2)); on AVLetters, the ten-talker extension of this corpus with the same split, the best video-only figure is now 66.3% [[3]](#ref-3) [later] (Appendix). The one changed component, a sieve scale histogram computed from mouth pixels, is ahead by design: none of the 8 classifiable earlier decoders, and no description of the other 8, uses a sieve or scale histogram, while 6 of the 8 fed mouth pixels or a projection of them (Appendix). The paper does not run that usual pixel input on its own split (Table 1), so it shows a new feature that works, not a better one. The audio-visual result is weaker than its wording: the fused recognizer falls below both single modalities from 20 to 10 dB (Sec. 6), and the "maximum of 10%" gain (Sec. 7) is, judging from Fig. 3, the best of several weights scored on the test repetition.

## Against the field, component by component

### M06 Visual front end: sieve scale histogram

**Usual approach:** Before April 1996, 6 of the 8 classifiable visual or audio-visual decoders fed the recognizer mouth pixels or a projection of them, as in Bregler et al. [[4]](#ref-4) and Duchnowski et al. [[2]](#ref-2); the other two used lip geometry [[5]](#ref-5) or lip markers (Appendix). The paper keeps the pixel route without lip tracking but replaces pixel values by a count of sieve granules per vertical scale, discarding amplitude and position (Sec. 3).

**State of the art:** AVLetters extends this corpus to ten talkers recorded the same way; Cox et al. cite this paper for its description [[6]](#ref-6) [later]. With the same split, the group reached 44.6% with a revised sieve against 41.9% for appearance and 26.9% for shape models in 1998, each the best over HMM settings on the test repetition [[7]](#ref-7) [later], and a video-only end-to-end network reached 66.3% (mean of ten runs, s.d. 2.0) in 2019 [[3]](#ref-3) [later].

Verdict: ahead by design. The sieve is the group's own 1996 construction (references 2 to 5 of the target, image-processing theory), and a search of the whole collection for sieve wording returns only this paper and later work (Appendix). Neither deciding prior decomposes the image by scale: Duchnowski et al. compared grey levels, principal components, discriminants and DFT coefficients [[2]](#ref-2), and Watanabe and Kohda used lip geometry [[5]](#ref-5). The [concurrent] alternative was contour shape plus mouth intensity [[8]](#ref-8). The case against tracking (Sec. 3) is borne out on AVLetters, where the sieve beat the shape model by 17.7 points and edged the appearance model by 2.7 <!--calc-->[[7]](#ref-7) [later]. That paper also replaced this counting histogram of a recursive-median sieve with a closing-sieve magnitude histogram [[7]](#ref-7) [later], so the specific variant did not last.

The comparison the design needs is missing: Table 1 sets two reductions of the same histogram against each other, 50.00% against 43.27%, a gap of 7 of 104 test tokens <!--calc-->, with no grey-level or pixel-projection arm on the same split (Sec. 5), although Duchnowski et al. had run such a comparison [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced letters A-Z from an autocue, four talkers | Read voiced speech | – | standard |
| M02 Training-only supervision | Hand segmentation on video; silence-letter-silence audio labels | Transcribed labels | – | standard |
| M03 Training and adaptation | Training on repetitions 1-2 of the four test talkers | Training on the test talkers | – | standard |
| M04 Use-time action | Offline isolated-letter recognition | Offline recognition | – | standard |
| M05 Sensors | Full-face camera, 376x288 at 25 Hz; tie-clip microphone | Frontal camera and microphone | – | standard |
| M06 Processing and decoding | Sieve scale histogram of a manual mouth window (30 bins or 10 PCs), HMM; concatenation fusion | Mouth pixels or a projection of them, of 8 classified earlier decoders (6) | 66.3% (mean of 10 runs, max 69.2) on AVLetters, 10 talkers, same repetition split [[3]](#ref-3); none on this four-talker set | ahead |
| M07 Lexicon and LM | Closed 26-letter vocabulary, no language model | Closed vocabulary | – | standard |
| M08 Output | One of 26 letters | Closed-set label | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Autocue prompts | Prompted text | – | standard |
| M12 Evaluation | One repetition split, 104 test tokens; weights compared on the test repetition | Fixed train/test split | – | not reported |
| M13 Device and cost | Studio recording, manually placed mouth window, offline | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- **The audio-visual conclusion.** "Can be successfully used in an audiovisual speech recognition system" (Sec. 7) rests on a fused recognizer worse than both single modalities from 20 to 10 dB and well below visual-only at 6 dB and below (Sec. 6). The authors blame the silence model only the audio-only benchmark has (Sec. 6); that asymmetry means no gap in Fig. 3 isolates the visual feature.
- **Weights chosen on the test repetition.** The weights 0.9 to 0.1 in Fig. 3 are all scored on the test repetition; the paper names no weight for the "maximum of 10%" (Sec. 7), absolute or relative (Sec. 6). One of 104 test items is about 1 point <!--calc-->.
- **Principal components fitted on test frames.** PCA "was applied to the entire data set" (Sec. 5), test repetition included, so the 43.27% figure rests on it, as do the audio-visual runs, which by Sec. 5 use the 10 PCA features; Duchnowski et al. fitted theirs "using only the training set" [[2]](#ref-2).
- **"Data driven" with a manual window.** The feature is "entirely derived from the image itself" (Sec. 1), yet the 80x60 mouth window is placed manually and utterances are hand-segmented (Sec. 4, Sec. 5); the authors note an area-sieve face finder from other experiments, with no result (Sec. 5).

## What the field needs next

- M06: the scale histogram, grey-level principal components and a contour model on one split, every projection fitted on training repetitions only.
- M06: fusion that does not fall below the better stream, with silence modelled in both arms and the weight fixed on held-out data, as the authors intend (Sec. 7).
- M03: a leave-one-talker-out test, as the feature is argued to resist intensity changes (Sec. 3).

## Questions for the authors

- Is the "about 10%" gain absolute or relative, at which weight, and what are the per-noise accuracies behind Fig. 3?
- Does fitting the principal components on training repetitions alone change the 43.27% result?
- How do grey-level or pixel-projection features score on the same split and the same HMM?

## Appendix: literature search

Topic M06 lip-image-input-reduction-pre-1995 (topic table extended for this review; earlier keys unchanged).

- Inclusion rule: visual and audio-visual speech decoders (lip or face video in; letters, words or speech units out) in the collection first public 1999 or earlier whose title or component text names lip, lipreading, speechreading, visual or audio-visual speech, face, mouth or bimodal, or whose modality is a camera (records with an empty year kept when their identifier dates them 1980-1999), plus every decoder the target cites, every decoder in the topic table, and every record whose main text names a sieve or scale histogram; merged by real title; perception, memory, clinical, synthesis, tracking-only, coding and speaker-identification studies excluded; target excluded. Dates against the target (1996-10): prior before 1996-04, [concurrent] 1996-04 to 1997-04, [later] after. Classified by the visual input the recognizer receives; a work without source text is classified only from a description in a read text, else left unclassified.
- Counts: the topic table's base for records to 1995 is slot-filled 23 and keyword matches 24 unique studies. For this review 141 candidates were decided: 16 prior decoders, 6 [concurrent], 21 [later] included, 96 excluded, plus the target and one merged duplicate.
- Usual design (confirmed, per-study design labels): mouth pixels or a projection of them in 6 of 8 classified prior decoders (16 prior, 8 unclassified: mostly works cited by the target without source text); lip geometry 1, lip markers 1; sieve or scale histogram 0 of 16. [Concurrent]: contour model 2, lip geometry 1, contour-guided shape and intensity 1, mouth pixels 1, unclassified 1.
- Main-text search over the whole collection for sieve, scale histogram, granularity domain and datasieve: 32 records; target 1, later same-group sieve decoders 2, later lip-reading or audio-visual records naming sieves 14, unrelated 15; prior 0. All 32 were checked. Known-item recall 1.0 (2 of 2 same-group sieve decoders found). Same-group earlier work: the sieve papers the target cites (its references 2 to 5, 1996) are image-processing theory with no speech decoder; the group's sieve lip-readers in the collection (1997, 1998) are later.
- Read in full or at the deciding passage: the target; Duchnowski et al. 1994 [[2]](#ref-2) and Watanabe and Kohda 1990 [[5]](#ref-5) (prior); Bregler et al. 1993 [[4]](#ref-4) (prior, read for the topic table); Luettin et al. 1996 [[8]](#ref-8) ([concurrent]); Cox et al. 1997 [[6]](#ref-6), Matthews et al. 1998 [[7]](#ref-7) and Petridis et al. 2019 [[3]](#ref-3) ([later], state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Matthews, I., Bangham, J. A., Cox, S. “Audiovisual Speech Recognition Using Multiscale Nonlinear Image Decomposition.” *Proc. 4th International Conference on Spoken Language Processing (ICSLP 96), Philadelphia*, 1996, 38-41. doi:[10.21437/ICSLP.1996-10](https://doi.org/10.21437/ICSLP.1996-10). Target. [wiki: isca-matthews96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews96_icslp/article.md)
2. <a id="ref-2"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94), Yokohama*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; grey levels, PCA, LDA and DFT inputs compared for letter lipreading, one speaker. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
3. <a id="ref-3"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Later; best video-only AVLetters result. [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
4. <a id="ref-4"></a>Bregler, C., Hild, H., Manke, S., Waibel, A. “Improving Connected Letter Recognition by Lipreading.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 1993)*, 1993, 1, 557-560. doi:[10.1109/ICASSP.1993.319179](https://doi.org/10.1109/ICASSP.1993.319179). Prior; normalized grey levels or 2D-FFT magnitudes of the mouth.
5. <a id="ref-5"></a>Watanabe, T., Kohda, M. “Lip-Reading of Japanese Vowels Using Neural Networks.” *Proc. 1st International Conference on Spoken Language Processing (ICSLP 90), Kobe*, 1990, 1373-1376. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). Prior; three lip-geometry parameters. [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
6. <a id="ref-6"></a>Cox, S., Matthews, I., Bangham, A. “Combining Noise Compensation with Visual Information in Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/cox97_avsp.html> Later; same group, ten-talker letters database described by citing the target. [later] [wiki: isca-cox97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox97_avsp/article.md)
7. <a id="ref-7"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Proc. Auditory-Visual Speech Processing (AVSP 98), Terrigal*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Later; same group, sieve against ASM and AAM on AVLetters. [later] [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
8. <a id="ref-8"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading Using Shape and Intensity Information.” *Proc. 4th International Conference on Spoken Language Processing (ICSLP 96), Philadelphia*, 1996, 58-61. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Concurrent; lip-contour shape plus mouth-area intensity. [concurrent] [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)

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
- [`components/M06/lip-image-input-reduction-pre-1995.csv`](../../components/M06/lip-image-input-reduction-pre-1995.csv): M06 topic "lip-image-input-reduction-pre-1995", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [See me, hear me: integrating automatic speech recognition and lip-reading](../see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading/) (1994). No shared benchmark: 38-55% visual-only letter accuracy on one speaker, with a compact phone-trained lip-pixel projection; its hint that hidden-layer fusion works best was not borne out later.
- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.
- [DCT-based video features for audio-visual speech recognition](../dct-based-video-features-for-audio-visual-speech-recognition/) (2002). First video-only result on its one-speaker number corpus (28% WER); its finding that DCT beats geometric lip features rests on two different speakers and corpora.
- [Audio-Visual Speech Recognition in Challenging Environments](../audio-visual-speech-recognition-in-challenging-environments/) (2003). First audio-visual recognizer tested on office-webcam and moving-car video: vision cut babble-noise error in both, but on real car audio its gain was small and inconsistent.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
