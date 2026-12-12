# MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition

He Wang, Pengcheng Guo, Pan Zhou, Lei Xie. ICASSP 2024. [doi:10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769) [arXiv:2401.03424](https://arxiv.org/abs/2401.03424)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | MISP2022 home-TV conversations | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Inter-CTC on inner fusion outputs | No intermediate-CTC match, among 135 prior |  | ● Standard (Prior in AVSR [@burchi2023avec]; gain not separated from fusion.) |
| M03 Train / calibrate | Enhanced and simulated audio (about 1300 h); ASR/VSR initialisation | Supervised AV training |  | ● Standard (Unchanged (SLCA).) |
| M04 Use-time act | Voiced far-field speech, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Far-field audio; 112x112 lip crops | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Cross-attention inside both encoders at three depths | Concatenation named, among 135 prior | 90 of 135 | ● Standard (1 prior in-encoder design (Query Vision); one corpus, no spread.) |
| M07 Runtime aids | ROVER, members not stated | No ROVER match, among 135 prior |  | ● Standard (Single and fused scores kept apart.) |
| M08 Output | Mandarin characters | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | MISP2022 transcripts; oracle and diarized segments | Challenge split |  | ● Standard (Unchanged.) |
| M12 Evaluation | Oracle Dev/Eval CER, diarized Evalsd cpCER | No spread, among 135 prior | 108 of 135 | ● Standard (Absolute gains labelled relative.) |
| M13 Hardware & limits | Parameter counts | Rarely reported |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) places an improved form of the authors' cross-attention block [[2]](#ref-2) inside both encoders (M06) with Inter-CTC (M02). In-encoder cross-attention predates it in AVSR, 1 of 135 prior decoders (Query Vision [[3]](#ref-3), Appendix), and in keyword spotting [[4]](#ref-4); on one corpus with no spread reported, M06 is standard. The fusion gain is not isolated: output-only cross-attention matches Add fusion (26.4% vs 26.5% Eval CER, Tables 2-3), so the 2.4-point gain belongs to the inner modules with their Inter-CTC losses, which no baseline is stated to receive (Sec. 2.3, 3.3.2). The "new SOTA" rests on ROVER over unnamed systems (29.13% vs 29.58% Evalsd cpCER), as the Abstract and Sec. 3.3.4 state and Sec. 1 omits; the single system scores 30.57% (Table 4). The best MISP2022 single system scores 28.55% (own diarization, 1,000 h) [[5]](#ref-5) [concurrent].

## Against the field, component by component

### M06 Fusion: cross-attention inside the encoders

