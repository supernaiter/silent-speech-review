# Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition

Y. Rimada, K. L. Mrinh, Chuonghan. National Journal of Speech and Audio Signal Processing 2(3):26-33, 2026. [Article page](https://ecejournals.in/index.php/NJSAP/article/view/552); DOI as printed: [10.17051/NJSAP/02.03.04](https://doi.org/10.17051/NJSAP/02.03.04) (does not resolve)

## Verdict

The headline, 6.2% WER clean and 29.3% at -5 dB [[1]](#ref-1), cannot be placed on any benchmark at publication or today, because the test corpus is named only as "e.g., LRS2 / GRID" (Table 2); read as LRS2, its clean 6.2% trails the 4.2% of Ma et al. with LRS2-only training in 2021 [[2]](#ref-2) and the 1.4% of Whisper-Flamingo today [[3]](#ref-3), and read as GRID with held-out speakers, its visual-only 32.5% is about three times LipNet's 11.4% [[4]](#ref-4)<!--calc-->. Its one changed component, cross-modal attention in both directions, is standard: 24 of 231 earlier AVSR decoders already fuse by cross-modal attention and 5 do so in both directions, among them MLCA-AVSR [[5]](#ref-5), which the paper cites (Appendix). Its gain over concatenation, 0.6 points clean and 6.6 at -5 dB<!--calc-->, is measured against a baseline that at -5 dB is worse than the visual-only model (35.9% against 33.4%). Table 3 also contradicts the method: the visual-only WER rises from 32.5% to 33.4% as only the audio SNR falls, although acoustic corruption "did not affect the visual stream" (Sec. 5). Seeds and significance are asserted (Sec. 6) with no spread or test, and real-time factor, parameter count, CER and ablation values are announced without values (Secs. 4, 7; Fig. 4).

## Against the field, component by component

### M06 Processing: cross-modal attention fusion in both directions

**Usual approach:** 207 of 231 earlier AVSR decoders fuse without cross-modal attention, by concatenation, stream weights, gates or a shared encoder (Appendix), as in the Conformer system of Ma et al. [[2]](#ref-2). The paper lets audio embeddings query visual keys and values and visual embeddings query audio (Sec. 3).

**State of the art:** on the nearest named benchmark, clean LRS2, Whisper-Flamingo (2024) reaches 1.4% audio-visual WER with a large pre-trained recogniser [[3]](#ref-3); with LRS2-only training Ma et al. reached 4.2% in 2021 [[2]](#ref-2). If the corpus is LRS2, the paper's 6.2% is behind both; under noise no matched comparison exists, since neither corpus nor noise recordings (Sec. 5) are named.

The design has earlier instances (Appendix). NPU-ASLP [[6]](#ref-6) used two cross-attention layers, "each of which takes one modality as the Query vector and the other modality as Key/Value vectors" (Sec. 2); MLCA-AVSR [[5]](#ref-5) placed such layers at several encoder depths; CMA [[7]](#ref-7) paired audio-to-video with video-to-audio attention for noisy speech. The router-gated fusion of Lim et al. [[8]](#ref-8), cited in Sec. 1, adds a token-wise audio reliability gate that the target lacks. The authors frame the contribution as an integrated protocol checked across SNRs rather than a new mechanism (Sec. 1), which is fair.

The visual front-end is "a 3D convolutional neural network or a ResNet-based backbone" followed by "a bidirectional LSTM or a transformer-based temporal encoder" (Sec. 3), so the model behind Table 3 is not specified. Over concatenation the attention gains 0.6 points clean (8.8% relative), 3.9 at 0 dB (15.2%) and 6.6 at -5 dB (18.4%)<!--calc-->; the ablations appear only as bars (Fig. 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech of an unnamed corpus | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; joint CTC/attention loss | Transcript supervision | – | standard |
| M03 Training and adaptation | Multi-condition noise training; data size and pre-training unstated | Noise-augmented training | – | not reported |
| M04 Use-time action | Voiced speech; noise added to the audio only | Voiced speech | – | standard |
| M05 Sensors | Microphone and lip crops | Camera plus microphone | – | standard |
| M06 Processing and decoding | Cross-modal attention in both directions; hybrid CTC/attention decoder | Fusion without cross-modal attention (207) | – | standard |
| M07 Lexicon and LM | No language model mentioned | Varies | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Corpus transcripts; corpus unnamed | Corpus transcripts | – | standard |
| M12 Evaluation | WER at six SNRs; corpus, noise and run spread not given | WER on a named corpus and noise set | – | not reported |
| M13 Device and cost | Real-time factor and footprint claimed, no values | Offline benchmark | – | not reported |

## Where the claims outrun the evidence

- **Unnamed test set.** Sec. 5 names LRS2 and GRID only as commonly used corpora, with no speaker counts, split sizes or noise corpus (Table 2), so Table 3 cannot be set against any published system.
- **Visual-only row.** The visual-only WER moves with the audio SNR (Table 3) while the visual input is unchanged (Sec. 5): either the row is not from a visual-only model or the test sets differ between SNRs.
- **Profile against known systems.** Read as LRS2, a visual-only 32.5% would beat the 39.1% of Ma et al. under LRS2-only training [[2]](#ref-2) while the audio-only 7.1% trails their 4.3%, an unusual pairing for an unspecified lip encoder.
- **Relative gains.** The 25-30% figure at 0 and -5 dB (Sec. 6) holds against the audio-only Conformer (28.6% and 28.9%); the 12-18% figure at moderate levels names no baseline and matches the concatenation baseline (13.8% at 20 dB to 16.3% at 10 dB)<!--calc-->.
- **Statistics.** Sec. 6 claims repetition "with numerous randomization seeds" and significant reductions at 5, 0 and -5 dB, but gives no run count, deviation, interval or test; the 0.6-point clean lead over concatenation most needs them<!--calc-->.
- **Cost.** Sec. 7 introduces the real-time factor and claims a small footprint without values for either; CER is defined in Sec. 4 with no CER value in Sec. 6.

## What the field needs next

- M12: noise-robust fusion tested on a named corpus and noise set, for example LRS3 with MUSAN babble at -10 to 10 dB as in CMA [[7]](#ref-7).
- M06: cross-modal attention in both directions tested against one direction and against reliability-gated cross-attention [[8]](#ref-8) on one backbone with the same training data.
- M13: parameter count and real-time factor of the fusion module, since efficiency is the stated aim (Sec. 1).

## Questions for the authors

- Which corpus, speakers and split sizes produced Table 3?
- Which noise recordings were mixed in, the same for every system?
- Why does the visual-only WER change with the audio SNR?
- Which visual front-end and temporal encoder were used, and was any part pre-trained?
- How many seeds were run, with what standard deviations, and which significance test?
- What are the parameter count, real-time factor, CER and the ablation values of Fig. 4?

## Appendix: literature search

- Dating and population: target first public 2026-07 (journal issue Jul-Sep 2026, article page dated 21 July 2026); prior before 2026-01, [concurrent] 2026-01 to 2027-01. One population: AVSR decoders named in the title or study summary, with surveys, datasets without decoders, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed, versions merged by arXiv number and title, target excluded: 272 unique studies (231 prior, 38 [concurrent], 3 date unresolved).
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: decoders of the population classified by whether stream fusion uses cross-modal attention in which one stream's features query the other's (one direction) or each stream queries the other (both directions); keyword matches in the main text classified at the matching passage; related-work mentions, reference entries, decoder cross-attention over a fused encoder output, attention to non-lip context and non-recognition tasks excluded. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies with keyword matches. In this population, 46 keyword matches among 230 prior studies, all classified, plus one multi-talker decoder classified directly. Cross-modal attention fusion: 24 of 231 prior; both directions 5 (among them [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7)); one direction 15 (among them [[3]](#ref-3), [[8]](#ref-8)); other 4. Usual design, fusion without cross-modal attention: 207 of 231. Cited by the target with no source text in the collection: unified cross-modal attention (journal version of [[9]](#ref-9)) and AFT-SAM. Known-item recall: 11 of 11 AVSR decoders cited by the target and present in the collection are in the population (1.0). Read at the matching passage: [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [attention-guided-audio-visual-fusion-model-for-noise-robust-speech-recognition.bib](attention-guided-audio-visual-fusion-model-for-noise-robust-speech-recognition.bib).

1. <a id="ref-1"></a>Rimada, Y., Mrinh, K. L., Chuonghan “Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition.” *National Journal of Speech and Audio Signal Processing*, 2026, 2(3), 26-33. <https://ecejournals.in/index.php/NJSAP/article/view/552> Target; journal issue Jul-Sep 2026, article page dated 21 July 2026; DOI printed on the article: 10.17051/NJSAP/02.03.04. [wiki: njsap-02-03-04-attention-av-fusion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/njsap-02-03-04-attention-av-fusion/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; cited by the target as [10]; LRS2 results in Table 3. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
3. <a id="ref-3"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; 1.4% audio-visual WER on clean LRS2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
4. <a id="ref-4"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; cited by the target as [2]; GRID unseen-speaker WER in Table 2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
5. <a id="ref-5"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cited by the target as [13]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
6. <a id="ref-6"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior; cross-attention fusion in both directions. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
7. <a id="ref-7"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; audio-to-video and video-to-audio cross-modal attention. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
8. <a id="ref-8"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025, 1-7. doi:[10.1109/ASRU65441.2025.11434748](https://doi.org/10.1109/ASRU65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; cited by the target as [8]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-noise-robust-audio-visual-speech-recognition-via-router-gated-cross-modal-feature-fusion) [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
9. <a id="ref-9"></a>Li, J., Li, C., Wu, Y., Qian, Y. “Robust Audio-Visual ASR with Unified Cross-Modal Attention.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096893](https://doi.org/10.1109/ICASSP49357.2023.10096893). Prior; conference version of the journal article the target cites as [7] (IEEE/ACM TASLP 32:1941-1953, 2024, doi:10.1109/TASLP.2024.3375641).
