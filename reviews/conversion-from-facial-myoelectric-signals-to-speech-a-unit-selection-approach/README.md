# Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach

Marlene Zahner, Matthias Janke, Michael Wand, Tanja Schultz. Interspeech, 2014. [doi:10.21437/Interspeech.2014-300](https://doi.org/10.21437/Interspeech.2014-300)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audible reading of prompted broadcast-news sentences | Read prompted sentences |  | ● Standard |
| M02 Teacher signal | Parallel audio; EMG LDA trained on phone labels | Parallel acoustic recording |  | ● Standard |
| M03 Train / calibrate | Session-dependent, about 26-31 min training per session | Session- or speaker-dependent training |  | ● Standard |
| M04 Use-time act | Audible speech only | Audible speech for training; some priors test silent speech |  | ● Standard (No silent test, unlike [@toth2009emg].) |
| M05 Sensing | 6 single electrodes, or 35-channel arrays cut to 18 by inspection | Few surface electrodes |  | ● Standard |
| M06 Decoding | Label-free unit selection of EMG/audio segments, Viterbi | Frame-wise GMM or HMM regression | 7 of 23 | ● Standard (Cost structure as in [@hueber2008segvocoder], without its phone constraint.) |
| M07 Runtime aids | None | None in direct mapping |  | – Not applicable |
| M08 Output | MLSA vocoder or concatenated training waveforms | Vocoder parameters or waveform |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Synchronous audible recording | Parallel audible recording |  | ● Standard |
| M12 Evaluation | MCD and voicing accuracy on 10-20 evaluation utterances per session | MCD on held-out utterances |  | ● Standard (Settings swept on the evaluation utterances; no listening test.) |
| M13 Hardware & limits | Conversion time not given | Offline laboratory setup |  | ✕ Not reported (A later exhaustive-search variant ran at about 47.4 times real time [@diener2015codebook].) |

</details>

## Verdict

On the two single-electrode sessions it shares with the group's frame-wise Gaussian mapping, unit selection scored 5.75 and 5.19 dB mel-cepstral distortion against 5.92 and 5.6 that the target reports for the 2012 Gaussian mapping (Sec. 4.5) [[1]](#ref-1) [[2]](#ref-2), a lead of 0.17 and 0.41 dB<!--calc--> that puts it level with, not clearly ahead of, the best prior result; today the same four sessions reach 4.71 dB mean with a later codebook-clustered variant [[3]](#ref-3), scored after time alignment, and on six sessions that include these four a deep network beats unit selection, 5.21 against 5.42 dB [[4]](#ref-4). The one changed component, the EMG-to-acoustic mapping (M06), is standard: an articulatory target cost, an acoustic concatenation cost and a Viterbi search over a unit dictionary were already used for ultrasound [[5]](#ref-5), and lookup or unit selection was the design of 5 of 23 earlier articulatory-to-speech decoders (Appendix). What is new is dropping the phone constraint inside a cost-plus-Viterbi unit selection, untested in the paper. The strongest overreach is the motivation: improved naturalness and a natural F0 contour (Sec. 1, Abstract) go unmeasured (Sec. 4.3), and the authors defer listening tests themselves (Sec. 5).

## Against the field, component by component

### M06 Processing and decoding: segment unit selection instead of frame-wise mapping

**Usual approach:** before 2014-03, 7 of 23 articulatory-to-speech decoders used frame-wise Gaussian or HMM regression, including all three earlier EMG systems, from the same group [[6]](#ref-6) [[7]](#ref-7) [[2]](#ref-2); 5 of 23 used lookup or unit selection, and of these only Hueber et al. and its predecessor combine both costs with Viterbi (Appendix). Hueber et al. selected diphones by a visual target cost and an acoustic concatenation cost with Viterbi, driven by an HMM phone recogniser [[5]](#ref-5); Felps et al. looked up frames only among units of the known phone [[8]](#ref-8), extending Kaburagi and Honda, who ran their lookup with and without phoneme categorization [[9]](#ref-9). The paper keeps both costs and Viterbi but cuts units as fixed-width EMG windows without phone labels (Sec. 3).

**State of the art:** on the same four sessions, a later variant from the same group with cosine-distance exhaustive search and codebook clustering gives 4.71 dB mean (2015, [later]) [[3]](#ref-3); it aligns output and reference by dynamic time warping before scoring, which the target does not (Sec. 4.3), so its numbers are not on the target's scale. On six sessions that add two large sessions to these four, re-split with a development set and time-aligned, a deep network leads with 5.21 dB, unit selection 5.42, Gaussian mapping 5.69 [[4]](#ref-4).

Whether removing the phone constraint helps is open. Hueber et al. note that with phone-driven selection a recognition error "will necessarily corrupt the synthesis" (Sec. 3.3) [[5]](#ref-5); Kaburagi and Honda's listeners preferred speech synthesized with phoneme categorization in 84% of cases [[9]](#ref-9). The paper has no phone-constrained variant (Sec. 4.5). The gain over Gaussian mapping is the paper's only comparative result, and it is small: 0.17 dB on 20 utterances and 0.41 dB on 13<!--calc-->, one run each, after unit and stacking settings were chosen on those utterances (Sec. 2, Fig. 4, Fig. 7). The later six-session comparison with a development split repeats the ordering [[4]](#ref-4). Verdict: standard; the design has a prior in another articulatory signal, and the lead is not shown to exceed run-to-run or selection effects.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible reading of prompted broadcast-news sentences | Read prompted sentences | – | standard |
| M02 Training-only supervision | Parallel audio; EMG LDA trained on phone labels | Parallel acoustic recording | – | standard |
| M03 Training and adaptation | Session-dependent, about 26-31 min training per session | Session- or speaker-dependent training | – | standard |
| M04 Use-time action | Audible speech only | Audible speech for training; some priors test silent speech | – | standard |
| M05 Sensors | 6 single electrodes, or 35-channel arrays cut to 18 by inspection | Few surface electrodes | – | standard |
| M06 Processing and decoding | Label-free unit selection of EMG/audio segments, Viterbi | Frame-wise GMM or HMM regression (7) | Later cosine-distance codebook variant, 4.71 dB mean MCD on the same four sessions, time-aligned scoring (2015) [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None in direct mapping | – | not applicable |
| M08 Output | MLSA vocoder or concatenated training waveforms | Vocoder parameters or waveform | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Synchronous audible recording | Parallel audible recording | – | standard |
| M12 Evaluation | MCD and voicing accuracy on 10-20 evaluation utterances per session | MCD on held-out utterances | – | standard |
| M13 Device and cost | Conversion time not given | Offline laboratory setup | – | not reported |

## Where the claims outrun the evidence

- **Naturalness.** The paper's stated main benefit is "an improved naturalness" (Sec. 1), and the Abstract says the F0 problem "may also be tackled". F0 is scored only as a voiced/unvoiced decision (Sec. 4.3), around 75% for EMG input (Sec. 4.5); no contour error, no listening test, as the authors concede (Sec. 5).
- **Settings chosen on the test utterances.** Each session has only a train and an evaluation set (Sec. 2). Stacking widths (Fig. 4), unit widths and shifts (Fig. 7) are swept on the evaluation utterances, and the configuration behind 5.75 and 5.19 is not named. The stacking sweep at default unit settings reaches 6.03 dB mean with TD20 (Sec. 4.5, Fig. 4), the Conclusions 5.4 (Sec. 5), with settings unstated.
- **Amount of data.** The Abstract promises to "investigate what amount of data is necessary"; no training-size sweep is reported, only an audio-to-audio oracle at 4.14 dB (Sec. 4.4).
- **Silent speech.** All EMG is from audible speech (Sec. 2), as the authors state; the group's earlier Gaussian mapping was also tested on mouthed utterances [[6]](#ref-6).

## What the field needs next

- M06: label-free against phone-constrained unit selection on the same sessions, settings fixed on a development split.
- M12: listener intelligibility and naturalness tests and F0 contour error, unit selection against Gaussian mapping.
- M13 with M04: conversion time and latency on silently mouthed EMG; a later exhaustive-search variant ran at about 47.4 times real time [[3]](#ref-3).

## Questions for the authors

- Which stacking width, unit width and unit shift produced 5.75 and 5.19 dB, and were they chosen on the evaluation utterances?
- Were the 2012 Gaussian-mapping values computed on the same evaluation utterances and features?
- How long does conversion take with the 100-path Viterbi limit?

## Appendix: literature search

- **M06 articulatory-to-acoustic-mapping-family.** Inclusion rule: decoders that synthesize speech audio or acoustic synthesis parameters (spectrum or F0) from measured articulatory signals (EMA, PMA, ultrasound with or without lip video, surface EMG); excluded: acoustic-to-articulatory inversion, talking heads, recognisers, body-conducted or acoustic input (NAM, voice conversion), synthesizers driven by targets rather than measurements, corpora and reviews; versions merged by title; prior = first public before 2014-03, [concurrent] 2014-03 to 2015-03. Keyword matches: 140 unique studies (slot-filled 7,345). Population: 23 prior unique studies (13 with source text, 10 without; Janke et al. 2012 and Nakamura et al. 2011 added from the target's references). Frame-wise Gaussian or HMM regression 7; lookup or unit selection 5, of which 2 (Hueber 2007, 2008) use target cost, concatenation cost and Viterbi constrained by recognised phones, 1 (Felps 2010) restricts the search to the known phone, 1 (Kaburagi and Honda 1998) runs with and without phoneme categorization, and 1 (Felps et al. 2012) has no source text; networks 4; model-based synthesizers 4; linear 1; unclassified 2. Surface-EMG input: 3 of 23, all from the target's group, all frame-wise. Excluded citations of the target: voice conversion (refs. 4, 13), NAM conversion (ref. 7), text-to-speech (ref. 6), EMG recognisers and classifiers (refs. 2, 9, 10, 11, 16, 17, 18). Tier: confirmed. Read in full: [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6); state of the art: [[3]](#ref-3), [[4]](#ref-4). Known-item recall: 1.0 (1 of 1 cited decoder with source text).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zahner, M., Janke, M., Wand, M., Schultz, T. “Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach.” *Proc. Interspeech 2014*, 2014, 1184-1188. doi:[10.21437/Interspeech.2014-300](https://doi.org/10.21437/Interspeech.2014-300). Target. [wiki: isca-zahner14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zahner14_interspeech/article.md)
2. <a id="ref-2"></a>Janke, M., Wand, M., Nakamura, K., Schultz, T. “Further Investigations on EMG-to-Speech Conversion.” *Proc. IEEE ICASSP 2012*, 2012, 365-368. doi:[10.1109/ICASSP.2012.6287892](https://doi.org/10.1109/ICASSP.2012.6287892). Values as reported by the target (Sec. 4.5).
3. <a id="ref-3"></a>Diener, L., Janke, M., Schultz, T. “Codebook Clustering for Unit Selection based EMG-to-Speech Conversion.” *Proc. Interspeech 2015*, 2015, 2420-2424. doi:[10.21437/Interspeech.2015-523](https://doi.org/10.21437/Interspeech.2015-523). [later] [wiki: isca-diener15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-diener15_interspeech/article.md)
4. <a id="ref-4"></a>Janke, M. “EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals.” *Dissertation, Karlsruhe Institute of Technology*, 2016. <https://publikationen.bibliothek.kit.edu/1000054490> [later]
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md)
6. <a id="ref-6"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652-655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques) [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
7. <a id="ref-7"></a>Nakamura, K., Janke, M., Wand, M., Schultz, T. “Estimation of Fundamental Frequency from Surface Electromyographic Data: EMG-to-F0.” *Proc. IEEE ICASSP 2011*, 2011, 573-576. doi:[10.1109/ICASSP.2011.5946468](https://doi.org/10.1109/ICASSP.2011.5946468).
8. <a id="ref-8"></a>Felps, D., Geng, C., Berger, M., Richmond, K., Gutierrez-Osuna, R. “Relying on critical articulators to estimate vocal tract spectra in an articulatory-acoustic database.” *Proc. Interspeech 2010*, 2010, 1990-1993. doi:[10.21437/Interspeech.2010-564](https://doi.org/10.21437/Interspeech.2010-564). [wiki: isca-felps10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-felps10_interspeech/article.md)
9. <a id="ref-9"></a>Kaburagi, T., Honda, M. “Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database.” *Proc. ICSLP 1998*, 1998, paper 0425. doi:[10.21437/ICSLP.1998-357](https://doi.org/10.21437/ICSLP.1998-357). [wiki: isca-kaburagi98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kaburagi98_icslp/article.md)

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


## More reviews in Other sensors

- [Structured neuronal encoding and decoding of human speech features](../structured-neuronal-encoding-and-decoding-of-human-speech-features/) (2012). Single units from STG and rAC/MOF and a sparse linear decoder are standard; the 93% vowel accuracy pools 606 units over 11 patients, behind per-patient decoding.
- [Multimodal Deep Learning](../multimodal-deep-learning/) (2011). Best visual-only AVLetters result when published (64.4% vs 58.85%), now well behind (81.85%); the lead comes from audio used only in training, with extra unlabeled data.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
