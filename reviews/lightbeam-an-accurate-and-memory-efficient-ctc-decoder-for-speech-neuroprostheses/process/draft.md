# LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses

Feghhi, Hu, Hadidi, Kao. Interspeech 2026 (first public March 2026). [doi:10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947) [arXiv:2603.14002](https://arxiv.org/abs/2603.14002)

## Verdict

At first public the paper's [[1]](#ref-1) Brain-to-Text '24 result, 5.01% WER (10-seed mean, seed outputs merged by an 8B LLM), was a new best, 0.76 points under the best prior merged ensemble (5.77% [[2]](#ref-2)) and 0.09 under the [concurrent] 5.10% [[3]](#ref-3), and remains the lowest published '24 value; its '25 public 2.08% was 0.32 points behind the 1.76% the [concurrent] work had posted two weeks earlier [[3]](#ref-3)<!--calc-->. The language-model stage (M07) is ahead: no earlier decoder on these recordings puts an LLM inside the first-pass search (Appendix), and the authors' ablation credits it with 3.00 and 1.95 validation points<!--calc-->. Host memory (M13) is ahead: about 10 GB against 320 GB for the benchmark decoder, at lower WER on the same encoders (Table 1). The beam search (M06) is standard, adapted from ASR [[4]](#ref-4). The strongest confound is in-domain fine-tuning of the LLM, worth 1.72 and 0.90 validation points, more than the test leads over the WFST decoder (0.34, 0.54, 0.25), so the paper does not show that the decoder beats the WFST graph when both use unadapted language models<!--calc-->. The "10 GB" and "state of the art" claims describe different systems; the cost of the ten-encoder system behind the record is not reported (Sec. 4.2).

## Against the field, component by component

### M07 Language model: LLM fused into the first-pass beam search

**Usual approach:** 8 of the 9 earlier text decoders on the Brain-to-Text recordings decode with an n-gram or WFST first pass, 6 of them rescoring or merging its hypotheses afterwards with further language models, mostly LLMs [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6); one decodes end to end [[7]](#ref-7) (Appendix). LightBeam rescores live hypotheses with a fine-tuned Llama 3.2 1B every 1 to 1.25 s inside the search.
**State of the art:** '24: this paper's 5.01% (2026); '25 public: the [concurrent] BIT's 1.76%, 29 encoders merged by fine-tuned GPT-4 (2026) [[3]](#ref-3).

Delayed fusion comes from subword ASR [[8]](#ref-8), as the authors say (Sec. 2); applying it to phoneme CTC output over a 100,000-word lexicon has no precedent among the 9 earlier decoders (Appendix). The deciding evidence is a matched ablation: with the same fine-tuned LLM applied only at the end of the trial, validation WER rises from 14.17% to 17.17% ('24) and from 6.36% to 8.31% ('25), over 10 seeds (Table 3). Against the WFST decoder the test gains shrink to 0.22 to 0.54 points (Tables 1, 2)<!--calc-->, and those sides differ in more than fusion: a 4-gram and a fine-tuned Llama 1B against a 5-gram and an unadapted OPT 6.7B (Secs. 3.3, 3.4). The authors concede a per-participant calibration phase (Sec. 5). Verdict: ahead, by design and by matched ablation.

### M13 Cost: decoder host memory

**Usual approach:** 8 of the 9 earlier decoders report no host memory for the text decoder (Appendix); the one figure, from the same group, is about 60 GB for a 3-gram setup, named as a barrier to on-device use [[9]](#ref-9).
**State of the art:** this paper (2026): 9.4 GB ('24) and 11.6 GB ('25) against 322.9 and 317.8 GB for the re-implemented WFST decoder on the same GRU seeds, at lower WER (Table 1).

That is 34 and 27 times less, and 6 times less than the 3-gram setup, itself about 4 points worse than the 5-gram decoder [[9]](#ref-9)<!--calc-->. Verdict: ahead, by result on a matched condition. Speed moves the other way: mean RTF 0.14 against 0.05 ('24) and 0.06 against 0.01 ('25) on an RTX 5090, as the authors concede (Secs. 4.1, 5), and all timing is offline replay (App. H).

### M06 Decoding: beam search without a WFST graph

**Usual approach:** phoneme CTC output searched over a lexicon and n-gram graph, 8 of 9 earlier decoders (Appendix), mostly the benchmark's Kaldi decoder [[10]](#ref-10).
**State of the art:** the same search on the GPU, FlexCTC (2025) [[4]](#ref-4), which the paper adapts (Sec. 3.4).

Its lexicon table and homophone sub-beams carry the memory result; pronunciation variants add no accuracy (Table 3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC labels | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | Per-participant encoders | Per-participant training | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | Utah arrays, 128/256 electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | GPU beam search, no WFST | Lexicon + n-gram graph search | FlexCTC [[4]](#ref-4) | standard |
| M07 Lexicon and LM | LLM fused into the first pass | Second pass after n-gram, of 9 (6) | 5.01% '24 (this paper); 1.76% '25 public [[3]](#ref-3) | ahead |
| M08 Output | Sentence text with punctuation | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels | Cued sentence text | – | standard |
| M12 Evaluation | 10 seeds, paired t-tests | Held-out test sentences | – | standard |
| M13 Device and cost | About 10 GB host RAM | Decoder memory not reported, of 9 (8) | 9.4 GB, 9.37% WER (this paper) | ahead |

## Where the claims outrun the evidence

- "Establishing a new SOTA relative to published results" (Sec. 4.2) is tested on '25 against BIT's first-version 2.21%; the revision public since 28 February 2026 reports 1.76% on '25 public [[3]](#ref-3).
- On '24 the 0.09-point lead tests a 10-seed mean against one merged submission of unknown spread [[3]](#ref-3), below the earlier single-model seed SEM of 0.22 [[9]](#ref-9)<!--calc-->: a tie.
- Sec. 3.4.2 fine-tunes the LLM on "the combined training and validation sentences"; App. F says training sentences only, and gives 1 epoch against 3 in Table A6. If Sec. 3.4.2 holds, the validation ablations of Table 3 score an LLM that has read the validation sentences.

## What the field needs next

1. M07: LightBeam and the WFST decoder with the same language models, both fine-tuned or both unadapted.
2. M13: memory and latency of the whole system, encoder ensemble and merger included, on bedside hardware.
3. M07: an online test, since revisions at each fusion step change what the user sees (the "jitter" of Sec. 5).

## Questions for the authors

- Were the validation sentences in the LLM fine-tuning set (Sec. 3.4.2) or not (App. F)?
- Do any B2T '24 test sentences appear among the '25 training or validation sentences used for fine-tuning, both drawn from Switchboard (App. A)?
- What WER does LightBeam reach with an unadapted Llama 3.2 1B on the test sets?
- How much memory and time does the system behind 5.01% and 2.08% need?

## Appendix: literature search

**M07, brain-to-text-benchmark-use-time-language-model.** Topic table (index commit 730b0b4), 7,388 unique studies scanned; counts: 119 slot-filled, 19 pattern match (unique studies); every candidate has a recorded decision. Inclusion rule for this review: text decoders (sentence output) from the intracortical attempted-speech recordings of the Brain-to-Text participants (T12, the '24 data; T15, the '25 data), any decoder design, online or offline; voice synthesis, cursor control, handwriting decoders and reviews excluded; versions once; prior = first public before 2025-09, [concurrent] 2025-09 to 2026-09. Card 2024 and Feng 2024, cited by the target, are added as known items. Population: 9 prior decoders, each labelled from its text: [[10]](#ref-10), [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6), [[11]](#ref-11), [[2]](#ref-2), [[12]](#ref-12), [[13]](#ref-13), [[9]](#ref-9); 13 [concurrent] studies and 2 of unresolved date are excluded from the prior count<!--calc-->; a handwriting decoder from the same lab is excluded. Design compared: where the language model enters at use time. Counts (confirmed): n-gram or WFST first pass with further language-model rescoring or LLM merging only after it, 6 of 9; n-gram first pass alone, 2 of 9; end-to-end LLM, 1 of 9; LLM inside the first-pass search, 0 of 9. Read in full: [[2]](#ref-2), [[9]](#ref-9) (prior); [[3]](#ref-3) ([concurrent]). Known-item recall of the keyword search: 0.71 (5 of 7 decoders cited by the target); 0.88 over this topic's earlier seed set.

**M13, brain-to-text-decoder-memory-footprint.** Inclusion rule and population as for M07; counts: 6,075 slot-filled, 19 pattern match (unique studies). Design compared: whether the decoder's host memory is reported. Counts (confirmed): not reported, 8 of 9; reported, 1 of 9 (about 60 GB, 3-gram setup) [[9]](#ref-9). Read in full: [[9]](#ref-9), [[2]](#ref-2) (prior). Known-item recall: 0.71.

**Unchanged slots (M01–M05, M08–M12).** No topic audit; the table gives no count. M12: 10 encoder seeds with paired t-tests on the hidden test sets.

## References

Numbered by first citation. BibTeX in the same order and keys: [lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses.bib](lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses.bib).

1. <a id="ref-1"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). arXiv v1; Interspeech version with the same results [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
2. <a id="ref-2"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
3. <a id="ref-3"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5; v1 (2025-11) titled "Decoding inner speech with an end-to-end brain-to-text neural interface"; '25 public 2.21% in v1, 1.76% from v3 (2026-02-28) [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
4. <a id="ref-4"></a>Grigoryan, L., Bataev, V., Karpov, N., Andrusenko, A., Lavrukhin, V., Ginsburg, B. “FlexCTC: GPU-powered CTC beam decoding with advanced contextual abilities.” *arXiv preprint*, 2025. arXiv:[2508.07315](https://arxiv.org/abs/2508.07315).
5. <a id="ref-5"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
6. <a id="ref-6"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
7. <a id="ref-7"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
8. <a id="ref-8"></a>Hori, T., Kocour, M., Haider, A., McDermott, E., Zhuang, X. “Delayed fusion: Integrating large language models into first-pass decoding in end-to-end speech recognition.” *arXiv preprint*, 2025. arXiv:[2501.09258](https://arxiv.org/abs/2501.09258).
9. <a id="ref-9"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). arXiv v2 (2025-11) for the merged-ensemble result [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
10. <a id="ref-10"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). bioRxiv January 2023 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
11. <a id="ref-11"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
12. <a id="ref-12"></a>Lamprou, Z., Moshfeghi, Y. “On creating a brain-to-text decoder.” *arXiv preprint*, 2025. arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
13. <a id="ref-13"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
