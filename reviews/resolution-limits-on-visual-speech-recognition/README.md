# Resolution Limits on Visual Speech Recognition

Helen L. Bear, Richard Harvey, Barry-John Theobald, Yuxuan Lan. ICIP 2014, pp. 1371–1375, 2014. doi: [10.1109/ICIP.2014.7025274](https://doi.org/10.1109/ICIP.2014.7025274); arXiv: [1710.01073](https://arxiv.org/abs/1710.01073)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Two talkers reciting one poem, 1440x1080 video | Recorded speech video |  | ● Standard (Unchanged; corpus recorded by others and newly used here.) |
| M02 Teacher signal | Viseme labels via CMU dictionary and fixed map | Text-derived labels |  | ● Standard (Unchanged; standard viseme map and forced alignment.) |
| M03 Train / calibrate | Talker-dependent AAMs and HMMs | Training on the target talkers |  | ● Standard (Unchanged; group lineage.) |
| M04 Use-time act | Voiced recitation, video only | Voiced speech video |  | ● Standard (Unchanged.) |
| M05 Sensing | 18 resolutions, 1440x1080 to 42x32; shape fixed | One input resolution, of 134 prior | 132 of 134 | ● Standard (Resolution had been compared by block size (2 prior); threshold from one corpus with full-resolution tracking.) |
| M06 Decoding | AAM features, HTK viseme HMMs | AAM or DCT features with HMMs |  | ● Standard (Unchanged; group lineage.) |
| M07 Runtime aids | Unigram or bigram word network | Word grammar or n-gram |  | ● Standard (Unchanged; source of network statistics not stated.) |
| M08 Output | Viseme strings | Word or unit strings |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Transcripts made by listening | Corpus transcripts |  | ● Standard (Unchanged; recitations not word-perfect.) |
| M12 Evaluation | Two talkers, talker-dependent, 5 random line folds, SE bars | Both partitions named (SI 56, SD 34 mentions), of 134 prior | 56 of 134 | ● Standard (Talker-dependent testing with standard errors over overlapping random folds; mention counts settle no single partition.) |
| M13 Hardware & limits | Studio camera, offline | Offline benchmark |  | – Not applicable (Offline study.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, the spatial resolution of the visual input (M05). Its graded sweep read in resting lip pixels is new (0 of 134 prior decoders state lip pixels, Appendix), but resolution had been compared before [[2]](#ref-2), [[3]](#ref-3), so the verdict is standard. The resilience finding holds in [concurrent] CNN [[4]](#ref-4) and [later] HMM work [[5]](#ref-5). The strongest overreach is the abstract's general claim: tracking stays at 1440×1080 (§2), so the sweep degrades appearance under full-resolution tracking, while mouth-region shifts were the most damaging degradation in prior work [[6]](#ref-6). The four-pixel threshold rests on curves for two talkers (Figs. 6–7); the error counts (Table 4) back it for T1, with 6.5% more errors below four pixels, but barely for T2, with 0.4% more<!--calc-->. The evaluation (M12) is standard talker-dependent testing.

## Against the field, component by component

### M05 Sensors: input spatial resolution

**Usual approach:** one input resolution throughout: 132 of 134 prior decoders compare none (Appendix). The two exceptions, from one group, compare pixel-block sizes on speaker-independent digits: three on Tulips1 [[2]](#ref-2), then 5×5 against 10×5 after location-normalised training, 94.8% against 92.7% on Tulips1 and 74.5% against 74.2% on M2VTS [[3]](#ref-3). Video had been degraded by JPEG quality (40 to 2) and mouth-region shifts [[6]](#ref-6). The paper adds 17 down-sampled copies, read against resting lip height.

**State of the art:** a [later] CNN-BLSTM (2017) on 11-word connected digits (multi-speaker split, no language model) rises from 5.07% WER at a 60×60 mouth crop to 8.702% at 16×16, 72% relative<!--calc--> [[7]](#ref-7); on LRS2 and LRS3 (first public 2023-12), gains are marked from 32 to 64 pixels and diminish at 96 [[8]](#ref-8). Neither reports lip pixels; 0 of 719 [later] decoders outside the authors' group match the lip-pixel pattern (mention count, Appendix), so the four-pixel value has no independent test in lip pixels.

Resilience was repeated: mean phoneme rates of 43.15% at 16×16 against 47.91% at 64×64 over six speakers, 10% relative<!--calc-->, with the word-level effect not prominent [[4]](#ref-4), and no significant differences on Spanish VLRF [[5]](#ref-5). The group's [concurrent] companion paper restates the result as fewer than 10 pixels, provided the tracking was perfect [[9]](#ref-9). T1 and T2 start at 26 and 17 resting lip pixels (§4), so T2 reaches four after about a fourfold reduction<!--calc-->. Verdict: standard: resolution had been compared, and the threshold comes from one corpus and fixed tracking.

### M12 Evaluation: talker dependence and spread

**Usual approach:** speaker-independent testing is named by 56, speaker-dependent by 34 and spread or significance by 36 of 134 prior decoders (mention counts, Appendix). The paper trains and tests within each of two talkers, on 42 of 108 lines drawn five times, with error bars of one standard error (§3, Figs. 6–7).

**State of the art:** [later] lip reading reports spread over training runs: LRW (500 words, visual only) top-1 accuracy 93.2 ± 0.1% over three seeds (2024) [[10]](#ref-10).

The authors note that visemes cannot be equally represented in all folds (§3) and put the shape-curve variation within an error bar (§4). Yet five folds of 42 lines need 210 of 108 lines, so test sets overlap and the standard error is over correlated holdouts<!--calc-->. Two talker-dependent models (§3) leave unseen speakers untested. Verdict: standard: 56 against 34 mentions settle no single partition, and 36 of 134 name spread.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Two talkers reciting one poem, 1440x1080 video | Recorded speech video | – | standard |
| M02 Training-only supervision | Viseme labels via CMU dictionary and fixed map | Text-derived labels | – | standard |
| M03 Training and adaptation | Talker-dependent AAMs and HMMs | Training on the target talkers | – | standard |
| M04 Use-time action | Voiced recitation, video only | Voiced speech video | – | standard |
| M05 Sensors | 18 resolutions, 1440x1080 to 42x32; shape fixed | One input resolution, of 134 prior (132) | [[7]](#ref-7) (2017): 5.07% WER at 60x60 vs 8.702% at 16x16 | standard |
| M06 Processing and decoding | AAM features, HTK viseme HMMs | AAM or DCT features with HMMs | – | standard |
| M07 Lexicon and LM | Unigram or bigram word network | Word grammar or n-gram | – | standard |
| M08 Output | Viseme strings | Word or unit strings | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Transcripts made by listening | Corpus transcripts | – | standard |
| M12 Evaluation | Two talkers, talker-dependent, 5 random line folds, SE bars | Both partitions named (SI 56, SD 34 mentions), of 134 prior (56) | [[10]](#ref-10) (2024): LRW (500 words) 93.2 ± 0.1%, 3 seeds | standard |
| M13 Device and cost | Studio camera, offline | Offline benchmark | – | not applicable |

## Where the claims outrun the evidence

- "Resolution need not be that great" (Abstract) holds under full-resolution tracking: shape features are "unaffected by the downsample" (§2). They concede tracking in §5; the abstract does not.
- "Not yet a systematic study" (Abstract) holds for resolution (2 of 134 prior decoders compare it, Appendix), but a graded video-degradation study existed, uncited [[6]](#ref-6).
- "Contrary to common practice" rests on two cited experiments (§5); the companion paper names the belief, "at least a couple of hundred pixels to span the lips" [[9]](#ref-9). High-definition terms appear in 5 of 134 prior decoders (mention count, Appendix): the paper shows the belief unneeded for its task, not that the field required it.
- Table 4 totals rise from 996.4 to 1061.2 errors for T1 but from 866.6 to 870.4 for T2<!--calc-->; the table names no word network and backs T1 but barely T2, so the figures carry the claim for both.
- Negative unigram accuracies are blamed on insertions (§4), yet Table 4, which the authors cite for the accuracies, makes insertions the smallest error class (69.8 against 667.0 deletions for T1 above four pixels); "significantly lower" rests on no test.
- "Appearance never becomes as poor as shape" (§4) compares degraded with undegraded features.

## What the field needs next

- M05: the same sweep with tracking run on the degraded video.
- M05: a modern front end on LRS3 with input size in resting lip pixels, three or more seeds.
- M12: speaker-independent testing with more talkers and a disjoint line partition.

## Questions for the authors

- Which seed drew the folds, and how often does each line fall in a test set?
- Which word network does Table 4 use, and were network statistics estimated from training lines only?
- What are the numeric accuracies per talker and resolution behind Figs. 6 and 7?

## Appendix: literature search

Population (both topics): decoders with camera input and lip reading, VSR or AVSR as task or title, plus decoders whose records lack those terms; perception, neuroimaging, synthesis, enhancement, separation, corpora without decoders and reviews removed; versions merged; target and its 2017 re-posting excluded. 134 prior (first public before 2014-04), 13 [concurrent] (2014-04 to 2015-04), 719 [later], 1 date unresolved; target first public 2014-10.

- M05 / visual-speech-roi-selection (published topic reused, counts appended). Inclusion rule: decoders classified by whether they vary the spatial resolution of the same input as an experimental variable (graded sweep, or two or more input or pixel-block sizes on one task), by other video degradation, and by whether resolution is stated as pixels across the lips; one input size throughout, DCT block sizes over one window, or corpora compared across studies are not designs; mentions are not designs. Counts: slot-filled 7329 unique; pattern match 1108 unique. Dated against 2014-10: resolution comparison 2 of 134 prior, one group [[2]](#ref-2), [[3]](#ref-3), so one fixed resolution in 132 (pattern match); video-degradation mentions 12, designs 2, including [[6]](#ref-6); lip-pixel statements 0; high-definition terms named 5 (mention count); mouth or lip RoI named 111. [Concurrent] 13: resolution comparison 1 [[4]](#ref-4); the group's companion paper restates the target [[9]](#ref-9). [Later] 719: resolution-comparison mentions 32; lip-pixel pattern matches 2, both by the authors' group. Same-group works the target cites for practice and robustness (§1, §5), absent from the population, designs not classified: Bowden et al., SPIE 8546 (2012) and SPIE 8901 (2013); Lan, Theobald and Harvey, ICME 2012. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4), [[9]](#ref-9), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5). Known-item recall 1.0 (published seed set of the topic).
- M12 / lipreading-speaker-dependence-protocol (published topic reused, counts appended). Inclusion rule: the same population classified by the evaluation partition named (speaker-independent, speaker- or talker-dependent, multi-speaker), by spread or significance reporting including error bars, and by named cross-validation folds; mentions count (upper bound). Counts: slot-filled 6960 unique; pattern match 975 unique (published). Dated against 2014-10 over 134 prior: speaker-independent 56, speaker-dependent 34, multi-speaker 27, spread or significance 36, cross-validation 15 (mention counts); [concurrent] 13: speaker-independent 4, speaker-dependent 11, spread 6; [later] 719: speaker-independent 239, spread 257. Read in full: [[10]](#ref-10). Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bear, H. L., Harvey, R., Theobald, B., Lan, Y. “Resolution limits on visual speech recognition.” *2014 IEEE International Conference on Image Processing (ICIP)*, 2014, 1371–1375. doi:[10.1109/ICIP.2014.7025274](https://doi.org/10.1109/ICIP.2014.7025274). arXiv:[1710.01073](https://arxiv.org/abs/1710.01073). Target. [wiki: doi-10.1109-icip.2014.7025274](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icip.2014.7025274/article.md) [wiki: arxiv-1710.01073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01073/article.md)
2. <a id="ref-2"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Prior; deciding prior for M05 (three subsampling block sizes on Tulips1). Not cited by the target. [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
3. <a id="ref-3"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip location normalized training for visual speech recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969–1977. <https://search.ieice.org/bin/summary.php?id=e83-d_11_1969> Prior; deciding prior for M05 (two subsampling block sizes, 5x5 and 10x5 pixels, Tulips1 and M2VTS). Not cited by the target. [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
4. <a id="ref-4"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Audio-visual speech recognition using deep learning.” *Applied Intelligence*, 2015, 42(4), 722–737. doi:[10.1007/s10489-014-0629-7](https://doi.org/10.1007/s10489-014-0629-7). Concurrent; CNN input resolution 16x16 to 64x64 on mouth crops. Published online 2014-12-20. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-using-deep-learning) [wiki: doi-10.1007-s10489-014-0629-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10489-014-0629-7/article.md)
5. <a id="ref-5"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Continuous lipreading based on acoustic temporal alignments.” *EURASIP Journal on Audio, Speech, and Music Processing*, 2024, 2024(25). doi:[10.1186/s13636-024-00345-7](https://doi.org/10.1186/s13636-024-00345-7). Later; ROI resolution and frame rate varied for HMM lipreading on VLRF; cites the target. [later] [wiki: eurasip-2024-25-vitaal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip-2024-25-vitaal/article.md)
6. <a id="ref-6"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of image distortions on audio-visual speech recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2003)*, 2003, 163–168. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior; deciding prior for M05 (white noise, JPEG quality sweep and mouth-region shifts). Not cited by the target. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
7. <a id="ref-7"></a>Koumparoulis, A., Potamianos, G., Mroueh, Y., Rennie, S. J. “Exploring ROI size in deep learning based lipreading.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 64–69. doi:[10.21437/AVSP.2017-13](https://doi.org/10.21437/AVSP.2017-13). Later; CNN-BLSTM WER against mouth-crop resolution, 16x16 to 90x90. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/exploring-roi-size-in-deep-learning-based-lipreading) [wiki: isca-koumparoulis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis17_avsp/article.md)
8. <a id="ref-8"></a>Laux, H., Mededovic, E., Hallawa, A., Martin, L., Peine, A., Schmeink, A. “LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10391–10395. doi:[10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428). arXiv:[2312.09727](https://arxiv.org/abs/2312.09727). Later; LRS2 and LRS3 WER against input video size, 32 to 96 pixels. [later] [wiki: arxiv-2312.09727](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09727/article.md)
9. <a id="ref-9"></a>Bear, H. L., Owen, G., Harvey, R., Theobald, B. “Some observations on computer lip-reading: moving from the dream to the reality.” *Proc. SPIE 9253, Optics and Photonics for Counterterrorism, Crime Fighting, and Defence X*, 2014, 92530G. doi:[10.1117/12.2067464](https://doi.org/10.1117/12.2067464). arXiv:[1710.01084](https://arxiv.org/abs/1710.01084). Concurrent; same group and same recordings; restates the target, which it cites. [concurrent] [wiki: arxiv-1710.01084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01084/article.md)
10. <a id="ref-10"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867–871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; LRW result averaged over three seeds with spread. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)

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
- [`components/M05/visual-speech-roi-selection.csv`](../../components/M05/visual-speech-roi-selection.csv): M05 topic "visual-speech-roi-selection", every candidate paper with its decision (7329 slot-filled, 1108 pattern match, usual design in 133, 8 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.
- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (decoding standard); test-word frames trained the CNN, inflating its PCA comparison (evaluation behind).
- [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/) (2014). Level with the best live result: 96.67-100% on 60 trained silent phrases vs 95-100% from ultrasound in 2011; first with an articulograph, but no trial count and speaker-confounded feature claims.
- [Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions](../robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions/) (2014). No shared benchmark: only this group used its XM2VTS isolated-digit test. The stream weighting repeats the authors' 2007 method, and its 'significant' edge over another dynamic method is untested.
- [Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?](../which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading/) (2014). Below whole-word lip-reading on the same alphabet data (about 42% vs 83-92%); its per-talker visemes help only 2 of 4 talkers, and its 'Lee is best' ranking conflicts with its own table.
- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
