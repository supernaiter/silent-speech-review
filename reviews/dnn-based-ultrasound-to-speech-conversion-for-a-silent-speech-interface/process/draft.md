# DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface

Csapó TG, Grósz T, Gosztolya G, Tóth L, Markó A. Proc. Interspeech 2017, 3672–3676. [doi:10.21437/Interspeech.2017-939](https://doi.org/10.21437/Interspeech.2017-939)

## Verdict

The paper [[1]](#ref-1) changes the mapping stage (M06): a 5-hidden-layer network regresses 13 vocoder parameters from ultrasound pixels, optionally through a correlation-ranked pixel mask over five frames. M06 is standard: it departs from the GMM/HMM mapping or recognition-then-synthesis that 6 of the 8 earlier ultrasound-to-speech studies used (Appendix), but MLP regression from tongue images [[2]](#ref-2), correlation-ranked inputs [[3]](#ref-3) and deep regression from articulography [[4]](#ref-4) came first. The gain is small: development-set NMSE 0.384 to 0.380, 1.0% relative (inference), no significant listener difference (Sec. 4.2.2), one speaker, no reported repeat runs. The output (M08) is behind: F0 is copied from the recording (Sec. 2.2), while three earlier ultrasound systems synthesized without the test utterance's excitation. Evaluation (M12) is behind: scores come from the model-selection set, and "intelligible speech" (Sec. 5) is claimed without the intelligibility test three earlier studies ran.

## Against the field, component by component

### M06 Processing: mapping network and image input

**Usual approach:** Of the 8 studies before 2017-02, 3 decode phones then select units [[5]](#ref-5), 3 map with GMM or HMM joint densities [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8), and 2 regress spectral frequencies with one small MLP per output [[2]](#ref-2) [[3]](#ref-3); 7 of 8 feed PCA EigenTongues, and none falls in the [concurrent] window (Appendix). The paper uses a 5×1000 ReLU network on 7616 pixels (Sec. 2.6).

**State of the art:** Tongue2Speech (2026, [later]) learns a 3D spatio-temporal encoder with a Transformer: 15.93% Whisper-Medium WER on synthesized speech for the TaL1 speaker, 31.64% multi-speaker [[9]](#ref-9), a metric the paper lacks.

Across sensors, 3 hidden layers of 100 units had matched a GMM on articulography in 2014 [[4]](#ref-4). The correlation-based selection (Sec. 2.3) has a precedent in the paper the authors credit as inspiration (Sec. 3): "Input variables are ranked according to their linear correlation with a given output" [[3]](#ref-3); the target ranks raw pixels once for all 13 outputs. Its separate-network arm, credited to that paper (Sec. 2.6), was already used by [[2]](#ref-2); joint training wins, NMSE 0.384 against 0.409 (6.1% lower; inference).

Five frames of a 20% mask fill the 7616 inputs of one frame. The mask alone raises NMSE to 0.441, 14.8% worse (inference); context brings it to 0.380, and Eigentongues with five frames reach 0.402 (Table 1). Verdict: standard; every ingredient has a prior, and one speaker with no reported repeat runs gives no repetition.

### M08 Output: excitation source

**Usual approach:** Three earlier systems synthesize without the test utterance's excitation: a pitch template from another training sentence [[5]](#ref-5), image-predicted voicing with constant pitch [[6]](#ref-6), or white noise [[8]](#ref-8); two copy it, for an XAB comparison [[7]](#ref-7) or from EGG [[3]](#ref-3) (Appendix). The paper uses "the original F0 extracted from the input" (Sec. 2.2).

**State of the art:** Tongue2Speech (2026) predicts mel spectrograms and converts them with HiFi-GAN [[9]](#ref-9), with no reference excitation (inference).

Natural excitation is a fair control for ranking spectral mappings, the use Hueber et al. made of it "to evaluate only the accuracy of the derived spectral trajectories" [[7]](#ref-7), but not for absolute quality: voicing had been predicted from the images with 0.82 accuracy [[6]](#ref-6). Verdict: behind the best comparable work [[6]](#ref-6); all three studies meeting the condition are earlier and were read.

### M12 Evaluation: test set and listener measure

**Usual approach:** Of the 8 earlier studies, 4 score spectral distance on data unused in model selection, 3 have listeners transcribe synthesized sentences [[5]](#ref-5) [[6]](#ref-6) [[8]](#ref-8), and 0 use MUSHRA (Appendix). The paper scores the development set (Table 1) that chose the models (Sec. 4.1), then runs MUSHRA with 23 listeners (Sec. 4.2.2).

**State of the art:** Whisper-Medium WER on synthesized speech, 15.93% single-speaker and 31.64% multi-speaker (2026) [[9]](#ref-9).

The best comparable work [[8]](#ref-8) scored two speakers by 8-fold cross-validation and had 10 listeners transcribe 30 sentences of one, finding no method intelligible "in a systematic manner". The paper concedes "we did not test intelligibility directly" (Sec. 5). Verdict: behind; three earlier studies meet the transcription condition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences, one speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | MGC-LSP plus gain from parallel audio | Paired audio targets | – | standard |
| M03 Training and adaptation | Per speaker; data size, runs, seeds unstated | Per-speaker training | – | not reported |
| M04 Use-time action | Vocalized reading; silent speech left to future work | Vocalized speech | – | standard |
| M05 Sensors | Ultrasound, 82 fps; lip video unused | Ultrasound with lip images | – | standard |
| M06 Processing and decoding | 5x1000 DNN on pixels; correlation mask; 5 frames | GMM/HMM or recognition then synthesis, of 8 prior (confirmed 6) | 15.93% WER, TaL1 single speaker [[9]](#ref-9) | standard |
| M07 Lexicon and LM | None (frame-wise regression) | None | – | not applicable |
| M08 Output | F0 copied from the recording | Excitation not from the test utterance, of 8 prior (confirmed 3) | Predicted mel with HiFi-GAN [[9]](#ref-9) | behind |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Vocoder analysis of the parallel recorded speech | Paired audio | – | standard |
| M12 Evaluation | Development-set NMSE/R2; MUSHRA | Held-out spectral distance, of 8 prior (confirmed 4) | 15.93% / 31.64% Whisper WER [[9]](#ref-9) | behind |
| M13 Device and cost | Laboratory, offline | Laboratory setup | – | standard |

## Where the claims outrun the evidence

- "Preferred both by the subjects ... and in terms of the NMSE" (Abstract): 0.384 to 0.380 (Table 1); the DNN variants "do not significantly differ from each other" (Sec. 4.2.2), means 30.21 to 32.18 (Fig. 3).
- The authors rated the pre-selection test themselves (Sec. 4.2.1): 35.30 against 33.60, SDs 16.59 and 15.14 (Table 2).
- "Intelligible" (Sec. 5) rests on recorded F0, as does the benchmark anchor (Sec. 4.2).
- Sentence counts and split sizes are absent (Sec. 2.1; Sec. 4).
- Lip video is unused (Sec. 2.1); all 8 earlier studies feed lip information (Appendix).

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

**Population (all topics).** Systems that generate speech, or spectral or vocoder features for synthesis, from ultrasound tongue images with or without lip video, by direct mapping or recognition followed by synthesis. Excluded: recognition-only, inversion, contour tracking, phonetic and clinical studies, perception or neuroscience studies, non-imaging ultrasound, reviews and theses. Versions merged by title. 171 title groups screened, 35 unique studies included; 8 first public before 2017-02, none in the [concurrent] window 2017-02 to 2018-02. Outside the ledger, the target's reference list adds Denby and Stone 2004, a simple neural network. The target group's earlier wiki papers (tongue-contour error analysis, 2015; vowel formants, 2009) contain no mapping and fall outside the population. Full-text pattern over the whole wiki (ultrasound, tongue, a neural-network term and a synthesis term; reference lists removed): no further ultrasound-to-speech study before 2017-08; correlation-ranked selection before the target only in [[3]](#ref-3).

**M06, ultrasound-to-speech-network-architecture** (published table, reused). Inclusion rule: population studies classified by mapping model. Ledger counts: 7345 slot-filled unique studies; 51 pattern-match unique studies. Design counts among the 8 prior studies (confirmed): recognition then unit selection 3, GMM/HMM joint-density mapping 3, MLP per output 2, regression network with 3 or more hidden layers 0. Cross-signal: [[4]](#ref-4). Known-item recall 1.0.

**M06, ultrasound-tongue-image-features** (published table, reused). Inclusion rule: population studies classified by image input. Ledger counts: 7345 slot-filled; 39 pattern-match unique studies. Among the 8 prior studies (confirmed): PCA EigenTongues 7, deep autoencoder 1, correlation-ranked selection 1, raw pixels 0, explicit frame context 2, lip images or lip features with the tongue 8. Known-item recall 0.75.

**M08, ultrasound-to-speech-excitation-source** (new). Inclusion rule: population studies classified by excitation source. Ledger counts: 3268 slot-filled; 51 pattern-match unique studies. Among the 8 prior studies (confirmed): not from the test utterance 3, copied from the test recording 2, unit selection 2, no audio 1. Known-item recall 0.6.

**M12, ultrasound-to-speech-output-evaluation** (published table, reused). Inclusion rule: population studies classified by output evaluation. Ledger counts: 6960 slot-filled; 51 pattern-match unique studies. Among the 8 prior studies (confirmed): held-out spectral distance 4, listener transcription 3, preference test 3, MUSHRA 0, error on the selection set 1, phone accuracy only 2. Known-item recall 0.57.

Read in full: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4) (prior); [[9]](#ref-9) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface.bib](dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface.bib).

1. <a id="ref-1"></a>Csapó, T. G., Grósz, T., Gosztolya, G., Tóth, L., Markó, A. “DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface.” *Proc. Interspeech 2017*, 2017, 3672–3676. doi:[10.21437/Interspeech.2017-939](https://doi.org/10.21437/Interspeech.2017-939). Target. [wiki: isca-csapo17_ussynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ussynth/article.md) [wiki: isca-csapo17_ustospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ustospeech/article.md) [wiki: isca-csapo17-us2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17-us2speech/article.md) [wiki: isca-csapo17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_interspeech/article.md)
2. <a id="ref-2"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245–I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
3. <a id="ref-3"></a>Jaumard-Hakoun, A., Xu, K., Leboullenger, C., Roussel-Ragot, P., Denby, B. “An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging.” *Proc. Interspeech 2016*, 2016, 1467–1471. doi:[10.21437/Interspeech.2016-385](https://doi.org/10.21437/Interspeech.2016-385). [wiki: isca-jaumardhakoun16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jaumardhakoun16_interspeech/article.md)
4. <a id="ref-4"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications.” *Proc. Interspeech 2014*, 2014, 2288–2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)
5. <a id="ref-5"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288–300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md)
7. <a id="ref-7"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723–726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md) [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)
8. <a id="ref-8"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech and Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
9. <a id="ref-9"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
