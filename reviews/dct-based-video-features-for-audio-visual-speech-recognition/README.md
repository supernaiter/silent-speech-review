# DCT-based video features for audio-visual speech recognition

Martin Heckmann, Kristian Kroschel, Christophe Savariaux, Frédéric Berthommier. ICSLP 2002, Denver. [doi:10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech of one female speaker, Numbers95 prompts | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Phoneme labels for the network targets, labelled half of the corpus | Frame or phoneme labels |  | ● Standard (–) |
| M03 Train / calibrate | Fusion weight set per noise condition for minimal WER | Stream weights set per condition, manually or automatically |  | ● Standard (–) |
| M04 Use-time act | Voiced speech, audio and video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Microphone; 78 x 64 mouth region, 50 frames/s, helmet and markers | Microphone plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | 30 highest-energy DCT coefficients with deltas; MLP/HMM hybrid | Highest-energy DCT (4 of 5 with a stated rule, one IBM group) | 4 of 5 | ● Standard (Variance rules lose on average (Table 1).) |
| M07 Runtime aids | 30-number dictionary, continuous number strings | Closed vocabulary |  | ● Standard (–) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | AVNB-Laurie, one speaker, 516 training and 192 test utterances | Small one-speaker or few-speaker corpora |  | ● Standard (–) |
| M12 Evaluation | DCT on one speaker against geometry on another speaker and corpus | Same-recording comparison (4 of 4 comparisons; 29 of 33 make none) | 4 of 4 | ▼ Behind (Leaves the "clearly superior" claim (Sec. 5) without data.) |
| M13 Hardware & limits | Cost not given; computation time cited for choosing 30 coefficients | Not reported in this era |  | ✕ Not reported (–) |

</details>

## Verdict

No earlier result shares the headline's condition: the 28% video-only word error rate (WER) with 30 highest-energy DCT coefficients is the first on this one-speaker number corpus [[1]](#ref-1), the group's 22.1% with chroma-key geometric lip features [[2]](#ref-2) comes from another speaker with other features and more training data, and the [later] 28.9% [[3]](#ref-3) from a larger test set of the same speaker. The changed component, the rule that picks the DCT coefficients (M06), is standard: the energy rule the paper keeps is the one 4 of the 5 earlier DCT recognizers with a stated rule used, all from one IBM group (Appendix) [[4]](#ref-4), [[5]](#ref-5), and its two new rules lose on average (32.6% and 41.2% against 31.6%). Its comparison with geometric features (M12) is behind: it pits DCT on a female speaker against geometry on a male speaker with more training data, while all 4 earlier recognizers that compared the two did so on the same recordings (Appendix) [[6]](#ref-6). The claim that DCT features are "clearly superior to geometric features" (Sec. 5) rests on argument; the paper's own numbers favour geometry, 28.1% against 22.1%. Its 1-point average lead of energy over variance selection is within the binomial standard error of one WER on about 680 test words, about 1.8 points<!--calc-->, and fusion weights tuned for minimal WER in each noise condition make every audio-visual curve an upper bound.

## Against the field, component by component

### M06 Processing: choosing which DCT coefficients feed the recognizer

**Usual approach:** Of the 33 classified earlier recognizers (Appendix), 6 use a DCT front end. Of the 5 whose rule is stated, 4 keep the highest-energy coefficients over the training data, all from one IBM group [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), and 1 reduces all 256 coefficients by PCA [[9]](#ref-9); none selects by variance or relative variance, and none compares rules (Appendix); the rule of Potamianos et al. [[10]](#ref-10) is not stated by the target.

**State of the art:** On the same speaker, the [later] enlarged corpus (2003; 851 training, 692 test utterances) gives 28.9% WER with 20 highest-energy coefficients [[3]](#ref-3); later DCT lipreaders kept the energy rule [[11]](#ref-11).

In Table 1, energy averages 31.6%, variance 32.6% and relative variance 41.2% WER, about 30% worse in relative terms<!--calc-->; variance ties energy at 40 coefficients and beats it only at 100 (30% against 32%). The authors leave open how the two behave under a lighting change between training and test (Sec. 5). Verdict: standard: comparing rules is new here, but the kept rule is the field's and the new rules bring no gain.

### M12 Evaluation: DCT against geometric features across two corpora

**Usual approach:** 29 of the 33 classified earlier recognizers compare no feature families; all 4 that compare appearance with shape do so on the same speakers and recordings, and none compares across corpora (Appendix) [[12]](#ref-12), [[6]](#ref-6), [[13]](#ref-13), [[10]](#ref-10); the last is the comparison the target cites (Sec. 5).

**State of the art:** The best earlier matched comparison, Matthews et al. (1998), gives 41.9% letter accuracy for combined shape and grey-level features against at most 26.9% for lip shape alone, ten AVletters talkers [[6]](#ref-6); a [later] matched comparison on six letters (2009) finds 75.24% against 74.29% (not significant) [[14]](#ref-14).

Here DCT on AVNB-Laurie (516 training utterances) meets geometry on AVNB-John (half of 1712 sentences [[2]](#ref-2)). The authors name the confounds themselves: Laurie's smaller training set, and constant lighting and 1-pixel tracking that favour the DCT (Sec. 5). Verdict: behind, against the best comparable work: at least 3 earlier recognizers make the same-recording comparison, the best of them Matthews et al. [[6]](#ref-6), and the missing control leaves the "clearly superior" claim without data: the one measured comparison, which the authors call "One attempt to answer this question" (Sec. 5), favours geometry.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech of one female speaker, Numbers95 prompts | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Phoneme labels for the network targets, labelled half of the corpus | Frame or phoneme labels | – | standard |
| M03 Training and adaptation | Fusion weight set per noise condition for minimal WER | Stream weights set per condition, manually or automatically | – | standard |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | Microphone; 78 x 64 mouth region, 50 frames/s, helmet and markers | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | 30 highest-energy DCT coefficients with deltas; MLP/HMM hybrid | Highest-energy DCT (4 of 5 with a stated rule, one IBM group) (4) | 28.9% video-only WER, same speaker, larger set (2003) [[3]](#ref-3) | standard |
| M07 Lexicon and LM | 30-number dictionary, continuous number strings | Closed vocabulary | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | AVNB-Laurie, one speaker, 516 training and 192 test utterances | Small one-speaker or few-speaker corpora | – | standard |
| M12 Evaluation | DCT on one speaker against geometry on another speaker and corpus | Same-recording comparison (4 of 4 comparisons; 29 of 33 make none) (4) | 75.24% shape and appearance vs 74.29% shape only, six letters, same recordings (2009) [[14]](#ref-14) | behind |
| M13 Device and cost | Cost not given; computation time cited for choosing 30 coefficients | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "Slightly better performance of the energy features" (Sec. 4.1): the gap is 1 point (31.6% against 32.6%) with no repeated trainings; at about 3.5 words per test utterance, the binomial standard error of one WER near 30% is about 1.8 points<!--calc-->, and both rules are scored on the same words.
- The fusion parameter "was adapted to each noise scenario as to give minimal WER" (Sec. 4.2), although the group's earlier automatic weight came within 1 point of the hand-set weight at every SNR in its babble table [[2]](#ref-2).

## What the field needs next

- M12: DCT and geometric features from the same recordings and training set, for example DCT on the AVNB-John video next to its chroma-key parameters.
- M06: energy against variance selection under a lighting change between training and test, with LDA as a baseline [[5]](#ref-5).
- M03: a fusion weight set without the test scores [[2]](#ref-2).

## Questions for the authors

- On which data were the 30 coefficients and the hidden-layer size chosen, given that 28% is the best of five test cells (Table 1)?
- How many words do the 192 test utterances hold, and how much do WERs move between repeated trainings?
- What are the audio-visual WERs per noise type and SNR in numbers?

## Appendix: literature search

- M06, visual-dct-coefficient-selection. Inclusion rule: visual-only or audio-visual speech recognizers of one filtered lip-reading decoder population (optical-camera input and a lip-reading, VSR or AVSR term in the study record or title; versions merged by real title; non-decoders removed; population and labels of the topic table M06/appearance-feature-mean-removal-and-roi-shift, re-dated against 2002-09), plus the decoders the target cites and one decoder of a cited lineage (Rogozan et al. 1997); each prior labelled by visual feature family and, for DCT front ends, by coefficient selection rule. Dated against 2002-09: prior before 2002-03, [concurrent] 2002-03 to 2003-03. Counts: keyword population 975 unique studies (pattern match), 7,345 with the processing slot filled (slot-filled); 1,391 candidate rows, each given an include or exclude decision. Prior population 35: 31 in the collection and 4 cited by the target from outside it (Potamianos et al. 1998 [[10]](#ref-10) and Adjoudani and Benoît 1996, labelled from the target's description; Rogozan and Deléglise 1998 and Heckmann et al. 2001 (ICASSP), unclassified). Classified 33: appearance 19, shape or contour only 14. DCT front ends 6; selection rule stated 5: highest energy 4, PCA over all coefficients 1, variance 0, relative variance 0, rules compared 0 (confirmed, per-study labels). [Concurrent] included 3 (ICSLP 2002), none with a DCT front end. Keyword check over all main texts for DCT or discrete cosine: 269 files; the earlier matches are exactly the 5 labelled DCT recognizers in the collection; DCT together with highest, largest or maximum variance: 6 files, none an earlier variance-based coefficient selection. Read: [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); state of the art [[3]](#ref-3); [later] example [[11]](#ref-11). Known-item recall 1.0 (4 of 4).
- M12, appearance-vs-shape-feature-comparison-protocol. Inclusion rule: the same population and prior set, each classified decoder labelled by whether it compares appearance (pixel-based) and shape or contour features on the same speakers and recordings; comparisons only cited, appearance-against-appearance comparisons and cross-corpus comparisons do not count. Counts: same keyword population and slot counts as above. Of the 33 classified priors: same-recording comparison 4 (Luettin 1996, Matthews 1998, Wojdeł 2001, Potamianos 1998 as stated by the target), cross-corpus comparison 0, no comparison 29 (confirmed, per-study labels). Read: [[6]](#ref-6), [[12]](#ref-12), [[13]](#ref-13), [[2]](#ref-2); [later] matched comparison [[14]](#ref-14). Known-item recall 1.0 (2 of 2).
- Standing: no earlier result on AVNB-Laurie; same-group video-only WERs on the 30-number task, AVNB-John 22.1% with chroma-key geometry (another speaker) [[2]](#ref-2), AVNB-Laurie 28% (this paper) and, [later], 28.9% on the enlarged Laurie set with a larger test set [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-based video features for audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1925–1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Target. [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
2. <a id="ref-2"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Prior; same group, AVNB-John with chroma-key geometric lip features, 22.1% video-only WER. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)
3. <a id="ref-3"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of image distortions on audio-visual speech recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Later; same group, enlarged AVNB-Laurie, 20 highest-energy DCT coefficients. [later] [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; highest-energy DCT coefficients. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
5. <a id="ref-5"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition.” *Workshop 2000 Final Report, Center for Language and Speech Processing, Johns Hopkins University*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Prior; DCT rows chosen for maximal training-data energy, then LDA and MLLT. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
6. <a id="ref-6"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading using shape, shading and scale.” *Auditory-Visual Speech Processing (AVSP 98)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; ASM shape, AAM and multiscale features compared on AVletters. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-vocabulary audio-visual speech recognition by machines and humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; 24 highest-energy DCT coefficients. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
8. <a id="ref-8"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Prior; 24 highest-energy DCT coefficients. [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
9. <a id="ref-9"></a>Lee, J., Kim, J. “An efficient lipreading method using the symmetry of lip.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-292](https://doi.org/10.21437/Eurospeech.2001-292). Prior; all 256 DCT coefficients reduced by PCA. [wiki: isca-lee01b_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee01b_eurospeech/article.md)
10. <a id="ref-10"></a>Potamianos, G., Graf, H. P., Cosatto, E. “An image transform approach for HMM based automatic lipreading.” *Proceedings of the 1998 International Conference on Image Processing (ICIP 98)*, 1998, 173–177. doi:[10.1109/ICIP.1998.999008](https://doi.org/10.1109/ICIP.1998.999008). Prior; DCT compared with geometric features on video alone, cited by the target.
11. <a id="ref-11"></a>Scanlon, P., Reilly, R., de Chazal, P. “Visual feature analysis for automatic speechreading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/scanlon03_avsp.html> Later; highest-energy transform coefficients. [later] [wiki: isca-scanlon03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon03_avsp/article.md)
12. <a id="ref-12"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; shape and intensity features compared on the same recordings. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
13. <a id="ref-13"></a>Wojdeł, J. C., Rothkrantz, L. J. M. “Using aerial and geometric features in automatic lip-reading.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581). Prior; geometric features with and without colour-filtered teeth and mouth-cavity visibility ('aerial') features, same recordings. [wiki: isca-wojdel01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wojdel01_eurospeech/article.md)
14. <a id="ref-14"></a>Hilder, S., Harvey, R., Theobald, B. “Comparison of human and machine-based lip-reading.” *Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/hilder09_avsp.html> Later; AAM shape-only against shape and appearance features on the same recordings. [later] [wiki: isca-hilder09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hilder09_avsp/article.md)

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
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/visual-dct-coefficient-selection.csv`](../../components/M06/visual-dct-coefficient-selection.csv): M06 topic "visual-dct-coefficient-selection", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 4, 6 read in full)
- [`components/M12/appearance-vs-shape-feature-comparison-protocol.csv`](../../components/M12/appearance-vs-shape-feature-comparison-protocol.csv): M12 topic "appearance-vs-shape-feature-comparison-protocol", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 4, 4 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition in Challenging Environments](../audio-visual-speech-recognition-in-challenging-environments/) (2003). First audio-visual recognizer tested on office-webcam and moving-car video: vision cut babble-noise error in both, but on real car audio its gain was small and inconsistent.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.
- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Problems associated with current area-based visual speech feature extraction techniques](../problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/) (2005). No earlier result on its CUAVE split; 42.74% error on seen speakers trails later unseen-speaker work (17%). Mean removal and the front-end diagnosis came earlier; 'speaker independent' is a mislabel.
- [Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise](../analysis-of-correlation-between-audio-and-visual-speech-features-for-clean-audio-feature-prediction/) (2006). No matched benchmark then or now; predicts formants from face video at about 12.3% error on one speaker with an existing mixture regression, and its broad-over-fine finding repeats Berthommier (2003).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
