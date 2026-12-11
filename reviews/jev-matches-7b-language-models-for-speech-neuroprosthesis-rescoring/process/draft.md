# Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring

Cinà. arXiv preprint, 2026. [arXiv:2609.33538](https://arxiv.org/abs/2609.33538)

## Verdict

On identical 100-best lists for 978 held-out T15 sentences, Jev's 7.46% word error at the published decoder weight (6.93% re-tuned) is level with the reference rescorer OPT-6.7b at 7.80% (7.20%) [[1]](#ref-1), [[2]](#ref-2), paired 95% intervals including zero (Table 2); no other study reports on this split (Appendix), and full T15 systems now reach a 10-seed mean of 2.36% on the hidden '25 private holdout with another decoder [[3]](#ref-3) [concurrent]. The language-model component (M07) is standard: reading the whole list in one call is the design of 5 of 11 prior benchmark studies [[4]](#ref-4), [[5]](#ref-5); the typed output is new but only matches, on one participant. Deployment (M13) is ahead: no prior benchmark study prices or times the language stage (Appendix); this one does, with a mixed answer, $0.069 per thousand sentences but 282 ms against 27 ms median (Table 4). The strongest overreach is "matches": the 0.20-point margin was fixed after the results (Sec. 4), and at the published setting neither 7B rescorer separates from no rescoring (Holm p = 0.070, Table 1).

## Against the field, component by component

### M07 Language model: one typed call instead of per-candidate scoring

**Usual approach:** after the n-gram pass, 5 of 11 prior benchmark studies give the whole list to one model, hosted GPT-3.5 or GPT-4 in 4 [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7) and a local Llama 3.1 8B in 1 [[8]](#ref-8); 3 score each candidate with a local open model, the reference design [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5) (Appendix). Jev returns a distribution over labels, interpolated with the decoder's score (Sec. 3).
**State of the art:** on these lists only the paper's own arms exist (Appendix): OPT-6.7b 7.80% and 7.20%, Jev 7.46% and 6.93% (Table 1). LightBeam (2026) reaches 2.36% on the '25 private holdout with LLM merging of 10 seed candidates [[3]](#ref-3) [concurrent], sharing neither decoder nor test set.

The claim that general language models handle the list shape badly (Sec. 1) is shown only for open models of 421M to 7B parameters (Table 3, Sec. 4); the closest prior is not cited: LISA gave hosted GPT-3.5 the top 10 beams and lowered silent-EMG validation word error from 20.6% to 18.0%, and a fine-tuned version led Brain-to-Text '24 at 8.9%, against 9.8% for the previous leader [[4]](#ref-4). LISA also shows what the typed format prevents: 3% of answers broke the format, and keeping them pushed word error above 30% [[4]](#ref-4). A closed-set output with one probability per candidate appears in 0 of 11 prior studies (Appendix). Alone, Jev picks the exact sentence in 67.9% of lists, the decoder's top candidate in 68.0% (Table 3); the gain comes from interpolation and the 26.6% of departures from label A that hit the truth. Verdict: standard, because the effect is level with OPT-6.7b on one participant, and the authors' pre-registered T12 replication meets the margin in two of four comparisons [[9]](#ref-9) [concurrent].

### M13 Deployment: price and latency of the rescoring stage

**Usual approach:** none of the 10 prior benchmark studies with text reports the language stage in money or per-call time (Appendix); Feghhi et al. report encoder memory and FLOPs only [[8]](#ref-8), and LISA names ensemble compute and drifting API results without measuring them [[4]](#ref-4).
**State of the art:** no work prices the stage; [concurrent] LightBeam (2026) cuts the first-pass decoder of this pipeline from about 320 GB to about 10 GB of RAM [[3]](#ref-3).

The paper gives $0.069 per thousand sentences and a median 62 ms at the provider (Table 4, Sec. 5.3). The comparison arm is a dedicated on-demand cloud L40S at $1.82 per hour ($43.68 per day, Table 4), so both arms are rented servers; no quantised 7B on user-owned hardware is measured. Latency is about ten times the local median<!--calc-->; the authors concede the privacy and network dependence (Sec. 5.4). Verdict: ahead, as the first stage-level price and latency accounting, measured from two client sites (Finland and London, Sec. 4); it supports "cheaper than renting a GPU at one user's volume", not "faster" or "on the user's side".

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (T15) | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC labels (released network) | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | No training; rescorers untuned | Per-participant decoder training | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | 256 intracortical electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | Released RNN, 3-gram WFST, 100-best | Phoneme RNN with n-gram WFST | – | standard |
| M07 Lexicon and LM | One typed call to a hosted model | Whole list read in one call, of 11 prior (5) | – | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels; own 419/978 split | Cued sentence text | – | standard |
| M12 Evaluation | Paired bootstrap, Holm; post hoc margin | Corpus WER with intervals | – | standard |
| M13 Device and cost | Price and latency of the stage reported | No price or latency for the language stage, of 10 prior (10) | – | ahead |

## Where the claims outrun the evidence

- "Ahead in all four comparisons" (abstract) describes point estimates; one reaches p < 0.05 and fails correction (adjusted p = 0.076, Sec. 5.1), as the authors note. At the published setting the post hoc margin is 69% of OPT-6.7b's own non-significant gain (0.20 of 0.29 points, Table 1)<!--calc-->; only the re-tuned protocol, where it is 22% of a 0.89-point gain<!--calc-->, is informative.
- Sec. 5.2 says the open models' answers track label position, yet they put 28% to 35% of answers on label A against 72% for Jev (Table 3); their departures are wrong (0.2% to 2.4% truth), which fits poor discrimination as well as position bias; no shuffled-order control is run on this decoder (Sec. 2).
- Training-text overlap is 107 test sentences, not 83 (Sec. 5.4), by the authors' own correction, which changes no conclusion [[9]](#ref-9).

## What the field needs next

1. M07: an open typed-decision model of known size fine-tuned on n-best lists (the authors' next step, Sec. 6), with shuffled candidate order, against per-candidate OPT-6.7b on T12, T15 and the Brain-to-Text '25 hidden holdout [[3]](#ref-3).
2. M13: both arms on the same footing, a quantised 7B on user-owned hardware against the hosted call, with first-pass memory included.

## Questions for the authors

- How much RAM does the 3-gram WFST first pass need, and where would it run for a user?
- With candidates shuffled, how often does Jev choose the decoder's top candidate?
- What is the equivalence result with a margin fixed in advance as a fraction of the 7B rescorer's gain?

## Appendix: literature search

7,388 unique studies indexed. One population serves both topics: text decoders from the Brain-to-Text benchmark recordings (T12, '24 data; T15, '25 data). Counts: 19 keyword matches (unique studies); 25 included after known items were added and versions merged by title (11 prior, 12 [concurrent], 1 date unresolved, the target); 17 of the 25 found by the keyword pattern. Excluded: voice synthesis, cursor control, a handwriting decoder of another participant, EEG and fMRI decoders, inner-speech recordings, error-signal analyses, reviews. Prior means first public before 2026-03; [concurrent] means 2026-03 to 2027-03. Designs are labelled per study; a study counts under every design it names. Known-item recall of the keyword pattern: 0.88 (7 of 8 known items).

**M07, brain-to-text-n-best-rescoring-model.** Inclusion rule: the population above; design compared: the model applied after the n-gram first pass and how it reads the candidates. Counts: 119 slot-filled unique studies; 19 keyword matches (unique studies). Among the 11 prior studies (8 classified): one model reading the whole list 5 (hosted GPT-3.5 or GPT-4 4, local Llama 3.1 8B 1); per-candidate local open model 3; LLM as end-to-end decoder 1; n-gram only 1; unclassified 3 (offline language model not named; language stage not described; text unavailable). Typed decision with one probability per candidate interpolated with the first-pass score: 0 of 11. No study in the population reports on the target's cached lists or its 419/978 split. Known-item recall: 0.88. Read: [[3]](#ref-3) (state of the art); [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5), [[8]](#ref-8), [[7]](#ref-7), [[2]](#ref-2) (prior).

**M13, brain-to-text-language-stage-cost-and-latency.** Inclusion rule: the same population; design compared: the language stage reported in money, memory or per-call latency (measured), main text. Counts: 6,075 slot-filled unique studies; 19 keyword matches (unique studies); 817 further papers pairing a cost or latency term with a language-model term, of which those naming the benchmark recordings were merged into the population above. Among the 11 prior: no money cost and no per-call latency for the language stage 10 of 10 available as text (encoder compute only 1, qualitative remark 1); 1 not available as text. Known-item recall: 0.88. Read: [[3]](#ref-3) (state of the art); [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8) (prior).

**Unchanged slots.** M01 to M06 and M08 to M12 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [jev-matches-7b-language-models-for-speech-neuroprosthesis-rescoring.bib](jev-matches-7b-language-models-for-speech-neuroprosthesis-rescoring.bib).

1. <a id="ref-1"></a>Cinà, G. “Jev matches 7B language models for speech-neuroprosthesis rescoring.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.33538](https://doi.org/10.48550/arXiv.2609.33538). arXiv:[2609.33538](https://arxiv.org/abs/2609.33538). arXiv v1 [wiki: arxiv-2609-33538-jevres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-33538-jevres/article.md) [wiki: arxiv-2609.33538](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.33538/article.md)
2. <a id="ref-2"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
3. <a id="ref-3"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026, 861-865. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
6. <a id="ref-6"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
7. <a id="ref-7"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
8. <a id="ref-8"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
9. <a id="ref-9"></a>Cinà, G. “Language-model rescoring for a speech neuroprosthesis: code, cached data and later versions (README and T12 pre-registration).” *GitHub repository gabrycina/how-much-language-model*, 2026. <https://github.com/gabrycina/how-much-language-model> authors' repository, accessed 2026-12-11 [concurrent]
