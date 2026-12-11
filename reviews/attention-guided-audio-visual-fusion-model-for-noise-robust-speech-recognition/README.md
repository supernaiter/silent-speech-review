# Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition

Y. Rimada, K. L. Mrinh, Chuonghan. National Journal of Speech and Audio Signal Processing 2(3):26-33, 2026. [Article page](https://ecejournals.in/index.php/NJSAP/article/view/552); DOI as printed: [10.17051/NJSAP/02.03.04](https://doi.org/10.17051/NJSAP/02.03.04) (not resolving at doi.org on 2026-12-11)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech of an unnamed corpus | Voiced speech |  | ● Standard |
| M02 Teacher signal | Transcripts; joint CTC/attention loss | Transcript supervision |  | ● Standard |
| M03 Train / calibrate | Multi-condition noise training; data size and pre-training unstated | Noise-augmented training |  | ✕ Not reported (Not stated (Sec. 5).) |
| M04 Use-time act | Voiced speech; noise added to the audio only | Voiced speech |  | ● Standard |
| M05 Sensing | Microphone and lip crops | Camera plus microphone |  | ● Standard |
| M06 Decoding | Cross-modal attention in both directions; hybrid CTC/attention decoder | No cross-modal attention fusion | 204 of 204 | ● Standard (6 earlier decoders use both directions [@guo2023npuaslp] [@wang2024mlca] [@liu2020lipgraph].) |
| M07 Runtime aids | No language model mentioned | Varies |  | ● Standard |
| M08 Output | Text | Text |  | ● Standard |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Corpus transcripts; corpus unnamed | Corpus transcripts |  | ● Standard |
| M12 Evaluation | WER at six SNRs; corpus, noise and run spread not given | WER on a named corpus and noise set |  | ✕ Not reported (Visual-only WER varies with audio SNR (Table 3).) |
| M13 Hardware & limits | Real-time factor and footprint claimed, no values | Offline benchmark |  | ✕ Not reported (No parameter count or real-time factor (Sec. 7).) |

</details>

## Verdict

The headline, 6.2% WER clean and 29.3% at -5 dB [[1]](#ref-1), cannot be placed on any benchmark at publication or today, because the test corpus is named only as "e.g., LRS2 / GRID" (Table 2); read as LRS2, its clean 6.2% trails the best prior result, still the best today, 1.4% for Whisper-Flamingo with Whisper pre-training (2024) [[2]](#ref-2), and 4.2% for Ma et al. with LRS2-only training (2021) [[3]](#ref-3); read as GRID with held-out speakers, its visual-only 32.5% is about three times LipNet's 11.4% [[4]](#ref-4) (LipFormer: 9.64% on its own split [[5]](#ref-5))<!--calc-->. Its one changed component, cross-modal attention in both directions, is standard: 26 of 230 earlier AVSR decoders already fuse by cross-modal attention and 6 do so in both directions, among them MLCA-AVSR [[6]](#ref-6), which the paper cites (Appendix). Its gain over concatenation, 0.6 points clean and 6.6 at -5 dB<!--calc-->, is measured against a baseline that at -5 dB is worse than the visual-only model (35.9% against 33.4%). Table 3 is also inconsistent with the stated protocol: the visual-only WER rises from 32.5% to 33.4% as only the audio SNR falls, although acoustic corruption "did not affect the visual stream" (Sec. 5). Seeds, significance, real-time factor, parameter count, CER and ablations are announced without values (Secs. 4, 6, 7; Fig. 4).

## Against the field, component by component

### M06 Processing: cross-modal attention fusion in both directions

**Usual approach:** 204 of 230 earlier AVSR decoders show no cross-modal attention fusion in their main text (Appendix); the Conformer system of Ma et al., for example, concatenates the streams [[3]](#ref-3). The paper lets audio embeddings query visual keys and values and visual embeddings query audio (Sec. 3).

**State of the art:** on the nearest named benchmark, clean LRS2, Whisper-Flamingo (2024) reaches 1.4% audio-visual WER with a large pre-trained recogniser [[2]](#ref-2); with LRS2-only training Ma et al. reached 4.2% in 2021 [[3]](#ref-3). If the corpus is LRS2, the paper's 6.2% is behind both; under noise no matched comparison exists, since neither corpus nor noise recordings (Sec. 5) are named.

The design has earlier instances (Appendix). NPU-ASLP [[7]](#ref-7) used two cross-attention layers, "each of which takes one modality as the Query vector and the other modality as Key/Value vectors" (Sec. 2); MLCA-AVSR [[6]](#ref-6) placed such layers at several encoder depths; CMA [[8]](#ref-8) paired audio-to-video with video-to-audio attention for noisy speech. Liu et al. [[9]](#ref-9) compared each direction with both on one backbone: at -5 dB babble, LRW word accuracy was 91.18% and 91.75% for single directions and 92.73% for both. The router-gated fusion of Lim et al. [[10]](#ref-10), cited in Sec. 1, adds a token-wise audio reliability gate that the target lacks. The authors frame the contribution as an integrated protocol checked across SNRs rather than a new mechanism (Sec. 1), which is fair.

The visual front-end is "a 3D convolutional neural network or a ResNet-based backbone" followed by "a bidirectional LSTM or a transformer-based temporal encoder" (Sec. 3), so the model behind Table 3 is not specified. Over concatenation the attention gains 0.6 points clean (8.8% relative), 3.9 at 0 dB (15.2%) and 6.6 at -5 dB (18.4%)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech of an unnamed corpus | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; joint CTC/attention loss | Transcript supervision | – | standard |
| M03 Training and adaptation | Multi-condition noise training; data size and pre-training unstated | Noise-augmented training | – | not reported |
| M04 Use-time action | Voiced speech; noise added to the audio only | Voiced speech | – | standard |
| M05 Sensors | Microphone and lip crops | Camera plus microphone | – | standard |
| M06 Processing and decoding | Cross-modal attention in both directions; hybrid CTC/attention decoder | No cross-modal attention fusion (204) | – | standard |
| M07 Lexicon and LM | No language model mentioned | Varies | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Corpus transcripts; corpus unnamed | Corpus transcripts | – | standard |
| M12 Evaluation | WER at six SNRs; corpus, noise and run spread not given | WER on a named corpus and noise set | – | not reported |
| M13 Device and cost | Real-time factor and footprint claimed, no values | Offline benchmark | – | not reported |

## Where the claims outrun the evidence

- **Unnamed test set.** Sec. 5 names LRS2 and GRID only as commonly used corpora, with no speaker counts, split sizes or noise corpus, so no published system shares the condition of Table 3 (Table 2). Sec. 5 also says the data were "randomly split", while Table 2 calls the split speaker-independent.
- **Visual-only row.** The visual-only WER moves with the audio SNR (Table 3) while the visual input is unchanged (Sec. 5), so the row is not one evaluation of a model with fixed visual input (Table 3).
- **Profile.** Read as LRS2, a visual-only 32.5% would beat the 39.1% of Ma et al. under LRS2-only training [[3]](#ref-3) while the audio-only 7.1% trails their 4.3%.
- **Relative gains.** The 25-30% figure at 0 and -5 dB (Sec. 6) holds against the audio-only Conformer (28.6% and 28.9%); the 12-18% figure at moderate levels names no baseline and matches the concatenation baseline (16.3% at 10 dB, 15.8% at 5 dB), not the audio-only model (27.0%, 28.7%)<!--calc-->.
- **Statistics.** Sec. 6 claims repetition "with numerous randomization seeds" and significant reductions at 5, 0 and -5 dB, but gives no run count, deviation, interval or test; the 0.6-point clean lead over concatenation most needs them<!--calc-->.
- **Cost.** Sec. 7 introduces the real-time factor and claims a small footprint without values for either; CER is defined in Sec. 4 with no CER value in Sec. 6.

## What the field needs next

- M12: noise-robust fusion tested on a named corpus and noise set, for example LRS3 with MUSAN babble at -10 to 10 dB as in CMA [[8]](#ref-8).
- M06: both directions against one direction, as Liu et al. did for LRW words [[9]](#ref-9), and against reliability-gated cross-attention [[10]](#ref-10), on a sentence-level corpus with matched training data.
- M13: parameter count and real-time factor of the fusion module, since efficiency is the stated aim (Sec. 1).

## Questions for the authors

- Which corpus, speakers and split sizes produced Table 3, and was the split random or speaker-independent?
- Why does the visual-only WER change with the audio SNR?
- Which visual front-end and temporal encoder were used, and was any part pre-trained?
- How many seeds, with what deviations and which test?
- What are the parameter count, real-time factor, CER and the ablation values of Fig. 4?

## Appendix: literature search

- Dating and population: target first public 2026-07 (journal issue Jul-Sep 2026, article page dated 21 July 2026); prior before 2026-01, [concurrent] 2026-01 to 2027-01. One population: AVSR decoders named in the title or study summary, with surveys, datasets without decoders, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed, versions merged by arXiv number and title, target excluded: 271 unique studies (230 prior, 38 [concurrent], 3 date unresolved).
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: decoders of the population classified by whether stream fusion uses cross-modal attention in which one stream's features query the other's (one direction) or each stream queries the other (both directions); keyword matches in the main text classified at the matching passage; related-work mentions, reference entries, decoder cross-attention over a fused encoder output, attention to non-lip context and non-recognition tasks excluded. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies with keyword matches. In this population, 46 keyword matches among 230 prior studies, all classified, plus one multi-talker decoder classified directly; a second pass with synonyms (queries with keys and values, sync block, attention-based or multimodal attention fusion) gave 38 more matches among excluded prior studies, all classified, and added 2 uses, so the first pass found 24 of 26 (0.92). Cross-modal attention fusion: 26 of 230 prior; both directions 6 (among them [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9)); one direction 16 (among them [[2]](#ref-2), [[10]](#ref-10)); other 4. No cross-modal attention fusion found: 204 of 230. Cited by the target with no source text in the collection: unified cross-modal attention (journal version of [[11]](#ref-11)) and AFT-SAM. Known-item recall: 11 of 11 AVSR decoders cited by the target and present in the collection are in the population (1.0). Read at the matching passage: [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[10]](#ref-10), [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[9]](#ref-9), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rimada, Y., Mrinh, K. L., Chuonghan “Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition.” *National Journal of Speech and Audio Signal Processing*, 2026, 2(3), 26-33. <https://ecejournals.in/index.php/NJSAP/article/view/552> Target; journal issue Jul-Sep 2026, article page dated 21 July 2026; DOI printed on the article: 10.17051/NJSAP/02.03.04. [wiki: njsap-02-03-04-attention-av-fusion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/njsap-02-03-04-attention-av-fusion/article.md)
2. <a id="ref-2"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; 1.4% audio-visual WER on clean LRS2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; cited by the target as [10]; LRS2 results in Table 3. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
4. <a id="ref-4"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; cited by the target as [2]; GRID unseen-speaker WER in Table 2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
5. <a id="ref-5"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers.” *arXiv preprint*, 2023. arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; 9.64% WER on GRID unseen speakers (Table V). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md)
6. <a id="ref-6"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cited by the target as [13]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
7. <a id="ref-7"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior; cross-attention fusion in both directions. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
8. <a id="ref-8"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; audio-to-video and video-to-audio cross-modal attention. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
9. <a id="ref-9"></a>Liu, H., Chen, Z., Yang, B. “Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion.” *Interspeech*, 2020, 3520-3524. doi:[10.21437/Interspeech.2020-3146](https://doi.org/10.21437/Interspeech.2020-3146). Prior; attention fusion in both directions compared with each single direction (Table 3). [wiki: isca-liu20r-lipgraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r-lipgraph/article.md) [wiki: isca-liu20r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r_interspeech/article.md)
10. <a id="ref-10"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025, 1-7. doi:[10.1109/ASRU65441.2025.11434748](https://doi.org/10.1109/ASRU65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; cited by the target as [8]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-noise-robust-audio-visual-speech-recognition-via-router-gated-cross-modal-feature-fusion) [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
11. <a id="ref-11"></a>Li, J., Li, C., Wu, Y., Qian, Y. “Robust Audio-Visual ASR with Unified Cross-Modal Attention.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096893](https://doi.org/10.1109/ICASSP49357.2023.10096893). Prior; conference version of the journal article the target cites as [7] (IEEE/ACM TASLP 32:1941-1953, 2024, doi:10.1109/TASLP.2024.3375641).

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


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
