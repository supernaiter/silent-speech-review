# Articulatory Synthesis of French Connected Speech from EMA Data

Toutios, A., Narayanan, S. S. Proc. Interspeech 2013, 2013, pp. 2738-2742. DOI: [10.21437/Interspeech.2013-628](https://doi.org/10.21437/Interspeech.2013-628)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read French sentences, one speaker | Parallel recordings, same speaker |  | – Not applicable (Nothing is learned.) |
| M02 Teacher signal | None | Paired audio |  | – Not applicable (No learned mapping.) |
| M03 Train / calibrate | Grid rescaled, registered manually on MRI | Per-speaker training |  | ● Standard (Precedent [@albawab2009deriving].) |
| M04 Use-time act | Overt read speech | Overt read speech |  | ● Standard (–) |
| M05 Sensing | AG500, 4 tongue, jaw and lip sensors | EMA midsagittal sensors |  | ● Standard (Larynx not observed.) |
| M06 Decoding | Per-frame model fit, physical simulation, rule-corrected constrictions | Mapping learned from parallel recordings | 17 of 21 | ● Standard (Model-based in 3 of 21 earlier systems.) |
| M07 Runtime aids | Transcription and audio-timed boundaries; F0 copied | F0 from the recording |  | ● Standard (Phone labels are oracle input.) |
| M08 Output | Simulator waveform | Vocoder waveform |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Recording transcribed before each rating | Recorded speech |  | ● Standard (Primes the rating.) |
| M12 Evaluation | 1-5 ratings, 12 listeners, no anchor | Spectral distortion or listener tests |  | ● Standard (No open transcription.) |
| M13 Hardware & limits | Lab articulograph and MRI | Lab articulograph |  | ● Standard (–) |

</details>

## Verdict

At publication the result had no shared measure: 12 crowd listeners rated ten resynthesized French sentences 2.58 for intelligibility and 2.84 for naturalness on a 1-5 scale [[1]](#ref-1), the closest earlier physical-model resynthesis from articulography reported only a mel-cepstral distortion of 8.08 on 102 English sentences [[2]](#ref-2), and today the best articulography-to-speech output, from a data-driven neural synthesizer also given F0 from the recording, is transcribed by listeners at 18.5% word error [[3]](#ref-3), a measure this paper did not take. The one changed component, a physical vocal-tract simulation driven by model parameters fitted frame by frame to the sensors, is standard: 3 of 21 earlier systems in this setting used a model-based synthesizer driven by measured articulation, and Al Bawab et al. had applied it to connected English sentences (Appendix). What the paper adds over Al Bawab et al., who report spectral distortion and an informal perceptual impression [[2]](#ref-2), and over the authors' VCV study, which ran no formal perceptual assessment [[4]](#ref-4), is a formal listener rating, not a new capability. Its claim that the model "can be used effectively to synthesize connected speech" (Sec. 5) is not supported: the ratings have no anchor or baseline, and the glottis and velum controls and the timing and size of the forced constrictions come from the transcription and the recorded audio. The stated aim of copying measured articulation, to expose "imperfections of the core function" of the synthesizer (Sec. 1), is not met as run: the authors found the area functions derived from EMA "sometimes not precise enough" and replaced the constrictions by rule (Sec. 3.3).

## Against the field, component by component

### M06 Processing: physical simulation driven by fitted articulatory-model parameters

**Usual approach:** 17 of 21 earlier systems that synthesized speech from measured articulation learned the mapping from parallel recordings of the same speaker, by lookup or unit selection, Gaussian-mixture or hidden-Markov regression, or small networks [[5]](#ref-5), [[6]](#ref-6) (Appendix). This paper instead fits the oral parameters of Maeda's geometric model to the sensors by least squares, frame by frame, and runs Maeda's time-domain simulation on the resulting 17-section area function; nothing is learned from the speaker's audio.

**State of the art:** the best articulography-to-speech result today is 18.5% listener transcription word error on 60 test sentences of one English speaker, from a 2022 neural synthesizer fed F0 estimated from the recording [[3]](#ref-3) [later]. The metrics differ, so the gap has no size.

The route existed before (Appendix). Al Bawab et al. adapted Maeda's model to a speaker from articulograph data alone and synthesized 102 English sentences through a physical model, with pitch and energy from the recording and nasal coupling from a velum sensor [[2]](#ref-2). Steiner and Richmond took a related, target-driven route: articulograph trajectories of German sentences set only the timing of gestural scores over phone targets, with F0 copied [[7]](#ref-7); it is not counted. The authors' VCV study used the same speaker and dataset, a closely related fit (lip protrusion from the lower-lip sensor only, data at 100 Hz) and the same friction-noise scheme, with no formal perceptual assessment (Sec. 2-3 of [[4]](#ref-4)). Voiced and nasal consonants in full utterances (Sec. 1) are new for Maeda's simulator, not for the route [[2]](#ref-2). With no comparison against a learned mapping on the same recordings, the paper gives no evidence that the route is better or worse than the usual one. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read French sentences, one speaker | Parallel recordings, same speaker | – | not applicable |
| M02 Training-only supervision | None | Paired audio | – | not applicable |
| M03 Training and adaptation | Grid rescaled, registered manually on MRI | Per-speaker training | – | standard |
| M04 Use-time action | Overt read speech | Overt read speech | – | standard |
| M05 Sensors | AG500, 4 tongue, jaw and lip sensors | EMA midsagittal sensors | – | standard |
| M06 Processing and decoding | Per-frame model fit, physical simulation, rule-corrected constrictions | Mapping learned from parallel recordings (17) | – | standard |
| M07 Lexicon and LM | Transcription and audio-timed boundaries; F0 copied | F0 from the recording | – | standard |
| M08 Output | Simulator waveform | Vocoder waveform | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Recording transcribed before each rating | Recorded speech | – | standard |
| M12 Evaluation | 1-5 ratings, 12 listeners, no anchor | Spectral distortion or listener tests | – | standard |
| M13 Device and cost | Lab articulograph and MRI | Lab articulograph | – | standard |

## Where the claims outrun the evidence

- The listening test has no reference point. Listeners transcribed the natural recording of each sentence and then rated the synthetic one (Sec. 4); no natural, vocoded or data-driven version was rated and the synthetic output was not transcribed, so the ratings describe sentences the listener had just transcribed. Seven of the ten sentences score below 3 for intelligibility, down to 1.75 (Table 1)<!--calc-->. The authors call the scores "not very high but considered encouraging" (Sec. 4); "used effectively" (Sec. 5) goes beyond that.
- The output is not driven by the sensors alone. The inputs include the phonetic transcription and the recorded F0 (Sec. 4); glottal opening is timed from consonant boundaries "as seen on the spectrogram" (Sec. 3.1) and velum area is set by phone class (Sec. 3.2). Copied F0 is common [[2]](#ref-2), [[3]](#ref-3); phone labels and audio-timed boundaries are not.
- Sec. 3.3 forces stop constrictions to 0.001 cm2 up to 70% of the segment and fricatives to 0.1 cm2, replacing the sensor-derived values (Fig. 5), so the ratings reflect these rules as much as the simulator; no uncorrected condition is reported.

## What the field needs next

- M06: the physical route against a learned mapping [[6]](#ref-6) on the same recordings and copied F0, scored by open transcription.
- M07: voicing, nasality and constriction class predicted from the sensors (a velum sensor, as in [[2]](#ref-2)) instead of the transcription, with the loss against the oracle version.
- M12: ratings anchored by natural and vocoded versions, from listeners new to the sentence.

## Questions for the authors

- Were the consonant boundaries of Sec. 3.1 and 3.3 placed manually or by forced alignment?
- How do the ratings change without the corrections of Sec. 3.3?
- How many crowd workers were screened to keep 12?
- How sensitive is the output to the manual registration of Sec. 2.2?

## Appendix: literature search

- M06, articulatory-to-acoustic-mapping-family. Inclusion rule: decoders that synthesize speech audio or acoustic synthesis parameters from measured articulatory signals (EMA, PMA, ultrasound with or without lip video, surface EMG), classified by the mapping; a physical vocal-tract simulation driven by measured articulation is a model-based synthesizer. Excluded: acoustic-to-articulatory inversion, talking heads, recognisers, synthesizers driven by targets, rules or gestural scores not fitted to measurements, corpora and reviews; versions merged by title. Prior: first public before 2013-02; [concurrent] 2013-02 to 2014-02. Topic table counts: 7,345 slot-filled unique studies, 140 keyword-matched unique studies (all years). Prior population: 21 unique studies (design labels confirmed for 11 of 21 from their own methods sections, 10 assigned from the works that cite them): lookup or unit selection 5, Gaussian-mixture or hidden-Markov regression 7, networks 4, linear 1, model-based synthesizer 3, unclassified 1; data-driven mapping from parallel recordings 17 of 21. Model-based priors on connected sentences: 2 of 3 (Al Bawab et al. 2009 and the 2008 mapping it reruns as baseline on the same sentences). Excluded after reading: [[7]](#ref-7), whose vocal-tract shapes come from phone targets with only the timing fitted to the articulograph. [Concurrent]: 1 (Aryal and Gutierrez-Osuna, ICASSP 2013, unclassified). Known-item recall: 1.0 (1 of 1 decoder in the setting cited by the target). Deciding priors read: [[2]](#ref-2), [[4]](#ref-4); state of the art read: [[3]](#ref-3). Every candidate's decision is listed in the audit.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Toutios, A., Narayanan, S. S. “Articulatory Synthesis of French Connected Speech from EMA Data.” *Proc. Interspeech 2013*, 2013, 2738-2742. doi:[10.21437/Interspeech.2013-628](https://doi.org/10.21437/Interspeech.2013-628). Target. Version of record, ISCA archive. [wiki: isca-toutios13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios13_interspeech/article.md)
2. <a id="ref-2"></a>Al Bawab, Z., Turicchia, L., Stern, R. M., Raj, B. “Deriving Vocal Tract Shapes from Electromagnetic Articulograph Data via Geometric Adaptation and Matching.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-589](https://doi.org/10.21437/Interspeech.2009-589). [wiki: isca-bawab09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bawab09_interspeech/article.md)
3. <a id="ref-3"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
4. <a id="ref-4"></a>Toutios, A., Maeda, S. “Articulatory VCV Synthesis from EMA Data.” *Proc. Interspeech 2012*, 2012, 2566-2569. doi:[10.21437/Interspeech.2012-664](https://doi.org/10.21437/Interspeech.2012-664). [wiki: isca-toutios12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios12_interspeech/article.md)
5. <a id="ref-5"></a>Kaburagi, T., Honda, M. “Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-357](https://doi.org/10.21437/ICSLP.1998-357). [wiki: isca-kaburagi98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kaburagi98_icslp/article.md)
6. <a id="ref-6"></a>Toda, T., Black, A. W., Tokuda, K. “Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model.” *Speech Communication*, 2008, 50(3), 215-227. doi:[10.1016/j.specom.2007.09.001](https://doi.org/10.1016/j.specom.2007.09.001).
7. <a id="ref-7"></a>Steiner, I., Richmond, K. “Towards unsupervised articulatory resynthesis of German utterances using EMA data.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-590](https://doi.org/10.21437/Interspeech.2009-590). [wiki: isca-steiner09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-steiner09_interspeech/article.md)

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
- [`components/M06/articulatory-to-acoustic-mapping-family.csv`](../../components/M06/articulatory-to-acoustic-mapping-family.csv): M06 topic "articulatory-to-acoustic-mapping-family", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.
- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (decoding standard); test-word frames trained the CNN, inflating its PCA comparison (evaluation behind).
- [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/) (2014). Level with the best live result: 96.67-100% on 60 trained silent phrases vs 95-100% from ultrasound in 2011; first with an articulograph, but no trial count and speaker-confounded feature claims.
- [Resolution limits on visual speech recognition](../resolution-limits-on-visual-speech-recognition/) (2014). Resolution sweep is standard: block sizes compared before, resilience replicated, but tracking stays at full resolution and Table 4 barely backs the 4-pixel threshold for T2.
- [Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions](../robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions/) (2014). No shared benchmark: only this group used its XM2VTS isolated-digit test. The stream weighting repeats the authors' 2007 method, and its 'significant' edge over another dynamic method is untested.
- [Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?](../which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading/) (2014). Below whole-word lip-reading on the same alphabet data (about 42% vs 83-92%); its per-talker visemes help only 2 of 4 talkers, and its 'Lee is best' ranking conflicts with its own table.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
