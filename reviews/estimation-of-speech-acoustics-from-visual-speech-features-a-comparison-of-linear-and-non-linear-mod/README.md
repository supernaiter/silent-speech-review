# Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models

Jon P. Barker, Frédéric Berthommier. Proc. Auditory-Visual Speech Processing (AVSP 1999), 1999, 112-117. [isca-archive.org/avsp_1999/barker99_avsp](https://www.isca-archive.org/avsp_1999/barker99_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | None; nonsense-word corpus | Speech corpora |  | ● Standard (No user training action.) |
| M02 Teacher signal | Paired LSP and RMS energy targets | Paired audio of the same recordings |  | ● Standard (Audio features of the same frames are the regression targets.) |
| M03 Train / calibrate | One speaker; three-fold jackknife; BFGS training | Per-speaker fitting |  | ● Standard (Speaker-dependent; spreads over three partitions reported.) |
| M04 Use-time act | Voiced speech; face only at estimation | Voiced articulation |  | ● Standard (The speaker produced audible speech.) |
| M05 Sensing | Lip make-up, front and profile cameras, 15 lip and jaw parameters at 50 Hz | Lip geometry or facial markers |  | ● Standard (Make-up and a profile view; the authors call the data unnatural.) |
| M06 Decoding | Linear estimate against a two-layer tanh network (5-15 hidden units); static, velocity and combined lip features | Linear estimate; 8 earlier studies | 6 of 8 | ▲ Ahead (No earlier study compares static, velocity and combined lip input; non-linear estimation and its comparison with a linear map date from 1989. Network split unit not stated.) |
| M07 Runtime aids | None (frame-wise estimate) | None |  | – Not applicable (No lexicon or language model.) |
| M08 Output | 10 LSP plus log RMS energy; LP compared | LSP and energy |  | ● Standard (Representation taken from Yehia et al.; LSP predicted better than LP.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline analysis.) |
| M10 Correction | None | None |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | 54 nonsense words x 10; random thirds, by utterance for the linear map, unit unstated for the networks | Within-speaker splits |  | ● Standard (Test words almost certainly also occur in training.) |
| M12 Evaluation | Correlation, residual variance and conditional 95% intervals | Correlation of estimate and measurement |  | ● Standard (Error analysis beyond correlation; no significance test.) |
| M13 Hardware & limits | Offline | Laboratory recording |  | – Not applicable (No device.) |

</details>

## Verdict

At publication the headline correlations, 0.55 for line spectral pairs from a linear estimate and up to 0.64 with a 15-unit network on one French speaker (Table 4) [[1]](#ref-1), had no matched comparison (the earlier 0.73 from facial markers [[2]](#ref-2), Sec. 3.2, used other speakers); today the closest later figure, 0.47 to 0.61 with held-out sentence repetitions [[3]](#ref-3), is level with the linear 0.55, and the network result has no later match. The paper changes the estimator (M06) and is ahead only on its input: it first compares static, velocity and combined lip features under linear and non-linear estimators (Appendix); a network compared with a linear map dates from 1989 [[4]](#ref-4). From velocities alone the network reaches 0.42 against 0.15 for the linear map (Table 5). The strongest overreach is the abstract's "remarkably similar" for static features, which the line-spectral-pair tables contradict. All numbers rest on one speaker and 54 nonsense words whose repetitions almost certainly fall on both sides of the split<!--calc-->, and the networks' split unit is not stated (Sec. 4.1), so the network's edge on unseen material is open.

## Against the field, component by component

### M06 Processing: estimating acoustics from lip and jaw measurements

**Usual approach:** 6 of 8 earlier studies that fit face or lip measurements to acoustic features use a linear estimate, from facial markers [[2]](#ref-2), [[5]](#ref-5) or lip geometry [[6]](#ref-6), [[7]](#ref-7); two used networks on mouth images [[4]](#ref-4), [[8]](#ref-8) (Appendix). The paper adds a two-layer tanh network (Sec. 4) and velocity features (Sec. 5).

**State of the art:** No later study reports frame correlation on this corpus. The field moved to intelligibility of generated speech: Le Cornu and Milner (2017) [[9]](#ref-9) reach 84.5% listener word accuracy on GRID, speaker-dependent (Table VIII), a different task and measure.

The uncited closest priors: Sejnowski et al. (1989) mapped static mouth images of vowels to spectral envelopes with a five-hidden-unit network and found it 12% better on test data than a linear estimate (Sec. 5.1) [[4]](#ref-4); Sejnowski and Yuhas (1991) added feedback networks over image sequences but showed them only as a spectrogram, with no comparison against static input (Sec. 6) [[8]](#ref-8). None of the 8 earlier studies uses velocity features or compares static with dynamic input (Appendix). That comparison is what the paper adds: a network gain of 0.27 on velocity input<!--calc-->, and adding velocities to six static features lifts the network from 0.49 to 0.54 while the linear map stays at 0.36 to 0.37 (Table 5). On static input the gain is 13% to 16% relative (Table 4)<!--calc-->, with a 5-unit network smaller than the linear map (Sec. 4.2); the authors call it "modest".

Later, Jiang et al. [[3]](#ref-3) list the paper among non-linear studies but report only its linear result and stay linear (Sec. 1); Engwall [[10]](#ref-10) found a network barely raised correlation but sounded better (Sec. 6), so correlation likely understates the gain; the second author kept the linear map but favoured coarse spectral targets over line spectral pairs [[11]](#ref-11); mixture models followed [[12]](#ref-12). Verdict: ahead by design on the static-against-velocity comparison, repeated over three partitions, two targets and vowel and consonant subsets; one speaker and the unstated split are separate limits.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | None; nonsense-word corpus | Speech corpora | – | standard |
| M02 Training-only supervision | Paired LSP and RMS energy targets | Paired audio of the same recordings | – | standard |
| M03 Training and adaptation | One speaker; three-fold jackknife; BFGS training | Per-speaker fitting | – | standard |
| M04 Use-time action | Voiced speech; face only at estimation | Voiced articulation | – | standard |
| M05 Sensors | Lip make-up, front and profile cameras, 15 lip and jaw parameters at 50 Hz | Lip geometry or facial markers | – | standard |
| M06 Processing and decoding | Linear estimate against a two-layer tanh network (5-15 hidden units); static, velocity and combined lip features | Linear estimate; 8 earlier studies (6) | – | ahead |
| M07 Lexicon and LM | None (frame-wise estimate) | None | – | not applicable |
| M08 Output | 10 LSP plus log RMS energy; LP compared | LSP and energy | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 54 nonsense words x 10; random thirds, by utterance for the linear map, unit unstated for the networks | Within-speaker splits | – | standard |
| M12 Evaluation | Correlation, residual variance and conditional 95% intervals | Correlation of estimate and measurement | – | standard |
| M13 Device and cost | Offline | Laboratory recording | – | not applicable |

## Where the claims outrun the evidence

- For line spectral pairs the abstract's "remarkably similar" for static features is contradicted by Table 4 (0.55 against 0.62 to 0.64), Table 5 (0.36 against 0.49) and Sec. 4.2, which calls the networks "significantly better" with no test reported. For energy it holds (Table 6: 0.55 against 0.58), as the authors' "modest" (Sec. 4.2) says.
- The linear partitions are drawn by utterance (Sec. 3.1); the network partitions are only "of equal size" (Sec. 4.1). A frame-level split would put neighbouring frames of one token in training and test, favouring the network in the Tables 4 to 6 comparison.
- Even by utterance, test words recur in training (ten repetitions each, Sec. 2), which a network can exploit more than a linear map.
- The dynamic advantage is shown only with 5-unit networks on a six-feature subset (Sec. 5.1); the combined network, 0.54, stays below the 10-unit network on all 15 static features, 0.62 (Table 4).
- The paper gives Yehia et al.'s result as 72 to 85% of the variance (Sec. 1) but as correlations near 0.73 and 0.83 (Sec. 3.2); Jiang et al. put the line-spectral-pair figure at 53% of variance [[3]](#ref-3), so Sec. 1 overstates the earlier result.

## What the field needs next

- M06: linear against non-linear estimates with whole words and whole speakers held out, and the split unit stated.
- M06: static and velocity features on the full lip set at matched network size.
- M12: intelligibility or spectral distortion beside correlation, since correlation hides the perceptual gain reported later [[10]](#ref-10).

## Questions for the authors

- Were the network partitions drawn by utterance, as in Sec. 3.1, or by frame?
- Were the ten repetitions of each word kept within one partition?
- How is one correlation formed from ten line spectral pairs, and are silent frames included?
- Were the normalisation statistics computed on training data only?
- Why were only 5-unit networks tested in Sec. 5, when 10 and 15 units did better in Sec. 4?

## Appendix: literature search

- M06 visual-to-acoustic-feature-estimation. Inclusion rule: studies first public before 1999-02 that fit a model from measurements of the speaker's visible face or mouth (video, lip geometry or facial markers) to acoustic speech features, alone or with noisy or partial audio, for estimation, enhancement or coding; one estimator class, one visual-input class and whether static and dynamic inputs are compared, each from the method section. Excluded: audio-to-face synthesis, EMG-to-face or EMG-to-lip mappings, inversion, recognition, perception and descriptive comparisons without a fitted model. Target first public 1999-08; prior before 1999-02, [concurrent] 1999-02 to 2000-02, [later] after 2000-02.
- Counts: slot-filled 7,345 unique studies; keyword matches 36 unique studies in study records, plus 71 records matched in main text only, 112 candidates in all. Of these, 1 is earlier than the target (Foucher et al. 1998), 1 is [concurrent] (Kuratate et al. 1999, EMG input, excluded), and the rest are [later]. Recall sample: 30 records, none earlier than the target, none with the same design. Known-item recall 0.67 (2 of 3: Foucher et al. 1998 and Jiang et al. 2002 matched, Berthommier 2003 missed). Sejnowski et al. 1989 and 1991 are not in the collection and are added from the literature.
- Prior population (n = 8, design labels from method sections or from the descriptions noted next): Yehia et al. 1998 [[2]](#ref-2), Vatikiotis-Bateson et al. 1996 [[5]](#ref-5), Vatikiotis-Bateson and Yehia 1996 (the target's reference 9), Girin et al. 1995 (Eurospeech), Girin et al. 1997 [[6]](#ref-6), Foucher et al. 1998 [[7]](#ref-7), Sejnowski et al. 1989 [[4]](#ref-4) (merged with its reports in IEEE Communications Magazine 1989 and Proc. IEEE 1990), Sejnowski and Yuhas 1991 [[8]](#ref-8). Yehia et al. 1998 is assigned from its description in the target (Sec. 1, Sec. 3.2) and Jiang et al. 2002 (Sec. 1); Girin et al. 1995 from that in Girin et al. 1997 (Sec. 1, Sec. 3); Vatikiotis-Bateson and Yehia 1996 from the target (Sec. 3.2). Design counts: linear estimate present 6 (linear only 5); estimator not stated 1; non-linear estimator 2; linear and non-linear compared 1; temporal context in the estimator 1; velocity features as input 0; static and dynamic inputs compared 0. Visual input: facial markers 3, lip geometry 3, mouth images 2; face alone 6, face with audio 2. Usual design: linear estimate, 6 of 8.
- Excluded earlier or [concurrent] records: Grant and Seitz 1998 (meeting abstract, no fitted estimator), Mori and Sonoda 1998 (descriptive), Yamamoto et al. 1998 (two records, audio-to-lip), Arslan and Talkin 1998 (audio-to-face), Hirayama et al. 1994 (non-linear network from EMG to lip shape, no acoustic output), Barker et al. 1998 (scene analysis), Barker and Berthommier 1999 (ICPhS, [concurrent], same authors), Kuratate et al. 1999 ([concurrent], EMG).
- Read in full: [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5), target. Read at the matching passage, all [later]: [[3]](#ref-3), [[10]](#ref-10), [[9]](#ref-9), [[11]](#ref-11), [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Barker, J. P., Berthommier, F. “Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999, 112-117. <https://www.isca-archive.org/avsp_1999/barker99_avsp.html> Target. [wiki: openaccess_avsp_barker99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_barker99/article.md)
2. <a id="ref-2"></a>Yehia, H., Rubin, P., Vatikiotis-Bateson, E. “Quantitative association of vocal-tract and facial behavior.” *Speech Communication*, 1998, 26(1-2), 23-43. doi:[10.1016/S0167-6393(98)00048-X](https://doi.org/10.1016/S0167-6393(98)00048-X). Prior; the target's reference [10]; assigned from its description in the target and in a later paper.
3. <a id="ref-3"></a>Jiang, J., Alwan, A., Keating, P. A., Auer, E. T., Bernstein, L. E. “On the Relationship between Face Movements, Tongue Movements, and Speech Acoustics.” *EURASIP Journal on Applied Signal Processing*, 2002, 2002(11), 1174-1188. doi:[10.1155/S1110865702206046](https://doi.org/10.1155/S1110865702206046). Later. [later] [wiki: doi-10.1155-s1110865702206046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-s1110865702206046/article.md)
4. <a id="ref-4"></a>Sejnowski, T. J., Yuhas, B. P., Goldstein, M. H., Jenkins, R. E. “Combining Visual and Acoustic Speech Signals with a Neural Network Improves Intelligibility.” *Advances in Neural Information Processing Systems 2 (NIPS 1989)*, 1989, 232-239. <https://papers.nips.cc/paper_files/paper/1989/hash/f90f2aca5c640289d0a29417bcb63a37-Abstract.html> Prior; deciding prior for M06; not cited by the target. Journal versions: Proc. IEEE 78(10), 1990, doi 10.1109/5.58349.
5. <a id="ref-5"></a>Vatikiotis-Bateson, E., Munhall, K. G., Kasahara, Y., Garcia, F., Yehia, H. “Characterizing audiovisual information during speech.” *Proc. ICSLP 1996*, 1996. doi:[10.21437/ICSLP.1996-379](https://doi.org/10.21437/ICSLP.1996-379). Prior; the target's reference [8]; deciding prior for M06.
6. <a id="ref-6"></a>Girin, L., Feng, G., Schwartz, J. “Noisy speech enhancement by fusion of auditory and visual information: a study of vowel transitions.” *Proc. Eurospeech 1997*, 1997, 2555-2558. doi:[10.21437/Eurospeech.1997-395](https://doi.org/10.21437/Eurospeech.1997-395). Prior; the target's reference [5]; deciding prior for M06.
7. <a id="ref-7"></a>Foucher, E., Girin, L., Feng, G. “Audiovisual Speech Coder: Using Vector Quantization To Exploit The Audio/Video Correlation.” *Proc. AVSP 1998*, 1998. <https://www.isca-archive.org/avsp_1998/foucher98_avsp.html> Prior; deciding prior for M06. [wiki: isca-foucher98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-foucher98_avsp/article.md)
8. <a id="ref-8"></a>Sejnowski, T. J., Yuhas, B. P. “Mappings Between High-Dimensional Representations of Acoustic and Visual Speech Signals.” *Proc. First NEC Research Symposium (SIAM)*, 1991. <https://papers.cnl.salk.edu/PDFs/Mappings%20Between%20High-Dimensional%20Representations%20of%20Acoustic%20and%20Visual%20Speech%20Signals%201991-3260.pdf> Prior; deciding prior for M06; not cited by the target.
9. <a id="ref-9"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). Later; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-intelligible-audio-speech-from-visual-speech) [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
10. <a id="ref-10"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Later. [later] [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
11. <a id="ref-11"></a>Berthommier, F. “Audiovisual speech enhancement based on the association between speech envelope and video features.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-348](https://doi.org/10.21437/Eurospeech.2003-348). Later work of the second author. [later] [wiki: isca-berthommier03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berthommier03_eurospeech/article.md)
12. <a id="ref-12"></a>Deligne, S., Potamianos, G., Neti, C. “Audio-visual speech enhancement with AVCDCN (audio-visual codebook dependent cepstral normalization).” *Proc. ICSLP 2002*, 2002. doi:[10.21437/ICSLP.2002-421](https://doi.org/10.21437/ICSLP.2002-421). Later. [later] [wiki: isca-deligne02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deligne02_icslp/article.md)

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
- [`components/M06/visual-to-acoustic-feature-estimation.csv`](../../components/M06/visual-to-acoustic-feature-estimation.csv): M06 topic "visual-to-acoustic-feature-estimation", every candidate paper with its decision (7345 slot-filled, 36 pattern match, usual design in 8, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/) (2000). First results on a new one-speaker number corpus (4.0% audio, 35.1% video-only error); the automatic labelling was not new and is judged only by downstream error rates.
- [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/) (2000). One speaker's Japanese words: 55 to 56 points over audio-only in heavy noise, all from the video stream; no gain in clean speech, and the weight estimator is never compared with other methods.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
