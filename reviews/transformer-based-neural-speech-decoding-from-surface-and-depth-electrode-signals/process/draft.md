# Transformer-based neural speech decoding from surface and depth electrode signals

Junbo Chen, Xupeng Chen, Ran Wang, Chenqian Le, Amirhossein Khalilian-Gourtani, Erika Jensen, Patricia Dugan, Werner Doyle, Orrin Devinsky, Daniel Friedman, Adeen Flinker, Yao Wang. Journal of Neural Engineering 22, 016017, 2025. [doi:10.1088/1741-2552/adab21](https://doi.org/10.1088/1741-2552/adab21) · preprint [doi:10.1101/2024.03.11.584533](https://doi.org/10.1101/2024.03.11.584533)

## Verdict

The paper [[1]](#ref-1) puts MNI electrode positions into the attention (M06), feeds grid, strip and depth contacts to one decoder (M05), and shares one decoder across participants without subject layers (M03). All 15 prior intracranial synthesis decoders bind the input to one participant's electrodes and none is tested on unseen participants (Appendix); still, each change is standard, because sensor-position attention [[2]](#ref-2) and leave-one-subject-out decoding with no subject-specific processing [[3]](#ref-3) came earlier in MEG and fMRI. The solid result is the within-participant gain over the group's grid decoder, PCC 0.825 against 0.804 on 43 participants (Sec. 3.2). The subject-agnostic claim outruns the evidence: pooling 15 participants gives no significant gain on seen participants (Fig. 4), the unseen-participant baseline is single-subject models picked by their own scores (Sec. 3.6), and inference still needs a synthesizer pretrained on the test participant's speech (Fig. 1). Depth-only decoding rests on 9 patients against another cohort (Sec. 3.4).

## Against the field, component by component

### M06 Processing: electrode-position encoding

**Usual approach:** Of 15 prior intracranial synthesis decoders, 15 tie the input to one participant's electrodes and 0 encode coordinates; 3 build grid or shaft geometry into the layers [[4]](#ref-4), [[5]](#ref-5) (pattern match, designs checked, Appendix).

**State of the art:** No later intracranial acoustic decoder in the population encodes positions; the best later per-participant depth decoder (2025) reaches mel correlation 0.91, 10 participants, 10-fold [[6]](#ref-6), on another task.

Across signals the design is older: Défossez et al. weight M/EEG channels "based on the location of the sensors" [[2]](#ref-2), and 25 of 98 layout-heterogeneous decoders match that design (pattern match, all years, Appendix). Verdict: standard. The gain over the [concurrent] ResNet [[7]](#ref-7) is +0.021 PCC (+2.6%) and +0.045 STOI+ (+17%) (inference), with no seeds reported (Sec. 3.2); ResNet differs in architecture as well as in position coding, so the 3D Swin baseline (0.785) is the cleaner comparison.

### M05 Sensors: surface and depth contacts in one decoder

**Usual approach:** Of the 15 priors, 8 use surface ECoG, 5 depth sEEG, 2 intracortical arrays, 0 surface and depth together (Appendix); a 2022 listening decoder pooled 449 ECoG and 238 sEEG electrodes [[8]](#ref-8).

**State of the art:** Depth-only per-participant reconstruction (2025): mel correlation 0.91 [[6]](#ref-6); the authors cite earlier sEEG means of 0.54–0.77 against their 0.798 (Sec. 4), across datasets.

Verdict: standard. Adding off-grid electrodes raises PCC from 0.825 to 0.838 in 39 participants (Sec. 3.3), but the added set mixes strips, 1 to 21 depth contacts, extra grids and unknown-location contacts, so the gain is not attributable to depth.

### M03 Training: one decoder across participants

**Usual approach:** All 15 priors are trained per participant; one transfers a later articulatory stage across participants [[9]](#ref-9), and 0 share the neural-input stage (Appendix). Here the speech encoder and synthesizer stay subject-specific (Sec. 3.5).

**State of the art:** A later sEEG phoneme decoder (2025) transferred to a held-out subject with that subject's data reaches 45% PER with four subjects against 57% within-subject [[10]](#ref-10); no later study reports unseen-participant acoustic reconstruction.

The authors' "to our knowledge, we are the first" (Sec. 4) holds only for intracranial speech: Brain2Word trained on "all subjects except one" [[3]](#ref-3), and the published table counts 370 pooled-training studies (pattern match, Appendix). Verdict: standard. Seen participants gain no significant PCC, 0.837 against 0.831 (P = 0.12, Fig. 4); unseen ones reach 0.765. The equal-subject comparison of [[10]](#ref-10) is missing.

### M12 Evaluation: held-out participants, shared vocabulary

**Usual approach:** The 15 priors split trials within participants; 0 hold out participants and 4 mention held-out words or sentences (pattern match, Appendix).

**State of the art:** No later unseen-participant acoustic result exists in the population; the nearest (2025) is phoneme-level with target-subject data [[10]](#ref-10).

Verdict: standard. The participant folds are a real addition, but all tests use the same 50 words (Sec. 3.1), so test words were trained on (inference).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt words, 5 tasks | Overt production | – | standard |
| M02 Training-only supervision | Speech-encoder parameter targets | Paired-audio targets | – | standard |
| M03 Training and adaptation | Shared decoder, no subject layer | Per-participant, of 15 (pattern match 15) | [[10]](#ref-10) [later] (2025): 45% PER with target data | standard |
| M04 Use-time action | Overt speech, offline | Overt, offline | – | standard |
| M05 Sensors | Grid, strip, depth; 9 sEEG-only | Surface ECoG, of 15 (pattern match 8) | [[6]](#ref-6) [later] (2025): mel PC 0.91 | standard |
| M06 Processing and decoding | MNI-position attention bias | Input tied to one electrode set, of 15 (pattern match 15) | – | standard |
| M07 Lexicon and LM | None | None at use time | – | standard |
| M08 Output | Synthesizer spectrogram, waveform | Vocoded spectrogram | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Own recorded audio | Recorded audio | – | standard |
| M12 Evaluation | Trial split; unseen-participant folds | Within-participant split, of 15 (pattern match 15) | – | standard |
| M13 Device and cost | Clinical implants; MNI co-registration | Offline | – | standard |

## Where the claims outrun the evidence

- Deployment: the test participant's own speech pretrains the synthesizer (Fig. 1); "without collecting subject-specific training data" (Sec. 4) holds for neural data only.
- Baseline: the unseen-participant comparator is the top-5 subject-specific models chosen by their own CC (Sec. 3.6), not an equal-data model.
- Pooling: P = 0.12, 0.06, 0.27 against subject-specific models (Fig. 4); the authors concede unseen performance "is not consistently high" (Sec. 4).
- Numbers: abstract PCC 0.817 vs 0.825 (Sec. 3.2); grid STOI+ 0.309 (Sec. 3.2) vs 0.318 for the same 43-person cohort (Sec. 3.4).

## What the field needs next

- M03: pooled against subject-specific models with matched data, and few-trial fine-tuning for new participants.
- M12: held-out words, and a synthesizer not trained on the test participant's speech.
- M05: a depth-only ablation in hybrid patients, and multi-subject sEEG training.

## Questions for the authors

- How much of each participant's speech pretrains the synthesizer, and does it overlap the test trials?
- What are the per-participant spreads and seeds?
- What are the chance values behind "significantly above chance" (Sec. 4, Fig. S3)?

## Appendix: literature search

- Decoder population (M03, M05, M06, M12). Inclusion rule: human studies that synthesize or reconstruct speech acoustics from intracranial recordings during produced speech, first public before 2023-09, drawn from the 180 unique studies (pattern match) of the intracranial-synthesis ledger pattern after removing non-neural, listening-only, primate and review papers; versions merged; designs checked in method passages: 15 unique studies. [concurrent]: the same-group decoder [[7]](#ref-7).
- M05 intracranial-synthesis-electrode-type. Inclusion rule: the decoder population classified by electrode type feeding one decoder. Pattern match over 180 unique studies (all years): surface ECoG 85, intracortical 55, depth sEEG 46. In the decoder population: surface ECoG 8, depth sEEG 5, intracortical 2, surface and depth together 0. Read in full: [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6).
- M06 heterogeneous-electrode-configuration-input (published table, reused). Inclusion rule: speech or language decoders from neural or muscle signals trained on recordings whose electrode layout differs across participants or datasets. Published table: 98 unique studies (pattern match, all signals), sensor-position spatial attention 25. In the decoder population: coordinates encoded 0, grid- or shaft-structured layers 3. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 0.5.
- M03 cross-subject-pooled-training (published table, reused). Inclusion rule: speech or language decoders trained on data pooled across participants, with or without subject layers. Published table: 370 unique studies (pattern match), per-subject models 90. In the decoder population: neural-input stage shared 0, tested on unseen participants 0. Read in full: [[3]](#ref-3), [[2]](#ref-2), [[9]](#ref-9), [[8]](#ref-8), [[10]](#ref-10). Known-item recall 1.0.
- M12 intracranial-speech-test-partition (published table, reused). Inclusion rule: intracranial speech decoding studies classified by how test data are separated from training data. Published table: 618 unique studies (pattern match). In the decoder population: held-out participant 0, held-out words or sentences mentioned 4. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals.bib](transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals.bib).

1. <a id="ref-1"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Transformer-based neural speech decoding from surface and depth electrode signals.” *Journal of Neural Engineering*, 2025, 22(1), 016017. doi:[10.1088/1741-2552/adab21](https://doi.org/10.1088/1741-2552/adab21). Target. First public as bioRxiv 10.1101/2024.03.11.584533 (2024-03), titled "Subject-agnostic transformer-based neural speech decoding from surface and depth electrode signals". [wiki: doi-10.1088-1741-2552-adab21](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adab21/article.md) [wiki: pmc-11773629-swintw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11773629-swintw/article.md) [wiki: pmc-11773629-sdtrans](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11773629-sdtrans/article.md) [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md) [wiki: pmc-10980022-satrans-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-satrans-decode/article.md) [wiki: pmc-10980022-subjagn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-subjagn/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
4. <a id="ref-4"></a>Wang, R., Chen, X., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “Distributed feedforward and feedback cortical processing supports human speech production.” *Proceedings of the National Academy of Sciences*, 2023, 120(42), e2300255120. doi:[10.1073/pnas.2300255120](https://doi.org/10.1073/pnas.2300255120). Same group. First public as bioRxiv 10.1101/2021.12.06.471521 (2021-12-07). [wiki: pmc-10589651-ffwd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10589651-ffwd/article.md)
5. <a id="ref-5"></a>Angrick, M., Ottenhoff, M., Goulis, S., Colon, A. J., Wagner, L., Krusienski, D. J., et al. “Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach.” *2021 43rd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2021, 6045-6048. doi:[10.1109/EMBC46164.2021.9629711](https://doi.org/10.1109/EMBC46164.2021.9629711). [wiki: doi-10.1109-embc46164.2021.9629711](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc46164.2021.9629711/article.md)
6. <a id="ref-6"></a>Al-Radhi, M. S., Németh, G., Gerazov, B. “MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction.” *Proc. Interspeech 2025*, 2025, 2930-2934. doi:[10.21437/Interspeech.2025-1334](https://doi.org/10.21437/Interspeech.2025-1334). arXiv:[2508.03166](https://arxiv.org/abs/2508.03166). [later] [wiki: arxiv-2508.03166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.03166/article.md) [wiki: isca-alradhi25-mistr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-alradhi25-mistr/article.md)
7. <a id="ref-7"></a>Chen, X., Wang, R., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “A neural speech decoding framework leveraging deep learning and speech synthesis.” *Nature Machine Intelligence*, 2024, 6, 467-480. doi:[10.1038/s42256-024-00824-8](https://doi.org/10.1038/s42256-024-00824-8). Same group. First public as bioRxiv 10.1101/2023.09.16.558028 v1 (2023-09-17). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis) [wiki: doi-10.1038-s42256-024-00824-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-024-00824-8/article.md) [wiki: doi-10.1101-2023.09.16.558028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.09.16.558028/article.md) [wiki: pmc-12965882-nmidecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12965882-nmidecode/article.md) [wiki: pmc-12965882-nsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12965882-nsdecode/article.md)
8. <a id="ref-8"></a>Berezutskaya, J., Ambrogioni, L., Ramsey, N. F., van Gerven, M. A. J. “Towards Naturalistic Speech Decoding from Intracranial Brain Data.” *2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2022, 3100-3104. doi:[10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301). Listening task (perceived-sound reconstruction). [wiki: doi-10.1109-embc48229.2022.9871301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc48229.2022.9871301/article.md)
9. <a id="ref-9"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
10. <a id="ref-10"></a>Singh, A., Thomas, T., Li, J., Hickok, G., Pitkow, X., Tandon, N. “Transfer learning via distributed brain recordings enables reliable speech decoding.” *Nature Communications*, 2025, 16, 8749. doi:[10.1038/s41467-025-63825-0](https://doi.org/10.1038/s41467-025-63825-0). [later] [wiki: doi-10.1038-s41467-025-63825-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-63825-0/article.md)
