# Inner Lips Parameter Estimation based on Adaptive Ellipse Model

Li Liu, Gang Feng, Denis Beautemps. AVSP 2017, Stockholm, 2017. DOI: [10.21437/AVSP.2017-15](https://doi.org/10.21437/AVSP.2017-15)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 50 French words, first repetition; about 1,500 phonemes for recognition | Isolated words or tokens |  | ● Standard (Small word set, as in the earlier cued speech recognisers.) |
| M02 Teacher signal | Phoneme boundaries from audio forced alignment | Audio-derived phonetic segmentation |  | ● Standard (Same practice as the group's earlier recognisers.) |
| M03 Train / calibrate | PCA and HMM-GMM training; hand-set thresholds and scale factor | PCA or contour features with HMM training |  | ● Standard (Thresholds and scale factor set on the evaluation frames (Sec. 3).) |
| M04 Use-time act | Three speakers reading words, one of them cueing | One or two cuers |  | ● Standard (Two of the three speakers do not cue.) |
| M05 Sensing | RGB video, 50 fps, lips unpainted | Video of painted lips |  | ● Standard (The change from painted lips is credited under processing.) |
| M06 Decoding | Colour thresholds and an expanding ellipse give inner-lip width and height; PCA on the lip region with the ellipse painted in | Lip contour parameters from blue-painted lips | 5 of 5 | ● Standard (Unpainted-lip A and B estimation shown earlier (2010) and concurrently by the same group with lower B error.) |
| M07 Runtime aids | Not stated | Phoneme recognition without language model |  | ✕ Not reported (Phone grammar for the 34-phoneme test not given.) |
| M08 Output | Inner-lip width and height in mm; 34 phoneme labels | Phoneme or syllable labels |  | ● Standard (The parameters are not fed to the recogniser directly.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | One expert's manual inner-lip landmarks | Manual or marker-derived contours |  | ● Standard (No second annotator or agreement figure.) |
| M12 Evaluation | Error mean and SD per speaker; no held-out frames; recognition split and interval not given | Held-out frames or partitions |  | ● Standard (No held-out frames; the 2.2-point recognition gap has no split or interval.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No runtime or hardware cost.) |

</details>

## Verdict

At publication no earlier result shared the paper's measure: its error SD of 3.37 mm for inner-lip width A and 0.84 mm for height B over 4,693 frames of three speakers [[1]](#ref-1) can only be set against one speaker's 1.22 mm held-out RMSE for B from a speaker-trained regression [[2]](#ref-2)<!--calc-->; today the matched figure is the same group's [concurrent] CLNF-plus-template tracker, 0.5 mm for B on the first repetition of the same three speakers [[3]](#ref-3)<!--calc-->, so the ellipse is behind its own group on B. The visual front end departs from all 5 earlier cued speech recognisers, which used blue-painted lips (Appendix), but it is standard: B estimation from unpainted lips was shown before [[2]](#ref-2) and alongside it [[4]](#ref-4), and ellipse axes from image moments as lip features go back to [[5]](#ref-5). What holds is the comparison with the plain CLNF tracker on the same frames, where the error SD falls from 8.55 to 3.37 mm for A and from 1.99 to 0.84 mm for B (Tables 1-2). The recognition test, 62.0% against 59.8% phoneme accuracy with no split or interval (Table 3), does not "confirm the high precision" of A and B, and "far superior performance" rests on a one-sentence 1998 result [[6]](#ref-6) while the group's own B result [[4]](#ref-4) is called "comparable" with no number (Sec. 4).

## Against the field, component by component

### M06 Visual front end: lip parameters without paint

**Usual approach:** All 5 earlier cued speech recognisers took lip contour parameters from lips painted blue [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11) (target Sec. 1 for the last). The paper drops the paint and fits an expanding ellipse to the colour-segmented mouth opening.

**State of the art:** The best matched figure (2017) is the same group's [concurrent] CLNF tracker corrected by a hybrid dynamic template: a total B RMSE of one pixel, 0.05 cm, on 4,800 frames of the same three speakers' first repetition, against four pixels for plain CLNF [[3]](#ref-3). The ellipse's 0.84 mm is about 0.34 mm worse<!--calc-->. A is corrected there only on 927 round-lip frames, so it has no matched comparator. None of the later cued speech recognisers reports A or B (Appendix); the group's next recogniser [[12]](#ref-12) fed 64 by 64 grey-scale lip crops to a CNN.

The paper's "state of the art" is a tracker scored on 90 frames of one sentence, mean error 3.5 mm and SD 4.5 mm for inner width [[6]](#ref-6), numbered 34 in Sec. 1 and 5 in Sec. 4. The prior [[2]](#ref-2), from the same laboratory, estimated A and B from unpainted lips of one speaker by a regression fitted on that speaker (a blue mark between the eyebrows located the lip region): B 1.22 mm on held-out frames, A 2.9-3.0 mm on fitting frames only<!--calc-->. It is not cited, nor is [[5]](#ref-5), whose second-order-moment ellipse the initial ellipse (Eqs. 2-3) reproduces.

The margin over plain CLNF (Tables 1-2) is the paper's strongest evidence, but the scale factor and thresholds were set on these frames while CLNF was used as is; its mean error of 13.02 mm for A shows its inner-lip points mark a different width from the expert's contour, a bias one calibration constant would remove.

Verdict: standard. Dropping the paint is real progress, but unpainted-lip B estimation existed before [[2]](#ref-2), the group's concurrent tracker is more accurate on B [[3]](#ref-3), and the recognition test does not show that the ellipse helps.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 French words, first repetition; about 1,500 phonemes for recognition | Isolated words or tokens | – | standard |
| M02 Training-only supervision | Phoneme boundaries from audio forced alignment | Audio-derived phonetic segmentation | – | standard |
| M03 Training and adaptation | PCA and HMM-GMM training; hand-set thresholds and scale factor | PCA or contour features with HMM training | – | standard |
| M04 Use-time action | Three speakers reading words, one of them cueing | One or two cuers | – | standard |
| M05 Sensors | RGB video, 50 fps, lips unpainted | Video of painted lips | – | standard |
| M06 Processing and decoding | Colour thresholds and an expanding ellipse give inner-lip width and height; PCA on the lip region with the ellipse painted in | Lip contour parameters from blue-painted lips (5) | 0.5 mm B RMSE, same three speakers, same group, no recogniser [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Not stated | Phoneme recognition without language model | – | not reported |
| M08 Output | Inner-lip width and height in mm; 34 phoneme labels | Phoneme or syllable labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | One expert's manual inner-lip landmarks | Manual or marker-derived contours | – | standard |
| M12 Evaluation | Error mean and SD per speaker; no held-out frames; recognition split and interval not given | Held-out frames or partitions | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "This confirms the high precision of the estimated A and B parameters" (Sec. 4), and Sec. 5 says recognition "confirms the superior performance", while the abstract calls the same result "comparable" to raw lips. The features are PCA on the lip image with a white ellipse pasted in (Fig. 11), so A and B are not isolated; the 2.2-point gain on about 1,500 phonemes is about 1.2 standard errors of a difference of two independent proportions<!--calc-->, and the split and speakers are not stated (Sec. 4).
- No frame or speaker is held out (Secs. 2-4): the scale factor 0.87 was chosen to fit the ground truth (Sec. 3.3.2), and the thresholds vary per subject, as the authors concede (Sec. 3.1).
- Hand occlusion motivates the method (Sec. 1), yet no error is given for occluded frames; [[2]](#ref-2) reported 1.41 against 1.22 mm for B with and without fingers near the mouth<!--calc-->.

The authors label their figures "RMSE (std)" (Sec. 4); including the mean error changes the totals little, but speaker 1's B rises from 1.03 to 1.14 mm (Table 2)<!--calc-->.

## What the field needs next

- M06: score the ellipse, the template-corrected CLNF of [[3]](#ref-3) and the regression of [[2]](#ref-2) on held-out speakers of one corpus, with occluded frames reported separately.
- M06 and M12: feed the two parameters themselves to the recogniser beside lip crops, with the hand stream, on a stated split with an interval for the difference.
- M11: a second annotator on a subset, to measure inter-expert agreement.

## Questions for the authors

- Were the thresholds and the scale factor chosen on the scored frames, and with which per-speaker values?
- Which speakers, words, split and phone grammar did the 34-phoneme test use?
- What B error did the template method of reference 18 give on these frames, and why are [[2]](#ref-2) and that method not compared?

## Appendix: literature search

M06, topic cued-speech-visual-input-region. Inclusion rule: automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables or words) first public before 2017-02, classified by the visual region their streams read; a lips-only phoneme recogniser on cued speech recordings counts, so the target is a member; lip-parameter estimators without a recogniser [[2]](#ref-2) and generic lip models [[6]](#ref-6), [[5]](#ref-5) are comparators excluded from the count; versions count once; the target's reference list was checked for recognisers (the recogniser cited as its reference 1 [[11]](#ref-11) is counted without source text; its lips were painted, target Sec. 1; the same group's concurrent B estimators [[4]](#ref-4), [[3]](#ref-3) have no recogniser and are comparators). Counts: slot filled 7,345 unique studies scanned, keyword matches 44 unique studies naming cued speech; filtered population before 2017-02: 5 unique studies, 1 of them without source text. Usual design: lip contour parameters from blue-painted lips, 5 of 5 (confirmed, unique studies). Read at the matching passage: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10); read in full: [[2]](#ref-2), [[6]](#ref-6); abstract and feature section: [[5]](#ref-5); results sections: [[3]](#ref-3) [concurrent]; later: [[12]](#ref-12). Later recognisers in the topic table: lip or hand crops 8, landmark coordinates 3, geometric lip parameters from unpainted lips none<!--calc-->. Known-item recall: 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, L., Feng, G., Beautemps, D. “Inner Lips Parameter Estimation based on Adaptive Ellipse Model.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 78-83. doi:[10.21437/AVSP.2017-15](https://doi.org/10.21437/AVSP.2017-15). [wiki: isca-liu17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu17_avsp/article.md)
2. <a id="ref-2"></a>Ming, Z., Beautemps, D., Feng, G., Schmerber, S. “Estimation of Speech Lip Features from Discrete Cosinus Transform.” *Interspeech 2010*, 2010, 1612-1615. doi:[10.21437/Interspeech.2010-467](https://doi.org/10.21437/Interspeech.2010-467). [wiki: isca-ming10b_dctlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ming10b_dctlip/article.md)
3. <a id="ref-3"></a>Liu, L., Feng, G., Beautemps, D. “Inner lips feature extraction based on CLNF with hybrid dynamic template for Cued Speech.” *EURASIP Journal on Image and Video Processing*, 2017, 2017, 88. doi:[10.1186/s13640-017-0233-y](https://doi.org/10.1186/s13640-017-0233-y). [concurrent]
4. <a id="ref-4"></a>Liu, L., Feng, G., Beautemps, D. “Automatic dynamic template tracking of inner lips based on CLNF.” *2017 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 5130-5134. doi:[10.1109/ICASSP.2017.7953134](https://doi.org/10.1109/ICASSP.2017.7953134). [concurrent]
5. <a id="ref-5"></a>Czap, L. “Lip representation by image ellipse.” *Proc. ICSLP 2000*, 2000. doi:[10.21437/ICSLP.2000-759](https://doi.org/10.21437/ICSLP.2000-759). [wiki: isca-czap00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-czap00_icslp/article.md)
6. <a id="ref-6"></a>Revéret, L., Benoît, C. “A New 3D Lip Model for Analysis and Synthesis of Lip Motion in Speech Production.” *Proc. AVSP 1998*, 1998. <https://www.isca-archive.org/avsp_1998/reveret98_avsp.html> [wiki: avsp-reveret98-3dlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp-reveret98-3dlip/article.md)
7. <a id="ref-7"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Characterization of Cued Speech Vowels from the Inner Lip Contour.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-309](https://doi.org/10.21437/Interspeech.2006-309). [wiki: isca-aboutabit06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit06_interspeech/article.md)
8. <a id="ref-8"></a>Aboutabit, N., Beautemps, D., Clarke, J., Besacier, L. “A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case.” *Interspeech 2007*, 2007, 646-649. doi:[10.21437/Interspeech.2007-280](https://doi.org/10.21437/Interspeech.2007-280). [wiki: isca-aboutabit07-cued](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07-cued/article.md) [wiki: isca-aboutabit07_cuedcv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07_cuedcv/article.md) [wiki: isca-aboutabit07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07_interspeech/article.md)
9. <a id="ref-9"></a>Aboutabit, N., Beautemps, D., Mathieu, O., Besacier, L. “Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context.” *Interspeech 2008*, 2008, 2843-2846. doi:[10.21437/Interspeech.2008-694](https://doi.org/10.21437/Interspeech.2008-694). [wiki: isca-aboutabit08_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedspeech/article.md) [wiki: isca-aboutabit08_cuedvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedvowel/article.md)
10. <a id="ref-10"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
11. <a id="ref-11"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech automatic recognition in normal-hearing and deaf subjects.” *Speech Communication*, 2010, 52(6), 504-512. doi:[10.1016/j.specom.2010.03.001](https://doi.org/10.1016/j.specom.2010.03.001).
12. <a id="ref-12"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [later] [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md) [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md)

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
- [`components/M06/cued-speech-visual-input-region.csv`](../../components/M06/cued-speech-visual-input-region.csv): M06 topic "cued-speech-visual-input-region", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 15, 6 read in full)


## More reviews in Lip & face video

- [Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading](../automatic-viseme-vocabulary-construction-to-enhance-continuous-lip-reading/) (2017). No shared benchmark: 23% word recognition on its own Spanish split. Its automatic viseme vocabulary repeats a 2015 confusion-merging method, and the word scores have no stated lexicon.
- [Combining Multiple Views for Visual Speech Recognition](../combining-multiple-views-for-visual-speech-recognition/) (2017). Below the best when published: 83.3% of OuluVS2 phrases with fused camera views, against 86.4% from one view before and 96.8% today. Its word-level scores contradict their own definitions.
- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM, which became the field default, and per-step training are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units and DNN-HMM are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [End-To-End Visual Speech Recognition With LSTMs](../end-to-end-visual-speech-recognition-with-lstms/) (2017). Top result on the standard CUAVE speaker split (78.6% vs 68.7%) and first on the OuluVS2 12-speaker split; the large gain from its difference-image stream rests on one run per setting.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
