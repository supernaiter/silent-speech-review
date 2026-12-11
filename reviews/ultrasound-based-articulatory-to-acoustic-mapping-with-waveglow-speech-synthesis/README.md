# Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis

Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. · Interspeech 2020 · 2020 · [doi:10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031) · [arXiv:2008.03152](https://arxiv.org/abs/2008.03152)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read aloud, parallel audio | Overt reading |  | ● Standard (–) |
| M02 Teacher signal | Parallel audio targets | Paired audio |  | ● Standard (–) |
| M03 Train / calibrate | Per-speaker CNNs, 180 sentences | Per-speaker training |  | ● Standard (–) |
| M04 Use-time act | Vocalized | Vocalized |  | ● Standard (–) |
| M05 Sensing | Ultrasound, 81.67 fps | Ultrasound imaging |  | ● Standard (–) |
| M06 Decoding | 80-bin mel, pretrained WaveGlow | Vocoder parameters or units, of 15 prior | 14 of 14 | ● Standard (–) |
| M07 Runtime aids | None | None |  | – Not applicable (–) |
| M08 Output | F0 implicit in mel | Explicit excitation, of 15 prior | 9 of 9 | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Recorded speech | Recorded speech |  | ● Standard (–) |
| M12 Evaluation | MCD; MUSHRA, 16 sentences | Listener transcription, of 15 ultrasound priors | 3 of 3 | ▼ Behind (–) |
| M13 Hardware & limits | Offline, no latency | Laboratory setup |  | ✕ Not reported (–) |

</details>

## Verdict

The paper [[1]](#ref-1) replaces MGC-LSP and a continuous vocoder with an 80-bin mel-spectrogram and a pretrained WaveGlow (M06), leaving excitation implicit in the mel bins (M08). Both are standard: no earlier ultrasound-to-speech study used a neural vocoder (0 of 15, Appendix), but a mel target from ultrasound [[2]](#ref-2) and a predicted logMel rendered by an LJ-Speech WaveNet [[3]](#ref-3) came first, uncited. The gain is small and not attributed: 0.10 dB mean MCD<!--calc--> with no test, and a naturalness gain that bundles four changes with no copy-synthesis condition. Evaluation (M12) is behind the best comparable work, listener transcription of articulation-driven speech [[4]](#ref-4). The authors report, from informal listening only, that F0 changes are lost for male speakers (Sec. 4).

## Against the field, component by component

### M06 Processing: acoustic target and waveform generator

**Usual approach:** of 15 ultrasound-to-speech studies before 2020-02 (confirmed, Appendix), 14 predict vocoder parameters or select units, including the group's six earlier studies (Sec. 1); one predicted a mel spectrum for Griffin-Lim [[2]](#ref-2); none used a neural vocoder. The paper predicts 80 mel bins for WaveGlow trained on 24 h of LJ-Speech or 22 h of Hungarian speech (Sec. 2.2).

**State of the art:** in 2026, Tongue2Speech [later] predicts mel-spectrograms for HiFi-GAN and reaches 15.93% Whisper-Medium WER on open-vocabulary English from one male TaL1 speaker, Day 1 excluded [[5]](#ref-5). The target reports no intelligibility score to compare.

The authors frame the design as replacing TTS's text-to-spectrogram stage (Sec. 1.1); Angrick et al. had done so from ECoG, with a WaveNet trained on a separate corpus of about 24 h [[3]](#ref-3), the corpus behind WaveGlow-EN. New here are the transfer to ultrasound and a language-matched vocoder, which buys nothing measurable: WaveGlow-EN has the lower mean MCD (5.37 against 5.38 dB, Table 1) and the listener difference is not significant (Sec. 3.3). The MCD gain of WaveGlow-EN over the baseline runs from 0.01 dB for speaker #049 to 0.27 dB for speaker #048<!--calc-->. Verdict: standard.

### M08 Output: excitation

**Usual approach:** 9 of the 15 prior ultrasound studies use an explicit excitation stream, predicted, constant, template or noise (5) or copied from the test recording (4; Appendix), as does the paper's baseline (Sec. 2.5). The paper lets F0 ride in the mel bins.

**State of the art:** the best F0 result on articulatory input remains explicit: 10.49 Hz F0 RMSE and 10.32% voicing error from EMA in 2018 [[4]](#ref-4). The target reports no F0 measure to compare.

SottoVoce [[2]](#ref-2) and Angrick et al. [[3]](#ref-3) had already left excitation implicit. The authors state the cost: 80 bins were "not enough to capture changes in F0" for male speakers, and F0 accuracy was not measured (Sec. 4). This simplifies the pipeline; it is not shown to improve quality. Verdict: standard.

### M12 Evaluation: what the listening test can show

**Usual approach:** among the 15 ultrasound priors, listener transcription in 3 and naturalness ratings only in 4, all from this group (Appendix); across non-acoustic signals, 17 earlier studies ran listener transcription or identification (confirmed). The paper follows its lineage: MUSHRA-like ratings of 16 sentences (Sec. 3.3) and MCD.

**State of the art:** the best comparable prior is EMA-to-speech with 30.1% listener transcription WER on 65 mngu0 sentences, five listeners per sample, in 2018 [[4]](#ref-4). For ultrasound, Hueber and Bailly scored 60.4% word accuracy for one male French speaker, 15 noise-excited sentences per method, 10 listeners [[6]](#ref-6); [later] work reports only an ASR proxy (15.93% Whisper-Medium WER [[5]](#ref-5)).

The yardstick is the setting used across signals, as in the review of the group's 2019 study: 17 prior studies meet a condition the target does not, and the best was read. The best system scores 30 against 93 for natural speech (Fig. 3), under a third<!--calc-->; nothing shows whether its words are understood. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read aloud, parallel audio | Overt reading | – | standard |
| M02 Training-only supervision | Parallel audio targets | Paired audio | – | standard |
| M03 Training and adaptation | Per-speaker CNNs, 180 sentences | Per-speaker training | – | standard |
| M04 Use-time action | Vocalized | Vocalized | – | standard |
| M05 Sensors | Ultrasound, 81.67 fps | Ultrasound imaging | – | standard |
| M06 Processing and decoding | 80-bin mel, pretrained WaveGlow | Vocoder parameters or units, of 15 prior (confirmed 14) | 15.93% Whisper-Medium WER, one male TaL1 speaker, 2026 [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | F0 implicit in mel | Explicit excitation, of 15 prior (confirmed 9) | 10.49 Hz F0 RMSE from EMA, explicit F0, 2018 [[4]](#ref-4) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Recorded speech | Recorded speech | – | standard |
| M12 Evaluation | MCD; MUSHRA, 16 sentences | Listener transcription, of 15 ultrasound priors (confirmed 3) | 30.1% listener WER from EMA, 2018 [[4]](#ref-4) | behind |
| M13 Device and cost | Offline, no latency | Laboratory setup | – | not reported |

## Where the claims outrun the evidence

- "Significantly more natural" (Abstract) holds for three of four speakers; speaker #102 is rated 26, 25 and 26 (Fig. 3), as Sec. 4 concedes.
- The vocoder is not isolated: interpolation and Savitzky-Golay smoothing are described only for the proposed path (Sec. 2.4), the baseline splits excitation and spectrum over two CNNs (Sec. 2.5), and no condition resynthesizes natural features. In the group's 2019 test the continuous vocoder alone scored 55.03 against 86.49 for natural speech [[7]](#ref-7); without a WaveGlow copy-synthesis condition the 8-point gain cannot be split between vocoder and mapping<!--calc-->.
- "Clearly better" by MCD (Sec. 3.2) rests on 0.10 dB, no test, and an undefined MCD.
- "22 native Hungarian speakers (24 females, 2 males)" sums to 26 (Sec. 3.3); rank-sum tests come without p values or multiple-comparison correction, and no spread across training runs is reported.

## What the field needs next

- M06: spectral target (MGC-LSP or mel) crossed with vocoder (source-filter or neural), each with copy-synthesis on the same sentences.
- M08: F0 error on frames voiced in both signals from the neural-vocoder output, by speaker sex, against explicit F0 conditioning.
- M12: listener transcription of the synthesized speech.

## Questions for the authors

- Which features, order and frames does the MCD use?
- Were baseline predictions smoothed?
- Are the four speakers among the PPSD speakers behind WaveGlow-HU?
- Were there 22 or 26 listeners, and what are the p values?
- How were the 16 test sentences chosen?

## Appendix: literature search

- M06 ultrasound-tongue-to-speech-synthesis (published topic table, appended). Inclusion rule: studies that synthesize a waveform or vocoder or spectral features from ultrasound tongue images, with or without lip video, and name the representation and waveform generator; recognition-only, contour tracking, ultrasound prediction and reviews excluded; versions counted once. Slot-filled 7,345 unique studies; keyword match 51 unique studies. Dated at 2020-08 (prior before 2020-02, [concurrent] to 2021-02): 15 prior studies, the 14 of the published population plus Moliner and Csapó 2019; vocoder parameters or unit selection 14, mel spectrum with Griffin-Lim 1 [[2]](#ref-2), neural vocoder 0. Same-group priors 6: Csapó 2017, Grósz 2018, Tóth 2018, Moliner 2019, Gosztolya 2019, Csapó 2019 [[7]](#ref-7). A search for neural-vocoder names (WaveNet, WaveGlow, HiFi-GAN, MelGAN, WaveRNN, LPCNet) over the bodies of the table's 70 candidates, reference lists removed, finds only the target, [later] studies and reviews. Cross-signal example: [[3]](#ref-3). Read: [[3]](#ref-3), [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5) [later], target. Known-item recall 1.0.
- M08 ultrasound-to-speech-excitation-source (published topic table, appended). Inclusion rule: studies in the population above that output audio, classified by excitation source: predicted from the articulatory input, constant or template, noise, copied from the test recording, or implicit in a predicted mel spectrum. Slot-filled 3,268 unique studies; keyword match 51 unique studies. Dated at 2020-08 over the same 15 prior studies: explicit excitation 9 (5 not from the test utterance, 4 copied), unit selection 2, excitation not modelled 2, implicit in a predicted mel spectrum 1 [[2]](#ref-2), unclassified 1. Read: [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 0.6.
- M12 listener-intelligibility-test (published topic table, appended). Inclusion rule unchanged: speech synthesized from non-acoustic signals and evaluated by listener transcription or word identification; naturalness-only studies, acoustic-input conversion and ASR-only evaluation excluded; versions counted once. Slot-filled 6,960 unique studies; keyword match 37 unique studies. Confirmed prior before 2020-02: 17 unique studies; Hueber et al. 2011 added as an include; Lip2Wav (2020-05) counted as [concurrent]. Within the 15 prior ultrasound studies: listener transcription 3 (scored from image-driven synthesis in 1 [[6]](#ref-6); oracle phones in Hueber et al. 2010; unscored in [[8]](#ref-8)), naturalness only 4. Read: [[4]](#ref-4), [[6]](#ref-6), [[8]](#ref-8). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. “Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis.” *Proc. Interspeech 2020*, 2020, 2727–2731. doi:[10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031). arXiv:[2008.03152](https://arxiv.org/abs/2008.03152). Target. [wiki: arxiv-2008.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.03152/article.md) [wiki: isca-csapo20b-uswaveglow](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b-uswaveglow/article.md) [wiki: isca-csapo20b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b_interspeech/article.md)
2. <a id="ref-2"></a>Kimura, N., Kono, M., Rekimoto, J. “SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks.” *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems (CHI 2019)*, 2019. doi:[10.1145/3290605.3300376](https://doi.org/10.1145/3290605.3300376). arXiv:[2303.01758](https://arxiv.org/abs/2303.01758). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sottovoce) [wiki: arxiv-2303.01758](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.01758/article.md) [wiki: doi-10.1145-3290605.3300376](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3290605.3300376/article.md) [wiki: sottovoce](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/sottovoce/article.md)
3. <a id="ref-3"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
4. <a id="ref-4"></a>Taguchi, F., Kaburagi, T. “Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory.” *Proc. Interspeech 2018*, 2018, 2499–2503. doi:[10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999). [wiki: isca-taguchi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-taguchi18_interspeech/article.md)
5. <a id="ref-5"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech and Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
7. <a id="ref-7"></a>Csapó, T. G., Al-Radhi, M. S., Németh, G., Gosztolya, G., Grósz, T., Tóth, L., et al. “Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder.” *Proc. Interspeech 2019*, 2019, 894–898. doi:[10.21437/Interspeech.2019-2046](https://doi.org/10.21437/Interspeech.2019-2046). arXiv:[1906.09885](https://arxiv.org/abs/1906.09885). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder) [wiki: isca-csapo19-usvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19-usvocoder/article.md) [wiki: doi-10.21437-interspeech.2019-2046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2019-2046/article.md) [wiki: isca-csapo19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19_interspeech/article.md) [wiki: arxiv-1906.09885](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.09885/article.md)
8. <a id="ref-8"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md)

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
- [`components/M06/ultrasound-tongue-to-speech-synthesis.csv`](../../components/M06/ultrasound-tongue-to-speech-synthesis.csv): M06 topic "ultrasound-tongue-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 51 pattern match, usual design in 34, 3 read in full)
- [`components/M08/ultrasound-to-speech-excitation-source.csv`](../../components/M08/ultrasound-to-speech-excitation-source.csv): M08 topic "ultrasound-to-speech-excitation-source", every candidate paper with its decision (3268 slot-filled, 51 pattern match, usual design in 3, 9 read in full)
- [`components/M12/listener-intelligibility-test.csv`](../../components/M12/listener-intelligibility-test.csv): M12 topic "listener-intelligibility-test", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 15, 5 read in full)


## More reviews in Other sensors

- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.
- [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/) (2025). Level with the group's earlier phone accuracy (48.42% vs best 50.54%), but channels are ranked singly on one speaker and the final eight-channel set is not tested in this paper.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
