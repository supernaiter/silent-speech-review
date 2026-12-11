# BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding

Boccato, Olak, Ferrante. arXiv preprint, 2026. [arXiv:2603.13321](https://arxiv.org/abs/2603.13321)

## Verdict

At first public the cross-dataset model's 8.7% WER on the Brain-to-Text '25 competition split [[1]](#ref-1) was the lowest for one model with no external language model, 2.36 points under the [concurrent] BIT single model (11.06%) but above BIT's 29-seed ensemble merged by GPT-4 (7.76%), both posted in November 2025 [[2]](#ref-2); today the [later] MAS-BIT reaches 3.606% public and 3.892% private with neither [[3]](#ref-3)<!--calc-->. The decoder (M06) is ahead as a first demonstration at this accuracy: earlier end-to-end decoders on these recordings stood at 24.69% [[4]](#ref-4) and 30.97% [[5]](#ref-5), though Whisper decoding of neural signals precedes it in MEG [[6]](#ref-6) and neither precedent is cited. Pooled cross-dataset training (M03) is standard: its gain is not label-matched, part of the added data comes from the test participant, and the same authors posted joint Willett and Card training five days earlier [[7]](#ref-7). The phoneme path trails the [concurrent] BIT cascades by 1.1 points or more (5.2% against 4.06% for one model, 1.76% merged) [[2]](#ref-2)<!--calc-->. The ablations said to confirm each component show no numbers (p. 2), so windowed attention and the month/day projections carry no measured effect.

## Against the field, component by component

### M06 Decoding: a pretrained Whisper encoder-decoder on neural tokens

**Usual approach:** 6 of the 9 earlier text decoders on the T12 and T15 recordings train an encoder from scratch with phoneme CTC and an external n-gram or WFST language model [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10); one decodes with a pretrained text language model [[4]](#ref-4), one fine-tunes wav2vec 2.0 with character CTC [[5]](#ref-5), one discarded its speech-model results [[11]](#ref-11). None of the 9 uses a pretrained speech-recognition encoder-decoder that writes text (Appendix); BrainWhisperer keeps Whisper's decoder with LoRA (App. A.3).
**State of the art:** with no external model, the [later] MAS-BIT (2026) at 3.606% ('25 public) [[3]](#ref-3), 5.1 points below the paper's 8.7%<!--calc-->; with any decoder, BIT's merged cascade (2025) at 1.76% [[2]](#ref-2).

The gap to earlier end-to-end decoders is not a participant effect: the benchmark RNN baseline is 9.76% on T12 and 6.67% on T15, a ratio of 1.46, against 2.84 for 24.69% over 8.7% [[2]](#ref-2)<!--calc-->. Against the label-matched [concurrent] BIT single model (T15 labels plus unlabelled pretraining), the Card-only model leads by 0.86 points (10.2% against 11.06%), one run each<!--calc-->. The result repeats over two splits and two training sets of one participant: 9.8% and 8.9% on test, 10.2% and 8.7% on the competition split (Table 1). Verdict: ahead, as the first single model below 10% WER on these recordings without an external language model (Appendix); the design itself has precedents, MEG fed into a modified Whisper with a frozen decoder [[6]](#ref-6) and wav2vec 2.0 transferred to T12 [[5]](#ref-5).

The encoder description is inconsistent: the abstract puts the phoneme head at layer 3, Methods at layer 5 of 6 with windowing in the first three, App. A.2 windows every layer up to the head; window width and projection rank are not given.

### M03 Training: month/day projections and pooled datasets

**Usual approach:** all 9 earlier decoders on these recordings train one model per participant with day-specific input layers [[8]](#ref-8), [[9]](#ref-9); none pools labels across participants (Appendix). Pooling with a per-subject input layer is established in M/EEG decoding [[12]](#ref-12).
**State of the art:** the same authors' [concurrent] joint decoder (2026) lowers Willett WER from 17.4% to 14.5% with Card matched [[7]](#ref-7).

The cross-dataset gain is uneven: competition WER falls from 10.2% to 8.7% end to end and from 5.9% to 5.2% with the 5-gram, test 5-gram WER stays at 5.4%, and PER rises from 8.6% to 9.5% (Table 1). The arms are not label-matched: about 18,000 training trials (p. 2) is at least 1.64 times the 10,948 sentences of the whole '25 dataset [[2]](#ref-2)<!--calc-->. The Kunz set adds 712 sentences from T15 itself [[2]](#ref-2), re-recorded from the same participants [[7]](#ref-7), so the "different subjects" of App. C holds only in part. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC; text-token cross-entropy, two-phase step | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | Month/day low-rank projections; pooled Card, Willett, Kunz | One model per participant, 9 prior (9) | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | 256-channel Utah arrays | Intracortical arrays | – | standard |
| M06 Processing and decoding | Pretrained Whisper encoder-decoder, windowed attention, phoneme head | Scratch encoder + n-gram/WFST, 9 prior (6) | 3.606% '25 public, no external LM [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | WFST + 5-gram rescoring, or none | External n-gram/WFST language model | 1.76% '25 public, merged cascade [[2]](#ref-2) | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels | Cued sentence text | – | standard |
| M12 Evaluation | Test and competition split, one run each | Held-out test sentences | – | standard |
| M13 Device and cost | Offline; under 2 GB end-to-end path | Laboratory | – | standard |

## Where the claims outrun the evidence

- "The best E2E decoding performance ever reached" and "for the first time" below 10% (p. 2) hold only for one model with no external model; Table 1 omits BIT's 7.76% ensemble [[2]](#ref-2) (Appendix).
- "Matches or outperforms prior state-of-the-art decoders" (p. 1) excludes the phoneme path, which the authors place about one point behind BIT (p. 2).
- "Unprecedented generalization" and "remains unexplored" (p. 1) ignore the authors' own joint-training paper [[7]](#ref-7) (Appendix).
- The latency comparison (under 2 GB and 50 ms against 300 GB and 750 ms, p. 2) sets two pipelines against each other with no hardware named.
- Fig. 1 says the end-to-end branch uses beam search; Methods says greedy generation (p. 2).

## What the field needs next

1. M03: Card-only and pooled models with the same number of labelled T15 trials, with and without the Kunz T15 sentences.
2. M06: several seeds per model on both competition subsets, since the lead over one BIT model is under one point.
3. M13: both paths timed on one named device, against a cascade with a small language model.

## Questions for the authors

- Is the competition score from the public or the private subset?
- Where do the RNN 16.0% and BIT 12.2% end-to-end rows of Table 1 come from?
- Which Whisper checkpoint, head layer, window width and rank were used?
- What are the ablation numbers, and were any Kunz T15 trials recorded in Card test sessions?

## Appendix: literature search

One population serves both topics: sentence text decoders from the intracortical attempted-speech recordings of participants T12 (Brain-to-Text '24) and T15 (Brain-to-Text '25). Prior means first public before 2025-09; [concurrent] 2025-09 to 2026-09; [later] after 2026-09 (target arXiv v1, 2026-03).

**M06, pretrained-speech-model-in-brain-to-text-benchmark-decoder.** Inclusion rule: sentence text decoders from intracortical attempted-speech recordings of T12 or T15, any decoder, online or offline; voice synthesis, cursor control, handwriting, inner-speech-only decoders and reviews are excluded; versions count once. Ledger counts: 7,345 slot-filled unique studies; 19 pattern match (unique studies), 6 excluded; 9 more added as known items or from citations; 26 included with the target: 9 prior, 14 [concurrent], 1 [later], 1 date unresolved. Usual design among the 9 prior (confirmed, one label per study): encoder from scratch with phoneme CTC and an external n-gram or WFST model 6; pretrained text language model as decoder 1; pretrained speech-recognition encoder with CTC 1; speech-model encoders with results discarded 1; pretrained speech-recognition encoder-decoder writing text 0. Novelty check, any signal: text search for Whisper, wav2vec 2.0 or HuBERT named with neural signals, 181 further matches; a random sample of 30 read at the matching passage, 2 with a pretrained speech-recognition model decoding neural signals [[6]](#ref-6), [[5]](#ref-5). Read in full: [[3]](#ref-3), [[2]](#ref-2) (state of the art); [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[11]](#ref-11) (prior). Known-item recall of the ledger pattern: 0.36 (4 of 11); 16 of the 25 included found by it (0.64).

**M03, multi-participant-training-on-brain-to-text-benchmark.** Inclusion rule: the same population; design compared: one model on labels pooled across participants (participant, session or day input layers) against one model per participant; fine-tuning from another participant counts as pooled. Ledger counts: 1,526 slot-filled unique studies; 19 pattern match (unique studies); 26 included, 9 prior. Usual design: one model per participant, 9 of 9 prior (confirmed); pooled labels 0 of 9; text search of the 9 prior papers for pooling terms: 2 matches, neither pooled. [Concurrent] pooled or cross-participant designs: [[7]](#ref-7), [[2]](#ref-2). Read in full: [[7]](#ref-7) (state of the art; same authors), [[12]](#ref-12), [[2]](#ref-2) (prior). Known-item recall of the ledger pattern: 0.18 (2 of 11).

**Unchanged slots.** M01, M02, M04, M05 and M07 to M13 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding.bib](brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding.bib).

1. <a id="ref-1"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding.” *arXiv preprint*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). arXiv v1 [wiki: arxiv-2603.13321](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.13321/article.md)
2. <a id="ref-2"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5; v1 (2025-11) titled "Decoding inner speech with an end-to-end brain-to-text neural interface" [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
3. <a id="ref-3"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). arXiv v1 [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
4. <a id="ref-4"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
5. <a id="ref-5"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.09459](https://doi.org/10.48550/arXiv.2501.09459). arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
6. <a id="ref-6"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode neural signal as speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
7. <a id="ref-7"></a>Boccato, T., Olak, M., Ferrante, M. “Cross-subject decoding of human neural data for speech brain computer interfaces.” *bioRxiv*, 2026. doi:[10.64898/2026.02.27.708564](https://doi.org/10.64898/2026.02.27.708564). same authors; posted 2026-02-27 [concurrent] [wiki: doi-10.64898-2026.02.27.708564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.02.27.708564/article.md) [wiki: doi-10.1088-1741-2552.ae8576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552.ae8576/article.md)
8. <a id="ref-8"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
9. <a id="ref-9"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
10. <a id="ref-10"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
11. <a id="ref-11"></a>Lamprou, Z., Moshfeghi, Y. “On creating a brain-to-text decoder.” *arXiv preprint*, 2025. arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
12. <a id="ref-12"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
