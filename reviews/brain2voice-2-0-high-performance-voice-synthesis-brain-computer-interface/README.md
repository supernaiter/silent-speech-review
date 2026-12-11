# Brain2voice 2.0: High-performance voice synthesis brain-computer interface

Wairagkar, Srinivasan, Card, Singer-Clark, Hou, Iacobacci, Miller, Hochberg, Brandman, Stavisky. bioRxiv preprint, 2026. [doi:10.64898/2026.06.30.735633](https://doi.org/10.64898/2026.06.30.735633)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences | Cued sentences |  | ● Standard (Same dataset as 2025.) |
| M02 Teacher signal | Phoneme CTC, tokens, own voice | One target, no phoneme loss: 3 of 3 prior |  | ● Standard (Gains within intervals.) |
| M03 Train / calibrate | All but 158 trials; manual tuning | Past sessions only |  | ✕ Not reported (Session timing unstated.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (One participant.) |
| M05 Sensing | 256 electrodes, 4 arrays | Intracortical arrays |  | ● Standard (Same arrays as 2025.) |
| M06 Decoding | Causal Transformer core; extra heads | One output, no extra heads: 3 of 3 prior |  | ▲ Ahead (Core decoder, not heads.) |
| M07 Runtime aids | No language model | None in direct synthesis |  | ● Standard (By design.) |
| M08 Output | LPCNet vocoder | Neural vocoder |  | ● Standard (Same vocoder as 2025.) |
| M09 Confirmation | None | Confirmation |  | – Not applicable (Offline.) |
| M10 Correction | None | Correction |  | – Not applicable (Offline.) |
| M11 Eval reference | Cued text; synthetic targets | Prompt text |  | ● Standard (As in 2025.) |
| M12 Evaluation | Crowd listeners, mean | Listener transcription |  | ● Standard (Ratio unmatched.) |
| M13 Hardware & limits | Offline; 1.47 ms per frame | Closed-loop latency |  | ✕ Not reported (No end-to-end latency.) |

</details>

## Verdict

At first posting the paper [[1]](#ref-1) set a new best for voice synthesized from intracortical signals: naive listeners transcribed one ALS participant's benchmark sentences at 5.24% mean word error rate (median 0%), against a 43.75% median for the same group's closed-loop system on the same participant and dataset [[2]](#ref-2), and no later study in the Appendix population reports a lower error on this benchmark. The direction is beyond doubt; the eightfold factor is not, since on the same 90 benchmark trials it sets an offline, crowd-transcribed mean against an online, in-person median, and the matched re-scoring in the 2026-11 revision puts the factor at about 5 to 7<!--calc-->. The gain is carried by the base causal decoder and its training (ahead): the paper's continuous-only model with the old targets reaches 10.94% (Table A3). The extra heads do not move the number: the token head doubles the error, the phoneme head partly repairs it, and later steps overlap in interval (standard, Table A3)<!--calc-->. The clinical-threshold claim names no threshold.

## Against the field, component by component

### M06 Processing: causal decoder and extra heads

**Usual approach:** Each of the 3 earlier studies that synthesize sentences from intracranial recordings and score them by transcription word error rate (Appendix) decodes one output representation with no auxiliary heads: articulatory then acoustic features [[3]](#ref-3), discrete speech units [[4]](#ref-4), or continuous vocoder features predicted causally every 10 ms [[2]](#ref-2). The paper keeps that causal Transformer and adds three heads and a discriminator.

**State of the art:** This paper, 5.24% mean listener WER (2026). The best earlier value on the same participant and dataset is 43.75% median WER in closed loop [[2]](#ref-2); ECoG systems report 54.4% on 1,024-word sentences (8.20% on a closed 50-phrase set) [[4]](#ref-4) and 58.8% [[5]](#ref-5) on other participants. The [concurrent] Brain2Speech-Net reports 0.472 Whisper WER on another participant [[6]](#ref-6).

In the ablation (Table A3), the continuous head alone with the targets of [[2]](#ref-2) gives 10.94% WER, about a quarter of the earlier median<!--calc-->. Adding the token head raises it to 23.17%, the phoneme head brings it to 13.68%, and the full recipe reaches 8.07% [5.06, 11.57], overlapping the continuous-only interval [7.5, 14.8]. The authors fairly attribute the token-head regression to tuning on the full model (App. A.3), and token output is no better than continuous (5.65% against 5.24%, Table 1). The revision agrees: a single-head model with the same additions reaches 7.40% Whisper WER against 8.04% for the full model, and leave-one-out removals give 11.19% to 11.78%, all within overlapping intervals (v2 Tables A6, A7). Verdict: ahead for the base causal decoder and its training, a step far beyond the intervals that repeats on two evaluation sets (benchmark and video) and two scorers (listeners and Whisper: 8.04% against 51.82%, v2 Table 1); the extra heads and later additions are refinements within the intervals.

### M02 Training targets: phoneme loss and own-voice targets

**Usual approach:** The 3 earlier sentence-synthesis studies (Appendix) train on one acoustic or speech-unit target with no auxiliary phoneme loss; two derive it from reference or synthetic speech [[4]](#ref-4), [[2]](#ref-2). The paper adds a CTC phoneme loss and token targets, and switches to own-voice TTS targets stretched in feature space.

**State of the art:** As for M06: 5.24% (2026) against 43.75% for the best earlier system [[2]](#ref-2).

Cloned own-voice targets were used before [[2]](#ref-2); making them the main target moves 8.07% to 5.24%, with overlapping intervals ([5.06, 11.57] and [2.89, 7.94], Table A3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued sentences | – | standard |
| M02 Training-only supervision | Phoneme CTC, tokens, own voice | One target, no phoneme loss: 3 of 3 prior | 5.24% (this paper); prior 43.75% [[2]](#ref-2) | standard |
| M03 Training and adaptation | All but 158 trials; manual tuning | Past sessions only | – | not reported |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | 256 electrodes, 4 arrays | Intracortical arrays | – | standard |
| M06 Processing and decoding | Causal Transformer core; extra heads | One output, no extra heads: 3 of 3 prior | 5.24% (this paper); prior 43.75% [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | No language model | None in direct synthesis | – | standard |
| M08 Output | LPCNet vocoder | Neural vocoder | – | standard |
| M09 Confirmation | None | Confirmation | – | not applicable |
| M10 Correction | None | Correction | – | not applicable |
| M11 Reference construction | Cued text; synthetic targets | Prompt text | – | standard |
| M12 Evaluation | Crowd listeners, mean | Listener transcription | – | standard |
| M13 Device and cost | Offline; 1.47 ms per frame | Closed-loop latency | – | not reported |

## Where the claims outrun the evidence

- The eightfold factor (Abstract, Sec. 4.1) compares a mean of per-trial medians for offline synthesis, transcribed by crowdsourced listeners (Sec. 3.4.5), with a median over the same 90 benchmark trials synthesized in closed loop and transcribed in person after a familiarization video [[2]](#ref-2). Version 1 gives no matched ratio; the 2026-11 revision re-scores the 2025 output on the same platform at 37.5%, and 23 listeners who heard both gave 33.07% against 6.66% (v2 App. A.5).
- Training data differ: the earlier decoders used data up to one week before each session, about 4,100–8,300 trials [[2]](#ref-2); the new model uses all but 158 of 8,489 trials (Secs. 3.1, 3.4.3), and the paper does not say whether these include sessions after the benchmark trials<!--calc-->. Part of the drop to 10.94% may come from data, not design.
- Acoustic similarity (r 0.93 against 0.83, MCD 0.94 against 2.89 dB, Sec. 4.1; 3.1 dB in the revision) is measured against each system's own, changed target voice (Table 2, Sec. 3.4.1): not the same distance.
- No threshold backs the clinical-viability claim (Abstract); the authors note that offline decoding omits feedback-driven adaptation and that spontaneous speech is untested (Sec. 5).

## What the field needs next

- M03 and M06: retrain both decoders only on sessions before the benchmark trials.
- M06: a single-head model tuned on its own, to measure what the token and phoneme heads add.
- M09 and M10: closed-loop use with a second participant (Sec. 5).

## Questions for the authors

- Do any training sessions postdate the benchmark trials?
- What is the 2025 decoder's mean of per-trial medians on the same trials, the statistic used for 5.24%?

## Appendix: literature search

Collection at commit 730b0b4: 7,388 unique studies.

**M06, sentence-level-neural-voice-synthesis-decoder.** Inclusion rule: decoders that synthesize speech acoustics (vocoder features, spectrograms, speech units or waveforms) from intracranial recordings (ECoG, sEEG, intracortical arrays) made while the person produces sentences (overt, mimed or attempted speech), and score the synthesized audio by word error rate from transcription (naive listeners or ASR). Boundary: heard-speech reconstruction, isolated words or sounds, text decoding read out by TTS, correlation- or MCD-only evaluations, reviews and tools are excluded; versions are merged by real title; prior = first public before 2026-01, [concurrent] = 2026-01 to 2027-01. Ledger counts: M06 slot filled in 7,345 unique studies; 189 candidate entries (136 unique studies by title) from keyword matches on intracranial synthesis terms, each given an include or exclude decision. Included: 3 prior studies [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), the target, and 2 [concurrent] studies, [[6]](#ref-6) and a diffusion-latent decoder evaluated teacher-forced on another intracortical dataset. Excluded (unique studies): 20 reviews, 3 heard-speech studies, 3 others (an intelligibility tool, an encoding study, text decoding read out by TTS), and 104 without a word error rate for synthesized audio. Cited by the target but outside the collection: [[5]](#ref-5) (58.8% WER as given by the target). Usual design (confirmed): one output representation without auxiliary heads, 3 of 3 prior studies; causal frame-wise synthesis 1 of 3. Read in full: [[2]](#ref-2) (best earlier result, deciding prior), [[4]](#ref-4), [[3]](#ref-3) (prior); [[6]](#ref-6) at the matching passage.

**M02, sentence-level-neural-voice-synthesis-supervision.** Inclusion rule and population as for M06. Ledger counts: M02 slot filled in 31 unique studies (sparse); same 136 unique candidates. Usual design (confirmed): a single acoustic or speech-unit target with no auxiliary phoneme loss, 3 of 3 prior studies; target speech recorded from the participant 1 of 3, reference or synthetic speech 2 of 3. Read in full: as for M06.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wairagkar, M., Srinivasan, A., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., et al. “Brain2voice 2.0: High-performance voice synthesis brain-computer interface.” *bioRxiv*, 2026. doi:[10.64898/2026.06.30.735633](https://doi.org/10.64898/2026.06.30.735633). bioRxiv preprint v1 (2026-07-06); revised v2 posted 2026-11-13 [wiki: doi-10.64898-2026.06.30.735633](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.06.30.735633/article.md)
2. <a id="ref-2"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md)
3. <a id="ref-3"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md)
4. <a id="ref-4"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037–1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
5. <a id="ref-5"></a>Littlejohn, K. T., Cho, C. J., Liu, J. R., Silva, A. B., Yu, B., Anderson, V. R., et al. “A streaming brain-to-voice neuroprosthesis to restore naturalistic communication.” *Nature Neuroscience*, 2025, 28(4), 902–912. doi:[10.1038/s41593-025-01905-6](https://doi.org/10.1038/s41593-025-01905-6).
6. <a id="ref-6"></a>Chandra, S. S., Cai, Z., Tsao, Y., King, S., Sisman, B. “Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding.” *arXiv preprint*, 2026. arXiv:[2609.04455](https://arxiv.org/abs/2609.04455). arXiv v2 [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding) [wiki: arxiv-2609.04455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.04455/article.md) [wiki: arxiv-2609-04455-b2snet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-04455-b2snet/article.md) [wiki: arxiv-2609.04455-brain2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.04455-brain2speech/article.md)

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
- [`components/M02/sentence-level-neural-voice-synthesis-supervision.csv`](../../components/M02/sentence-level-neural-voice-synthesis-supervision.csv): M02 topic "sentence-level-neural-voice-synthesis-supervision", every candidate paper with its decision (31 slot-filled, 136 pattern match, usual design in 3, 5 read in full)
- [`components/M06/sentence-level-neural-voice-synthesis-decoder.csv`](../../components/M06/sentence-level-neural-voice-synthesis-decoder.csv): M06 topic "sentence-level-neural-voice-synthesis-decoder", every candidate paper with its decision (7345 slot-filled, 136 pattern match, usual design in 3, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
