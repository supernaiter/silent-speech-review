# Decoding Semantics from Natural Speech Using Human Intracranial EEG

C. R. C. Pescatore, H. Zhang, A. E. Hadjinicolaou, A. C. Paulk, J. D. Rolston, R. M. Richardson, Z. M. Williams, J. Cai, S. S. Cash. bioRxiv preprint, 2025. [doi:10.1101/2025.02.10.637051](https://doi.org/10.1101/2025.02.10.637051)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Spontaneous overt speech; no separate training task | Overt or cued speech |  | ● Standard (Training and test words come from the same conversations.) |
| M02 Teacher signal | Word labels only (embedding clusters) | Class labels |  | ● Standard (No auxiliary training signal.) |
| M03 Train / calibrate | Per-participant training, stratified 5-fold over words | Per-participant cross-validation |  | ● Standard (Word types repeat across folds.) |
| M04 Use-time act | Spontaneous production in unscripted conversation | Of 6 prior: presented-stimulus tasks | 6 of 6 | ▲ Ahead (First semantic-label decoding from conversation; word decoding in conversation existed [@card2024accurate].) |
| M05 Sensing | Clinical sEEG, 1908 bipolar channels, six band envelopes | Clinical intracranial coverage |  | ● Standard (Three-region subset gives 16.4%.) |
| M06 Decoding | Multinomial logistic regression on word2vec clusters, 10 per participant | Of 6 prior: fixed categories or semantic-space regression | 5 of 6 | ● Standard (Embedding-cluster labels from the same group's listening study [@jamali2024semantic].) |
| M07 Runtime aids | Words outside the pretrained vocabulary removed | No use-time language aid |  | ● Standard (No language model.) |
| M08 Output | One of 10 participant-specific semantic clusters per word | Category label |  | ● Standard (Labels not shared across participants.) |
| M09 Confirmation | None, offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | None, offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | WhisperX transcripts, manually corrected | Transcribed speech |  | ● Standard (Word onsets from aligned transcripts.) |
| M12 Evaluation | Accuracy vs permutation; selection placement and fold grouping (by word type or segment) not stated | Cross-validated accuracy vs chance |  | ✕ Not reported (Selection inside folds and word-type separation not stated.) |
| M13 Hardware & limits | Offline; epilepsy patients with normal speech | Clinical monitoring participants |  | ● Standard (Authors: not clinically useful.) |

</details>

## Verdict

The authors call this "a crucial first step" toward semantic decoding in natural speech (Discussion): within intracranial meaning decoders it is the first report of decoding word-embedding clusters from unscripted conversation, 20.9% over 10 clusters against 10% chance (permutation 10.0%) in 14 sEEG participants [[1]](#ref-1), with no earlier or later result on that task (Appendix); the nearest prior, the same group's single-neuron listening study, reached 31% over 9 domains against 11% chance on held-out words [[2]](#ref-2). The task (M04) is ahead only as a first demonstration of semantic-label decoding from conversation: none of 6 earlier intracranial decoders of word meaning used unscripted speech (Appendix), but word-sequence decoding in self-paced conversation already existed [[3]](#ref-3), and any such word decoder yields these labels for free. The decoding target (M06), clusters of pretrained embeddings, is standard, taken from that listening study. The paper has not shown that its signal goes beyond word identity: labels are a fixed function of the word, a token-level split almost certainly puts repeated words in training and test, and the phonetic control tests only the first consonant.

## Against the field, component by component

### M04 Use-time action: unscripted conversation

**Usual approach:** all 6 earlier intracranial decoders of word meaning presented the words: listening [[4]](#ref-4), [[2]](#ref-2), covert judgment of shown words [[5]](#ref-5) or cued picture naming [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Here participants chose their own words in 16 to 92 minutes of conversation.

**State of the art:** the paper's 20.9% (2025) is the only semantic-category result from conversational speech (Appendix). Decoding what is said in conversation is far ahead: 97.5% word accuracy in self-paced conversation from motor-cortex arrays (2024) [[3]](#ref-3), in one participant with ALS.

Ahead under rule (c), Card et al. being the closest prior: new is a semantic label from distributed sEEG in self-generated speech, not conversational decoding. Earlier analyses of these recordings [[9]](#ref-9) and of cued reading [[10]](#ref-10) were encoding-only.

### M06 Decoding target: clusters of word embeddings

**Usual approach:** 5 of the 6 earlier studies decoded experimenter-defined categories or regressed onto a semantic space (Appendix); embedding clusters come from the same group's listening study [[2]](#ref-2), here recomputed per participant.

**State of the art:** on its own 10-cluster measure the paper (2025) is the only result (Appendix); binary abstract versus concrete decoding from ECoG reached 73.1% (2022) [[5]](#ref-5), a different class set.

Standard. No two participants share labels, so the 20.9% cannot be pooled, and the clusters mix content words with fillers, numbers and function words (Table S2). FastText and GloVe give 23.3% and 20.7%, ruling out one embedding's quirks but not what all three share: frequency and part of speech.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Spontaneous overt speech; no separate training task | Overt or cued speech | – | standard |
| M02 Training-only supervision | Word labels only (embedding clusters) | Class labels | – | standard |
| M03 Training and adaptation | Per-participant training, stratified 5-fold over words | Per-participant cross-validation | – | standard |
| M04 Use-time action | Spontaneous production in unscripted conversation | Of 6 prior: presented-stimulus tasks (6) | – | ahead |
| M05 Sensors | Clinical sEEG, 1908 bipolar channels, six band envelopes | Clinical intracranial coverage | – | standard |
| M06 Processing and decoding | Multinomial logistic regression on word2vec clusters, 10 per participant | Of 6 prior: fixed categories or semantic-space regression (5) | – | standard |
| M07 Lexicon and LM | Words outside the pretrained vocabulary removed | No use-time language aid | – | standard |
| M08 Output | One of 10 participant-specific semantic clusters per word | Category label | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | WhisperX transcripts, manually corrected | Transcribed speech | – | standard |
| M12 Evaluation | Accuracy vs permutation; selection placement and fold grouping (by word type or segment) not stated | Cross-validated accuracy vs chance | – | not reported |
| M13 Device and cost | Offline; epilepsy patients with normal speech | Clinical monitoring participants | – | standard |

## Where the claims outrun the evidence

- **Meaning versus word identity.** Participants produced 2,696 words but 621 distinct ones on average (Results), about four tokens per type<!--calc-->, and a stratified split over word tokens (Supplementary Methods) almost certainly places repeated words in both training and test. Word identity, length or frequency would then carry the label. The same group's listening study tested on words not used for training [[2]](#ref-2); this paper does not, and reports no frequency baseline of the kind Goldstein et al. built in [[4]](#ref-4).
- **Phonetic control.** Chance-level decoding of the first consonant's class (15.9% vs 15.1%, seven classes) does not show that decoding "is not driven by neural representations of word pronunciation" (Results, Fig. 2C); identity, duration and later phonemes are untested.
- **Channel selection.** Channels and bands are chosen by Wilcoxon tests against the semantic clusters, described before the fold split, with no statement that this ran inside training folds (Supplementary Methods); Nagata et al. ran the same test per fold [[5]](#ref-5). If selection saw test words, the margin is inflated.
- **Window insensitivity.** Accuracy is 19% to 23% for every pre-onset window (Fig. S3), led by low frequencies (Fig. 3E). That would also be expected from slow topic-level activity when neighbouring words share clusters, and 500 ms windows of adjacent words overlap in fluent speech.
- **Lateralization.** Herff et al. found more right than left contacts in cued production (28 left, 40 right) [[10]](#ref-10); the left bias (Fig. 3B) needs that comparison.

The authors call the accuracy "insufficient for any clinically useful decoding system" (Discussion) [[1]](#ref-1).

## What the field needs next

- M12: folds by conversation segment and by word type, selection inside training folds, and frequency and part-of-speech baselines.
- M06: one label set shared by all participants.
- M04: cued naming in the same participants, to price conversation [[7]](#ref-7).

## Questions for the authors

- Was channel and band selection run inside each training fold, and rerun for every permutation?
- What is the accuracy with folds split by word type or conversation segment?
- Is accuracy balanced across clusters, and what does a majority-class or frequency-weighted guesser score?
- What do word frequency, length or part of speech alone achieve, and what is the accuracy without the filler cluster?

## Appendix: literature search

Window: target first public 2025-02 (bioRxiv v1); prior = first public before 2024-08; [concurrent] 2024-08 to 2025-08; [later] after 2025-08. Both topics use one population: decoders that classify or regress the meaning of individual words (semantic category, semantic domain or a word-embedding target) from intracranial recordings (ECoG, sEEG, depth or cortical microelectrodes) under any task; versions merged. Excluded: encoding-only analyses (embedding to neural activity), reviews, decoders of word identity, phonemes or acoustics without a semantic label, sentence-level text generation, and non-linguistic image categories. Candidates: a main-text keyword scan of every record with an intracranial sensor or at least five intracranial terms, for decoding or classification within 80 characters of semantic, word meaning, word2vec or word embedding, or for natural, spontaneous, free, open-ended, unscripted, everyday, real-life or naturalistic conversation, dialogue, speech production or discourse (248 records, 213 unique studies), plus title searches and the target's reference list; every record included or excluded, unclassified 0. Prior population: 6 unique studies: Wang et al. [[6]](#ref-6) (outside the collection, from the reference list of Nagata et al.), Goldstein et al. [[4]](#ref-4), Rogers et al. [[7]](#ref-7), Nagata et al. [[5]](#ref-5), Cox et al. [[8]](#ref-8) and Jamali et al. [[2]](#ref-2) (same group, outside the collection, cited by the target). [Concurrent]: none. [Later]: 3 (two cued-naming or pre-speech category decoders, one listening embedding decoder). Excluded but named: encoding-only work on the same recordings [[9]](#ref-9) and on cued production [[10]](#ref-10); text decoding in conversation [[3]](#ref-3); scalp-EEG semantic categories during naming [[11]](#ref-11). Recall sample: 30 conversation-phrase records drawn at random and read at the matching passage, none a decoder of word meaning in conversation. Known-item recall 1.0 (5 of 5 in the collection; Wang et al. added from a reference list). Boundary: decoders of word identity or text output no semantic label and are outside the population; for M04 the closest of them, word-sequence decoding in self-paced conversation [[3]](#ref-3), is the named closest prior.

- M04, intracranial-word-meaning-decoding-task. Inclusion rule: the population above; design compared: listening or reading, covert judgment of presented words, cued overt production, or spontaneous production in unscripted conversation. Slot-filled: 5,595 unique studies; keyword match (main text): 213 unique studies; screened study by study. Prior designs (of 6): listening 2; covert judgment 1; cued naming 3; unscripted conversation 0. State of the art: the target.
- M06, intracranial-word-meaning-decoding-label. Inclusion rule: the population above; design compared: experimenter-defined categories, clusters of pretrained word embeddings, or regression onto an embedding or semantic space. Slot-filled: 7,345 unique studies; keyword match (main text): 213 unique studies; screened study by study. Prior designs (of 6): experimenter-defined categories 3; regression onto an embedding or semantic space 2; embedding clusters 1 [[2]](#ref-2). State of the art: the target on its own measure.
- Papers read: [[6]](#ref-6) at the abstract; [[5]](#ref-5) at the task, methods and results; [[7]](#ref-7) and [[8]](#ref-8) at the task and decoding methods; [[4]](#ref-4) at the decoding analysis; [[2]](#ref-2) at the clustering and decoding results; [[10]](#ref-10) in full; [[3]](#ref-3) at the conversation results; [[9]](#ref-9) at the recordings and analysis.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Pescatore, C. R. C., Zhang, H., Hadjinicolaou, A. E., Paulk, A. C., Rolston, J. D., Richardson, R. M., et al. “Decoding semantics from natural speech using human intracranial EEG.” *bioRxiv*, 2025. doi:[10.1101/2025.02.10.637051](https://doi.org/10.1101/2025.02.10.637051). Target. bioRxiv v1, posted 2025-02-11. [wiki: pmc-11844374-semieeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11844374-semieeg/article.md)
2. <a id="ref-2"></a>Jamali, M., Grannan, B., Cai, J., Khanna, A. R., Muñoz, W., Caprara, I., et al. “Semantic encoding during language comprehension at single-cell resolution.” *Nature*, 2024, 631, 610-616. doi:[10.1038/s41586-024-07643-2](https://doi.org/10.1038/s41586-024-07643-2). Prior, same group; cited by the target.
3. <a id="ref-3"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391, 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior; medRxiv preprint first posted December 2023. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
4. <a id="ref-4"></a>Goldstein, A., Zada, Z., Buchnik, E., Schain, M., Price, A., Aubrey, B., et al. “Shared computational principles for language processing in humans and deep language models.” *Nature Neuroscience*, 2022, 25, 369-380. doi:[10.1038/s41593-022-01026-4](https://doi.org/10.1038/s41593-022-01026-4). Prior; bioRxiv 2020-12. [wiki: pmc-8904253-humanlm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8904253-humanlm/article.md)
5. <a id="ref-5"></a>Nagata, K., Kunii, N., Shimada, S., Fujitani, S., Takasago, M., Saito, N. “Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics.” *Cerebral Cortex*, 2022, 32(24), 5544-5554. doi:[10.1093/cercor/bhac034](https://doi.org/10.1093/cercor/bhac034). [wiki: pmc-9753048-abstract](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-abstract/article.md) [wiki: pmc-9753048-semantics](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-semantics/article.md) [wiki: pmc-9753048-intracranial-semantic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-intracranial-semantic/article.md)
6. <a id="ref-6"></a>Wang, W., Degenhart, A. D., Sudre, G. P., Pomerleau, D. A., Tyler-Kabara, E. C. “Decoding semantic information from human electrocorticographic (ECoG) signals.” *2011 Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2011, 6294-6298. doi:[10.1109/IEMBS.2011.6091553](https://doi.org/10.1109/IEMBS.2011.6091553). Prior; cited by Nagata et al. 2022.
7. <a id="ref-7"></a>Rogers, T. T., Cox, C. R., Lu, Q., Shimotake, A., Kikuchi, T., Kunieda, T., et al. “Evidence for a deep, distributed and dynamic code for animacy in human ventral anterior temporal cortex.” *eLife*, 2021, 10, e66276. doi:[10.7554/eLife.66276](https://doi.org/10.7554/eLife.66276). [wiki: pmc-8550752-animacycode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8550752-animacycode/article.md)
8. <a id="ref-8"></a>Cox, C. R., Rogers, T. T., Shimotake, A., Kikuchi, T., Kunieda, T., Miyamoto, S., et al. “Representational similarity learning reveals a graded multidimensional semantic space in the human anterior temporal cortex.” *Imaging Neuroscience*, 2024, 2. doi:[10.1162/imag_a_00093](https://doi.org/10.1162/imag_a_00093). [wiki: pmc-12224414-semspace](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12224414-semspace/article.md)
9. <a id="ref-9"></a>Cai, J., Hadjinicolaou, A. E., Paulk, A. C., Soper, D. J., Xia, T., Wang, A. F., et al. “Natural language processing models reveal neural dynamics of human conversation.” *Nature Communications*, 2025, 16, 3376. doi:[10.1038/s41467-025-58620-w](https://doi.org/10.1038/s41467-025-58620-w). Prior, same group, same recordings; bioRxiv 10.1101/2023.03.10.531095 (2023-03).
10. <a id="ref-10"></a>Herff, C., Verwoert, M., Amigó-Vega, J., Ottenhoff, M. C. “Semantic representations of speech production in intracranial EEG.” *2023 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2023, 4764-4769. doi:[10.1109/SMC53992.2023.10394550](https://doi.org/10.1109/SMC53992.2023.10394550). [wiki: doi-10.1109-smc53992.2023.10394550](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-smc53992.2023.10394550/article.md)
11. <a id="ref-11"></a>Wilmskoetter, J., Roth, R., McDowell, K., Munsell, B., Fontenot, S., Andrews, K., et al. “Semantic categorization of naming responses based on prearticulatory electrical brain activity.” *Journal of Clinical Neurophysiology*, 2023, 40(7), 608-615. doi:[10.1097/WNP.0000000000000933](https://doi.org/10.1097/WNP.0000000000000933). [wiki: pmc-10628367-semcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10628367-semcat/article.md)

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
- [`components/M04/intracranial-word-meaning-decoding-task.csv`](../../components/M04/intracranial-word-meaning-decoding-task.csv): M04 topic "intracranial-word-meaning-decoding-task", every candidate paper with its decision (5595 slot-filled, 213 pattern match, usual design in 6, 7 read in full)
- [`components/M06/intracranial-word-meaning-decoding-label.csv`](../../components/M06/intracranial-word-meaning-decoding-label.csv): M06 topic "intracranial-word-meaning-decoding-label", every candidate paper with its decision (7345 slot-filled, 213 pattern match, usual design in 5, 9 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
