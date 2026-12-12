# Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition

Wang, J., Hahm, S., Mau, T. · Proceedings of SLPAT 2015, 6th Workshop on Speech and Language Processing for Assistive Technologies, 79-85 · 2015 · [doi:10.18653/v1/W15-5114](https://doi.org/10.18653/v1/W15-5114)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 460 read TIMIT sentences per speaker, MOCHA-TIMIT | Prompted read sentences |  | ● Standard (Corpus recordings (§2.1).) |
| M02 Teacher signal | Corpus phone transcriptions, flat-start training | Transcript labels |  | ● Standard (Breath merged with silence (§2.3).) |
| M03 Train / calibrate | Speaker-dependent models, 2 speakers, 5-fold jackknife | Speaker-dependent training |  | ● Standard (Speaker-independent tests left to future work (§4).) |
| M04 Use-time act | Audible read speech; articulation decoded without audio | Audible articulation in laboratory recordings |  | ● Standard (Called silent recognition; all speech audible (§2.1).) |
| M05 Sensing | Carstens EMA, 8 coils; single coils, pairs and supersets of {TT, TD, UL, LL} compared | No sensor-subset comparison (of 15 earlier decoders) | 12 of 15 | ● Standard (Subsets compared on the same corpus in 2010 (Newman et al.).) |
| M06 Decoding | Monophone GMM-HMM and RBM-pretrained DNN-HMM (1-6 hidden layers), Kaldi | HMM phone recognizer |  | ● Standard (DNN depth is the best of six settings (§2.3).) |
| M07 Runtime aids | Phoneme bigram over 44 phonemes from the corpus label files | Phone bigram |  | ✕ Not reported (Test-fold transcriptions in the bigram not ruled out (§2.3).) |
| M08 Output | Phoneme sequence | Phone string |  | ● Standard (Scored as PER (§2.3).) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline corpus study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline corpus study.) |
| M11 Eval reference | MOCHA-TIMIT phone labels as reference | Corpus phone labels |  | ● Standard (Same labels as earlier MOCHA recognizers.) |
| M12 Evaluation | Within-speaker 5-fold, mean PER per speaker; no test or spread reported | Within-speaker rotated folds |  | ● Standard ("Not significant" without a test (§3.3).) |
| M13 Hardware & limits | Wired laboratory articulograph (Carstens) | Wired laboratory articulograph |  | ● Standard (Coil count is the cost the paper targets.) |

</details>

## Verdict

