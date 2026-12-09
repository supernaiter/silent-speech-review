# Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning

Chen Chen, Yuchen Hu, Qiang Zhang, Heqing Zou, Beier Zhu, Eng Siong Chng. Proceedings of the AAAI Conference on Artificial Intelligence 37(11), 2023. [doi:10.1609/aaai.v37i11.26484](https://doi.org/10.1609/aaai.v37i11.26484) [arXiv:2212.05301](https://arxiv.org/abs/2212.05301)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 speech | Voiced speech |  | ● Standard (Unchanged (AV-HuBERT lineage).) |
| M02 Teacher signal | LRS3 transcripts, 30 or 433 h | Corpus transcripts |  | ● Standard (Unchanged; the edit-distance reward uses the same transcripts.) |
| M03 Train / calibrate | Fusion policy trained by REINFORCE, edit-distance reward | No sequence or error criterion (keyword matches, 109 of 117 prior) |  | ● Standard (Error- or sequence-criterion training of streams or stream weights: 8 of 117 prior AVSR decoders (MCE, MMI, MPE, 2000-2020); metric-reward policy gradient: 0, prior in lip reading (PCPG); no cross-entropy-trained policy control; no spread reported.) |
| M04 Use-time act | Voiced speech, face visible | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone and face video | Camera plus microphone |  | ● Standard (Unchanged (AV-HuBERT input pipeline).) |
| M06 Decoding | Per-token policy mixing AV decoder and lip reader | Concatenation (mention count, 80 of 117 prior) |  | ● Standard (Reliability-weighted fusion of per-stream posteriors from separately trained models is prior (2002, 2021).) |
| M07 Runtime aids | Not stated | Varies |  | ✕ Not reported (Whether an external language model is used is not stated, although Table 4 compares with systems that differ in decoding.) |
| M08 Output | BPE transcript | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline benchmark study.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline benchmark study.) |
| M11 Eval reference | LRS3 subtitles | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Five SNRs, seen and unseen noise, no spread | Stated-SNR noise (mention count, 71 of 117 prior) |  | ● Standard (Table 4 mixes copied, re-run and own cells; matched babble gain 21% (-10 to +5 dB) against the stated 32.5%; 0.1 to 0.3-point margins with no spread.) |
| M13 Hardware & limits | Offline; two large models plus a policy | Offline benchmark |  | ● Standard (Inference cost of the second model not reported.) |

</details>

## Verdict

