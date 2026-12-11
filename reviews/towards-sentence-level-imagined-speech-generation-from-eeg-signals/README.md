# Towards Sentence Level Imagined Speech Generation from EEG signals

Sparsh Rastogi, Harsh Dadwal, Khushboo Modi, Jatin Bedi, Jasmeet Singh. Proc. Interspeech 2025, pp. 5558-5562. 2025. [doi:10.21437/Interspeech.2025-2752](https://doi.org/10.21437/Interspeech.2025-2752)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listen, then imagine; 56 healthy adults | Cued trials |  | ● Standard (Public dataset protocol.) |
| M02 Teacher signal | Sentence text labels | Text labels |  | ● Standard (Cued sentence as target.) |
| M03 Train / calibrate | Masked EEG pretraining, then fine-tuning; pooled subjects | Pretraining then fine-tuning |  | ● Standard (80:20 split within subject clusters.) |
| M04 Use-time act | Imagined sentence after hearing it | Imagined sentences |  | ● Standard (Decoded input is the whole trial, listening included.) |
| M05 Sensing | 64-channel scalp EEG | Scalp EEG |  | ● Standard (Downsampled to 250 Hz.) |
| M06 Decoding | EfficientNet encoder, masked EEG stage, BERT token generation | Token generation, of 9 | 7 of 9 | ● Standard (Generation predates the paper (silent reading).) |
| M07 Runtime aids | Pretrained Spanish BERT as generator | Pretrained language model |  | ● Standard (No external language model.) |
| M08 Output | Text tokens (called speech) | Text |  | ● Standard (No audio.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Large Spanish Speech EEG, 30 sentences | Public dataset |  | ● Standard (Same sentences in both splits.) |
| M12 Evaluation | Training-set masked-token accuracy; no test set | Headline on held-out data, of 9 | 6 of 9 | ▼ Behind (No generated-sentence score; validation sentences seen in training.) |
| M13 Hardware & limits | Not reported | Latency |  | ✕ Not reported (No latency or hardware.) |

</details>

## Verdict

At first public (August 2025) the headline, 48.92% accuracy [[1]](#ref-1), is the training column of Table 2 (27.27% for validation) on a masked-token measure, so it shares no measure with the closest earlier covert-sentence result, 83.34% WER on held-out trials of 30 English sentences read in the mind [[2]](#ref-2), or with the best results today: 43.46% WER on held-out trials of a closed imagined-speech set of 10 words and sentences [[3]](#ref-3), and 31.35% phoneme accuracy on imagined sentences absent from training for one representative subject [[4]](#ref-4). The decoder, token generation with a pretrained Spanish BERT, is standard: 7 of 9 earlier decoders of covert sentence material from scalp EEG or MEG generated tokens, all from silent reading of displayed text; of the 3 imagined-speech priors, 2 classify (Appendix). The evaluation is behind: no generated sentence, word error or BLEU is reported, the 80:20 split reuses the same 30 sentences (Sec. 3.2), and the headline comes from training data. The strongest confound is the 5 s listening period, which the 11 s input includes. The first-demonstration claim is contradicted by earlier work, and the generalisation claim (Sec. 1, Sec. 5) is untested.

## Against the field, component by component

### M06 Decoding: token generation from covert-speech EEG

**Usual approach:** of 9 earlier decoders of covert sentence or phrase material from scalp EEG or MEG, 7 generate tokens (CTC or pretrained sequence-to-sequence), all from silent reading of displayed text, and 2, both imagined speech, classify into closed sets [[5]](#ref-5), [[6]](#ref-6) (Appendix). For imagined production the paper's contrast with "the conventional classification based approach" (Sec. 1) is broadly right, except for Krishna et al., who decoded 30 sentences read in the mind with CTC and a 4-gram language model [[2]](#ref-2). A pretrained language model as generator dates from Wang and Ji [[7]](#ref-7), whose EEG features pass through a transformer into pretrained BART, as in the later prior EEG2TEXT [[8]](#ref-8).

**State of the art:** on the paper's own condition, a closed set with every class in each split, Park et al. (2025) [[3]](#ref-3) [concurrent] reach 43.46% WER on imagined speech; on sentences absent from training, Kim et al. (2025) [[4]](#ref-4) [concurrent] reach 31.35% phoneme accuracy for one representative subject. The paper reports no generated output to compare (Secs. 4.1-4.2).

The masked stage is skipped at inference (Sec. 2.1) and not ablated. Verdict: standard: token generation from covert-sentence EEG predates the paper (Appendix), and no result shows this variant doing better.

### M12 Evaluation: what the headline measures

**Usual approach:** 6 of 9 earlier decoders state a held-out headline and 3 test on sentences absent from training [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10); many EEG-to-text models score as well on noise input [[11]](#ref-11) (Appendix).

**State of the art:** imagined-speech EEG tested on 30 unseen sentences (2025) [[4]](#ref-4) [concurrent].

The abstract's 48.92% is the Table 2 column "Masked Accuracy", beside "Validation Masked Accuracy" of 27.27%, a relative drop of 44%<!--calc-->. Masked accuracy counts masked tokens predicted by the fine-tuned BERT under the masked-representation stage (Sec. 4.2); it does not score generated sentences. The 80:20 split runs within subject clusters over trials of only 30 sentences (Sec. 3.2), so every validation sentence is also in training, and the Abstract's mixed-subject approach "for both training & evaluation" implies the same for subjects<!--calc-->. Verdict: behind. The 3 sentence-disjoint priors (silent reading; best, Wang and Ji [[7]](#ref-7)) meet a condition the paper lacks; Krishna et al. also tested on a held-out subject (92.55% WER, Sec. 6) [[2]](#ref-2). This undoes the conclusion that the model "generalizes well to new subjects as well as unseen words and sentences" (Sec. 1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listen, then imagine; 56 healthy adults | Cued trials | – | standard |
| M02 Training-only supervision | Sentence text labels | Text labels | – | standard |
| M03 Training and adaptation | Masked EEG pretraining, then fine-tuning; pooled subjects | Pretraining then fine-tuning | – | standard |
| M04 Use-time action | Imagined sentence after hearing it | Imagined sentences | – | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | EfficientNet encoder, masked EEG stage, BERT token generation | Token generation, of 9 (7) | [[3]](#ref-3) (2025): 43.46% WER, closed imagined set of 10 items | standard |
| M07 Lexicon and LM | Pretrained Spanish BERT as generator | Pretrained language model | – | standard |
| M08 Output | Text tokens (called speech) | Text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Large Spanish Speech EEG, 30 sentences | Public dataset | – | standard |
| M12 Evaluation | Training-set masked-token accuracy; no test set | Headline on held-out data, of 9 (6) | [[4]](#ref-4) (2025): 30 unseen test sentences | behind |
| M13 Device and cost | Not reported | Latency | – | not reported |

## Where the claims outrun the evidence

- Trials hold 5 s of listening, 1 s of preparation and 5 s of imagery (Sec. 3.1), and the input is 2750 points at 250 Hz, the whole 11 s trial (Sec. 3.2)<!--calc-->. The paper's own preprocessing source, Valle et al. (its reference 29), is titled "Identification of perceived sentences using deep neural networks in EEG"; the decoder may read perception.
- In each ablation the other hyperparameters sit at their worst values (Sec. 4.2), so the headline belongs to a configuration with pooling, heads and mask ratio at their worst (pooling 4 alone gives 43.52% and 25.27%, Table 1); the selected configuration has no reported score. Sec. 4.2 says performance falls with more heads, yet 8 are chosen over 4.
- No chance level, sentence-classifier baseline or noise-input control [[11]](#ref-11) is given.
- The first-demonstration claim (Sec. 1) is contradicted by Krishna et al. [[2]](#ref-2) for covert sentences decoded to text and by Chisco [[6]](#ref-6) for imagined-sentence classification from scalp EEG; neither is cited.
- The authors note the approach is limited to Spanish (Sec. 5).

## What the field needs next

- M12: a split holding out sentences and subjects, word error on freely generated sentences without teacher forcing, and a noise-input baseline [[11]](#ref-11).
- M04: the imagery window alone against the listening window.
- M06: a 30-way sentence classifier on the same split as the floor for a generator, and the final configuration with and without the masked stage, over several seeds.

## Questions for the authors

- Does the encoder input exclude the listening period?
- Which tokens does BERT predict for masked accuracy, against which labels?
- What does the selected configuration (mask ratio 0.8, pooling 4, embedding 256, 8 heads) score, over how many runs?

## Appendix: literature search

Population (both topics): decoders of scalp EEG or MEG recorded during covert language production at sentence or phrase level (imagined or inner speech of sentences or phrases of three or more words, or silent reading of sentences) whose output is text, tokens or a sentence class. Single words, syllables, vowels, two-word phrases, overt or mouthed speech, simulated EEG, datasets without a sentence decoder, reviews and theses are excluded; versions count once. Prior = first public before 2025-02; [concurrent] 2025-02 to 2026-02.

- M06 covert-speech-noninvasive-sentence-text-generation. Inclusion rule: the population above; design compared is token generation versus closed-set classification. Counts: 7,345 unique studies slot-filled for M06; 531 unique studies by keyword matches over the collection, 794 candidate records screened, each given a decision; 9 prior decoders included. Usual design: token generation, 7 of 9 (confirmed), all from silent reading of displayed text; closed-set classification 2 of 9, both imagined speech; among the 3 imagined-speech priors, 1 generates and 2 classify. Papers read at the deciding passages: [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6) (prior), [[3]](#ref-3), [[4]](#ref-4) (state of the art, [concurrent]). Known-item recall 0.8 (4 of 5 seeds).
- M12 covert-speech-noninvasive-sentence-decoder-test. Inclusion rule: the same population; design compared is what the headline is measured on. Counts: 6,960 unique studies slot-filled for M12; 531 by keyword matches over the collection; same 794 records and 9 priors. Usual design: headline on held-out data, 6 of 9 (confirmed); 3 of 9 test on sentences absent from training; 1 of 9 adds a noise-input baseline; 3 of 9 do not specify the partition. Papers read at the deciding passages: [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[4]](#ref-4) plus [[11]](#ref-11), [[9]](#ref-9), [[10]](#ref-10) (prior). Known-item recall 0.8 (4 of 5 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rastogi, S., Dadwal, H., Modi, K., Bedi, J., Singh, J. “Towards Sentence Level Imagined Speech Generation from EEG signals.” *Proc. Interspeech 2025*, 2025, 5558-5562. doi:[10.21437/Interspeech.2025-2752](https://doi.org/10.21437/Interspeech.2025-2752). Target. [wiki: isca-rastogi25-imagsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25-imagsent/article.md) [wiki: isca-rastogi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25_interspeech/article.md)
2. <a id="ref-2"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
3. <a id="ref-3"></a>Park, H., Cho, Y., Kim, H. “EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG.” *arXiv preprint*, 2025. arXiv:[2512.22146](https://arxiv.org/abs/2512.22146). arXiv v1. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg) [wiki: arxiv-2512.22146](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.22146/article.md) [wiki: arxiv-2512-22146-eegvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-22146-eegvoice/article.md) [wiki: arxiv-2512-22146-eeg2voice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-22146-eeg2voice/article.md)
4. <a id="ref-4"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2025, 33, 4338-4348. doi:[10.1109/TNSRE.2025.3625219](https://doi.org/10.1109/TNSRE.2025.3625219). arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Not cited by the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
5. <a id="ref-5"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md)
6. <a id="ref-6"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; not cited by the target. [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md) [wiki: doi-10.1038-s41597-024-04114-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-04114-1/article.md)
7. <a id="ref-7"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-to-Text Decoding and Zero-Shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
8. <a id="ref-8"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *arXiv preprint*, 2024. arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
9. <a id="ref-9"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
10. <a id="ref-10"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Prior. [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
11. <a id="ref-11"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior: first public as arXiv 2405.06459 (May 2024). [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md)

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
- [`components/M06/covert-speech-noninvasive-sentence-text-generation.csv`](../../components/M06/covert-speech-noninvasive-sentence-text-generation.csv): M06 topic "covert-speech-noninvasive-sentence-text-generation", every candidate paper with its decision (7345 slot-filled, 531 pattern match, usual design in 7, 5 read in full)
- [`components/M12/covert-speech-noninvasive-sentence-decoder-test.csv`](../../components/M12/covert-speech-noninvasive-sentence-decoder-test.csv): M12 topic "covert-speech-noninvasive-sentence-decoder-test", every candidate paper with its decision (6960 slot-filled, 531 pattern match, usual design in 6, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/) (2025). On the 2020 BCI Competition imagined-word set, 54.8% trails earlier per-subject results (66.93%, 82.6%); the brain-region grouping is not shown to help; the word cue is uncontrolled.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
