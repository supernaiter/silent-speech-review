# BioKIT - real-time decoder for biosignal processing

Telaar, D., Wand, M., Gehrig, D., Putze, F., Amma, C., Heger, D., et al. · Proc. Interspeech 2014 (Singapore) · 2014 · [doi:10.21437/Interspeech.2014-567](https://doi.org/10.21437/Interspeech.2014-567)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read Broadcast News sentences (corpus protocol) | Read prompted sentences |  | ● Standard (Corpus protocol.) |
| M02 Teacher signal | Recipe of reference 24, not restated | Alignments from parallel audio |  | ● Standard (Deferred to the cited recipe.) |
| M03 Train / calibrate | Session-dependent training per recording session | Per-session or per-speaker models |  | ● Standard (Sec. 4.1.) |
| M04 Use-time act | Not stated; 12 sessions of 4 speakers match only the audible trial subset [@wand2014emguka] | Audible or mouthed speech, stated |  | ✕ Not reported (Sec. 2.1 frames silent speech; the trial subset has silent parts in 6 sessions.) |
| M05 Sensing | Corpus electrode set (not restated) | Facial EMG electrode pairs |  | ● Standard (Corpus set-up.) |
| M06 Decoding | Dynamic token-passing HMM decoder; 8 bundled phonetic-feature GMM streams for EMG | HMM, 18 of 23; word-sequence decoders 12 of 12 from this group | 18 of 23 | ● Standard (New engine, unchanged EMG recipe; Kaldi parity only on acoustic speech.) |
| M07 Runtime aids | 108-word decoding vocabulary | Test-word list with a Broadcast News LM |  | ● Standard (LM not restated.) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline evaluation.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | Read prompt text | Prompt text |  | ● Standard (–) |
| M12 Evaluation | Average WER over 12 sessions; no comparison decoder or spread for EMG | Per-session WER averages |  | ● Standard (Significance tests only for acoustic speech.) |
| M13 Hardware & limits | Real-time claimed; only acoustic recognition timed | Speed reported in 0 of 23 | 23 of 23 | ✕ Not reported (A phone-based EMG recognizer was shown in 2013 without speed figures.) |

</details>

## Verdict

At publication the paper's one EMG result [[1]](#ref-1), 20.88% WER for session-dependent recognition with a 108-word vocabulary on 12 sessions of 4 speakers (Sec. 4.1), was level with the best earlier comparable figure, 19.96% for session-dependent systems on 32 sessions of two speakers with the same 108 test words and 40 training sentences [[2]](#ref-2); today the best figure on what are, by session and speaker count, the same 12 trial sessions is 19.5%, from a neural-network front end run inside this toolkit and tuned on those sessions [[3]](#ref-3). The changed decoding engine (M06) is standard for silent speech: it runs the group's existing Gaussian-mixture recipe with bundled phonetic features [[4]](#ref-4), is not compared with the old engine on EMG (Sec. 4.1), and shows parity with Kaldi only on acoustic speech (Table 1). The real-time claim of the title (M13) is not measured for EMG or airwriting, the two non-acoustic signals: only Vietnamese acoustic recognition is timed (Fig. 2), a year after a continuous EMG recognizer was shown on a phone [[5]](#ref-5). The speaking mode is not stated (Sec. 4.1), but the trial subset holds silent recordings in only 6 of its sessions [[6]](#ref-6), so the silent speech the paper motivates (Sec. 2.1) is not what it decodes<!--calc-->.

## Against the field, component by component

### M06 Processing and decoding: the decoding engine

**Usual approach:** 18 of 23 earlier surface-EMG speech recognizers use HMMs, and all 12 word-sequence decoders with an n-gram language model come from this group (Appendix), built on its earlier speech toolkit [[4]](#ref-4). BioKIT keeps the HMM and replaces the engine with a dynamic token-passing decoder with lookahead, partial results and Python preprocessing chains (Secs. 1.1, 3.1, 3.4).

**State of the art:** on the same 12 sessions, 19.5% WER with neural-network posteriors in a BioKIT HMM, tuned on those sessions (Table 2 there) [[3]](#ref-3) [later] (2016); on another, one-speaker corpus, 12.2% on silent EMG [[7]](#ref-7) [later] (2024).

The EMG number does not separate engine from recipe: eight bundled phonetic-feature streams with Gaussian mixtures (Sec. 4.1), as in [[4]](#ref-4), landing between the group's 19.96% on other sessions [[2]](#ref-2) and the corpus paper's 22.82% over the small sessions [[6]](#ref-6) [concurrent]. The group's lower 10.9% on the same 108 words used electrode arrays and 160 training sentences; with 40 sentences its setups gave 40.1% to 50.5% [[8]](#ref-8). The group's later Gaussian-mixture system, tuned on these sessions, scores 22.5% [[3]](#ref-3), above the 20.88%. On acoustic speech, scoring the same Kaldi-trained networks (Sec. 4.3.1), the decoders differ significantly only for the small-model Bulgarian system (12.50% against 12.84% WER) and Mandarin (17.14% against 16.90% CER) (Table 1), with Kaldi's large-model decoding run through a script the authors adapted (Sec. 4.3.1). Hierarchical HMMs (Sec. 1.1) serve only motion (Sec. 2.2), and error blaming follows Chase, as the authors say (Sec. 3.5). Verdict: standard.

### M13 Device and cost: real-time operation

**Usual approach:** none of the 23 earlier surface-EMG recognizers times its recognizer (Appendix); one, MUTE, was shown running a continuous 210-word recognizer on an Android device, without a speed figure [[5]](#ref-5). BioKIT requires real-time chunk-wise decoding (Sec. 1) and claims online capability through lattice segmentation (Sec. 3.4), but exercises neither on EMG or airwriting (Secs. 4.1, 4.2).

**State of the art:** real-time sentence decoding at 62 words per minute, intracortical arrays, one participant [[9]](#ref-9) [later] (2023); no EMG recognizer reports a real-time factor or latency to compare.

The only speed figure is a real-time factor of about 1 at which the Vietnamese error rate levels off (Fig. 2), summed over 4 threads on a 4-core desktop (Sec. 4.3.2): a throughput figure that omits the per-utterance latency an online interface needs, with no Kaldi speed beside it (Sec. 4.3.2). Four threads take 3.3 GB and 4.6 GB against 1.1 GB and 2.4 GB for one (Sec. 4.3.2), a saving against four unshared copies of 4.4 GB and 9.6 GB that no measured run confirms<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read Broadcast News sentences (corpus protocol) | Read prompted sentences | – | standard |
| M02 Training-only supervision | Recipe of reference 24, not restated | Alignments from parallel audio | – | standard |
| M03 Training and adaptation | Session-dependent training per recording session | Per-session or per-speaker models | – | standard |
| M04 Use-time action | Not stated; 12 sessions of 4 speakers match only the audible trial subset [[6]](#ref-6) | Audible or mouthed speech, stated | – | not reported |
| M05 Sensors | Corpus electrode set (not restated) | Facial EMG electrode pairs | – | standard |
| M06 Processing and decoding | Dynamic token-passing HMM decoder; 8 bundled phonetic-feature GMM streams for EMG | HMM, 18 of 23; word-sequence decoders 12 of 12 from this group (18) | 19.5% WER, same 12 sessions, tuned there [[3]](#ref-3) (2016) | standard |
| M07 Lexicon and LM | 108-word decoding vocabulary | Test-word list with a Broadcast News LM | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Read prompt text | Prompt text | – | standard |
| M12 Evaluation | Average WER over 12 sessions; no comparison decoder or spread for EMG | Per-session WER averages | – | standard |
| M13 Device and cost | Real-time claimed; only acoustic recognition timed | Speed reported in 0 of 23 (23) | – | not reported |

## Where the claims outrun the evidence

- "We showed that our toolkit is suitable for several human-machine interfaces applying a variety of different biosignals" (Sec. 5): EMG and airwriting each get one average error rate with no comparison decoder, spread or test (Secs. 4.1, 4.2).
- Sec. 2.1 frames the EMG use as silent speech, but the evaluated sessions match the audible trial sessions; the silent sessions, where the same recipe gives 48.29% against 26.90% audible [[6]](#ref-6), are not decoded.

## What the field needs next

- M13: latency and real-time factor of EMG decoding on streamed, silently mouthed input, on a stated machine.
- M06: the same EMG models decoded by the old and the new engine on the same sessions.
- M04: the silent part of the corpus decoded with the same recipe.

## Questions for the authors

- Are the 12 sessions behind the 20.88% figure the audible small sessions of the trial subset?
- What real-time factor and latency do the EMG and airwriting systems reach?
- Is BioKIT available to other groups, and under which licence?

## Appendix: literature search

- M06, decoding design of surface-EMG recognizers (topic articulatory-signal-speech-recognizer). Inclusion rule: surface-EMG speech recognizers first public before 2014-03 (target 2014-09; [concurrent] 2014-03 to 2015-03), classified as HMM word-sequence decoder with an n-gram language model, isolated-word or isolated-unit HMM, other classifier (neural network, Gaussian-mixture frame classifier, SVM, DTW), or engine not stated; EMG-to-speech synthesis without a recognizer, reviews and acoustic-microphone systems excluded; versions merged; same-group papers count separately. Topic counts: 7,345 unique studies slot-filled (M06), 118 unique pattern-match candidates. Dated population: 43 candidates from the dated sEMG decoder population and the target's reference list; 2 excluded (synthesis), 23 with source text classified, 18 without source text unresolved. Designs: HMM word-sequence decoders 12 (all Karlsruhe), isolated HMM recognizers 6, other classifiers 4, engine not stated 1; usual design HMM, 18 of 23 (confirmed, passages read). Known-item recall 1.0 in this run (2 of 2 prior EMG recognizers the target cites), 0.5 in the topic table's earlier run. Read: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8) (priors), [[6]](#ref-6) [concurrent], [[3]](#ref-3), [[7]](#ref-7) (state of the art).
- M13, recognizer speed and live operation (topic articulatory-signal-recognizer-runtime). Inclusion rule: the same 41 prior surface-EMG recognizers, classified by whether the main text times the recognizer (real-time factor, decoding or processing time, latency) or reports live operation. Topic counts: 6,075 unique studies slot-filled, 287 unique pattern-match candidates. Dated population: speed reported 0 of 23 with source text; live operation without a speed figure 1 (MUTE); online speech-activity detection mentioned without recognizer timing 1; 18 unresolved. Known-item recall 1.0 (1 of 1 prior live sEMG recognizer). Read: [[5]](#ref-5) (prior), [[9]](#ref-9) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Telaar, D., Wand, M., Gehrig, D., Putze, F., Amma, C., Heger, D., et al. “BioKIT - Real-time Decoder for Biosignal Processing.” *Proc. Interspeech 2014*, 2014, 2650-2654. doi:[10.21437/Interspeech.2014-567](https://doi.org/10.21437/Interspeech.2014-567). [wiki: isca-telaar14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-telaar14_interspeech/article.md)
2. <a id="ref-2"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
3. <a id="ref-3"></a>Wand, M., Schmidhuber, J. “Deep Neural Network Frontend for Continuous EMG-based Speech Recognition.” *Proc. Interspeech 2016*, 2016, 3032-3036. doi:[10.21437/Interspeech.2016-340](https://doi.org/10.21437/Interspeech.2016-340). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-neural-network-frontend-for-continuous-emg-based-speech-recognition) [wiki: isca-wand16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand16_interspeech/article.md)
4. <a id="ref-4"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341-353. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
5. <a id="ref-5"></a>Meltzner, G. S., Heaton, J. T., Deng, Y. “The MUTE Silent Speech Recognition System.” *Proc. Interspeech 2013 (Show and Tell)*, 2013, 761-763. <https://www.isca-archive.org/interspeech_2013/meltzner13_interspeech.html> [wiki: isca-meltzner13-mute](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner13-mute/article.md)
6. <a id="ref-6"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). [concurrent] [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
7. <a id="ref-7"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
8. <a id="ref-8"></a>Wand, M., Schulte, C., Janke, M., Schultz, T. “Array-based Electromyographic Silent Speech Interface.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2013)*, 2013, 89-96. doi:[10.5220/0004252400890096](https://doi.org/10.5220/0004252400890096). [wiki: doi-10.5220-0004252400890096](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0004252400890096/article.md)
9. <a id="ref-9"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)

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
- [`components/M13/articulatory-signal-recognizer-runtime.csv`](../../components/M13/articulatory-signal-recognizer-runtime.csv): M13 topic "articulatory-signal-recognizer-runtime", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Other sensors

- [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/) (2014). Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; claimed naturalness gain unmeasured.
- [Performance of the MVOCA Silent Speech Interface Across Multiple Speakers](../performance-of-the-mvoca-silent-speech-interface-across-multiple-speakers/) (2013). Three speakers reached 82.7-91.0% on a new 71-word minimal-pair set, matching no earlier test; ten-speaker magnetic recognition existed, and the voicing claim rests on read-aloud speech.
- [Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing](../preliminary-evaluation-of-a-silent-speech-interface-based-on-intra-oral-magnetic-sensing/) (2016). Below the best at publication (75.7% vs 95.90% word accuracy for the group's earlier magnet system on digits), but the first speech recognizer fed by a sealed in-mouth sensor unit; one speaker.
- [Structured neuronal encoding and decoding of human speech features](../structured-neuronal-encoding-and-decoding-of-human-speech-features/) (2012). Single units from STG and rAC/MOF and a sparse linear decoder are standard; the 93% vowel accuracy pools 606 units over 11 patients, behind per-patient decoding.
- [Toward a Silent Speech Interface Based on Unspoken Speech](../toward-a-silent-speech-interface-based-on-unspoken-speech/) (2012). About 40% on five imagined words with a consumer headset, below an earlier 45.5% from block-ordered recordings; this corpus was also block-recorded, so the result does not isolate imagery.
- [Towards an Intraoral-Based Silent Speech Restoration System for Post-laryngectomy Voice Replacement](../towards-an-intraoral-based-silent-speech-restoration-system-for-post-laryngectomy-voice-replacement/) (2017). Below the best at publication (about 85.5% vs 92.5% word accuracy on digits for the group's headset, same speaker), yet the best figure with magnets in the mouth; one speaker.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
