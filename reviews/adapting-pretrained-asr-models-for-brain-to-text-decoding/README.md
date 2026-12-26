# Adapting Pretrained ASR Models for Brain-to-Text Decoding
Joseph T. Costello, Prateeksunder C. Pinchi and Matthew S. Willsey · arXiv, 2026 · [arXiv:2612.37829](https://arxiv.org/abs/2612.37829)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attempted speech | – |  | ● Standard (Experimental condition.) |
| M02 Teacher signal | Synthetic speech word embeddings and phoneme labels at training | – |  | ● Standard (Synthetic audio supplies supervision. Its isolated contribution remains uncertain.) |
| M03 Train / calibrate | Participant-specific fine-tuning of pretrained ASR | – |  | ● Standard (Separate training for each participant leaves transfer open.) |
| M04 Use-time act | Attempted speech from intracortical features | – |  | ● Standard (Experimental condition.) |
| M05 Sensing | Intracortical arrays | – |  | ● Standard (Experimental condition.) |
| M06 Decoding | Linear patch embedding, pretrained encoder and text decoder | Neural encoder from scratch with phoneme CTC and external language model | 7 of 10 | ● Standard (Earlier direct generation already used speech pretraining.) |
| M07 Runtime aids | Beam search with optional CTC and neural-conditioned rescoring | Generative merging of decoder outputs | 5 of 11 | ● Standard (Within-list improvement with a neural scorer. No matched external ranking.) |
| M08 Output | Text tokens and candidate sentences | – |  | ● Standard (Experimental condition.) |
| M09 Confirmation | No user confirmation evaluated | – |  | – Not applicable (Experimental condition.) |
| M10 Correction | No interactive correction evaluated | – |  | – Not applicable (Experimental condition.) |
| M11 Eval reference | Prompted sentence transcripts; held-out trials | – |  | ● Standard (Experimental condition.) |
| M12 Evaluation | WER, sentence accuracy and word perplexity; one example scaling split | – |  | ● Standard (Experimental condition.) |
| M13 Hardware & limits | Intracortical arrays; compute and deployment not established | – |  | ● Standard (Experimental condition.) |

</details>

## Verdict

At publication and today, the concurrent MAS-BIT result of 3.606% on the 2025 public test leaves the ranking of Costello’s T15 validation results open [[1]](#ref-1), [[2]](#ref-2). On that validation split, scoring the cascade’s sentences with a neural decoder cuts word error from 7.1% to 5.4% [[2]](#ref-2). Earlier systems already generated text directly from cortical activity [[3]](#ref-3), [[4]](#ref-4). The more useful question is whether a decoder can recover information that a cascade loses when it reduces a recording to a list of possible sentences. The gain justifies testing that mechanism, but a scorer with better language preferences or calibration could also improve selection.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** Seven of ten earlier benchmark studies trained an encoder from scratch on neural data and used phoneme CTC with an external language model. Costello and colleagues instead adapt a speech recognizer to neural inputs [[2]](#ref-2).
**State of the art:** The relevant precedent is architectural. BrainWhisperer already combined a pretrained speech recognizer with direct generation in 2026 [[3]](#ref-3). BIT took another route through pretrained neural representations [[4]](#ref-4). Costello adds a contrastive objective using audio synthesized from the transcript alongside a phoneme loss [[2]](#ref-2). That supplies a pronunciation target even when the participant produces no usable audio.

With 90% of the training split, direct decoding on public validation yields 6.7% word error for T15 and 13.5% for T12 against 7.1% and 17.6% for the cascade [[2]](#ref-2). The larger separation occurs for T12, where both systems make more errors. The models were trained separately for each participant [[2]](#ref-2). This comparison shows that the direction of the difference survives a change of speaker and training set. It says little about how much calibration a new user could avoid.

### M07 Lexicon and language model

**Usual approach:** In a historical sample of eleven benchmark studies, a common strategy in five was to merge outputs from multiple decoders with a generative language model. Here a scorer can consult the recording while evaluating individual hypotheses [[2]](#ref-2).
**State of the art:** In 2026 the concurrent MAS-BIT study reported 3.606% word error on the 2025 benchmark test without external language-model rescoring [[1]](#ref-1). This is a useful comparison for deployment, but it leaves the value of rescoring a fixed candidate list open.

On T15 validation, the stronger of two text scorers reaches 6.3% on the single cascade’s candidates, while combining it with the neural scorer reaches 5.2% [[2]](#ref-2). With five cascaded decoders the starting error is also 5.2%, but this time text rescoring yields 4.7%, neural rescoring 4.2% and their combination 3.8% [[2]](#ref-2). The gain persists with a stronger candidate list. A candidate that better fits the recording can displace one that reads more naturally. That explanation predicts a cost when the scorer receives a different trial from the same person.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech | – | – | standard |
| M02 Training-only supervision | Synthetic speech word embeddings and phoneme labels at training | – | – | standard |
| M03 Training and adaptation | Participant-specific fine-tuning of pretrained ASR | – | – | standard |
| M04 Use-time action | Attempted speech from intracortical features | – | – | standard |
| M05 Sensors | Intracortical arrays | – | – | standard |
| M06 Processing and decoding | Linear patch embedding, pretrained encoder and text decoder | Neural encoder from scratch with phoneme CTC and external language model (7) | Architectural precedent [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Beam search with optional CTC and neural-conditioned rescoring | Generative merging of decoder outputs (5) | Concurrent benchmark [[1]](#ref-1) | standard |
| M08 Output | Text tokens and candidate sentences | – | – | standard |
| M09 Confirmation | No user confirmation evaluated | – | – | not applicable |
| M10 Correction | No interactive correction evaluated | – | – | not applicable |
| M11 Reference construction | Prompted sentence transcripts; held-out trials | – | – | standard |
| M12 Evaluation | WER, sentence accuracy and word perplexity; one example scaling split | – | – | standard |
| M13 Device and cost | Intracortical arrays; compute and deployment not established | – | – | standard |

## Where the claims outrun the evidence

The tuned result of 5.08% on validation and 5.67% on test for T15 comes from a different training regime [[2]](#ref-2). The authors report that the training fraction rises from 90% to 100% and the input window changes from fourteen bins to four [[2]](#ref-2). Reading the tuned result as a window ablation would credit the shorter window with a gain that access to more trials could also explain.

The candidate list puts a ceiling on what selection can fix. With up to 100 alternatives per trial, the best attainable error depends on which transcripts survived the first pass [[2]](#ref-2). When every candidate misses the same word, the error survives any reordering.

## What the field needs next

- M06. Cross the two input windows with both training fractions. Keep the evaluation trials and search budget fixed and report paired errors for each speaker.
- M07. Freeze the candidate lists and compare text alone, the correct recording and a length-matched recording from another trial. Report the lowest attainable word error on each list alongside the selected score.

## Questions for the authors

How often does neural rescoring rescue an uncommon word when the text scorer prefers a more frequent one? How often does it reverse a correct choice?

## Appendix: literature search

### pretrained-speech-model-in-brain-to-text-benchmark-decoder

Inclusion rule: intracortical attempted-speech sentence decoding on T12 or T15. Among 7,345 slot-filled studies, 19 were pattern matches. Seven of ten historical comparisons used neural training from scratch with phoneme CTC and an external language model. Historical known-item recall was 0.36. Full texts: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[1]](#ref-1).

### brain-to-text-n-best-rescoring-model

Inclusion rule: sentence text output on the same benchmark, excluding synthesis and cursor control. Of 119 slot-filled studies, 19 were pattern matches. Five of eleven historical studies merged decoder outputs. Historical known-item recall was 0.88. Full texts: [[2]](#ref-2), [[4]](#ref-4), [[1]](#ref-1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A Multi-Agent System for End-to-End BraIn-to-Text Decoding.” *arXiv*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
2. <a id="ref-2"></a>Costello, J. T., Pinchi, P. C., Willsey, M. S. “Adapting Pretrained ASR Models for Brain-to-Text Decoding.” *arXiv*, 2026. arXiv:[2612.37829](https://arxiv.org/abs/2612.37829). [concurrent]
3. <a id="ref-3"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding.” *arXiv*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding)
4. <a id="ref-4"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *ICLR*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding)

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
- [`components/M06/pretrained-speech-model-in-brain-to-text-benchmark-decoder.csv`](../../components/M06/pretrained-speech-model-in-brain-to-text-benchmark-decoder.csv): M06 topic "pretrained-speech-model-in-brain-to-text-benchmark-decoder", every candidate paper with its decision (7345 slot-filled, 19 pattern match, usual design in 7, 7 read in full)
- [`components/M07/brain-to-text-n-best-rescoring-model.csv`](../../components/M07/brain-to-text-n-best-rescoring-model.csv): M07 topic "brain-to-text-n-best-rescoring-model", every candidate paper with its decision (119 slot-filled, 19 pattern match, usual design in 5, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Barycentric Prototype Learning for Multilingual EEG Speech Decoding](../barycentric-prototype-learning-for-multilingual-eeg-speech-decoding/) (2026). The readout accepts new labels without target fitting. Adapted heads score higher, but BTS gives the largest gain over a random shortlist if all labels are eligible.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