**Usual approach:** Of 135 prior AVSR decoders, 90 name concatenation and 11 cross-attention (overlapping; the rest not assigned a design), e.g. MLP fusion [[6]](#ref-6) and SLCA [[2]](#ref-2) on encoder outputs; early fusion into a shared encoder also exists (target Sec. 1). In-encoder cross-attention: 1 design on reading (Appendix).

**State of the art:** In 2024 the best MISP2022 session-level single system reaches 28.55% cpCER with 1,000 h, its own diarization and N = 3 fusion layers after the CMFE recipe [[7]](#ref-7) (Sec. 6 of [[5]](#ref-5)) [concurrent]. MLCA's single system (30.57%) trails it by 2.02 points (7.1% relative), and after ROVER (29.13% vs 28.06%) by 1.07 points (3.8%), under a different diarization<!--calc-->.

The authors claim "To the best of our knowledge, this is the first attempt to integrate the cross-attention module into the intermediate layer of modality encoders and simultaneously conduct modality fusion during representation learning" (Sec. 1). Query Vision put visual cross-attention inside every speech-encoder layer [[3]](#ref-3), and the authors' own VE-KWS paired self- and cross-attention in a single layer per modality [[4]](#ref-4); the paper cites both as fusion of fully encoded representations (Sec. 1, Appendix). New is cross-attention in both directions at several depths; the [concurrent] in-encoder designs are audio-dominated [[7]](#ref-7) or visual-only queries on the audio output [[8]](#ref-8). Standard.

### M02 Training-only supervision: Inter-CTC on fusion outputs

**Usual approach:** 134 of 135 prior AVSR decoders have no intermediate-CTC match; AVEC adds intermediate CTC [[9]](#ref-9) (read, Appendix). On MISP2022 the rank-3 entry [[10]](#ref-10) used it, as tabulated by [[5]](#ref-5).

**State of the art:** In 2024 the 28.55% system uses intermediate CTC at layers 3, 6, 9 and 12 [[5]](#ref-5) [concurrent].

Table 3 removes loss and module together and Add and MLP carry no stated intermediate loss (Sec. 3.3.2): the share of supervision in the gain is unmeasured. Standard.

### M07 Use-time combination: ROVER

**Usual approach:** ROVER is named in 3 of 135 prior AVSR decoders (Appendix), but MISP2022 ranks 2-3 use it (Table 4); the authors' SLCA fused five systems, three audio-only [[2]](#ref-2).

**State of the art:** In 2024, 28.06% cpCER after ROVER over three named systems, one audio-only [[5]](#ref-5) [concurrent].

The rank-1 entry [[11]](#ref-11) used 3,300 h [[5]](#ref-5) (3,498 h in [[8]](#ref-8)) against about 1,300 for MLCA; its 0.45-point deficit to MLCA with ROVER is smaller than its 0.99-point lead over the single MLCA system<!--calc-->; diarization differs and the rank-1 combination state is not stated. Standard.

### M12 Evaluation: segmentation and the size of the gains

**Usual approach:** One value per condition without spread, in at least 108 of 135 prior AVSR decoders (Appendix). The paper follows it (Tables 1-3).

**State of the art:** 28.55% single-system cpCER in 2024 (own diarization, far-field) [[5]](#ref-5) [concurrent]; none of 9 [later] MISP matches reports MISP2022 (Appendix).

Every "relative" gain (Abstract, Secs. 3.3.1-3.3.4) is an absolute difference: Eval CER 26.5% to 24.1%, called "2.4% ... relative" (Sec. 3.3.2), is 9.1%; the 3.81 and 3.17 against SLCA are 12.8% and 9.4%<!--calc-->. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | MISP2022 home-TV conversations | Voiced speech | – | standard |
| M02 Training-only supervision | Inter-CTC on inner fusion outputs | No intermediate-CTC match, among 135 prior | [[5]](#ref-5) 28.55%, intermediate CTC (2024) | standard |
| M03 Training and adaptation | Enhanced and simulated audio (about 1300 h); ASR/VSR initialisation | Supervised AV training | – | standard |
| M04 Use-time action | Voiced far-field speech, offline | Voiced speech | – | standard |
| M05 Sensors | Far-field audio; 112x112 lip crops | Camera plus microphone | – | standard |
| M06 Processing and decoding | Cross-attention inside both encoders at three depths | Concatenation named, among 135 prior (90) | [[5]](#ref-5) 28.55% cpCER (2024) | standard |
| M07 Lexicon and LM | ROVER, members not stated | No ROVER match, among 135 prior | [[5]](#ref-5) 28.06% after ROVER (2024) | standard |
| M08 Output | Mandarin characters | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | MISP2022 transcripts; oracle and diarized segments | Challenge split | – | standard |
| M12 Evaluation | Oracle Dev/Eval CER, diarized Evalsd cpCER | No spread, among 135 prior (108) | [[5]](#ref-5) 28.55% cpCER (2024) | standard |
| M13 Device and cost | Parameter counts | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "first attempt" (Sec. 1): prior in cited works (M06, Appendix).
- "new SOTA" in Sec. 1 drops the ROVER condition; single system 30.57% vs 29.58% (Table 4).
- Add and MLP grow to 27 and 12 layers (Sec. 3.3.2) from 24- and 9-layer models (Sec. 3.2); their initialisation is not stated.
- The gain over SLCA (Table 4) also swaps Branchformer for E-Branchformer (Sec. 2.3), worth 0.6 Evalsd points for audio alone (33.9% vs 33.3%, Table 1)<!--calc-->.
- Over audio-only (Table 1), Add gains 0.8 Evalsd points and MLCA 2.7 (Table 2)<!--calc-->.

## What the field needs next

- M06 and M02: in-encoder cross-attention with and without Inter-CTC, against Add and MLP with the same losses, over seeds.
- M06: two-way against one-way in-encoder cross-attention [[3]](#ref-3), [[8]](#ref-8) in one MISP2022 recipe.
- M07 and M12: single-system cpCER under one shared diarization, ROVER members named.

## Questions for the authors

- Which systems enter the ROVER combination, and are audio-only systems among them?
- How were the enlarged Add and MLP encoders initialised; did they use Inter-CTC?
- How many runs underlie Tables 2-4?
- Which beam size, CTC weight, language model and Eval channels were used?

## Appendix: literature search

- Dating: target first public 2024-01 (arXiv:2401.03424); prior before 2023-07, [concurrent] 2023-07 to 2024-07, [later] after 2024-07; month from the earlier of arXiv id and venue, else year (2023-2024 year-only: date unresolved).
- Population: one shared population of lip-reading, VSR and AVSR decoders named in title or ledger, with surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis and keyword spotting removed when the title or text shows it, challenge system descriptions with a recogniser kept, versions merged, target excluded; AVSR subset 257 unique studies (135 prior, 23 [concurrent], 86 [later], 13 date unresolved). Counts are full-text pattern matches with reference lists removed (upper bounds) until read.
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: AVSR decoders of the shared population classified by feature concatenation, cross-attention and fusion inside the encoder layers; in-encoder hits count as designs only after reading; citations of the target do not count; multi-talker AVSR decoders are in the subset; target-cited keyword-spotting systems outside it read as deciding priors. Ledger counts: 7,345 unique studies slot-filled for M06; 349 unique AVSR studies pattern match in the published table. Prior (135): concatenation 90, cross-attention 11 (overlapping mention counts), in-encoder fusion 3 hits and 1 design on reading ([[3]](#ref-3), one direction). [Concurrent] (23): in-encoder fusion 5 hits, 3 designs on reading ([[7]](#ref-7) audio-dominated, [[8]](#ref-8) visual queries against the audio encoder output, [[5]](#ref-5) after the CMFE recipe); none has both directions at several depths. Outside the subset, read: [[4]](#ref-4) (one layer per modality). Named by citation, as the target describes them: [[10]](#ref-10) (multi-level features, concatenation), [[12]](#ref-12) (cross-attention between encoded representations), [[13]](#ref-13) (concatenated sequences in a shared encoder), [[14]](#ref-14) (multi-layer features, wake-word spotting). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2) (prior); [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5) (state of the art). Known-item recall 0.75 (3 of 4 target-cited fusion works fall inside the AVSR subset; the miss is keyword spotting); published table known-item recall 1.0.
- M02, intermediate-ctc-supervision-avsr (published table, appended). Inclusion rule: AVSR decoders of the shared population classified by intermediate or Inter CTC losses; hits read; a final-output CTC loss does not count. Ledger counts: 31 unique studies slot-filled for M02; 404 unique studies pattern match in the published table. Prior (135): 1 hit, used ([[9]](#ref-9)); 134 have no intermediate-CTC match. [Concurrent] (23): 2 hits, 1 used ([[5]](#ref-5)). Read in full: [[9]](#ref-9) (prior); [[5]](#ref-5) (state of the art).
- M07, avsr-rover-system-combination (new topic). Inclusion rule: AVSR decoders of the shared population classified by ROVER or recogniser output voting at use time; hits read as used or mentioned; single-system and combined scores kept apart. Ledger counts: 119 unique studies slot-filled for M07; 5 unique studies pattern match on the ledger, target included. Prior (135): 3 hits, 2 used ([[2]](#ref-2) and one audio-only plus video-only combination); 132 have no ROVER match, other use-time combination not searched. [Concurrent] (23): 2 hits, both used ([[7]](#ref-7), [[5]](#ref-5)). Read in full: [[2]](#ref-2) (prior); [[5]](#ref-5) (state of the art; one member audio-only). Known-item recall 1.0.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: AVSR decoders of the shared population classified by run-to-run variability (seeds, repeated runs, standard deviation, intervals, significance tests), MISP and cpCER; MISP2022 results compared only at the same segmentation and combination state. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique AVSR studies pattern match in the published table. Prior (135): run variability 27 hits (upper bound), so at least 108 report one value per condition; MISP 2, cpCER 1 ([[2]](#ref-2)). [Concurrent] (23): cpCER 2 ([[8]](#ref-8), [[5]](#ref-5)). [Later] (86): MISP 9, none with a MISP2022 result on reading (MISP2021, MISP-Meeting or citation only); cpCER 0. Read in full: [[5]](#ref-5), [[8]](#ref-8) (state of the art). Known-item recall 1.0 (published table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Target. [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
2. <a id="ref-2"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior, same group; single-layer cross-attention (SLCA) fusion, MISP2022 rank 2. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
3. <a id="ref-3"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Prior, cited by the target; Query Vision cross-attention inside each speech-encoder layer. [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
4. <a id="ref-4"></a>Zhang, A., Wang, H., Guo, P., Fu, Y., Xie, L., Gao, Y., et al. “VE-KWS: Visual Modality Enhanced End-to-End Keyword Spotting.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096858](https://doi.org/10.1109/ICASSP49357.2023.10096858). arXiv:[2302.13523](https://arxiv.org/abs/2302.13523). Prior, same group; per-modality Transformer layer with cross-attention (keyword spotting). [wiki: arxiv-2302.13523-vekws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.13523-vekws/article.md)
5. <a id="ref-5"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27435-27445. doi:[10.1109/CVPR52733.2024.02591](https://doi.org/10.1109/CVPR52733.2024.02591). arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). Concurrent; best reported MISP2022 session-level cpCER (single system and ROVER). [concurrent] [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
6. <a id="ref-6"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; encoder-output fusion by MLP over concatenated features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
7. <a id="ref-7"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023, 2627-2632. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Concurrent; layer-wise cross-attention fusion encoder (MISP2021). [concurrent] [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
8. <a id="ref-8"></a>Yu, F., Wang, H., Ma, Z., Zhang, S. “Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 7940-7944. doi:[10.1109/ICASSP48485.2024.10447487](https://doi.org/10.1109/ICASSP48485.2024.10447487). arXiv:[2312.08850](https://arxiv.org/abs/2312.08850). Concurrent; cross-layer attention fusion after each visual encoder layer, MISP2022. [concurrent] [wiki: arxiv-2312.08850](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.08850/article.md)
9. <a id="ref-9"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; intermediate CTC losses in AVSR encoders. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
10. <a id="ref-10"></a>Li, T., Zhou, H., Wang, J., Hong, Q., Li, L. “The XMU System for Audio-Visual Diarization and Recognition in MISP Challenge 2022.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095693](https://doi.org/10.1109/ICASSP49357.2023.10095693). Prior, named by citation (target ref. 14); MISP2022 rank 3.
11. <a id="ref-11"></a>Xu, G., Wang, X., Wang, S., Yuan, J., Guo, W., Li, W., et al. “The NIO System for Audio-Visual Diarization and Recognition in MISP Challenge 2022.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095577](https://doi.org/10.1109/ICASSP49357.2023.10095577). Prior, named by citation (target ref. 18); MISP2022 rank 1.
12. <a id="ref-12"></a>Wei, L., Zhang, J., Hou, J., Dai, L. “Attentive Fusion Enhanced Audio-Visual Encoding for Transformer Based Robust Speech Recognition.” *Asia-Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC)*, 2020, 638-643. <https://www.apsipa.org/proceedings/2020/pdfs/0000638.pdf> Prior, named by citation (target ref. 9).
13. <a id="ref-13"></a>Li, J., Li, C., Wu, Y., Qian, Y. “Robust Audio-Visual ASR with Unified Cross-Modal Attention.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096893](https://doi.org/10.1109/ICASSP49357.2023.10096893). Prior, named by citation (target ref. 12).
14. <a id="ref-14"></a>Cheng, M., Wang, H., Wang, Y., Li, M. “The DKU Audio-Visual Wake Word Spotting System for the 2021 MISP Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 9256-9260. doi:[10.1109/ICASSP43922.2022.9747216](https://doi.org/10.1109/ICASSP43922.2022.9747216). Prior, named by citation (target ref. 13).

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
- [`components/M02/intermediate-ctc-supervision-avsr.csv`](../../components/M02/intermediate-ctc-supervision-avsr.csv): M02 topic "intermediate-ctc-supervision-avsr", every candidate paper with its decision (31 slot-filled, 404 pattern match, usual design in 137, 5 read in full)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M07/avsr-rover-system-combination.csv`](../../components/M07/avsr-rover-system-combination.csv): M07 topic "avsr-rover-system-combination", every candidate paper with its decision (119 slot-filled, 5 pattern match, 2 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
