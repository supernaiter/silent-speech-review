# Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces

Menezes, J., Mouras, A., Fietkau, A.-L., Kazzy, D., Birkholz, P. · Proc. Interspeech 2025, pp. 5058-5062 · 2025 · [doi:10.21437/Interspeech.2025-759](https://doi.org/10.21437/Interspeech.2025-759)


**Section:** [Radar, RF & Wi-Fi](../../README.md#radar-rf--wi-fi)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Not stated | Same production as test |  | ✕ Not reported (Training speaking mode not given.) |
| M02 Teacher signal | Phoneme labels from audio segmentation | Phoneme labels from audio segmentation [@menezes2022antennas] |  | ● Standard (–) |
| M03 Train / calibrate | Per-speaker and pooled SVMs, nested hyperparameter search | Per-speaker classifiers |  | ● Standard (–) |
| M04 Use-time act | Not stated; audio recorded | Silent or audible, stated |  | ✕ Not reported (Called silent; audio segments every phoneme.) |
| M05 Sensing | On-face radar plus 15-sensor palate (OPG) | RF sensing alone | 11 of 12 | ● Standard (Radar is a new partner; EMA-plus-palate fusion is older.) |
| M06 Decoding | Middle frame, concatenated features, RBF SVM | Hand-picked frame or features, classical classifier |  | ● Standard (Gain mostly on consonants.) |
| M07 Runtime aids | None (closed set) | None |  | – Not applicable (–) |
| M08 Output | One of 26 phoneme classes | Closed-set class labels |  | ● Standard (Authors concede limited applicability.) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Prompted logatomes, audio-segmented | Prompted items |  | ● Standard (–) |
| M12 Evaluation | 50 repeated nested CV runs; speakers pooled, none held out | Per-speaker cross-validation |  | ● Standard (Significance tested over CV repetitions, not tokens or speakers; does not support the Sec. 4 significance claim.) |
| M13 Hardware & limits | Wired lab setup, two computers, custom palate | Laboratory setup |  | ● Standard (–) |

</details>

## Verdict

At publication the headline, 90.06% mean single-speaker accuracy on 26 German phonemes from radar plus optopalatography with three speakers [[1]](#ref-1), was level with the best earlier radar result, which the paper gives as 89% over two speakers and 25 phonemes [[2]](#ref-2); no later result is reported, and the paper cites 93.44% over eight speakers for the same group's [concurrent] radar-only study without stating its configuration [[3]](#ref-3). Sensing, the one component the paper changes, is standard: radar is a new partner for a palate sensor among 12 earlier radio-frequency recognizers (Appendix), but concatenating articulatory and palate features for phone recognition dates from EMA work [[4]](#ref-4), [[5]](#ref-5). What the pairing buys is small: 1.15 points with speakers pooled and 0.80 to 2.55 points per speaker, about four fifths of it on consonants<!--calc-->. The claim that this gain is statistically significant rests on tests over 50 cross-validation repetitions of the same 780 pooled tokens (260 per speaker), which are not independent samples, and the pooled gain amounts to about 9 tokens<!--calc-->. "Silent" describes the sensors, not the speech: every phoneme is cut from the audio of its own utterance, which requires audible production, and the speaking mode is not stated (Sec. 2.2)<!--calc-->. The pooled score (Sec. 2.3) holds no speaker out, so it does not support the claimed multi-speaker promise.

## Against the field, component by component

### M05 Sensors: radar with a second articulatory sensor

**Usual approach:** 11 of the 12 earlier radio-frequency recognizers sense the articulators with radio-frequency signals alone (Appendix), from on-face antennas [[2]](#ref-2), [[6]](#ref-6) to contactless IR-UWB radar [[7]](#ref-7); outside radio frequency, palate contact data were concatenated with EMA coil data for phone recognition in 2000 and 2006 [[4]](#ref-4), [[5]](#ref-5). The paper adds a 15-sensor optopalatograph worn on the palate and concatenates its readings with the radar spectra of two receiving antennas (Sec. 2.1, 2.3).

**State of the art:** in 2025 the paper reports 93.44% mean single-speaker and 88.94% with eight speakers pooled for the same group's [concurrent] on-face radar alone, online five months earlier, with nested cross-validated SVMs [[3]](#ref-3); configuration and phoneme set are not stated (Sec. 3). Before it, 89%, the mean of 93% and 85% for two speakers with LDA, session-dependent [[2]](#ref-2).

Fusing radar with a second non-acoustic sensor is not new: the Scientific Data version of RVTALL fused UWB radar with lip video for 15-word and 10-sentence classification [[8]](#ref-8). Of 28 records that mention both radar and palate sensing, only the target fuses them (Appendix), so the paper's own "first" claim (Sec. 1) is accurate for the pairing. The design is not: MOCHA-based recognizers concatenated palate contact features with EMA features, and adding EPG gave "another 1.5% absolute PER reduction" [[5]](#ref-5), the same size as the 1.15 to 1.58 points here.

The gain is small against a strong starting point. Radar alone gives 86.25% to 92.38% per speaker and OPG alone 70.61% mean; fusion adds 1.58 points (1.79% relative) single-speaker and 1.15 points (1.35% relative) pooled (Tables 2-3). By class, consonants gain 2.04 points, lax vowels 0.87 and tense vowels 0.03 (Table 4)<!--calc-->. The best evidence of complementary information is the /t/–/S/ pair, whose mutual confusion falls from 12.75% to 5.80% (Sec. 3). Verdict: standard; radar is a new partner, but the fusion design and its one-point gain repeat EMA-plus-palate work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Not stated | Same production as test | – | not reported |
| M02 Training-only supervision | Phoneme labels from audio segmentation | Phoneme labels from audio segmentation [[6]](#ref-6) | – | standard |
| M03 Training and adaptation | Per-speaker and pooled SVMs, nested hyperparameter search | Per-speaker classifiers | – | standard |
| M04 Use-time action | Not stated; audio recorded | Silent or audible, stated | – | not reported |
| M05 Sensors | On-face radar plus 15-sensor palate (OPG) | RF sensing alone (11) | – | standard |
| M06 Processing and decoding | Middle frame, concatenated features, RBF SVM | Hand-picked frame or features, classical classifier | – | standard |
| M07 Lexicon and LM | None (closed set) | None | – | not applicable |
| M08 Output | One of 26 phoneme classes | Closed-set class labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted logatomes, audio-segmented | Prompted items | – | standard |
| M12 Evaluation | 50 repeated nested CV runs; speakers pooled, none held out | Per-speaker cross-validation | – | standard |
| M13 Device and cost | Wired lab setup, two computers, custom palate | Laboratory setup | – | standard |

## Where the claims outrun the evidence

- Significance (Sec. 2.3, Sec. 3). The 50 accuracies per condition re-partition the same tokens, so their spread measures fold assignment, not sampling of speakers or tokens, and a test over them makes small differences significant as repetitions grow. An independent t-test is applied when normality holds, while the fallback Wilcoxon signed-rank test is paired, so the procedure mixes unpaired and paired designs (Sec. 2.3). Table 2 does show what holds up: the gain has the same sign for all three speakers.
- Speaking mode. Phoneme boundaries come from the audio of each utterance (Sec. 2.2), as in the group's earlier radar work [[6]](#ref-6), and test frames are selected the same way. No experiment in Sec. 3 tests silent articulation or segmentation without audio.
- Multiple speakers. The multi-speaker evaluation pools all speakers (Sec. 2.3); the small gap between 86.55% and 90.06% (Sec. 3) does not measure new speakers. With the group's earlier electro-optical stomatography palate, speaker-independent command-word accuracy was 56% to 62% against 97% to 99.5% speaker-dependent [[9]](#ref-9).
- "In line with the state of the art" (Sec. 4) compares 26, 25 and 9 phonemes with three, two and five speakers.

## What the field needs next

- M04 and M05: the same radar-plus-palate corpus produced silently, with phoneme timing from the prompt or the sensors instead of audio.
- M12: a held-out-speaker test of radar, OPG and fusion, with a paired test over tokens or speakers instead of over cross-validation repetitions.
- M06: utterance-level sequence decoding of the fused streams.

## Questions for the authors

- Were the logatomes spoken aloud, whispered or mouthed?
- How would the middle frame be found at test time without audio?
- What are the standard deviations of the 50 multi-speaker accuracies, and were the radar and fusion runs compared on identical folds?
- Were the 0-to-1 normalisation bounds computed on all tokens before each repetition, including test folds?

## Appendix: literature search

Chronology: prior = first public before 2025-02 (target first public 2025-08, ISCA Archive); [concurrent] = 2025-02 to 2026-02; [later] = after 2026-02. Versions are merged by title; same-group papers count as separate studies.

- M05 rf-sensing-with-second-articulatory-sensor. Inclusion rule: speech or silent-speech recognizers that sense the articulators with radar or other RF signals (on-face antennas, IR-UWB, CW, FMCW or SFCW radar, mmWave, Wi-Fi channel sensing, RFID or backscatter) and report a recognition score for phonemes, words, commands or sentences; the design compared is RF as sole articulatory input versus RF fused with a second non-acoustic articulatory sensor. Audio used only for segmentation or labels is not a second sensor; radar that recovers the acoustic signal, tongue-movement detection without speech units, datasets without a recognizer, reviews and non-RF studies are excluded. All studies with any sensor recorded (not the topic population): slot-filled 7,329 unique studies; topic keyword matches 43 unique studies; an include or exclude decision on every candidate, plus two RF recognizers from the target's reference list, leaves 12 prior unique studies. RF alone 11 ([[7]](#ref-7), [[2]](#ref-2), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[6]](#ref-6), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17)); RF fused with a second non-acoustic sensor 1 ([[8]](#ref-8), lip video in the Scientific Data version; the arXiv record fuses two radars); RF with an intraoral sensor 0. Non-RF precedents for an articulatory sensor concatenated with a palate sensor in phone recognition, read at the matching passage: [[4]](#ref-4), [[5]](#ref-5). [Concurrent] 3, all RF alone, including [[3]](#ref-3); [later] 1, RF alone. Absence check: keyword matches for radar or microwave together with palate sensing across the collection give 28 records; besides the target's two records, all mention the two only in related work or references. Read in full: target; read at the matching passage: [[8]](#ref-8), [[7]](#ref-7), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5); abstracts with the values the target cites: [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9). Known-item recall 1.0 (5 of 5 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Menezes, J., Mouras, A., Fietkau, A.-L., Kazzy, D., Birkholz, P. “Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces.” *Proc. Interspeech 2025*, 2025, 5058-5062. doi:[10.21437/Interspeech.2025-759](https://doi.org/10.21437/Interspeech.2025-759). Target. [wiki: isca-menezes25-radaropg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-menezes25-radaropg/article.md) [wiki: isca-menezes25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-menezes25_interspeech/article.md)
2. <a id="ref-2"></a>Birkholz, P., Stone, S., Wolf, K., Plettemeier, D. “Non-Invasive Silent Phoneme Recognition Using Microwave Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(12), 2404-2411. doi:[10.1109/TASLP.2018.2865609](https://doi.org/10.1109/TASLP.2018.2865609).
3. <a id="ref-3"></a>Menezes, J., Schütze, M., Schaffer, P., Plettemeier, D., Birkholz, P. “Exploring Antenna Placement Configurations with a Radar-based Silent Speech Interface.” *Proc. IEEE ICASSP 2025*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890284](https://doi.org/10.1109/ICASSP49660.2025.10890284). [concurrent]
4. <a id="ref-4"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
5. <a id="ref-5"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
6. <a id="ref-6"></a>Possamai de Menezes, J. V., Amini Digehsara, P., Wagner, C., Mütze, M., Bärhold, M., Schaffer, P., et al. “Evaluation of Different Antenna Types and Positions in a Stepped Frequency Continuous-Wave Radar-Based Silent Speech Interface.” *Proc. Interspeech 2022*, 2022, 3633-3637. doi:[10.21437/Interspeech.2022-10431](https://doi.org/10.21437/Interspeech.2022-10431). [wiki: isca-vitormenezes22-sfcwradar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vitormenezes22-sfcwradar/article.md) [wiki: isca-vitormenezes22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vitormenezes22_interspeech/article.md)
7. <a id="ref-7"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md)
8. <a id="ref-8"></a>Ge, Y., Tang, C., Li, H., Chen, Z., Wang, J., Li, W., et al. “A comprehensive multimodal dataset for contactless lip reading and acoustic analysis.” *Scientific Data*, 2023, 10(895). doi:[10.1038/s41597-023-02793-w](https://doi.org/10.1038/s41597-023-02793-w). arXiv:[2303.08295](https://arxiv.org/abs/2303.08295). The video plus UWB fusion appears in the Scientific Data version; the arXiv record (2303.08295, earlier title "A large-scale multimodal dataset of human speech recognition") fuses mmWave and UWB radar. [wiki: doi-10.1038-s41597-023-02793-w](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-023-02793-w/article.md) [wiki: arxiv-2303.08295](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08295/article.md) [wiki: pmc-10719268-rvtall](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10719268-rvtall/article.md) [wiki: pmc-10719268-mmdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10719268-mmdataset/article.md)
9. <a id="ref-9"></a>Stone, S., Birkholz, P. “Cross-Speaker Silent-Speech Command Word Recognition Using Electro-Optical Stomatography.” *Proc. IEEE ICASSP 2020*, 2020, 7849-7853. doi:[10.1109/ICASSP40776.2020.9053447](https://doi.org/10.1109/ICASSP40776.2020.9053447).
10. <a id="ref-10"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “RaSSpeR: Radar-Based Silent Speech Recognition.” *Proc. Interspeech 2021*, 2021, 646-650. doi:[10.21437/Interspeech.2021-1413](https://doi.org/10.21437/Interspeech.2021-1413). [wiki: isca-ferreira21-rassper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ferreira21-rassper/article.md) [wiki: isca-ferreira21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ferreira21_interspeech/article.md)
11. <a id="ref-11"></a>Hameed, H., Usman, M., Tahir, A., Hussain, A., Abbas, H., Cui, T. J., et al. “Pushing the limits of remote RF sensing by reading lips under the face mask.” *Nature Communications*, 2022, 13, 5168. doi:[10.1038/s41467-022-32231-1](https://doi.org/10.1038/s41467-022-32231-1). [wiki: doi-10.1038-s41467-022-32231-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-32231-1/article.md) [wiki: pmc-9452506-rflipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflipread/article.md)
12. <a id="ref-12"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A user-friendly headset for radar-based silent speech recognition.” *Proc. Interspeech 2022*, 2022, 4835-4839. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
13. <a id="ref-13"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md) [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md)
14. <a id="ref-14"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md) [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md)
15. <a id="ref-15"></a>Lee, S., Shin, Y., Kim, M., Seo, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases.” *IEEE Access*, 2023, 11, 144844-144859. doi:[10.1109/ACCESS.2023.3344177](https://doi.org/10.1109/ACCESS.2023.3344177). arXiv:[2312.09572](https://arxiv.org/abs/2312.09572). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases) [wiki: doi-10.1109-access.2023.3344177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2023.3344177/article.md) [wiki: arxiv-2312.09572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09572/article.md)
16. <a id="ref-16"></a>Hameed, H., Lubna, Usman, M., Kazim, J. U. R., Assaleh, K., Arshad, K., et al. “Artificial intelligence enabled smart mask for speech recognition for future hearing devices.” *Scientific Reports*, 2024, 14, 30112. doi:[10.1038/s41598-024-81904-y](https://doi.org/10.1038/s41598-024-81904-y). [wiki: doi-10.1038-s41598-024-81904-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-81904-y/article.md) [wiki: pmc-11614889-rfid-smart-mask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11614889-rfid-smart-mask/article.md)
17. <a id="ref-17"></a>Zhang, H., Ruan, H., Zhao, H., Wang, Z., Hu, S., Cui, T. J., et al. “Microwave Speech Recognizer Empowered by a Programmable Metasurface.” *Advanced Science*, 2024, 11(17), 2309826. doi:[10.1002/advs.202309826](https://doi.org/10.1002/advs.202309826). [wiki: pmc-11077686-metasurface](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11077686-metasurface/article.md)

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
- [`components/M05/rf-sensing-with-second-articulatory-sensor.csv`](../../components/M05/rf-sensing-with-second-articulatory-sensor.csv): M05 topic "rf-sensing-with-second-articulatory-sensor", every candidate paper with its decision (7329 slot-filled, 43 pattern match, usual design in 11, 6 read in full)


## More reviews in Radar, RF & Wi-Fi

- [IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks](../ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol/) (2025). Level with the best 50-word radar result (91.1%, one person, held-out sessions); learning beats the group's hand-crafted features, but whether words were mouthed or voiced is unstated.
- [Articulatory movements influence electromagnetic wave transmission through the vocal tract](../articulatory-movements-influence-electromagnetic-wave-transmission-through-the-vocal-tract/) (2026). Physical modeling and measurement of contact RF transmission through the vocal tract for three sustained vowels in two participants; simulations qualitatively agree with measurements below about 3 GHz.
- [Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter](../lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter/) (2026). Wi-Fi backscatter lip sensing and subword sentence output are standard; open-sentence decoding is untested, with no sentence-disjoint split and 36.87% WER.
- [IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases](../ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases/) (2023). FERASEC is a standard engineered radar front end with a large gain over 2016 features; phoneme novelty holds only for consonant syllables, and evaluation is within-speaker.
- [Movement Detection of Tongue and Related Body Parts Using IR-UWB Radar](../movement-detection-of-tongue-and-related-body-parts-using-ir-uwb-radar/) (2022). Chin-aimed radar and an envelope + GMM-HMM front end are standard; the binary rest-vs-touch task shows some closed-mouth movement, not tongue-specific sensing.
- [RaSSpeR: Radar-based Silent Speech Recognition](../rassper-radar-based-silent-speech-recognition/) (2021). First FMCW radar word recognizer: 82.6% on 13 words, near the earlier 85% on 10 words with IR-UWB; tested within one session, and the paper never says whether words were mouthed or voiced.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
