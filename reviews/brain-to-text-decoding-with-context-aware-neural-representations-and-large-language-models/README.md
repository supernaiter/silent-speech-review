# Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models

Jingyuan Li, Trung Le, Chaofei Fan, Mingfei Chen, Eli Shlizerman. arXiv preprint, 2024. [arXiv:2411.10657](https://arxiv.org/abs/2411.10657)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attempted silent speech of cued sentences (ALS) | Cued attempted speech |  | ● Standard |
| M02 Teacher signal | Phoneme and diphone labels from prompted text | Phoneme labels from the prompted text |  | ● Standard |
| M03 Train / calibrate | GRU, joint diphone/phoneme CTC, 120 epochs; GPT-3.5 fine-tuned | Per-participant GRU with day-specific input layers |  | ● Standard (Baseline 100 epochs.) |
| M04 Use-time act | Attempted silent speech, offline | Attempted speech |  | ● Standard |
| M05 Sensing | Intracortical features, ventral premotor cortex (6v) | Intracortical arrays |  | ● Standard (One participant.) |
| M06 Decoding | Diphone CTC output summed to phonemes, GRU | Single-phoneme CTC | 2 of 2 | ▲ Ahead (First on brain recordings; not training-matched.) |
| M07 Runtime aids | 5-gram + OPT, then GPT-3.5 merge of ten decoders with phonemes | n-gram then LLM rescoring or merging | 2 of 2 | ▲ Ahead (Phonemes add 0.23 points.) |
| M08 Output | Sentence text | Sentence text |  | ● Standard |
| M09 Confirmation | None (offline) | Not applicable offline |  | – Not applicable |
| M10 Correction | None (offline) | Not applicable offline |  | – Not applicable |
| M11 Eval reference | Prompted sentence text of the benchmark | Prompted sentence text |  | ● Standard |
| M12 Evaluation | Holdout WER, PER; 5 seeds for own models | Holdout WER, one run per system common |  | ● Standard (Loss weight chosen on reported numbers.) |
| M13 Hardware & limits | Hosted GPT-3.5 over ten decoders | Offline compute rarely reported |  | ✕ Not reported (No latency figure.) |

</details>

## Verdict

On the leaderboard by June 2024 and posted in November 2024, the 5.77% word error rate on the Brain-to-Text '24 holdout was the best result on that benchmark, against 8.93% for the best earlier published system (leaderboard value; 8.9% in [[1]](#ref-1)); today it is passed by 5.01% (mean of ten seeds) [[2]](#ref-2). The diphone output layer (M06) is ahead as the first context-dependent output unit in a brain-signal decoder (Appendix), a design older in EMG recognition [[3]](#ref-3); with the same encoder and language models but more training epochs it lowers the five-seed phoneme error rate from 16.63% to 15.44%. The phoneme-aware language-model merge (M07) is ahead by design but small in effect: decoded phonemes in the merge prompt gain 0.23 points over the same merge without them<!--calc-->. Most of the 2.49-point drop from the single-decoder mean to the final system comes from a fine-tuned GPT-3.5 merging ten decoders, the design of Benster et al., here fine-tuned on "all available training examplars", presumably more than their 600 sentences<!--calc-->. The comparison also omits the 8.26% second-place leaderboard entry of the same competition, reported in [[4]](#ref-4) [concurrent].

## Against the field, component by component

### M06 Decoder output: diphone classes marginalized to phonemes

**Usual approach:** Both earlier decoders of these recordings emit single phonemes under a CTC loss [[5]](#ref-5), [[1]](#ref-1) (2 of 2, Appendix); the paper predicts 1,600 diphone classes and sums them to 40 phonemes<!--calc-->.

**State of the art:** 14.39% phoneme error, a Transformer pretrained on additional human and monkey recordings, single-phoneme CTC, no language model, validation partition (2025) [[6]](#ref-6) [later]; the paper's 15.34% names no partition, so the 0.95-point gap is not like-for-like<!--calc-->.

Over five seeds with the same GRU, phoneme error falls from 16.63 ± 0.19 to 15.44 ± 0.46 (Table 6) (LSTM: 17.49 to 16.08); five-seed word error is 8.39 ± 0.22 against 9.46 for the re-tuned baseline (Tables 1, 4). Its size over a well-tuned monophone recipe is unknown: the diphone model trains 120 epochs against 100 (App. A.6), and a re-tuned monophone GRU in the [concurrent] benchmark report reaches 8.00% [[4]](#ref-4), below the diphone model's five-seed mean of 8.39% and level with its best run (8.06%). Context-dependent units are standard in EMG recognizers [[3]](#ref-3); Herff et al. set them aside in ECoG because context modelling "requires substantially more training data" [[7]](#ref-7), and none of the earlier brain-signal decoders uses them (Appendix). Verdict: ahead as a first demonstration on brain recordings; the gain over the 100-epoch baseline exceeds the seed spread on two encoders but is not training-matched, and it comes from one participant.

### M07 Language stage: phoneme-aware LLM merge of ten decoders

**Usual approach:** A 5-gram pass followed by LLM rescoring is the default on this benchmark (2 of 2 earlier systems, Appendix); Benster et al. added a fine-tuned GPT-3.5 that merges ten decoders' transcriptions only [[1]](#ref-1). The paper adds each candidate's decoded phonemes.

**State of the art:** 5.01% on the same holdout (2026), a fine-tuned Llama 3.1 8B merging ten seed candidates, mean of ten seeds [[2]](#ref-2) [later]; 0.89 points below the paper's five-seed mean of 5.90%<!--calc-->.

Fig. 4: 8.39 with no merge, 6.13 merged without phonemes, 5.90 with them. The merge contributes 2.26 points and the phonemes 0.23<!--calc-->, against a full-system spread of 0.08 (Table 4); the arm without phonemes has none. The merge is fine-tuned on "all available training examplars" (Sec. 4.3), Benster et al. on 600 sentences [[1]](#ref-1), so the two merge gains are not label-matched. Verdict: ahead by design, since no earlier brain or silent-speech decoder gave the merging model decoded phonemes (Appendix), but it carries about a tenth of the 2.49-point drop<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted silent speech of cued sentences (ALS) | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme and diphone labels from prompted text | Phoneme labels from the prompted text | – | standard |
| M03 Training and adaptation | GRU, joint diphone/phoneme CTC, 120 epochs; GPT-3.5 fine-tuned | Per-participant GRU with day-specific input layers | – | standard |
| M04 Use-time action | Attempted silent speech, offline | Attempted speech | – | standard |
| M05 Sensors | Intracortical features, ventral premotor cortex (6v) | Intracortical arrays | – | standard |
| M06 Processing and decoding | Diphone CTC output summed to phonemes, GRU | Single-phoneme CTC (2) | PER 14.39%, validation partition, extra pretraining, no LM [[6]](#ref-6) ([later]) | ahead |
| M07 Lexicon and LM | 5-gram + OPT, then GPT-3.5 merge of ten decoders with phonemes | n-gram then LLM rescoring or merging (2) | WER 5.01%, same holdout, 10-seed mean [[2]](#ref-2) ([later]) | ahead |
| M08 Output | Sentence text | Sentence text | – | standard |
| M09 Confirmation | None (offline) | Not applicable offline | – | not applicable |
| M10 Correction | None (offline) | Not applicable offline | – | not applicable |
| M11 Reference construction | Prompted sentence text of the benchmark | Prompted sentence text | – | standard |
| M12 Evaluation | Holdout WER, PER; 5 seeds for own models | Holdout WER, one run per system common | – | standard |
| M13 Device and cost | Hosted GPT-3.5 over ten decoders | Offline compute rarely reported | – | not reported |

## Where the claims outrun the evidence

- Sec. 3 credits the phoneme-aware merge with "8.06% to 5.77%"; Fig. 4 assigns 0.23 points to the phonemes and the rest to merging ten decoders, a design from [[1]](#ref-1)<!--calc-->.
- The Abstract calls 8.93% the leading method; the competition closed on 1 June 2024 with a second-place leaderboard entry at 8.26%, reported in [[4]](#ref-4) [concurrent].
- Sec. 4.3 credits the gain over the baseline to the diphone strategy; training length differs, 120 against 100 epochs, and the diphone runs set an input stride of 14 (App. A.6).
- The loss weight (Table 2) and logit temperature (App. A.6) were chosen on the reported numbers, and no partition is named for phoneme error.
- Sec. 4.4 reads Fig. 3A's context clusters as brain encoding, but segments are aligned with the decoder's own output.

## What the field needs next

- M06: the diphone output on the strongest current monophone recipe, with equal epochs and seeds, on the 1,200-sentence holdout and a second participant.
- M07: the phoneme-input ablation with equal fine-tuning data and seed spreads on both arms.
- M13: latency and cost of the ten-decoder merge against a single decoder.

## Questions for the authors

- On which partition were phoneme error, the loss weight and the logit temperature scored?
- How many sentences fine-tuned GPT-3.5 for DCoND-LIFT, and how were candidates produced for sentences the decoders were trained on?
- What does the monophone baseline reach with 120 epochs and the same input window?

## Appendix: literature search

**M06 intracortical speech sequence decoder output.** Inclusion rule: decoders of the T12 attempted-speech recordings (Brain-to-Text '24 data), versions merged, dated against 2024-11 (prior before 2024-05, [concurrent] to 2025-05); design compared: single-phoneme or character CTC outputs versus context-dependent output units mapped back to phonemes. Counts: slot-filled 7,345 unique studies; pattern match 151 unique studies; the topic table holds 28 included records. Prior: 2 studies, both framewise single-phoneme CTC (2 of 2, confirmed) [[5]](#ref-5), [[1]](#ref-1); context-dependent output units 0 of 2. Absence check over neural text decoders of any recording type (main-text keyword matches for diphone, triphone, biphone, senone, context-dependent phone and phone transition): 35 records, of which 9 records (6 studies) are decoders first public before 2024-05, none with context-dependent output units; Herff et al. state the choice of context-independent phones [[7]](#ref-7). Boundary: brain recordings only, since context-dependent units are older in EMG recognition [[3]](#ref-3). Read for this review: [[7]](#ref-7), [[3]](#ref-3), [[1]](#ref-1), [[4]](#ref-4). Earlier reads of the topic table: [[8]](#ref-8) [concurrent], [[9]](#ref-9) [concurrent], [[10]](#ref-10) [later], [[11]](#ref-11) [later], [[12]](#ref-12), [[5]](#ref-5), [[13]](#ref-13), state of the art [[6]](#ref-6) [later]. Known-item recall: 1.0 (2 of 2 cited T12 decoders).

**M07 brain-to-text benchmark language model.** Inclusion rule: sentence decoders scored on the Brain-to-Text '24 or '25 holdouts, versions merged, dated against 2024-11; design compared: the use-time language stage and what a merging LLM reads (transcriptions only, or with decoded phonemes). Counts: slot-filled 119 unique studies; pattern match 14 unique studies. Prior: 2 studies, n-gram then LLM rescoring or merging (2 of 2, confirmed); LLM merge of several decoders 1 of 2 [[1]](#ref-1); decoded phonemes given to the merging LLM 0 of 2. Across non-acoustic text decoders, Benster et al. is the only earlier LLM merge of several decoders in the topic table of LLM transcript correction. Read: [[1]](#ref-1), [[4]](#ref-4) [concurrent], state of the art [[2]](#ref-2) [later]. Known-item recall for this review: 1.0 (2 of 2); the topic table's earlier run: 0.86.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
2. <a id="ref-2"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *arXiv preprint*, 2026. arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md)
3. <a id="ref-3"></a>Schultz, T., Wand, M. “Modeling coarticulation in EMG-based continuous speech recognition.” *Speech Communication*, 2010, 52(4), 341-353. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
4. <a id="ref-4"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [concurrent] [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
5. <a id="ref-5"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
6. <a id="ref-6"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
7. <a id="ref-7"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: doi-10.3389-fnins.2015.00217](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2015.00217/article.md) [wiki: pmc-4464168-brain2text15](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text15/article.md)
8. <a id="ref-8"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [concurrent] [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
9. <a id="ref-9"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [concurrent] [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
10. <a id="ref-10"></a>Ryoo, A. H., Krishna, N. H., Mao, X., Azabou, M., Dyer, E. L., Perich, M. G., et al. “Generalizable, real-time neural decoding with hybrid state-space models.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025. arXiv:[2506.05320](https://arxiv.org/abs/2506.05320). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-real-time-neural-decoding-with-hybrid-state-space-models) [wiki: arxiv-2506.05320](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.05320/article.md)
11. <a id="ref-11"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
12. <a id="ref-12"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
13. <a id="ref-13"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2411.10657](https://doi.org/10.48550/arXiv.2411.10657). arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). Target. arXiv v1, 16 Nov 2024. [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/intracortical-speech-sequence-decoder-output.csv`](../../components/M06/intracortical-speech-sequence-decoder-output.csv): M06 topic "intracortical-speech-sequence-decoder-output", every candidate paper with its decision (7345 slot-filled, 151 pattern match, usual design in 7, 10 read in full)
- [`components/M07/brain-to-text-benchmark-language-model.csv`](../../components/M07/brain-to-text-benchmark-language-model.csv): M07 topic "brain-to-text-benchmark-language-model", every candidate paper with its decision (119 slot-filled, 14 pattern match, usual design in 4, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
