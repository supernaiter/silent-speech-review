# A cross-species neural foundation model for end-to-end speech decoding

Zhang, He, Fan, Liu, Yu, Le, Li, Linderman, Duncker, Willett, Mesgarani, Paninski. ICLR 2026 (first public November 2025). [arXiv:2511.21740](https://arxiv.org/abs/2511.21740)

## Verdict

At first public the paper's [[1]](#ref-1) single-model cascade scored 6.35% WER on the Brain-to-Text '24 holdout, against 8.00% for the best earlier single model with the same 5-gram plus OPT-rescoring decoder [[2]](#ref-2), and it is still the lowest single-model '24 figure; on '25 public its 4.06% was later passed by an end-to-end decoder on its encoder, 3.606% [[3]](#ref-3) [later], and the best merged ensembles are 5.01% ('24) [[4]](#ref-4) and its own 1.76%. The gain sits in the label-free encoder pretraining (M03), which is ahead: with the same labels it cuts validation PER by 2.87 and 1.75 points against the same Transformer trained from scratch (Table 4)<!--calc-->, and none of the 5 earlier benchmark decoders pretrains beyond the benchmark participant (Appendix). The cascade and seed merging (M07) are standard. The end-to-end audio-LLM decoder (M06) is behind: 15.67% as a single model, against 6.35% for the cascade on the same encoder. "Cross-species" overstates: monkey data move validation PER by 0.49 to 1.56 points, one run per cell<!--calc-->.

## Against the field, component by component

### M03 Training: label-free pretraining on other recordings

**Usual approach:** all 5 earlier Brain-to-Text '24 decoders train the encoder on the benchmark participant alone [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2) (Appendix); the paper first pretrains on 366.8 hours of human and monkey recordings without labels.
**State of the art:** this paper's 6.35% (2025) is still the lowest single-model '24 value; the [concurrent] time-masked Transformer reaches 8.18 ± 0.22% over 10 seeds with the same decoder [[9]](#ref-9).

On the same holdout, decoder and single model, 6.35% beats 8.00% and the '24 winner's single RNN, about 8.09% [[2]](#ref-2), by 21% relative, over twice the seed spread implied by the [concurrent] 0.22-point standard error [[9]](#ref-9)<!--calc-->. It belongs to pretraining: with identical labels the from-scratch Transformer gains 1.41 and 0.77 PER points over the RNN, pretraining 2.87 and 1.75 more (Table 4)<!--calc-->. Pretraining may see the unlabeled holdout recordings (Appendix A.4); without the participants' own recordings the cascade scores 7.24% (Table 8a), 0.76 points below 8.00%<!--calc-->. Verdict: ahead, by result on a matched condition.

### M06 Decoding: audio-LLM end-to-end decoder

**Usual approach:** a separate decode step after the encoder, 61 of 96 decoders with a recorded design (Appendix); the one earlier end-to-end benchmark entry feeds an LLM [[6]](#ref-6).
**State of the art:** end to end, the [later] MAS-BIT at 6.929% ('24) and 3.606% ('25 public), one model, no external language model (2026) [[3]](#ref-3).

It cuts the earlier end-to-end entry from 24.69% to 15.67% (Table 1), 37% relative<!--calc-->, but the baseline RNN [[5]](#ref-5) at 9.76%, the DCoND single RNN [[8]](#ref-8) at about 8.09% and the best single model at 8.00% [[2]](#ref-2) all beat it on the same holdout; the authors concede the gap (Sec. 5.1). MAS-BIT later beats the cascade on '25 public [[3]](#ref-3), so the shortfall is this decoder's, not end-to-end decoding's. Verdict: behind the best comparable work [[2]](#ref-2).

### M07 Language model: rescoring and LLM merging

**Usual approach:** LLM rescoring of n-gram hypotheses, 152 of 1,162 language-model studies (Appendix); the cascade reuses the benchmark's decoder (Appendix D) and the ensembles the '24 winner's fine-tuned LLM merger [[2]](#ref-2) over 10 or 29 seeds (Appendix H).
**State of the art:** 5.01% on '24, 10 seeds merged by an 8B open model ([concurrent], 2026) [[4]](#ref-4).

Its ensemble lead, 5.10% against 5.77% [[2]](#ref-2), rides on the encoder; the '25 ensemble was 2.21% from ten models at first public and 1.76% from 29 later, two systems under one name. Verdict: standard.

### M12 Evaluation: hidden-label holdouts

**Usual approach:** 21 of 145 neural text-decoding studies name a sentence-disjoint test (Appendix); the paper uses hidden-label holdouts, one run per cell.
**State of the art:** 10 seeds with mean ± SEM on the same holdouts ([concurrent], 2025) [[9]](#ref-9).

One run per cell leaves the 1.65-point lead intact<!--calc--> but not the 0.49-point monkey gain at T15 (Table 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted and imagined speech | Cued speech | – | standard |
| M02 Training-only supervision | Phoneme CTC; contrastive loss | Text-derived labels | – | standard |
| M03 Training and adaptation | Label-free pretraining, 366.8 h, human and monkey | Benchmark participant's data only, of 5 (5) | 6.35% '24 single model [[1]](#ref-1) | ahead |
| M04 Use-time action | Attempted, imagined | Cued attempted speech | – | standard |
| M05 Sensors | Utah arrays, 128/256 electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | Audio-LLM end-to-end path | Separate decode step, of 96 (61) | 6.929% '24, 3.606% '25 end to end [[3]](#ref-3) | behind |
| M07 Lexicon and LM | 5-gram + OPT; LLM merger | LLM rescoring, of 1,162 (152) | 5.01% '24 merged ensemble [[4]](#ref-4) | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None | Confirmation step | – | not applicable |
| M10 Correction | None | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels; 50 words | Cued sentence text | – | standard |
| M12 Evaluation | Hidden-label holdouts | Sentence-disjoint test, of 145 (21) | 10 seeds, mean ± SEM [[9]](#ref-9) | standard |
| M13 Device and cost | 0.95 s per sentence | Laboratory | – | standard |

## Where the claims outrun the evidence

- The title's "cross-species" rests on PER gains of 0.49 to 1.56 points, one run each (Table 4)<!--calc-->; the authors credit human data (Sec. 6); with equal T12 data, label-free and supervised cross-task pretraining tie, 12.67% against 12.53% (Table 9).
- The abstract's 24.69% to 10.22% sets a 10-model ensemble (Appendix H) against a single entry; matched, 15.67% (Table 1).
- Imagined speech is a 50-word task with no chance baseline or test count (Fig. 2).
- End-to-end decoding takes 0.95 s per sentence against 0.24 s cascaded, with a bidirectional encoder (Sec. 6).

## What the field needs next

1. M03: pretraining without any holdout recordings, over five or more seeds, with and without monkey data at a fixed human-data budget.
2. M12: leaderboards that rank single models apart from merged ensembles and record whether holdout recordings entered pretraining.
3. M06: a causal end-to-end decoder run online against a single-model cascade.

## Questions for the authors

- How many imagined-speech test trials are there, and what is chance on the 50-word set?
- Which participant does each Table 8b row report, and why does removing the fine-tuning data from pretraining lower end-to-end WER (15.67% to 15.34%)?

## Appendix: literature search

Ledger at wiki commit 730b0b4: 7,388 unique studies.

**M03, brain-to-text-benchmark-encoder-pretraining.** Inclusion rule: sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 hidden-label holdouts or their benchmark splits, counted by first-public date; the design compared is whether the encoder is trained only on the benchmark participant's recordings or first pretrained on recordings from other participants, tasks or species; reviews, competition descriptions without a decoder, non-invasive and synthesis-only papers are excluded, versions of one study count once, and pretraining of the language model alone does not count. Ledger counts: 1,526 slot-filled unique studies; 14 pattern match (unique studies) plus 21 entries matched in the main text only. Population before 2025-05: 5 decoders ([[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2)); usual design: encoder trained on the benchmark participant's recordings only, 5 of 5 (confirmed; Feng et al. pretrain their feature extractor on the same participant's labelled data). Keyword matches for pretraining on other data: 9 studies, none a decoder first public before 2025-05. Read in full: [[2]](#ref-2) (prior), [[6]](#ref-6) (prior), [[9]](#ref-9) ([concurrent]), [[4]](#ref-4) ([concurrent]). Known-item recall: 0.86 (6 of 7 seeds).

**M06, phoneme-rnn-ctc-lm-decoding.** Inclusion rule: neural or articulatory speech decoders that emit phoneme or character probabilities with a recurrent or CTC-trained network and convert them to words with an n-gram or neural language model; sEMG, EEG, ECoG and intracortical, online or offline; closed-set word classifiers and direct audio synthesis are excluded. Ledger counts: 7,345 slot-filled unique studies; 97 pattern match (unique studies). Usual design: separate decode step, 61 of the 96 pattern-match studies with a slot-filled design (slot-filled). Read in full: [[10]](#ref-10) (online state of the art), [[6]](#ref-6) (prior), [[11]](#ref-11) ([concurrent]). Known-item recall, this review's 21 brain-to-text seeds: 0.24 (5 of 21); the topic table's earlier seed set: 0.5 (1 of 2).

**M07, large-vocabulary-lm-for-neural-speech.** Inclusion rule: neural speech decoders that constrain output with a vocabulary of at least 1,000 words through an n-gram or neural language model at use time; 50-word or command sets count as small vocabulary; LLM rescoring counts. Ledger counts: 119 slot-filled unique studies (sparse slot); 1,162 pattern match (unique studies). Usual design: LLM rescoring 152, n-gram LM 134 (pattern match). Read in full: [[10]](#ref-10) (online state of the art). Known-item recall, this review's 21 brain-to-text seeds: 0.62 (13 of 21); the topic table's earlier seed set: 1.0 (2 of 2).

**M12, neural-text-unseen-sentence-test.** Inclusion rule: neural text decoders; the design compared is whether WER is measured on sentences absent from training (sentence-disjoint) or on repeats of training sentences; a paper counts under each protocol its text names. Ledger counts: 6,960 slot-filled unique studies; 145 pattern match (unique studies). Usual design: sentence-disjoint test 21, repeated training sentences 10 (pattern match). Read in full: [[5]](#ref-5) (online state of the art). Known-item recall, this review's 21 brain-to-text seeds: 0.76 (16 of 21); the topic table's earlier seed set: 0.8 (4 of 5).

**Unchanged slots (M01, M02, M04, M05, M08–M11, M13).** No topic audit; the table gives no count. The paper's arrays: 128 electrodes for T12 and 256 for T15 (Sec. 3.1).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding.bib](a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding.bib).

1. <a id="ref-1"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5; v1 (2025-11) titled "Decoding inner speech with an end-to-end brain-to-text neural interface" [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
2. <a id="ref-2"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
3. <a id="ref-3"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). arXiv v1 [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
4. <a id="ref-4"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
5. <a id="ref-5"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
6. <a id="ref-6"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
7. <a id="ref-7"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
8. <a id="ref-8"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
9. <a id="ref-9"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [concurrent] [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
10. <a id="ref-10"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
11. <a id="ref-11"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding.” *arXiv*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). [concurrent] [wiki: arxiv-2603.13321](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.13321/article.md)
