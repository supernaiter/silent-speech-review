# Exploring Language Dependency in Ultrasound-to-Speech Synthesis

Ibrahim Ibrahimov, Csaba Zainkó, Gábor Gosztolya. 13th ISCA Speech Synthesis Workshop (SSW 2025), pp. 163-167, 2025. [doi:10.21437/SSW.2025-25](https://doi.org/10.21437/SSW.2025-25)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences, 50 Azerbaijani and 10 English | Read sentences, audible speech |  | ● Standard (Spontaneous Azerbaijani answers were recorded but not used.) |
| M02 Teacher signal | Mel-spectrograms of the simultaneous audio | Parallel audio as the training target |  | ● Standard (Audible speech provides the target.) |
| M03 Train / calibrate | Trained on Azerbaijani only; English test only | Train on every test language, of 37 prior | 35 of 37 | ● Standard (Zero-shot cross-language tests existed for video-to-speech (2019) and ECoG syllables (2024); none of 34 prior ultrasound-to-speech studies ran one.) |
| M04 Use-time act | Audible read speech in one session per speaker | Audible read speech |  | ● Standard (Order of the two languages within the session not stated.) |
| M05 Sensing | Midsagittal ultrasound, 81.5 fps, helmet | Midsagittal ultrasound with head stabilisation |  | ● Standard (Same set-up as the group's earlier corpora.) |
| M06 Decoding | 2D-CNN to mel; English VCTK HiFi-GAN | Frame-wise CNN or DNN regression |  | ● Standard (Mapping network taken from the group's 2020 WaveGlow study.) |
| M07 Runtime aids | None | None |  | – Not applicable (Synthesis without a lexicon or language model.) |
| M08 Output | Audio waveform | Audio waveform |  | ● Standard (No text output.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Simultaneously recorded audio of the same utterance | Recorded audio of the same utterance |  | ● Standard (Reference is the speaker's own audible speech.) |
| M12 Evaluation | Mel MSE and MCD; no listeners | Listener or recognizer test, of 34 prior | 15 of 34 | ▼ Behind (At least 15 of 34 prior studies score output with listeners or a recognizer; the vanishing of the L1 advantage rests on MCD alone.) |
| M13 Hardware & limits | Three male speakers, offline | Few speakers, offline |  | ● Standard (Code and samples released.) |

</details>

## Verdict

At publication this was the only test of an ultrasound-to-speech system on a second language of its own training speakers (none of 34 earlier ultrasound-to-speech studies runs one, Appendix), so there was no earlier number to beat: Azerbaijani-trained mappings gave mel MSE 0.585, 0.612 and 0.811 on Azerbaijani against 0.774, 0.878 and 0.851 on English (Table 1) [[1]](#ref-1), and no later study repeats the test (Appendix). The changed component, testing in a language absent from training (M03), is standard: video-to-speech [[2]](#ref-2) and ECoG syllable classifiers [[3]](#ref-3) were tested this way before (Appendix). The strongest confound is that English is also the speakers' non-native language, so the 5-43% MSE increase<!--calc--> cannot separate non-native articulation from language. The vocoder explanation does not hold: resynthesis favours Azerbaijani for all three speakers (Table 3), which would widen the mapping's Azerbaijani advantage, not erase it. Evaluation (M12) is behind: the claim that the Azerbaijani advantage vanishes in the audio rests on MCD alone, where at least 15 of 34 earlier studies scored the output with listeners or a recognizer (Appendix).

## Against the field, component by component

### M03 Training and test languages: zero-shot test in a second language

**Usual approach:** 35 of 37 earlier two-language decoders train on every language they test [[4]](#ref-4), and none of 34 earlier ultrasound-to-speech studies records a speaker in a second language (Appendix). The paper trains on 38-40 Azerbaijani recordings per speaker and tests on English from the same speakers and session (Sec. 2, Sec. 3.2).

**State of the art:** No shared measure exists. The closest same-participant test (ECoG, 2024) found cross-language syllable accuracy not significantly different from within-language accuracy in one direction and different in the other (P = 0.08 and P = 0.03) [[3]](#ref-3); a [concurrent] audio-visual recognizer is tested in languages with no training speech [[5]](#ref-5).

An English-trained video model was also run on Hindi [[2]](#ref-2). The target adds a synthesizer and separate stage errors to Silva's fixed-speaker test: better controlled, not a new design, so standard.

English MSE is 32% and 43% higher for two speakers (p = 0.015 and 0.002) and 5% higher, not significant, for the third (Table 1)<!--calc-->. English is non-native for all speakers (Sec. 2), the Rainbow Passage that supplies the test sentences is also listed among the sources of the Azerbaijani material (Sec. 2), so training may share sentences with it, and no same-language baseline shows how much MSE varies between two ten-sentence sets.

### M12 Evaluation: spectral distance without listeners

**Usual approach:** At least 15 of 34 earlier ultrasound-to-speech studies scored the output with listeners or a recognizer, 7 of them from this group, including the 2020 study whose 2D-CNN this paper reuses [[6]](#ref-6); 6 group studies, among them the first author's 2023 study, used objective scores only (Appendix). The paper reports MSE and MCD only (Sec. 4).

**State of the art:** A [later] 2026 study scores synthesized speech by recognizer, 15.93% word error rate for one English speaker [[7]](#ref-7); no cross-language perceptual score exists.

The missing listener test undoes a named conclusion: that the Azerbaijani advantage "vanished" in the synthesized speech (Sec. 4.4) rests on MCD alone, and the same authors' [concurrent] conformer study found MSE and MCD blind to a difference its listening test detected [[8]](#ref-8). When the group compared English- and Hungarian-trained vocoders on Hungarian speakers, MCD differed by 0.01 dB (5.37 against 5.38) and listeners showed no significant preference [[6]](#ref-6)<!--calc-->. Verdict: behind the best comparable practice.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences, 50 Azerbaijani and 10 English | Read sentences, audible speech | – | standard |
| M02 Training-only supervision | Mel-spectrograms of the simultaneous audio | Parallel audio as the training target | – | standard |
| M03 Training and adaptation | Trained on Azerbaijani only; English test only | Train on every test language, of 37 prior (35) | – | standard |
| M04 Use-time action | Audible read speech in one session per speaker | Audible read speech | – | standard |
| M05 Sensors | Midsagittal ultrasound, 81.5 fps, helmet | Midsagittal ultrasound with head stabilisation | – | standard |
| M06 Processing and decoding | 2D-CNN to mel; English VCTK HiFi-GAN | Frame-wise CNN or DNN regression | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Audio waveform | Audio waveform | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Simultaneously recorded audio of the same utterance | Recorded audio of the same utterance | – | standard |
| M12 Evaluation | Mel MSE and MCD; no listeners | Listener or recognizer test, of 34 prior (15) | – | behind |
| M13 Device and cost | Three male speakers, offline | Few speakers, offline | – | standard |

## Where the claims outrun the evidence

- The corpus aims to "solely focus on the effects of linguistic structure differences" (Sec. 1), but English is non-native for all speakers and the language order within the 15-minute session is unstated (Sec. 2).
- The vocoder "explains why the L1 advantage over L2 ... vanished" (Sec. 4.4), yet resynthesis MCD favours Azerbaijani for every speaker (1.549, 1.371, 1.466 against 1.691, 1.405, 1.516; Table 3), the same direction as the mapping, so it cannot cancel that advantage; for 02az both stages favour Azerbaijani while end-to-end MCD favours English (2.882 against 3.045; Table 2). The authors note the result "contradicts the expectation" (Sec. 4.4) but keep the explanation.
- Sec. 4.3 calls English "L1" and Azerbaijani "L2", the reverse of the paper's labels.
- The HiFi-GAN variant was chosen "after testing several available versions" (Sec. 4.4) on unnamed data.
- "Language-dependent on two distinct levels" (Sec. 4.4) rests on three speakers and ten sentences per language, significant for two of three speakers per stage (Tables 1 and 3); the authors plan more speakers (Sec. 5).

## What the field needs next

- M03: native English speakers producing Azerbaijani, or balanced bilinguals, in counterbalanced order.
- M06: a vocoder fine-tuned on Azerbaijani against the English model, as the authors plan (Sec. 5).
- M12: listener or recognizer scores per language, with a within-language baseline.

## Questions for the authors

- In what order were the two languages recorded within each session?
- Do Azerbaijani Rainbow Passage test sentences also occur in training or development data?
- How were mel-spectrograms normalized for MSE, frames aligned for MCD, and in what unit is MCD?

## Appendix: literature search

**M03, cross-language-decoder-training.** Inclusion rule: decoders, recognizers or synthesizers of speech content from non-acoustic or audio-visual input whose own experiments decode two or more languages or transfer a decoder across languages; speech production only; versions counted once; target excluded. Prior = first public before 2025-02, [concurrent] 2025-02 to 2026-02. Design compared: test in a language absent from training, and whether the test speakers are the training speakers. Counts: 1,526 unique studies slot-filled for M03; the topic table classifies 24 prior two-language decoders (before 2023-11) by design, plus 12 decoders of 2023-12 to 2024-07 classified here and Silva 2024, giving 37 prior unique studies (confirmed). Zero-shot test in a language absent from training: 2 of 37 (Uttam 2019, Silva 2024); same speakers: 1 of 37; the other 35 train on every test language. The 12 added decoders use "zero-shot" only for cross-dataset, cross-modality or speaker transfer. Ultrasound-to-speech subset: 34 prior unique studies (32 in the topic table of ultrasound-to-speech mapping, merged by title, plus target references 6 and 16, which have no source text here and are not described by the target as crossing languages); main-text keyword search for cross-lingual, bilingual, multilingual and second-language terms over the 32: 0 test a second language; 2 involve two languages without crossing them (separate Hungarian and English subjects; English- against Hungarian-trained vocoder). Hu 2022 (acoustic-to-articulatory inversion from English ultrasound applied to Cantonese acoustic recognition) has no ultrasound input at test and is counted as transfer. Target reference list: 12 cited decoders, none tests a language absent from training. [Concurrent]: Zero-AVSR, tested in languages with no training speech [[5]](#ref-5). Known-item recall: 1.0 (6 of 6). Papers read: [[3]](#ref-3), [[2]](#ref-2) (deciding priors).

**M12, ultrasound-to-speech-output-evaluation.** Inclusion rule: ultrasound-to-speech mapping studies; design compared: listener or recognizer scoring of the synthesized output against spectral distance only (MCD, MSE); recognition-only, contour tracking and reviews excluded; versions counted once. Counts: 51 unique studies (keyword matches, all years, upper bound). At the target's time, 34 prior unique studies (as for M03). Listener or recognizer scoring confirmed in 15: Csapó 2017, Grósz 2018, Gosztolya 2019, Csapó 2019, Csapó 2020, Gosztolya 2020, Zainkó 2021 (7 from the target's group), Hueber 2011, 2012 and 2016, Jaumard-Hakoun 2016, TaL 2021, TaLNet 2021, Zhang 2023 and the Mandarin 2024 study. Objective scores only in 6 group studies (Tóth 2018, Tóth 2020, the 2021 adversarial study, Shandiz 2021, Tóth 2023, Ibrahimov 2023). 13 not classified for this design. Known-item recall: 1.0 (9 of 9); the topic table's earlier seed set gave 0.57. Read: [[6]](#ref-6) (prior), [[7]](#ref-7) (state of the art, [later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ibrahimov, I., Zainkó, C., Gosztolya, G. “Exploring Language Dependency in Ultrasound-to-Speech Synthesis.” *Proc. 13th ISCA Speech Synthesis Workshop (SSW 2025)*, 2025, 163-167. doi:[10.21437/SSW.2025-25](https://doi.org/10.21437/SSW.2025-25). Target. Published workshop paper (24-27 August 2025); no preprint. [wiki: doi-10.21437-ssw.2025-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-ssw.2025-25/article.md)
2. <a id="ref-2"></a>Uttam, S., Kumar, Y., Sahrawat, D., Aggarwal, M., Shah, R. R., Mahata, D., et al. “Hush-Hush Speak: Speech Reconstruction Using Silent Videos.” *Proc. Interspeech 2019*, 2019, 136-140. doi:[10.21437/Interspeech.2019-3269](https://doi.org/10.21437/Interspeech.2019-3269). Prior; English-trained video-to-speech model run on Hindi speech (M03). [wiki: isca-uttam19-hushhush](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19-hushhush/article.md) [wiki: isca-uttam19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19_interspeech/article.md)
3. <a id="ref-3"></a>Silva, A. B., Liu, J. R., Metzger, S. L., Bhaya-Grossman, I., Dougherty, M. E., Seaton, M. P., et al. “A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages.” *Nature Biomedical Engineering*, 2024, 8(8), 977-991. doi:[10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5). Prior; same-participant cross-language syllable classification (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages) [wiki: doi-10.1038-s41551-024-01207-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41551-024-01207-5/article.md) [wiki: pmc-11554235-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11554235-bilingual/article.md) [wiki: pmc-pmc11554235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11554235/article.md)
4. <a id="ref-4"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; typical two-language decoder trained on every test language (M03). [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *arXiv preprint*, 2025. arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). Concurrent; audio-visual recognition in languages absent from training (M03). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md)
6. <a id="ref-6"></a>Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. “Ultrasound-Based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis.” *Proc. Interspeech 2020*, 2020, 2727-2731. doi:[10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031). arXiv:[2008.03152](https://arxiv.org/abs/2008.03152). Prior, same group; English- and Hungarian-trained vocoders compared on Hungarian speakers (M06, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis) [wiki: arxiv-2008.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.03152/article.md) [wiki: isca-csapo20b-uswaveglow](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b-uswaveglow/article.md) [wiki: isca-csapo20b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b_interspeech/article.md)
7. <a id="ref-7"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856-6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). Later; recognition-scored ultrasound-to-speech output (M12). [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
8. <a id="ref-8"></a>Ibrahimov, I., Zainkó, C., Gosztolya, G. “Conformer-based Ultrasound-to-Speech Conversion.” *Proc. Interspeech 2025*, 2025, 5578-5582. doi:[10.21437/Interspeech.2025-2147](https://doi.org/10.21437/Interspeech.2025-2147). arXiv:[2506.03831](https://arxiv.org/abs/2506.03831). Concurrent, same authors; objective metrics against a listening test (M12). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/conformer-based-ultrasound-to-speech-conversion) [wiki: arxiv-2506.03831](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.03831/article.md) [wiki: isca-ibrahimov25-usconformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25-usconformer/article.md) [wiki: isca-ibrahimov25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25_interspeech/article.md)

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
- [`components/M03/cross-language-decoder-training.csv`](../../components/M03/cross-language-decoder-training.csv): M03 topic "cross-language-decoder-training", every candidate paper with its decision (1526 slot-filled, 0 pattern match, usual design in 12, 4 read in full)
- [`components/M12/ultrasound-to-speech-output-evaluation.csv`](../../components/M12/ultrasound-to-speech-output-evaluation.csv): M12 topic "ultrasound-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 51 pattern match, usual design in 21, 3 read in full)


## More reviews in Other sensors

- [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/) (2025). Level with the group's earlier phone accuracy (48.42% vs best 50.54%), but channels are ranked singly on one speaker and the final eight-channel set is not tested in this paper.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
