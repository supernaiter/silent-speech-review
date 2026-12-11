# Exploring Language Dependency in Ultrasound-to-Speech Synthesis

Ibrahim Ibrahimov, Csaba Zainkó, Gábor Gosztolya. 13th ISCA Speech Synthesis Workshop (SSW 2025), pp. 163-167, 2025. [doi:10.21437/SSW.2025-25](https://doi.org/10.21437/SSW.2025-25)

## Verdict

At publication this was the only test of an ultrasound-to-speech system on a second language of its own training speakers (none of 32 earlier ultrasound-to-speech studies runs one, Appendix), so there was no earlier number to beat: Azerbaijani-trained mappings gave mel MSE 0.585, 0.612 and 0.811 on Azerbaijani against 0.774, 0.878 and 0.851 on English (Table 1) [[1]](#ref-1), and no later study repeats the test (Appendix). The changed component, testing in a language absent from training (M03), is standard: video-to-speech [[2]](#ref-2) and ECoG syllable classifiers [[3]](#ref-3) were tested this way before (Appendix). The strongest confound is that English is also the speakers' non-native language, so the 5-43% MSE increase<!--calc--> measures non-native articulation as much as language. The vocoder explanation does not hold: resynthesis favours Azerbaijani for all three speakers (Table 3), which would widen the mapping's Azerbaijani advantage, not erase it. Evaluation (M12) is behind the group's own practice: the vocoder-bias claim rests on MCD gaps of 0.034-0.142 dB<!--calc--> with no listeners.

## Against the field, component by component

### M03 Training and test languages: zero-shot test in a second language

**Usual approach:** 35 of 37 earlier two-language decoders train on every language they test, by pretraining and fine-tuning or joint training [[4]](#ref-4), and none of 32 earlier ultrasound-to-speech studies records a speaker in a second language (Appendix). The paper trains on 38-40 Azerbaijani recordings per speaker and tests on English from the same speakers and session (Sec. 2, Sec. 3.2).

**State of the art:** No shared measure exists. The closest same-participant test (ECoG, 2024) found cross-language syllable accuracy not significantly different from within-language accuracy in one direction and different in the other (P = 0.08 and P = 0.03) [[3]](#ref-3).

The other earlier zero-shot test ran an English-trained model on silent Hindi videos [[2]](#ref-2). Silva et al. kept the speaker fixed [[3]](#ref-3); the target adds a synthesizer and separate errors for mapping and vocoder, a better-controlled protocol, not a new design: standard.

English MSE is 32% and 43% higher for two speakers (p = 0.015 and 0.002) and 5% higher, not significant, for the third (Table 1)<!--calc-->. English is non-native for all speakers (Sec. 2), the Azerbaijani test sentences translate the Rainbow Passage, which also feeds the training material (Sec. 2), and no same-language baseline shows how much MSE varies between two ten-sentence sets.

### M12 Evaluation: spectral distance without listeners

**Usual approach:** Listener tests are routine in this group's work: 7 earlier ultrasound-to-speech studies ran one, 5 from the group, including the 2020 study whose 2D-CNN this paper reuses [[5]](#ref-5) (Appendix). The paper reports MSE and MCD only (Sec. 4).

**State of the art:** In 2026 speech synthesized from tongue ultrasound was scored by a recognizer at 15.93% word error rate for one English speaker [[6]](#ref-6) [later]; no cross-language perceptual score exists.

This undoes a named conclusion: that the vocoder's language bias "explains why the L1 advantage over L2, found on the generated mel spectrograms, vanished" (Sec. 4.4). Resynthesis MCD is lower for Azerbaijani for every speaker (1.549, 1.371, 1.466 against 1.691, 1.405, 1.516; Table 3), so the vocoder favours the same language as the mapping; for speaker 02az both stages favour Azerbaijani while end-to-end MCD favours English (2.882 against 3.045; Table 2). The group's earlier comparison of English- and Hungarian-trained vocoders on Hungarian speakers found 0.01 dB MCD difference (5.37 against 5.38) and no significant listener preference [[5]](#ref-5)<!--calc-->, and the same authors' [concurrent] conformer study found MSE and MCD blind to a difference its listening test detected [[7]](#ref-7). Verdict: behind that best comparable work.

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
| M12 Evaluation | Mel MSE and MCD; no listeners | Listener test, of 32 prior (25 unclassified) (7) | [[6]](#ref-6) (2026): 15.93% WER, one speaker | behind |
| M13 Device and cost | Three male speakers, offline | Few speakers, offline | – | standard |

## Where the claims outrun the evidence

- The corpus aims to "solely focus on the effects of linguistic structure differences" (Sec. 1), but English is non-native for all speakers and the language order within the 15-minute session is unstated (Sec. 2).
- "Revealing the language bias of the vocoder" (Abstract): the bias favours Azerbaijani, which the vocoder never saw (Table 3); the authors' own account, "non-native pronunciation" (Sec. 5), is a speaker effect.
- The HiFi-GAN variant was chosen "after testing several available versions" (Sec. 4.4) on unnamed data; on the test sentences that would be test-set selection.
- "Language-dependent on two distinct levels" (Sec. 4.4) rests on three speakers and ten sentences per language, significant for two of three speakers per stage (Tables 1 and 3); the authors plan more speakers (Sec. 5).

## What the field needs next

- M03: native English speakers producing Azerbaijani, or balanced bilinguals, in counterbalanced order.
- M06: a vocoder fine-tuned on Azerbaijani against the English model, as the authors plan (Sec. 5).
- M12: listener or recognizer scores per language, with a within-language baseline.

## Questions for the authors

- In what order were the two languages recorded within each session?
- Do Azerbaijani Rainbow Passage test sentences also occur in training or development data?
- How were mel-spectrograms normalized for MSE, and frames aligned for MCD?
- On which recordings was HiFi-GAN VCTK V1 chosen?

## Appendix: literature search

**M03, cross-language-decoder-training.** Inclusion rule: decoders, recognizers or synthesizers of speech content from non-acoustic or audio-visual input whose own experiments decode two or more languages or transfer a decoder across languages; speech production only; versions counted once; target excluded. Prior = first public before 2025-02, [concurrent] 2025-02 to 2026-02. Design compared: test in a language absent from training, and whether the test speakers are the training speakers. Counts: 1,526 unique studies slot-filled for M03; the topic table classifies 24 prior two-language decoders (before 2023-11) by design, plus 12 decoders of 2023-12 to 2024-07 classified here and Silva 2024, giving 37 prior unique studies (confirmed). Zero-shot test in a language absent from training: 2 of 37 (Uttam 2019, Silva 2024); same speakers: 1 of 37; the other 35 train on every test language. The 12 added decoders use "zero-shot" only for cross-dataset, cross-modality or speaker transfer. Ultrasound-to-speech subset: 32 prior unique studies (topic table of ultrasound-to-speech mapping, merged by title); main-text keyword search for cross-lingual, bilingual, multilingual and second-language terms: 0 test a second language; 2 involve two languages without crossing them (separate Hungarian and English subjects; English- against Hungarian-trained vocoder). Hu 2022 (acoustic-to-articulatory inversion from English ultrasound applied to Cantonese acoustic recognition) has no ultrasound input at test and is counted as transfer. Target reference list: 12 cited decoders, none tests a language absent from training. Known-item recall: 1.0 (6 of 6). Papers read: [[3]](#ref-3), [[2]](#ref-2) (deciding priors).

**M12, ultrasound-to-speech-output-evaluation.** Inclusion rule: ultrasound-to-speech mapping studies; design compared: listener or recognizer scoring of the synthesized output against spectral distance only (MCD, MSE); recognition-only, contour tracking and reviews excluded; versions counted once. Counts: 51 unique studies (keyword matches, all years, upper bound). At the target's time, 32 prior unique studies; listener tests confirmed in 7 of them (Csapó 2017, Grósz 2018, Gosztolya 2019, Csapó 2019, Csapó 2020, Hueber 2011, Hueber 2016), 5 from the target's group; the other 25 are not classified for this design. Known-item recall: 1.0 (9 of 9); the topic table's earlier seed set gave 0.57. Read: [[5]](#ref-5) (prior), [[6]](#ref-6) (state of the art, [later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [exploring-language-dependency-in-ultrasound-to-speech-synthesis.bib](exploring-language-dependency-in-ultrasound-to-speech-synthesis.bib).

1. <a id="ref-1"></a>Ibrahimov, I., Zainkó, C., Gosztolya, G. “Exploring Language Dependency in Ultrasound-to-Speech Synthesis.” *Proc. 13th ISCA Speech Synthesis Workshop (SSW 2025)*, 2025, 163-167. doi:[10.21437/SSW.2025-25](https://doi.org/10.21437/SSW.2025-25). Target. Published workshop paper (24-27 August 2025); no preprint. [wiki: doi-10.21437-ssw.2025-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-ssw.2025-25/article.md)
2. <a id="ref-2"></a>Uttam, S., Kumar, Y., Sahrawat, D., Aggarwal, M., Shah, R. R., Mahata, D., et al. “Hush-Hush Speak: Speech Reconstruction Using Silent Videos.” *Proc. Interspeech 2019*, 2019, 136-140. doi:[10.21437/Interspeech.2019-3269](https://doi.org/10.21437/Interspeech.2019-3269). Prior; English-trained video-to-speech model run on Hindi speech (M03). [wiki: isca-uttam19-hushhush](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19-hushhush/article.md) [wiki: isca-uttam19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19_interspeech/article.md)
3. <a id="ref-3"></a>Silva, A. B., Liu, J. R., Metzger, S. L., Bhaya-Grossman, I., Dougherty, M. E., Seaton, M. P., et al. “A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages.” *Nature Biomedical Engineering*, 2024, 8(8), 977-991. doi:[10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5). Prior; same-participant cross-language syllable classification (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages) [wiki: doi-10.1038-s41551-024-01207-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41551-024-01207-5/article.md) [wiki: pmc-11554235-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11554235-bilingual/article.md) [wiki: pmc-pmc11554235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11554235/article.md)
4. <a id="ref-4"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; typical two-language decoder trained on every test language (M03). [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
5. <a id="ref-5"></a>Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. “Ultrasound-Based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis.” *Proc. Interspeech 2020*, 2020, 2727-2731. doi:[10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031). arXiv:[2008.03152](https://arxiv.org/abs/2008.03152). Prior, same group; English- and Hungarian-trained vocoders compared on Hungarian speakers (M06, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis) [wiki: arxiv-2008.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.03152/article.md) [wiki: isca-csapo20b-uswaveglow](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b-uswaveglow/article.md) [wiki: isca-csapo20b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b_interspeech/article.md)
6. <a id="ref-6"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856-6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). Later; recognition-scored ultrasound-to-speech output (M12). [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
7. <a id="ref-7"></a>Ibrahimov, I., Zainkó, C., Gosztolya, G. “Conformer-based Ultrasound-to-Speech Conversion.” *Proc. Interspeech 2025*, 2025, 5578-5582. doi:[10.21437/Interspeech.2025-2147](https://doi.org/10.21437/Interspeech.2025-2147). arXiv:[2506.03831](https://arxiv.org/abs/2506.03831). Concurrent, same authors; objective metrics against a listening test (M12). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/conformer-based-ultrasound-to-speech-conversion) [wiki: arxiv-2506.03831](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.03831/article.md) [wiki: isca-ibrahimov25-usconformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25-usconformer/article.md) [wiki: isca-ibrahimov25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25_interspeech/article.md)
