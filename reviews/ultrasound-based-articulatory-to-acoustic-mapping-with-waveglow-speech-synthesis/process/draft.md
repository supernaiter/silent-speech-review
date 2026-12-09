# Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis

Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. · Interspeech 2020 · 2020 · [doi:10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031) · [arXiv:2008.03152](https://arxiv.org/abs/2008.03152)

## Verdict

The paper [[1]](#ref-1) replaces MGC-LSP and a continuous vocoder with an 80-bin mel-spectrogram and a pretrained WaveGlow (M06), leaving excitation implicit in the mel bins (M08). Both are standard: no earlier ultrasound-to-speech study used a neural vocoder (0 of 15, Appendix), but a mel target from ultrasound [[2]](#ref-2) and a predicted logMel rendered by an LJ-Speech WaveNet [[3]](#ref-3) came first, uncited. The gain is small and not attributed: 0.10 dB mean MCD (inference) with no test, and a naturalness gain that bundles four changes with no copy-synthesis condition. Evaluation (M12) is behind the best comparable work: no intelligibility test. The lasting result is the authors' own: the mel bins lose F0 for male speakers (Sec. 4).

## Against the field, component by component

### M06 Processing: acoustic target and waveform generator

**Usual approach:** of 15 ultrasound-to-speech studies before 2020-02 (confirmed, Appendix), 14 predict vocoder parameters or select units, including the group's six earlier studies (Sec. 1); one predicted a mel spectrum for Griffin-Lim [[2]](#ref-2); none used a neural vocoder. The paper predicts 80 mel bins for WaveGlow trained on 24 h of LJ-Speech or 22 h of Hungarian speech (Sec. 2.2).

**State of the art:** in the same lineage in 2025, a Conformer with bi-LSTM predicting mel for HiFi-GAN on four TaL80 speakers was preferred by listeners over a 2D-CNN (p = 0.037) with no significant MSE or MCD gain [[4]](#ref-4) [later]. MCD values across corpora and unstated definitions are not on one scale, so no numeric gap is drawn.

The authors frame the design as swapping TTS's text-to-spectrogram stage for articulation (Sec. 1.1); Angrick et al. had done that from ECoG, with a WaveNet trained on a separate corpus of about 24 h [[3]](#ref-3), the corpus behind WaveGlow-EN. New here are the transfer to ultrasound and a language-matched vocoder, which buys nothing measurable: WaveGlow-EN has the lower mean MCD (5.37 against 5.38 dB, Table 1) and the listener difference is not significant (Sec. 3.3). The MCD gain over the baseline runs from 0.01 dB for speaker #049 to 0.27 dB for speaker #048 (inference). Verdict: standard.

### M08 Output: excitation

**Usual approach:** 9 of the 15 prior ultrasound studies use an explicit excitation stream, predicted, constant, template or noise (5) or copied from the test recording (4; Appendix), as does the paper's baseline (Sec. 2.5). The paper lets F0 ride in the mel bins.

**State of the art:** in 2026, Tongue2Speech [later] renders predicted mel with HiFi-GAN and no reference excitation, 15.93% ASR WER on one TaL speaker, 31.64% pooled over TaL80 [[5]](#ref-5). The target has neither an F0 nor an intelligibility measure to place it on that path.

SottoVoce [[2]](#ref-2) and Angrick et al. [[3]](#ref-3) had already left excitation implicit. The authors state the cost: 80 bins were "not enough to capture changes in F0" for male speakers, and F0 accuracy was not measured (Sec. 4). Dropping the excitation network simplifies the pipeline; it is not shown to improve quality. Verdict: standard.

### M12 Evaluation: what the listening test can show

**Usual approach:** listener transcription or identification of speech synthesized from non-acoustic signals, in 17 studies before 2020-02 (confirmed), 3 from ultrasound; the group's 4 earlier listener tests rated naturalness only (Appendix). The paper follows its lineage: MUSHRA-like ratings of 16 sentences (Sec. 3.3) and MCD.

**State of the art:** in 2026, 15.93% ASR WER on synthesized speech from one TaL speaker [[5]](#ref-5) [later]. Among priors, listeners transcribed 30 sentences synthesized from ultrasound and lips at 60.4% word accuracy (modal speech, two French speakers, 210 test words) [[6]](#ref-6).

The rule for behind is met: three earlier ultrasound studies ran listener transcription, among them Hueber et al. 2011 [[7]](#ref-7) and the 2016 study, the best comparable work. The best system scores 30 against 93 for natural speech (Fig. 3), under a third (inference), and nothing shows whether its words are understood. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read aloud, parallel audio | Overt reading | – | standard |
| M02 Training-only supervision | Parallel audio targets | Paired audio | – | standard |
| M03 Training and adaptation | Per-speaker CNNs, 180 sentences | Per-speaker training | – | standard |
| M04 Use-time action | Vocalized | Vocalized | – | standard |
| M05 Sensors | Ultrasound, 81.67 fps | Ultrasound imaging | – | standard |
| M06 Processing and decoding | 80-bin mel, pretrained WaveGlow | Vocoder parameters or units (14 of 15) (confirmed 14) | Mel + HiFi-GAN, p = 0.037, 2025 [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | F0 implicit in mel | Explicit excitation (9 of 15) (confirmed 9) | 15.93% ASR WER, 2026 [[5]](#ref-5) [later] | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Recorded speech | Recorded speech | – | standard |
| M12 Evaluation | MCD; MUSHRA, 16 sentences | Listener transcription (17 prior) (confirmed 17) | 15.93% ASR WER, 2026 [[5]](#ref-5) [later] | behind |
| M13 Device and cost | Offline, no latency | Laboratory setup | – | not reported |

## Where the claims outrun the evidence

- "Significantly more natural" (Abstract) holds for three of four speakers; speaker #102 is rated 26, 25 and 26 (Fig. 3), as Sec. 4 concedes.
- The vocoder is not isolated: only the proposed path is interpolated and Savitzky-Golay smoothed (Sec. 2.4), the baseline splits excitation and spectrum over two CNNs (Sec. 2.5), and no condition resynthesizes natural features. The group's 2019 copy-synthesis through the continuous vocoder scored 55.03 against 86.49 for natural speech [[8]](#ref-8), a ceiling that could explain the whole 22-to-30 gap (inference).
- "Clearly better" by MCD (Sec. 3.2) rests on 0.10 dB, no test, and an undefined MCD.
- "22 native Hungarian speakers (24 females, 2 males)" sums to 26 (Sec. 3.3); rank-sum tests come without p values or multiple-comparison correction, and no spread across training runs is reported.

## What the field needs next

- M06: spectral target (MGC-LSP or mel) crossed with vocoder (source-filter or neural), each with copy-synthesis on the same sentences.
- M08: F0 error on frames voiced in both signals from the neural-vocoder output, by speaker sex, against explicit F0 conditioning.
- M12: listener transcription or ASR WER on the synthesized speech.

## Questions for the authors

- Which features, order and frames does the MCD use?
- Were the baseline's predictions smoothed?
- Are the four speakers among the PPSD speakers behind WaveGlow-HU?
- Were there 22 or 26 listeners, and what are the p values?
- How were the 16 test sentences chosen?

## Appendix: literature search

- M06 ultrasound-tongue-to-speech-synthesis (published topic table, appended). Inclusion rule: studies that synthesize a waveform or vocoder or spectral features from ultrasound tongue images, with or without lip video, and name the representation and waveform generator; recognition-only, contour tracking, ultrasound prediction and reviews excluded; versions counted once. Slot-filled 7,345 unique studies; term search 51 unique studies (all years: parametric vocoder 34). Dated at 2020-08 (prior before 2020-02, [concurrent] to 2021-02): 15 prior studies, the 14 of the published population plus Moliner and Csapó 2019, which Sec. 1 groups with the group's vocoder-based studies; vocoder parameters or unit selection 14, mel spectrum with Griffin-Lim 1 [[2]](#ref-2), neural vocoder 0. A neural-vocoder term search over the table's 70 candidates, reference lists removed, finds only the target, [later] studies and reviews. Cross-signal prior: [[3]](#ref-3). Read: [[3]](#ref-3), [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4) [later], target. Known-item recall 1.0.
- M08 ultrasound-to-speech-excitation-source (published topic table, appended). Inclusion rule: studies in the population above that output audio, classified by excitation source: predicted from the articulatory input, constant or template, noise, copied from the test recording, or implicit in a predicted mel spectrum. Slot-filled 3,268 unique studies; term search 51 unique studies. Dated at 2020-08 over the same 15 prior studies: explicit excitation 9 (5 not from the test utterance, 4 copied), unit selection 2, excitation not modelled 2, implicit in a predicted mel spectrum 1 [[2]](#ref-2), unclassified 1. Read: [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5) [later]. Known-item recall 0.6.
- M12 listener-intelligibility-test (published topic table, appended). Inclusion rule unchanged: speech synthesized from non-acoustic signals and evaluated by listener transcription or word identification; naturalness-only studies, acoustic-input conversion and ASR-only evaluation excluded; versions counted once. Slot-filled 6,960 unique studies; term search 37 unique studies. Confirmed prior before 2020-02: 17 unique studies, 3 from ultrasound; Hueber et al. 2011 added as an include; Lip2Wav (2020-05) counted as [concurrent]. Within the 15 prior ultrasound studies: listener transcription 3, MUSHRA naturalness only 4. Read: [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5) [later]. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis.bib](ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis.bib).

1. <a id="ref-1"></a>Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. “Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis.” *Proc. Interspeech 2020*, 2020, 2727–2731. doi:[10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031). arXiv:[2008.03152](https://arxiv.org/abs/2008.03152). Target. [wiki: arxiv-2008.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.03152/article.md) [wiki: isca-csapo20b-uswaveglow](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b-uswaveglow/article.md) [wiki: isca-csapo20b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b_interspeech/article.md)
2. <a id="ref-2"></a>Kimura, N., Kono, M., Rekimoto, J. “SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks.” *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems (CHI 2019)*, 2019. doi:[10.1145/3290605.3300376](https://doi.org/10.1145/3290605.3300376). arXiv:[2303.01758](https://arxiv.org/abs/2303.01758). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sottovoce) [wiki: arxiv-2303.01758](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.01758/article.md) [wiki: doi-10.1145-3290605.3300376](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3290605.3300376/article.md) [wiki: sottovoce](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/sottovoce/article.md)
3. <a id="ref-3"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
4. <a id="ref-4"></a>Ibrahimov, I., Zainkó, C., Gosztolya, G. “Conformer-based Ultrasound-to-Speech Conversion.” *Proc. Interspeech 2025*, 2025, 5578–5582. doi:[10.21437/Interspeech.2025-2147](https://doi.org/10.21437/Interspeech.2025-2147). arXiv:[2506.03831](https://arxiv.org/abs/2506.03831). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/conformer-based-ultrasound-to-speech-conversion) [wiki: arxiv-2506.03831](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.03831/article.md) [wiki: isca-ibrahimov25-usconformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25-usconformer/article.md) [wiki: isca-ibrahimov25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25_interspeech/article.md)
5. <a id="ref-5"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech and Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md)
8. <a id="ref-8"></a>Csapó, T. G., Al-Radhi, M. S., Németh, G., Gosztolya, G., Grósz, T., Tóth, L., et al. “Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder.” *Proc. Interspeech 2019*, 2019, 894–898. doi:[10.21437/Interspeech.2019-2046](https://doi.org/10.21437/Interspeech.2019-2046). arXiv:[1906.09885](https://arxiv.org/abs/1906.09885). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder) [wiki: isca-csapo19-usvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19-usvocoder/article.md) [wiki: doi-10.21437-interspeech.2019-2046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2019-2046/article.md) [wiki: isca-csapo19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19_interspeech/article.md) [wiki: arxiv-1906.09885](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.09885/article.md)
