# Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface

Hueber T, Bailly G, Denby B. Proc. Interspeech 2012, 723–726, 2012. [doi:10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read CMU Arctic sentences, one female English speaker | Read sentences |  | ● Standard (–) |
| M02 Teacher signal | Paired audio; phone labels | Paired audio |  | ● Standard (–) |
| M03 Train / calibrate | Speaker-dependent; 35-fold cross-validation over 30-sentence lists (2 further lists for validation) | Per-speaker training |  | ● Standard (–) |
| M04 Use-time act | Vocalized speech only | Vocalized test |  | ● Standard (–) |
| M05 Sensing | Ultrasound and lip video, 60 fps; 30-dimensional projection | Ultrasound with lip video |  | ● Standard (–) |
| M06 Decoding | Phone-HMM decoding, generation conditioned on articulatory frames (joint full-covariance HMM) | Phone-HMM decoding before synthesis, of 7 prior studies | 4 of 7 | ● Standard (Model attributed by the authors to Zen et al. 2011 [@zen2011continuous]) |
| M07 Runtime aids | Phone loop or 3k-word network; no language model | Phone loop or word list |  | ● Standard (–) |
| M08 Output | Mel-cepstrum only; original excitation in the listening test | Stored segments or constant pitch |  | ● Standard (–) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (–) |
| M10 Correction | None (offline) | – |  | – Not applicable (–) |
| M11 Eval reference | Recorded audio; aligned phone labels | Paired audio and prompts |  | ● Standard (–) |
| M12 Evaluation | MCD1 over folds with paired t-tests; XAB, 10 listeners | No single usual design |  | ● Standard (–) |
| M13 Hardware & limits | Laboratory, offline | Laboratory setup |  | ● Standard (–) |

</details>

## Verdict

At publication the paper's best figure from decoded input, 5.60 dB mel-cepstral distortion without the energy term (MCD1) for one English speaker with word-constrained decoding [[1]](#ref-1) (Table 1), was level with the 5.6 dB the same group had reported for the same speaker, corpus and decoder on a 150-sentence held-out split [[2]](#ref-2); it beats only the 5.97 dB of that method re-run under its own cross-validation, and no later work reports this measure on this corpus, so it is unranked today. The one changed component is the mapping (M06): spectra generated from the decoded phone states and from each articulatory frame through joint full-covariance HMMs, a design none of the 7 earlier ultrasound-to-speech studies used (Appendix); it is standard because its result does not go beyond the 2011 published figure, and the authors themselves place the model after Zen et al.'s mapping for voice conversion and inversion [[3]](#ref-3). Inside the paper the gain is sound: 0.30 to 0.37 dB MCD1 in all three conditions, p<0.001 in the two decoding scenarios, and 80% XAB preference<!--calc-->. The overreach is the motivation: the gain is as large with the phone sequence given (0.30 dB) as at 68.4% phone accuracy (0.33 dB), so the decoding-error problem the paper targets is almost untouched<!--calc-->. Unsupported is any claim beyond the group's own baseline, which scores 0.21 to 1.16 dB worse here than in its 2011 report, and any claim about audible output, because the listening stimuli borrow the original excitation<!--calc-->.

## Against the field, component by component

### M06 Processing: frame-conditioned generation after phone decoding

**Usual approach:** Of the 7 ultrasound-to-speech studies first public before 2012-03, all from the Hueber and Denby group (Appendix), 4 decode phones with HMMs before synthesis: 3 then select stored units [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) and 1 generates spectra from the decoded states alone [[2]](#ref-2); 3 map frame by frame, from tongue contours [[7]](#ref-7), [[8]](#ref-8) or with MLPs [[9]](#ref-9), and the 2011 paper also tests a GMM [[2]](#ref-2). Generation conditioned on the articulatory frame after decoding appears in 0 of 7 (Appendix).

**State of the art:** No later study reports MCD on this corpus. The group's [later] journal version carried the design to two French speakers [[10]](#ref-10); Tongue2Speech (2026, [later]) reaches 15.93% ASR word error rate on synthesized speech for one English TaL speaker [[11]](#ref-11) (Table 1), another corpus and metric.

The authors do not claim the model as theirs: they adapt the GMM mapping of Toda et al. [[12]](#ref-12) and credit Zen et al. with "an almost identical approach" for "voice conversion and acoustic-to-articulatory mapping" [[3]](#ref-3) (Sec. 1). The same group used the same model for inversion from audio in the same year, with results "almost identical" to its baseline [[13]](#ref-13) ([concurrent], Sec. 4). New is the transfer to tongue and lip images.

On matched data the gain holds: 6.01 against 5.68 dB (unconstrained), 5.97 against 5.60 dB (constrained) and 5.76 against 5.46 dB (phones given), 5.5%, 6.2% and 5.2% relative (Table 1)<!--calc-->. Two differences ride along, both stated by the authors: the 30-dimensional projection, applied only to the new method as it gave the baseline no gain (Sec. 3.2), and context-independent synthesis models against tied triphones (Sec. 3.3).

Verdict: standard. The result beats only a re-run of the group's method that scores worse than its published figures on the same corpus [[2]](#ref-2); the authors attribute the model to earlier work (Sec. 1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read CMU Arctic sentences, one female English speaker | Read sentences | – | standard |
| M02 Training-only supervision | Paired audio; phone labels | Paired audio | – | standard |
| M03 Training and adaptation | Speaker-dependent; 35-fold cross-validation over 30-sentence lists (2 further lists for validation) | Per-speaker training | – | standard |
| M04 Use-time action | Vocalized speech only | Vocalized test | – | standard |
| M05 Sensors | Ultrasound and lip video, 60 fps; 30-dimensional projection | Ultrasound with lip video | – | standard |
| M06 Processing and decoding | Phone-HMM decoding, generation conditioned on articulatory frames (joint full-covariance HMM) | Phone-HMM decoding before synthesis, of 7 prior studies (4) | – | standard |
| M07 Lexicon and LM | Phone loop or 3k-word network; no language model | Phone loop or word list | – | standard |
| M08 Output | Mel-cepstrum only; original excitation in the listening test | Stored segments or constant pitch | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Recorded audio; aligned phone labels | Paired audio and prompts | – | standard |
| M12 Evaluation | MCD1 over folds with paired t-tests; XAB, 10 listeners | No single usual design | – | standard |
| M13 Device and cost | Laboratory, offline | Laboratory setup | – | standard |

## Where the claims outrun the evidence

- "Slightly less sensitive to decoding errors" (Sec. 4) rests on 3.9% against 4.2% degradation, 0.22 against 0.25 dB, untested<!--calc-->. With the gain at 0.30 dB for given phones and 0.33 dB at 68.4% accuracy, the drawback named in Sec. 1, that a decoding error "corrupts necessarily the synthesis", is not what the method improves<!--calc-->.
- The baseline is weaker than its source: in 2011, same speaker and corpus, it scored 5.8 and 5.6 dB at 62% and 70% phone accuracy and 4.6 dB with phones given [[2]](#ref-2) (Sec. 5); here 6.01, 5.97 and 5.76 dB at higher accuracy (Table 1). The splits differ, but the shift matches or exceeds the claimed gain, and the paper does not discuss it<!--calc-->.
- The 80% XAB preference (Sec. 4) uses the original excitation, as the authors state, 15 sentences, 10 listeners and no significance test; it ranks spectral envelopes, not outputs a silent user could produce.
- The 3k-word decoding network (Sec. 4) held the words of the CMU Arctic sentences in 2011 [[2]](#ref-2) (Sec. 4.2); the paper does not say whether test-fold words were removed, so the constrained figures may use test vocabulary.

## What the field needs next

- M06: frame-conditioned and state-only generation on the 2011 split and scoring, measured against the best published figure.
- M06: MCD against phone accuracy over controlled decoding error rates, with confidence intervals.
- M08: excitation predicted from the articulatory data in the listening test.
- M04: silent articulation from the same speaker as test input.

## Questions for the authors

1. Why does the baseline score 6.01, 5.97 and 5.76 dB here against 5.8, 5.6 and 4.6 dB in 2011, and was MCD computed over the same frames?
2. Did the 3k-word dictionary exclude words that occur only in the test fold?
3. Is the 80% XAB preference significant over listeners and sentences?

## Appendix: literature search

**Population (M06).** Inclusion rule: systems that generate speech, or spectral or vocoder features for synthesis, from ultrasound tongue images with or without lip video, by direct mapping or by recognition followed by synthesis; recognition-only, inversion, contour tracking, perception studies and reviews excluded; versions merged by title. Include decisions are those of the ultrasound-to-speech topic tables: 35 unique studies, 5 first public before 2012-03, 0 in the [concurrent] window 2012-03 to 2013-03. Two earlier same-group reports are added as prior studies, Denby and Stone 2004 and Denby et al. 2006 [[7]](#ref-7), [[8]](#ref-8), with designs as the 2007 paper describes them (tongue contour as the predictor of speech, Sec. 3.1.1 of [[9]](#ref-9)): 7 prior studies. All 7 have Hueber or Denby among the authors; the target cites 3. The same group's [concurrent] inversion paper [[13]](#ref-13) is excluded as inversion. The 2008 and 2010 unit-selection reports share one system; merged, phone decoding first holds in 3 of 6. Of the 17 works in the target's reference list, 3 are in the population and 14 are excluded (review, recognition-only, corpus, vocoder, textbook, acquisition, algorithm papers, and two cross-signal mapping papers [[12]](#ref-12), [[3]](#ref-3)).

**M06, ultrasound-to-speech-network-architecture** (topic table, appended). Inclusion rule as above, classified by mapping model. Counts: 7345 slot-filled unique studies; 51 keyword-match unique studies. Among the 7 prior studies (confirmed): phone-HMM decoding then unit selection 3; then generation from decoded states 1; generation conditioned on the articulatory frame 0; frame-wise mapping 3 (tongue contour 2, MLP per spectral coefficient 1); the 2011 paper also tests a frame-wise GMM without dynamic features. Known-item recall of the topic keywords over the 5 prior studies: 0.6 (3 of 5; the 2008 and 2010 unit-selection reports are in the topic table from earlier include decisions).

Read at the matching passage: [[2]](#ref-2) (prior); [[13]](#ref-13) ([concurrent]); [[11]](#ref-11) (state of the art). The two cross-signal papers [[12]](#ref-12), [[3]](#ref-3) are characterised here by the target itself (Sec. 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723–726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). Target. [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md) [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)
2. <a id="ref-2"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md)
3. <a id="ref-3"></a>Zen, H., Nankaku, Y., Tokuda, K. “Continuous Stochastic Feature Mapping Based on Trajectory HMMs.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2011, 19(2), 417–430. doi:[10.1109/TASL.2010.2049685](https://doi.org/10.1109/TASL.2010.2049685).
4. <a id="ref-4"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028–2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288–300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
7. <a id="ref-7"></a>Denby, B., Stone, M. “Speech synthesis from real time ultrasound images of the tongue.” *Proc. IEEE ICASSP 2004*, 2004, 1, I-685–I-688. doi:[10.1109/ICASSP.2004.1326078](https://doi.org/10.1109/ICASSP.2004.1326078).
8. <a id="ref-8"></a>Denby, B., Oussar, Y., Dreyfus, G., Stone, M. “Prospects for a Silent Speech Interface using Ultrasound Imaging.” *Proc. IEEE ICASSP 2006*, 2006, 1, I-365–I-368. doi:[10.1109/ICASSP.2006.1660033](https://doi.org/10.1109/ICASSP.2006.1660033).
9. <a id="ref-9"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245–I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
10. <a id="ref-10"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech and Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
11. <a id="ref-11"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers) [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
12. <a id="ref-12"></a>Toda, T., Black, A. W., Tokuda, K. “Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model.” *Speech Communication*, 2008, 50(3), 215–227. doi:[10.1016/j.specom.2007.09.001](https://doi.org/10.1016/j.specom.2007.09.001).
13. <a id="ref-13"></a>Hueber, T., Ben-Youssef, A., Bailly, G., Badin, P., Elisei, F. “Cross-speaker Acoustic-to-Articulatory Inversion using Phone-based Trajectory HMM for Pronunciation Training.” *Proc. Interspeech 2012*, 2012, 783–786. doi:[10.21437/Interspeech.2012-240](https://doi.org/10.21437/Interspeech.2012-240). [concurrent] [wiki: isca-hueber12b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12b_interspeech/article.md)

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
- [`components/M06/ultrasound-to-speech-network-architecture.csv`](../../components/M06/ultrasound-to-speech-network-architecture.csv): M06 topic "ultrasound-to-speech-network-architecture", every candidate paper with its decision (7345 slot-filled, 51 pattern match, usual design in 37, 4 read in full)


## More reviews in Ultrasound & tongue imaging

- [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/) (2011). First silent-speech recognizer with a 5,000-word vocabulary: 17.4% WER on later rescoring; earlier silent work stopped at 108 words; now 6.17%. 'Accuracy' ignores insertions; only decoding is timed.
- [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/) (2011). Decoding standard: borrowed GMM and recognition-then-synthesis HMM, ranked against a GMM without output trajectories; output standard: image-based voicing at 0.82, below 2018; no listener score.
- [Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging](../towards-a-practical-silent-speech-interface-based-on-vocal-tract-imaging/) (2011). No matched earlier result: 94% word accuracy on 100 silent dialing commands, one speaker. Helmet weight and battery life are not measured; the 100% online digit demo gives no trial count.
- [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/) (2010). HMM phone recognizer standard; recognition-then-unit-selection output departs from frame-wise mapping, incl. the group's 2007 one, but is tested only on oracle phones.
- [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/) (2010). Use-time action standard: the crossed silent/vocalized test repeats a 2005 EMG design on ultrasound; the loss is confounded with recording block. Sensing standard: helmet parity not shown.
- [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/) (2009). Standard transfer of tied triphones (prior on articulatory data) and AVSR multi-stream HMMs to ultrasound-plus-lip decoding; baseline below the group's 2008 result; no single-stream test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
