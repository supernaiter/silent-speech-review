# Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention
Turdybek Kurmetkan, Orken Mamyrbayev, Adem Tekerek, Ainur Toleu. Information 17(8), 756, 2026. https://doi.org/10.3390/info17080756


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Kazakh speech in social-media video | Ordinary voiced speech |  | ● Standard (Same training-time action as other AVSR corpora built from public video.) |
| M02 Teacher signal | Character transcripts, joint CTC/attention | Transcripts, CTC and/or attention |  | ● Standard (No supervision beyond transcripts; BPE with 2,000 units is worse than 40 characters (Table 8).) |
| M03 Train / calibrate | ImageNet ViT lips; English HuBERT_BASE | Speech-pretrained visual encoder transferred, of 32 | 17 of 17 | ▼ Behind (No speech pre-training for the lip branch; the paper's AV-HuBERT row changes encoder and fusion together, so it does not test this choice.) |
| M04 Use-time act | Overt speech, audio plus lip video | Same |  | ● Standard (Usual AVSR use-time action.) |
| M05 Sensing | One camera (lip crops) and one microphone | Face camera plus microphone |  | ● Standard (In-the-wild video from YouTube and TikTok; synchronisation error capped at 40 ms.) |
| M06 Decoding | Three-level bidirectional cross-attention, memory of earlier levels | One fusion stage, of 235 | 228 of 228 | ● Standard (7 of 235 earlier decoders fuse at several depths; CMFE [@dai2023cmfe] already pools all early fusion layers into one visual memory; the memory is not tested in isolation.) |
| M07 Runtime aids | Decoding settings not stated | Beam search, often with an LM |  | ✕ Not reported (Decoding settings are absent from Sec. 2.4 and Table 3.) |
| M08 Output | Kazakh characters | Text |  | ● Standard (Open-vocabulary text, about 42,000 word types.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Transcript source not described | Manual or verified transcripts |  | ✕ Not reported (Sec. 4.3 says text and media were sourced from social media streams; no transcription protocol.) |
| M12 Evaluation | Speaker-disjoint split, five seeds, babble only | One test split |  | ● Standard (Five seeds with SD; robustness shown for babble only, without external baselines.) |
| M13 Hardware & limits | One A100; no latency reported | GPU, offline |  | ● Standard (Authors rule out autonomous deployment (Sec. 4.3).) |

</details>

## Verdict

This is the first Kazakh-specific audio-visual recogniser with a reported Kazakh result: 43.1% WER and 31.2% CER on the speaker-disjoint QazAVSR test split [[1]](#ref-1). Before it, Zero-AVSR [[2]](#ref-2) trained on 3.8 h of Kazakh video among 82 languages without reporting a Kazakh score, and QazLip [[3]](#ref-3) recognised 102 nouns from video alone (Appendix); the corpus is available only on request. Its fusion is standard: 7 of 235 earlier AVSR decoders fuse at several depths, and CMFE [[4]](#ref-4) already pooled all earlier fusion layers into one memory (Appendix); the paper's bidirectional, per-level memory is a narrow variant not tested alone. The visual branch is behind: it starts from ImageNet weights where 17 of 32 earlier cross-lingual lip-reading decoders up to April 2025 transfer a speech-pretrained encoder, and the authors' fear of English viseme bias is outweighed by the transfer gains in [[5]](#ref-5). The headline gain from video is measured against the weaker of the paper's two audio baselines, and the claimed robustness to reverberation and overlapping speech is untested (Sec. 4.3).

## Against the field, component by component

### M06 Processing: multi-level fusion with a memory of earlier levels

**Usual approach:** Fuse once. 228 of 235 earlier AVSR decoders join the streams at one point, as in [[6]](#ref-6) and AV-HuBERT [[7]](#ref-7); 7 fuse at several depths, including Dense Multimodal Fusion [[8]](#ref-8), CMFE [[4]](#ref-4), MLCA-AVSR [[9]](#ref-9), DCIM-AVSR [[10]](#ref-10) and Whisper-Flamingo [[11]](#ref-11) (Appendix). The paper fuses at three levels, each attending over all earlier levels (Eqs. 6-8).

**State of the art:** No other system reports on QazAVSR (Appendix); in 2026 the paper's MLCA-AVSR reimplementation reaches 46.8% WER there against 43.1% (Table 4).

The memory is not new in kind. CMFE [[4]](#ref-4) concatenates the visual outputs of all early fusion layers into "overall visual memory" for its late fusion layers, to reduce "forgetfulness" (Sec. II-C); the target makes the memory bidirectional and rebuilds it at every level. Verdict: standard.

Nor does the result isolate the variant. No row of Table 4 removes only the memory; "hierarchical attention only" (51.5% WER) and "cross-modal attention only" (49.3%) drop whole mechanisms. The margin over MLCA-AVSR, about nine times the run spread of 0.3 to 0.4 points over five seeds <!--calc-->, is the only test, and Sec. 4 says all configurations shared the data split and hyperparameters but not whether MLCA-AVSR used the same encoders and decoder.

### M03 Training: initialisation of the encoders

**Usual approach:** Transfer a speech-pretrained visual encoder: 17 of 32 earlier cross-lingual lip-reading decoders first public up to April 2025 pre-train it on English or other external video and fine-tune on the target language (Appendix). The paper uses ImageNet ViT-B/16 weights for lips and a partly frozen English HuBERT_BASE (Table 3).

**State of the art:** No Kazakh comparison exists. The strongest transfer evidence (2023) is [[5]](#ref-5), visual-only: English-only pre-training (1,333 h) gives 16.2% CER on Mandarin against 22.6% after Mandarin-only pre-training (65 h), and 35.9% against 47.2% on Spanish (Table 1); on Russian words LRWR (2021) [[12]](#ref-12) reports 54% against 49% accuracy with and without LRW pre-training.

The authors fear "inductive biases toward English visemes" (Sec. 2.4). In [[5]](#ref-5) English-only pre-training beat target-language pre-training on all five non-English languages, though at equal hours multilingual pre-training edges it out (15.9% against 16.2% on Mandarin; Sec. 5.2): the bias is real but small next to the data gain Kazakh lacks. The paper's AV-HuBERT row (49.1% WER, Table 4) changes encoder and fusion together, so it neither confirms nor refutes this. Verdict: behind, as a design judgment against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Kazakh speech in social-media video | Ordinary voiced speech | – | standard |
| M02 Training-only supervision | Character transcripts, joint CTC/attention | Transcripts, CTC and/or attention | – | standard |
| M03 Training and adaptation | ImageNet ViT lips; English HuBERT_BASE | Speech-pretrained visual encoder transferred, of 32 (17) | – | behind |
| M04 Use-time action | Overt speech, audio plus lip video | Same | – | standard |
| M05 Sensors | One camera (lip crops) and one microphone | Face camera plus microphone | – | standard |
| M06 Processing and decoding | Three-level bidirectional cross-attention, memory of earlier levels | One fusion stage, of 235 (228) | – | standard |
| M07 Lexicon and LM | Decoding settings not stated | Beam search, often with an LM | – | not reported |
| M08 Output | Kazakh characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Transcript source not described | Manual or verified transcripts | – | not reported |
| M12 Evaluation | Speaker-disjoint split, five seeds, babble only | One test split | – | standard |
| M13 Device and cost | One A100; no latency reported | GPU, offline | – | standard |

## Where the claims outrun the evidence

- **Size of the visual gain.** Video cuts CER from 42.1% to 31.2%, 25.9% relative (Table 4) <!--calc-->. In MLCA-AVSR's far-field Mandarin data, video lowered Eval CER from 27.3% to 24.1%, 11.7% relative [[9]](#ref-9) <!--calc-->. A gain about twice as large suggests a weak audio branch: the fine-tuned Whisper-Small (60.5% WER) beats the HuBERT_BASE branch (64.2%), and the WER gain over Whisper-Small is 28.8% <!--calc-->, not the "nearly 33%" of Sec. 5.
- **Robustness.** The abstract claims robustness to "synthetic room reverberation, and overlapping speech topologies", but Sec. 3.2 adds babble only and Sec. 4.3 concedes it; Table 6 lacks external baselines and SDs.
- **Arithmetic.** Table 5's synergy index follows from rounded values, (64 - 43)/64 = 32.81 and (42 - 31)/42 = 26.19, while the Table 4 means give 32.87 and 25.89 <!--calc-->; Table 6's clean column (64.0, 43.0) differs from Table 4, and Table 8 gives a CER SD of 0.2 where Table 4 gives 0.3.

## What the field needs next

- M06: remove only the memory with the same encoders, compare with CMFE's one-way pooled memory [[4]](#ref-4), and run on MISP2022, where MLCA-AVSR [[9]](#ref-9) has numbers.
- M03: swap only the visual encoder inside the same fusion model for an English-pretrained lip encoder such as AV-HuBERT's [[7]](#ref-7).
- M12: reverberation and overlapping-speaker tests with external baselines.
- M11: a released test split with a transcription protocol.

## Questions for the authors

- Which checkpoints, encoders and training data did the AV-HuBERT and MLCA-AVSR baselines use?
- How were reference transcripts produced?
- What beam width, decoding weights and language model were used?
- Was the paired bootstrap run on one seed or on pooled predictions, and was the optimizer AdamW (Sec. 2.5) or Adam (Table 3)?

## Appendix: literature search

- **M06, topic avsr-multi-level-fusion-with-cross-level-memory.** Inclusion rule: AVSR decoders (audio plus lip or face video, text output) named as audio-visual speech recognition, with surveys, datasets without a decoder, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed; versions merged by real title; target excluded; dated against 2026-08 (prior before 2026-02, [concurrent] 2026-02 to 2027-02, year-only 2026 date unresolved). Each study labelled from main-text keyword matches read at the matching passage for multi-level cross-modal fusion and for a memory of all earlier fusion levels; single-point fusion, score fusion, dense connections inside one modality, viseme or phoneme memory banks, related-work mentions and reference entries do not count. Counts: 7,345 studies with the processing slot filled (slot-filled, unique studies); 349 keyword matches on audio-visual speech recognition (pattern match, unique studies); population 274 (235 prior, 33 [concurrent], 6 date unresolved). Usual design: one fusion stage without memory of earlier levels, 228 of 235 prior (pattern match). Multi-level fusion: 7 prior [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11) plus arXiv 2508.18734 and Interspeech 2025 yang25e; 0 [concurrent]; MLCA-AVSR also cites an earlier multi-level MISP2022 system not in the collection. Memory of all earlier fusion levels: 1 prior (CMFE, one direction, one pooled memory), 0 [concurrent]. Search over all 8,947 source texts with cross-level memory wording: 4 matches besides the target, Dense Multimodal Fusion and one ECoG decoder with densely connected convolutional layers (3 versions); the wording does not match CMFE's "overall visual memory", which was found among the multi-level studies. Kazakh AVSR: 0 prior decoders with a reported Kazakh result; 1 prior trained on Kazakh video, Zero-AVSR [[2]](#ref-2) (3.8 h of 82 languages, MARC table); the collection's other Kazakh speech studies are QazLip [[3]](#ref-3) and a Whisper study of Kazakh audio. Read in full: [[9]](#ref-9), [[8]](#ref-8), [[11]](#ref-11), [[4]](#ref-4), [[2]](#ref-2) (Kazakh data table), [[3]](#ref-3); [[10]](#ref-10) at the matching passage. Known-item recall: 1.0 (4 of 4 lip-based AVSR decoders the target cites).
- **M03, topic cross-lingual-encoder-transfer-to-video-speech.** Inclusion rule: the 32 lip-reading, VSR and AVSR decoders whose own experiments share or transfer a model across languages (first public 2019 to 2025-04, all prior), labelled by how the visual encoder of the target-language model is initialised; ImageNet initialisation is not speech pre-training; related-work mentions do not count. Topic table counts: 1,526 studies with the training slot filled (slot-filled, unique studies); 468 keyword matches on cross-lingual lip-reading wording (pattern match, unique studies). Usual design at this target's date: speech-pretrained visual encoder transferred, 17 of 32 prior (confirmed); ImageNet-only visual initialisation 0. Population boundary: first public by 2025-04. [Concurrent]: 1 (Korean, English-initialised). Read in full: [[5]](#ref-5), [[12]](#ref-12). Known-item recall: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kurmetkan, T., Mamyrbayev, O., Tekerek, A., Toleu, A. “Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention.” *Information*, 2026, 17(8), 756. doi:[10.3390/info17080756](https://doi.org/10.3390/info17080756). Target; received 17 June 2026, published 6 August 2026. [wiki: mdpi-info17-756-kazakh-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-info17-756-kazakh-avsr/article.md)
2. <a id="ref-2"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). Prior; trains on 82 languages including 3.8 h of Kazakh video, no Kazakh score reported. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md) [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md)
3. <a id="ref-3"></a>Kenzheakhmetov, B., Amankos, A., Amirgaliyev, B., Zhanibekova, Z., Zhalgas, A., Yedilkhan, D. “A Kazakh language Dataset of Lip Movements for Command Recognition.” *Scientific Data*, 2025, 12, 1900. doi:[10.1038/s41597-025-06193-0](https://doi.org/10.1038/s41597-025-06193-0). Prior; Kazakh lip reading of 102 nouns, video only. [wiki: doi-10.1038-s41597-025-06193-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-025-06193-0/article.md) [wiki: pmc-12675527-kazakh-lip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12675527-kazakh-lip/article.md) [wiki: pmc-12675527-kazakh](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12675527-kazakh/article.md) [wiki: pmc-12675527-kazakhlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12675527-kazakhlip/article.md) [wiki: pmc-12675527-qazlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12675527-qazlip/article.md)
4. <a id="ref-4"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Prior; early and late cross-attention fusion layers, with all early-layer visual outputs concatenated into one memory for the late layers. [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
5. <a id="ref-5"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; English-only against target-language-only visual pre-training, six languages. [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
6. <a id="ref-6"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; fusion of the two streams after the encoders. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
7. <a id="ref-7"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; audio-visual self-supervised encoder, one fusion point at the encoder input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
8. <a id="ref-8"></a>Hu, D., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019. doi:[10.1109/ICASSP.2019.8683898](https://doi.org/10.1109/ICASSP.2019.8683898). arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). Prior (arXiv 2018-10); joint layers stacked at every depth, each conditioned on the joint layer below; AVLetters2. [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
9. <a id="ref-9"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cross-attention fusion in several intermediate encoder layers; MISP2022-AVSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
10. <a id="ref-10"></a>Wang, X., Jiang, H., Huang, H., Fang, Y., Xu, M., Wang, Q. “DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module.” *arXiv preprint*, 2024. arXiv:[2409.00481](https://arxiv.org/abs/2409.00481). Prior; each visual Conformer layer fused with the audio stream. [wiki: arxiv-2409.00481](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00481/article.md)
11. <a id="ref-11"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024. arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; gated cross-attention to lip features in every decoder block. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
12. <a id="ref-12"></a>Egorov, E., Kostyumov, V., Konyk, M., Kolesnikov, S. “LRWR: Large-Scale Benchmark for Lip Reading in Russian language.” *arXiv preprint*, 2021. arXiv:[2109.06692](https://arxiv.org/abs/2109.06692). Prior; LRW-pretrained against untrained networks on Russian words. [wiki: arxiv-2109.06692](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.06692/article.md)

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
- [`components/M03/cross-lingual-encoder-transfer-to-video-speech.csv`](../../components/M03/cross-lingual-encoder-transfer-to-video-speech.csv): M03 topic "cross-lingual-encoder-transfer-to-video-speech", every candidate paper with its decision (1526 slot-filled, 468 pattern match, usual design in 43, 1 read in full)
- [`components/M06/avsr-multi-level-fusion-with-cross-level-memory.csv`](../../components/M06/avsr-multi-level-fusion-with-cross-level-memory.csv): M06 topic "avsr-multi-level-fusion-with-cross-level-memory", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 228, 7 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition](../a-robust-and-integrated-speech-recognition-tool-for-dysarthria-patients-using-lip-movement-recog/) (2026). Its 98.29% GRID lip-reading accuracy has no test split or error rate to compare; the T5 text corrector is never run on the lip reader's output, and no dysarthric speaker is tested.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
