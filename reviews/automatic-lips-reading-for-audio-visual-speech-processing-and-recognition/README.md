# Automatic Lips Reading for Audio-Visual Speech Processing and Recognition

Josef Chaloupka. Interspeech 2004 - ICSLP, Jeju Island, Korea, 2004. [doi:10.21437/Interspeech.2004-428](https://doi.org/10.21437/Interspeech.2004-428)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Isolated words spoken aloud to a camera, recorded in advance | Voiced speech of a recorded corpus |  | ● Standard |
| M02 Teacher signal | Word labels from the dictionary | Word labels from the prompt |  | ● Standard |
| M03 Train / calibrate | One whole-word HMM per word trained on 10 speakers; no adaptation | Whole-word or phone HMMs trained per corpus |  | ● Standard |
| M04 Use-time act | 10 isolated words; word list and language not stated | Small closed vocabulary of isolated words, digits or letters |  | ● Standard |
| M05 Sensing | One frontal colour camera, 320 x 240 pixels, 30 frames per second | One frontal camera at 25 to 30 frames per second |  | ● Standard |
| M06 Decoding | Skin-colour face mask, lip threshold from a two-Gaussian histogram fit; lip height, width and their differences (4 per frame); 6-state word HMMs | Appearance information in the visual features, alone or with lip shape | 33 of 43 | ▼ Behind |
| M07 Runtime aids | None (closed-set word models) | None for isolated-word lip reading |  | – Not applicable |
| M08 Output | One of 10 words | Word class |  | ● Standard |
| M09 Confirmation | None (offline test) | None |  | – Not applicable |
| M10 Correction | None (offline test) | None |  | – Not applicable |
| M11 Eval reference | Dictionary word as reference; manually marked lip pixels for the detection test | Prompted word as reference |  | ● Standard |
| M12 Evaluation | 5 unseen test speakers, one recognition rate; lip detection on 50 pictures scored against manual lip pixels, no false-alarm count | Speaker-dependent or leave-one-speaker-out tests, one rate per condition |  | ● Standard |
| M13 Hardware & limits | Feature extraction response of hundreds of milliseconds on a desktop PC; no audio-visual system timed | Offline; timing rarely reported |  | ● Standard |

</details>

## Verdict

The paper has no shared measure: its 53.8% word rate on its own 10-word corpus with 5 unseen test speakers (§3) [[1]](#ref-1) sits below the nearest earlier matched design, 74.5% on the ten M2VTS digits with 37 speakers left out one at a time [[2]](#ref-2), and below 91.7% on the four Tulips1 digits [[3]](#ref-3); no later result uses its corpus. The one changed component, the visual front end (M06), is behind: its colour-based localisation had precedent, and the four lip-geometry values it keeps leave out the appearance information that 33 of 43 earlier lip readers used (Appendix), which beat shape alone in every matched Tulips1 comparison [[4]](#ref-4), [[3]](#ref-3). The conclusion that visual speech alone is "a very poor carrier of information for robust speech recognition" (§3) describes this feature set, which the author himself calls unsatisfactory (§4), more than lip video. The claims of fast, robust, real-time operation (§4) rest on a bright-skin colour model (§2), a lip-detection score with no false-alarm count (§3) and no timed audio-visual recogniser.

## Against the field, component by component

### M06 Processing: colour lip segmentation and lip-geometry features

**Usual approach:** of 43 earlier lip-reading recognisers with source text, 33 feed appearance information to the recogniser (pixel transforms, or intensity sampled inside a lip-shape model) and 9 use lip geometry or contour measures only (Appendix). Both decoders the target cites use more: geometric plus intensity features (Sec. 3) [[5]](#ref-5), and width, height, ratio and area plus contour Fourier descriptors (Sec. 2.2) [[6]](#ref-6). The target keeps height and width with their differences, 4 parameters per frame (§3). Its localisation had precedent: a Gaussian skin-colour face model (Sec. 2) [[7]](#ref-7), which the target says is the most frequent kind of skin model (§2), and a textbook two-Gaussian histogram threshold for the lips (§3).

**State of the art:** no later result uses this corpus or a matched one. The nearest later result, on another corpus, is the author's own 2008 system [later]: 79% visual-only on 20 Czech commands, trained on 25 speakers and tested on 5 others, with DCT features, which he reports beat shape features in his intervening study (Sec. 2.2, 6) [[8]](#ref-8). With twice the vocabulary and 2.5 times the training speakers, that gap is not a clean front-end effect<!--calc-->.

The nearest matched prior is Vanegas et al.: 10 digits, unseen speakers, grey-level pixel features, 74.5% (Abstract) [[2]](#ref-2); its lip region was centred by eye (Sec. 4.1). On Tulips1, Luettin et al. found shape alone at 83.33% and 81.25% against 86.46% and 90.62% for shape plus intensity (Table 1), with intensity alone "slightly higher" than shape (Sec. 8) [[4]](#ref-4); Movellan and Mineiro report 85.4% for shape alone and 91.7% with intensity under the same protocol (Table 1) [[3]](#ref-3). Heckmann et al. found chroma-keyed geometric features ahead of DCT on coloured lips (22.1% against 28.1% WER) but warn that on natural lips "the extraction of geometric features is quite delicate" (Sec. 5) [[9]](#ref-9), the target's setting.

Verdict: behind, against the best comparable work: adding appearance to shape raised accuracy in both matched comparisons read, and the target keeps fewer shape values than either shape set. The paper's contribution is a cheap localisation pipeline; its recogniser is not evidence for it.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Isolated words spoken aloud to a camera, recorded in advance | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Word labels from the dictionary | Word labels from the prompt | – | standard |
| M03 Training and adaptation | One whole-word HMM per word trained on 10 speakers; no adaptation | Whole-word or phone HMMs trained per corpus | – | standard |
| M04 Use-time action | 10 isolated words; word list and language not stated | Small closed vocabulary of isolated words, digits or letters | – | standard |
| M05 Sensors | One frontal colour camera, 320 x 240 pixels, 30 frames per second | One frontal camera at 25 to 30 frames per second | – | standard |
| M06 Processing and decoding | Skin-colour face mask, lip threshold from a two-Gaussian histogram fit; lip height, width and their differences (4 per frame); 6-state word HMMs | Appearance information in the visual features, alone or with lip shape (33) | – | behind |
| M07 Lexicon and LM | None (closed-set word models) | None for isolated-word lip reading | – | not applicable |
| M08 Output | One of 10 words | Word class | – | standard |
| M09 Confirmation | None (offline test) | None | – | not applicable |
| M10 Correction | None (offline test) | None | – | not applicable |
| M11 Reference construction | Dictionary word as reference; manually marked lip pixels for the detection test | Prompted word as reference | – | standard |
| M12 Evaluation | 5 unseen test speakers, one recognition rate; lip detection on 50 pictures scored against manual lip pixels, no false-alarm count | Speaker-dependent or leave-one-speaker-out tests, one rate per condition | – | standard |
| M13 Device and cost | Feature extraction response of hundreds of milliseconds on a desktop PC; no audio-visual system timed | Offline; timing rarely reported | – | standard |

## Where the claims outrun the evidence

- **"Very poor carrier of information" (§3).** Chance with 10 words is 10%<!--calc-->. The author draws the conclusion from his own test and from Wiggers et al. (§3); the low rate follows from 4 geometric parameters, which he concedes are not satisfactory (§4).
- **"Very fast, simple and robust" (§4).** The skin model covers only "bright" skin (§2), the lip stage assumes closed lips in the first frames (§3) and one speaker per picture (§2); lighting, skin tone and several faces are not tested.
- **Lip detection at 91.4% (§3).** The score reads as the share of manually marked lip pixels the method found (§3, §4); no count of falsely marked pixels is given, so an over-wide mask could score well. It is not linked to the recognition test.
- **Real time (§4).** Only parameter extraction is timed; no audio-visual result is reported.

## What the field needs next

- M06: lip height and width against DCT or shape-plus-intensity features on the same 15 speakers; the author's later comparison used another corpus [[8]](#ref-8).
- M06: lip segmentation scored by precision and recall against manual masks across skin tones and lighting (§2).
- M12: per-speaker rates and a confusion matrix for the 5 test speakers.

## Questions for the authors

- Which 10 words were used, in which language, and how many test tokens per word and speaker?
- Did the 50 pictures for the skin model, the 50 pictures for the lip-detection test and the 15 recognition speakers overlap?
- How many pixels outside the manual lip masks did the method mark?
- What were the audio-only and audio-visual rates on the same words?

## Appendix: literature search

**M06 word-lipreading-visual-front-end-pre-lrw.** Inclusion rule: machine lip-reading recognisers (visual-only or audio-visual) that report a recognition result from lip or face video, first public before 2004-04, taken from the 371 candidates of this topic table re-dated against the target's 2004-10 first-public month, plus 16 earlier recognisers in the collection that the table's keyword filter missed, plus every work the target cites; versions merged by real title. Each prior recogniser is labelled by the visual features that enter its recogniser as its main text states: lip geometry or contour measures only; appearance information (pixel transforms such as DCT, PCA, LDA, wavelets or sieves, or intensity sampled inside a shape model, alone, combined with shape, or compared with geometric features); or lip motion only. Perception, speaker identification, enhancement, separation, tracking-only and corpus-only papers are excluded; recognisers cited without source text are unclassified.

- Counts (unique studies): 7,345 slot-filled in the whole collection; 371 keyword-matched candidates in the topic table; 400 candidates after additions, each with a decision.
- Dated population: 45 prior recognisers (43 with source text, 2 unclassified), 6 [concurrent], 235 excluded. Window: prior before 2004-04; [concurrent] 2004-04 to 2005-04; [later] after 2005-04.
- Design labels (prior, confirmed): appearance information 33; lip geometry or contour measures only 9; optical flow only 1; unclassified 2. The appearance class includes scalar intensity or cavity measures; counting its three boundary cases (Wojdel and Rothkrantz 2001, Czap 2000, Wiggers et al. 2002) as geometry gives 30 of 43.
- Usual design: appearance information in the visual features, 33 of 43 (confirmed); examples [[4]](#ref-4), [[5]](#ref-5).
- Same-author earlier recognisers in the collection: 0.
- Papers read: the target [[1]](#ref-1); priors [[2]](#ref-2) (Abstract, Sec. 4), [[3]](#ref-3) (Sec. 4, Table 1), [[4]](#ref-4) (Sec. 6-8, Table 1), [[6]](#ref-6) (Sec. 2.2, 4), [[10]](#ref-10) (Abstract, Sec. 5), [[9]](#ref-9) (Sec. 5), [[7]](#ref-7) (Sec. 2), [[5]](#ref-5) (Sec. 3); [later] [[8]](#ref-8) (Sec. 2.2, 6).
- State of the art: no later result on this corpus or a matched one; nearest earlier matched result 74.5% on the ten M2VTS digits [[2]](#ref-2); nearest later result, on another corpus, 79% from the same laboratory [[8]](#ref-8).
- Known-item recall: 2 of 2 recognisers the target cites (refs. 5 and 6), recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chaloupka, J. “Automatic Lips Reading for Audio-Visual Speech Processing and Recognition.” *Interspeech 2004 - ICSLP, 8th International Conference on Spoken Language Processing*, 2004. doi:[10.21437/Interspeech.2004-428](https://doi.org/10.21437/Interspeech.2004-428). Target; Interspeech 2004 - ICSLP, Jeju Island, Korea, 4-8 October 2004. [wiki: isca-chaloupka04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chaloupka04-interspeech/article.md) [wiki: isca-chaloupka04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chaloupka04_interspeech/article.md)
2. <a id="ref-2"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip Location Normalized Training for Visual Speech Recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969-1977. <https://nitech.repo.nii.ac.jp/record/4893/files/E83-D_1969.pdf> Prior; ten M2VTS digits, 37 speakers, leave-one-speaker-out, grey-level pixel features. [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
3. <a id="ref-3"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 99)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Prior; Tulips1, leave-one-speaker-out, shape-only and shape-plus-intensity results. [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md) [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md)
4. <a id="ref-4"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Fourth International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; Tulips1, four digits, 12 subjects, leave-one-speaker-out; shape and intensity features. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
5. <a id="ref-5"></a>Wiggers, P., Wojdel, J. C., Rothkrantz, L. J. M. “Medium Vocabulary Continuous Audio-Visual Speech Recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002. doi:[10.21437/ICSLP.2002-433](https://doi.org/10.21437/ICSLP.2002-433). Prior; target ref. 6; geometric and intensity features of the mouth. [wiki: isca-wiggers02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wiggers02_icslp/article.md)
6. <a id="ref-6"></a>Gurbuz, S., Patterson, E. K., Tufekci, Z., Gowdy, J. N. “Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-308](https://doi.org/10.21437/Eurospeech.2001-308). Prior; target ref. 5; colour lip segmentation, oral-cavity measures and Fourier descriptors, one speaker. [wiki: isca-gurbuz01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gurbuz01_eurospeech/article.md)
7. <a id="ref-7"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 97)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; Gaussian skin-colour face tracker before lip reading. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
8. <a id="ref-8"></a>Chaloupka, J., Nouza, J., Zdansky, J. “Audio-Visual Voice Command Recognition in Noisy Conditions.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/chaloupka08_avsp.html> Later; same first author; 20 Czech voice commands, 25 training and 5 test speakers, DCT features. [later] [wiki: isca-chaloupka08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chaloupka08_avsp/article.md)
9. <a id="ref-9"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-based video features for audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Prior; compares DCT features with chroma-keyed geometric lip features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dct-based-video-features-for-audio-visual-speech-recognition) [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
10. <a id="ref-10"></a>Lee, J., Kim, J. “An Efficient Lipreading Method Using the Symmetry of Lip.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-292](https://doi.org/10.21437/Eurospeech.2001-292). Prior; 22 Korean words, DCT and PCA features, test on re-recorded training speakers. [wiki: isca-lee01b_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee01b_eurospeech/article.md)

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


## More reviews in Lip & face video

- [A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition](../a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition/) (2005). No shared benchmark: tested only on the authors' ten-speaker digit set. Per-frame choice among audio, video and joint streams echoes earlier multi-stream rules; compared only with fixed weights.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Problems associated with current area-based visual speech feature extraction techniques](../problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/) (2005). No earlier result on its CUAVE split; 42.74% error on seen speakers trails later unseen-speaker work (17%). Mean removal and the front-end diagnosis came earlier; 'speaker independent' is a mislabel.
- [Audio-Visual Speech Recognition in Challenging Environments](../audio-visual-speech-recognition-in-challenging-environments/) (2003). First audio-visual recognizer tested on office-webcam and moving-car video: vision cut babble-noise error in both, but on real car audio its gain was small and inconsistent.
- [Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images](../audio-visual-speech-recognition-using-lip-movement-extracted-from-side-face-images/) (2003). First reported speech recognition from a side camera on the lips, as a phone would see them; it beat audio alone in noise, but no frontal camera or hand-held phone was ever tested.
- [Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise](../analysis-of-correlation-between-audio-and-visual-speech-features-for-clean-audio-feature-prediction/) (2006). No matched benchmark then or now; predicts formants from face video at about 12.3% error on one speaker with an existing mixture regression, and its broad-over-fine finding repeats Berthommier (2003).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
