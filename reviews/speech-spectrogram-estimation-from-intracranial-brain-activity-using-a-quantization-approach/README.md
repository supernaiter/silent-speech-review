# Speech Spectrogram Estimation from Intracranial Brain Activity using a Quantization Approach

Angrick, Herff, Johnson, Shih, Krusienski, Schultz · Proc. Interspeech 2020, 2777-2781 · 2020 · [doi:10.21437/Interspeech.2020-2946](https://doi.org/10.21437/Interspeech.2020-2946)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt recitation of 50 Harvard sentences after audiovisual prompt | Overt reading or repetition |  | ● Standard |
| M02 Teacher signal | 40-band log-mel of the paired audio, quantized | Continuous spectral targets from paired audio |  | ● Standard (Targets quantized per bin (§2.3).) |
| M03 Train / calibrate | One participant, 5-fold CV (40/10 sentences) | Per-participant training |  | ● Standard (Participant chosen from an earlier analysis (§2.1).) |
| M04 Use-time act | Overt speech, offline | Overt speech production |  | ● Standard |
| M05 Sensing | Clinical ECoG grid, strip and depth electrodes, 64 channels | Clinical ECoG |  | ● Standard |
| M06 Decoding | Per-bin LDA over 3-22 quantized log-mel levels (median-cut or sigmoid) | Continuous regression, of 8 earlier | 7 of 8 | ▲ Ahead (None of 8 earlier synthesizers classify quantized levels; no regression baseline on the same data.) |
| M07 Runtime aids | None | No language model |  | – Not applicable |
| M08 Output | Griffin-Lim, 8 iterations | Griffin-Lim or vocoder |  | ● Standard |
| M09 Confirmation | Offline | Offline |  | – Not applicable |
| M10 Correction | Offline | Offline |  | – Not applicable |
| M11 Eval reference | Recorded audio of the same utterance | Recorded audio |  | ● Standard |
| M12 Evaluation | Pearson r per bin, STOI, temporal-shift chance, 5-fold CV | Correlation against chance |  | ● Standard (Interval count behind the headline not stated (Fig. 4).) |
| M13 Hardware & limits | Offline, clinical ECoG | Offline clinical recording |  | – Not applicable |

</details>

## Verdict

The paper's [[1]](#ref-1) mean spectrogram correlation of r = 0.5 for one ECoG participant had no matched comparator: the group's CNN regression on the same Harvard-sentence corpus reported a mean Spearman ρ of 0.58 for its best participant [[2]](#ref-2), the best earlier Pearson value was r = 0.69 for the best of six participants speaking single words [[3]](#ref-3), and today a deep regression network reaches a mean PCC of 0.806 over 48 participants speaking words [[4]](#ref-4) [later]. The one changed component is the mapping (M06): per-bin classification over quantized log-mel levels replaces the continuous regression of 7 of 8 earlier intracranial speech synthesizers, none of which classified quantized spectral values (Appendix), and the closest earlier work quantized only F0 in EMG [[5]](#ref-5), so the design is ahead. Its purpose, bounded output without the amplitude spikes of regression (§1), is not tested: no unquantized decoder is run on the same participant, features and folds (§3), and the authors themselves say that the spike comparison remains to be done (§4). The finer speech-band detail of sigmoid quantization, shown for one utterance with perfect labels (§3.1, Fig. 3), does not carry over to decoding, where median-cut scores the higher STOI, 0.27 against 0.22 averaged over interval counts (§3.2), and the paper does not discuss the difference. Its practical test came in the group's closed-loop sEEG synthesizer [[6]](#ref-6) [concurrent].

## Against the field, component by component

### M06 Processing and decoding: classification over quantized spectral levels

**Usual approach:** Of 8 intracranial speech synthesizers first public before 2020-04, 7 regress continuous acoustic values, 4 with linear models [[7]](#ref-7), one being the group's pilot (target ref. 6), and 3 with deep networks [[3]](#ref-3), [[8]](#ref-8), and 1 concatenates stored speech units [[9]](#ref-9), also shown at the 2019 BCI meeting [[10]](#ref-10); none classifies quantized spectral values (Appendix). The paper trains one linear discriminant classifier per log-mel bin over 3 to 22 median-cut or sigmoid intervals (§2.3-2.4).

**State of the art:** The strongest multi-participant result on ECoG spectrogram reconstruction is a mean PCC of 0.806 across 48 participants producing words, from a deep regression network (2024) [[4]](#ref-4) [later]. The paper's r = 0.5 is 0.306 lower<!--calc-->, but corpus, speech unit, participant count and decoder all differ, so the gap is not the cost of quantization. Later intracranial synthesizers went back to continuous regression, linear [[11]](#ref-11) or deep [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15) [later].

Among studies that pair quantization with spectral or pitch targets and a classifier, none earlier than the target uses quantized spectral classes as the decoding target (Appendix). The closest prior lies outside intracranial work and is cited by the target: in EMG-to-speech, the group turned F0 prediction "from a regression into a recognition problem", beat its regression baseline in listening tests, and named a quantize-and-recognize approach "for the spectral features" as the next step; it credits the idea to audio generation [[5]](#ref-5). The design is new for neural-to-spectral mapping, not as a modelling idea. Bounded output was not new either: unit selection plays only stored speech, in EMG [[16]](#ref-16), [[17]](#ref-17) as in ECoG [[9]](#ref-9) and intracortical recordings [[18]](#ref-18) [concurrent]. Repetition is limited to five folds, two quantizers and interval counts from 3 to 22 in one participant (§3). Verdict: ahead by design; its benefit over regression is a separate, open finding.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt recitation of 50 Harvard sentences after audiovisual prompt | Overt reading or repetition | – | standard |
| M02 Training-only supervision | 40-band log-mel of the paired audio, quantized | Continuous spectral targets from paired audio | – | standard |
| M03 Training and adaptation | One participant, 5-fold CV (40/10 sentences) | Per-participant training | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech production | – | standard |
| M05 Sensors | Clinical ECoG grid, strip and depth electrodes, 64 channels | Clinical ECoG | – | standard |
| M06 Processing and decoding | Per-bin LDA over 3-22 quantized log-mel levels (median-cut or sigmoid) | Continuous regression, of 8 earlier (7) | – | ahead |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | Griffin-Lim, 8 iterations | Griffin-Lim or vocoder | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Recorded audio of the same utterance | Recorded audio | – | standard |
| M12 Evaluation | Pearson r per bin, STOI, temporal-shift chance, 5-fold CV | Correlation against chance | – | standard |
| M13 Device and cost | Offline, clinical ECoG | Offline clinical recording | – | not applicable |

## Where the claims outrun the evidence

- The conclusion that quantization reduces the feature space "while maintaining a close resemblance to the original speech signal" (§4) rests on dequantization with perfect labels (§3.1, Figs. 2-3). Decoded output reaches r = 0.5 and STOI 0.22-0.27 (§3.2); with no regression decoder on the same data, the cost or gain of quantization is unknown.
- The motivation, spikes from unbounded regression (§1), is never measured, as the authors concede (§4): the paper shows feasibility, not the advantage it argues for.
- Sigmoid quantization is described as keeping "more information in the higher frequencies" in one example (§3.1), yet median-cut has the higher decoded intelligibility (§3.2); the paper leaves this tension undiscussed.
- The headline r = 0.5 does not name the quantizer, interval count or growth rate behind it (Abstract; Fig. 4), and STOI is averaged "across all intervals" (§3.2), including three-interval settings, so neither number describes one chosen system.
- The participant was the "most promising" of an earlier analysis (§2.1), a single-subject limit the authors state (§4).

## What the field needs next

- M06: the same features and folds run on quantized levels and by regression, with peak output level and spike counts next to correlation.
- M06: quantized targets with a nonlinear classifier against a regression network of the same size, the step the authors themselves propose (§2.4).
- M12: interval count and growth rate chosen on training folds, with held-out scores for several participants.

## Questions for the authors

- Which quantizer, interval count and growth rate give r = 0.5, and how were they chosen?
- Were interval boundaries and the dequantization medians fit on training folds only?
- Is the participant the 68-electrode one of the earlier CNN study, and what did that regression reach under this 5-fold split?
- Was one contact used per depth electrode to reach 64 channels (§2.1-2.2), and if so which?

## Appendix: literature search

Population: human decoders that reconstruct speech acoustics (spectrogram, formant or vocoder parameters, or waveform) from intracranial recordings (ECoG, sEEG, intracortical arrays) during speech production, drawn from the 180-study keyword pool of the intracranial-synthesis topic tables plus the decoders the target cites; heard-speech reconstruction, text or phoneme decoders, word or phoneme classifiers, reviews and non-intracranial signals excluded; versions merged; every candidate has an include or exclude decision in the topic file. Prior means first public before 2020-04; [concurrent] 2020-04 to 2021-04 (target first public 2020-10). Result: 8 prior studies and 2 [concurrent]. Works the target cites outside the population: heard-speech reconstruction (Akbari 2019) and surface EMG F0 generation (Diener 2019, the closest cross-signal prior, read in full).

- M06, intracranial-synthesis-decoder-architecture (topic table, appended). Inclusion rule: the population above, classified by the form of the neural-to-acoustic mapping (continuous regression, linear or deep network; classification over quantized acoustic intervals; unit selection). Counts: 7,345 unique studies slot-filled for M06; 180 unique studies keyword matches. Prior designs: continuous regression 7 of 8, linear 4 (Guenther 2009, Kalman filter; Martin 2014; Chakrabarti 2015; Herff 2016, the target's ref. 6) and deep network 3 (Angrick 2019, JNE; Anumanchipalli 2019; Angrick 2019, Neurocomputing, the target's ref. 12); unit selection 1 (Herff 2019); quantized classification 0; [concurrent]: quantized classification 1 of 2 [[6]](#ref-6), unit selection 1 (keyword pool, designs labelled per study). Whole-collection keyword check (quantization or discretization terms with spectral, mel, cepstral, F0 or pitch terms near a classifier, main text): 708 texts with quantization terms, 15 matches, all checked at the matching passage, 0 earlier with the same design. Read: [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9); state of the art [[4]](#ref-4). Known-item recall 1.0 (3 of 3 target-cited intracranial decoders in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Angrick, M., Herff, C., Johnson, G., Shih, J., Krusienski, D., Schultz, T. “Speech Spectrogram Estimation from Intracranial Brain Activity using a Quantization Approach.” *Proc. Interspeech 2020*, 2020, 2777–2781. doi:[10.21437/Interspeech.2020-2946](https://doi.org/10.21437/Interspeech.2020-2946). Target. [wiki: isca-angrick20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-angrick20_interspeech/article.md)
2. <a id="ref-2"></a>Angrick, M., Herff, C., Johnson, G., Shih, J., Krusienski, D., Schultz, T. “Interpretation of Convolutional Neural Networks for Speech Regression from Electrocorticography.” *Proc. ESANN 2018, Bruges*, 2018. <https://www.esann.org/sites/default/files/proceedings/legacy/es2018-102.pdf> Prior; conference version of the target's ref. [12] (Neurocomputing 342, 2019, doi:10.1016/j.neucom.2018.10.080); CNN regression on the same Harvard-sentence ECoG corpus.
3. <a id="ref-3"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Prior (bioRxiv 2018-11); ECoG DenseNet regression with a WaveNet vocoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
4. <a id="ref-4"></a>Chen, X., Wang, R., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “A neural speech decoding framework leveraging deep learning and speech synthesis.” *Nature Machine Intelligence*, 2024, 6, 467–480. doi:[10.1038/s42256-024-00824-8](https://doi.org/10.1038/s42256-024-00824-8). Later (bioRxiv 2023-09); 48 ECoG participants, word production. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis) [wiki: doi-10.1038-s42256-024-00824-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-024-00824-8/article.md) [wiki: pmc-12965882-nmidecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12965882-nmidecode/article.md) [wiki: doi-10.1101-2023.09.16.558028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.09.16.558028/article.md)
5. <a id="ref-5"></a>Diener, L., Umesh, T., Schultz, T. “Improving Fundamental Frequency Generation in EMG-to-Speech Conversion Using a Quantization Approach.” *2019 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019, 682–689. doi:[10.1109/ASRU46091.2019.9003804](https://doi.org/10.1109/ASRU46091.2019.9003804). Prior; target ref. [19]; quantized F0 classification in EMG-to-speech.
6. <a id="ref-6"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Concurrent (bioRxiv 2020-12); closed-loop sEEG synthesis with nine sigmoid-quantized levels per bin. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
7. <a id="ref-7"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; linear spectrotemporal decoding from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md)
8. <a id="ref-8"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior (bioRxiv 2018-11); bLSTM regression via articulatory kinematics. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
9. <a id="ref-9"></a>Herff, C., Diener, L., Angrick, M., Mugler, E., Tate, M. C., Goldrick, M. A., et al. “Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices.” *Frontiers in Neuroscience*, 2019, 13, 1267. doi:[10.3389/fnins.2019.01267](https://doi.org/10.3389/fnins.2019.01267). Prior; ECoG unit selection. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co) [wiki: doi-10.3389-fnins.2019.01267](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.01267/article.md) [wiki: pmc-6882773-b2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-b2speech/article.md) [wiki: pmc-6882773-braintospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-braintospeech/article.md)
10. <a id="ref-10"></a>Huggins, J. E., Guger, C., Aarnoutse, E., Allison, B., Anderson, C. W., Bedrick, S., et al. “Workshops of the Seventh International Brain-Computer Interface Meeting: Not Getting Lost in Translation.” *Brain-Computer Interfaces*, 2019. doi:[10.1080/2326263X.2019.1697163](https://doi.org/10.1080/2326263X.2019.1697163). Prior; workshop report. [wiki: pmc-7539697-bciworkshops](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7539697-bciworkshops/article.md)
11. <a id="ref-11"></a>Le Godais, G., Roussel, P., Bocquelet, F., Aubert, M., Kahane, P., Chabardès, S., et al. “Overt speech decoding from cortical activity: a comparison of different linear methods.” *Frontiers in Human Neuroscience*, 2023, 17. doi:[10.3389/fnhum.2023.1124065](https://doi.org/10.3389/fnhum.2023.1124065). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/overt-speech-decoding-from-cortical-activity-a-comparison-of-different-linear-methods) [wiki: doi-10.3389-fnhum.2023.1124065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1124065/article.md) [wiki: pmc-10326283-lineardecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10326283-lineardecode/article.md)
12. <a id="ref-12"></a>Kohler, J., Ottenhoff, M. C., Goulis, S., Angrick, M., Colon, A. J., Wagner, L., et al. “Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework.” *Neurons, Behavior, Data analysis, and Theory*, 2022, 6(1). doi:[10.51628/001c.57524](https://doi.org/10.51628/001c.57524). arXiv:[2111.01457](https://arxiv.org/abs/2111.01457). Later (arXiv 2021-11); sEEG recurrent encoder-decoder. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework) [wiki: arxiv-2111.01457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01457/article.md)
13. <a id="ref-13"></a>Berezutskaya, J., Freudenburg, Z. V., Vansteensel, M. J., Aarnoutse, E. J., Ramsey, N. F., van Gerven, M. A. J. “Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models.” *Journal of Neural Engineering*, 2023, 20. doi:[10.1088/1741-2552/ace8be](https://doi.org/10.1088/1741-2552/ace8be). Later (bioRxiv 2022-08). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning) [wiki: doi-10.1088-1741-2552-ace8be](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ace8be/article.md) [wiki: pmc-10510111-berezutskaya](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10510111-berezutskaya/article.md)
14. <a id="ref-14"></a>Arthur, F. V., Csapó, T. G. “Speech synthesis from intracranial stereotactic Electroencephalography using a neural vocoder.” *Infocommunications Journal*, 2024, 16(1), 47–55. doi:[10.36244/ICJ.2024.1.6](https://doi.org/10.36244/ICJ.2024.1.6). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-intracranial-stereotactic-electroencephalography-using-a-neural-vocoder) [wiki: doi-10.36244-icj.2024.1.6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.36244-icj.2024.1.6/article.md)
15. <a id="ref-15"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Speech Synthesis from Electrocorticography during Imagined Speech Using a Transformer-Based Decoder and a Pretrained Vocoder.” *bioRxiv*, 2024. doi:[10.1101/2024.08.21.608927](https://doi.org/10.1101/2024.08.21.608927). Later. [later] [wiki: doi-10.1101-2024.08.21.608927](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.21.608927/article.md)
16. <a id="ref-16"></a>Zahner, M., Janke, M., Wand, M., Schultz, T. “Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach.” *Proc. Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-300](https://doi.org/10.21437/Interspeech.2014-300). Prior; EMG unit selection. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach) [wiki: isca-zahner14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zahner14_interspeech/article.md)
17. <a id="ref-17"></a>Janke, M., Diener, L. “EMG-to-Speech: Direct Generation of Speech From Facial Electromyographic Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12). doi:[10.1109/TASLP.2017.2738568](https://doi.org/10.1109/TASLP.2017.2738568). Prior; EMG-to-speech regression and unit selection. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals) [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
18. <a id="ref-18"></a>Wilson, G. H., Stavisky, S. D., Willett, F. R., Avansino, D. T., Kelemen, J. N., Hochberg, L. R., et al. “Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus.” *Journal of Neural Engineering*, 2020. doi:[10.1088/1741-2552/abbfef](https://doi.org/10.1088/1741-2552/abbfef). Concurrent; intracortical unit selection. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus) [wiki: doi-10.1088-1741-2552-abbfef](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abbfef/article.md)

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
- [`components/M06/intracranial-synthesis-decoder-architecture.csv`](../../components/M06/intracranial-synthesis-decoder-architecture.csv): M06 topic "intracranial-synthesis-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 180 pattern match, usual design in 79, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task](../a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task/) (2020). No shared benchmark: 88.1% on 36 smart-home objects after seven flash sequences on a phone. Imagined speech at each flash is new; a meaningless 'Ah' did not do significantly worse than the name.
- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads and t-CWT band analysis with pseudo-PAC are standard; evaluation is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Brain2Word: Decoding Brain Activity for Language Generation](../brain2word-decoding-brain-activity-for-language-generation/) (2020). First 180-word fMRI word classifier for unseen subjects (5.22% Top-1, not reproduced: the authors later report 2.62%) and first fMRI decoder to steer GPT-2; no wrong-anchor control.
- [Classification of Imagined Speech Using Siamese Neural Network](../classification-of-imagined-speech-using-siamese-neural-network/) (2020). Level with, not above, the best earlier six-word result on its dataset (31.4% vs a reported 33.6%); the earliest Siamese imagined-speech EEG decoder, with margins over near-chance in-house baselines.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading and CTC decoding; 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
