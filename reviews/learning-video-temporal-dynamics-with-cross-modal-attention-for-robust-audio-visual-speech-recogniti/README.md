# Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition

Sungnyun Kim, Kangwook Jang, Sangmin Bae, Hoirin Kim, Se-Young Yun. 2024 IEEE Spoken Language Technology Workshop (SLT), 2024. [doi:10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305) [arXiv:2407.03563](https://arxiv.org/abs/2407.03563)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 and LRS2 speech | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Video direction, speed and audio-video order targets; clean-audio refinement | No temporal target on the visual stream | 160 of 8,995 | ▲ Ahead (First use in a speech decoder; 14.6% to 12.5% (Table 3).) |
| M03 Train / calibrate | Noise-augmented AV-HuBERT Large, noise on every utterance | Fine-tuning a pre-trained audio-visual encoder |  | ● Standard (Comparators use probability 0.25.) |
| M04 Use-time act | Voiced speech, face visible | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone and face video | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Two-way cross-attention before the encoder | Concatenation; cross-modal attention in 8 of 160 prior |  | ● Standard (Removing it: 12.2% to 13.0% (Table 4b).) |
| M07 Runtime aids | Sequence-to-sequence decoder of the AV-HuBERT recipe | Varies |  | ● Standard (Backbone recipe.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 and LRS2 transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Four noise types, five SNRs; babble-only ablations; no repeated runs | Stated-SNR noise, one value per condition |  | ● Standard (Babble source mislabelled for AV-HuBERT.) |
| M13 Hardware & limits | Offline; 500M parameters against 477M | Offline benchmark |  | ● Standard (Under 5% added.) |

</details>

## Verdict

At publication this system [[1]](#ref-1) set the best result on noisy LRS3 under the shared protocol (N-WER over four noise types at -10 to 10 dB, MUSAN babble, noise-augmented AV-HuBERT Large, 433 h labelled): 4.6% against 5.2% for UniVPM [[2]](#ref-2), a 12% relative cut<!--calc-->; today the best is 4.2%, the same group's expert-group decoder trained with these losses [[3]](#ref-3) [later]. The gain is carried by M02, training-only targets that make the video features predict playback direction, playback speed and audio-video frame order, taken from audio-visual action recognition [[4]](#ref-4): ahead as their first use in a speech decoder, since none of 160 earlier AVSR decoders trains them (Appendix); alone they take the noise-dominant babble WER from 14.6% to 12.5% (Table 3). The cross-modal attention (M06) is standard. The lead over UniVPM comes from babble and speech noise only, and the target adds training noise to every utterance where UniVPM and AV-HuBERT use probability 0.25 [[5]](#ref-5), so Table 1's margin also contains a different schedule, with a worse clean WER (1.5% against 1.2%).

## Against the field, component by component

### M02 Training-only supervision: video temporal-dynamics targets

**Usual approach:** None of 160 earlier AVSR decoders trains an order, direction or speed target on the visual stream (Appendix). The closest designs align audio and video in time: GILA's frame-level contrastive alignment [[6]](#ref-6) and synchronisation self-supervision for lip reading [[7]](#ref-7); an earlier visual-stream target in AVSR regresses action units [[8]](#ref-8). The authors credit audio-video context ordering to Jenni et al. [[4]](#ref-4) (Sec. 2.2).

**State of the art:** 4.2% N-WER (2025), MoHAVE experts trained with these losses, same encoder and protocol [[3]](#ref-3) [later]; MoHAVE alone gives 4.5%<!--calc-->.

The audio-video order loss has precedents in synchronisation and contrastive alignment [[7]](#ref-7) [[6]](#ref-6); direction and speed prediction have none among speech decoders in the whole collection (0 of 87 matches in a lip, face or video context, Appendix). Ahead by design, as a transfer to speech decoding, not a new target. The full system's gain repeats on LRS2 (5.9% against 6.5%) and with a clean-pre-trained encoder (5.4% against 6.2%); the share due to M02 alone rests on one babble-only ablation. In Table 3 the temporal losses alone bring 14.6% to 12.5%, the refinement loss alone to 12.9%, both to 12.2% (MUSAN babble, three non-positive SNRs). Both rows use the same 433 h and encoder; whether the ASR-only row keeps the inserted attention is not stated (Sec. 4.3).

### M06 Processing: audio-to-video and video-to-audio cross-attention before the encoder

**Usual approach:** 88 of 160 earlier AVSR decoders name concatenation; 8 use cross-modal attention between the streams, two-way in GILA [[6]](#ref-6), and visual-to-audio attention that cleans noisy audio features before fusion in V-CAFE [[9]](#ref-9), which the target cites (Appendix); it also cites MLCA-AVSR [[10]](#ref-10) [concurrent].

**State of the art:** 4.2% N-WER (2025) [[3]](#ref-3) [later], which keeps this attention.

Removing the cross-attention costs 12.2% to 13.0% (Table 4b); the design follows prior two-way and enhancement attention. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 and LRS2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Video direction, speed and audio-video order targets; clean-audio refinement | No temporal target on the visual stream (160) | [[3]](#ref-3) 4.2% N-WER with these losses (2025) | ahead |
| M03 Training and adaptation | Noise-augmented AV-HuBERT Large, noise on every utterance | Fine-tuning a pre-trained audio-visual encoder | – | standard |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Two-way cross-attention before the encoder | Concatenation; cross-modal attention in 8 of 160 prior | [[3]](#ref-3) 4.2% N-WER (2025) | standard |
| M07 Lexicon and LM | Sequence-to-sequence decoder of the AV-HuBERT recipe | Varies | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Four noise types, five SNRs; babble-only ablations; no repeated runs | Stated-SNR noise, one value per condition | – | standard |
| M13 Device and cost | Offline; 500M parameters against 477M | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- Following UniVPM and AV-HuBERT "including the noise augmentation and evaluation protocol" (App. A.1): the target adds 0 dB noise to every training utterance (Sec. 4.1); AV-HuBERT and UniVPM add it with probability 0.25 [[5]](#ref-5) [[2]](#ref-2). The target's own ASR-only row already reaches 14.6% on noise-dominant MUSAN babble, against 15.6% for published AV-HuBERT and 14.3% for UniVPM, so about 30% of its 15.6% to 12.2% gain over AV-HuBERT on that condition precedes the new losses (inferred; that recipe also changes steps and freezing)<!--calc-->. The authors concede the clean-speech cost as a robustness trade-off (Sec. 4.2).
- "Especially excelling in babble and speech noise" (Sec. 4.2): against UniVPM the babble average falls from 9.3% to 8.1% and speech from 4.1% to 2.9%, while music and natural rise from 3.6% to 3.7% (Table 1).
- Table 1 colours the AV-HuBERT row as LRS3 babble, but its values are MUSAN results: Shi et al.'s LRS3-babble row reads 34.9, 16.6, 5.8, 2.6, 2.0 (average 12.4) [[5]](#ref-5), and UniVPM reprints the target's values under "All the noisy data contains MUSAN (2015) noise." Sec. 4.2's comparison with AV-HuBERT (5.7% and 4.9%) thus sets LRS3-babble results against MUSAN ones; the matched gain is 5.8% to 4.6%.
- That the temporal learning and attention design is "essential" (Sec. 5): the ablations use MUSAN babble only and differ by 0.2 to 0.8 point (Table 4), with no repeated runs; dropping the direction loss costs 0.3 point<!--calc-->.
- "Better representations of lip movements" (Sec. 4.3) rests on a video-only probe with zeroed audio, 32.5% against 33.7%, with no repeated runs.

## What the field needs next

- M03/M12: retrain UniVPM and the target under both noise schedules to split the margin between schedule and components.
- M02: direction and speed targets on a lip-reading model trained without audio.
- M12: ablations over all four noise types with three seeds.

## Questions for the authors

- Does the ASR-only row of Table 3 include the attention modules and the 48k-step freeze?
- Why is the AV-HuBERT row of Table 1 coloured as LRS3 babble when its values are MUSAN results?
- How many runs underlie each cell, and what is the run-to-run spread?

## Appendix: literature search

- Dating and population: target first public 2024-07 (arXiv:2407.03563 v1); prior before 2024-01, [concurrent] 2024-01 to 2025-01, [later] after 2025-01. One shared population for both slots: AVSR decoders named in the title or study summary (shared population of the fusion topic table; surveys, datasets without decoders, perception, enhancement without recognition, synthesis and keyword spotting removed; versions merged; target excluded): 268 unique studies, 160 prior, 30 [concurrent], 78 [later]. Yardstick: typical of the field. Same-group work: [[3]](#ref-3) [later]. Known-item recall over the AVSR decoders the target cites that have a page in the collection: 16 of 16 (recall 1.0).
- M02, avsr-video-temporal-pretext-targets. Inclusion rule: AVSR decoders of the shared population classified by training-only self-supervised targets on the visual stream about temporal structure (frame order, audio-video order, playback direction, playback speed); temporal modelling layers, test-time corruptions and recording playback excluded; contrastive or synchronisation alignment recorded as the closest design. Counts: 31 unique studies slot-filled for M02; 296 unique studies with keyword matches over 5,944 source texts in the whole collection (all signal types); among the 160 prior AVSR decoders 11 keyword matches, 0 uses; 87 whole-collection matches in a lip, face, audio-visual or video context up to 2024, all classified, 0 speech decoders with such a target. Usual design: no temporal pretext target on the visual stream, 160 of 160 (11 keyword matches classified, 0 uses). Read in full: [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7), [[2]](#ref-2), [[5]](#ref-5) (prior); [[3]](#ref-3) (state of the art). Known-item recall 1.0.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: AVSR decoders of the shared population classified by fusion design before the encoder or decoder; concatenation; cross-modal attention between the streams, uses separated from mentions at the matching passage; decoder attention over an encoder output excluded. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies with keyword matches. Prior (160): concatenation 88 keyword matches; cross-modal attention 14 keyword matches, 8 uses, 6 mentions. [Concurrent] (30): cross-modal attention 11 keyword matches. [Later] (78): 24. Cited by the target outside the collection: Wei et al. 2020 (APSIPA ASC), attentive cross-modal fusion. Usual design: concatenation, 88 of 160 (mention count, pattern match). Read in full: [[6]](#ref-6), [[2]](#ref-2), [[5]](#ref-5) (prior); [[3]](#ref-3) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Target; first public as arXiv:2407.03563 v1 (2024-07); text read: v3 (14 Oct 2024), headline values unchanged from v1. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
2. <a id="ref-2"></a>Hu, Y., Li, R., Chen, C., Qin, C., Zhu, Q., Chng, E. S. “Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (ACL 2023), Volume 1: Long Papers*, 2023, 15213-15232. doi:[10.18653/v1/2023.acl-long.848](https://doi.org/10.18653/v1/2023.acl-long.848). arXiv:[2306.10563](https://arxiv.org/abs/2306.10563). Prior; the best earlier result under the same noisy-LRS3 protocol (5.2% N-WER, MUSAN babble); trains with 0 dB noise at probability 0.25. [wiki: acl-2023-848-univpm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2023-848-univpm/article.md) [wiki: arxiv-2306.10563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10563/article.md)
3. <a id="ref-3"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Same group; decoder expert groups that, combined with the target's losses and attention, give 4.2% N-WER under the same protocol. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mohave-mixture-of-hierarchical-audio-visual-experts-for-robust-speech-recognition) [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
4. <a id="ref-4"></a>Jenni, S., Black, A., Collomosse, J. “Audio-Visual Contrastive Learning with Temporal Self-Supervision.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37, 7996-8004. doi:[10.1609/aaai.v37i7.25967](https://doi.org/10.1609/aaai.v37i7.25967). arXiv:[2302.07702](https://arxiv.org/abs/2302.07702). Prior; audio-visual action-recognition work the target cites as the source of its temporal targets.
5. <a id="ref-5"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; the noise-augmented AV-HuBERT Large backbone and the noise protocol, with 0 dB training noise at probability 0.25. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
6. <a id="ref-6"></a>Hu, Y., Li, R., Chen, C., Zou, H., Zhu, Q., Chng, E. S. “Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition.” *Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence (IJCAI 2023)*, 2023, 5076-5084. doi:[10.24963/ijcai.2023/564](https://doi.org/10.24963/ijcai.2023/564). arXiv:[2305.09212](https://arxiv.org/abs/2305.09212). Prior; two-way audio-visual cross-attention and frame-level audio-visual contrastive alignment during recognition training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition) [wiki: arxiv-2305.09212](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.09212/article.md)
7. <a id="ref-7"></a>Chung, S., Chung, J. S., Kang, H. “Perfect Match: Improved Cross-modal Embeddings for Audio-visual Synchronisation.” *ICASSP 2019 - 2019 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 3965-3969. doi:[10.1109/ICASSP.2019.8682524](https://doi.org/10.1109/ICASSP.2019.8682524). arXiv:[1809.08001](https://arxiv.org/abs/1809.08001). Prior; audio-visual synchronisation as self-supervision for lip-reading features. [wiki: arxiv-1809.08001](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.08001/article.md)
8. <a id="ref-8"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior; auxiliary action-unit regression on the visual stream of an AVSR model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
9. <a id="ref-9"></a>Hong, J., Kim, M., Yoo, D., Ro, Y. M. “Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2838-2842. doi:[10.21437/Interspeech.2022-11311](https://doi.org/10.21437/Interspeech.2022-11311). arXiv:[2207.06020](https://arxiv.org/abs/2207.06020). Prior; visual-to-audio cross-modal attention that masks noisy audio features before fusion. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-context-driven-audio-feature-enhancement-for-robust-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-2207.06020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.06020/article.md)
10. <a id="ref-10"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *ICASSP 2024 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2024, 8150-8154. arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Multi-layer cross-attention fusion for AVSR, cited by the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)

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
- [`components/M02/avsr-video-temporal-pretext-targets.csv`](../../components/M02/avsr-video-temporal-pretext-targets.csv): M02 topic "avsr-video-temporal-pretext-targets", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
