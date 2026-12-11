# Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips

Hueber, Benaroya, Chollet, Denby, Dreyfus, Stone. Speech Communication 52(4), 2010. [doi:10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read CMU-Arctic sentences, two speakers | Read sentences |  | ● Standard (Group's 2008 protocol.) |
| M02 Teacher signal | 41 audio-aligned phone labels | Paired audio labels |  | ● Standard (As in [@jou2006].) |
| M03 Train / calibrate | Speaker-dependent training, no adaptation | Speaker-dependent training |  | ● Standard (One session per speaker.) |
| M04 Use-time act | Uttered (vocalized) read speech | Overt speech |  | ● Standard (Silent speech untested (Introduction).) |
| M05 Sensing | Ultrasound plus two lip cameras, 29.97 Hz, PCA | Ultrasound and lip video |  | ● Standard (EigenTongue lineage.) |
| M06 Decoding | Context-independent HMM-GMM, three dictionary levels | HMM recognizer | 10 of 12 | ● Standard (10 of 12 prior (Appendix).) |
| M07 Runtime aids | Corpus dictionaries; pitch template | Lexicon constraint |  | ● Standard (Dictionaries cover test words.) |
| M08 Output | Diphone unit selection, HNM | Frame-wise mapping | 3 of 3 | ● Standard (0 of 3 prior; oracle-phone test only.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Parallel audio and its forced alignment | Parallel audio |  | ● Standard (Uttered-speech track.) |
| M12 Evaluation | Within-speaker jackknife; 7 listeners, oracle phones | No listener test before 2014 |  | ● Standard (0 of 29 other confirmed studies before 2014 (Appendix).) |
| M13 Hardware & limits | Laboratory head-and-transducer support | Laboratory |  | ● Standard (Wearability open (Sec. 2).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes two components. Its visual phone recognizer (M06) is standard, a context-independent HMM-GMM like 10 of the 12 prior articulatory-signal recognizers (Appendix), and below the context-dependent multi-stream decoder of the group's [concurrent] study on a larger set of the same corpus [[2]](#ref-2). Its output route (M08), phone recognition then diphone unit selection, departs from the frame-wise mapping of all three prior output studies, including the group's 2007 neural mapping [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), but is standard by rule: that 2007 mapping is not compared on the same data or measure, and synthesis is tested only on oracle phones (§5.3). The "reasonable approach" claim (§5.3) rests on that test; the authors state that about 60% phone accuracy is not enough for intelligible synthesis (§6), that output from recognized phones is not evaluated (§5.3), and that all data are uttered speech (Introduction).

## Against the field, component by component

### M06 Processing: visual phone recognizer

**Usual approach:** HMMs over frame features: 10 of 12 prior unique studies (Appendix), mostly EMG, e.g. context-independent phone HMMs with a trigram language model [[6]](#ref-6). The paper follows it: 41 context-independent HMMs on 30+30 PCA coefficients, three dictionary levels (§4.1).

**State of the art:** 6.17% WER on the Silent Speech Challenge benchmark with a DNN-HMM, in 2019 [[7]](#ref-7) [later]; the target reports phone accuracy only, at best 67.6% (speaker A, word dictionary, Table 1).

Verdict standard. The reason for staying context-independent (§4.1) dates from the December 2008 submission. The group's [concurrent] study, on 1020 sentences (61 minutes) of one speaker with its own lists and phone set, reached 62.6% with context-dependent fusion and 65.6% with context-dependent multi-stream HMMs against its own 57.7% baseline, 8 points absolute [[2]](#ref-2); the journal points to these results itself (§6).

### M08 Output: recognition, then corpus-based synthesis

**Usual approach:** All three prior studies output spectral parameters frame by frame: a neural network from ultrasound and lip features to LSF by the same group [[3]](#ref-3), a phoneme-gated database lookup from EMA [[4]](#ref-4), and linear or neural estimation from EMA and facial motion capture via talking-head parameters [[5]](#ref-5); a [concurrent] neural BCI maps activity to F1/F2 [[8]](#ref-8). Recognition then synthesis has no prior outside the target's system, first shown at ICPhS 2007 [[9]](#ref-9) and Interspeech 2008 [[10]](#ref-10) (0 of 3 prior, Appendix).

**State of the art:** Direct mapping to mel spectra gives 15.93% Whisper ASR WER single-speaker and 31.64% multi-speaker on TaL, in 2026 [[11]](#ref-11) [later]; the target gives no WER for its output.

Verdict standard. The departure is not the phoneme decision, which Kaburagi and Honda already used frame by frame (84% pairwise quality preference, original excitation, ten sentences) [[4]](#ref-4), but sequence-level recognition plus diphone selection, so each recognition error selects a wrong diphone (§5.3). HMM-based synthesis is only a preliminary study (§5.3). The group's [later] GMM and HMM mappings were not consistently intelligible either [[12]](#ref-12).

### M12 Evaluation: listener test on oracle phones

**Usual approach:** Apart from the target, the 29 confirmed listener-transcription studies in the published table (9 without a year) date from 2014 on (Appendix); the prior output studies used a pairwise preference test [[4]](#ref-4) or informal judgment [[5]](#ref-5). Seven listeners transcribe 20 sentences here (§5.3).

**State of the art:** No comparable test exists; open transcription gives a median 43.75% WER for an intracortical neuroprosthesis with attempted speech, in 2025 [[13]](#ref-13) [later], and 60% word accuracy for the group's modal-speech conversion with two French speakers [[14]](#ref-14) [later].

Verdict standard: no confirmed prior used listener transcription (Appendix), but one oracle-phone test of 20 sentences measures the synthesizer, not the interface (§5.3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read CMU-Arctic sentences, two speakers | Read sentences | – | standard |
| M02 Training-only supervision | 41 audio-aligned phone labels | Paired audio labels | – | standard |
| M03 Training and adaptation | Speaker-dependent training, no adaptation | Speaker-dependent training | – | standard |
| M04 Use-time action | Uttered (vocalized) read speech | Overt speech | – | standard |
| M05 Sensors | Ultrasound plus two lip cameras, 29.97 Hz, PCA | Ultrasound and lip video | – | standard |
| M06 Processing and decoding | Context-independent HMM-GMM, three dictionary levels | HMM recognizer (10) | 6.17% WER, SSC benchmark, DNN-HMM [[7]](#ref-7) | standard |
| M07 Lexicon and LM | Corpus dictionaries; pitch template | Lexicon constraint | – | standard |
| M08 Output | Diphone unit selection, HNM | Frame-wise mapping (3) | 15.93% ASR WER, TaL1 single speaker [[11]](#ref-11) | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Parallel audio and its forced alignment | Parallel audio | – | standard |
| M12 Evaluation | Within-speaker jackknife; 7 listeners, oracle phones | No listener test before 2014 | 43.75% median listener WER, intracortical, attempted speech [[13]](#ref-13) | standard |
| M13 Device and cost | Laboratory head-and-transducer support | Laboratory | – | standard |

## Where the claims outrun the evidence

- The authors limit the test to correct phones (§5.3), yet the "reasonable approach" conclusion rests on it with no aggregate score beside a 97% ceiling (Fig. 10) and no named speaker.
- The hybrid scheme is said not to limit "the available vocabulary" (§4.2), yet its dictionaries come from the sentences that supply the test lists (§4.1), so every test word is covered<!--calc-->.
- Speaker A's word-based accuracy is 66% in §5.3, 67.6% in Table 1.
- The authors drop B's first 240 shifted sentences, report residual instability (§2) and focus on A (§4.2); with B 10.7 points lower (Table 1), the second speaker is no replication<!--calc-->.
- Two of 26 jackknife experiments tune Gaussians and penalties (§4.1) and PCA uses a frame subset (§3); neither is stated to exclude test lists.

## What the field needs next

- M08: compare unit selection with direct mapping on the same data, by listener transcription of output from recognized phones.
- M06: put the multi-stream decoder [[2]](#ref-2) in the pipeline, with training-only dictionaries.
- M04: test on silent articulation, which the authors name as necessary (Introduction).
- M12: hold out a session or speaker (§2).

## Questions for the authors

- Which speaker supplied the 20 synthesis sentences, and what was their word accuracy?
- Were the PCA bases and the two validation experiments kept apart from the test lists?
- How were the cost weights chosen?

## Appendix: literature search

- M06, articulatory-signal-speech-recognizer. Inclusion rule: studies that recognize phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound, EMG, EMA/PMA, EPG, radar, neural), classified by recognizer family by full-text pattern; acoustic test input, lip-video-only lipreading, perception studies and reviews excluded; versions once; earlier versions of the target system merged with it. Ledger counts: slot-filled 7,345 unique studies; pattern match 118 unique studies (all years: neural network 81, HMM 60, SVM 36, DTW 15). At the target's time: 12 prior unique studies, HMM 10 (pattern match), neural network 4, dictionary or language model 5; 4 [concurrent]; same-system papers without a recognizer not counted. Read in full: [[6]](#ref-6), [[15]](#ref-15), [[16]](#ref-16), [[2]](#ref-2), [[7]](#ref-7). Known-item recall 0.5 (6 seeds, ledger pattern); the dated population was enumerated from the modality field.
- M08, non-acoustic-signal-to-speech-output-route. Inclusion rule: studies that produce audible speech from non-acoustic speech-production signals measured on the speaker, classified as recognition then synthesis or direct mapping; face animation, inversion, model-driven articulatory synthesis, acoustic input and reviews excluded; versions once; earlier versions of the target route merged with it, the group's 2007 direct mapping counted as prior. Ledger counts: slot-filled 3,268 unique studies; pattern match 144 unique studies (all years: direct mapping 60, recognition then synthesis 22). At the target's time: 3 prior unique studies, frame-wise mapping 3 (one phoneme-gated), recognition then synthesis 0; 1 [concurrent] study (three folders plus one conference report). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[12]](#ref-12), [[11]](#ref-11). Known-item recall 0.17 (6 seeds, ledger pattern); the dated population was enumerated from the modality field.
- M12, listener-intelligibility-test (published table, reused). Inclusion rule: studies that evaluate speech synthesized from non-acoustic signals with listeners transcribing or identifying words or sentences. Ledger counts: slot-filled 6,960 unique studies; pattern match 37 unique studies; confirmed 29 unique studies plus the target, added here (9 without a ledger year); 0 other confirmed before the target's time, earliest 2014. Usual design over all years: crowd workers, 15 (pattern match). Read in full: [[14]](#ref-14), [[13]](#ref-13). Known-item recall 1.0 (2 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Target. Read as the accepted manuscript. [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
2. <a id="ref-2"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). Concurrent; same group and corpus, different subset (1020 sentences) and protocol. [concurrent] [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md) [wiki: isca-hueber09_mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_mshmm/article.md) [wiki: isca-hueber09-visuophon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09-visuophon/article.md)
3. <a id="ref-3"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007. <https://www.gipsa-lab.grenoble-inp.fr/~thomas.hueber/mes_documents/hueber_icassp2007.pdf> Prior; same group's direct neural mapping to LSF; deciding prior for M08. [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
4. <a id="ref-4"></a>Kaburagi, T., Honda, M. “Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-357](https://doi.org/10.21437/ICSLP.1998-357). Prior; deciding prior for M08. [wiki: isca-kaburagi98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kaburagi98_icslp/article.md)
5. <a id="ref-5"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior; deciding prior for M08. [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
6. <a id="ref-6"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). Prior; read (M06 HMM recognizer). [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
7. <a id="ref-7"></a>Li, B., Xu, K., Feng, D., Mi, H., Wang, H., Zhu, J. “Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction.” *Proc. IEEE ICASSP 2019*, 2019, 7130-7134. doi:[10.1109/ICASSP.2019.8682806](https://doi.org/10.1109/ICASSP.2019.8682806). arXiv:[1903.00888](https://arxiv.org/abs/1903.00888). Later; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction) [wiki: arxiv-1903.00888](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.00888/article.md)
8. <a id="ref-8"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Concurrent; direct neural-to-formant mapping. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md)
9. <a id="ref-9"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Earlier version of the target system; merged with the target in counts. [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
10. <a id="ref-10"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). Earlier conference version of the target system; merged with the target in all counts. [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md)
11. <a id="ref-11"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856-6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). Later; state of the art for M08. [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
12. <a id="ref-12"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Later; same group, GMM and HMM mapping. [later] [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md)
13. <a id="ref-13"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). Later; state of the art for M12 (listener open transcription). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md)
14. <a id="ref-14"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech & Language*, 2016, 36, 274-293. doi:[10.1016/j.csl.2015.09.008](https://doi.org/10.1016/j.csl.2015.09.008). Later; full-pipeline listener test. [later] [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
15. <a id="ref-15"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). Prior; M06 population (neural network). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
16. <a id="ref-16"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). Concurrent; read (M06). [concurrent] [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)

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
- [`components/M06/articulatory-signal-speech-recognizer.csv`](../../components/M06/articulatory-signal-speech-recognizer.csv): M06 topic "articulatory-signal-speech-recognizer", every candidate paper with its decision (7345 slot-filled, 118 pattern match, usual design in 10, 5 read in full)
- [`components/M08/non-acoustic-signal-to-speech-output-route.csv`](../../components/M08/non-acoustic-signal-to-speech-output-route.csv): M08 topic "non-acoustic-signal-to-speech-output-route", every candidate paper with its decision (3268 slot-filled, 144 pattern match, usual design in 3, 7 read in full)
- [`components/M12/listener-intelligibility-test.csv`](../../components/M12/listener-intelligibility-test.csv): M12 topic "listener-intelligibility-test", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 15, 5 read in full)


## More reviews in Ultrasound & tongue imaging

- [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/) (2010). Use-time action standard: the crossed silent/vocalized test repeats a 2005 EMG design on ultrasound; the loss is confounded with recording block. Sensing standard: helmet parity not shown.
- [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/) (2011). First silent-speech recognizer with a 5,000-word vocabulary: 17.4% WER on later rescoring; earlier silent work stopped at 108 words; now 6.17%. 'Accuracy' ignores insertions; only decoding is timed.
- [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/) (2011). Decoding standard: borrowed GMM and recognition-then-synthesis HMM, ranked against a GMM without output trajectories; output standard: image-based voicing at 0.82, below 2018; no listener score.
- [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/) (2009). Standard transfer of tied triphones (prior on articulatory data) and AVSR multi-stream HMMs to ultrasound-plus-lip decoding; baseline below the group's 2008 result; no single-stream test.
- [Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface](../continuous-articulatory-to-acoustic-mapping-using-phone-based-trajectory-hmm-for-a-silent-speech-int/) (2012). Level with the group's 2011 result on the same corpus (5.60 vs 5.6 dB); the new mapping beats a re-run of the older method by about 0.3 dB, but no more after decoding errors than with correct phones.
- [Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips](../continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips/) (2007). First phone recognizer driven by ultrasound tongue images: 54.5% for one speaker, below earlier coil-and-palate recognizers; the figure relies on a word list that includes the test words.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
