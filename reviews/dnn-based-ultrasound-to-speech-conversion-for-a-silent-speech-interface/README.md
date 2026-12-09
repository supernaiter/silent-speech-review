# DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface

Csapó TG, Grósz T, Gosztolya G, Tóth L, Markó A. Proc. Interspeech 2017, 3672–3676. [doi:10.21437/Interspeech.2017-939](https://doi.org/10.21437/Interspeech.2017-939)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences, one speaker | Read sentences, one speaker |  | ● Standard (–) |
| M02 Teacher signal | MGC-LSP plus gain from parallel audio | Paired audio targets |  | ● Standard (–) |
| M03 Train / calibrate | Not reported (data size, split, runs) | Per-speaker training |  | ✕ Not reported (Secs. 2.1, 2.6, 4.) |
| M04 Use-time act | Vocalized reading; silent speech left to future work | Vocalized speech |  | ● Standard (–) |
| M05 Sensing | Ultrasound, 82 fps; lip video unused | Ultrasound with lip images, of 8 prior | 8 of 8 | ▼ Behind (–) |
| M06 Decoding | 5x1000 DNN on pixels; correlation mask; 5 frames | Non-network mapping, of 8 prior | 6 of 8 | ● Standard (–) |
| M07 Runtime aids | None (frame-wise regression) | None |  | – Not applicable (–) |
| M08 Output | F0 copied from the recording | Excitation not from the test utterance, of 8 prior | 3 of 8 | ▼ Behind (–) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (–) |
| M10 Correction | None (offline) | – |  | – Not applicable (–) |
| M11 Eval reference | Vocoder analysis of the parallel recorded speech | Paired audio |  | ● Standard (–) |
| M12 Evaluation | Development-set NMSE/R2; MUSHRA | Held-out spectral distance, of 8 prior | 4 of 8 | ▼ Behind (–) |
| M13 Hardware & limits | Laboratory, offline | Laboratory setup |  | ● Standard (–) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the mapping stage (M06): a 5-hidden-layer network regresses 13 vocoder parameters from ultrasound pixels or a correlation-ranked pixel subset. M06 is standard: it departs from the non-network mapping of 6 of the 8 earlier ultrasound-to-speech studies (Appendix), but MLP regression from tongue images [[2]](#ref-2), a deep network on ultrasound vowel images [[3]](#ref-3), correlation-ranked inputs [[4]](#ref-4) and deep regression from articulography [[5]](#ref-5) came first. The gain is small: development-set NMSE 0.384 to 0.380, 1.0% relative<!--calc-->, no significant listener difference (Sec. 4.2.2), one speaker. The output (M08) is behind: F0 is copied from the recording, as the authors state (Sec. 2.2), while three earlier systems synthesized without the test utterance's excitation. Evaluation (M12) is behind: scores come from the model-selection set, while four earlier studies scored held-out data. Lip video, used by all 8 earlier studies, is recorded but unused (M05 behind; Sec. 2.1).

## Against the field, component by component

### M06 Processing: mapping network and image input

**Usual approach:** Of the 8 studies before 2017-02, 3 decode phones then select units [[6]](#ref-6), 3 map with GMM or HMM joint densities [[7]](#ref-7) [[8]](#ref-8) [[9]](#ref-9), and 2 regress spectral frequencies with one small MLP per output [[2]](#ref-2) [[4]](#ref-4); 7 of 8 feed PCA EigenTongues, and none falls in the [concurrent] window (Appendix). The paper uses a 5×1000 ReLU network on 7616 pixels (Sec. 2.6).

**State of the art:** Tongue2Speech (2026, [later]) learns a 3D spatio-temporal encoder with a Transformer: 15.93% Whisper-Medium WER for one speaker [[10]](#ref-10); the paper reports no WER.

Across sensors, 3 hidden layers of 100 units had matched a GMM on articulography in 2014 [[5]](#ref-5), and the authors note earlier DNN work (Sec. 1). The correlation-based selection (Sec. 2.4) has a precedent in a paper they cite for vocoder settings (Sec. 3), which ranks autoencoder features by linear correlation with each output [[4]](#ref-4); the target ranks raw pixels once for all 13 outputs. Its separate-network arm, credited to that paper (Sec. 2.6), was already used by [[2]](#ref-2); joint training wins, NMSE 0.384 against 0.409 (6.1% lower)<!--calc-->.

Five frames of a 20% mask fill the 7616 inputs of one frame. The mask alone raises NMSE to 0.441, 14.8% worse<!--calc-->; context brings it to 0.380, and Eigentongues with five frames reach 0.402 (Table 1). Verdict: standard; every ingredient has a prior, with one speaker and no repeat runs reported.

### M08 Output: excitation source

**Usual approach:** Three earlier systems synthesize without the test utterance's excitation: a pitch template from another training sentence [[6]](#ref-6), image-predicted voicing with constant pitch [[7]](#ref-7), or white noise [[9]](#ref-9); two copy it, for an XAB comparison [[8]](#ref-8) or from EGG [[4]](#ref-4) (Appendix). The paper uses "the original F0 extracted from the input" (Sec. 2.2).

**State of the art:** Tongue2Speech (2026) predicts mel spectrograms and converts them with HiFi-GAN [[10]](#ref-10), with no reference excitation<!--calc-->.

Natural excitation suits ranking spectral mappings, as Hueber et al. used it [[8]](#ref-8), but not absolute quality. The authors cite voicing prediction (Sec. 5): 0.82 frame accuracy from images [[7]](#ref-7), partly corpus effects by its authors' account. Verdict: behind the best comparable work [[7]](#ref-7); 3 of 8 earlier studies meet the condition; 2 copied excitation.

### M12 Evaluation: test set and listener measure

**Usual approach:** Of the 8 earlier studies, 4 score spectral distance on data unused in model selection, 2 have listeners transcribe speech synthesized from images [[7]](#ref-7) [[9]](#ref-9) (a third, from correct phone labels [[6]](#ref-6)), and 0 use MUSHRA (Appendix). The paper scores the development set (Table 1) that chose the models (Sec. 4.1), then runs the first MUSHRA here, 23 listeners (Sec. 4.2.2).

**State of the art:** Whisper-Medium WER (2026): 15.93% for one speaker, 31.64% for speakers seen in training, 27.62–46.07% for held-out speakers after fine-tuning [[10]](#ref-10); no WER in the paper.

The best comparable work [[9]](#ref-9) scored two speakers by 8-fold cross-validation and had 10 listeners transcribe 30 sentences of one, finding no method intelligible "in a systematic manner". Verdict: behind; four earlier studies scored held-out data (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences, one speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | MGC-LSP plus gain from parallel audio | Paired audio targets | – | standard |
| M03 Training and adaptation | Not reported (data size, split, runs) | Per-speaker training | – | not reported |
| M04 Use-time action | Vocalized reading; silent speech left to future work | Vocalized speech | – | standard |
| M05 Sensors | Ultrasound, 82 fps; lip video unused | Ultrasound with lip images, of 8 prior (confirmed 8) | – | behind |
| M06 Processing and decoding | 5x1000 DNN on pixels; correlation mask; 5 frames | Non-network mapping, of 8 prior (confirmed 6) | 15.93% WER, TaL1 single speaker [[10]](#ref-10) | standard |
| M07 Lexicon and LM | None (frame-wise regression) | None | – | not applicable |
| M08 Output | F0 copied from the recording | Excitation not from the test utterance, of 8 prior (confirmed 3) | Predicted mel with HiFi-GAN [[10]](#ref-10) | behind |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Vocoder analysis of the parallel recorded speech | Paired audio | – | standard |
| M12 Evaluation | Development-set NMSE/R2; MUSHRA | Held-out spectral distance, of 8 prior (confirmed 4) | Whisper WER 15.93% (1 speaker), 31.64% (seen speakers) [[10]](#ref-10) | behind |
| M13 Device and cost | Laboratory, offline | Laboratory setup | – | standard |

## Where the claims outrun the evidence

- "Preferred both by the subjects ... and in terms of the NMSE" (Abstract): 0.384 to 0.380 (Table 1); the DNN variants "do not significantly differ from each other" (Sec. 4.2.2), means 30.21 to 32.18 (Fig. 3).
- The authors rated the pre-selection test themselves (Sec. 4.2.1): 35.30 against 33.60 (Table 2).
- "Intelligible" (Sec. 5) rests on free comments in a naturalness test (Sec. 4.2.2), with natural F0, as the authors note.
- Sentence counts and split sizes are absent (Sec. 2.1; Sec. 4).
- Lip video is unused (Sec. 2.1); the authors expect it to aid naturalness (Sec. 5).

## What the field needs next

- M06: equal-size ablations of mask, PCA and full frames, over seeds and speakers.
- M08: image-predicted excitation beside the natural-F0 control.
- M12: transcription or ASR WER on sentences unused in model selection.

## Questions for the authors

1. How many sentences were recorded, and how were they split?
2. Were the listening-test sentences from the development set?
3. How many runs lie behind Table 1?
4. How many components does "Eigentongue, 20%" keep?

## Appendix: literature search

**Population (all topics).** Systems that generate speech, or spectral or vocoder features for synthesis, from ultrasound tongue images with or without lip video, by direct mapping or recognition followed by synthesis. Excluded: recognition-only, inversion, contour tracking, phonetic and clinical studies, perception or neuroscience studies, non-imaging ultrasound, reviews and theses. Versions merged by title. 171 title groups screened, 35 unique studies included; 8 first public before 2017-02, none in the [concurrent] window 2017-02 to 2018-02. Counts use this ultrasound population only; novelty is judged across sensors. All 8 prior studies have Hueber or Denby among the authors. Outside the ledger: the target's reference list adds Denby and Stone 2004 (a simple neural network) and Diener et al. 2015 (a DNN from EMG, cross-signal); citing papers describe an MLP to LSF in Denby et al. 2006 [[4]](#ref-4) and a deep network from PCA- and autoencoder-compressed ultrasound images to vowel sounds in [[3]](#ref-3), as described in [[11]](#ref-11) (2022, [later]); neither was read in full. The target group's earlier wiki papers (tongue-contour error analysis, 2015; vowel formants, 2009) contain no mapping and fall outside the population. Full-text pattern over the whole wiki (ultrasound, tongue, a neural-network term and a synthesis term; reference lists removed): no further ultrasound-to-speech study before 2017-08; correlation-ranked selection before the target only in [[4]](#ref-4).

**M06, ultrasound-to-speech-network-architecture** (published table, reused). Inclusion rule: population studies classified by mapping model. Ledger counts: 7345 slot-filled unique studies; 51 pattern-match unique studies. Design counts among the 8 prior studies (confirmed): recognition then unit selection 3, GMM/HMM joint-density mapping 3, MLP per output 2, regression network with 3 or more hidden layers 0. Cross-signal (EMA DNN): [[5]](#ref-5), [[12]](#ref-12), [[13]](#ref-13). Known-item recall 1.0.

**M06, ultrasound-tongue-image-features** (published table, reused). Inclusion rule: population studies classified by image input. Ledger counts: 7345 slot-filled; 39 pattern-match unique studies. Among the 8 prior studies (confirmed): PCA EigenTongues 7, deep autoencoder 1, correlation-ranked selection 1, raw pixels 0, explicit frame context 2, lip images or lip features with the tongue 8. Known-item recall 0.75.

**M08, ultrasound-to-speech-excitation-source** (new). Inclusion rule: population studies classified by excitation source. Ledger counts: 3268 slot-filled; 51 pattern-match unique studies. Among the 8 prior studies (confirmed): not from the test utterance 3, copied from the test recording 2, unit selection 2, no audio 1. Known-item recall 0.6.

**M12, ultrasound-to-speech-output-evaluation** (published table, reused). Inclusion rule: population studies classified by output evaluation. Ledger counts: 6960 slot-filled; 51 pattern-match unique studies. Among the 8 prior studies (confirmed): held-out spectral distance 4, listener transcription from image input 2, from correct phone labels 1, preference test 3, MUSHRA 0, error on the selection set 1, phone accuracy only 2. Known-item recall 0.57.

Read in full: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[5]](#ref-5) (prior); [[10]](#ref-10) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Csapó, T. G., Grósz, T., Gosztolya, G., Tóth, L., Markó, A. “DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface.” *Proc. Interspeech 2017*, 2017, 3672–3676. doi:[10.21437/Interspeech.2017-939](https://doi.org/10.21437/Interspeech.2017-939). Target. [wiki: isca-csapo17_ussynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ussynth/article.md) [wiki: isca-csapo17_ustospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ustospeech/article.md) [wiki: isca-csapo17-us2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17-us2speech/article.md) [wiki: isca-csapo17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_interspeech/article.md)
2. <a id="ref-2"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245–I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
3. <a id="ref-3"></a>Wei, J., Fang, Q., Zheng, X., Lu, W., He, Y., Dang, J. “Mapping Ultrasound-Based Articulatory Images and Vowel Sounds with a Deep Neural Network Framework.” *Multimedia Tools and Applications*, 2016, 75(9), 5223–5245. doi:[10.1007/s11042-015-3038-y](https://doi.org/10.1007/s11042-015-3038-y).
4. <a id="ref-4"></a>Jaumard-Hakoun, A., Xu, K., Leboullenger, C., Roussel-Ragot, P., Denby, B. “An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging.” *Proc. Interspeech 2016*, 2016, 1467–1471. doi:[10.21437/Interspeech.2016-385](https://doi.org/10.21437/Interspeech.2016-385). [wiki: isca-jaumardhakoun16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jaumardhakoun16_interspeech/article.md)
5. <a id="ref-5"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications.” *Proc. Interspeech 2014*, 2014, 2288–2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288–300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md)
8. <a id="ref-8"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723–726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md) [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)
9. <a id="ref-9"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech and Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
10. <a id="ref-10"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
11. <a id="ref-11"></a>Csapó, T. G., Gosztolya, G., Tóth, L., Shandiz, A. H., Markó, A. “Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping.” *Sensors*, 2022, 22(22), 8601. doi:[10.3390/s22228601](https://doi.org/10.3390/s22228601). [later] [wiki: doi-10.3390-s22228601](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22228601/article.md)
12. <a id="ref-12"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of a DNN-Based Articulatory Synthesizer for Silent Speech Conversion: A Pilot Study.” *Proc. Interspeech 2015*, 2015, 2405–2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). [wiki: isca-bocquelet15-dnnsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15-dnnsynth/article.md)
13. <a id="ref-13"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces.” *PLOS Computational Biology*, 2016, 12(11), e1005119. doi:[10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces) [wiki: doi-10.1371-journal.pcbi.1005119](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1005119/article.md)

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
- [`components/M06/ultrasound-tongue-image-features.csv`](../../components/M06/ultrasound-tongue-image-features.csv): M06 topic "ultrasound-tongue-image-features", every candidate paper with its decision (7345 slot-filled, 39 pattern match, usual design in 32, 3 read in full)
- [`components/M08/ultrasound-to-speech-excitation-source.csv`](../../components/M08/ultrasound-to-speech-excitation-source.csv): M08 topic "ultrasound-to-speech-excitation-source", every candidate paper with its decision (3268 slot-filled, 51 pattern match, usual design in 3, 9 read in full)
- [`components/M12/ultrasound-to-speech-output-evaluation.csv`](../../components/M12/ultrasound-to-speech-output-evaluation.csv): M12 topic "ultrasound-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 51 pattern match, usual design in 21, 3 read in full)


## More reviews in Ultrasound & tongue imaging

- [F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces](../f0-estimation-for-dnn-based-ultrasound-silent-speech-interfaces/) (2018). Tongue-ultrasound F0 (r 0.74, 87% voicing, one speaker) matched the best earlier EMG and magnet results; F0 prediction existed on other signals, and predicted spectra compress the listening test.
- [Updating the Silent Speech Challenge benchmark with deep learning](../updating-the-silent-speech-challenge-benchmark-with-deep-learning/) (2018). Kaldi DNN-HMM cuts SSC WER from 17.4% to 6.45% (decoding, evaluation: standard), but with the same bigram its own GMM gives 12.71%, so the DNN halves WER; one speaker, no spread.
- [Contour-based 3D tongue motion visualization using ultrasound image sequences](../contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences/) (2016). Shape-database coupling of ultrasound contours to a 3D tongue is standard; evaluation and runtime are behind: no error, speakers or frames, and 1.2 s per frame.
- [Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM](../statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm/) (2016). The full-covariance HMM mapping repeats the authors' uncited 2012 design; silent conversion from modal-trained models is standard; listeners preferred the GMM baseline on modal speech.
- [Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces](../autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces/) (2019). Standard on the encoder: autoencoder features predate it and it is never compared with PCA or DCT; behind on F0, which is copied from the recording, so the listening test is not of a silent system.
- [Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction](../denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction/) (2019). Convolutional denoising AE features are standard: denoising and CNN features predate it; DCT margin 0.21-0.41 points (2-4 of 1023 words), one speaker, runs unstated.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
