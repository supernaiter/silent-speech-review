# UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition

Fu, J., Chen, H., Guo, W., Zhang, Z., Li, K., Gao, P. · arXiv preprint · 2026 · [arXiv:2607.06892](https://arxiv.org/abs/2607.06892)

## Verdict

On AVCocktail, UBG-Net [[1]](#ref-1) reports 21.9% WER with active-speaker segmentation (36.1% on fixed 10 s chunks, 17.4% with gold segments), the best result on this set when it appeared and still today, against 22.6%, 39.2% and 18.2% for the system it extends [[2]](#ref-2); on LRS2 with up to two interferers its average is 3.9% against 4.1%. It changes one component, processing and decoding: a Bayesian fusion gate reading learned per-frame audio and visual variances, and a vote over five sampled transcripts; as a system this is ahead, and none of 231 earlier AVSR decoders feeds learned feature variance into a gate (Appendix). A Bayesian posterior over an audio-visual fusion gate [[3]](#ref-3) and fusion driven by estimated feature uncertainty [[4]](#ref-4), [[5]](#ref-5) came earlier and are not cited. The strongest confound: UBG-Net gets a second training stage with decoder adapters and five decoding passes and the baseline neither, so the gain is not shown to come from uncertainty modelling. The claimed "complementary nature" of the two uncertainty types (§4.2) rests on ablation gaps of 0.2 to 0.5 points outside fixed chunks, and the ten-run means (footnote 3) carry no spread (Table 2)<!--calc-->.

## Against the field, component by component

### M06 Processing: a Bayesian gate fed by learned feature variance

**Usual approach:** 226 of 231 earlier AVSR decoders fuse the two streams deterministically, with no uncertainty estimate; 5 drive fusion with estimated uncertainty, including uncertainty compensation in multi-stream HMMs [[4]](#ref-4), a variational posterior over a visual gate, its mean used at test [[3]](#ref-3), and token-level uncertainty-aware fusion [[5]](#ref-5) (Appendix). UBG-Net feeds learned per-frame means and variances of both streams into a Bayesian gate (§2.1); a [concurrent] system learns them in a bottleneck without a gate [[6]](#ref-6).

**State of the art:** This paper's (2026) 21.9%, 36.1% and 17.4% WER is the best AVCocktail result to date; the best before it, 22.6%, 39.2% and 18.2%, came from the same recipe without the gate (2025) [[2]](#ref-2), 3.1%, 7.9% and 4.4% relative gains<!--calc-->.

Training data are matched (Stage 1 repeats the baseline protocol, §3.2), but Stage 2 trains DoRA decoder adapters for 40,000 steps with the new modules, and no row trains the adapters without the gate. Without the epistemic or the aleatoric part, fixed-chunk WER is 37.8% or 37.6%: about half of the 3.1-point gain survives either removal (Table 2)<!--calc-->. Unlike Liu et al. [[3]](#ref-3), the paper has no non-Bayesian gate row. The soft voice-activity explanation (§4.1) has no gate statistic on silent faces, 53.7% of fixed-chunk time (§3.1). Verdict: ahead on result in all three segmentations and the LRS2 average; the attribution to uncertainty is not shown.

### M06 Decoding: voting over sampled transcripts

**Usual approach:** 227 of 231 earlier AVSR decoders output one beam-search transcript per model; 4 combine separate systems with ROVER, for example five MISP 2022 systems fused to 31.21% eval cpCER [[7]](#ref-7); none samples one model at test (Appendix). DUHV votes on five sampled transcripts and breaks ties by beam log-probability (§2.2).

**State of the art:** No other AVSR system votes over samples of one model (Appendix). The closest result (2026, [concurrent], same institution) combines diverse systems with ROVER on MCoRec, 32.44% to 31.40% speaker WER [[8]](#ref-8), 3.2% relative<!--calc-->, the same order as UBG-Net's whole gain.

DUHV beats best-score selection (22.4%, 37.5%, 17.7%) and voting without the tie-break (22.2%, 37.8%, 17.8%) by 0.3 to 0.5 points outside fixed chunks (Table 2)<!--calc-->. Where all five transcripts differ, the rule reduces to best-score selection, and how often a majority exists is not reported. The baseline decodes once; the same-model comparison (K = 0 against K = 5, Fig. 2) is only plotted. Verdict: part of the ahead package; alone, it is majority voting over samples of one model.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video (LRS2, VoxCeleb2, AVYT) | Voiced speech video | – | standard |
| M02 Training-only supervision | Transcripts; baseline silent-face recipe in Stage 1 | Paired transcripts | – | standard |
| M03 Training and adaptation | Stage 1 baseline fine-tuning; Stage 2 frozen backbone, DoRA adapters, KL terms | Full fine-tuning of a pre-trained encoder | – | standard |
| M04 Use-time action | Overt conversational speech | Overt speech plus video | – | standard |
| M05 Sensors | Face video plus one audio channel | Microphone plus camera | – | standard |
| M06 Processing and decoding | Bayesian gate on learned audio and visual variances; vote over 5 sampled transcripts | Deterministic fusion, no uncertainty estimate, of 231 (226) | [[1]](#ref-1) (2026): 21.9% WER AVCocktail, active-speaker segmentation; best before: [[2]](#ref-2) 22.6% | ahead |
| M07 Lexicon and LM | Beam search; language model not stated | Beam search, often an LM | – | not reported |
| M08 Output | Word transcript | Characters or subwords | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Human transcripts (AVCocktail), LRS2 references | Manual transcripts | – | standard |
| M12 Evaluation | AVCocktail three segmentations; LRS2 with 0-2 interferers; mean of 10 runs, no spread | Stated-SNR tests | – | standard |
| M13 Device and cost | Latency trade-off claimed, not measured | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Ablation studies confirm that MUBF and DUHV effectively filter noise" (Abstract): WER is the only metric (§3.1), with no calibration measure.
- That the module learns "to distinguish irreducible signal noise from semantic ambiguity" (§5) is untested.
- On LRS2 the authors note "slight declines at 10 dB and under clean conditions" (§4.1): UBG-Net is better in 6 of 9 cells, level in 1, worse in 2 (Table 1)<!--calc-->.
- K = 5 is called the accuracy-latency operating point (§4.2) without a latency figure.
- The design claim (§1) is set against non-speech work only and omits the AVSR precedents counted in the Appendix.

## What the field needs next

- M06: Stage 2 with the same adapters and steps but a deterministic gate, and with no gate, over three seeds.
- M06: equal-compute decoding for the baseline (five dropout samples or a 5-best list with the same vote).
- M06: gate values against speaking labels, with insertions on silent-face chunks.
- M12: per-cell spread of the ten runs, and a second recorded test set.

## Questions for the authors

- Do the rows without the epistemic or aleatoric part still decode five samples and vote?
- How often does a majority exist among the five transcripts?
- Which beam width and language model were used, and which data selected the Stage 2 checkpoint?

## Appendix: literature search

- Shared population for both topics. Inclusion rule: AVSR decoders named in the title or study record, by the decoder rule of the published LRS2 overlapped-speech review (surveys, editorials, perception, sign-language, voice-activity, visual-only, separation-only and synthesis studies removed; versions merged by title; target excluded). Dated by first public month against 2026-07: prior before 2026-01, [concurrent] 2026-01 to 2026-12. 273 unique studies: prior 231, [concurrent] 38, date unresolved 4 (year 2026 only), [later] 0. Counts are keyword matches over the main text; uncertainty, Bayesian, sampling and voting matches were decided one by one.
- M06, avsr-uncertainty-driven-fusion (new). Inclusion rule: decoders of the shared population classified by fusion design: fusion driven by estimated feature or observation uncertainty, a Bayesian posterior over fusion or gating weights, learned per-frame feature mean and variance; reliability or dynamic stream weights (53 mentions) and gated fusion (19 mentions) counted, not decided; dynamic Bayesian network wording is not a weight posterior. Slot-filled 7,345 unique studies for M06; pattern match 349 AVSR studies. Prior: uncertainty-driven fusion 12 keyword matches, 5 include [[4]](#ref-4), Kolossa et al. 2009 and 2010 (missing-data likelihoods), [[3]](#ref-3), [[5]](#ref-5), 7 exclude, 0 unclassified; Bayesian weight posterior 22 keyword matches, 1 include [[3]](#ref-3), 21 exclude; learned per-frame feature variance 0; aleatoric and epistemic both modelled 0. [Concurrent]: learned mean and log-variance 1 [[6]](#ref-6). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2); [[6]](#ref-6) at the matching passage. Known-item recall 1.0 (3 seeds).
- M06, avsr-sampled-hypothesis-voting (new). Inclusion rule: decoders of the shared population classified by how several hypotheses become one transcript at test: sampling one stochastic model and selecting among samples, or combining separately built recognisers (ROVER, majority voting, system combination); sampling only in training, ROVER cited or reported for other teams, and N-best rescoring of one beam excluded. Slot-filled 7,345 unique studies for M06; pattern match 349. Prior: combination 9 keyword matches, 4 include (ROVER), 5 exclude, 0 unclassified; sampling one model at test 1 keyword match, 0 include. [Concurrent]: ROVER 2 [[8]](#ref-8). Read in full: [[7]](#ref-7), [[3]](#ref-3); [[8]](#ref-8) at the matching passage. Known-item recall 1.0 (3 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [ubg-net-an-uncertainty-aware-bayesian-gating-network-for-robust-audio-visual-speech-recognition.bib](ubg-net-an-uncertainty-aware-bayesian-gating-network-for-robust-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Fu, J., Chen, H., Guo, W., Zhang, Z., Li, K., Gao, P. “UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2607.06892](https://doi.org/10.48550/arXiv.2607.06892). arXiv:[2607.06892](https://arxiv.org/abs/2607.06892). Target. [wiki: arxiv-2607-06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-06892-ubgnet/article.md) [wiki: arxiv-2607.06892](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892/article.md) [wiki: arxiv-2607.06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892-ubgnet/article.md)
2. <a id="ref-2"></a>Nguyen, T.-B., Pham, N. Q., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025, 1828-1832. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). Prior; the target's baseline and best earlier AVCocktail result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cocktail-party-audio-visual-speech-recognition) [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: isca-nguyen25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b_interspeech/article.md)
3. <a id="ref-3"></a>Liu, S., Hu, S., Wang, Y., Yu, J., Su, R., Liu, X., et al. “Exploiting Visual Features Using Bayesian Gated Neural Networks for Disordered Speech Recognition.” *Interspeech 2019*, 2019, 4120-4124. doi:[10.21437/Interspeech.2019-1536](https://doi.org/10.21437/Interspeech.2019-1536). Prior; deciding prior for M06 (Bayesian posterior over an audio-visual fusion gate). Not cited by the target. [wiki: isca-liu19j-bayesianav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j-bayesianav/article.md) [wiki: isca-liu19j_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j_interspeech/article.md)
4. <a id="ref-4"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; deciding prior for M06 (fusion driven by feature uncertainty). Not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
5. <a id="ref-5"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior; uncertainty-aware dynamic fusion, applied to AVSR (M06). Not cited by the target. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
6. <a id="ref-6"></a>Arora, P., Singh, N., Cappellazzo, U., Petridis, S., Pantic, M. “VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2606.29632](https://arxiv.org/abs/2606.29632). Concurrent; learned mean and log-variance in AVSR (M06). [concurrent] [wiki: arxiv-2606-29632-vibavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-29632-vibavsr/article.md)
7. <a id="ref-7"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior; ROVER system combination in AVSR (M06). [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
8. <a id="ref-8"></a>Jiang, Y., Wang, R., Zhang, J., Du, J., Han, Y., Quan, Z., et al. “The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge.” *arXiv preprint*, 2026. arXiv:[2603.01415](https://arxiv.org/abs/2603.01415). Concurrent; same institution as the target; ROVER over diverse systems on MCoRec (M06). [concurrent] [wiki: arxiv-2603-01415-mcorec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-01415-mcorec/article.md)
