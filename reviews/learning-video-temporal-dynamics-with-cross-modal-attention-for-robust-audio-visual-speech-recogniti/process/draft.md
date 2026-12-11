# Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition

Sungnyun Kim, Kangwook Jang, Sangmin Bae, Hoirin Kim, Se-Young Yun. 2024 IEEE Spoken Language Technology Workshop (SLT), 2024. [doi:10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305) [arXiv:2407.03563](https://arxiv.org/abs/2407.03563)

## Verdict

At publication this system [[1]](#ref-1) set the best result on noisy LRS3 under the shared protocol (N-WER over MUSAN babble, speech, music and natural noise at -10 to 10 dB, AV-HuBERT Large pre-trained on noise-augmented data, 433 h labelled): 4.6% against 5.2% for UniVPM [[2]](#ref-2), a 12% relative cut<!--calc-->; today the best is 4.2%, the same group's expert-group decoder trained with these losses [[3]](#ref-3) [later]. The gain is carried by M02, training-only targets that make the video features predict playback direction, playback speed and audio-video frame order: ahead, because none of 160 earlier AVSR decoders trains such a target (Appendix), and the targets alone take the noise-dominant babble WER from 14.6% to 12.5% (Table 3). The cross-modal attention (M06) is standard. The lead over UniVPM comes from babble and speech noise only (music and natural 3.7% against 3.6%), and the target always adds 0 dB noise during training where UniVPM and AV-HuBERT add it with probability 0.25 [[4]](#ref-4), so Table 1 credits the components with a margin that also contains a different training schedule, and with a worse clean WER (1.5% against 1.2%).

## Against the field, component by component

### M02 Training-only supervision: video temporal-dynamics targets

**Usual approach:** None of 160 earlier AVSR decoders trains an order, direction or speed target on the visual stream (Appendix). The closest designs align audio and video in time: GILA's frame-level contrastive alignment during recognition training [[5]](#ref-5), and audio-visual synchronisation as self-supervision for lip-reading features [[6]](#ref-6); an earlier visual-stream target in AVSR regresses action units [[7]](#ref-7).

**State of the art:** 4.2% N-WER (2025), MoHAVE decoder experts trained with these losses and attention, on the same encoder and protocol [[3]](#ref-3) [later]; MoHAVE alone gives 4.5%, so the losses still remove 0.3 point on a stronger decoder<!--calc-->.

The audio-video order loss has precedents in synchronisation and contrastive alignment [[6]](#ref-6) [[5]](#ref-5); direction and speed prediction have none among speech decoders in the whole collection (0 of 87 matches in a lip, face or video context, Appendix). Ahead by design. In Table 3 the temporal losses alone bring 14.6% to 12.5%, the refinement loss alone to 12.9%, both to 12.2% (MUSAN babble, three non-positive SNRs). Both rows use the same 433 h and encoder; whether the ASR-only row keeps the inserted attention is not stated (Sec. 4.3).

### M06 Processing: audio-to-video and video-to-audio cross-attention before the encoder

**Usual approach:** 88 of 160 earlier AVSR decoders name concatenation; 8 use cross-modal attention between the streams, two-way in GILA [[5]](#ref-5), and visual-to-audio attention that cleans noisy audio features before fusion in V-CAFE [[8]](#ref-8), which the target cites (Appendix).

**State of the art:** 4.2% N-WER (2025) [[3]](#ref-3) [later], which keeps this attention.

Removing the cross-attention costs 12.2% to 13.0% and replacing it with self-attention of equal size 12.5% (Table 4b); the design follows prior two-way and enhancement attention. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 and LRS2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Training-only video targets: playback direction, speed, audio-video order; clean-audio refinement | No temporal target on the visual stream (160 of 160 prior) (160) | [[3]](#ref-3) 4.2% N-WER with these losses (2025) | ahead |
| M03 Training and adaptation | Fine-tuning noise-augmented AV-HuBERT Large, 0 dB noise on every utterance | Fine-tuning a pre-trained audio-visual encoder | – | standard |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Audio-to-video and video-to-audio cross-attention before the encoder | Concatenation named, among 160 prior (88) | [[3]](#ref-3) 4.2% N-WER (2025) | standard |
| M07 Lexicon and LM | Sequence-to-sequence decoder of the AV-HuBERT recipe | Varies | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Four noise types, five SNRs; ablations on MUSAN babble only; no repeated runs | Stated-SNR noise, one value per condition | – | standard |
| M13 Device and cost | Offline; 500M parameters against 477M | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "Same noise-augmenting protocol" (App. A.2): the target adds 0 dB noise to every training utterance (Sec. 4.1); AV-HuBERT and UniVPM add it with probability 0.25 [[4]](#ref-4) [[2]](#ref-2). Only Table 3 holds the schedule fixed. The authors concede the clean-speech cost as a robustness trade-off (Sec. 4.2).
- "Especially excelling in babble and speech noise" (Sec. 4.2): against UniVPM the babble average falls from 9.3% to 8.1% and speech from 4.1% to 2.9%, while music and natural rise from 3.6% to 3.7% (Table 1, MUSAN-babble values).
- Two babble sources are mixed in Table 1: the AV-HuBERT row is marked as LRS3 babble (5.8% against the target's 4.9%), yet the same numbers appear in UniVPM's table under "All the noisy data contains MUSAN (2015) noise." If they are MUSAN values, the matched gain over AV-HuBERT is 5.8% to 4.6%.
- That the temporal learning and attention design is "essential" (Sec. 5): the ablations use MUSAN babble only and differ by 0.2 to 0.8 point (Table 4), with no repeated runs; dropping the direction loss costs 0.3 point<!--calc-->.
- "Better representations of lip movements" (Sec. 4.3) rests on a video-only probe with zeroed audio, 32.5% against 33.7%, a 1.2-point difference with no repeated runs<!--calc-->.

## What the field needs next

- M03/M12: retrain UniVPM and the target with the same noise schedule (probability 0.25, and noise on every utterance) to split the margin between schedule and components.
- M02: direction and speed targets on a lip-reading model trained without audio, and on LRS3 with a from-scratch encoder.
- M12: ablations over all four noise types with three seeds.

## Questions for the authors

- Does the ASR-only row of Table 3 include the attention modules and the 48k-step freeze?
- Which babble source underlies the AV-HuBERT row of Table 1?
- How does the target perform when trained with noise at probability 0.25?
- How many runs underlie each cell, and what is the run-to-run spread?

## Appendix: literature search

- Dating and population: target first public 2024-07 (arXiv:2407.03563 v1); prior before 2024-01, [concurrent] 2024-01 to 2025-01, [later] after 2025-01. One shared population for both slots: AVSR decoders named in the title or study summary (shared population of the fusion topic table; surveys, datasets without decoders, perception, enhancement without recognition, synthesis and keyword spotting removed; versions merged; target excluded): 268 unique studies, 160 prior, 30 [concurrent], 78 [later]. Yardstick: typical of the field. Same-group work: [[3]](#ref-3) [later]. Known-item recall over the AVSR decoders the target cites that have a page in the collection: 16 of 16 (recall 1.0).
- M02, avsr-video-temporal-pretext-targets. Inclusion rule: AVSR decoders of the shared population classified by training-only self-supervised targets on the visual stream about temporal structure (frame order, audio-video order, playback direction, playback speed); temporal modelling layers, test-time corruptions and recording playback excluded; contrastive or synchronisation alignment recorded as the closest design. Counts: 31 unique studies slot-filled for M02; 296 unique studies with keyword matches over 5,944 source texts in the whole collection (all signal types); among the 160 prior AVSR decoders 11 keyword matches, 0 uses; 87 whole-collection matches in a lip, face, audio-visual or video context up to 2024, all classified, 0 speech decoders with such a target. Usual design: no temporal pretext target on the visual stream, 160 of 160 (pattern match). Read in full: [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6) (prior); [[3]](#ref-3) (state of the art). Known-item recall 1.0.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: AVSR decoders of the shared population classified by fusion design before the encoder or decoder; concatenation; cross-modal attention between the streams, uses separated from mentions at the matching passage; decoder attention over an encoder output excluded. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies with keyword matches. Prior (160): concatenation 88 keyword matches; cross-modal attention 14 keyword matches, 8 uses, 6 mentions. [Concurrent] (30): cross-modal attention 11 keyword matches. [Later] (78): 24. Usual design: concatenation, 88 of 160 (mention count, pattern match). Read in full: [[5]](#ref-5) (prior); [[3]](#ref-3) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [learning-video-temporal-dynamics-with-cross-modal-attention-for-robust-audio-visual-speech-recogniti.bib](learning-video-temporal-dynamics-with-cross-modal-attention-for-robust-audio-visual-speech-recogniti.bib).

1. <a id="ref-1"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Target; first public as arXiv:2407.03563 v1 (2024-07); text read: v3 (14 Oct 2024), headline values unchanged from v1. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
2. <a id="ref-2"></a>Hu, Y., Li, R., Chen, C., Qin, C., Zhu, Q., Chng, E. S. “Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (ACL 2023), Volume 1: Long Papers*, 2023, 15213-15232. doi:[10.18653/v1/2023.acl-long.848](https://doi.org/10.18653/v1/2023.acl-long.848). arXiv:[2306.10563](https://arxiv.org/abs/2306.10563). Prior; the best earlier result under the same noisy-LRS3 protocol (5.2% N-WER, MUSAN babble); trains with 0 dB noise at probability 0.25. [wiki: acl-2023-848-univpm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2023-848-univpm/article.md) [wiki: arxiv-2306.10563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10563/article.md)
3. <a id="ref-3"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Same group; decoder expert groups that, combined with the target's losses and attention, give 4.2% N-WER under the same protocol. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mohave-mixture-of-hierarchical-audio-visual-experts-for-robust-speech-recognition) [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
4. <a id="ref-4"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; the noise-augmented AV-HuBERT Large backbone and the noise protocol, with 0 dB training noise at probability 0.25. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
5. <a id="ref-5"></a>Hu, Y., Li, R., Chen, C., Zou, H., Zhu, Q., Chng, E. S. “Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition.” *Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence (IJCAI 2023)*, 2023, 5076-5084. doi:[10.24963/ijcai.2023/564](https://doi.org/10.24963/ijcai.2023/564). arXiv:[2305.09212](https://arxiv.org/abs/2305.09212). Prior; two-way audio-visual cross-attention and frame-level audio-visual contrastive alignment during recognition training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition) [wiki: arxiv-2305.09212](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.09212/article.md)
6. <a id="ref-6"></a>Chung, S., Chung, J. S., Kang, H. “Perfect Match: Improved Cross-modal Embeddings for Audio-visual Synchronisation.” *ICASSP 2019 - 2019 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 3965-3969. doi:[10.1109/ICASSP.2019.8682524](https://doi.org/10.1109/ICASSP.2019.8682524). arXiv:[1809.08001](https://arxiv.org/abs/1809.08001). Prior; audio-visual synchronisation as self-supervision for lip-reading features. [wiki: arxiv-1809.08001](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.08001/article.md)
7. <a id="ref-7"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior; auxiliary action-unit regression on the visual stream of an AVSR model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
8. <a id="ref-8"></a>Hong, J., Kim, M., Yoo, D., Ro, Y. M. “Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2838-2842. doi:[10.21437/Interspeech.2022-11311](https://doi.org/10.21437/Interspeech.2022-11311). arXiv:[2207.06020](https://arxiv.org/abs/2207.06020). Prior; visual-to-audio cross-modal attention that masks noisy audio features before fusion. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-context-driven-audio-feature-enhancement-for-robust-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-2207.06020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.06020/article.md)
