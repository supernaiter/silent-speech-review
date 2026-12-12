# Modality Attention for End-to-End Audio-visual Speech Recognition

Pan Zhou, Wenwen Yang, Wei Chen, Yanfeng Wang, Jia Jia. ICASSP 2019. [doi:10.1109/ICASSP.2019.8683733](https://doi.org/10.1109/ICASSP.2019.8683733) [arXiv:1811.05250](https://arxiv.org/abs/1811.05250)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced broadcast-news speech with video | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Character transcripts only | Transcripts |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | One model per training SNR, plus one multi-condition model | Supervised, noise added in training |  | ● Standard (Unchanged; matched-SNR models carry the headline.) |
| M04 Use-time act | Voiced speech with lip video, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Filterbanks; 64x80 RGB mouth crops | Microphone plus camera |  | ● Standard (Unchanged.) |
| M06 Decoding | Softmax modality attention over the two decoder context vectors | Concatenation named, among 76 prior | 47 of 76 | ● Standard (Transfer of prior mechanisms; gain over WLAS 0.05-0.53 points, no spread.) |
| M07 Runtime aids | Beam 5, no external LM | Mixed |  | ● Standard (Unchanged.) |
| M08 Output | Characters (6,812 stated units) | Characters or words |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Not stated (private corpus, split and speaker overlap) | Public benchmark splits |  | ✕ Not reported (About 100 speakers; speaker overlap between train and test not stated.) |
| M12 Evaluation | CER at clean, 10, 5, 0 dB white noise; matched-SNR models; no spread | Stated SNRs named without run variability, among 76 prior | 43 of 76 | ● Standard (White noise only; video never degraded.) |
| M13 Hardware & limits | No runtime; asymptotic cost argument | Rarely reported |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, fusion (M06): the two context vectors of WLAS [[2]](#ref-2) are weighted by a softmax over the modalities instead of concatenated. No prior AVSR decoder of 76 names attention over the modalities (0, Appendix), but 41 name stream weights, HMM-based AVSR already learned frame-dependent weights [[3]](#ref-3), and video description already weighted per-modality context vectors by a softmax at each decoder step [[4]](#ref-4); M06 is standard. Of the 36% relative gain over audio-only LAS at 0 dB that the authors report (Sec. 4), 33.8 points come with WLAS concatenation (Sec. 3.3); modality attention adds 0.05 to 0.53 CER points over WLAS (0.7% to 5.8% relative) on one corpus with no spread reported (Table 2)<!--calc-->. No experiment tests the claimed tracking of "sudden or unstable noise" (Sec. 2.3): the noise is stationary white Gaussian at fixed SNR and the video is kept unchanged (Sec. 3.1-3.2). Evaluation (M12) is standard for its time: each system is trained at its test SNR, which assumes a known SNR, and the multi-condition MDATT loses to matched WLAS at 0 dB (13.65% against 12.34% CER), the exception the authors note (Sec. 3.3).

## Against the field, component by component

### M06 Processing: modality attention over decoder context vectors

**Usual approach:** Of 76 prior AVSR decoders, 47 name feature concatenation and 41 stream weights (Appendix). WLAS attends to each stream, concatenates the context vectors and samples input types in training against audio dominance [[2]](#ref-2); coupled-HMM systems estimated frame-dependent weights with an MLP from reliability measures, 23.72% average relative error reduction on GRID [[3]](#ref-3). The paper swaps concatenation for a softmax over two LSTM scores (Sec. 2.3).

**State of the art:** On LRS3 with 0 dB NoiseX babble a 2024 table lists 1.9% WER (LP Conformer, 100k h, no audio-only value) [[5]](#ref-5) [later]; the best with a same-recipe audio-only value is 2.9% against 6.1% (90k h, audio features concatenated to video features) [[6]](#ref-6) [later]. The paper's Chinese broadcast corpus (about 150 h, no stated release), CER and white noise (Sec. 3.1) allow no stated gap.

Hori et al. compute the modality weights from the decoder state [[4]](#ref-4); the paper's scorer runs an LSTM over each modality's own history (Sec. 2.2). The authors name multi-microphone attention as closest (Sec. 2.4): [[7]](#ref-7), prior, and [[8]](#ref-8) [concurrent], over channels of equal length. An end-to-end fusion with no explicit reliability model "tends to automatically adjust to the level of input noise" [[9]](#ref-9), the same kind of evidence as Table 3. Verdict: standard.

### M12 Evaluation: one noise type, matched-SNR models, no spread

**Usual approach:** 43 of 76 prior AVSR decoders name additive noise at stated SNRs with no run-variability match (Appendix); white or Gaussian noise is named in 36, babble in 29, and 4 report significance tests, e.g. a paired t-test across speakers [[9]](#ref-9). The paper follows it; noise in both modalities was tested earlier [[10]](#ref-10).

**State of the art:** In 2026 USR 2.0 reports mean and SD over three seeds on clean low-resource LRS3 and tests babble from 10 to -5 dB with no noise in training [[11]](#ref-11) [later]; the [concurrent] hybrid CTC/attention system tests eight noise types besides babble [[12]](#ref-12).

The multi-condition MDATT beats matched WLAS at clean, 10 and 5 dB (6.85%, 8.12%, 9.74% against 7.00%, 9.07%, 10.23%) but at 0 dB moves from 11.93% to 13.65% (14.4% relative)<!--calc-->; no multi-condition WLAS is reported. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced broadcast-news speech with video | Voiced speech | – | standard |
| M02 Training-only supervision | Character transcripts only | Transcripts | – | standard |
| M03 Training and adaptation | One model per training SNR, plus one multi-condition model | Supervised, noise added in training | – | standard |
| M04 Use-time action | Voiced speech with lip video, offline | Voiced speech | – | standard |
| M05 Sensors | Filterbanks; 64x80 RGB mouth crops | Microphone plus camera | – | standard |
| M06 Processing and decoding | Softmax modality attention over the two decoder context vectors | Concatenation named, among 76 prior (47) | [[6]](#ref-6) 2.9% vs 6.1% audio-only LRS3 WER, 0 dB babble, 90k h (2022) | standard |
| M07 Lexicon and LM | Beam 5, no external LM | Mixed | – | standard |
| M08 Output | Characters (6,812 stated units) | Characters or words | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | Not stated (private corpus, split and speaker overlap) | Public benchmark splits | – | not reported |
| M12 Evaluation | CER at clean, 10, 5, 0 dB white noise; matched-SNR models; no spread | Stated SNRs named without run variability, among 76 prior (43) | [[11]](#ref-11) three seeds (clean); babble 10 to -5 dB unseen in training (2026) | standard |
| M13 Device and cost | No runtime; asymptotic cost argument | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "better recognition performance under both clean and noisy conditions" than concatenation (Abstract): the clean gain is 7.00% to 6.95% CER (Table 2), no spread reported.
- Table 3 weights, averaged over all decoding steps as the authors state (Sec. 3.3), move from 0.641 to 0.607 for audio while MDATT-MC CER doubles, 6.85% to 13.65%<!--calc-->. No per-step trace, non-stationary noise or degraded video tests the adaptation claim (Sec. 2.3).
- WLAS is trained in three stages (Sec. 3.2); whether MDATT is (Sec. 3.3) is not stated, so optimisation is not separated from fusion.
- The cost argument, O(2Td) against O(TaTv) (Sec. 2.4), counts only the fusion step; both per-modality attentions still run over full encoder memories per step<!--calc-->; no runtime is reported.
- The authors defer real-field noise and a larger corpus to future work (Sec. 4).

## What the field needs next

- M06: modality attention against concatenation and WLAS with stream sampling [[2]](#ref-2), all multi-condition trained, over at least three seeds, on LRS2 or LRS3.
- M06 and M12: per-step weight traces under non-stationary noise and degraded video, against explicit reliability inputs [[13]](#ref-13).
- M12: speaker-disjoint splits on a public corpus, with noise types unseen in training [[12]](#ref-12).

## Questions for the authors

- Was MDATT trained with the staged WLAS schedule, or end to end from scratch?
- Are the roughly 100 speakers split between training and test, or shared?
- How many runs underlie Table 2, and how was the checkpoint chosen without a validation set?
- How do the MDATT-MC weights behave on individual 0 dB utterances?
- What decoding temperature was used?
- Is the unit count 6,812 or 6,813?

## Appendix: literature search

- Dating and population: target first public 2018-11 (arXiv:1811.05250); prior before 2018-05, [concurrent] 2018-05 to 2019-05, [later] after 2019-05. One shared population of lip-reading, VSR and AVSR decoders named in title or ledger, with surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis and keyword spotting removed, versions merged, target excluded; AVSR subset 257 unique studies: 76 prior, 7 [concurrent], 174 [later], 0 date unresolved. Counts are full-text pattern matches with reference lists removed (mention counts, upper bounds) until read; hits not assigned a design on reading are given as such. Same-group prior decoders: 0.
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: AVSR decoders of the subset classified by feature concatenation, one decoder attention per modality, cross-modal attention, stream weights or reliability weighting, gating, and attention over the modalities; stream-weight hits classified on reading as learned or adaptive where read; citations of the target do not count; same-mechanism designs outside AVSR are deciding priors. Ledger counts: 7,345 unique studies slot-filled for M06; 349 unique AVSR studies pattern match in the published table. Prior (76): concatenation 47; stream weights 41, of which learned or adaptive on reading 4 (frame-dependent from an MLP [[3]](#ref-3), reliabilities mapped by a neural network [[14]](#ref-14), MCE-trained model-dependent [[15]](#ref-15), confidence-based local [[16]](#ref-16)) and 37 not assigned; one decoder attention per modality 1 [[2]](#ref-2); gating 1; attention over the modalities 0; cross-modal attention 0. [Concurrent] (7): attention over the modalities 1 hit, a citation, 0 designs. Outside the subset, read: [[4]](#ref-4); named by the target as closest (Sec. 2.4): [[7]](#ref-7), [[8]](#ref-8). Full-text pattern for modality or multimodal attention across all ledger studies: 58 studies, 0 prior designs. Read in full: [[3]](#ref-3), [[9]](#ref-9), [[4]](#ref-4), [[2]](#ref-2) (prior); [[6]](#ref-6), [[5]](#ref-5) (state of the art); [[13]](#ref-13) ([later]). Known-item recall 1.0 (3 of 3 cited AVSR fusion works).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the same subset classified by additive noise at stated SNRs, babble, white or Gaussian noise, run variability or significance testing, and degraded-video tests; significance across speakers counts as variability. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique AVSR studies pattern match in the published table. Prior (76): stated SNR 46 (43 without a variability match), white or Gaussian 36, babble 29, run variability 4 (significance tests; repeated initialisations 0), degraded-video tests 4 hits (1 design on reading, noise in both modalities [[10]](#ref-10); 3 not assigned). [Concurrent] (7): run variability 1. Read: [[9]](#ref-9), [[10]](#ref-10) (prior); [[12]](#ref-12) ([concurrent]); [[11]](#ref-11) (state of the art). Known-item recall 1.0 (published table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhou, P., Yang, W., Chen, W., Wang, Y., Jia, J. “Modality Attention for End-to-End Audio-visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 6565-6569. doi:[10.1109/ICASSP.2019.8683733](https://doi.org/10.1109/ICASSP.2019.8683733). arXiv:[1811.05250](https://arxiv.org/abs/1811.05250). Target. [wiki: arxiv-1811.05250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.05250/article.md)
2. <a id="ref-2"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; WLAS, one decoder attention per modality, context vectors concatenated; input types sampled during training against audio dominance (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
3. <a id="ref-3"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Interspeech*, 2014, 1144-1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). Prior, deciding prior for M06; frame-dependent stream weights estimated by an MLP from reliability measures. [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md) [wiki: isca-abdelaziz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14_interspeech/article.md)
4. <a id="ref-4"></a>Hori, C., Hori, T., Lee, T., Zhang, Z., Harsham, B., Hershey, J. R., et al. “Attention-Based Multimodal Fusion for Video Description.” *IEEE International Conference on Computer Vision (ICCV)*, 2017, 4203-4212. doi:[10.1109/ICCV.2017.450](https://doi.org/10.1109/ICCV.2017.450). arXiv:[1701.03126](https://arxiv.org/abs/1701.03126). Prior, deciding prior for M06; per-modality attention followed by softmax weights over the modality context vectors at each decoder step (video description).
5. <a id="ref-5"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Table 3 tabulates LRS3 WER under 0 dB NoiseX babble, including 1.9% for LP Conformer (100k h) (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
6. <a id="ref-6"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). LRS3-TED WER under 0 dB babble, audio-only 6.1% and audio-visual 2.9% in the same recipe, 90k h, features concatenated (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
7. <a id="ref-7"></a>Kim, S., Lane, I. “End-to-End Speech Recognition with Auditory Attention for Multi-Microphone Distance Speech Recognition.” *Interspeech*, 2017, 3867-3871. doi:[10.21437/Interspeech.2017-1536](https://doi.org/10.21437/Interspeech.2017-1536). Prior; attention over microphone channels in end-to-end ASR; named by the target as most similar (target ref. 28, Sec. 2.4).
8. <a id="ref-8"></a>Braun, S., Neil, D., Anumula, J., Ceolini, E., Liu, S. “Multi-channel Attention for End-to-End Speech Recognition.” *Interspeech*, 2018, 17-21. doi:[10.21437/Interspeech.2018-1301](https://doi.org/10.21437/Interspeech.2018-1301). Multi-channel attention in end-to-end ASR; named by the target as most similar (target ref. 27, Sec. 2.4). [concurrent]
9. <a id="ref-9"></a>Wand, M., Vu, N. T., Schmidhuber, J. “Investigations on End-to-End Audiovisual Fusion.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 3041-3045. doi:[10.1109/ICASSP.2018.8461900](https://doi.org/10.1109/ICASSP.2018.8461900). arXiv:[1804.11127](https://arxiv.org/abs/1804.11127). Prior, deciding prior for M06 and M12; end-to-end fusion without explicit reliability model, noise-dependent saliency, t-tests across speakers. [wiki: arxiv-1804.11127](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1804.11127/article.md)
10. <a id="ref-10"></a>Seymour, R., Stewart, D., Ming, J. “Audio-Visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors.” *Interspeech*, 2007, 654-657. doi:[10.21437/Interspeech.2007-282](https://doi.org/10.21437/Interspeech.2007-282). Prior; tests with noise in both modalities (M12). [wiki: isca-seymour07-mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07-mwsp/article.md) [wiki: isca-seymour07_mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07_mwsp/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Mean and standard deviation over three random seeds on clean low-resource LRS3 (App. Table 13); NOISEX babble from 10 to -5 dB with no noise in training (Table 1) (M12). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
12. <a id="ref-12"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Tests with eight noise types besides babble (M12). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)
13. <a id="ref-13"></a>Yu, W., Zeiler, S., Kolossa, D. “Fusing Information Streams in End-to-End Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 3430-3434. doi:[10.1109/ICASSP39728.2021.9414553](https://doi.org/10.1109/ICASSP39728.2021.9414553). arXiv:[2104.09482](https://arxiv.org/abs/2104.09482). Time-variant reliability information fed to the fusion (M06). [later] [wiki: arxiv-2104.09482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.09482/article.md)
14. <a id="ref-14"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Prior; neural-network mapping of stream reliabilities to integration weights (M06). [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
15. <a id="ref-15"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-Visual Speech Recognition Using MCE-based HMMs and Model-Dependent Stream Weights.” *International Conference on Spoken Language Processing (ICSLP)*, 2000, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; MCE-trained model-dependent stream weights (M06). [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
16. <a id="ref-16"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; adaptive local stream weights from single-modality confidence (M06). [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.
- [Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models](../lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation/) (2019). 54.62% on AVLetters letters, about ten points below the best earlier same-split result without audio (65.13%); its model ranking is a test-set pick, its augmentation gain unsized.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
