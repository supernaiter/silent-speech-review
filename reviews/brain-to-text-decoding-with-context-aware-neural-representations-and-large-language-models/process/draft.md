# Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models

Jingyuan Li, Trung Le, Chaofei Fan, Mingfei Chen, Eli Shlizerman. arXiv preprint, 2024. [arXiv:2411.10657](https://arxiv.org/abs/2411.10657)

## Verdict

When it was posted in November 2024, the 5.77% word error rate on the Brain-to-Text '24 holdout was the best result on that benchmark, against 8.93% for the best earlier published system [[1]](#ref-1); today it is passed by 5.01% (mean of ten seeds) [[2]](#ref-2). The diphone output layer (M06) is ahead: with the same recurrent encoder and language models it lowers the five-seed phoneme error rate from 16.63% to 15.44%, and no earlier neural text decoder used context-dependent output units (Appendix). The phoneme-aware language-model merge (M07) is ahead by design but small in effect: decoded phonemes in the merge prompt gain 0.23 points over the same merge without them<!--calc-->. Most of the 2.49-point drop from the single-decoder mean to the final system comes from a fine-tuned GPT-3.5 merging ten decoders, the design of Benster et al., here fine-tuned on more sentences<!--calc-->. The comparison also omits the 8.26% second-place entry of the same competition [[3]](#ref-3) [concurrent].

## Against the field, component by component

### M06 Decoder output: diphone classes marginalized to phonemes

**Usual approach:** Both earlier decoders of these recordings emit single phonemes under a CTC loss [[4]](#ref-4), [[1]](#ref-1) (2 of 2, Appendix); the paper predicts 1,600 diphone classes and sums them to 40 phonemes<!--calc-->. Earlier ECoG phone recognizers chose context-independent phones because context modelling "requires substantially more training data" [[5]](#ref-5).

**State of the art:** 14.39% phoneme error, a pretrained Transformer with single-phoneme CTC and no language model on the validation partition (2025) [[6]](#ref-6) [later]; the paper's 15.34% names no partition, so the 0.95-point gap is not like-for-like<!--calc-->.

Over five seeds with the same GRU, phoneme error falls from 16.63 ± 0.19 to 15.44 ± 0.46 (Table 6), and with an LSTM from 17.49 to 16.08; five-seed word error is 8.39 ± 0.22 against 9.46 for the re-tuned baseline (Tables 1, 4). Every loss weight in Table 2 (8.06 to 8.70) beats 9.46, so weight selection does not create the effect. Its size over a well-tuned monophone recipe is unknown: the diphone model trains 120 epochs against 100 (App. A.6), and a re-tuned monophone GRU in the [concurrent] benchmark report reaches 8.00% [[3]](#ref-3), level with the paper's 8.06%. Verdict: ahead, by a matched result beyond the seed spread across two encoders and by design (Appendix); one participant.

### M07 Language stage: phoneme-aware LLM merge of ten decoders

**Usual approach:** A 5-gram pass followed by LLM rescoring is the default on this benchmark (2 of 2 earlier systems, Appendix); Benster et al. added a fine-tuned GPT-3.5 that merges ten decoders' transcriptions only [[1]](#ref-1). The paper adds each candidate's decoded phonemes and an in-context variant with 25 exemplars.

**State of the art:** 5.01% on the same holdout (2026), a fine-tuned Llama 3.1 8B merging ten seed candidates, mean of ten seeds [[2]](#ref-2) [later]; 0.89 points below the paper's five-seed mean of 5.90%<!--calc-->.

Fig. 4 decomposes the stage: 8.39 with no merge, 6.13 with the merge without phonemes, 5.90 with them. The merge contributes 2.26 points and the phonemes 0.23<!--calc-->, against a spread of 0.08 for the full system (Table 4); the arm without phonemes has no spread. The merge is fine-tuned on "all available training examplars" (Sec. 4.3), Benster et al. on 600 sentences [[1]](#ref-1), so the two merge gains are not label-matched. Verdict: ahead by design, since no earlier system gave the merging model decoded phonemes (Appendix), but it carries about a tenth of the 2.49-point drop<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Participant with ALS attempts to silently speak cued sentences | Cued attempted speech (Brain-to-Text recordings) | – | standard |
| M02 Training-only supervision | Phoneme and diphone labels from prompted text | Phoneme labels from the prompted text | – | standard |
| M03 Training and adaptation | GRU, joint diphone/phoneme CTC, 120 epochs; GPT-3.5 fine-tuned | Per-participant GRU with day-specific input layers | – | standard |
| M04 Use-time action | Attempted silent speech, offline | Attempted speech | – | standard |
| M05 Sensors | Intracortical features, ventral premotor cortex (6v) | Intracortical arrays, Brain-to-Text features | – | standard |
| M06 Processing and decoding | Diphone CTC output summed to phonemes, GRU | Single-phoneme CTC (2) | PER 14.39%, validation partition, no language model [[6]](#ref-6) ([later]) | ahead |
| M07 Lexicon and LM | 5-gram + OPT, then GPT-3.5 merge of ten decoders with phonemes | n-gram then LLM rescoring or merging (2) | WER 5.01%, B2T '24 holdout, mean of 10 seeds [[2]](#ref-2) ([later]) | ahead |
| M08 Output | Sentence text | Sentence text | – | standard |
| M09 Confirmation | None (offline) | Not applicable offline | – | not applicable |
| M10 Correction | None (offline) | Not applicable offline | – | not applicable |
| M11 Reference construction | Prompted sentence text of the benchmark | Prompted sentence text | – | standard |
| M12 Evaluation | Holdout WER, PER; 5 seeds for own models | Holdout WER, one run per system common | – | standard |
| M13 Device and cost | Hosted GPT-3.5 over ten decoders | Offline compute rarely reported | – | not reported |

## Where the claims outrun the evidence

- Sec. 3 credits the phoneme-aware merge with "8.06% to 5.77%"; Fig. 4 assigns 0.23 points to the phonemes and the rest to merging ten decoders, a design from [[1]](#ref-1)<!--calc-->.
- The Abstract calls 8.93% the leading method; the competition closed on 1 June 2024 with a second-place entry at 8.26% [[3]](#ref-3) [concurrent]. The lead stands; the quoted margin is too large.
- Sec. 4.3 credits the gain over the baseline to the diphone strategy; training length differs (App. A.6).
- The loss weight (Table 2) and logit temperature (App. A.6) were chosen on the reported numbers, and no partition is named for phoneme error.
- Sec. 4.4 reads the context clusters of Fig. 3A as brain encoding, but segments are aligned with the decoder's own decoded phonemes.
- Sec. 4.5 offers the in-context variant for response-time limits without any latency figure.

## What the field needs next

- M06: the diphone output on the strongest current monophone recipe, with equal epochs and seeds, on the 1,200-sentence holdout and a second participant.
- M07: the phoneme-input ablation with equal fine-tuning data and seed spreads on both arms.
- M13: latency and cost of the ten-decoder merge against a single decoder, measured for online use.

## Questions for the authors

- On which partition were phoneme error, the loss weight and the logit temperature scored?
- How many sentences fine-tuned GPT-3.5 for DCoND-LIFT, and how were candidates produced for sentences the decoders were trained on?
- What is the seed spread of the merge without phonemes?
- What does the monophone baseline reach with 120 epochs?

## Appendix: literature search

**M06 intracortical speech sequence decoder output.** Inclusion rule: decoders of the T12 attempted-speech recordings (Brain-to-Text '24 data), versions merged, dated against 2024-11 (prior before 2024-05, [concurrent] to 2025-05); design compared: single-phoneme or character CTC outputs versus context-dependent output units mapped back to phonemes. Counts: slot-filled 7,345 unique studies; pattern match 151 unique studies; the topic table holds 28 included records. Prior: 2 studies, both framewise single-phoneme CTC (2 of 2, confirmed) [[4]](#ref-4), [[1]](#ref-1); context-dependent output units 0 of 2. Absence check over neural text decoders of any recording type (main-text keyword matches for diphone, triphone, biphone, senone, context-dependent phone and phone transition): 35 records, of which 9 records (6 studies) are decoders first public before 2024-05, none with context-dependent output units; Herff et al. state the choice of context-independent phones [[5]](#ref-5). Read for this review: [[5]](#ref-5), [[1]](#ref-1), [[3]](#ref-3). Earlier reads of the topic table: [[7]](#ref-7) [concurrent], [[8]](#ref-8) [concurrent], [[9]](#ref-9) [later], [[10]](#ref-10) [later], [[11]](#ref-11), [[4]](#ref-4), [[12]](#ref-12), state of the art [[6]](#ref-6) [later]. Known-item recall: 1.0 (2 of 2 cited T12 decoders).

**M07 brain-to-text benchmark language model.** Inclusion rule: sentence decoders scored on the Brain-to-Text '24 or '25 holdouts, versions merged, dated against 2024-11; design compared: the use-time language stage and what a merging LLM reads (transcriptions only, or with decoded phonemes). Counts: slot-filled 119 unique studies; pattern match 14 unique studies. Prior: 2 studies, n-gram then LLM rescoring or merging (2 of 2, confirmed); LLM merge of several decoders 1 of 2 [[1]](#ref-1); decoded phonemes given to the merging LLM 0 of 2. Across non-acoustic text decoders, Benster et al. is the only earlier LLM merge of several decoders in the topic table of LLM transcript correction. Read: [[1]](#ref-1), [[3]](#ref-3) [concurrent], state of the art [[2]](#ref-2) [later]. Known-item recall for this review: 1.0 (2 of 2); the topic table's earlier run: 0.86.

## References

Numbered by first citation. BibTeX in the same order and keys: [brain-to-text-decoding-with-context-aware-neural-representations-and-large-language-models.bib](brain-to-text-decoding-with-context-aware-neural-representations-and-large-language-models.bib).

1. <a id="ref-1"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
2. <a id="ref-2"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *arXiv preprint*, 2026. arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md)
3. <a id="ref-3"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [concurrent] [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
4. <a id="ref-4"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
5. <a id="ref-5"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: doi-10.3389-fnins.2015.00217](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2015.00217/article.md) [wiki: pmc-4464168-brain2text15](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text15/article.md)
6. <a id="ref-6"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
7. <a id="ref-7"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [concurrent] [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
8. <a id="ref-8"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [concurrent] [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
9. <a id="ref-9"></a>Ryoo, A. H., Krishna, N. H., Mao, X., Azabou, M., Dyer, E. L., Perich, M. G., et al. “Generalizable, real-time neural decoding with hybrid state-space models.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025. arXiv:[2506.05320](https://arxiv.org/abs/2506.05320). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-real-time-neural-decoding-with-hybrid-state-space-models) [wiki: arxiv-2506.05320](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.05320/article.md)
10. <a id="ref-10"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
11. <a id="ref-11"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
12. <a id="ref-12"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2411.10657](https://doi.org/10.48550/arXiv.2411.10657). arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). Target. arXiv v1, 16 Nov 2024. [concurrent] [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
