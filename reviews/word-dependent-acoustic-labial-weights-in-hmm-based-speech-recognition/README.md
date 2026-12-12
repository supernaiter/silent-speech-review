# Word-dependent acoustic-labial weights in HMM-based speech recognition

Pierre Jourlin. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes, pp. 69-72, 1997. [ISCA Archive](https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Two speakers reading random four-letter sequences aloud | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Segmented and labelled letter training data | Letter or phone labels with segment boundaries for HMM training |  | ● Standard (Weights scored on fixed labelled segments; their effect on segmentation ignored (Sec. 2.2).) |
| M03 Train / calibrate | One weight per letter model and silence, simplex search minimising training-set segment errors | Automatic or trained weights, of 6 stating a rule | 4 of 6 | ● Standard (No earlier recognizer with a described granularity uses per-unit weights; fitted on the HMM training data; weights within 0.43-0.61 (Table 1); a later study compared per-model and global weights.) |
| M04 Use-time act | Voiced speech, audio and lip parameters | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Microphone at 16 kHz plus chroma-key lip height, width and inner area at 50 Hz | Microphone plus mouth-region video or lip geometry |  | ● Standard (–) |
| M06 Decoding | Synchronous bimodal HMM and product HMM; MFCC plus energy and lip geometry | Weighted multi-stream HMM |  | ● Standard (Product models from the author's earlier asynchrony work (Sec. 3.2).) |
| M07 Runtime aids | 26 French letters plus silence; grammar not stated | Closed small vocabulary |  | ● Standard (Decoding grammar not given (Sec. 3).) |
| M08 Output | Letter sequence | Word or letter |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Two one-speaker French letter corpora (AMIBE speaker PJ, ICP speaker JLS), 70/30 split | Small one-speaker or few-speaker corpora |  | ● Standard (JLS corpus size and test-set sizes not stated (Sec. 3.1).) |
| M12 Evaluation | Letter recognition rate with insertions, clean audio, against audio-only, labial-only and equal weights | Recognition rate, often over SNR with added noise |  | ● Standard (No noise condition, no repeated split, no significance test; the author calls the gain not significant (Sec. 4).) |
| M13 Hardware & limits | Laboratory recording with blue-painted lips; cost not given | Not reported in this era |  | ✕ Not reported (–) |

</details>

## Verdict

No earlier result shares this condition: on two speakers' French connected letters in clean audio, the optimised weights give 79% (speaker PJ) and 93% (speaker JLS) against 78% and 91% audio-only (Table 2) [[1]](#ref-1), relative error reductions of about 5% and 22%, below the 30% that the best parameterization of an earlier one-speaker German spelled-letter recognizer gained from fusion in clean audio [[2]](#ref-2) and the 50% of a [concurrent] system on an ICP-Grenoble French letter corpus (95.4% against 90.8%) [[3]](#ref-3)<!--calc-->. The one changed component, a weight per letter model fitted by simplex search to training-set errors (M03), is standard: 4 of 6 earlier recognizers stating a rule already set weights automatically, none of the 4 with a described granularity gives each unit its own weight (Appendix), and the design shows no effect. Over the same system with equal weights, optimisation adds one point for both PJ systems, about two letters of a test of roughly 240<!--calc-->, and nothing for the JLS product models (93% before and after, Table 2), which contradicts the abstract's claim of an increase "for both speakers and both systems"; the 7-point JLS synchronous gain repairs a fusion 5 points below audio-only<!--calc-->. The author concedes the improvement "is not significant" (Sec. 4), and the weights stay within 0.43-0.61 of their 0.5 start (Table 1), so the paper never tests per-unit against one global weight; a [later] study did, and found model-dependent weights help further [[4]](#ref-4).

## Against the field, component by component

### M03 Training and adaptation: one stream weight per letter, fitted to training errors

**Usual approach:** Of 14 earlier audio-visual recognizers, 6 state a weight rule: 4 set weights automatically, three of them neural networks using output entropy [[2]](#ref-2), whose bias was still set "for each parameterization and noise condition" (footnote 3), and 2 choose weights empirically per condition [[5]](#ref-5) (Appendix). The [concurrent] weighting papers adapt one weight pair to noise [[6]](#ref-6), [[3]](#ref-3). The paper departs by fitting 27 free weights, one per letter and one for silence<!--calc-->, on the training recordings, in clean audio only.

**State of the art:** Fusion is now learned from reliability inputs: a [later] 2022 decision fusion network beats oracle dynamic stream weighting and gives a 51% average relative WER reduction over hybrid audio-only recognition on LRS2 and LRS3 [[7]](#ref-7). A [later] 2000 study compared globally tied and model-dependent weights, both trained discriminatively, on 35 speakers' French digits in noise, and found the model-dependent ones reduce errors further (Sec. 5, Fig. 5) [[4]](#ref-4).

The author credits unit-dependent weighting to an earlier neural-network letter recognizer (Sec. 2.1) [[8]](#ref-8), but Duchnowski et al., from the same group, attribute to that paper the frame-level entropy weights they use [[2]](#ref-2); no earlier recognizer with a described granularity has per-unit weights (Appendix). The HMM version with a training-error criterion is therefore the paper's own, and its argument against maximum likelihood for weights (Sec. 2.1.1) is sound. Its remark that most HMM systems ignored weighting (Sec. 2.1) fits the population: three of the four earlier automatic schemes are neural networks (Appendix). The evidence is thin: as the author acknowledges (Sec. 4), the weights are fitted on the HMM training data, and errors are counted on fixed labelled segments, ignoring segmentation (Sec. 2.2). Verdict: standard. With granularity unknown for 10 of 14 earlier recognizers (Appendix), the design cannot be called ahead, and no result carries it: the gain over equal weights is one point or none for three of four systems.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Two speakers reading random four-letter sequences aloud | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Segmented and labelled letter training data | Letter or phone labels with segment boundaries for HMM training | – | standard |
| M03 Training and adaptation | One weight per letter model and silence, simplex search minimising training-set segment errors | Automatic or trained weights, of 6 stating a rule (4) | – | standard |
| M04 Use-time action | Voiced speech, audio and lip parameters | Voiced speech | – | standard |
| M05 Sensors | Microphone at 16 kHz plus chroma-key lip height, width and inner area at 50 Hz | Microphone plus mouth-region video or lip geometry | – | standard |
| M06 Processing and decoding | Synchronous bimodal HMM and product HMM; MFCC plus energy and lip geometry | Weighted multi-stream HMM | – | standard |
| M07 Lexicon and LM | 26 French letters plus silence; grammar not stated | Closed small vocabulary | – | standard |
| M08 Output | Letter sequence | Word or letter | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Two one-speaker French letter corpora (AMIBE speaker PJ, ICP speaker JLS), 70/30 split | Small one-speaker or few-speaker corpora | – | standard |
| M12 Evaluation | Letter recognition rate with insertions, clean audio, against audio-only, labial-only and equal weights | Recognition rate, often over SNR with added noise | – | standard |
| M13 Device and cost | Laboratory recording with blue-painted lips; cost not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "For both speakers and both systems, the weights optimisation allows us to increase the recognition rate" (Abstract): Table 2 gives 93% for the JLS product models with equal and with optimised weights, and one point for both PJ systems.
- 30% of 200 PJ recordings of four letters is about 240 test letters, so one point is two or three letters<!--calc-->; the JLS size is not stated (Sec. 3.1), and no significance test or second split is reported. The author himself calls the gain not significant and proposes a separate validation set (Sec. 4).

## What the field needs next

- M03: the error-count criterion against discriminative training of per-unit weights [[4]](#ref-4) on a held-out set, in clean connected-letter recognition, where the [later] comparison was not made.
- M03: the word-dependent weights against the [concurrent] SNR-adaptive scheme [[3]](#ref-3) on the shared ICP letter data with one split.

## Questions for the authors

- How many letters do the PJ and JLS test sets contain, and how many recordings does the JLS corpus hold?
- What does a single global weight, fitted by the same simplex criterion, give on both speakers, and does the IEEE SMC version report it?
- Is the JLS corpus the ICP-Grenoble recording set used by Rogozan et al. in the same workshop, and with which split?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only, corpus-only, speaker-recognition and single-modality studies excluded; versions merged by title; every recognizer the target cites added, and every earlier recognizer cited by the two [concurrent] weighting papers [[6]](#ref-6), [[3]](#ref-3); target excluded), dated against 1997-09: prior before 1997-03, [concurrent] 1997-03 to 1998-03, [later] after 1998-03; each labelled for how the stream weights are set and for weight granularity where the source or the target's description states it. Counts: keyword population 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision. Prior population 14: 2 in the collection and 12 outside it (6 from the topic table, the target's refs. 3, 5, 7, 8 and 15, and one recognizer cited by [[3]](#ref-3)). Of the 6 classified (confirmed, per-study labels): automatic or trained 4 (two from their source texts, [[8]](#ref-8) from the description in [[2]](#ref-2), one from a citing description), manually per condition 2 (one from the description in [[3]](#ref-3)); 4 of the 6 that state a rule; 8 unclassified, with no source text and no rule described. Of the automatic 4, three are neural-network recognizers. Weight granularity described for 4: one weight for all units 3, conflicting descriptions 1 ([[8]](#ref-8): unit-dependent per the target, frame-level entropy weights per [[2]](#ref-2)), per recognition unit 0; not stated 10. Same-author priors: the target's refs. 7 and 8, unclassified. [concurrent] included 8, among them [[6]](#ref-6) and [[3]](#ref-3). The author's IEEE SMC 1997 paper, with the same abstract, is merged as a longer version of the target [[9]](#ref-9). Deciding priors read: [[2]](#ref-2), [[5]](#ref-5); [concurrent] read: [[3]](#ref-3); [later] read: [[4]](#ref-4); state of the art: [[7]](#ref-7). Known-item recall 1.0: of 9 earlier audio-visual recognizers cited by the target or the two [concurrent] weighting papers, 1 is in the collection and was found; the 8 outside it were added.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jourlin, P. “Word-dependent acoustic-labial weights in HMM-based speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 69–72. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Target. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
2. <a id="ref-2"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94), Yokohama*, 1994, 547–550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; German spelled letters, one speaker; entropy weights with a per-condition bias. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
3. <a id="ref-3"></a>Rogozan, A., Deléglise, P., Alissali, M. “Adaptive determination of audio and visual weights for automatic speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 61–64. <https://www.isca-archive.org/avsp_1997/rogozan97_avsp.html> Concurrent; SNR-adaptive weights on an ICP-Grenoble French connected-letter corpus. [concurrent] [wiki: isca-rogozan97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rogozan97_avsp/article.md)
4. <a id="ref-4"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023–1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Later; globally tied against model-dependent stream weights, both trained by GPD. [later] [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
5. <a id="ref-5"></a>Matthews, I., Bangham, J. A., Cox, S. “Audiovisual speech recognition using multiscale nonlinear image decomposition.” *4th International Conference on Spoken Language Processing (ICSLP 1996)*, 1996, 38–41. doi:[10.21437/ICSLP.1996-10](https://doi.org/10.21437/ICSLP.1996-10). Prior; one global weighting swept per SNR. [wiki: isca-matthews96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews96_icslp/article.md)
6. <a id="ref-6"></a>Cox, S., Matthews, I., Bangham, A. “Combining noise compensation with visual information in speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 53–56. <https://www.isca-archive.org/avsp_1997/cox97_avsp.html> Concurrent; entropy-derived confidence weight per SNR. [concurrent] [wiki: isca-cox97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox97_avsp/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
8. <a id="ref-8"></a>Bregler, C., Hild, H., Manke, S., Waibel, A. “Improving connected letter recognition by lipreading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 1993)*, 1993, 1, 557–560. doi:[10.1109/ICASSP.1993.319179](https://doi.org/10.1109/ICASSP.1993.319179). Prior; target ref. 3; unit-dependent weighting in a neural-network recognizer, as the target describes it.
9. <a id="ref-9"></a>Jourlin, P. “Estimating acoustic-labial weights in connected speech recognition systems based on HMM.” *IEEE International Conference on Systems, Man, and Cybernetics (SMC 1997)*, 1997, 168–173. doi:[10.1109/ICSMC.1997.625743](https://doi.org/10.1109/ICSMC.1997.625743). Longer version of the target (IEEE SMC 1997, same abstract); merged. [concurrent]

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
- [`components/M03/avsr-stream-weight-setting.csv`](../../components/M03/avsr-stream-weight-setting.csv): M03 topic "avsr-stream-weight-setting", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 15, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Continuous Speech Recognition Using Articulatory Data](../continuous-speech-recognition-using-articulatory-data/) (2000). First continuous-sentence recognizer helped by measured tongue, velum and palate data (about 6% fewer errors); later work on its corpus cut errors 25%. Crude PCA fusion understates the gain.
- [Speech Recognition Using EMG; Mime Speech Recognition](../speech-recognition-using-emg-mime-speech-recognition/) (2003). Highest five-vowel EMG accuracy of its day (above 95% on silent Japanese vowels) but not on a shared measure with the 1985 system, and matched later; noise and full-recognition claims are untested.
- [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../adaptation-for-soft-whisper-recognition-using-a-throat-microphone/) (2004). Paired-channel training data and stacked adaptation are standard; the evaluation is behind: quiet room only, about 420 test words, recipe chosen on test.
- [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../session-independent-non-audible-speech-recognition-using-surface-electromyography/) (2005). Held-out-session sEMG testing with session pooling and adaptation is ahead for its time; the audible vs non-audible test is new but confounded with recording block.
- [Automatic Speech Recognition Experiments with Articulatory Data](../automatic-speech-recognition-experiments-with-articulatory-data/) (2006). First articulatory-only recognizer level with acoustics on a MOCHA speaker (29.9% vs 30.0% phone error; the earlier system trailed by 10-12 points); its claimed lead needs the microphone's energy.
- [Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography](../sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography/) (2006). First recognizer of silently mouthed words absent from training: 62.4% on 16 unseen words, two speakers. Its ranking of phones over syllables rests on a 0.5-point gap.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
