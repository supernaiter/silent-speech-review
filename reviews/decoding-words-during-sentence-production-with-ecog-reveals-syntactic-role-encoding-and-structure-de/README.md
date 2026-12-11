# Decoding words during sentence production with ECoG reveals syntactic role encoding and structure-dependent temporal dynamics

Adam M. Morgan, Orrin Devinsky, Werner K. Doyle, Patricia Dugan, Daniel Friedman, Adeen Flinker. Communications Psychology 3:87, 2025; first public as a bioRxiv preprint, October 2024. [doi:10.1038/s44271-025-00270-1](https://doi.org/10.1038/s44271-025-00270-1) · [doi:10.1101/2024.10.30.621177](https://doi.org/10.1101/2024.10.30.621177)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Picture naming of 6 words only; applied to lists and sentences | Training and test in the same task | 16 of 18 | ● Standard (Done before by Moses 2021 and Metzger 2022.) |
| M02 Teacher signal | Word labels from picture naming | Word labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per patient, region and 50 ms window | Per-participant classifier |  | ● Standard (1,280 classifiers.) |
| M04 Use-time act | Overt naming, lists, primed active and passive sentences | Isolated words or read sentences |  | ● Standard (Passives on 49.15% of passive-prime trials.) |
| M05 Sensing | Left-hemisphere clinical ECoG, 10 patients, 1,256 electrodes | Clinical ECoG grids |  | ● Standard (No acoustic contamination check.) |
| M06 Decoding | One-vs-rest logistic regression on high-gamma, per region and window | Linear classifier on high-gamma |  | ● Standard (Temporal warping.) |
| M07 Runtime aids | None | None |  | – Not applicable (Six-word closed set.) |
| M08 Output | Word label per time sample | Class label |  | ● Standard (No accuracy values in the text.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Manual transcription and word onsets | Manual or forced alignment |  | ● Standard (Scored by produced structure.) |
| M12 Evaluation | Permutation null; significant-classifier counts as binomial proportions | Permutation null; group test across participants |  | ✕ Not reported (No per-patient passive results; Fig. 5 scaled by 1,280 classifiers despite 3 exclusions.) |
| M13 Hardware & limits | Epilepsy monitoring unit, one session | Clinical monitoring |  | ● Standard (Data on request.) |

</details>

## Verdict

The paper [[1]](#ref-1) stands on no shared measure: it states no word-decoding accuracy in its text, while the one earlier scored transfer of an isolated-word classifier into sentences reached a 60.5% median word error rate without a language model and 25.6% with one (online, 50 words, one participant with anarthria) [[2]](#ref-2); [concurrent] work from the same group reports 25.0% with the same transfer [[3]](#ref-3), and no later matched number exists (Appendix). Its changed component, training only on picture naming and decoding lists and sentences (M01), is standard: Moses et al. fitted their word classifier only on isolated-word trials and decoded sentences with it [[2]](#ref-2), which the target cites only for articulatory representations. The headline result, sustained prefrontal coding of both nouns in passives with subjects in IFG and objects in MFG, rests on counts of significant classifiers out of 1,280 tested as independent binomial draws (§ Results); this evaluation (M12) is the weakest link. The sensorimotor "order of articulation" result is exposed to acoustic contamination of high-gamma, found in 3 of 5 centres by earlier work [[4]](#ref-4), which the paper does not test.

## Against the field, component by component

### M01 Training-time action: isolated picture naming as the only training data

**Usual approach:** train and test in one task: 16 of 18 earlier intracranial word decoders do so, 7 on isolated words (e.g. ten repeated words [[5]](#ref-5)) and 9 on sentences or phrases (Appendix). The target trains only on picture naming and applies the classifiers to lists and sentences (§ Results).

**State of the art:** Moses et al. (2021) fitted the word classifier on isolated-word trials and decoded sentences at a 60.5% median word error rate without and 25.6% with a language model over 15 blocks, online, 50 classes, attempted speech, one participant [[2]](#ref-2); the only other earlier design of this kind trains on isolated code words for spelling in the same participant [[6]](#ref-6) (Appendix).

Unlike those two transfer designs, which used attempted speech in one participant, the target transfers offline over 6 classes in overt speech across ten patients; time-resolved decoding of both nouns through the utterance appears in 0 of the 18 earlier decoders (Appendix). It reports no transfer accuracy, only numbers of significant classifiers (83 for actives, 97 for passives, Fig. 4C, Fig. 5C). Verdict: standard; the design is in two earlier studies, read in full [[2]](#ref-2), [[6]](#ref-6).

### M12 Evaluation: classifier counts as evidence for role-specific coding

**Usual approach:** a permutation null per classifier and time sample, which the target uses (1,000 label shuffles, § Methods), followed by a test across participants for any group claim.

**State of the art:** Moses et al. (2021) gave 95% confidence intervals over 15 sentence blocks [[2]](#ref-2); the target gives no interval for any sentence accuracy.

The passive-versus-active contrasts are differences of 0.010 and 0.025 in the proportion of 1,280 classifiers with incongruent detections, tested as equal proportions and scaled by all 1,280 classifiers although 3 patients are excluded from passives (Fig. 5D; § Methods), about 13 and 32 classifiers<!--calc-->. They are not independent: each patient and region contributes up to 20 windows on the same trials. The role code rests on 8 of 12 incongruent subject detections in IFG and 13 of 34 incongruent object detections in MFG (Fig. 5D). Verdict: not reported; without per-patient passive results and a test with patients as the unit, the spatial code for syntactic roles is not established.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Picture naming of 6 words only; applied to lists and sentences | Training and test in the same task (16) | [[2]](#ref-2) (2021): 60.5% median WER without, 25.6% with language model; online, 50 classes, attempted speech, one participant | standard |
| M02 Training-only supervision | Word labels from picture naming | Word labels | – | standard |
| M03 Training and adaptation | Per patient, region and 50 ms window | Per-participant classifier | – | standard |
| M04 Use-time action | Overt naming, lists, primed active and passive sentences | Isolated words or read sentences | – | standard |
| M05 Sensors | Left-hemisphere clinical ECoG, 10 patients, 1,256 electrodes | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | One-vs-rest logistic regression on high-gamma, per region and window | Linear classifier on high-gamma | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Word label per time sample | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Manual transcription and word onsets | Manual or forced alignment | – | standard |
| M12 Evaluation | Permutation null; significant-classifier counts as binomial proportions | Permutation null; group test across participants | [[2]](#ref-2) (2021): per-block WER with 95% CI over 15 blocks | not reported |
| M13 Device and cost | Epilepsy monitoring unit, one session | Clinical monitoring | – | standard |

## Where the claims outrun the evidence

- "very little evidence supporting this assumption" (§ Introduction) passes over the earlier sentence decoding with isolated-word classifiers [[2]](#ref-2).
- High-gamma at 70–150 Hz, a microphone signal also fed to the ECoG amplifier (§ Methods) and a sensorimotor classifier trained 50–100 ms after speech onset (Fig. 3A) meet the conditions under which acoustic contamination of high-gamma was found and can inflate decoding [[4]](#ref-4); no audio–neural correlation check is reported, and "avoided motor artifacts" (§ Introduction) does not address it.
- § Methods excludes 3 patients with 3 or fewer passives from passive analyses; the Fig. 5A–B captions state n = 10 patients.
- Each sentence trial follows two naming trials of the same two characters (§ Methods); MFG object coding "starting even before the onset of the sentence" (§ Results) naming order is counterbalanced, but no analysis split by which character was named last is reported, so carry-over is not excluded for the pre-onset part.
- The authors themselves concede that syntactic role and linear position are not disentangled (§ Discussion).

## What the field needs next

- M12: a mixed-effects model of trial-level decoding with patient as a random factor, and per-patient passive results.
- M05: an audio–neural correlation screen as in Roussel et al. [[4]](#ref-4) before attributing articulation-time decoding to cortex.

## Questions for the authors

- Which patients enter Fig. 5, and is the passive denominator 1,280 or the seven-patient total?
- How many of the 13 MFG object and 8 IFG subject classifiers come from one patient?
- What are the decoding accuracies per region, in numbers?

## Appendix: literature search

- **M01 / intracranial-isolated-word-training-transferred-to-sentences.** Inclusion rule: human intracranial studies (ECoG, sEEG, intracortical) that decode whole-word identity or word sequences from overt, attempted, mimed or imagined production, first public before 2024-04 (prior); versions merged by title; sub-word classifiers, synthesis without word output, perception or reading studies, mapping studies, reviews and datasets excluded; 2024-04 to 2025-04 is [concurrent]. Collection counts: 3,882 studies with the slot filled; 1,182 keyword matches; every candidate row given an include or exclude decision. Prior population classified from methods passages: 18 studies. Design counts (confirmed): same isolated-word task for training and test 7 (Kellis 2010, Martin 2016, Stavisky 2019, Proix 2022, Petrosyan 2022, Ganesh 2022, Wandelt 2024, first public 2022-11); trained and tested on sentences or phrases 9 (Herff 2015, Moses 2019, Makin 2020, Sun 2020, Willett 2023, Metzger 2023, Card 2024, Liu 2024, Wu 2024); isolated-word training applied to multi-word utterances 2 (Moses 2021; Metzger 2022, same participant); unclassified 0. Usual design: training and test from the same task, 16 of 18. Moses 2019 and Makin 2020 are included (no keyword match). [concurrent]: Silva 2024, isolated-target training with online phrase decoding at 25.0% median word error rate, one participant, same group as Moses [[3]](#ref-3); Kunz 2024. Time-resolved tracking of both nouns through a multi-word utterance: 0 of the 18 priors. Recall sample: 30 passages matched by a keyword pattern for isolated words near sentences and decoding; not one is an earlier intracranial study with the transfer design. Known-item recall 1.0 (2 seeds). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6).
- **Same-group prior:** Morgan et al. 2024 (bioRxiv, "A low-activity cortical network selectively encodes syntax") reports the same dataset (target, Methods); it is not in the searched collection.
- **Cross-topic precedent:** Roussel et al. 2020 [[4]](#ref-4), acoustic contamination of intracranial recordings during speech production.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Morgan, A. M., Devinsky, O., Doyle, W. K., Dugan, P., Friedman, D., Flinker, A. “Decoding words during sentence production with ECoG reveals syntactic role encoding and structure-dependent temporal dynamics.” *Communications Psychology*, 2025, 3, 87. doi:[10.1038/s44271-025-00270-1](https://doi.org/10.1038/s44271-025-00270-1). Target; first public as bioRxiv 10.1101/2024.10.30.621177: v1 2024-10-31 titled "From single words to sentence production: Shared cortical representations but distinct temporal dynamics"; v3 2025-01-24 retitled "Decoding words during sentence production: Syntactic role encoding and structure-dependent dynamics revealed by ECoG". [wiki: doi-10.1038-s44271-025-00270-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s44271-025-00270-1/article.md) [wiki: pmc-11565881-wordsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11565881-wordsent/article.md)
2. <a id="ref-2"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; word classifier fitted on isolated-word trials and used for sentence decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
3. <a id="ref-3"></a>Silva, A. B., Liu, J. R., Metzger, S. L., Bhaya-Grossman, I., Dougherty, M. E., Seaton, M. P., et al. “A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages.” *Nature Biomedical Engineering*, 2024. doi:[10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5). Concurrent; isolated-target training with online phrase decoding, same group as Moses 2021. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages) [wiki: doi-10.1038-s41551-024-01207-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41551-024-01207-5/article.md)
4. <a id="ref-4"></a>Roussel, P., Le Godais, G., Bocquelet, F., Palma, M., Hongjie, J., Zhang, S., et al. “Observation and assessment of acoustic contamination of electrophysiological brain signals during speech production and sound perception.” *Journal of Neural Engineering*, 2020, 17(5), 056028. doi:[10.1088/1741-2552/abb25e](https://doi.org/10.1088/1741-2552/abb25e). Prior; bioRxiv 722207 (2019). Acoustic contamination of ECoG and intracortical recordings. [wiki: jne-17-abb25e-acoustic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/jne-17-abb25e-acoustic/article.md)
5. <a id="ref-5"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; ten isolated words, training and test in the same task. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)
6. <a id="ref-6"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). Prior; isolated code-word training for sentence spelling, same participant as Moses 2021. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md)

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
- [`components/M01/intracranial-isolated-word-training-transferred-to-sentences.csv`](../../components/M01/intracranial-isolated-word-training-transferred-to-sentences.csv): M01 topic "intracranial-isolated-word-training-transferred-to-sentences", every candidate paper with its decision (3882 slot-filled, 1182 pattern match, usual design in 16, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/) (2025). On the 2020 BCI Competition imagined-word set, 54.8% trails earlier per-subject results (66.93%, 82.6%); the brain-region grouping is not shown to help; the word cue is uncontrolled.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
