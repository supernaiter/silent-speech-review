# Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning

Chen Chen, Yuchen Hu, Qiang Zhang, Heqing Zou, Beier Zhu, Eng Siong Chng. Proceedings of the AAAI Conference on Artificial Intelligence 37(11), 2023. [doi:10.1609/aaai.v37i11.26484](https://doi.org/10.1609/aaai.v37i11.26484) [arXiv:2212.05301](https://arxiv.org/abs/2212.05301)

## Verdict

MSRL [[1]](#ref-1) adds to an AV-HuBERT recognizer [[2]](#ref-2) a policy that mixes, per token, the audio-visual decoder's distribution with a separate lip reader's (M06), trained by REINFORCE with an edit-distance reward (M03). Both are standard: reliability-weighted fusion of per-stream token posteriors from separately trained models predates it [[3]](#ref-3), [[4]](#ref-4), and an error-rate reward with policy gradient was used for lip reading [[5]](#ref-5) and, by the same group, for ASR (Sec. 2). The strongest confound is Table 4: the 32.5% babble gain over AV-HuBERT sets the authors' runs against copied cells (Sec. 5.3); against their own matched baseline it is 21% (Table 3, inference). No control trains the same policy with cross-entropy, and a later training-free fusion of the same two models by the same group matches MSRL (9.9% against 10.1% babble average) [[6]](#ref-6) [later], so the RL objective is not shown to cause the gain.

## Against the field, component by component

### M03 Training: reinforcement learning of the fusion policy

**Usual approach:** None of the 117 prior AVSR decoders trains any part by policy gradient on a recognition-metric reward; 2 HMM-era systems use MPE or fMPE training and 115 use token-level cross-entropy or CTC only (term search, upper bound, Appendix). MSRL trains only its fusion policy this way (Sec. 3.3).

**State of the art:** In 2024 the same group fused the same two models with no training (UADF): 9.9% babble WER (mean of -10 to +5 dB) against 10.1% for MSRL and 12.8% for the audio-visual model alone; 1.36% against 1.33% clean [[6]](#ref-6) [later].

Across the whole collection one earlier speech decoder trains with an error-rate reward: PCPG, for lip reading [[5]](#ref-5) (Appendix); the target cites RL rewards for ASR by Tjandra et al. and its own group (Sec. 2), not PCPG. The authors credit part of the clean gain to the WER-related objective (Sec. 5.1), yet Sec. 5.2 tests no cross-entropy-trained policy, only retrained early and late fusion and an untuned ensemble. One dataset, no spread reported: standard.

### M06 Processing: token-level fusion with a separate lip reader

**Usual approach:** Of 117 prior AVSR decoders, 80 name feature concatenation, the fusion inside the AV-HuBERT encoder that MSRL keeps; 67 name reliability or dynamic stream weights and 42 decision-level fusion (mention counts, Appendix). MSRL adds a second large model, a lip reader (26.9% WER, 433 h, Table 2), and a policy fed acoustic features.

**State of the art:** In 2024, on the same two models and noise, training-free fusion reached 9.9% against MSRL's 10.1% babble average, and static weights set per SNR 10.6% [[6]](#ref-6) [later]: a fixed weight with the SNR known recovers 2.2 of MSRL's 2.7-point gain (inference).

Per-token fusion of posteriors from separately trained audio and video models with learned time-variant reliability weights was published for end-to-end AVSR on LRS2 and LRS3 in 2021 [[4]](#ref-4), reliability-weighted posterior fusion in 2002 [[3]](#ref-3). The target cites neither. New is the pairing of an audio-visual stream with a visual-only one, motivated by the audio-visual baseline falling below the lip reader under -5 dB (Table 2). Learned weighting beats the untuned ensemble of the same models (13.2% against 15.1%, 433 h, Table 3); the authors note the visual stream "might be redundant" in clean speech, where the ensemble loses 55.9% (Sec. 5.2). Standard.

### M12 Evaluation: noise protocol and baselines

**Usual approach:** Of 117 prior AVSR decoders, 71 name additive noise at stated SNRs, 46 babble and 10 any run or test-set variability (mention counts, Appendix). MSRL follows the majority, with no spread reported.

**State of the art:** In 2024 Kim et al. (AV-HuBERT Large, 433 h, MUSAN noise) report 5.4% against MSRL's 7.2% at -10 dB speech noise but 1.5% against 1.3% clean [[7]](#ref-7) [later]: MSRL is not dominated.

Table 4 sets MSRL runs against AV-HuBERT babble cells copied from the original paper (Sec. 5.3). That 433 h cell at -10 dB (34.9%) is 4.6 points (inference) above the authors' own run of the audio-visual model (30.3%, Table 3); against that run the stated 32.5% babble gain is 21% (inference), as the same group later prints (21.1%) [[6]](#ref-6). The unseen-noise test (Table 5) runs both systems on the same mixtures and is the cleanest comparison (12.5% to 27.1% relative). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | LRS3 transcripts, 30 or 433 h | Corpus transcripts | – | standard |
| M03 Training and adaptation | Fusion policy trained by REINFORCE, edit-distance reward | Cross-entropy or CTC only (115 of 117 prior) | [[6]](#ref-6) training-free: 9.9% vs 10.1% babble | standard |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-token policy mixing AV decoder and lip reader | Concatenation (80 of 117 prior) | [[6]](#ref-6) same models: 9.9% vs 10.1% babble | standard |
| M07 Lexicon and LM | Not stated | Varies | – | not reported |
| M08 Output | BPE transcript | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS3 subtitles | Corpus transcripts | – | standard |
| M12 Evaluation | Five SNRs, seen and unseen noise, no spread | Stated-SNR noise (71 of 117 prior) | [[7]](#ref-7): speech -10 dB 5.4% vs 7.2% | standard |
| M13 Device and cost | Offline; two large models plus a policy | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "State-of-the-art performance on LRS3 dataset in clean and noisy conditions" (Sec. 6) rests on copied and re-run baseline cells and on RNN-T and TM-seq2seq values from other data and decoding (Table 4).
- Sec. 5.1 states "up to 17.6%" clean reduction; Table 2 gives 21.7% for the 433 h small model (1.84% to 1.44%, inference).
- Tables disagree: 30 h babble +5 dB is 3.97% in Table 3 and 4.1% in Table 4; 433 h -10 dB is 22.3% and 22.4%.
- The noise-mixing recipe is deferred to an appendix the paper lacks (Sec. 4.1); the authors concede that unseen river and restaurant noise stay hard (Sec. 5.4).

## What the field needs next

- M03: the same policy trained with cross-entropy and with RL on the same frozen models, three seeds.
- M06: reliability-informed [[4]](#ref-4) and training-free [[6]](#ref-6) fusion at equal model count, with inference cost.
- M12: AV-HuBERT re-run on the authors' noise mixtures for every Table 4 cell, with run spread.

## Questions for the authors

- What are λ1, λ2 and the beam sizes?
- How many runs, with which seeds, underlie each cell?
- From which partition are the 1,200 validation utterances, and do their speakers overlap the test set?
- Is an external language model used?

## Appendix: literature search

- Dating and population: target first public 2022-12 (arXiv:2212.05301 v1); prior before 2022-06, [concurrent] 2022-06 to 2023-06, [later] after 2023-06; month from the arXiv id or venue, else year (2022 or 2023 without a month: date unresolved). One shared population for every slot: AVSR decoders named in the title or study summary, with surveys, datasets without decoders, perception, enhancement or separation without recognition, synthesis and keyword spotting removed, versions merged, target excluded: 273 unique studies (117 prior, 23 [concurrent], 122 [later], 11 date unresolved). Yardstick: typical of the field for every slot. Same-group work: the target cites its own self-critical sequence training for ASR (Chen et al. 2022c, ICASSP 2022), not an AVSR decoder; the same group's later fusion study [[6]](#ref-6) was read. Known-item recall over the AVSR decoders the target cites: 6 of 7 (the miss, AV-HuBERT, is summarised as lip reading).
- M03, lipreading-sequence-level-metric-training (published table, appended). Inclusion rule: decoders of the shared population classified by whether any trained part (recognizer or fusion module) is optimised beyond token-level cross-entropy or CTC by a policy-gradient or other reinforcement-learning objective with a recognition-metric reward, or by sequence-level expected-error training (MWER, minimum Bayes risk, sMBR, MPE); RL without a recognition-metric reward and grid search of stream weights are excluded. Counts: 1,526 unique studies slot-filled for M03; published table 1,178 unique studies by term search. Prior (117): reinforcement-learning terms 1 match (a mention of boundary training), metric-reward policy gradient 0; expected-error terms 4 matches, 2 uses (MPE or fMPE training of multi-stream HMMs), 2 excluded; 113 without a match. [Concurrent] (23) and date unresolved (11): 0 matches. Term search of every source text in the collection (7,388 unique studies, all signal types): 89 matches first public before 2022-06, 4 [concurrent], 50 date unresolved; one speech or text decoder trained with an error-rate reward, [[5]](#ref-5); the other decoder matches are citations of it, surveys, or RL for simultaneous decoding or architecture search, and the rest are neuroscience and motor-control studies. Usual design 115 of 117 (upper bound). Read in full: [[5]](#ref-5) (prior); [[6]](#ref-6) (state of the art).
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: decoders of the shared population classified by the fusion design the text names: feature concatenation, reliability or dynamic stream weighting, decision-level fusion of per-stream posteriors or separately trained recognizers; mention counts until read. Counts: 7,345 unique studies slot-filled for M06; published table 349 unique AVSR studies by term search. Prior (117), mention counts: concatenation 80, reliability or dynamic weights 67, decision-level fusion 42. Reliability-weighted fusion of posteriors from separately trained per-stream models: 4 prior studies (three reports by Heckmann et al., 2001-2003, among them [[3]](#ref-3); [[4]](#ref-4)). [Concurrent] (23): concatenation 14, reliability 3, decision-level fusion 2. Usual design: concatenation, 80 of 117 (upper bound). Read in full: [[3]](#ref-3), [[4]](#ref-4) (prior); [[6]](#ref-6) (state of the art). Known-item recall 1.0 for the published table, 6 of 7 for this population.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: decoders of the shared population classified by the evaluation protocol the text names: additive noise at stated SNRs, babble, run or test-set variability (seeds, repeated runs, standard deviations, confidence intervals, significance tests). Counts: 6,960 unique studies slot-filled for M12; published table 349 unique AVSR studies by term search. Prior (117), mention counts: stated-SNR noise 71, babble 46, variability 10. [Concurrent] (23): stated SNRs 8, babble 10, variability 0. Usual design: stated-SNR noise test with one value per condition. Read in full: [[2]](#ref-2) (prior); [[7]](#ref-7) (state of the art). Known-item recall 1.0 for the published table, 6 of 7 for this population.

## References

Numbered by first citation. BibTeX in the same order and keys: [leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l.bib](leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l.bib).

1. <a id="ref-1"></a>Chen, C., Hu, Y., Zhang, Q., Zou, H., Zhu, B., Chng, E. S. “Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(11), 12607-12615. doi:[10.1609/aaai.v37i11.26484](https://doi.org/10.1609/aaai.v37i11.26484). arXiv:[2212.05301](https://arxiv.org/abs/2212.05301). Target; first public as arXiv:2212.05301 v1 (2022-12). [wiki: arxiv-2212.05301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.05301/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; the AV-HuBERT backbone and the source of the copied babble cells in the target's Table 4. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
3. <a id="ref-3"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-based video features for audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1925-1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Prior; reliability-weighted fusion of posteriors from separately trained audio and video networks. [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
4. <a id="ref-4"></a>Yu, W., Zeiler, S., Kolossa, D. “Fusing Information Streams in End-to-End Audio-Visual Speech Recognition.” *ICASSP 2021 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2021, 3430-3434. doi:[10.1109/ICASSP39728.2021.9414553](https://doi.org/10.1109/ICASSP39728.2021.9414553). arXiv:[2104.09482](https://arxiv.org/abs/2104.09482). Prior; decision fusion net over per-stream token posteriors with time-variant reliability. [wiki: arxiv-2104.09482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.09482/article.md)
5. <a id="ref-5"></a>Luo, M., Yang, S., Shan, S., Chen, X. “Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading.” *15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 273-280. doi:[10.1109/FG47880.2020.00010](https://doi.org/10.1109/FG47880.2020.00010). arXiv:[2003.03983](https://arxiv.org/abs/2003.03983). Prior; policy gradient with an error-rate reward in lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pseudo-convolutional-policy-gradient-for-sequence-to-sequence-lip-reading) [wiki: arxiv-2003.03983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03983/article.md)
6. <a id="ref-6"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Later, same group; training-free fusion of the same two models compared with MSRL (App. A.4, Table 6). [later] [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
7. <a id="ref-7"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Later; AV-HuBERT Large, LRS3 433 h, MUSAN noise; lists MSRL in Table 1. [later] [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
