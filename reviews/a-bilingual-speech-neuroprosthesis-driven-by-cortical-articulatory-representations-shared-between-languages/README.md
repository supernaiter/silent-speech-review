# A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages

Alexander B. Silva, Jessie R. Liu, Sean L. Metzger, Ilina Bhaya-Grossman, Maximilian E. Dougherty, Margaret P. Seaton, Kaylo T. Littlejohn, Adelyn Tu-Chan, Karunesh Ganguly, David A. Moses, Edward F. Chang. Nature Biomedical Engineering 8, 977-991 (2024). [doi:10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted words | Cued production |  | ● Standard (Unchanged (Moses 2021 lineage).) |
| M02 Teacher signal | Cued labels | Cued labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Joint vocabulary; cross-language pretraining | Pretrain, then fine-tune, of 24 prior | 12 of 24 | ● Standard (Usual design; equal-data pretraining in both languages.) |
| M04 Use-time act | One word per cued window | Word-by-word |  | ● Standard (Unchanged.) |
| M05 Sensing | 128-channel ECoG | Implanted electrodes |  | ● Standard (Unchanged; same implant as Moses 2021.) |
| M06 Decoding | Detector + GRU ensemble | Recurrent classifier |  | ● Standard (Unchanged.) |
| M07 Runtime aids | Parallel beams; LM score sets language | Language given, of 24 prior | 16 of 24 | ● Standard (Score competition 0 of 24 prior here (PPRLM in acoustic LID); one participant, 21 blocks, in-corpus phrases.) |
| M08 Output | Words | Words |  | ● Standard (178 words from 104 classes.) |
| M09 Confirmation | Detector-gated | Detector-gated |  | ● Standard (Unchanged.) |
| M10 Correction | None | None |  | ● Standard (Unchanged.) |
| M11 Eval reference | Prompted corpus phrases | Prompted phrases |  | ● Standard (Test phrases taken from the language-model corpus.) |
| M12 Evaluation | WER, language accuracy | WER |  | ● Standard (Test phrases in the language-model corpus.) |
| M13 Hardware & limits | One participant | Single participant |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper changes how the output language is chosen (M07: parallel English and Spanish beams; the higher language-model score wins) and how training crosses languages (M03: one classifier for both vocabularies; pretraining in the other language) [[1]](#ref-1). Both are standard. Score competition is absent from the 24 prior decoders here but standard in acoustic language recognition (Appendix), and its only repetition is 21 online blocks of one participant on phrases from the scoring model's corpus; cross-language pretraining is the most common training design (12 of 24, Appendix). With language modelling the 104-class decoder reaches 25.0% median word error rate, level with the same participant's 25.6% on 50 English words, and without it 70.6% against 60.5% [[2]](#ref-2). The shared-representation claim rests on one chance-level phrase classifier, a sub-threshold cross-language drop in syllables, and a hand-picked transfer set (Fig. 3g, 3j, 4e).

## Against the field, component by component

### M07 Output language: competition on language-model score

**Usual approach:** Of 24 prior decoders with two or more languages (curated, Appendix), 16 are told the language, 5 use one joint model over shared units, 4 identify the language from the signal and 1 fixes it by a translation task. A multilingual recognizer feeds a language classifier into its decoder [[3]](#ref-3).

**State of the art:** In 2020, visual language identification reached 84% average class accuracy over 14 languages (chance 7%) from 30 s of lip video, offline, without a language model [[4]](#ref-4). The target's 87.5% is online, two-class (median chance 57.1%), one participant and context-dependent, so not like-for-like.

Neural word probabilities alone pick the language in a median 75% of phrases and the language model adds 12.5 points (inference) (Fig. 1c source data); the authors stress "the importance of language modelling in choosing the correct language" (Results). The classifier was not trained to separate languages: off-language outputs were masked out of its loss (§ Methods, Classification). The authors report chance at the first word and 100% by word 5 (Fig. 1e). MEG decodes which language bilinguals use from about 100 ms [[5]](#ref-5), as the authors expect signals to "exist in higher-order cortical regions" (§ Discussion). Verdict: standard.

### M03 Training across languages: joint vocabulary and cross-language pretraining

**Usual approach:** Of the 24 prior decoders, 12 pretrain in one language and fine-tune in another, 11 train jointly, 3 train per language and 1 tests zero-shot (curated, Appendix). The same group's earlier transfer crossed participants, not languages [[6]](#ref-6), [[7]](#ref-7), as the authors note (§ Results).

**State of the art:** In 2023, visual-only Spanish recognition (62 h fine-tuning) reached 32.8% character error rate after 1,333 h of multilingual pretraining, and 35.9% after 1,333 h of English against 47.2% after 204 h of Spanish; at matched hours same-language pretraining won (47.2 against 49.6) [[8]](#ref-8). [Later] EEG/EMG models pretrained on many Japanese speakers lowered phoneme error rate for one English EMG speaker, a transfer their authors call "limited in the cross-language setting" [[9]](#ref-9).

With equal pretraining (4.33 h of 25 words per language), about 0.2 h of new Spanish words gave 45.6% (Spanish), 44.5% (English) and 7.2% (none) (Fig. 4b source data). This equal-data tie, not the hour-confounded video gains, is the comparable evidence. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted words | Cued production | – | standard |
| M02 Training-only supervision | Cued labels | Cued labels | – | standard |
| M03 Training and adaptation | Joint vocabulary; cross-language pretraining | Pretrain, then fine-tune, of 24 prior (confirmed 12) | [[8]](#ref-8) (2023): Spanish VSR CER 32.8 | standard |
| M04 Use-time action | One word per cued window | Word-by-word | – | standard |
| M05 Sensors | 128-channel ECoG | Implanted electrodes | – | standard |
| M06 Processing and decoding | Detector + GRU ensemble | Recurrent classifier | – | standard |
| M07 Lexicon and LM | Parallel beams; LM score sets language | Language given, of 24 prior (confirmed 16) | [[4]](#ref-4) (2020): 84%, 14 languages (chance 7%) | standard |
| M08 Output | Words | Words | – | standard |
| M09 Confirmation | Detector-gated | Detector-gated | – | standard |
| M10 Correction | None | None | – | standard |
| M11 Reference construction | Prompted corpus phrases | Prompted phrases | – | standard |
| M12 Evaluation | WER, language accuracy | WER | – | standard |
| M13 Device and cost | One participant | Single participant | – | standard |

## Where the claims outrun the evidence

- As in the group's earlier work (§ Methods, Phrase-decoding task), the 28 test phrases per language came from phrases that "appeared at least 2 times in the generated corpus", the corpus of the 5-gram models (700 Spanish, 806 English sentences; Supplementary Methods 2). Both headline numbers are in-corpus.
- "Despite the participant learning English later in life, neural activity patterns, particularly those important for decoding, are shared, with no language-specific electrodes." (Introduction). One phrase classifier at chance (53.3%, Fig. 3g) does not show that. The syllable test, read as "compelling evidence that a shared syllable representation can allow data collected in one language to be repurposed for a second language" (Results), drops about 5-6 points across languages in both directions (inference, Fig. 3j source data), with P = 0.03 one way against a 0.01 cut-off (§ Statistics).
- The authors show the "acoustically similar" set is closer on average (P = 0.004, Fig. 4e), but it was hand-picked, holds near-homophones (tu-to at mel-cepstral distance 0, not-no, you-yo), and one "similar" pair (estar-store, 8.65) is farther than its "different" pair (estar-go, 7.78). Only that set transfers with zero target data: 53.4% against 1.2%, 11.2% and 10.5% (Fig. 4f source data).
- Shared articulation is not needed for the gain: after 0.08 h, acoustically different pretraining gives 36.4% against 11.2% without pretraining (Fig. 4f source data), and English and Spanish pretraining tie (Fig. 4b).

## What the field needs next

- M07: language selection on phrases outside the language-model corpus, including one-word and code-switched replies, with code-switching language models as the authors propose (§ Discussion).
- M03: transfer words picked by a fixed acoustic-distance rule, plus a non-speech pretraining control.
- M05 and M13: more bilinguals, a tonal language and regions beyond sensorimotor cortex, as the authors recommend (§ Discussion).

## Questions for the authors

- Results and the Fig. 3 legend assign P = 0.08 and P = 0.03 to opposite models; which is right?
- Were the Fig. 4e pairs fixed before any transfer result was seen?

## Appendix: literature search

Setting for both topics: decoders of speech content, and classifiers of the language spoken, from non-acoustic or audio-visual input whose own experiments cover two or more languages or transfer a decoder across languages, in speech production (attempted, mimed, silent, overt or read-aloud speech, lip video). Listened-speech decoders are excluded because the target's claim concerns articulatory representations in attempted speech; counted with them, the neural cross-language priors for M03 add Correia 2015 (in the ledger) and Correia 2014 (target ref. 68), with no verdict change. Acoustic-only systems are outside the ledger, and acoustic language recognition already runs one language-dependent decoder per language and compares language-model scores (PPRLM) [[10]](#ref-10); the M07 count of 0 is therefore a count within non-acoustic decoding only. Inside the setting, pattern hits for score competition are limited to the 3 target versions. Full-text pattern (bilingual, multilingual, cross-lingual, cross-language, across or between languages, language-independent, two languages, code-switching; reference list removed): 1,001 unique studies pattern match in all years. Reference date 2024-05-20 (first public, online); prior means first public before 2023-11-20, [concurrent] up to 2024-11-20. Every study was screened on content: 36 included (24 prior, 12 [concurrent] not classified by design); 830 excluded (626 mentions, 133 perception or neuroscience studies without a decoder, 40 acoustic-only, 10 decoding one language, 7 corpora or tools, 7 reviews, 3 target versions, 2 perception decoders of listened speech, 1 duplicate, 1 with unresolved date); 135 [later] not screened. Same group: 9 earlier decoders in the ledger, all English-only; their transfer designs cross participants [[6]](#ref-6), [[7]](#ref-7). Target reference list: 22 of 83 references are in the ledger, none a multilingual decoder; outside it, target ref. 68 (Correia et al. 2014, fMRI decoding of listened words across Dutch and English; perception) and target ref. 58 (Peterson et al. 2021, transfer across participants and recording modalities). Outside the ledger, a review describes EEG decoding of imagined yes/no in English and Hindi (Balaji et al. 2017) [[11]](#ref-11). Recall-sample check: 30 studies; none is a missed prior multilingual decoder; one [later] cross-language EEG-fNIRS classifier was dropped by the mention rule. Known-item recall 1.0 (6 seeds) for each topic.

- M07, multilingual-output-language-selection. Inclusion rule: the setting above; design compared is how the output language is set at use time. Ledger: 119 unique studies slot-filled for M07; 1,001 unique studies pattern match. Prior (24, curated by design; a study counts under each design it uses): language given 16, joint model over shared units 5, explicit language identification 4, fixed by a translation task 1, language-model score competition 0. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 1.0.
- M03, cross-language-decoder-training. Inclusion rule: the setting above; design compared is how training uses the other language. Ledger: 1,526 unique studies slot-filled for M03; 1,001 unique studies pattern match. Prior (24, curated by design): pretrain then transfer 12, joint multilingual training 11, per-language training only 3, zero-shot test in an unseen language 1; the one neural prior classifies language from MEG without transfer. Read in full: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Silva, A. B., Liu, J. R., Metzger, S. L., Bhaya-Grossman, I., Dougherty, M. E., Seaton, M. P., et al. “A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages.” *Nature Biomedical Engineering*, 2024, 8(8), 977-991. doi:[10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5). Target. Read as the author manuscript (NIHMS2031420, PMC11554235) of the published article, online 2024-05-20. [wiki: pmc-11554235-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11554235-bilingual/article.md) [wiki: pmc-pmc11554235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11554235/article.md) [wiki: doi-10.1038-s41551-024-01207-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41551-024-01207-5/article.md)
2. <a id="ref-2"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for decoding speech in a paralyzed person with anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior, same group and same participant; English-only word decoder with a crowdsourced language model (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
3. <a id="ref-3"></a>Hong, J., Park, S. J., Ro, Y. M. “Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model.” *Findings of the Association for Computational Linguistics: EMNLP 2023*, 2023, 4886-4890. doi:[10.18653/v1/2023.findings-emnlp.324](https://doi.org/10.18653/v1/2023.findings-emnlp.324). arXiv:[2310.14946](https://arxiv.org/abs/2310.14946). Prior; language classifier ahead of a multilingual AVSR decoder (M07). Read as arXiv v1. [wiki: arxiv-2310.14946](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.14946/article.md)
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Zisserman, A. “Now you're speaking my language: Visual language identification.” *Proc. Interspeech 2020*, 2020, 2402-2406. doi:[10.21437/Interspeech.2020-2921](https://doi.org/10.21437/Interspeech.2020-2921). Prior; visual language identification from lip video; reference point for M07. [wiki: isca-afouras20-vislang](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras20-vislang/article.md)
5. <a id="ref-5"></a>Molinaro, N., Nara, S., Carreiras, M. “Early language dissociation in the bilingual mind: Sensor-level MEG evidence.” *bioRxiv*, 2023. doi:[10.1101/2023.03.22.533825](https://doi.org/10.1101/2023.03.22.533825). Prior; MEG decoding of the language used in picture naming and reading aloud, blocked design (M07). Read as the 2023-03-24 preprint version (v1 title; later versions retitled). [wiki: doi-10.1101-2023.03.22.533825-bilingmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.03.22.533825-bilingmeg/article.md)
6. <a id="ref-6"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior, same group; transfer across participants, English (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
7. <a id="ref-7"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Prior, same group; decoder initialized from an earlier participant, English (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
8. <a id="ref-8"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; reference point for M03 (Table 1). Read as arXiv v1. [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
9. <a id="ref-9"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Proc. Interspeech 2025*, 2025, 5603-5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). Cross-language calibration of EEG/EMG models (M03). Read as arXiv v1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md)
10. <a id="ref-10"></a>Gauvain, J., Messaoudi, A., Schwenk, H. “Language recognition using phone lattices.” *Proc. Interspeech 2004 (ICSLP)*, 2004, 25-28. doi:[10.21437/Interspeech.2004-28](https://doi.org/10.21437/Interspeech.2004-28). Acoustic language recognition; describes parallel language-dependent phone decoders with n-gram scoring (PPRLM) (M07 boundary). [wiki: isca-gauvain04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gauvain04_interspeech/article.md)
11. <a id="ref-11"></a>Panachakel, J. T., Ramakrishnan, A. G. “Decoding covert speech from EEG - a comprehensive review.” *Frontiers in Neuroscience*, 2021, 15, 642251. doi:[10.3389/fnins.2021.642251](https://doi.org/10.3389/fnins.2021.642251). Review; cited for its description of Balaji et al. 2017 (English-Hindi imagined yes/no), which is outside the ledger. [wiki: pmc-8116487-coverteeg-review](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-coverteeg-review/article.md) [wiki: doi-10.3389-fnins.2021.642251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2021.642251/article.md)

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
- [`components/M07/multilingual-output-language-selection.csv`](../../components/M07/multilingual-output-language-selection.csv): M07 topic "multilingual-output-language-selection", every candidate paper with its decision (119 slot-filled, 0 pattern match, usual design in 16, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding (M06) and autoencoder guidance (M02) are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Reaches 2.5% online large-vocabulary WER and 248 h of home use in one participant; rapid calibration is a cross-study claim and the 97.5% conversation accuracy matches the Copy Task figure.
- [Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features](../decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach/) (2024). 3D-CNN plus LSTM on topographic maps (M06) is standard; five-class 44.7% trails earlier Track 3 work (48.10%, 82.6%); one 80/20 split, no validation or chance (M12, behind).
- [Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech](../feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech/) (2024). Overt-to-covert ECoG transfer (M03) and an 8-sentence closed set (M04) are standard; overt-trained TER 46.3% is 3.6 points under its shuffled control, and shared on-screen text is uncontrolled.
- [Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS](../online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with/) (2024). Closed-loop word synthesis (M06) from a chronic ECoG implant in ALS (M13) holds on six keywords at 80% listener accuracy; standard designs, one participant, stability untested.
- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG (M06) is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
