# CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization

Detao Bai, Xihan Wei, Liefeng Bo, Zhiheng Ma. arXiv preprint (tech report), 2025. arXiv: [2505.03186](https://arxiv.org/abs/2505.03186)

## Verdict

At its first release in 2025 the clean LRS2 audio-visual word error rate (WER) of 1.27% [[1]](#ref-1) was level with the best earlier result, Whisper-Flamingo's 1.4%, whose audio-only fine-tuned Whisper scored 1.3% [[2]](#ref-2), and none of the 8 later LRS2 studies checked is lower (Appendix); its 20.5% lip-reading WER trailed RAVEn with self-training, 19.3% without a language model on the same 223 labelled hours [[3]](#ref-3). The strongest result goes unclaimed: 2.6% WER with babble at 0 dB, against 16.4% for Whisper-Flamingo with the same Whisper-Medium and 9.50% for the best other earlier LRS2 system [[4]](#ref-4). The decoding component that carries it, an audio-visual encoder trained end to end into a frozen Whisper, is ahead on result, though as a design it extends Whisperer [[5]](#ref-5). The frame-level synchronization loss is standard [[6]](#ref-6), and its 2.1-point lip-reading gain rests on one run per setting<!--calc-->. The "state of the art" and "data-efficient" wording overreaches (Table 1, Tables 4-5).

## Against the field, component by component

### M06 Decoding: a frozen Whisper fed by a trained audio-visual encoder

**Usual approach:** 429 of 441 earlier lip-reading and audio-visual recognizers train their text decoder with the recognizer (Appendix), as VATLM does [[7]](#ref-7); 12 decode with a pretrained audio recognizer, among them Whisperer, which keeps "the Whisper model weights frozen" [[5]](#ref-5), and Whisper-Flamingo, which feeds frozen AV-HuBERT features into a fine-tuned Whisper [[2]](#ref-2). CoGenAV freezes Whisper, trains the AV-HuBERT-initialised encoder end to end with noisy audio and modality dropping (Sec. 3.3).

**State of the art:** CoGenAV itself (2025) on LRS2, 1.27% clean and 2.6% at 0 dB babble; the best other values are Whisper-Flamingo's (2024) 1.4% clean and 16.4% under MUSAN babble at 0 dB [[2]](#ref-2); no later LRS2 study checked is lower (Appendix).

The noisy comparison is close to matched: both decode with Whisper-Medium on 223 labelled LRS2 hours, and Whisper-Flamingo's AV-HuBERT was also fine-tuned on 433 labelled LRS3 hours [[2]](#ref-2). The paper's audio-only fine-tuned Whisper scores 20.6% (Table 2), the figure Whisper-Flamingo reports for its fine-tuned Whisper under MUSAN babble at 0 dB, which points to the same noise condition<!--calc-->. The drop from 16.4% to 2.6% is 84% relative<!--calc-->. Whisper-Flamingo's authors blame their weak LRS2 noise gain on AV-HuBERT weights they "do not update"; CoGenAV updates them, and without its adapter its noisy WER rises from 3.0% to 7.1% (Table 8). Ahead on result, not on design: Whisperer trained lip features into a frozen Whisper and fine-tuned the AV-HuBERT encoder before this paper [[5]](#ref-5).

### M02 Training-only supervision: frame-level synchronization loss

**Usual approach:** LRS2 lip readers train on transcripts; a few add frame-level audio targets, as Ma et al., who "contrast visual features at each time step to the corresponding audio features" and test on LRS2 [[6]](#ref-6), and SyncVSR, whose encoder "learns to generate discrete audio tokens from a video sequence" [[8]](#ref-8). CoGenAV scores pooled frame-wise cosine similarity with binary cross-entropy (Sec. 2.2.1).

**State of the art:** the lowest LRS2 lip-reading WER, 15.4% for [concurrent] USR (2024), comes from "greedy pseudo-labelling" [[9]](#ref-9), not a synchronization loss; CoGenAV is 5.1 points behind<!--calc-->.

With modality dropping fixed, the loss moves lip-reading WER from 22.5% to 20.4% and noisy audio-visual WER from 3.26% to 3.0% (Table 7), one run each. SyncVSR reports a standard deviation below 0.5 points on this benchmark [[8]](#ref-8), so the lip-reading gain likely exceeds run noise and the 0.26-point noisy gain does not<!--calc-->. Without the loss the alignment diagonal is "notably bright" (Sec. 5.1, Fig. 2), so the Whisper objective does most of the aligning.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 overt speech video, MUSAN noise | Overt audio-visual corpora | – | standard |
| M02 Training-only supervision | Transcripts plus frame-level sync loss | Transcripts only | – | standard |
| M03 Training and adaptation | AV-HuBERT init; trained through frozen Whisper | Self-supervised pre-training, fine-tuning | USR 15.4% lip reading [[9]](#ref-9) | standard |
| M04 Use-time action | Overt, offline | Overt, offline | – | standard |
| M05 Sensors | Mouth crops 25 fps; log-Mel 16 kHz | Mouth crops, log-Mel | – | standard |
| M06 Processing and decoding | Frozen Whisper behind a trained adapter | Decoder trained with the recognizer (429) | 1.4% clean, 16.4% at 0 dB babble [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | No external LM; beam 3 | No external LM | – | standard |
| M08 Output | Text; separated speech; speaker scores | Text | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | LRS2 transcripts; simulated noise | Corpus transcripts | – | standard |
| M12 Evaluation | WER, SDRi, PESQ, mAP; one run each | WER on LRS2/LRS3 | – | standard |
| M13 Device and cost | 120M/360M trainable; two A100 | Parameter counts | – | standard |

## Where the claims outrun the evidence

- Table 1 lists systems "trained exclusively on the LRS2 dataset" but omits RAVEn with self-training (19.3% without, 17.9% with a language model) [[3]](#ref-3), VATLM Large (24.3%) [[7]](#ref-7) and USR (16.0%) [[9]](#ref-9), all with 223 labelled hours. The Base model's "leading" 24.8% (Sec. 4.1) does not lead.
- "223 hours" and "15× less training data" (Sec. 4.2.2) count labelled LRS2 hours only; the encoder starts from AV-HuBERT, pre-trained on 1759 unlabelled hours, and the decoder is Whisper, trained on 680k hours [[5]](#ref-5).
- The "new state-of-the-art" clean result (Sec. 4.2.2) leads by 0.13 points<!--calc-->, with beam 3 (Sec. 3.3) against beam 1 for Whisper-Flamingo and no repeated runs; the authors' audio-only Whisper scores 1.5% (Table 3) where Whisper-Flamingo's scores 1.3%.
- The "over 70%" noise gain (Sec. 4.2.1) compares audio-visual with audio-only input, the value of video rather than of CoGenAV.
- The 1.6 dB gains over "Av-HuBERT" (Sec. 4.3, 4.4) are gaps to AV-SepFormer, 16.0 against 14.4 dB and 9.0 against 7.4 dB SDRi (Tables 4-5); AvSepChain keeps the higher separation PESQ (3.26 against 3.23).

## What the field needs next

- M06: the noisy LRS2 test mixtures released and Whisper-Flamingo and Whisperer run on them, to confirm the gap between 2.6% and 16.4%.
- M12: LRS2 comparisons with self-trained and pseudo-labelled systems at matched labelled and unlabelled hours, with repeated runs.

## Questions for the authors

- Which babble noise and clips were used at test in Table 2, and do they overlap with the MUSAN babble used in training?
- What is the run-to-run spread of the 1.27% and 20.5% results?

## Appendix: literature search

Target first public 2025-05 (arXiv v1, 6 May 2025). Prior: before 2024-11; [concurrent]: 2024-11 to 2025-11; [later]: after.

- M06, topic pretrained-speech-recognizer-decoding-visual-features. Inclusion rule: visual and audio-visual speech recognizers with text output, versions merged by record, target excluded, classified by whether the weights of a pretrained audio speech recognizer, frozen or fine-tuned, decode video-derived features or features fused into it; a recognizer used only as teacher, pseudo-labeller, scorer or separate audio branch is excluded; known prior designs outside the population are added (u-HuBERT, AVFormer). Counts: slot-filled 7,345 unique studies; keyword matches 740 unique studies (prior 438, [concurrent] 59, [later] 95, date unresolved 79, undated 68); Whisperer, undated in its record, is dated by its Interspeech 2024 proceedings and counted as prior. Prior population 439, plus 2 known designs: 441. Pretrained recognizer as decoder: 12 of 441 (8 video-only, 4 audio-visual), keyword matches decided per study and studies without a match counted under the usual design (pattern match tier); usual design 429 of 441. Read: [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3), [[7]](#ref-7), [[9]](#ref-9). Later LRS2 studies checked at their result tables: 8; lowest later values 24.4% visual-only and 1.36% audio-visual (the same group). Known-item recall 1.0 (2 of 2 cited decoders that reuse a pretrained recognizer).
- M02, frame-level synchronization loss: no topic table and no count; deciding priors read: [[6]](#ref-6), [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization.bib](cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization.bib).

1. <a id="ref-1"></a>Bai, D., Wei, X., Bo, L., Ma, Z. “CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization.” *arXiv preprint (tech report)*, 2025. arXiv:[2505.03186](https://arxiv.org/abs/2505.03186). Target. [wiki: arxiv-2505.03186](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.03186/article.md)
2. <a id="ref-2"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Proc. Interspeech*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; best earlier clean LRS2 audio-visual WER and LRS2 babble results with Whisper-Medium. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
3. <a id="ref-3"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior; best earlier LRS2 lip-reading WER at 223 labelled hours. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
4. <a id="ref-4"></a>Wang, J., Qian, X., Li, H. “Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception.” *IEEE Transactions on Audio, Speech and Language Processing*, 2025, 11-22. doi:[10.1109/TASLP.2024.3507575](https://doi.org/10.1109/TASLP.2024.3507575). arXiv:[2209.01768](https://arxiv.org/abs/2209.01768). Prior; LRS2 audio-visual WER with 0 dB babble. [wiki: arxiv-2209.01768](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01768/article.md)
5. <a id="ref-5"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Speech Recognition Models are Strong Lip-readers.” *Proc. Interspeech*, 2024, 2425-2429. doi:[10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290). Prior; frozen Whisper decodes lip features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-models-are-strong-lip-readers) [wiki: isca-prajwal24-lipreaders](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24-lipreaders/article.md) [wiki: isca-prajwal24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24_interspeech/article.md)
6. <a id="ref-6"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior; frame-level audio-visual contrast, evaluated on LRS2 lip reading. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
7. <a id="ref-7"></a>Zhu, Q., Zhou, L., Zhang, Z., Liu, S., Jiao, B., Zhang, J., et al. “VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning.” *IEEE Transactions on Multimedia*, 2024, 26, 1055-1064. doi:[10.1109/TMM.2023.3275873](https://doi.org/10.1109/TMM.2023.3275873). arXiv:[2211.11275](https://arxiv.org/abs/2211.11275). Prior; LRS2 lip reading with 223 labelled hours. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vatlm-visual-audio-text-pre-training-with-unified-masked-prediction-for-speech-representation-learni) [wiki: arxiv-2211.11275](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2211.11275/article.md)
8. <a id="ref-8"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; frame-level audio-token targets for lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Concurrent; lowest LRS2 lip-reading WER at 223 labelled hours. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
