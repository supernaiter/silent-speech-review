# Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention
Turdybek Kurmetkan, Orken Mamyrbayev, Adem Tekerek, Ainur Toleu. Information 17(8), 756, 2026. https://doi.org/10.3390/info17080756

## Verdict

This is the first Kazakh audio-visual speech recogniser: 43.1% WER and 31.2% CER on the speaker-disjoint QazAVSR test split [[1]](#ref-1), with no earlier Kazakh system to compare (the closest prior, QazLip [[2]](#ref-2), recognises 102 nouns from video alone; Appendix) and no later one, because the corpus is shared only on request. Its fusion is ahead by design: 5 of 235 earlier AVSR decoders fuse at several depths and none gives each fusion level a memory of all earlier levels (Appendix). Its 3.7-point WER lead over MLCA-AVSR [[3]](#ref-3) rests on a reimplementation whose encoders are not stated (Sec. 2.5). The visual branch is behind: it starts from ImageNet weights where 17 of 32 earlier cross-lingual lip-reading decoders transfer a speech-pretrained encoder, and the authors' reason, English viseme bias, is contradicted by [[4]](#ref-4). The headline gain from video is measured against the weaker of the paper's two audio baselines, and the claimed robustness to reverberation and overlapping speech is untested (Sec. 4.3).

## Against the field, component by component

### M06 Processing: multi-level fusion with a memory of earlier levels

**Usual approach:** Fuse once. 230 of 235 earlier AVSR decoders join the streams at one point, as in [[5]](#ref-5) and AV-HuBERT [[6]](#ref-6); 5 fuse at several depths, including Dense Multimodal Fusion [[7]](#ref-7), MLCA-AVSR [[3]](#ref-3) and Whisper-Flamingo [[8]](#ref-8) (Appendix). The paper fuses at three levels and lets each stream attend over the outputs of all earlier levels (Eqs. 6-8).

**State of the art:** No other system reports on QazAVSR (Appendix); there the paper's MLCA-AVSR reimplementation reaches 46.8% WER against 43.1% (Table 4). MLCA-AVSR (2024) [[3]](#ref-3) reached 29.13% cpCER on MISP2022 with system combination, a different task and metric.

The memory survives the closest priors: Dense Multimodal Fusion [[7]](#ref-7) conditions each joint layer only on the one below, and MLCA-AVSR [[3]](#ref-3) carries no fusion output forward. Searching every source text in the collection finds such dense connections only inside single-modality networks (Appendix). Verdict: ahead, by design.

The result is weaker. No row of Table 4 removes only the memory; "hierarchical attention only" (51.5% WER) and "cross-modal attention only" (49.3%) drop whole mechanisms. The margin over MLCA-AVSR, about nine times the run spread of 0.3 to 0.4 points over five seeds <!--calc-->, is the only test of the memory, and it counts only if that baseline shared the encoders, decoder and 46 h of training data, which Sec. 2.5 implies but does not state.

### M03 Training: initialisation of the encoders

**Usual approach:** Transfer a speech-pretrained visual encoder: 17 of 32 earlier cross-lingual lip-reading decoders pre-train it on English or other external video and fine-tune on the target language (Appendix). The paper uses ImageNet ViT-B/16 weights for lips and an English HuBERT_BASE with frozen lower layers for audio (Table 3).

**State of the art:** No Kazakh comparison exists. The strongest transfer evidence (2023) is [[4]](#ref-4): English-only pre-training (1,333 h) gives 16.2% CER on Mandarin against 22.6% after Mandarin-only pre-training (65 h), and 35.9% against 47.2% on Spanish (Table 1); LRWR (2021) [[9]](#ref-9) reports 54% against 49% word accuracy on Russian with and without LRW pre-training (Table 2).

The authors fear "inductive biases toward English visemes" (Sec. 2.4). English-only pre-training beat target-language pre-training on all five non-English languages of [[4]](#ref-4), with more pre-training hours, which is the resource Kazakh lacks. Video alone reaches 74.3% WER, the system's weakest part (Table 4). Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Kazakh speech in social-media video | Ordinary voiced speech | – | standard |
| M02 Training-only supervision | Character transcripts, joint CTC/attention | Transcripts, CTC and/or attention | – | standard |
| M03 Training and adaptation | ImageNet ViT for lips; English HuBERT_BASE, partly frozen | Speech-pretrained visual encoder transferred, of 32 (17) | – | behind |
| M04 Use-time action | Overt speech, audio plus lip video | Same | – | standard |
| M05 Sensors | One camera (lip crops) and one microphone | Face camera plus microphone | – | standard |
| M06 Processing and decoding | Three-level cross-attention with memory of all earlier levels | One fusion stage, of 235 (230) | – | ahead |
| M07 Lexicon and LM | Decoding settings not stated | Beam search, often with an LM | – | not reported |
| M08 Output | Kazakh characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Transcript source not described | Manual or verified transcripts | – | not reported |
| M12 Evaluation | Speaker-disjoint split, five seeds, babble noise only | One test split | [[1]](#ref-1) 43.1% WER (only system on this corpus) | standard |
| M13 Device and cost | One A100; no latency reported | GPU, offline | – | standard |

## Where the claims outrun the evidence

- **Size of the visual gain.** Video cuts WER from 64.2% to 43.1% on clean audio, 32.9% relative (Table 4) <!--calc-->. In MLCA-AVSR's far-field Mandarin data, video lowered Eval CER from 27.3% to 24.1%, 11.7% relative [[3]](#ref-3) <!--calc-->. A gain three times larger on clean audio points to a weak audio branch: the partly frozen HuBERT_BASE (64.2%) trails the authors' fine-tuned Whisper-Small (60.5%), against which the gain is 28.8% <!--calc-->.
- **Robustness.** The abstract claims robustness to "synthetic room reverberation, and overlapping speech topologies", but Sec. 3.2 adds babble only and Sec. 4.3 concedes it; Table 6 has no external baselines and no SDs.
- **Arithmetic.** Table 5's synergy index follows from rounded values, (64 - 43)/64 = 32.81 and (42 - 31)/42 = 26.19, while the Table 4 means give 32.87 and 25.89 <!--calc-->; Table 6's clean column (64.0, 43.0) differs from Table 4.

## What the field needs next

- M06: remove only the memory with the same encoders, and run the model on MISP2022, where MLCA-AVSR [[3]](#ref-3) has numbers.
- M03: replace the ImageNet ViT with an English-pretrained audio-visual encoder such as AV-HuBERT [[6]](#ref-6) fine-tuned on QazAVSR.
- M12: reverberation and overlapping-speaker tests with the external baselines and run spread.
- M11: a released test split with a stated transcription protocol.

## Questions for the authors

- Which checkpoints, encoders and training data did the AV-HuBERT and MLCA-AVSR baselines use?
- How were the reference transcripts produced and checked?
- What beam width, decoding weights and language model were used?
- Was the paired bootstrap run on one seed or on pooled predictions, and why does the optimizer differ between Sec. 2.5 (AdamW) and Table 3 (Adam)?

## Appendix: literature search

- **M06, topic avsr-multi-level-fusion-with-cross-level-memory.** Inclusion rule: AVSR decoders (audio plus lip or face video, text output) named as audio-visual speech recognition, with surveys, datasets without a decoder, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed; versions merged by real title; target excluded; dated against 2026-08 (prior before 2026-02, [concurrent] 2026-02 to 2027-02, year-only 2026 date unresolved). Each study labelled from main-text keyword matches read at the matching passage for multi-level cross-modal fusion and for a memory of all earlier fusion levels; single-point fusion, score fusion, dense connections inside one modality, viseme or phoneme memory banks, related-work mentions and reference entries do not count. Counts: 7,345 studies with the processing slot filled (slot-filled, unique studies); 349 keyword matches on audio-visual speech recognition (pattern match, unique studies); population 274 (235 prior, 33 [concurrent], 6 date unresolved). Usual design: one fusion stage without memory of earlier levels, 230 of 235 prior (pattern match). Multi-level fusion: 5 prior [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8) plus arXiv 2508.18734 and Interspeech 2025 yang25e; 0 [concurrent]. Memory of all earlier fusion levels: 0 prior, 0 [concurrent]. Kazakh or other Turkic AVSR decoders: 0 prior; the collection's other Kazakh speech studies are QazLip [[2]](#ref-2) (read) and a Whisper study of Kazakh audio. Search over all 8,947 source texts with cross-level memory wording: 4 matches besides the target, Dense Multimodal Fusion and one ECoG decoder with densely connected convolutional layers (3 versions). Read in full: [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8). Known-item recall: 1.0 (4 of 4 lip-based AVSR decoders the target cites).
- **M03, topic cross-lingual-encoder-transfer-to-video-speech.** Inclusion rule: the 32 lip-reading, VSR and AVSR decoders whose own experiments share or transfer a model across languages (first public 2019 to 2025-04, all prior), labelled by how the visual encoder of the target-language model is initialised; ImageNet initialisation is not speech pre-training; related-work mentions do not count. Topic table counts: 1,526 studies with the training slot filled (slot-filled, unique studies); 468 keyword matches on cross-lingual lip-reading wording (pattern match, unique studies). Usual design at this target's date: speech-pretrained visual encoder transferred, 17 of 32 prior (confirmed); ImageNet-only visual initialisation 0. [Concurrent]: 1 (Korean, English-initialised). Read in full: [[4]](#ref-4), [[9]](#ref-9). Known-item recall: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [developing-a-kazakh-audio-visual-multimodal-speech-recognition-model-based-on-hierarchical-and-cross.bib](developing-a-kazakh-audio-visual-multimodal-speech-recognition-model-based-on-hierarchical-and-cross.bib).

1. <a id="ref-1"></a>Kurmetkan, T., Mamyrbayev, O., Tekerek, A., Toleu, A. “Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention.” *Information*, 2026, 17(8), 756. doi:[10.3390/info17080756](https://doi.org/10.3390/info17080756). Target; received 17 June 2026, published 6 August 2026. [wiki: mdpi-info17-756-kazakh-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-info17-756-kazakh-avsr/article.md)
2. <a id="ref-2"></a>Kenzheakhmetov, B., Amankos, A., Amirgaliyev, B., Zhanibekova, Z., Zhalgas, A., Yedilkhan, D. “A Kazakh language Dataset of Lip Movements for Command Recognition.” *Scientific Data*, 2025, 12, 1900. doi:[10.1038/s41597-025-06193-0](https://doi.org/10.1038/s41597-025-06193-0). Prior; Kazakh lip reading of 102 nouns, video only. [wiki: doi-10.1038-s41597-025-06193-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-025-06193-0/article.md) [wiki: pmc-12675527-kazakh-lip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12675527-kazakh-lip/article.md) [wiki: pmc-12675527-kazakh](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12675527-kazakh/article.md) [wiki: pmc-12675527-kazakhlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12675527-kazakhlip/article.md) [wiki: pmc-12675527-qazlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12675527-qazlip/article.md)
3. <a id="ref-3"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cross-attention fusion in several intermediate encoder layers; MISP2022-AVSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
4. <a id="ref-4"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *arXiv preprint*, 2023. arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; English-only against target-language-only visual pre-training, six languages. [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
5. <a id="ref-5"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; fusion of the two streams after the encoders. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
6. <a id="ref-6"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; audio-visual self-supervised encoder, one fusion point at the encoder input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
7. <a id="ref-7"></a>Hu, D., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *arXiv preprint*, 2018. arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). Prior; joint layers stacked at every depth, each conditioned on the joint layer below; AVLetters2. [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
8. <a id="ref-8"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024. arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; gated cross-attention to lip features in every decoder block. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
9. <a id="ref-9"></a>Egorov, E., Kostyumov, V., Konyk, M., Kolesnikov, S. “LRWR: Large-Scale Benchmark for Lip Reading in Russian language.” *arXiv preprint*, 2021. arXiv:[2109.06692](https://arxiv.org/abs/2109.06692). Prior; LRW-pretrained against untrained networks on Russian words. [wiki: arxiv-2109.06692](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.06692/article.md)