On the female MOCHA-TIMIT speaker the four-coil set gives 38.24% phoneme error rate with a DNN-HMM and the five-coil set 35.20% (Table 2) [[1]](#ref-1), level with the best earlier EMA-only result on the same speaker and protocol, 39.6% monophone (like-for-like) and 36.2% triphone [[2]](#ref-2), given that the group's [concurrent] report of the same five-coil setup gives 37.1% [[3]](#ref-3); none of the 5 later point-tracking decoders in the Appendix reports this corpus. The one changed component, the sensor set (M05), is standard: coil subsets had been compared by continuous phone recognition on the same corpus, speakers and split five years earlier [[4]](#ref-4), a study the paper does not cite. The headline conclusion, that the tongue blade coil is unnecessary, rests on a +0.61-point average that folds in four audio-plus-EMA rows; with articulation alone the blade coil helps in three of four rows, by 3.04 and 1.72 points with the DNN-HMM (Table 2), but those gains are no larger than the 0.8 to 1.9-point gap between the group's two reports of one five-coil configuration [[3]](#ref-3)<!--calc-->. The evidence supports neither "optimal" nor a real loss from dropping the coil; no significance test is reported, and the authors concede the set is not shown to be unique (Sec. 3.4). Both talkers read aloud from MOCHA-TIMIT (Sec. 2.1), so the laryngectomy and ALS users the paper addresses (Sec. 1) are untested.

## Against the field, component by component

### M05 Sensors: which EMA coils to keep for continuous recognition

**Usual approach:** 12 of 15 earlier point-tracking decoders with a known design decode from one fixed sensor set without comparing subsets (Appendix), Uraga and Hain among them [[2]](#ref-2). The paper instead tests a hypothesised set {TT, TD, UL, LL} against other subsets of the eight MOCHA-TIMIT coils (Figs. 1-4, Table 2).

**State of the art:** None of the 5 [later] point-tracking decoders compares subsets (Appendix). The [concurrent] 2016 journal classification study keeps the same four sensors, 96.88% word accuracy against 94.76% with all six [[5]](#ref-5), and the [later] 2017 recognizer fixes them as "an optimal set for this application" [[6]](#ref-6). For continuous recognition the subset evidence is this paper's own (Table 2), and the group's [concurrent] report puts its five-coil configuration at 37.1% and 35.5% [[3]](#ref-3).

Three of the 15 earlier studies compared subsets by decoding accuracy, two of them read and the third known from the target's Sec. 1 (Appendix). The closest is Newman et al. 2010: MOCHA-TIMIT, both speakers, five folds of 92 test utterances, coils removed one at a time from back to front, 45% phone accuracy with all coils and 12% with the lower lip alone (Sec. 3.1) [[4]](#ref-4). The target's claim to examine single coils in continuous recognition "for the first time" (Sec. 3.1) therefore holds for seven of the eight coils, and Newman's nested removal never drops TB while keeping TT and TD, so the target's specific question is new even though the design is not (Appendix)<!--calc-->. The other two are the group's own classifiers, the 2013 report that first named the set (target Sec. 1) and the 2014 lateral-coil test that calls it "an optimal set" [[7]](#ref-7). Verdict: standard; the paper confirms an a-priori set on a second corpus and task, without a better matched result or a new capability.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 460 read TIMIT sentences per speaker, MOCHA-TIMIT | Prompted read sentences | – | standard |
| M02 Training-only supervision | Corpus phone transcriptions, flat-start training | Transcript labels | – | standard |
| M03 Training and adaptation | Speaker-dependent models, 2 speakers, 5-fold jackknife | Speaker-dependent training | – | standard |
| M04 Use-time action | Audible read speech; articulation decoded without audio | Audible articulation in laboratory recordings | – | standard |
| M05 Sensors | Carstens EMA, 8 coils; single coils, pairs and supersets of {TT, TD, UL, LL} compared | No sensor-subset comparison (of 15 earlier decoders) (12) | – | standard |
| M06 Processing and decoding | Monophone GMM-HMM and RBM-pretrained DNN-HMM (1-6 hidden layers), Kaldi | HMM phone recognizer | – | standard |
| M07 Lexicon and LM | Phoneme bigram over 44 phonemes from the corpus label files | Phone bigram | – | not reported |
| M08 Output | Phoneme sequence | Phone string | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | MOCHA-TIMIT phone labels as reference | Corpus phone labels | – | standard |
| M12 Evaluation | Within-speaker 5-fold, mean PER per speaker; no test or spread reported | Within-speaker rotated folds | – | standard |
| M13 Device and cost | Wired laboratory articulograph (Carstens) | Wired laboratory articulograph | – | standard |

## Where the claims outrun the evidence

- Tongue blade. Sec. 3.3 says adding TB "did not significantly improve" recognition, but no test is described (Sec. 2.3). With articulation alone the DNN-HMM falls from 38.24% to 35.20% and from 36.46% to 34.74% with TB (Table 2), 8.0% and 4.7% relative; the four articulatory-only rows average 1.40 points for TB, against +0.61 over all eight<!--calc-->.
- Depth selection. Each DNN result is the best of one to six hidden layers, with no selection data besides the scored folds described (Sec. 2.3).
- Definition. Sec. 1 defines an optimal set as the smallest that performs no worse than larger sets, yet the four-coil set is worse in four of eight rows of Table 2, three of them by more than one point<!--calc-->.
- Velum. Sec. 3.2 calls the all-coil gain "a substantial improvement"; the Abstract and Sec. 4 call it slight (values only in Figs. 1-2).
- Missing yardsticks. The paper cites but does not compare with Uraga and Hain's 39.6% and 36.2% [[2]](#ref-2), or with its group's [concurrent] 37.1% for the same five coils, reported with a two-sample t-test that Sec. 3.3 lacks [[3]](#ref-3).

## What the field needs next

- M05: all tongue-coil pairs with both lips (authors' proposal, Sec. 3.4), depth chosen on held-out folds, and a paired per-fold equivalence test.
- M05 with M04: the comparison on silently mouthed speech and on talkers with ALS or after laryngectomy (speaker-independent tests are the authors' future work, Sec. 4).
- M12: per-fold error rates and spread, to judge 1-3 point sensor gaps.

## Questions for the authors

- On which data, and per sensor set, was the number of hidden layers chosen?
- Was the phoneme bigram trained on transcriptions that include the test fold?
- Which test supports the "no significant difference" statements in Sec. 3.3 and Sec. 3.4?
- What are the all-coil and no-velum error rates behind Figs. 1-2?
- How do the results relate to Newman et al. 2010, and why do the five-coil error rates differ from the ICPhS 2015 report?

## Appendix: literature search

M05 articulator-point-sensor-subset. Inclusion rule: decoders that recognise or classify speech units (phonemes, words, phrases, sentences) from measured articulator point tracking (electromagnetic articulography coils, X-ray microbeam pellets, or magnets sensed by magnetometers), alone or with audio, classified by whether they compare subsets of their articulator sensors by decoding accuracy; acoustic input at test with articulation used only in training, acoustic-to-articulatory inversion, synthesis or animation, phonetic analyses without a decoder, corpora, tools, reviews and other signals are excluded; versions merged by title and counted once; every work the target cites has an include or exclude decision. Prior = first public before 2015-03 (target first public 2015-09); [concurrent] 2015-03 to 2016-03; [later] after 2016-03.

- Counts: 7,329 slot-filled studies for the sensor slot; 328 unique studies with keyword matches for articulator point tracking, plus 78 records found only by subset wording in the main text; the topic table's include and exclude decisions are kept, and 39 further works cited by the target were decided (1 included, 38 excluded).
- Prior population: 22 unique studies; 15 with a classified design, 7 without a source in the collection (design unresolved). The group's 2013 conference report counts as a separate prior here, with its design taken from the target's Sec. 1 and [[7]](#ref-7).
- Designs (unique prior studies): one fixed sensor set 10; whole modalities compared with all coils kept 2; sensor subsets compared by decoding accuracy 3, of which 2 read ([[4]](#ref-4); [[7]](#ref-7)) and the 2013 report as the target describes it (Sec. 1). Usual design: no sensor-subset comparison, 12 of 15. [concurrent]: 5, of which 1 compares subsets [[5]](#ref-5); [later]: 5, none comparing subsets.
- Matched-condition yardstick: MOCHA female speaker, EMA only, five-fold [[2]](#ref-2); the same corpus, speakers and fold size [[4]](#ref-4).
- Read at the matching passage: [[3]](#ref-3) (Sec. 3, Sec. 4), [[4]](#ref-4) (Sec. 3.1), [[2]](#ref-2) (Sec. 2-4, Table 2), [[7]](#ref-7) (Abstract, Sec. 1), [[5]](#ref-5) (Table 2), [[6]](#ref-6) (Sec. II-C).
- Known-item recall: 1.0 (8 of 8 point-tracking decoders cited by the target and present in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Hahm, S., Mau, T. “Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition.” *Proceedings of SLPAT 2015: 6th Workshop on Speech and Language Processing for Assistive Technologies*, 2015, 79-85. doi:[10.18653/v1/W15-5114](https://doi.org/10.18653/v1/W15-5114). Target. Workshop held in Dresden on 11 September 2015. [wiki: doi-10.18653-v1-w15-5114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w15-5114/article.md)
2. <a id="ref-2"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Prior; cited by the target; EMA-only phone recognition on the MOCHA female speaker, five-fold. [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
3. <a id="ref-3"></a>Hahm, S., Wang, J. “Silent Speech Recognition from Articulatory Movements Using Deep Neural Network.” *Proceedings of the 18th International Congress of Phonetic Sciences (ICPhS 2015), Glasgow*, 2015. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS2015/Papers/ICPHS0524.pdf> Concurrent; same group, same corpus, folds and five coils (UL, LL, TT, TB, TD), DNN-HMM; cited by the target as [53]. [concurrent]
4. <a id="ref-4"></a>Newman, J. L., Theobald, B., Cox, S. J. “Limitations of Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/newman10_avsp.html> Prior; MOCHA-TIMIT coils removed one at a time, phone recognition; not cited by the target. [wiki: isca-newman10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-newman10_avsp/article.md)
5. <a id="ref-5"></a>Wang, J., Samal, A., Rong, P., Green, J. R. “An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification.” *Journal of Speech, Language, and Hearing Research*, 2016, 59(1), 15-26. doi:[10.1044/2015_JSLHR-S-14-0112](https://doi.org/10.1044/2015_JSLHR-S-14-0112). Concurrent; the journal report of the classification study the target set out to confirm. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification) [wiki: doi-10.1044-2015_jslhr-s-14-0112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2015_jslhr-s-14-0112/article.md)
6. <a id="ref-6"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2323-2336. doi:[10.1109/TASLP.2017.2758999](https://doi.org/10.1109/TASLP.2017.2758999). Later; fixes the four-sensor set citing the group's optimal-set work. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm) [wiki: doi-10.1109-taslp-2017-2758999](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2758999/article.md)
7. <a id="ref-7"></a>Wang, J., Katz, W. F., Campbell, T. F. “Contribution of Tongue Lateral to Consonant Production.” *Interspeech 2014*, 2014, 174-178. doi:[10.21437/Interspeech.2014-47](https://doi.org/10.21437/Interspeech.2014-47). Prior; same group, reports the four-sensor set and tests a lateral tongue sensor. [wiki: isca-wang14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14b_interspeech/article.md)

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
- [`components/M05/articulator-point-sensor-subset.csv`](../../components/M05/articulator-point-sensor-subset.csv): M05 topic "articulator-point-sensor-subset", every candidate paper with its decision (7329 slot-filled, 328 pattern match, usual design in 12, 8 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (decoding standard); no decoding, unlike earlier IBM work (evaluation behind).
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (evaluation behind).
- [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/) (2015). Level with the authors' earlier 67.8% on AusTalk digits (69.1%, no fold spread, comparison protocol unstated); audio-trained visual features date from 2011, and no video-only control is given.
- [Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition](../recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition/) (2015). 63.88% visual-only accuracy on 12 Marathi words, a task no other study reports; Zernike lip features were not new, their claimed edge is untested, and the confusion matrix does not add up.
- [Reconstructing intelligible audio speech from visual speech features](../reconstructing-intelligible-audio-speech-from-visual-speech-features/) (2015). Visual-feature regression and noise excitation are standard; listener scores lack the spread 4 earlier tests report (evaluation, behind); audio-only peaks at 40.0% without oracle excitation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
