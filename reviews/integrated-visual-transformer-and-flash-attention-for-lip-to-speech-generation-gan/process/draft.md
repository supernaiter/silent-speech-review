# Integrated visual transformer and flash attention for lip-to-speech generation GAN

Yang, Q., Bai, Y., Liu, F., Zhang, W. · Scientific Reports 14, 4525 · 2024 · [doi:10.1038/s41598-024-55248-6](https://doi.org/10.1038/s41598-024-55248-6)

## Verdict

FA-GAN's headline, 43.19% WER for Mandarin video-to-speech on CN-CVS (Table 3) [[1]](#ref-1), had no shared measure at publication and has none today: one unnamed speaker and recognizer, against the authors' VCA-GAN retrain at 49.70%, while on CN-CVS unseen speakers the [later] LTA-L2S reports 61.2% CER and VCA-GAN 96.5% [[2]](#ref-2); on GRID it trails its base, 12.67% against 12.25% WER (Table 2), and the best earlier four-speaker result under one recognizer is 4.07% [[3]](#ref-3). Both changed components are standard: the Swin context encoder (M06) is the self-attention design of 13 of the 14 earlier video-to-speech systems from 2022 on, after FastLTS's transformer front-end [[4]](#ref-4), and the claimed first Mandarin architecture (M01) follows LipSound2 on CMLR [[5]](#ref-5) (Appendix). The flash-attention ablation cannot carry its claim: the paper's own reference 9 describes FlashAttention as exact attention, so the 5.5-point WER gap to its cross-attention variant (Table 4) comes from some other difference<!--calc-->. The row without Swin repeats the VAE-based baseline's four objective scores (Tables 3 and 4), so no measurement isolates a gain from Swin or flash attention.

## Against the field, component by component

### M06 Processing and decoding: Swin context encoder and flash attention in a VCA-GAN generator

**Usual approach:** Of 33 earlier video-to-speech systems, 13 model the clip with transformer or conformer self-attention, 13 of the 14 from 2022 on (Appendix), as SVTS does [[6]](#ref-6); FastLTS put a transformer in the visual front-end [[4]](#ref-4). FA-GAN keeps VCA-GAN's encoder, generators, discriminators and losses [[7]](#ref-7) and swaps its bi-GRU context encoder for Swin and its attention kernel for FlashAttention.

**State of the art:** On GRID's four seen speakers under one recognizer, the end-to-end WGAN (2022) leads at 4.07% WER, with VCA-GAN re-scored at 5.62% (Table IV) [[3]](#ref-3) (2023); FA-GAN reports nothing under that recognizer, and its 12.67% trails the 12.25% it copies for VCA-GAN.

FastLTS found its transformer front-end only comparable to 3D-CNN counterparts [[4]](#ref-4). The paper's evidence for Swin is the Table 4 row without it, whose STOI 0.528, ESTOI 0.412, PESQ 1.623 and WER 52.71% equal the VAE-based row of Table 3. Generator depth sits at the ESTOI peak, 0.580 at three layers against 0.510 at four (Table 6), the value reported as the CN-CVS result (Table 3), though the text says ESTOI stabilizes. Verdict: standard.

### M01 Training-time data: Mandarin video-to-speech

**Usual approach:** 32 of 33 earlier video-to-speech systems use only non-Mandarin corpora (Appendix); LipSound2 [[5]](#ref-5) reconstructed Mandarin on CMLR (11 news hosts) in 2021, and CN-CVS was released for "visual to speech synthesis" (ref. 6 title).

**State of the art:** On the CN-CVS unseen-speaker split, LTA-L2S (2025) [later] reaches 61.2% CER against 96.5% for a retrained VCA-GAN (Table 1) [[2]](#ref-2); no later work reports FA-GAN's single-speaker protocol.

The paper claims the first sentence-level Chinese lip-to-speech architecture (Conclusion) without citing LipSound2. It tests "only single-speaker data" (Experimental preparation): its VCA-GAN baseline scores 49.70% WER, against 96.5% CER once speakers are unseen [[2]](#ref-2); split, recognizer and unit differ, but the gap shows how much one speaker eases the task<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CN-CVS single speaker (Mandarin); GRID | English or other non-Mandarin corpora only (32) | – | standard |
| M02 Training-only supervision | L1 mel loss, GAN loss, contrastive sync loss | Acoustic targets from paired audio | – | standard |
| M03 Training and adaptation | Trained from scratch; tuned on GRID | Single training schedule | – | standard |
| M04 Use-time action | Overt speech, audio muted | Overt speech video | – | standard |
| M05 Sensors | Face video, lip region | Lip or face crop | – | standard |
| M06 Processing and decoding | Swin global encoder; flash attention in VCA-GAN generator | Self-attention over the clip (13) | [[3]](#ref-3) (2023): GRID 4 seen speakers, one recognizer, 4.07% WER | standard |
| M07 Lexicon and LM | No lexicon or LM | No lexicon or LM | – | standard |
| M08 Output | PostNet to linear spectrogram, Griffin-Lim | Neural vocoder or spectrogram inversion | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | CN-CVS reference text unstated | Corpus transcripts as reference | – | not reported |
| M12 Evaluation | STOI, ESTOI, PESQ, WER, MOS; copied baselines | Listener test plus objective scores | – | not reported |
| M13 Device and cost | One RTX 3090; 18.24 ms inference | Laboratory GPU | – | standard |

## Where the claims outrun the evidence

- Flash attention "automatically learns the weights of each modality" (Detailed description), yet ref. 9's title calls it exact attention, so swapping it should not move accuracy; the 48.69% against 43.19% WER (Table 4) must come from the different cross-attention block of ref. 28, a deepfake detector<!--calc-->.
- The GRID ESTOI lead rests on 0.625 against 0.609 (Table 2), no repeated runs, while the hyper-parameter search reports 0.629 on an unstated GRID split (Table 1).
- The GRID baselines (Table 2) are copied from VCA-GAN, whose WERs come from the Google ASR API [[7]](#ref-7); FA-GAN's recognizer is unstated. The paper gives GRID "hundreds of speakers" (Experimental preparation); it has 33 [[7]](#ref-7).
- The authors concede the GRID lag in PESQ and WER (Results analysis; Discussion), yet the Conclusion's win over Mandarin frameworks means retrained baselines on one speaker (Table 3).
- CN-CVS WER needs reference text the original release lacks [[8]](#ref-8) [concurrent]; the paper names neither transcripts nor recognizer (Ablation experiment).

## What the field needs next

- M06: Swin, bi-GRU and conformer context encoders in one fixed VCA-GAN generator on CN-CVS unseen speakers, over several seeds.
- M06: FlashAttention against standard attention in an identical module, with memory and time at fixed clip lengths.
- M01 and M11: CER on CN-CVS unseen speakers against the checked CNVSRC transcripts [[8]](#ref-8).

## Questions for the authors

- Which CN-CVS speaker and "four different environmental conditions" were used, and how were clips split?
- Which recognizer and reference text give each WER, with what real-audio error, and is the Mandarin score word- or character-level?
- Which GRID speakers stand behind Table 2, and was Table 1's search run on test data?
- Why does the Table 4 row without Swin match the VAE-based row of Table 3?
- Does Swin run over local visual features (Attention mechanisms) or over image patches with global pooling (Implementation details)?
- What, besides the attention kernel, differs in the cross-attention variant of Table 4?
- How many listeners rated MOS?

## Appendix: literature search

Target first public 2024-02 (Scientific Reports, received 2023-11, no earlier preprint); prior means first public before 2023-08, [concurrent] 2023-08 to 2024-08, [later] after 2024-08. One filtered population serves both topics: 188 candidate entries with include or exclude decisions, 79 included and merged by title into 54 video-to-speech systems: 33 prior, the target, 5 [concurrent], 15 [later]. Design labels were assigned per study after a keyword screen of the main text (reference list removed); unique studies. The target cites seven video-to-speech systems (refs. 2, 11-16); six are in the population and Yadav et al. 2021 is counted as prior and unclassified.

- M06, video-to-speech-synthesis (topic table, appended). Inclusion rule: the video-to-speech population labelled by how utterance-level visual context is modelled in each study's own synthesizer: self-attention over the clip (transformer, conformer or AV-HuBERT layers), recurrent layers, or convolution and attention-free decoders; separately, a transformer visual front-end; related-work mentions excluded. Counts: slot-filled 7,345 unique studies for M06; keyword matches 165 unique studies. Of 33 classified prior systems, self-attention over the clip 13, all first public from 2022-01 on (13 of 14 in that span; the exception is Hegde et al., 2022-09); transformer visual front-end 1 (FastLTS); attention from the generator into a global visual sequence 1 (VCA-GAN). Read in full: [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3). Known-item recall over the systems the target cites: 6 of 7 (0.86).
- M01, mandarin-video-to-speech-training-corpus. Inclusion rule: the same population labelled by whether the synthesizer is trained and tested on Mandarin video (CMLR, CN-CVS or other Mandarin corpora) or only on non-Mandarin corpora; Mandarin lip reading without synthesis and mentions of Chinese speakers excluded. Counts: slot-filled 3,882 unique studies for M01; keyword matches 165 unique studies. Of 33 classified prior systems, Mandarin synthesis 1 (LipSound2), non-Mandarin only 32; later Mandarin system: LTA-L2S. Read in full: [[5]](#ref-5), [[2]](#ref-2), [[8]](#ref-8). Known-item recall: 1 of 1 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [integrated-visual-transformer-and-flash-attention-for-lip-to-speech-generation-gan.bib](integrated-visual-transformer-and-flash-attention-for-lip-to-speech-generation-gan.bib).

1. <a id="ref-1"></a>Yang, Q., Bai, Y., Liu, F., Zhang, W. “Integrated visual transformer and flash attention for lip-to-speech generation GAN.” *Scientific Reports*, 2024, 14, 4525. doi:[10.1038/s41598-024-55248-6](https://doi.org/10.1038/s41598-024-55248-6). Target. Version of record, 24 Feb 2024 (PMC10894270). [wiki: doi-10.1038-s41598-024-55248-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-55248-6/article.md) [wiki: pmc-10894270-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10894270-liptospeech/article.md) [wiki: pmc-10894270-fagan-lts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10894270-fagan-lts/article.md)
2. <a id="ref-2"></a>Yang, K., Liang, Y., Liu, F., Xie, Z., Zheng, C. “LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning.” *arXiv preprint*, 2025. arXiv:[2509.25670](https://arxiv.org/abs/2509.25670). Later; CN-CVS unseen-speaker results. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear) [wiki: arxiv-2509.25670](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.25670/article.md) [wiki: arxiv-2509.25670-ltal2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.25670-ltal2s/article.md)
3. <a id="ref-3"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *arXiv preprint*, 2023. arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Prior; GRID four-speaker results under one recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
4. <a id="ref-4"></a>Wang, Y., Zhao, Z. “FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis.” *Proc. 30th ACM International Conference on Multimedia*, 2022, 5678-5687. doi:[10.1145/3503161.3548194](https://doi.org/10.1145/3503161.3548194). arXiv:[2207.03800](https://arxiv.org/abs/2207.03800). Prior; transformer visual front-end for lip-to-speech; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis) [wiki: arxiv-2207.03800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.03800/article.md)
5. <a id="ref-5"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35, 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; Mandarin speech reconstruction on CMLR; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading) [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
6. <a id="ref-6"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Prior; conformer over visual features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
7. <a id="ref-7"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*, 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior; the base architecture of the target (its ref. 2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
8. <a id="ref-8"></a>Chen, C., Liu, Z., Li, X., Li, L., Wang, D. “CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge.” *Proc. Interspeech 2024*, 2024, 1930-1934. doi:[10.21437/Interspeech.2024-2509](https://doi.org/10.21437/Interspeech.2024-2509). arXiv:[2406.10313](https://arxiv.org/abs/2406.10313). Concurrent; states that the original CN-CVS release has no text transcription. [concurrent] [wiki: isca-chen24y-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y-cnvsrc/article.md) [wiki: arxiv-2406.10313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10313/article.md) [wiki: in24-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-cnvsrc/article.md) [wiki: isca-chen24y_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y_interspeech/article.md)
