# Audio-visual voice command recognition in noisy conditions

Josef Chaloupka, Jan Nouza, Jindrich Zdansky. AVSP 2008 (International Conference on Auditory-Visual Speech Processing), 2008, pp. 25-30. [ISCA Archive](https://www.isca-archive.org/avsp_2008/chaloupka08_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Own Czech set: 35 speakers x 20 commands, web camera; 25 speakers train the models | Own small audio-visual corpus |  | ● Standard (Not released; no later result on it.) |
| M02 Teacher signal | Whole-word labels | Word or phone labels |  | ● Standard (No auxiliary supervision.) |
| M03 Train / calibrate | Whole-word two-stream HMMs, 14 states, 1 mixture (HTK) | HMM recognizers |  | ● Standard (One mixture because the corpus is small (Sec. 6).) |
| M04 Use-time act | Voiced commands; six NOISEX noises added at 21 to -4 dB segmental SNR, three reported | Clean recordings with additive noise |  | ● Standard (No recording in the home noise the use case names.) |
| M05 Sensing | Web camera, 30 fps, 640 x 460; 8 kHz microphone | Frontal camera and microphone |  | ● Standard (Face and mouth detection and 5 DCT lip features from the group's earlier work.) |
| M06 Decoding | Two-stream HMM weights stored per segmental SNR and noise type; model bank selected by an SNR estimate | Noise-dependent stream weights | 19 of 39 | ● Standard (Closest prior chose weights per NOISEX noise type and SNR for ten commands; fused output falls below the paper's own lip-only model in strong noise.) |
| M07 Runtime aids | Isolated words, no language model | – |  | – Not applicable (Closed 20-word set.) |
| M08 Output | One of 20 commands, toggling a device | Word class |  | ● Standard (No rejection of out-of-set speech stated.) |
| M09 Confirmation | None (offline evaluation) | – |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline evaluation) | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted command words | Prompted transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Weights chosen on 5 speakers separate from the 5 test speakers (Sec. 6); token count not stated | Separate data, 5 of the 8 that state it (19 of 27 do not) | 5 of 27 | ● Standard (Sec. 6 also calls the weight-finding data 'the test part'; test size not stated.) |
| M13 Hardware & limits | Not stated beyond feature extraction | – |  | ● Standard (Feature extraction 1.5 s per second of speech on a 3.4 GHz PC; decoding time and end-to-end latency not given.) |

</details>

## Verdict

There is no shared measure to rank this paper on: its headline, 67% audio-visual against 5% audio-only accuracy on 20 Czech commands at -4 dB segmental SNR in white or babble noise [[1]](#ref-1), comes from the authors' own set, used by no other work, and the closest earlier design, a ten-command recognizer with weights chosen per NOISEX noise type and SNR, already beat both single streams in nearly all conditions [[2]](#ref-2). The one changed component, two-stream HMM weights stored per segmental SNR (M06), is standard: 19 of 39 earlier audio-visual recognizers made stream weights depend on the noise (Appendix). Its stream weights were chosen on 5 speakers kept apart from the 5 scored in Table 1 (§6), as in 5 of the 8 earlier recognizers that say where they chose them (Appendix), so evaluation (M12) is standard. Even so, fused accuracy falls below the paper's own 79% lip-only models from 11 dB down in white noise and from 4 dB down in babble (Table 1), which the authors report without resolving (§7). What stands is that a webcam lip stream lifts a 20-word command set from near chance to two thirds correct in strong noise; what does not is a fusion that reaches the better single stream.

## Against the field, component by component

### M06 Fusion: stream weights stored per segmental SNR

**Usual approach:** Of 39 earlier audio-visual recognizers (Appendix), 27 weight the streams and 19 make the weights depend on the noise: 11 keep one weight per known SNR, as here, and 8 estimate it from stream reliability at test time; Miyajima et al. already estimated one weight per SNR and assumed the SNR is measured at test time [[3]](#ref-3). The paper differs only in keeping separately trained models per SNR, picked by an SNR estimate (§7).

**State of the art:** No later work reports on this command set. For the design, learned fusion beat oracle stream weighting in 2022: on LRS2 under additive noise, 16.09% average WER against 17.10% for oracle dynamic weights and 27.83% audio-only [[4]](#ref-4), a large-vocabulary task whose numbers do not transfer.

The closest prior, Gurbuz et al. [[2]](#ref-2), recognized ten device commands under eight NOISEX noises with a weight per noise type and level, applied to other noise segments, and its fusion exceeded "either individual subsystem" in nearly all cases. The target does not cite it (reference list). Against that yardstick the fusion here is weak: white noise gives 76% at 11 dB and 67% from 8 dB down, where the chosen audio weight is 0; babble gives 78% at 4 dB and 67% from 0 dB down (Table 1), all below the 79% visual-only models (§6), so switching to those models would gain 12 points<!--calc-->. The authors state the gap; retraining with audio weight 0 reached at most 69% (§7), pointing to the two-stream training rather than the weights. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own Czech set: 35 speakers x 20 commands, web camera; 25 speakers train the models | Own small audio-visual corpus | – | standard |
| M02 Training-only supervision | Whole-word labels | Word or phone labels | – | standard |
| M03 Training and adaptation | Whole-word two-stream HMMs, 14 states, 1 mixture (HTK) | HMM recognizers | – | standard |
| M04 Use-time action | Voiced commands; six NOISEX noises added at 21 to -4 dB segmental SNR, three reported | Clean recordings with additive noise | – | standard |
| M05 Sensors | Web camera, 30 fps, 640 x 460; 8 kHz microphone | Frontal camera and microphone | – | standard |
| M06 Processing and decoding | Two-stream HMM weights stored per segmental SNR and noise type; model bank selected by an SNR estimate | Noise-dependent stream weights (19) | – | standard |
| M07 Lexicon and LM | Isolated words, no language model | – | – | not applicable |
| M08 Output | One of 20 commands, toggling a device | Word class | – | standard |
| M09 Confirmation | None (offline evaluation) | – | – | not applicable |
| M10 Correction | None (offline evaluation) | – | – | not applicable |
| M11 Reference construction | Prompted command words | Prompted transcripts | – | standard |
| M12 Evaluation | Weights chosen on 5 speakers separate from the 5 test speakers (Sec. 6); token count not stated | Separate data, 5 of the 8 that state it (19 of 27 do not) (5) | – | standard |
| M13 Device and cost | Not stated beyond feature extraction | – | – | standard |

## Where the claims outrun the evidence

- Real-time use. Feature extraction alone takes about 1.5 s per second of speech, from which the authors conclude the recognizer works "in real conditions" (§7); that is slower than real time before decoding.
- Noise-specific weights. Table 1 tunes weights separately for white, babble and car noise, but the deployed module uses the babble-noise weights, on the authors' expectation that room noise resembles babble (§7), so the white and car columns do not describe it.

- Test size. The number of test utterances is not stated (§6); with one utterance per word and speaker the 5 test speakers give 100 tokens, so the 2 to 4 point audio-visual gains at 20 dB (Table 1) are 2 to 4 utterances<!--calc-->.

## What the field needs next

- M12: give token counts with binomial intervals, and state unambiguously that the weights come from the 5 weight-finding speakers.
- M06: compare the per-SNR model bank with one model whose weight is estimated per utterance from stream reliability, and require fused accuracy to reach the better single stream at every SNR [[2]](#ref-2).
- M04: record the commands in the household noises the use case names (television, heating) instead of adding NOISEX noise.

## Questions for the authors

- Section 6 says the weights were chosen on "the test part" of the database and, in the same section, on 5 speakers separate from the last 5 that were scored: which holds?
- How many utterances per word and speaker does the test set hold?
- What does the deployed module, with babble weights, reach in white and car noise?
- Why do two-stream models with audio weight 0 stay 10 or more points below the visual-only models?

## Appendix: literature search

**M06 avsr-stream-fusion-and-weighting** (topic table, appended). Inclusion rule: audio-visual speech recognizers (camera and microphone, a recognizer scored on speech, both streams combined), dated against the target's 2008-09 (prior before 2008-03, [concurrent] 2008-03 to 2009-03); candidates are the 332 records dated up to 2009 whose title or record names lip reading, speechreading, visual, audio-visual, bimodal or multimodal speech, plus the earlier populations of this topic table; perception, synthesis, corpus-only, enhancement-only, speaker-identification and lip-only recognizers excluded; versions count once. Topic table counts: slot-filled 7,345 unique studies, pattern match 349. This review's population: 39 prior and 4 [concurrent] studies included, every candidate with an include or exclude decision. Designs, labelled from keyword matches read at the matching passage (pattern match, upper bounds, related-work mentions can count): stream-weighted fusion 27 of 39; noise-dependent weights 19 of 39 (per-SNR weight with the SNR known 11, estimated from stream reliability at test time 8). Known-item recall of the noise-dependent label: 1.0 (5 of 5 earlier studies known to adapt weights to noise). Read in full or at the deciding passage: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); state of the art [[4]](#ref-4).

**M12 avsr-stream-weight-selection-data** (new topic). Inclusion rule: the 27 prior stream-weighted recognizers of the M06 population above, labelled by the data on which the weights were chosen (separate development, held-out or training data or other noise segments; the scored test set; not stated in the matched passages); versions count once. Counts (pattern match, unique studies): population 27; not stated 19; separate data 5 (5 of the 8 that state it); test set 3. Gurbuz et al. count as separate data for their Set 2 results; their Set 1 results use weights chosen on the same data. Read: as for M06.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chaloupka, J., Nouza, J., Zdansky, J. “Audio-visual voice command recognition in noisy conditions.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 25-30. <https://www.isca-archive.org/avsp_2008/chaloupka08_avsp.html> Target. [wiki: isca-chaloupka08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chaloupka08_avsp/article.md)
2. <a id="ref-2"></a>Gurbuz, S., Patterson, E. K., Tufekci, Z., Gowdy, J. N. “Lip-reading from parametric lip contours for audio-visual speech recognition.” *Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-308](https://doi.org/10.21437/Eurospeech.2001-308). Prior; closest earlier design; not cited by the target. [wiki: isca-gurbuz01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gurbuz01_eurospeech/article.md)
3. <a id="ref-3"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *ICSLP 2000*, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; per-SNR stream weights estimated on training data. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
4. <a id="ref-4"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-based large-vocabulary audio-visual speech recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; related earlier report by the same authors: arXiv 2109.04894. [later] [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
5. <a id="ref-5"></a>Dupont, S., Luettin, J. “Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database.” *ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; weights optimized on a development set per test condition. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Audio-visual speech recognition in challenging environments.” *Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; stream exponent on a held-out set. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
7. <a id="ref-7"></a>Barker, J., Shao, X. “Audio-visual speech fragment decoding.” *International Conference on Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; baseline weights tuned on the test set, stated as an upper limit. [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M12/avsr-stream-weight-selection-data.csv`](../../components/M12/avsr-stream-weight-selection-data.csv): M12 topic "avsr-stream-weight-selection-data", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [The challenge of multispeaker lip-reading](../the-challenge-of-multispeaker-lip-reading/) (2008). Evaluation and MLLR adaptation are standard: both were measured before; two conflicting speaker-independent AAM figures (0.21 vs a Table 2 mean of 0.083).
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.
- [Phoneme-to-Viseme Mapping for Visual Speech Recognition](../phoneme-to-viseme-mapping-for-visual-speech-recognition/) (2012). Five viseme maps as HMM units: standard; one corpus, one split, no spread, repeating the authors' 2011 four-map ranking. Jeffers leads on class count, as the authors note.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
