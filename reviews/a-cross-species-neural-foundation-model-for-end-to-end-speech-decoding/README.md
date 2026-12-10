# A cross-species neural foundation model for end-to-end speech decoding

Zhang, He, Fan, Liu, Yu, Le, Li, Linderman, Duncker, Willett, Mesgarani, Paninski. ICLR 2026 (first public November 2025). [arXiv:2511.21740](https://arxiv.org/abs/2511.21740)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted and imagined speech | Cued speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Phoneme CTC; contrastive loss | Text-derived labels |  | ● Standard (See M06.) |
| M03 Train / calibrate | Label-free pretraining, 366.8 h, human and monkey | Benchmark participant's data only, of 5 | 5 of 5 | ▲ Ahead (6.35% vs 8.00% single model; 7.877% in a later rerun.) |
| M04 Use-time act | Attempted, imagined | Cued attempted speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Utah arrays, 128/256 electrodes | Intracortical arrays |  | ● Standard (Unchanged.) |
| M06 Decoding | Audio-LLM end-to-end path | Phoneme CTC + n-gram LM, of 5 | 4 of 5 | ▼ Behind (15.67% vs 8.00% single model.) |
| M07 Runtime aids | 5-gram + OPT; LLM merger | n-gram LM at use time, of 5 | 4 of 5 | ● Standard (Winner's merging scheme.) |
| M08 Output | Sentence text | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Confirmation step |  | – Not applicable (Offline.) |
| M10 Correction | None | Correction loop |  | – Not applicable (Offline.) |
| M11 Eval reference | Benchmark labels; 50 words | Cued sentence text |  | ● Standard (Test counts missing.) |
| M12 Evaluation | Hidden-label holdouts | Held-out test sentences |  | ● Standard (One value per cell.) |
| M13 Hardware & limits | 0.95 s per sentence | Laboratory |  | ● Standard (Not online; 0.95 s vs 0.24 s cascaded.) |

</details>

## Verdict

At first public the paper's [[1]](#ref-1) single-model cascade scored 6.35% WER on the Brain-to-Text '24 holdout, against 8.00% for the best earlier single model with the same 5-gram plus OPT-rescoring decoder [[2]](#ref-2); a [later] rerun from the released (not the published) encoders gives 7.877% [[3]](#ref-3), so the lead is unconfirmed. Its '25 public 4.06% was passed end to end, 3.606% [[3]](#ref-3) [later]; best merged ensembles: 5.01% ('24) [[4]](#ref-4) [concurrent], its own 1.76% ('25 public, final version). Most of the gain sits in label-free encoder pretraining (M03), which is ahead: 6.35% and the 7.24% without human speech data in pretraining both clear 8.00% by over twice an earlier same-decoder seed spread<!--calc-->, and none of the 5 earlier benchmark decoders pretrains beyond the benchmark participant (Appendix). The language-model stage (M07) is standard. The end-to-end audio-LLM decoder (M06) is behind: 15.67% against 8.00% [[2]](#ref-2). "Cross-species" overstates: monkey data move validation PER by 0.49 to 1.56 points, with no seed repeats<!--calc-->.

## Against the field, component by component

### M03 Training: label-free pretraining on other recordings

**Usual approach:** all 5 earlier benchmark decoders train the encoder on the participant's recordings only [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2) (Appendix); the paper first pretrains on 366.8 hours of human and monkey recordings without labels.
**State of the art:** this paper's 6.35% (2025), the lowest published single-model '24 value; a [later] rerun from released checkpoints gives 7.877% [[3]](#ref-3).

Such pretraining precedes it in motor decoding (NDT, POYO; Sec. 2) and the [concurrent] POSSM [[9]](#ref-9); it is first on benchmark sentences (Appendix). The authors compare with the [concurrent] 7.98% [[10]](#ref-10). DCoND's seed SD of 0.22 over 5 seeds [[8]](#ref-8) implies about 0.31 for a difference of two runs: the 1.65-point lead is five times that, the 0.76-point lead without human speech data in pretraining (7.24%, App. P) 2.4 times<!--calc-->. Limits: the [later] rerun from released encoders sits 0.12 under 8.00% [[3]](#ref-3)<!--calc-->; Table 4 scores validation PER on recordings pretraining may include (App. A.4), and the from-scratch Transformer takes about a third of its 4.28- and 2.52-point gains<!--calc-->, partly "architectural" (Sec. 5.1). A [concurrent] from-scratch Transformer at 8.18% [[10]](#ref-10) suggests architecture alone does not explain the lead. Verdict: ahead, by result on a matched condition.

### M06 Decoding: audio-LLM end-to-end decoder

**Usual approach:** a phoneme CTC encoder decoded with an n-gram language model, 4 of the 5 earlier benchmark decoders; the fifth feeds an LLM end to end [[6]](#ref-6) (Appendix).
**State of the art:** end to end, the [later] MAS-BIT, 6.929% ('24) and 3.606% ('25 public), one model, no external LM (2026) [[3]](#ref-3).

It cuts the earlier end-to-end entry from 24.69% to 15.67% (Table 1), 37% relative<!--calc-->, but the benchmark baseline at 9.76% (Table 1; 9.7% in [[2]](#ref-2)), DCoND at 8.06% [[8]](#ref-8) and 8.00% [[2]](#ref-2) all beat it. A [later] end-to-end decoder on an adapted version of this encoder passes the cascade on '25 public, within 0.58 points on '24 [[3]](#ref-3)<!--calc-->. Verdict: behind the best comparable work [[2]](#ref-2).

### M07 Language model: n-gram decoding with LLM rescoring and merging

**Usual approach:** an n-gram language model, 4 of the 5 earlier benchmark decoders, with LLM rescoring or merging in 3 (Appendix); the paper reuses the 5-gram plus OPT decoder and the '24 winner's LLM merger [[2]](#ref-2).
**State of the art:** 5.01% on '24, 10 seeds merged by an 8B open model ([concurrent], 2026) [[4]](#ref-4).

Its ensemble lead, 5.10% against 5.77% [[2]](#ref-2), rides on the encoder. The '25 ensemble was 2.21% (ten models, GPT-3.5 merger) at first public, 1.76% (29, GPT-4) in the final version. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted and imagined speech | Cued speech | – | standard |
| M02 Training-only supervision | Phoneme CTC; contrastive loss | Text-derived labels | – | standard |
| M03 Training and adaptation | Label-free pretraining, 366.8 h, human and monkey | Benchmark participant's data only, of 5 (5) | 6.35% '24 single model [[1]](#ref-1); 7.877% rerun [[3]](#ref-3) | ahead |
| M04 Use-time action | Attempted, imagined | Cued attempted speech | – | standard |
| M05 Sensors | Utah arrays, 128/256 electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | Audio-LLM end-to-end path | Phoneme CTC + n-gram LM, of 5 (4) | 6.929% '24, 3.606% '25 end to end [[3]](#ref-3) | behind |
| M07 Lexicon and LM | 5-gram + OPT; LLM merger | n-gram LM at use time, of 5 (4) | 5.01% '24 merged ensemble [[4]](#ref-4) | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None | Confirmation step | – | not applicable |
| M10 Correction | None | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels; 50 words | Cued sentence text | – | standard |
| M12 Evaluation | Hidden-label holdouts | Held-out test sentences | – | standard |
| M13 Device and cost | 0.95 s per sentence | Laboratory | – | standard |

## Where the claims outrun the evidence

- "Cross-species" rests on PER gains of 1.56 and 0.49 points, with no seed repeats (Table 4)<!--calc-->; 0.49 is near DCoND's 0.46 PER seed SD [[8]](#ref-8), though the [concurrent] POSSM reports SDs under 0.1 [[9]](#ref-9).
- Sec. 5.1 says label-free cross-subject pretraining "yields larger transfer gains" than supervised; at equal data App. P finds "no substantial performance difference" (Table 9).
- App. P calls removing human speech data from pretraining "no substantial difference", yet T12 WER rises from 6.35% to 7.24% (Table 8), 14% relative and over half the lead over 8.00%<!--calc-->.
- The abstract's 24.69% to 10.22% sets a 10-model ensemble against one model; matched, 15.67% (Table 1).
- Sec. 6 calls end-to-end models "easier to optimize and deploy in real-time applications", yet reports 0.95 s against 0.24 s per sentence and an encoder "unsuitable for online decoding".

## What the field needs next

1. M03: pretraining without scored recordings, over five seeds, with and without monkey data.
2. M07: leaderboards ranking single models apart from ensembles.
3. M06: a causal end-to-end decoder run online against a cascade.

## Questions for the authors

- Will the phoneme-level encoders behind 6.35% and 4.06% be released?
- What are BIT-TFS's holdout WER, and BIT-All's validation PER without T12 and T15 recordings in pretraining?
- Does the 7.24% run exclude all human speech data (App. P) or the fine-tuning datasets (Table 8 caption)?
- How many imagined-speech test trials are there, and what is chance?

## Appendix: literature search

**M03, brain-to-text-benchmark-encoder-pretraining.** Ledger at wiki commit 730b0b4: 7,388 unique studies. Inclusion rule (shared by the three topics): sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 hidden-label holdouts, or the benchmark baseline scored there, first public before 2025-05; reviews, competition descriptions, non-invasive, synthesis-only and analysis papers are excluded, and versions of one study count once. Boundary: the motor-decoding foundation models NDT and POYO (cited in Sec. 2 of [[1]](#ref-1)) and the [concurrent] POSSM [[9]](#ref-9) decode no sentences on this benchmark, so the topics compare designs on one task and test set. Ledger counts: 14 pattern match (unique studies), plus 21 entries matched in the main text only (versions counted separately); 44 candidates, each with a recorded decision. Population: 5 decoders ([[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2)); [[11]](#ref-11) is excluded, as it reports no holdout score (its recordings define the '25 benchmark). Design compared: encoder trained only on the benchmark participant's recordings, or first pretrained on other participants, tasks or species; language-model pretraining does not count. Usual design: participant only, 5 of 5 (confirmed; Feng et al. pretrain their feature extractor on the same participant's labelled data). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8) (prior); [[1]](#ref-1) (this paper); [[10]](#ref-10), [[4]](#ref-4) ([concurrent]); [[3]](#ref-3) ([later]). Known-item recall: 0.86 (6 of 7 seeds).

**M06, brain-to-text-benchmark-decoder.** Inclusion rule and ledger counts as for M03 (14 pattern match, unique studies). Design compared: phoneme CTC encoder decoded with an n-gram language model, or end to end. Usual design: 4 of 5 (confirmed); Feng et al. decode end to end with an LLM. Read in full: [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6) (prior); [[3]](#ref-3) ([later]). Known-item recall: 0.86 (6 of 7 seeds).

**M07, brain-to-text-benchmark-language-model.** Inclusion rule and ledger counts as for M03 (14 pattern match, unique studies). Design compared: the use-time language model. Usual design: n-gram language model, 4 of 5 (confirmed); LLM rescoring or merging in 3 of 5. Read in full: [[2]](#ref-2) (prior); [[4]](#ref-4) ([concurrent]). Known-item recall: 0.86 (6 of 7 seeds).

**Unchanged slots (M01, M02, M04, M05, M08–M13).** No topic audit; the table gives no count. M12: hidden-label holdouts, one value per cell. The paper's arrays: 128 electrodes for T12 and 256 for T15 (Sec. 3.1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5; v1 (2025-11) titled "Decoding inner speech with an end-to-end brain-to-text neural interface" [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
2. <a id="ref-2"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
3. <a id="ref-3"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). arXiv v1 [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
4. <a id="ref-4"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
5. <a id="ref-5"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
6. <a id="ref-6"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
7. <a id="ref-7"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
8. <a id="ref-8"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
9. <a id="ref-9"></a>Ryoo, A. H., Krishna, N. H., Mao, X., Azabou, M., Dyer, E. L., Perich, M. G., et al. “Generalizable, real-time neural decoding with hybrid state-space models.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025. arXiv:[2506.05320](https://arxiv.org/abs/2506.05320). [concurrent] [wiki: arxiv-2506.05320](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.05320/article.md)
10. <a id="ref-10"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [concurrent] [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
11. <a id="ref-11"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)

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
- [`components/M03/brain-to-text-benchmark-encoder-pretraining.csv`](../../components/M03/brain-to-text-benchmark-encoder-pretraining.csv): M03 topic "brain-to-text-benchmark-encoder-pretraining", every candidate paper with its decision (1526 slot-filled, 14 pattern match, usual design in 5, 7 read in full)
- [`components/M03/cross-subject-pooled-training.csv`](../../components/M03/cross-subject-pooled-training.csv): M03 topic "cross-subject-pooled-training", every candidate paper with its decision (1526 slot-filled, 370 pattern match, usual design in 90, 4 read in full)
- [`components/M06/brain-to-text-benchmark-decoder.csv`](../../components/M06/brain-to-text-benchmark-decoder.csv): M06 topic "brain-to-text-benchmark-decoder", every candidate paper with its decision (7345 slot-filled, 19 pattern match, usual design in 15, 7 read in full)
- [`components/M06/phoneme-rnn-ctc-lm-decoding.csv`](../../components/M06/phoneme-rnn-ctc-lm-decoding.csv): M06 topic "phoneme-rnn-ctc-lm-decoding", every candidate paper with its decision (7345 slot-filled, 97 pattern match, usual design in 61, 5 read in full)
- [`components/M07/brain-to-text-benchmark-language-model.csv`](../../components/M07/brain-to-text-benchmark-language-model.csv): M07 topic "brain-to-text-benchmark-language-model", every candidate paper with its decision (119 slot-filled, 14 pattern match, usual design in 4, 2 read in full)
- [`components/M07/large-vocabulary-lm-for-neural-speech.csv`](../../components/M07/large-vocabulary-lm-for-neural-speech.csv): M07 topic "large-vocabulary-lm-for-neural-speech", every candidate paper with its decision (119 slot-filled, 1162 pattern match, usual design in 152, 4 read in full)
- [`components/M12/neural-text-unseen-sentence-test.csv`](../../components/M12/neural-text-unseen-sentence-test.csv): M12 topic "neural-text-unseen-sentence-test", every candidate paper with its decision (6960 slot-filled, 145 pattern match, usual design in 21, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark confirms earlier reports that LaBraM gains nothing on speech EEG; decoders sit far below same-corpus results; test-subject early stopping.
- [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/) (2026). CNN-to-LIF decoder is standard: a 2024 SNN-CNN inner-speech decoder precedes it; 80.13% on the validation subset is not comparable with the 82.6% competition test score; no SNN ablation.
- [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/) (2026). Behind: 26.61% WER is four times the 6.67% holdout baseline on the same recordings; the T15 best-result claim fails, the scoring split is unnamed and the gaze interface is untested.
- [Long-term independent use of an intracortical brain–computer interface for speech and cursor control](../long-term-independent-use-of-an-intracortical-brain-computer-interface-for-speech-and-cursor-control/) (2026). Independent home speech use is a real step but standard (one participant); calibration and the Transformer decoder are standard; accuracy rests on unchecked self-ratings.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
