# MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition

He Wang, Pengcheng Guo, Pan Zhou, Lei Xie. ICASSP 2024. [doi:10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769) [arXiv:2401.03424](https://arxiv.org/abs/2401.03424)

## Verdict

The paper [[1]](#ref-1) repeats the authors' cross-attention fusion block [[2]](#ref-2) inside both encoders (M06), with Inter-CTC on the inner outputs (M02). In-encoder cross-attention predates it in multi-talker ASR and keyword spotting [[3]](#ref-3), [[4]](#ref-4), though none of the 134 prior AVSR decoders uses it (Appendix); on one corpus with no spread reported, M06 is standard. The fusion gain is not isolated: output-only cross-attention matches Add fusion (26.4% vs 26.5% Eval CER, Tables 2-3), so the 2.4-point gain belongs to the inner modules together with their Inter-CTC losses, which no baseline receives (Sec. 2.3, 3.3.2). The "new SOTA" needs ROVER over unnamed systems (29.13% vs 29.58% Evalsd cpCER); the single system scores 30.57% (Table 4). The best MISP2022 single system now scores 28.55%, also with cross-attention inside the encoder [[5]](#ref-5) [concurrent]. Gains the paper calls relative are absolute differences, which understates them (inference).

## Against the field, component by component

### M06 Fusion: cross-attention inside the encoders

**Usual approach:** The 134 prior AVSR decoders fuse encoder outputs: concatenation is named in 89 and cross-attention in 11 (pattern match), with no in-encoder cross-attention design on reading (Appendix); typical are MLP fusion [[6]](#ref-6) and SLCA [[2]](#ref-2). The paper moves the block inside both encoders at three depths (Sec. 2.3).

**State of the art:** In 2024 the best MISP2022 session-level single system reaches 28.55% cpCER with 1000 hours, its own diarization and the layer-wise cross-attention encoder of [[7]](#ref-7) [[5]](#ref-5) [concurrent]. MLCA's 30.57% and 29.13% are 2.02 and 1.07 points higher (6.6% and 3.7% relative), under a different diarization (inference).

The authors claim "the first attempt to integrate the cross-attention module into the intermediate layer of modality encoders" (Sec. 1). Query Vision placed visual cross-attention inside every speech-encoder layer [[3]](#ref-3), and the same group's VE-KWS built each modality's Transformer layer from self- plus cross-attention [[4]](#ref-4); the paper cites both (Appendix). New is the symmetric two-encoder form, published concurrently by two groups [[7]](#ref-7), [[8]](#ref-8), the latter lowering dev22sd cpCER from 29.7% to 28.2%. Against Add and MLP the Evalsd gain is moderate (30.6% vs 32.5% and 32.8%, Table 2). Standard.

### M02 Training-only supervision: Inter-CTC on fusion outputs

**Usual approach:** 133 of 134 prior AVSR decoders put losses on the final output only; AVEC adds intermediate CTC [[9]](#ref-9) (pattern match, read, Appendix). On MISP2022 the rank-3 entry [[10]](#ref-10) already used it, as tabulated by [[5]](#ref-5).

**State of the art:** In 2024 the 28.55% system uses intermediate CTC at layers 3, 6, 9 and 12 [[5]](#ref-5) [concurrent].

Table 3 removes loss and module together and Add and MLP carry no stated intermediate loss (Sec. 3.3.2): the share of supervision in the gain is unmeasured. Standard.

### M07 Use-time combination: ROVER

**Usual approach:** ROVER is named in 3 of 134 prior AVSR decoders (pattern match, Appendix), but on MISP2022 the rank-2 and rank-3 entries report it (Table 4); the authors' SLCA fused five systems, three audio-only [[2]](#ref-2).

**State of the art:** In 2024, 28.06% cpCER after ROVER over three named systems [[5]](#ref-5) [concurrent].

ROVER members are not named (Sec. 3.3.4). The rank-1 entry [[11]](#ref-11) used 3300 training hours against 1300 [[5]](#ref-5); its 0.45-point deficit to MLCA with ROVER is smaller than its 0.99-point lead over the single MLCA system (inference). Standard.

### M12 Evaluation: segmentation and the size of the gains

**Usual approach:** One value per condition without spread, in at least 107 of 134 prior AVSR decoders (pattern match, Appendix). The paper follows it, reporting oracle and diarized scores (Tables 1-3).

**State of the art:** 28.55% single-system cpCER in 2024 [[5]](#ref-5) [concurrent]; no [later] MISP2022 result (Appendix).

Eval CER 26.5% to 24.1% is called "2.4% ... relative" (Sec. 3.3.2) but is 9.1% relative; the 3.81 and 3.17 against SLCA (Sec. 3.3.4) are 12.8% and 9.4% relative (inference). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | MISP2022 home-TV conversations | Voiced speech | – | standard |
| M02 Training-only supervision | Inter-CTC on inner fusion outputs | Final-output losses, among 134 prior (pattern match 133) | [[5]](#ref-5) 28.55%, intermediate CTC (2024) | standard |
| M03 Training and adaptation | Enhanced and simulated audio (about 1300 h); ASR/VSR initialisation | Supervised AV training | – | standard |
| M04 Use-time action | Voiced far-field speech, offline | Voiced speech | – | standard |
| M05 Sensors | Far-field audio; 112x112 lip crops | Camera plus microphone | – | standard |
| M06 Processing and decoding | Cross-attention inside both encoders at three depths | Concatenation, among 134 prior (pattern match 89) | [[5]](#ref-5) 28.55% cpCER (2024) | standard |
| M07 Lexicon and LM | ROVER, members not stated | Single system, among 134 prior (pattern match 131) | [[5]](#ref-5) 28.06% after ROVER (2024) | standard |
| M08 Output | Mandarin characters | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | MISP2022 transcripts; oracle and diarized segments | Challenge split | – | standard |
| M12 Evaluation | Oracle Dev/Eval CER, diarized Evalsd cpCER | No spread, among 134 prior (pattern match 107) | [[5]](#ref-5) 28.55% cpCER (2024) | standard |
| M13 Device and cost | Parameter counts | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "first attempt" (Sec. 1): prior in cited works (M06, Appendix).
- "new SOTA" (Abstract, Sec. 3.3.4) needs ROVER; single system 30.57% vs 29.58% (Table 4).
- Add and MLP grow to 27 and 12 layers (Sec. 3.3.2) while MLCA starts from 24- and 9-layer ASR and VSR models (Sec. 3.2); initialisation of the enlarged encoders is not stated.
- The gain over SLCA (Table 4) also swaps Branchformer for E-Branchformer (Sec. 2.3), worth 0.6 Evalsd points for audio alone (33.9% vs 33.3%, Table 1) (inference).
- Over audio-only, Add gains 0.8 Evalsd points and MLCA 2.7 (Tables 1-2) (inference); the authors concede VSR stays at 84.6% Eval CER (Sec. 3.3.1).

## What the field needs next

- M06 and M02: in-encoder cross-attention with and without Inter-CTC, against Add and MLP with the same losses, over seeds.
- M06: symmetric against one-directional in-encoder cross-attention [[3]](#ref-3), [[8]](#ref-8) in one MISP2022 recipe.
- M07 and M12: single-system cpCER under one shared diarization, ROVER members named.

## Questions for the authors

- Which systems enter the ROVER combination, and are audio-only systems among them?
- How were the enlarged Add and MLP encoders initialised; did they use Inter-CTC?
- How many runs underlie Tables 2-4, and how were checkpoints chosen?
- Which beam size, CTC weight and language model were used?

## Appendix: literature search

- Dating: target first public 2024-01 (arXiv:2401.03424); prior before 2023-07, [concurrent] 2023-07 to 2024-07, [later] after 2024-07; month from the arXiv id or venue, else year (2023-2024 year-only: date unresolved).
- Population: one shared population of lip-reading, VSR and AVSR decoders named in title or ledger, with surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis and keyword spotting removed by title or on reading, challenge system descriptions with a recogniser kept, versions merged, target excluded; AVSR subset 256 unique studies (134 prior, 23 [concurrent], 86 [later], 13 date unresolved). Counts are full-text pattern matches with reference lists removed (upper bounds) until read.
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: AVSR decoders of the shared population classified by feature concatenation, cross-attention and fusion inside the encoder layers; in-encoder hits count as designs only after reading; citations of the target do not count; target-cited multi-talker and keyword-spotting systems outside the subset read as deciding priors. Ledger counts: 7,345 unique studies slot-filled for M06; 349 unique AVSR studies pattern match in the published table. Prior (134): concatenation 89, cross-attention 11, in-encoder fusion 2 hits and 0 designs on reading. [Concurrent] (23): in-encoder fusion 5 hits, 3 designs on reading ([[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5)). Outside the subset, read: [[3]](#ref-3), [[4]](#ref-4). Named by citation: [[10]](#ref-10). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2) (prior); [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5) (state of the art). Known-item recall 0.5 (2 of 4 target-cited fusion works fall inside the AVSR subset); published table known-item recall 1.0.
- M02, intermediate-ctc-supervision-avsr (published table, appended). Inclusion rule: AVSR decoders of the shared population classified by intermediate or Inter CTC losses; hits read; a final-output CTC loss does not count. Ledger counts: 31 unique studies slot-filled for M02; 404 unique studies pattern match in the published table. Prior (134): 1 hit, used ([[9]](#ref-9)). [Concurrent] (23): 2 hits, 1 used ([[5]](#ref-5)). Read in full: [[9]](#ref-9) (prior); [[5]](#ref-5) (state of the art).
- M07, avsr-rover-system-combination (new topic). Inclusion rule: AVSR decoders of the shared population classified by ROVER or recogniser output voting at use time; hits read as used or mentioned; single-system and combined scores kept apart. Ledger counts: 119 unique studies slot-filled for M07; 5 unique studies pattern match on the ledger, target included. Prior (134): 3 hits, 2 used ([[2]](#ref-2) and one audio-only plus video-only combination), so 131 report single systems. [Concurrent] (23): 2 hits, both used ([[7]](#ref-7), [[5]](#ref-5)). Read in full: [[2]](#ref-2) (prior); [[5]](#ref-5) (state of the art). Known-item recall 1.0.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: AVSR decoders of the shared population classified by run-to-run variability (seeds, repeated runs, standard deviation, intervals, significance tests), MISP and cpCER; MISP2022 results compared only at the same segmentation and combination state. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique AVSR studies pattern match in the published table. Prior (134): run variability 27 hits (upper bound), so at least 107 report one value per condition; MISP 2, cpCER 1 ([[2]](#ref-2)). [Concurrent] (23): cpCER 2 ([[8]](#ref-8), [[5]](#ref-5)). [Later] (86): MISP 9, cpCER 0. Read in full: [[5]](#ref-5), [[8]](#ref-8) (state of the art). Known-item recall 1.0 (published table).

## References

Numbered by first citation. BibTeX in the same order and keys: [mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition.bib](mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Target. [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
2. <a id="ref-2"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior, same group; single-layer cross-attention (SLCA) fusion, MISP2022 rank 2. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
3. <a id="ref-3"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Prior, cited by the target; Query Vision cross-attention inside each speech-encoder layer. [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
4. <a id="ref-4"></a>Zhang, A., Wang, H., Guo, P., Fu, Y., Xie, L., Gao, Y., et al. “VE-KWS: Visual Modality Enhanced End-to-End Keyword Spotting.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096858](https://doi.org/10.1109/ICASSP49357.2023.10096858). arXiv:[2302.13523](https://arxiv.org/abs/2302.13523). Prior, same group; per-modality Transformer layer with cross-attention (keyword spotting). [wiki: arxiv-2302.13523-vekws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.13523-vekws/article.md)
5. <a id="ref-5"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27435-27445. doi:[10.1109/CVPR52733.2024.02591](https://doi.org/10.1109/CVPR52733.2024.02591). arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). Concurrent; best MISP2022 session-level cpCER found (single system and ROVER). [concurrent] [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
6. <a id="ref-6"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; encoder-output fusion by MLP over concatenated features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
7. <a id="ref-7"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023, 2627-2632. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Concurrent; layer-wise cross-attention fusion encoder (MISP2021). [concurrent] [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
8. <a id="ref-8"></a>Yu, F., Wang, H., Ma, Z., Zhang, S. “Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 7940-7944. doi:[10.1109/ICASSP48485.2024.10447487](https://doi.org/10.1109/ICASSP48485.2024.10447487). arXiv:[2312.08850](https://arxiv.org/abs/2312.08850). Concurrent; cross-layer attention fusion after each visual encoder layer, MISP2022. [concurrent] [wiki: arxiv-2312.08850](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.08850/article.md)
9. <a id="ref-9"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; intermediate CTC losses in AVSR encoders. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
10. <a id="ref-10"></a>Li, T., Zhou, H., Wang, J., Hong, Q., Li, L. “The XMU System for Audio-Visual Diarization and Recognition in MISP Challenge 2022.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095693](https://doi.org/10.1109/ICASSP49357.2023.10095693). Prior, named by citation (target ref. 14); MISP2022 rank 3.
11. <a id="ref-11"></a>Xu, G., Wang, X., Wang, S., Yuan, J., Guo, W., Li, W., et al. “The NIO System for Audio-Visual Diarization and Recognition in MISP Challenge 2022.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095577](https://doi.org/10.1109/ICASSP49357.2023.10095577). Prior, named by citation (target ref. 18); MISP2022 rank 1.