MSRL [[1]](#ref-1) adds to an AV-HuBERT recognizer [[2]](#ref-2) a policy that mixes, per token, the audio-visual decoder's distribution with a separate lip reader's (M06), trained by REINFORCE with an edit-distance reward (M03). Both are standard: reliability-weighted fusion of posteriors from separately trained streams [[3]](#ref-3), [[4]](#ref-4) and stream weights trained against an error or sequence criterion [[5]](#ref-5), [[6]](#ref-6) predate it, as does an error-rate reward with policy gradient for lip reading [[7]](#ref-7). The strongest confound is Table 4: the 32.5% and 27.5% babble gains over AV-HuBERT set the authors' runs against copied cells (Sec. 5.3); against their own run over the same -10 to +5 dB both are 21% (Tables 3-4, inference). No control trains the same policy with cross-entropy, and a later training-free fusion of the same two models by the same group matches MSRL (9.9% against 10.1% in babble) [[8]](#ref-8) [later], so the RL objective is not shown to cause the gain.

## Against the field, component by component

### M03 Training: reinforcement learning of the fusion policy

**Usual approach:** Of 117 prior AVSR decoders, 109 name no sequence-level or error-criterion objective; 8 train streams or stream weights by MCE, MMI, MPE or discriminative model combination [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6); none uses metric-reward policy gradient (keyword matches, Appendix), which MSRL applies to its fusion policy only (Sec. 3.3).

**State of the art:** In 2024 the same group fused the same two models with no training (UADF): 9.9% babble WER (mean of -10 to +5 dB) against 10.1% for MSRL [[8]](#ref-8) [later].

The target cites RL rewards for ASR, its own group's among them (Sec. 2), not PCPG [[7]](#ref-7), the one earlier error-rate-reward speech decoder in the collection (Appendix), nor error-trained stream weights. The authors credit part of the clean gain to the WER-related objective (Sec. 5.1), yet Sec. 5.2 tests no cross-entropy-trained policy, only early and late fusion and an untuned ensemble. One dataset, no spread: standard.

### M06 Processing: token-level fusion with a separate lip reader

**Usual approach:** Of 117 prior AVSR decoders, 80 name feature concatenation, the AV-HuBERT fusion MSRL keeps; 67 name reliability or dynamic stream weights and 42 decision-level fusion (mention counts, Appendix). MSRL adds a second large model, a lip reader (26.9% WER, Table 2).

**State of the art:** In 2024, on the same models and noise, static weights set per SNR reach 10.6% [[8]](#ref-8) [later]: a fixed weight with the SNR known recovers 2.2 of MSRL's 2.7-point gain (inference).

Fusing per-token posteriors of separately trained audio and video models with learned time-variant reliability weights was published on LRS2 in 2021 [[4]](#ref-4), reliability-weighted posterior fusion in 2002 [[3]](#ref-3). The lip reader is added because the audio-visual baseline falls below it under -5 dB (Table 2). Learned weighting beats the untuned ensemble of the same models (13.2% against 15.1%, 433 h, Table 3); in clean speech the ensemble loses 55.9%, where the authors find the visual stream "might be redundant" (Sec. 5.2). Standard.

### M12 Evaluation: noise protocol and baselines

**Usual approach:** Of 117 prior AVSR decoders, 71 name additive noise at stated SNRs, 46 babble and 10 any run or test-set variability (mention counts, Appendix). MSRL follows the majority, with no spread.

**State of the art:** In 2026, mean ± SD over three seeds: 2.9 ± 0.1% at 30 h [[10]](#ref-10) [later]. At 433 h, Kim et al. set 5.4% (-10 dB LRS3 speech noise) and 1.5% clean against MSRL's copied 7.2% and 1.3% [[11]](#ref-11) [later]; across papers MSRL is not dominated.

Table 4 sets MSRL runs against AV-HuBERT babble cells copied from the original paper, as the authors state (Sec. 5.3). Its 433 h -10 dB cell (34.9%) is 4.6 points above the authors' own run (30.3%, Table 3, inference); against that run the stated 32.5% gain is 21% over -10 to +5 dB (inference), as the same group later prints (21.1%) [[8]](#ref-8); Table 3's -15 to +5 dB average gives 30.2%. Being best "in all kinds of noises and SNR levels" (Sec. 5.3) rests on 0.1 to 0.3-point margins with no spread (433 h clean 1.4 against 1.3, Table 4). The unseen-noise test runs both systems on the same mixtures (12.5% to 27.1% relative at 433 h, Table 5). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | LRS3 transcripts, 30 or 433 h | Corpus transcripts | – | standard |
| M03 Training and adaptation | Fusion policy trained by REINFORCE, edit-distance reward | No sequence or error criterion (keyword matches, 109 of 117 prior) | [[8]](#ref-8) training-free: 9.9% vs 10.1% babble | standard |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-token policy mixing AV decoder and lip reader | Concatenation (mention count, 80 of 117 prior) | [[8]](#ref-8) same models: 9.9% vs 10.1% babble | standard |
| M07 Lexicon and LM | Not stated | Varies | – | not reported |
| M08 Output | BPE transcript | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS3 subtitles | Corpus transcripts | – | standard |
| M12 Evaluation | Five SNRs, seen and unseen noise, no spread | Stated-SNR noise (mention count, 71 of 117 prior) | [[10]](#ref-10): mean ± SD over three seeds | standard |
| M13 Device and cost | Offline; two large models plus a policy | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "State-of-the-art performance on LRS3 dataset in clean and noisy conditions" (Sec. 6) rests on baseline cells copied or re-run, as the authors disclose (Sec. 5.3), and on RNN-T and TM-seq2seq trained on 34k and 595 h (Table 4).
- Numbers disagree: 30 h babble +5 dB is 3.97% in Table 3 and 4.1% in Table 4; 433 h -10 dB is 22.3% and 22.4%; Sec. 5.1's "up to 17.6%" clean reduction is below Table 2's 21.7% (433 h Small, inference).
- Seen-noise mixing follows [[2]](#ref-2), but the pre-processing and the DEMAND mixing are deferred to an appendix absent from the published text (Sec. 4.1); the authors concede that unseen river and restaurant noise stay hard (Sec. 5.4).

## What the field needs next

- M03: the same policy trained with cross-entropy and with RL, three seeds.
- M06: reliability-informed [[4]](#ref-4) and training-free [[8]](#ref-8) fusion at equal model count, with inference cost.
- M12: AV-HuBERT re-run on the authors' noise mixtures for every Table 4 cell, with run spread.

## Questions for the authors

- What are λ1, λ2 and the beam sizes?
- How many runs, with which seeds, underlie each cell?
- Which partition holds the 1,200 validation utterances, and do their speakers overlap the test set?
- Is an external language model used?

## Appendix: literature search

- Dating and population: target first public 2022-12 (arXiv:2212.05301 v1); prior before 2022-06, [concurrent] 2022-06 to 2023-06, [later] after 2023-06; month from the arXiv id or venue, else year (2022 or 2023 without a month: date unresolved). One shared population for every slot: AVSR decoders named in the title or study summary, with surveys, datasets without decoders, perception, enhancement or separation without recognition, synthesis and keyword spotting removed, versions merged, target excluded: 273 unique studies (117 prior, 23 [concurrent], 122 [later], 11 date unresolved). Yardstick: typical of the field for every slot. Same-group work: the target cites its own self-critical sequence training for ASR (Chen et al. 2022c, ICASSP 2022), not an AVSR decoder; no earlier same-group AVSR decoder; three same-group [concurrent] AVSR decoders (arXiv:2305.09212, 2306.10563, 2306.10567; 2023-05 and 2023-06), none with RL fusion; the same group's later fusion study [[8]](#ref-8) was read. Known-item recall over the AVSR decoders the target cites: 6 of 6 (AV-HuBERT, arXiv:2201.02184, reports lip reading and ASR only).
- M03, lipreading-sequence-level-metric-training (published table, appended). Inclusion rule: decoders of the shared population classified by whether any trained part (recognizer, stream weights or fusion module) is optimised beyond frame- or token-level cross-entropy, CTC or maximum likelihood by (a) a policy-gradient or other reinforcement-learning objective with a recognition-metric reward, or (b) a sequence-level or error criterion (MWER, minimum Bayes risk, sMBR, MPE or fMPE, MMI or LF-MMI, MCE with generalized probabilistic descent, discriminative model combination). RL without a recognition-metric reward, grid search of a stream weight, mutual-information feature selection and mentions are excluded. Counts: 1,526 unique studies slot-filled for M03; published table 1,178 unique studies with keyword matches. Prior (117): RL terms 1 match (a mention of boundary training), metric-reward policy gradient 0; expected-error terms 4 matches, MCE or GPD terms 15, MMI or discriminative-training terms 20 (overlapping); 8 uses: MPE or fMPE (isca-huang05d_interspeech, isca-huang09b-cdt), MCE or a normalised-likelihood approximation of it for stream weights ([[5]](#ref-5), [[9]](#ref-9), doi:10.21437/ICSLP.2000-468), discriminative model combination with weights set to minimise held-out errors (JSALT 2000 report), MMI for the stream integration net [[6]](#ref-6), LF-MMI for an AVSR system (arXiv:2001.01656); the other matches are reference entries, related-work mentions, toolkit descriptions, baselines of other systems or feature selection. [Concurrent] (23): 8 keyword matches, all citations of an LF-MMI baseline; date unresolved (11): 3, the same. Keyword matches of every source text in the collection (7,388 unique studies, all signal types) for RL terms: 89 first public before 2022-06, 4 [concurrent], 50 date unresolved; one speech or text decoder trained with an error-rate reward, [[7]](#ref-7); the other decoder matches are citations of it, surveys, or RL for simultaneous decoding or architecture search, and the rest are neuroscience and motor-control studies. Usual design: no sequence-level or error-criterion objective, 109 of 117. Read in full: [[7]](#ref-7), [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6) (prior); [[8]](#ref-8) (state of the art).
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: decoders of the shared population classified by the fusion design the text names: feature concatenation, reliability or dynamic stream weighting, decision-level fusion of per-stream posteriors or separately trained recognizers; mention counts. Counts: 7,345 unique studies slot-filled for M06; published table 349 unique AVSR studies with keyword matches. Prior (117), mention counts: concatenation 80, reliability or dynamic weights 67, decision-level fusion 42, a separately trained lip-reading model 5. Reliability-weighted fusion of posteriors from separately trained per-stream models: 4 prior studies (three reports by Heckmann et al., 2001-2003, among them [[3]](#ref-3); [[4]](#ref-4)). [Concurrent] (23): concatenation 14, reliability 3, decision-level fusion 2. Usual design: concatenation, 80 of 117 (mention count). Read in full: [[3]](#ref-3), [[4]](#ref-4) (prior); [[8]](#ref-8) (state of the art). Known-item recall 1.0 for the published table, 6 of 6 for this population.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: decoders of the shared population classified by the evaluation protocol the text names: additive noise at stated SNRs, babble, run or test-set variability (seeds, repeated runs, standard deviations, confidence intervals, significance tests). Counts: 6,960 unique studies slot-filled for M12; published table 349 unique AVSR studies with keyword matches. Prior (117), mention counts: stated-SNR noise 71, babble 46, variability 10. [Concurrent] (23): stated SNRs 8, babble 10, variability 0. Usual design: stated-SNR noise test with one value per condition. State of the art follows the published table's protocol entry [[10]](#ref-10); its clean-WER entry is 0.76% (arXiv:2406.10082, 1,759 h). Read in full: [[2]](#ref-2) (prior); [[11]](#ref-11), [[10]](#ref-10) (state of the art). Known-item recall 1.0 for the published table, 6 of 6 for this population.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, C., Hu, Y., Zhang, Q., Zou, H., Zhu, B., Chng, E. S. “Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(11), 12607-12615. doi:[10.1609/aaai.v37i11.26484](https://doi.org/10.1609/aaai.v37i11.26484). arXiv:[2212.05301](https://arxiv.org/abs/2212.05301). Target; first public as arXiv:2212.05301 v1 (2022-12). [wiki: arxiv-2212.05301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.05301/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; the AV-HuBERT backbone and the source of the copied babble cells in the target's Table 4. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
3. <a id="ref-3"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-based video features for audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1925-1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Prior; reliability-weighted fusion of posteriors from separately trained audio and video networks. [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
4. <a id="ref-4"></a>Yu, W., Zeiler, S., Kolossa, D. “Fusing Information Streams in End-to-End Audio-Visual Speech Recognition.” *ICASSP 2021 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2021, 3430-3434. doi:[10.1109/ICASSP39728.2021.9414553](https://doi.org/10.1109/ICASSP39728.2021.9414553). arXiv:[2104.09482](https://arxiv.org/abs/2104.09482). Prior; decision fusion net over per-stream token posteriors with time-variant reliability. [wiki: arxiv-2104.09482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.09482/article.md)
5. <a id="ref-5"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; HMMs and stream weights trained by minimum classification error (GPD). [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
6. <a id="ref-6"></a>Yu, W., Zeiler, S., Kolossa, D. “Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition.” *2020 28th European Signal Processing Conference (EUSIPCO)*, 2020, 341-345. doi:[10.23919/Eusipco47968.2020.9287841](https://doi.org/10.23919/Eusipco47968.2020.9287841). arXiv:[2007.14223](https://arxiv.org/abs/2007.14223). Prior; stream integration net for dynamic stream weights trained with an MMI sequence criterion. [wiki: arxiv-2007.14223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.14223/article.md)
7. <a id="ref-7"></a>Luo, M., Yang, S., Shan, S., Chen, X. “Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading.” *15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 273-280. doi:[10.1109/FG47880.2020.00010](https://doi.org/10.1109/FG47880.2020.00010). arXiv:[2003.03983](https://arxiv.org/abs/2003.03983). Prior; policy gradient with an error-rate reward in lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pseudo-convolutional-policy-gradient-for-sequence-to-sequence-lip-reading) [wiki: arxiv-2003.03983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03983/article.md)
8. <a id="ref-8"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Later, same group; training-free fusion of the same two models compared with MSRL (App. A.4, Table 6). [later] [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
9. <a id="ref-9"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; stream exponents estimated by minimising the misclassification error on held-out data. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
10. <a id="ref-10"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; mean and standard deviation over three seeds (M12 protocol state of the art in the published topic table). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
11. <a id="ref-11"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Later; AV-HuBERT Large, LRS3 433 h, MUSAN noise; lists MSRL in Table 1. [later] [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)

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
- [`components/M03/lipreading-sequence-level-metric-training.csv`](../../components/M03/lipreading-sequence-level-metric-training.csv): M03 topic "lipreading-sequence-level-metric-training", every candidate paper with its decision (1526 slot-filled, 1178 pattern match, usual design in 29, 9 read in full)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC (M02) and Efficient Conformer back-ends (M06): standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech (M06) and modality dropout (M03) are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels (M02) are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder (M03): standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [High-Quality Automatic Voice Over with Accurate Alignment: Supervision through Self-Supervised Discrete Speech Units](../high-quality-automatic-voice-over-with-accurate-alignment-supervision-through-self-supervised-discrete-speech-units/) (2023). An automatic voice-over system that supervises alignment by predicting self-supervised discrete speech units from text and lip video, improving lip-sync and speech quality on a single-speaker dataset. Not an SSI paper.
- [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/) (2023). Joint normal-silent training does most of the gap closing; the viseme KL terms add 0.93 WER points with no run count reported, so the metric-learning gain is not established.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
