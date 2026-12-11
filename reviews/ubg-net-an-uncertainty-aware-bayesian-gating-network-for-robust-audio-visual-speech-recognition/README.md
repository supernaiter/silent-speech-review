# UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition

Fu, J., Chen, H., Guo, W., Zhang, Z., Li, K., Gao, P. · arXiv preprint · 2026 · [arXiv:2607.06892](https://arxiv.org/abs/2607.06892)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video (LRS2, VoxCeleb2, AVYT) | Voiced speech video |  | ● Standard (Training material follows the baseline recipe.) |
| M02 Teacher signal | Transcripts; baseline silent-face recipe in Stage 1 | Paired transcripts |  | ● Standard (Stage 1 repeats the baseline protocol; label provenance not described.) |
| M03 Train / calibrate | Stage 1 baseline fine-tuning; Stage 2 frozen backbone, DoRA adapters, KL terms | Full fine-tuning of a pre-trained encoder |  | ● Standard (Decoder adapters trained with the new modules; no adapter-only control.) |
| M04 Use-time act | Overt conversational speech | Overt speech plus video |  | ● Standard (Unchanged from the baseline.) |
| M05 Sensing | Face video plus one audio channel | Microphone plus camera |  | ● Standard (Input preprocessing not stated in the paper.) |
| M06 Decoding | Bayesian gate on learned audio and visual variances; vote over 5 sampled transcripts | No estimated-uncertainty input to fusion, of 231 | 225 of 231 | ▲ Ahead (Ahead as a system (gate plus five-sample voting): best AVCocktail WER in all three segmentations, margins 0.7, 3.1 and 0.8 points without a training-run spread; decoded once the model is level with the baseline (Fig. 2). The gate extends Liu et al. 2019 with learned feature variance; uncertainty-driven fusion came earlier (Papandreou et al. 2009, Yu et al. 2022).) |
| M07 Runtime aids | Beam search; language model not stated | Beam search, often an LM |  | ✕ Not reported (Beam width and any language model not given.) |
| M08 Output | Word transcript | Characters or subwords |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Human transcripts (AVCocktail), LRS2 references | Manual transcripts |  | ● Standard (Benchmarks from the baseline paper.) |
| M12 Evaluation | AVCocktail three segmentations; LRS2 with 0-2 interferers; mean of 10 runs, no spread | Stated-SNR tests |  | ● Standard (Ten-run means without spread; ablation gaps of 0.2 to 0.5 points.) |
| M13 Hardware & limits | Latency trade-off claimed, not measured | Not reported |  | ✕ Not reported (K = 5 called an accuracy-latency operating point without a latency figure.) |

</details>

## Verdict

On AVCocktail, UBG-Net [[1]](#ref-1) reports 21.9% WER with active-speaker segmentation (36.1% on fixed 10 s chunks, 17.4% with gold segments), the best result on this set when it appeared and still today, against 22.6%, 39.2% and 18.2% for the system it extends [[2]](#ref-2); on LRS2 with up to two interferers its average is 3.9% against 4.1%. It changes one component, processing and decoding: a Bayesian fusion gate reading learned per-frame audio and visual variances, and a vote over five sampled transcripts; the package is ahead by 0.7, 3.1 and 0.8 points, with no training-run spread<!--calc-->. Decoded once, the model is level with the baseline (about 22.7%, 39.1% and 18.1%, Fig. 2), so the gain arrives with sampled decoding, not with the gate under matched decoding. A Bayesian posterior over an audio-visual fusion gate [[3]](#ref-3) and fusion weights driven by estimated uncertainty [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) came earlier and are not cited; what remains new is learned feature variance as the gate's input, absent from 231 earlier AVSR decoders (Appendix). The claimed "complementary nature" of the two uncertainty types (§4.2) rests on ablation gaps of 0.2 to 0.5 points outside fixed chunks, with no spread (Table 2)<!--calc-->.

## Against the field, component by component

### M06 Processing: a Bayesian gate fed by learned feature variance

**Usual approach:** 225 of 231 earlier AVSR decoders give fusion no estimated-uncertainty input (deterministic fusion, or stream weights from reliability measures, named in 53); 6 do, including uncertainty compensation in multi-stream HMMs [[4]](#ref-4), a variational posterior over a visual gate, its mean used at test [[3]](#ref-3), stream weights predicted from posterior entropy, dispersion and frame SNR [[5]](#ref-5), and token-level uncertainty-aware fusion [[6]](#ref-6) (Appendix). UBG-Net feeds learned per-frame means and variances into a Bayesian gate (§2.1); a [concurrent] system learns them without a gate [[7]](#ref-7).

**State of the art:** This paper's (2026) 21.9%, 36.1% and 17.4% WER is the best AVCocktail result to date; the best before it, 22.6%, 39.2% and 18.2%, came from the same recipe without the gate (2025) [[2]](#ref-2), 3.1%, 7.9% and 4.4% relative gains<!--calc-->.

Training data are matched (§3.2), but the baseline rows are copied from [[2]](#ref-2) (the Stage-1 re-run is not scored), and Stage 2 adds DoRA decoder adapters with no adapter-only row. Without the epistemic or the aleatoric part, fixed-chunk WER is 37.8% or 37.6%: about half of the 3.1-point gain survives either removal (Table 2)<!--calc-->. Unlike Liu et al. [[3]](#ref-3), the paper has no non-Bayesian gate row. The soft voice-activity explanation (§4.1) has no gate statistic on silent faces, up to 53.7% of AVCocktail segments (§3.1). Decoded once (K = 0, Fig. 2), the gated model gives about 22.7%, 39.1% and 18.1%, level with the baseline. Verdict: the gate alone is not shown to carry the gain; as a design it extends Liu et al. with learned feature variance.

### M06 Decoding: voting over sampled transcripts

**Usual approach:** 227 of 231 earlier AVSR decoders output one beam-search transcript per model; 4 combine separate systems with ROVER [[8]](#ref-8); none samples one model at test (Appendix). DUHV votes on five sampled transcripts and breaks ties by beam log-probability (§2.2).

**State of the art:** No other AVSR system votes over samples of one model (Appendix). The closest result (2026, [concurrent], same institution) combines diverse systems with ROVER on MCoRec, 32.44% to 31.40% speaker WER [[9]](#ref-9), 3.2% relative<!--calc-->.

DUHV beats best-score selection and voting without the tie-break by 0.3 to 0.5 points outside fixed chunks (Table 2)<!--calc-->. In Fig. 2 one stochastic sample moves fixed-chunk WER from about 39.1% to 38.3% and five samples with voting reach 36.1%, while the baseline decodes once. Verdict: the package is ahead on result in all three segmentations with matched training data, the margin untested against a training-run spread.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video (LRS2, VoxCeleb2, AVYT) | Voiced speech video | – | standard |
| M02 Training-only supervision | Transcripts; baseline silent-face recipe in Stage 1 | Paired transcripts | – | standard |
| M03 Training and adaptation | Stage 1 baseline fine-tuning; Stage 2 frozen backbone, DoRA adapters, KL terms | Full fine-tuning of a pre-trained encoder | – | standard |
| M04 Use-time action | Overt conversational speech | Overt speech plus video | – | standard |
| M05 Sensors | Face video plus one audio channel | Microphone plus camera | – | standard |
| M06 Processing and decoding | Bayesian gate on learned audio and visual variances; vote over 5 sampled transcripts | No estimated-uncertainty input to fusion, of 231 (225) | [[1]](#ref-1) (2026): 21.9% WER AVCocktail, active-speaker segmentation; best before: [[2]](#ref-2) 22.6% | ahead |
| M07 Lexicon and LM | Beam search; language model not stated | Beam search, often an LM | – | not reported |
| M08 Output | Word transcript | Characters or subwords | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Human transcripts (AVCocktail), LRS2 references | Manual transcripts | – | standard |
| M12 Evaluation | AVCocktail three segmentations; LRS2 with 0-2 interferers; mean of 10 runs, no spread | Stated-SNR tests | – | standard |
| M13 Device and cost | Latency trade-off claimed, not measured | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Ablation studies confirm that MUBF and DUHV effectively filter noise" (Abstract): WER is the only metric (§3.1).
- On LRS2 the authors note "slight declines at 10 dB and under clean conditions" (§4.1): UBG-Net is better in 6 of 9 cells, level in 1, worse in 2 (Table 1)<!--calc-->; its clean 2.2% trails Auto-AVSR's 1.7% in [[2]](#ref-2)'s table, so the standing holds for the average only.
- K = 5 is called the accuracy-latency operating point (§4.2) with no latency figure.
- The design claim (§1) is set against non-speech work only and omits the AVSR precedents counted in the Appendix.

## What the field needs next

- M06: Stage 2 with the same adapters and steps but a deterministic gate, and with no gate, over three seeds.
- M06: equal-compute decoding for the baseline (five dropout samples or a 5-best list with the same vote).
- M12: per-cell spread of the ten runs, and a second recorded test set.

## Questions for the authors

- Do the rows without the epistemic or aleatoric part still decode five samples and vote, and what does K = 0 give for the baseline with adapters?
- How often does a majority exist among the five transcripts?
- Which beam width and language model were used, and which data selected the Stage 2 checkpoint?

## Appendix: literature search

- Shared population for both topics. Inclusion rule: AVSR decoders named in the title or study record, by the decoder rule of the published LRS2 overlapped-speech review (surveys, editorials, perception, sign-language, voice-activity, visual-only, separation-only and synthesis studies removed; versions merged by title; target excluded). Dated by first public month against 2026-07: prior before 2026-01, [concurrent] 2026-01 to 2026-12. 273 unique studies: prior 231, [concurrent] 38, date unresolved 4 (year 2026 only), [later] 0. Counts are keyword matches over the main text; uncertainty, Bayesian, sampling and voting matches were decided one by one.
- M06, avsr-uncertainty-driven-fusion (new). Inclusion rule: decoders of the shared population classified by fusion design: fusion driven by estimated feature or observation uncertainty, a Bayesian posterior over fusion or gating weights, learned per-frame feature mean and variance; reliability or dynamic stream weights (53 mentions; those with learned weights from posterior or SNR measures checked) and gated fusion (19 mentions) counted; dynamic Bayesian network wording is not a weight posterior. Slot-filled 7,345 unique studies for M06; pattern match 349 AVSR studies. Prior: uncertainty-driven fusion 12 keyword matches, 5 include [[4]](#ref-4), [[10]](#ref-10), [[11]](#ref-11), [[3]](#ref-3), [[6]](#ref-6), 7 exclude, 0 unclassified, plus 1 include among the reliability-weight mentions [[5]](#ref-5); Bayesian weight posterior 22 keyword matches, 1 include [[3]](#ref-3), 21 exclude; learned per-frame feature variance 0; aleatoric and epistemic both modelled 0. [Concurrent]: learned mean and log-variance 1 [[7]](#ref-7). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2); [[7]](#ref-7) at the matching passage. Known-item recall 1.0 (3 seeds).
- M06, avsr-sampled-hypothesis-voting (new). Inclusion rule: decoders of the shared population classified by how several hypotheses become one transcript at test: sampling one stochastic model and selecting among samples, or combining separately built recognisers (ROVER, majority voting, system combination); sampling only in training, ROVER cited or reported for other teams, and N-best rescoring of one beam excluded. Slot-filled 7,345 unique studies for M06; pattern match 349. Prior: combination 9 keyword matches, 4 include (ROVER), 5 exclude, 0 unclassified; sampling one model at test 1 keyword match, 0 include. [Concurrent]: ROVER 2 [[9]](#ref-9). Read in full: [[8]](#ref-8), [[3]](#ref-3); [[9]](#ref-9) at the matching passage. Known-item recall 1.0 (3 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fu, J., Chen, H., Guo, W., Zhang, Z., Li, K., Gao, P. “UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2607.06892](https://doi.org/10.48550/arXiv.2607.06892). arXiv:[2607.06892](https://arxiv.org/abs/2607.06892). Target. [wiki: arxiv-2607-06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-06892-ubgnet/article.md) [wiki: arxiv-2607.06892](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892/article.md) [wiki: arxiv-2607.06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892-ubgnet/article.md)
2. <a id="ref-2"></a>Nguyen, T.-B., Pham, N. Q., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025, 1828-1832. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). Prior; the target's baseline and best earlier AVCocktail result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cocktail-party-audio-visual-speech-recognition) [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: isca-nguyen25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b_interspeech/article.md)
3. <a id="ref-3"></a>Liu, S., Hu, S., Wang, Y., Yu, J., Su, R., Liu, X., et al. “Exploiting Visual Features Using Bayesian Gated Neural Networks for Disordered Speech Recognition.” *Interspeech 2019*, 2019, 4120-4124. doi:[10.21437/Interspeech.2019-1536](https://doi.org/10.21437/Interspeech.2019-1536). Prior; deciding prior for M06 (Bayesian posterior over an audio-visual fusion gate). Not cited by the target. [wiki: isca-liu19j-bayesianav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j-bayesianav/article.md) [wiki: isca-liu19j_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j_interspeech/article.md)
4. <a id="ref-4"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; deciding prior for M06 (fusion driven by feature uncertainty). Not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
5. <a id="ref-5"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Prior; deciding prior for M06 (fusion weights predicted from uncertainty and reliability measures). Not cited by the target. [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md) [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md)
6. <a id="ref-6"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior; uncertainty-aware dynamic fusion, applied to AVSR (M06). Not cited by the target. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
7. <a id="ref-7"></a>Arora, P., Singh, N., Cappellazzo, U., Petridis, S., Pantic, M. “VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2606.29632](https://arxiv.org/abs/2606.29632). Concurrent; learned mean and log-variance in AVSR (M06). [concurrent] [wiki: arxiv-2606-29632-vibavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-29632-vibavsr/article.md)
8. <a id="ref-8"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior; ROVER system combination in AVSR (M06). [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
9. <a id="ref-9"></a>Jiang, Y., Wang, R., Zhang, J., Du, J., Han, Y., Quan, Z., et al. “The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge.” *arXiv preprint*, 2026. arXiv:[2603.01415](https://arxiv.org/abs/2603.01415). Concurrent; same institution as the target; ROVER over diverse systems on MCoRec (M06). [concurrent] [wiki: arxiv-2603-01415-mcorec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-01415-mcorec/article.md)
10. <a id="ref-10"></a>Kolossa, D., Zeiler, S., Vorwerk, A., Orglmeister, R. “Audiovisual Speech Recognition with Missing or Unreliable Data.” *Auditory-Visual Speech Processing (AVSP) 2009*, 2009. <https://www.isca-archive.org/avsp_2009/kolossa09_avsp.html> Prior; missing-data likelihoods in audio-visual recognition (M06). [wiki: isca-kolossa09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kolossa09_avsp/article.md)
11. <a id="ref-11"></a>Kolossa, D., Chong, J., Zeiler, S., Keutzer, K. “Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data.” *Interspeech 2010*, 2010, 2698-2701. doi:[10.21437/Interspeech.2010-715](https://doi.org/10.21437/Interspeech.2010-715). Prior; robust likelihood kernel for time-varying feature reliability (M06). [wiki: isca-kolossa10-manychmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kolossa10-manychmm/article.md)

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
- [`components/M06/avsr-sampled-hypothesis-voting.csv`](../../components/M06/avsr-sampled-hypothesis-voting.csv): M06 topic "avsr-sampled-hypothesis-voting", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/avsr-uncertainty-driven-fusion.csv`](../../components/M06/avsr-uncertainty-driven-fusion.csv): M06 topic "avsr-uncertainty-driven-fusion", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
