# Wearable intelligent throat enables natural speech in stroke patients with dysarthria

Chenyu Tang, Shuo Gao, Cong Li, et al. Nature Communications 17, 293, 2026. [doi:10.1038/s41467-025-68228-9](https://doi.org/10.1038/s41467-025-68228-9) · [arXiv:2411.18266](https://arxiv.org/abs/2411.18266)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Five dysarthric stroke patients; 47 words, 20 sentences | Unimpaired speakers only | 54 of 60 | ▲ Ahead (First non-invasive sentence-level result in dysarthria (Appendix).) |
| M02 Teacher signal | Word and blank token labels | Word or sentence labels |  | ● Standard (Cued mouthing.) |
| M03 Train / calibrate | Healthy pretraining, patient fine-tuning | Per-speaker training |  | ● Standard (Used before for laryngectomees [@cao2022augmentation].) |
| M04 Use-time act | Silent mouthing; ends after five blank tokens | Silent articulation |  | ● Standard (No pause test.) |
| M05 Sensing | Two-channel textile strain choker | Multi-channel skin sensors |  | ● Standard (Same group's sensor [@tang2024ultrasensitive].) |
| M06 Decoding | 144 ms tokens, 15-token context, ResNet-18 | Isolated words or phrases as classes | 41 of 60 | ● Standard (Continuous decoding existed in 19 earlier decoders.) |
| M07 Runtime aids | GPT-4o-mini synthesis and expansion | No large language model at use time | 58 of 59 | ● Standard (Expansion reused from AAC text entry.) |
| M08 Output | Text and speech playback | Text |  | ● Standard (Voice match not evaluated.) |
| M09 Confirmation | Two nods select expansion | None |  | ● Standard (Use not measured.) |
| M10 Correction | None | None |  | – Not applicable (No correction loop.) |
| M11 Eval reference | Cued prompts; induced emotions | Cued prompts |  | ● Standard (IADS-2 induction.) |
| M12 Evaluation | WER, SER; no defined test set | One value per system |  | ✕ Not reported (No per-patient values or spread.) |
| M13 Hardware & limits | About 1 s to playback; cloud LLM | Offline or unreported latency |  | ● Standard (Method not given.) |

</details>

## Verdict

This is the first non-invasive, body-worn decoder of silently mouthed sentences from people with dysarthria: 4.2% WER and 2.9% SER on 20 fixed Chinese sentences built from 47 words, in five stroke patients [[1]](#ref-1). The only earlier body-worn dysarthric decoder reached a mean 62% on 41 mouthed isolated words with sEMG [[2]](#ref-2), and no later comparable result exists (Appendix); with implanted arrays, one person with ALS had already reached 11.2% WER on silently attempted sentences from 50 words [[3]](#ref-3). The cohort and task (M01) are ahead as a first demonstration; the token decoder (M06) and LLM stage (M07) are standard, since continuous decoding, LLM correction [[4]](#ref-4) and LLM expansion for AAC users [[5]](#ref-5) existed. The main overreach is the error rate: no test set is defined, the prompt was tuned on the reported condition, and no WER is given without the LLM, so how much of the 4.2% the sensor earns is unknown.

## Against the field, component by component

### M01 Data: dysarthric stroke patients, closed 47-word corpus

**Usual approach:** Unimpaired speakers only, in 54 of 60 earlier body-worn silent-speech decoders with a stated cohort (Appendix); six tested impaired speakers, four after laryngectomy [[6]](#ref-6), and one dysarthric speakers, on isolated words [[2]](#ref-2).

**State of the art:** No body-worn decoder of dysarthric silent sentences exists before or after the target (Appendix). Among impaired speakers, Meltzner et al. (2017) reach 10.3% WER on phrases from a 2,500-word vocabulary in 8 people after laryngectomy [[6]](#ref-6); with an implanted signal, Willett et al. (2023) reach 11.2% on 50 words in one person with ALS [[3]](#ref-3).

The authors' point that most systems used healthy participants (§ Introduction) holds, their own included [[7]](#ref-7), but Deng et al. go uncited. Healthy pretraining with patient fine-tuning, presented as new (§ Results), was used for laryngectomees before [[8]](#ref-8). Repetition: five patients pooled without per-patient values, and one six-month follow-up in which WER rose and returned after brief fine-tuning (Table S5), which the authors report. Verdict: ahead, as a first demonstration, within the authors' caveat of a defined vocabulary and a small cohort (§ Discussion).

### M06 Decoder: 144 ms token classification

**Usual approach:** Isolated words, phrases or commands decoded as classes, in 41 of 60 earlier body-worn silent-speech decoders (Appendix), as in the group's own throat sensors [[9]](#ref-9), [[7]](#ref-7); 19 decode running speech, from HMM phoneme recognition [[6]](#ref-6) to CTC [[10]](#ref-10).

**State of the art:** For closed-set silent Chinese phrases, Chen et al. (2023) reach 97.17% phrase accuracy and 3.11% CER on 33 phrases from 15 healthy subjects with 256-channel HD-sEMG [[10]](#ref-10). The target's 2.9% SER is not comparable: it follows tuned LLM correction, has no defined test set, and covers 20 sentences from patients.

The claim that current systems use fixed 1–3 s windows (§ Results) describes the usual design, but its own citation list includes EMG speech recognition [[11]](#ref-11), and 19 earlier decoders work on running speech (Appendix). The token scheme is frame-wise classification with a blank class, 48 outputs in the released code (config.yaml); over 90% of its errors are blank-versus-word confusions (§ Results) left for the LLM, an alignment CTC learns inside the model [[10]](#ref-10). Verdict: standard.

### M07 Language model: GPT-4o-mini synthesis and expansion

**Usual approach:** No large language model at use time in 58 of 59 earlier decoders with source text (Appendix); MONA LISA [[4]](#ref-4) uses one to rescore outputs.

**State of the art:** MONA LISA (2024) reaches 12.2% WER on open-vocabulary silent EMG [[4]](#ref-4). Sentence generation from keywords or abbreviations for AAC users predates the target [[12]](#ref-12), [[5]](#ref-5).

The 4.2% WER is reported under "optimal prompt conditions" after tuning prompt length, five examples and token-count constraints (Fig. 5b-d); whether the prompt lists the 47 words or 20 sentences is not stated, and the released code has no LLM component. The 55% satisfaction gain rests on a questionnaire without respondent counts or statistics (§ Results). Verdict: standard; expansion is reused from AAC text entry.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Five dysarthric stroke patients; 47 words, 20 sentences | Unimpaired speakers only (54) | – | ahead |
| M02 Training-only supervision | Word and blank token labels | Word or sentence labels | – | standard |
| M03 Training and adaptation | Healthy pretraining, patient fine-tuning | Per-speaker training | – | standard |
| M04 Use-time action | Silent mouthing; ends after five blank tokens | Silent articulation | – | standard |
| M05 Sensors | Two-channel textile strain choker | Multi-channel skin sensors | – | standard |
| M06 Processing and decoding | 144 ms tokens, 15-token context, ResNet-18 | Isolated words or phrases as classes (41) | – | standard |
| M07 Lexicon and LM | GPT-4o-mini synthesis and expansion | No large language model at use time (58) | 12.2% WER, open-vocabulary silent EMG [[4]](#ref-4) | standard |
| M08 Output | Text and speech playback | Text | – | standard |
| M09 Confirmation | Two nods select expansion | None | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued prompts; induced emotions | Cued prompts | – | standard |
| M12 Evaluation | WER, SER; no defined test set | One value per system | – | not reported |
| M13 Device and cost | About 1 s to playback; cloud LLM | Offline or unreported latency | – | standard |

## Where the claims outrun the evidence

- "sets a new benchmark in wearable silent speech systems" (§ Discussion): a closed 20-sentence set is not comparable with a 2,500-word vocabulary [[6]](#ref-6) or open-vocabulary silent EMG [[4]](#ref-4).
- "naturalness comparable to that of healthy individuals" (§ Introduction): not measured against healthy speakers (§ Results).
- Test protocol (§ Methods): no held-out recordings or sentences and no per-patient values for WER, SER or token accuracy; the released code's test file is undocumented (config.yaml).
- Emotion decoding (§ Methods): 5 s windows overlap by 50% with no stated split, so overlapping windows may straddle train and test of the 83.2%.
- The 96.3% viseme-pair result (§ Results) uses English words, while the corpus is 47 Chinese words (§ Methods); who recorded them is not stated.

## What the field needs next

- M07: WER without the LLM and with the vocabulary hidden from the prompt, on sentences absent from its examples.
- M01: held-out sentences from a larger vocabulary, per-patient WER, mouthed against vocalized input as in [[2]](#ref-2).

## Questions for the authors

- Which recordings form the test set behind 4.2% WER and 92.2% token accuracy?
- Does the prompt contain the 47 words, the 20 sentences or test utterances among its examples?
- How many patients answered the satisfaction questionnaire, and with which test?

## Appendix: literature search

Target first public 2024-11 (arXiv:2411.18266 v1; Nature Communications 2026). Prior: first public before 2024-05; [concurrent]: 2024-05 to 2025-05; [later]: after; month from the arXiv id, else the publisher year, with year-only 2024 and 2025 records settled by publisher month. One population serves all three topics.

Population (inclusion rule): silent-speech or impaired-speech decoders that read body-worn non-acoustic articulatory sensors (surface or intramuscular EMG, skin strain, vibration or triboelectric sensors, magnetic articulography, electropalatography), merged by real title, plus every such decoder the target cites; reviews, datasets without a decoder, kinematic or perception studies, implanted neural interfaces, contactless radar and records with an unsettled date are excluded; works without source text are decided on the citing paper's description. Candidates: keyword matches on these sensor modalities with silent, mouthed, subvocal or impaired speech in titles and component records, 129 unique studies, plus 8 from the target reference list; every one decided: 64 prior included (59 with source text), 8 [concurrent], 30 [later], the target; 34 excluded<!--calc-->. Known-item recall: 6 of 6 body-worn decoders the target cites that have a record in the collection (1.0).

Implanted interfaces are outside this population because the target's claim concerns body-worn sensing; the closest implanted prior [[3]](#ref-3) is named in the text.

- M01, topic wearable-silent-speech-impaired-speaker-cohort (new topic). Inclusion rule: the population above, classified by whether people with a speech impairment supplied test data. Counts: slot-filled 3,882 unique studies in the collection; keyword matches 129 unique studies. Prior, 60 with a stated cohort: unimpaired speakers only 54; impaired speakers 6 (laryngectomy 4 including [[6]](#ref-6) and [[8]](#ref-8), dysarthria 1 [[2]](#ref-2), speech impairment with hearing loss 1 [[13]](#ref-13)); sentence-level silent decoding by dysarthric speakers 0. Cohort keywords (laryngectomy, dysarthria, stroke patients, speech-impaired, loss of voice, aphonia, ALS patients) were searched in the main text of every prior decoder and each match read at the matching passage. One [later] laryngectomy sEMG pilot (2026) tested one patient. Read: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[13]](#ref-13), [[3]](#ref-3). Known-item recall 1.0.
- M06, topic wearable-silent-speech-continuous-decoding (new topic). Inclusion rule: the population above, classified by unit of decoding: continuous recognition or synthesis of sentences from running articulation, against isolated words, phrases or commands decoded as classes. Counts: slot-filled 7,345 unique studies in the collection; keyword matches 129 unique studies. Prior, 60 with a component record, each decided on its component record and title after a first keyword pass (32 matches on sentence, phrase, continuous, CTC or HMM): isolated units 41; continuous recognition 11 (among them [[6]](#ref-6), [[4]](#ref-4), [[10]](#ref-10)); continuous synthesis 8. All 5 prior skin strain, vibration and triboelectric decoders with source text decode isolated units, including [[9]](#ref-9) and [[7]](#ref-7). Read: [[10]](#ref-10), [[6]](#ref-6), [[9]](#ref-9), [[7]](#ref-7). Known-item recall 1.0.
- M07, topic wearable-silent-speech-llm-output-expansion (new topic). Inclusion rule: the population above, classified by use-time language model: none, a large language model that corrects or rescores, or one that expands decoded words with added context. Counts: slot-filled 119 unique studies in the collection; keyword matches 129 unique studies. Prior, 59 with source text: large-language-model keywords (LLM, GPT, ChatGPT, large language model) in 1 [[4]](#ref-4); expansion 0. Expansion wording (sentence expansion, expand the sentence, keyword-to-sentence) searched in the main text of every record in the collection that names an LLM: the target and one EEG keyword-to-sentence decoder from 2026 [later]. Outside the decoder population: keyword-to-sentence generation for AAC [[12]](#ref-12) and LLM expansion of abbreviated input for users with ALS [[5]](#ref-5), both prior. Read: [[4]](#ref-4). Known-item recall 1.0.
- Target references: 9 are body-worn speech decoders (included, 4 without source text in the collection); 4 are implanted neural interfaces or reviews (excluded); the rest are not decoders.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tang, C., Gao, S., Li, C., Yi, W., Jin, Y., Zhai, X., et al. “Wearable intelligent throat enables natural speech in stroke patients with dysarthria.” *Nature Communications*, 2026, 17, 293. doi:[10.1038/s41467-025-68228-9](https://doi.org/10.1038/s41467-025-68228-9). arXiv:[2411.18266](https://arxiv.org/abs/2411.18266). Target. First public as arXiv:2411.18266 (November 2024). [wiki: pmc-12816716-intelligent-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12816716-intelligent-throat/article.md) [wiki: doi-10.1038-s41467-025-68228-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-68228-9/article.md) [wiki: arxiv-2411.18266](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.18266/article.md)
2. <a id="ref-2"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Prior; deciding prior for the dysarthric cohort; not cited by the target. [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
3. <a id="ref-3"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior (bioRxiv January 2023); implanted; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; LLM correction of silent EMG decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Cai, S., Venugopalan, S., Seaver, K., Xiao, X. “Using Large Language Models to Accelerate Communication for Users with Severe Motor Impairments.” *arXiv preprint*, 2023. arXiv:[2312.01532](https://arxiv.org/abs/2312.01532). Prior; published as Nature Communications 2024, doi:10.1038/s41467-024-53873-3.
6. <a id="ref-6"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). Prior; best sentence-level silent result from impaired speakers; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
7. <a id="ref-7"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive textile strain sensors redefine wearable silent speech interfaces with high machine learning efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). Prior; same first author; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
8. <a id="ref-8"></a>Cao, B., Teplansky, K., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., et al. “Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees.” *Proc. Interspeech 2022*, 2022, 3653-3657. doi:[10.21437/Interspeech.2022-10868](https://doi.org/10.21437/Interspeech.2022-10868). Prior; healthy-speaker pretraining with fine-tuning on alaryngeal speakers. [wiki: isca-cao22b-ssaugment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao22b-ssaugment/article.md)
9. <a id="ref-9"></a>Ravenscroft, D., Prattis, I., Kandukuri, T., Samad, Y. A., Mallia, G., Occhipinti, L. G. “Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor.” *Sensors*, 2022, 22(1), 299. doi:[10.3390/s22010299](https://doi.org/10.3390/s22010299). Prior; same senior author. [wiki: doi-10.3390-s22010299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010299/article.md)
10. <a id="ref-10"></a>Chen, X., Zhang, X., Chen, X., Chen, X. “Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31, 2069-2078. doi:[10.1109/TNSRE.2023.3266299](https://doi.org/10.1109/TNSRE.2023.3266299). Prior; closed-set silent Chinese phrase recognition with CTC. [wiki: tnsre-3266299-hdsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tnsre-3266299-hdsemg/article.md)
11. <a id="ref-11"></a>Wand, M., Janke, M., Schultz, T. “Tackling Speaking Mode Varieties in EMG-Based Speech Recognition.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(10), 2515-2526. doi:[10.1109/TBME.2014.2319000](https://doi.org/10.1109/TBME.2014.2319000). Prior; cited by the target as ref. 18.
12. <a id="ref-12"></a>Shen, J., Yang, B., Dudley, J. J., Kristensson, P. O. “KWickChat: A Multi-Turn Dialogue System for AAC Using Context-Aware Sentence Generation by Bag-of-Keywords.” *Proc. 27th International Conference on Intelligent User Interfaces (IUI 2022)*, 2022. doi:[10.1145/3490099.3511145](https://doi.org/10.1145/3490099.3511145). Prior; keyword-to-sentence generation for AAC.
13. <a id="ref-13"></a>Al-Mowafy, A. S., Abd El-Aty, M. M., Morsy, A. A. “Myo-Speech: A System for Recognizing Word Utterances of the Speech Impaired.” *Proc. 8th World Congress on Electrical Engineering and Computer Systems and Sciences (EECSS 2022)*, 2022, ICBES 141. doi:[10.11159/icbes22.141](https://doi.org/10.11159/icbes22.141). Prior; speech-impaired cohort, vocalized words. [wiki: doi-10.11159-icbes22.141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.11159-icbes22.141/article.md)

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
- [`components/M01/wearable-silent-speech-impaired-speaker-cohort.csv`](../../components/M01/wearable-silent-speech-impaired-speaker-cohort.csv): M01 topic "wearable-silent-speech-impaired-speaker-cohort", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/wearable-silent-speech-continuous-decoding.csv`](../../components/M06/wearable-silent-speech-continuous-decoding.csv): M06 topic "wearable-silent-speech-continuous-decoding", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M07/wearable-silent-speech-llm-output-expansion.csv`](../../components/M07/wearable-silent-speech-llm-output-expansion.csv): M07 topic "wearable-silent-speech-llm-output-expansion", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/) (2026). Decoder acoustic loss and joint WER/EMA scoring are standard; best EMA r 0.291 matches the reimplemented baseline 0.289, and the trade-off rests on one seed.
- [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../nasovoce/) (2026). No shared measure with earlier whisper wearables: about 14% whispered word error at 0 dB SNR, but noise was added to the microphone only, so robustness in real noise is unmeasured.
- [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/) (2026). First open-vocabulary silent speech result from acoustic-sensing glasses (26.3% WER, one speaker); the same test set now reaches 14.9% with a language model and ensembling.
- [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/) (2025). Sensing, shared model and joint word-plus-identity output are each standard; whisper adds nothing over the 91.4% ultrasonic-only baseline, and impostors are training participants (evaluation behind).
- [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/) (2025). CTC decoder, concatenated training sentences and six IMUs are standard: CTC silent-phrase decoding predates it; 97.17% is a word ratio on 4 people, split unstated.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor and decoder: one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
