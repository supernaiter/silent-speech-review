# Transformer-based neural speech decoding from surface and depth electrode signals

Junbo Chen, Xupeng Chen, Ran Wang, Chenqian Le, Amirhossein Khalilian-Gourtani, Erika Jensen, Patricia Dugan, Werner Doyle, Orrin Devinsky, Daniel Friedman, Adeen Flinker, Yao Wang. Journal of Neural Engineering 22, 016017, 2025. [doi:10.1088/1741-2552/adab21](https://doi.org/10.1088/1741-2552/adab21) · preprint [doi:10.1101/2024.03.11.584533](https://doi.org/10.1101/2024.03.11.584533)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt words, 5 tasks | Overt production |  | ● Standard (Same-group paradigm.) |
| M02 Teacher signal | Speech-encoder parameter targets | Paired-audio targets |  | ● Standard (Same-group pipeline.) |
| M03 Train / calibrate | Shared decoder, no subject layer | Per-participant, of 17 | 17 of 17 | ● Standard (Shared neural stage 0 of 17; Brain2Word 2020 fMRI precedent.) |
| M04 Use-time act | Overt speech, offline | Overt, offline |  | ● Standard (Unchanged.) |
| M05 Sensing | Grid, strip, depth; 9 sEEG-only | Surface ECoG, of 17 | 10 of 17 | ● Standard (Depth-only 5 of 17; mixed 0.) |
| M06 Decoding | MNI-position attention bias | Input tied to one electrode set, of 17 | 17 of 17 | ● Standard (Coordinates 0 of 17; sensor-position attention 2022 in MEG.) |
| M07 Runtime aids | None | None at use time |  | ● Standard (Unchanged.) |
| M08 Output | Synthesizer spectrogram, waveform | Vocoded spectrogram |  | ● Standard (Same-group synthesizer.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Own recorded audio | Recorded audio |  | ● Standard (Unchanged.) |
| M12 Evaluation | Trial split; unseen-participant folds | Within-participant evaluation, of 17 | 17 of 17 | ● Standard (Held-out participant 0 of 17; fMRI leave-one-subject-out 2020.) |
| M13 Hardware & limits | Clinical implants; MNI co-registration | Clinical intracranial monitoring implants |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) puts MNI electrode positions into the attention (M06), feeds grid, strip and depth contacts to one decoder (M05), and shares one decoder across participants without subject layers (M03). All 17 prior intracranial synthesis decoders bind the input to one participant's electrodes and none is tested on unseen participants (Appendix). M06 and M03 are standard, because sensor-position attention [[2]](#ref-2) and leave-one-subject-out decoding with one shared model [[3]](#ref-3) came earlier in MEG and fMRI; M05 is standard because its gain is not shown to come from depth contacts. The solid result is the within-participant gain, PCC 0.825 against 0.804 on 43 participants (Sec. 3.2). The subject-agnostic claim outruns the evidence: the unseen-participant baseline is single-subject models picked by their own scores (Sec. 3.6), and inference still needs a synthesizer pretrained on the test participant's speech (Fig. 1).

## Against the field, component by component

### M06 Processing: electrode-position encoding

**Usual approach:** Of 17 prior intracranial synthesis decoders, 17 tie the input to one participant's electrodes and 0 encode coordinates; 3 build grid or shaft geometry into the layers [[4]](#ref-4), [[5]](#ref-5) (pattern match, Appendix).

**State of the art:** 0 of 106 intracranial synthesis studies from 2024 on or undated match a position-coding pattern (pattern match, Appendix); no like-for-like later result.

Across signals the design is older: Défossez et al. weight M/EEG channels "based on the location of the sensors" [[2]](#ref-2). Verdict: standard. The gain over the [concurrent] ResNet [[6]](#ref-6) is +0.021 PCC (+2.6%) and +0.045 STOI+ (+17%) (inference); no seeds are reported (Sec. 2.3), and the 3D Swin baseline (0.785) is the cleaner architectural comparison.

### M05 Sensors: surface and depth contacts in one decoder

**Usual approach:** Of the 17 priors, 10 use surface ECoG, 5 depth sEEG, 2 intracortical arrays, and 0 combine surface and depth in one production decoder (Appendix). A 2022 listening decoder, outside this population, concatenated 449 ECoG and 238 sEEG electrodes [[7]](#ref-7).

**State of the art:** The authors cite earlier sEEG-only means of 0.54–0.77 against their 0.798, on other datasets (Sec. 4); the later 0.91 of [[8]](#ref-8) (2025) uses a Harvest pitch estimate as a feature, so it is not like-for-like.

Verdict: standard, because the difference is not supported well enough to call. Off-grid electrodes raise PCC from 0.825 to 0.838 in 39 participants (Sec. 3.3), but they mix strips, 1 to 21 depth contacts, extra grids and unknown-location contacts. The authors note that the sEEG-only cohort is a different patient cohort (Sec. 3.4) and that multi-subject training used grid data only (Sec. 4); a within-patient depth ablation is missing.

### M03 Training: one decoder across participants

**Usual approach:** All 17 priors are trained per participant; one transfers a later articulatory stage across participants [[9]](#ref-9), and 0 share the neural-input stage (Appendix). The speech encoder and synthesizer stay subject-specific (Sec. 3.5).

**State of the art:** A later sEEG phoneme decoder (2025) transferred to a held-out subject with that subject's data reaches 45% PER with four subjects against 57% within-subject [[10]](#ref-10).

Crediting earlier multi-participant decoders with subject layers, [[2]](#ref-2) among them, the authors claim "To our knowledge, we are the first to design a framework that goes beyond subject-specific training without using subject-specific layers" (Sec. 4); it holds within intracranial speech (Appendix), not across signals: Brain2Word trained on "all subjects except one" [[3]](#ref-3). Verdict: standard. The authors claim parity, "comparable results", 0.837 vs 0.831 (Abstract; P = 0.12, Fig. 4); with 15 participants and no equivalence test, parity is not shown, nor does it bear on unseen users.

### M12 Evaluation: held-out participants, shared vocabulary

**Usual approach:** Of the 17 priors, 14 split trials offline within participants and 3 evaluate online; 0 hold out participants (Appendix).

**State of the art:** Of 106 intracranial synthesis studies from 2024 on or undated, none tests unseen participants without their neural data (pattern match, Appendix).

Verdict: standard. Leave-one-subject-out testing with one shared model came earlier in fMRI [[3]](#ref-3), the boundary used for M03 and M06. The folds still add to intracranial work, but the test participant's speech pretrains the synthesizer (Fig. 1) and tests share 50 trained words (Sec. 3.1, inference).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt words, 5 tasks | Overt production | – | standard |
| M02 Training-only supervision | Speech-encoder parameter targets | Paired-audio targets | – | standard |
| M03 Training and adaptation | Shared decoder, no subject layer | Per-participant, of 17 (pattern match 17) | [[10]](#ref-10) [later] (2025): 45% PER with target data | standard |
| M04 Use-time action | Overt speech, offline | Overt, offline | – | standard |
| M05 Sensors | Grid, strip, depth; 9 sEEG-only | Surface ECoG, of 17 (pattern match 10) | – | standard |
| M06 Processing and decoding | MNI-position attention bias | Input tied to one electrode set, of 17 (pattern match 17) | – | standard |
| M07 Lexicon and LM | None | None at use time | – | standard |
| M08 Output | Synthesizer spectrogram, waveform | Vocoded spectrogram | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Own recorded audio | Recorded audio | – | standard |
| M12 Evaluation | Trial split; unseen-participant folds | Within-participant evaluation, of 17 (pattern match 17) | – | standard |
| M13 Device and cost | Clinical implants; MNI co-registration | Clinical intracranial monitoring implants | – | standard |

## Where the claims outrun the evidence

- Baseline: the unseen-participant comparator is the top-5 subject-specific models chosen by their own CC (Sec. 3.6), not an equal-data model.
- Protocol: the Abstract says leave-one-out; Sec. 3.6 runs 5-fold within sex.
- Numbers: Abstract PCC 0.817 vs 0.825 (Sec. 3.2); the 39-participant grid baseline (Sec. 3.3) repeats the 43-participant PCC 0.825 and MCD 2.341 with STOI+ 0.318 instead of 0.309, and Sec. 3.4 reuses 0.318 for the 43-person cohort.

## What the field needs next

- M03: pooled against subject-specific models with matched data, as in [[10]](#ref-10), plus few-trial fine-tuning.
- M12: held-out words, and a synthesizer not trained on the test speaker.
- M05: a depth-only ablation in hybrid patients; multi-subject sEEG training.

## Questions for the authors

- How much of each participant's speech pretrains the synthesizer, and does it overlap test trials?
- Which cohort does the Sec. 3.3 grid baseline cover?
- What are the chance values behind "significantly above chance" (Sec. 4, Fig. S3)?

## Appendix: literature search

- Decoder population (M03, M05, M06, M12). Inclusion rule: human studies that synthesize or reconstruct speech acoustics from intracranial recordings during produced speech, first public before 2023-09-14, from the 180 unique studies (pattern match) of the intracranial-synthesis ledger pattern minus non-neural, listening-only, primate and review papers, plus [[11]](#ref-11) and [[12]](#ref-12) (preprint 2023-07); versions merged: 17 unique studies. Named by citation, not classified: [[13]](#ref-13). [concurrent]: [[6]](#ref-6). Later or undated: 106 unique studies; position-coding pattern 0; held-out-participant pattern 12, none an intracranial acoustic decoder tested zero-shot.
- M05 intracranial-synthesis-electrode-type. Inclusion rule: the decoder population classified by electrode type feeding one decoder. Design counts: surface ECoG 10, depth sEEG 5, intracortical 2, surface and depth together 0. Read in full: [[5]](#ref-5), [[7]](#ref-7), [[12]](#ref-12), [[11]](#ref-11), [[8]](#ref-8).
- M06 heterogeneous-electrode-configuration-input (published topic table). Inclusion rule: speech or language decoders trained on recordings whose electrode layout differs across participants or datasets. Table: 98 unique studies (pattern match; 27 dated 2022 or earlier, 5 in 2023, 55 from 2024, 11 undated). Decoder population: coordinates 0, grid- or shaft-structured layers 3. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 0.5.
- M03 cross-subject-pooled-training (published topic table). Inclusion rule: speech or language decoders trained on data pooled across participants. Table: 370 unique studies match its mention pattern (pattern match, all years, upper bound); its usual design is per-subject models, 90 of 379. Decoder population: neural-input stage shared 0, unseen participants 0. Read in full: [[3]](#ref-3), [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10). Known-item recall 1.0.
- M12 intracranial-speech-test-partition (published topic table). Inclusion rule: intracranial speech decoding studies classified by how test data are separated from training data. Table: 618 unique studies (pattern match). Decoder population: held-out participant 0, held-out words or sentences mentioned 4. Read in full: [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Transformer-based neural speech decoding from surface and depth electrode signals.” *Journal of Neural Engineering*, 2025, 22(1), 016017. doi:[10.1088/1741-2552/adab21](https://doi.org/10.1088/1741-2552/adab21). Target. First public as bioRxiv 10.1101/2024.03.11.584533 (2024-03), titled "Subject-agnostic transformer-based neural speech decoding from surface and depth electrode signals". [wiki: doi-10.1088-1741-2552-adab21](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adab21/article.md) [wiki: pmc-11773629-swintw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11773629-swintw/article.md) [wiki: pmc-11773629-sdtrans](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11773629-sdtrans/article.md) [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md) [wiki: pmc-10980022-satrans-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-satrans-decode/article.md) [wiki: pmc-10980022-subjagn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-subjagn/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
4. <a id="ref-4"></a>Wang, R., Chen, X., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “Distributed feedforward and feedback cortical processing supports human speech production.” *Proceedings of the National Academy of Sciences*, 2023, 120(42), e2300255120. doi:[10.1073/pnas.2300255120](https://doi.org/10.1073/pnas.2300255120). Same group. First public as bioRxiv 10.1101/2021.12.06.471521 (2021-12-07). [wiki: pmc-10589651-ffwd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10589651-ffwd/article.md)
5. <a id="ref-5"></a>Angrick, M., Ottenhoff, M., Goulis, S., Colon, A. J., Wagner, L., Krusienski, D. J., et al. “Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach.” *2021 43rd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2021, 6045-6048. doi:[10.1109/EMBC46164.2021.9629711](https://doi.org/10.1109/EMBC46164.2021.9629711). [wiki: doi-10.1109-embc46164.2021.9629711](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc46164.2021.9629711/article.md)
6. <a id="ref-6"></a>Chen, X., Wang, R., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “A neural speech decoding framework leveraging deep learning and speech synthesis.” *Nature Machine Intelligence*, 2024, 6, 467-480. doi:[10.1038/s42256-024-00824-8](https://doi.org/10.1038/s42256-024-00824-8). Same group. First public as bioRxiv 10.1101/2023.09.16.558028 v1 (2023-09-17). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis) [wiki: doi-10.1038-s42256-024-00824-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-024-00824-8/article.md) [wiki: doi-10.1101-2023.09.16.558028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.09.16.558028/article.md) [wiki: pmc-12965882-nmidecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12965882-nmidecode/article.md) [wiki: pmc-12965882-nsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12965882-nsdecode/article.md)
7. <a id="ref-7"></a>Berezutskaya, J., Ambrogioni, L., Ramsey, N. F., van Gerven, M. A. J. “Towards Naturalistic Speech Decoding from Intracranial Brain Data.” *2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2022, 3100-3104. doi:[10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301). Listening task (perceived-sound reconstruction). [wiki: doi-10.1109-embc48229.2022.9871301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc48229.2022.9871301/article.md)
8. <a id="ref-8"></a>Al-Radhi, M. S., Németh, G., Gerazov, B. “MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction.” *Proc. Interspeech 2025*, 2025, 2930-2934. doi:[10.21437/Interspeech.2025-1334](https://doi.org/10.21437/Interspeech.2025-1334). arXiv:[2508.03166](https://arxiv.org/abs/2508.03166). [later] [wiki: arxiv-2508.03166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.03166/article.md) [wiki: isca-alradhi25-mistr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-alradhi25-mistr/article.md) [wiki: isca-alradhi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-alradhi25_interspeech/article.md)
9. <a id="ref-9"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
10. <a id="ref-10"></a>Singh, A., Thomas, T., Li, J., Hickok, G., Pitkow, X., Tandon, N. “Transfer learning via distributed brain recordings enables reliable speech decoding.” *Nature Communications*, 2025, 16, 8749. doi:[10.1038/s41467-025-63825-0](https://doi.org/10.1038/s41467-025-63825-0). [later] [wiki: doi-10.1038-s41467-025-63825-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-63825-0/article.md) [wiki: pmc-12488916-distdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-distdec/article.md) [wiki: pmc-12488916-distdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-distdecode/article.md) [wiki: pmc-12488916-disttl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-disttl/article.md) [wiki: pmc-12488916-tlseeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-tlseeg/article.md) [wiki: pmc-12488916-transfersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-transfersp/article.md)
11. <a id="ref-11"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md)
12. <a id="ref-12"></a>Angrick, M., Luo, S., Rabbani, Q., Candrea, D. N., Shah, S., Milsap, G. W., et al. “Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS.” *Scientific Reports*, 2024, 14, 9617. doi:[10.1038/s41598-024-60277-2](https://doi.org/10.1038/s41598-024-60277-2). First public as a medRxiv preprint (2023-07-01). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with) [wiki: pmc-11053081-als-ecog-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-als-ecog-synth/article.md) [wiki: pmc-11053081-onlinesyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-onlinesyn/article.md)
13. <a id="ref-13"></a>Shigemi, K., Komeiji, S., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Synthesizing speech from ECoG with a combination of transformer-based encoder and neural vocoder.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10097004](https://doi.org/10.1109/ICASSP49357.2023.10097004). Named by citation in the target.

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
- [`components/M03/cross-subject-pooled-training.csv`](../../components/M03/cross-subject-pooled-training.csv): M03 topic "cross-subject-pooled-training", every candidate paper with its decision (1526 slot-filled, 370 pattern match, usual design in 90, 4 read in full)
- [`components/M05/intracranial-synthesis-electrode-type.csv`](../../components/M05/intracranial-synthesis-electrode-type.csv): M05 topic "intracranial-synthesis-electrode-type", every candidate paper with its decision (7329 slot-filled, 180 pattern match, usual design in 10, 6 read in full)
- [`components/M06/heterogeneous-electrode-configuration-input.csv`](../../components/M06/heterogeneous-electrode-configuration-input.csv): M06 topic "heterogeneous-electrode-configuration-input", every candidate paper with its decision (7345 slot-filled, 98 pattern match, usual design in 25, 2 read in full)
- [`components/M12/intracranial-speech-test-partition.csv`](../../components/M12/intracranial-speech-test-partition.csv): M12 topic "intracranial-speech-test-partition", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 132, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG (M06) is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action (M04) was ahead for MEG/EEG in 2025; keystroke-locked decoding (M06) and an n-gram LM (M07) are standard, and decoding needs known keystroke times.
- [Distinct Theta Synchrony across Speech Modes: Perceived, Spoken, Whispered, and Imagined](../distinct-theta-synchrony-across-speech-modes-perceived-spoken-whispered-and-imagined/) (2025). Exploratory comparison of EEG theta-band functional connectivity across perceived, spoken, whispered and imagined speech in ten healthy subjects; no recognition performance is measured.
- [EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG](../eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg/) (2025). Drops DTW from an EEG-to-Mel generator (M06, standard) but tests only the ten trained classes (M12, behind); one frozen ASR both trains and scores it, and EEG output beats recorded-speech WER.
- [Inner speech in motor cortex and implications for speech neuroprostheses](../inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses/) (2025). Online inner-speech sentence decoding (M04) and silence-labelled inner-speech training (M03, offline) are ahead; the keyword gate (M09) is standard; uneven evaluation and no speed or effort data.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
