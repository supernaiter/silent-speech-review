# Confidence-Ordering Reversal under Contextual Priors in Neural Decoding

Xinyu Zhang, Sichao Liu. arXiv preprint (cs.AI), 2026. [arXiv:2610.08229](https://arxiv.org/abs/2610.08229)

## Verdict

On heard-speech segment retrieval from MEG-MASC, the local decoder reaches 44.42% top-1 among 1,464 candidates (Table 1), level with the best earlier context-free result of 41.3% among 1,363 segments; on MOUS it is below that reference (21.72% among 825 versus 36.8% among 1,270), and these earlier figures remain the matched reference today [[1]](#ref-1). The 58.82% after fusion rests on a within-sentence history prior that the earlier result did not use, so it is not a matched gain. The paper [[2]](#ref-2) changes one component, the output (M08): candidate sets gated by an estimator that reads the pre-fusion local scores and the prior's own scores, ahead of the three earlier confidence-gated neural decoders, which read one fused or single score (Appendix). Most of that gain comes from the local scores, not the prior (Table 2b). The contextual prior (M07) is standard additive fusion, and the history prior is the same group's [concurrent] sentence-context bias [[3]](#ref-3). The fusion-weight "causal intervention" mostly confirms the arithmetic of the authors' own bound.

## Against the field, component by component

### M08 Output: confidence-gated candidate sets

**Usual approach:** language-assisted neural decoders that withhold or commit output read one confidence value: a threshold on the fused language-model and EEG posterior in 2 of 3 earlier studies [[4]](#ref-4), [[5]](#ref-5), a threshold on one retrieval score stream in the third [[6]](#ref-6) (Appendix). The paper keeps local, fused and prior scores apart and trains an estimator on all three to emit one candidate or a larger set.

**State of the art:** no earlier work reports emission at fixed coverage for neural speech retrieval (Appendix); the closest design is the [concurrent] co-control work (2026), which keeps intracortical decoder uncertainty apart from the language-model prior [[7]](#ref-7), on another task and without set output.

Ahead by design, repeated across three local decoders with five estimator seeds each (Sec. 3.4). At matched 92.24% coverage, emission rises by 17.8 points over the fused margin<!--calc-->. Decoder-score features (two pre-fusion local scores plus six fused) already reach 72.5 ± 0.5% (Table 2b), 15.8 of those points<!--calc-->; prior features add 2.0<!--calc-->. Six fused features alone reach 66.6 ± 0.7%. Prior features matter where errors start deep: at initial ranks 21–50 they lift coverage from 36.4% to 50.8% (Appendix I.3). The closing claim of the abstract holds, but its weight rests on the local evidence.

### M07 Use-time prior: shallow fusion with a history or language-model prior

**Usual approach:** earlier non-invasive language decoders add a pretrained neural language model at use time; 75 of 238 earlier studies name one, 4 describe a weighted score fusion (Appendix). The paper uses ASR shallow fusion [[8]](#ref-8) with a history-aggregation prior and Qwen3-4B-Base priors (Sec. 3.3).

**State of the art:** the same group's [concurrent] context bias (2026) raises R@1 from 44% to 52% on Gwilliams and from 22% to 29% on MOUS [[3]](#ref-3); here the history prior gives 44.42% to 58.82% and 21.72% to 29.98% (Table 1).

Standard. The pool holds 1,464 candidates from 123 sentences (Appendix B), about 12 per sentence<!--calc-->, and 95.7% of top-1 errors select the wrong sentence [[3]](#ref-3), so this prior mainly identifies the sentence within a closed pool. The deployable word-level prior, with decoded history, adds 1.25 points at its selected weight (Table 13).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Contrastive training to frozen wav2vec2 features | Contrastive alignment to speech features | – | standard |
| M02 Training-only supervision | Matched audio segment, in-batch negatives | Paired audio targets | – | standard |
| M03 Training and adaptation | Participant layer; weight and thresholds set on validation | Participant layer, shared model | – | standard |
| M04 Use-time action | Passive listening (English, Dutch) | Passive listening | – | standard |
| M05 Sensors | 208/272-channel MEG, 3-s windows | Whole-head MEG or EEG | – | standard |
| M06 Processing and decoding | Retrieval decoder; 44.42% top-1 (MEG-MASC) | Contrastive retrieval | 41.3% top-1, 1,363 segments [[1]](#ref-1) (2023) | standard |
| M07 Lexicon and LM | Shallow fusion of history or Qwen3-4B prior | Pretrained language model; of 238 (75) | – | standard |
| M08 Output | Sets gated by estimator on local, fused, prior scores | One fused or single score; of 3 (3) | – | ahead |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | Offline repair labels only | None offline | – | not applicable |
| M11 Reference construction | Stimulus split; participants shared | Held-out segments, seen participants | – | standard |
| M12 Evaluation | Rank-conditioned AUROC; participant bootstrap | Top-1/top-10 accuracy | – | standard |
| M13 Device and cost | Offline study | Offline | – | not applicable |

## Where the claims outrun the evidence

- The "causal intervention" (Sec. 4.3) varies the fusion weight with all scores fixed. A repair must close a deficit bounded by that weight times the prior's score range (Eq. 9), so a larger weight must let repairs start deeper; R90 rising from 3.0 to 9.3 (Tables 9–10) confirms the bound rather than a property of the neural data. The authors state that the bound is sufficient, not necessary (Appendix F.3).
- "A weight chosen for accuracy does not settle confidence" rests on the teacher-forced word prior, which reads the true preceding words (Table 12); the free-running prior has no positively ordered group at its selected weight (Table 13). The authors concede this limit (Discussion).
- ASR work showed earlier that shallow fusion can degrade confidence, which the paper credits (Sec. 2); what is new is the rank-conditioned form, shown on both datasets (Table 4).
- Selective output is tested on MEG-MASC only, with one prior (Sec. 3.3).

## What the field needs next

- M08: separate local and prior evidence in a generative brain-to-text decoder, compared with co-control uncertainty [[7]](#ref-7), reporting emission at fixed coverage.
- M07: priors tested on sentences outside the candidate pool, with the sentence-oracle bound beside each gain.
- M11: participant-held-out splits.
- M13: a fixed-set speller in which users act on flagged outputs, as the authors propose (Discussion).

## Questions for the authors

- How many validation windows select the fusion weight and set thresholds?
- Are any test participants absent from training?
- How many MOUS test windows enter Table 4, and is same-audio overlap removed there?
- Why is the MOUS local decoder 15.1 points below the earlier 36.8%<!--calc-->?
- What seed fixes the bootstrap resamples?

## Appendix: literature search

Topic M08, neural-decoder-confidence-gated-output. Inclusion rule: language or communication decoders driven by a neural recording (EEG, MEG, ECoG, intracortical, fMRI, fNIRS) that accept, withhold, stop or expand their output according to a confidence or uncertainty score of the decoded content; thresholds that only detect speech events or set a class decision, statistical or artefact thresholds, motor, perception and neurofeedback tasks, reviews, measure proposals and future-work mentions are excluded; versions merged; works in the target's reference list are screened by the same rule. Candidates: 171 records (index matches, pattern match tier, 6 unique studies; 160 further records from main-text keyword matches; 2 cited works without source text); slot filled for the output component in 3,268 unique studies. Included: 10 unique studies; prior (before 2026-04) 4, [concurrent] 4, date unresolved 2. Prior designs, 3 classified: threshold on the fused posterior 2, threshold on one score stream 1, confidence from separately retained neural and prior scores 0; one cited 2026 EEG study (Kim et al.) has no source text and is not classified. [Concurrent]: separately retained neural uncertainty 1 of 4. Usual design: one fused or single score, 3 of 3 (confirmed). Read at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7). Known-item recall: 1.0 (4 of 4).

Topic M07, noninvasive-language-decoding-lm-prior. Inclusion rule: language, text or semantic decoding studies with a non-invasive recording (fMRI, fNIRS, MEG or scalp EEG); the design compared is the use-time language prior. Index matches: 335 unique studies (pattern match tier; slot filled 119); usual design over all years: pretrained neural language model, 112 of 335. Before 2026-04: 238 unique studies (79 date unresolved); main-text keyword matches, upper bound: pretrained neural language model 75, n-gram model 28, weighted score fusion 4. Read at the matching passage: [[3]](#ref-3) ([concurrent], same group). Standing reference: [[1]](#ref-1), Table A.1.

## References

Numbered by first citation. BibTeX in the same order and keys: [confidence-ordering-reversal-under-contextual-priors-in-neural-decoding.bib](confidence-ordering-reversal-under-contextual-priors-in-neural-decoding.bib).

1. <a id="ref-1"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; standing reference (Table A.1, Table 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
2. <a id="ref-2"></a>Zhang, X., Liu, S. “Confidence-Ordering Reversal under Contextual Priors in Neural Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.08229](https://doi.org/10.48550/arXiv.2610.08229). arXiv:[2610.08229](https://arxiv.org/abs/2610.08229). Target. arXiv v1, 6 Oct 2026. [concurrent] [wiki: arxiv-2610-08229-priors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610-08229-priors/article.md) [wiki: arxiv-2610.08229](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.08229/article.md)
3. <a id="ref-3"></a>Zhang, X., Liu, S., Lu, R., Woolgar, A., Wang, L. “What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.24524](https://doi.org/10.48550/arXiv.2605.24524). arXiv:[2605.24524](https://arxiv.org/abs/2605.24524). Concurrent; same group; group-context bias for M07. [concurrent] [wiki: arxiv-2605.24524-srcattr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524-srcattr/article.md) [wiki: arxiv-2605.24524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524/article.md)
4. <a id="ref-4"></a>Oken, B. S., Orhan, U., Roark, B., Erdogmus, D., Fowler, A., Mooney, A., et al. “Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome.” *Neurorehabilitation and Neural Repair*, 2014, 28(4), 387-394. doi:[10.1177/1545968313516867](https://doi.org/10.1177/1545968313516867). Prior; deciding prior for M08. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome) [wiki: pmc-3989447-rsvpkbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3989447-rsvpkbci/article.md)
5. <a id="ref-5"></a>Chandravadia, N., Pendekanti, S., Roberts, D., Tran, R., Panchavati, S., Arnold, C., et al. “Comparing P300 flashing paradigms in online typing with language models.” *PLOS ONE*, 2025, 20(2), e0303390. doi:[10.1371/journal.pone.0303390](https://doi.org/10.1371/journal.pone.0303390). Prior; deciding prior for M08. [wiki: pmc-11790102-p300lm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11790102-p300lm/article.md)
6. <a id="ref-6"></a>Li, J., Chen, J., Shen, F., Yang, J., Li, J., Yuan, Z., et al. “Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2601.20447](https://doi.org/10.48550/arXiv.2601.20447). arXiv:[2601.20447](https://arxiv.org/abs/2601.20447). Prior; deciding prior for M08. [wiki: arxiv-2601.20447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20447/article.md)
7. <a id="ref-7"></a>Huang, J., Narasimha, S. M., Patel, A. N., Sristi, R. D., Mishne, G., Gilja, V. “Probabilistic Co-Control in Brain-Computer Interfaces: Uncertainty as a Control Signal in Brain-to-Text Decoding.” *bioRxiv*, 2026. doi:[10.64898/2026.04.02.715749](https://doi.org/10.64898/2026.04.02.715749). Concurrent; closest design for M08. [concurrent] [wiki: doi-10.64898-2026.04.02.715749-cocontrol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.04.02.715749-cocontrol/article.md)
8. <a id="ref-8"></a>Kannan, A., Wu, Y., Nguyen, P., Sainath, T. N., Chen, Z., Prabhavalkar, R. “An analysis of incorporating an external language model into a sequence-to-sequence model.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018. arXiv:[1712.01996](https://arxiv.org/abs/1712.01996). Prior; shallow fusion as used by the target (cited in the target, Sec. 3.1).
