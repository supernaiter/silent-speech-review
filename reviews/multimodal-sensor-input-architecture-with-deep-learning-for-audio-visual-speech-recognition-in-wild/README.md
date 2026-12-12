# Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild

Yibo He, Kah Phooi Seng, Li Minn Ang. Sensors 23(4):1834, 2023. [doi:10.3390/s23041834](https://doi.org/10.3390/s23041834)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in BBC and TED video (LRS2, LRS3) | Public broadcast or lecture audio-visual corpora |  | ● Standard (No new recording.) |
| M02 Teacher signal | Character transcripts with CTC | Character or subword transcripts |  | ● Standard (As in TM-CTC.) |
| M03 Train / calibrate | Wav2Lip-generated lip video added to training, plus flips, frame removal, babble | Recorded video only, no generated visual training input | 343 of 349 | ● Standard (Generated lip video trained lip readers before; here it raises audio-visual and visual-only WER.) |
| M04 Use-time act | Voiced speech, audio and mouth video | Voiced speech, audio and video |  | ● Standard (As in the field.) |
| M05 Sensing | Microphone and mouth crops from broadcast or TED video | Microphone and mouth-region crops |  | ● Standard (As in TM-CTC.) |
| M06 Decoding | TM-CTC (ResNet front-end, transformer encoder, CTC) | Transformer or conformer encoders with CTC and/or attention decoding |  | ● Standard (Copied from Afouras et al. 2018.) |
| M07 Runtime aids | Beam search (width 100) with an external language model | Beam search with an external language model |  | ● Standard (Beam width set on the validation set.) |
| M08 Output | Characters | Characters or subwords |  | ● Standard (As in TM-CTC.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard (As in the field.) |
| M12 Evaluation | LRS2 and LRS3 test sets, clean and babble; no repeated runs or spread reported | One WER per system on the corpus test sets, noise SNR stated |  | ✕ Not reported (Test SNR and run spread not given; noisy audio-visual WER rises with the augmentation.) |
| M13 Hardware & limits | A100 GPU named; no model size or timing | Not reported in most offline studies |  | ✕ Not reported (No parameter count or decoding time.) |

</details>

## Verdict

At publication the proposed system's 8.4% word error rate (WER) on clean LRS2, audio-visual with beam search and a language model (7.1% without the generated video) [[1]](#ref-1), was below the best earlier LRS2 result, 2.6% without a language model [[2]](#ref-2) (3.7% for the best conformer system [[3]](#ref-3)); today the same test stands at 1.3% [[4]](#ref-4). The one changed component, Wav2Lip-generated lip video in the training set (M03), is standard: generated lip video had trained lip readers, once with the same generator [[5]](#ref-5), and generated visual features had trained audio-visual recognisers [[6]](#ref-6) (Appendix). The paper's own tables contradict its central claim: with the generated video, audio-visual WER rises in all four conditions by 1.3 to 4.2 points, visual-only WER by 6.5 (LRS2) and 7 points (LRS3)<!--calc-->. Only audio-only rows improve (Tables 2 and 3), and those models take no video, so the "noise-rejection advantage" is not an effect of the generated video. The recogniser is the 2018 TM-CTC [[7]](#ref-7) trained with the 5 dB babble recipe of [[2]](#ref-2).

## Against the field, component by component

### M03 Training: generated lip video as augmentation

**Usual approach:** 343 of 349 earlier lip-reading and audio-visual decoders train on recorded video only; the six exceptions train lip readers on lip video generated from text or speech [[8]](#ref-8) [[5]](#ref-5) or on re-rendered clips, or audio-visual recognisers on visual features generated from audio [[6]](#ref-6) (Appendix).

**State of the art:** SynthVSR (2023, [concurrent]) reaches 27.9% visual-only WER on LRS3 with all 438 labelled hours plus synthetic lip video [[9]](#ref-9), 16.9% with added pseudo-labelled video, against the paper's 74.0% with generated video and 67% without (Table 3); clean LRS2 audio-visual stands at 1.3% (2026) [[4]](#ref-4), against 8.4% here.

The closest prior drives the same generator with synthetic speech for a word lip reader and adds a domain-adaptation step "to bridge the real-synthetic domain gap" [[5]](#ref-5). The paper has no such step and does not state how many generated clips are added, which audio drives them, or whether the originals are kept (Sec. 3). A clip driven by its own audio repeats a real clip's labels with a synthetic mouth<!--calc-->, and the tables fit a pure domain gap: visual-only WER rises from 55.0% to 61.5% (LRS2) and from 67% to 74.0% (LRS3), and audio-visual WER by 12% to 18% relative in all four conditions (Tables 2 and 3)<!--calc-->. The authors concede that TM-CTC alone "is much better at lip reading" (Sec. 4.2). Standard: new only in where generated video is used, and harmful wherever it can act.

### M12 Evaluation: the audio-only rows

**Usual approach:** one WER per system under a stated noise condition; the TM-CTC source paper uses babble at 0 dB SNR [[7]](#ref-7). This paper states its training clutter (5 dB, p = 0.25, Sec. 3) but not the test SNR (Sec. 4.2), and reports no repeated runs.

**State of the art:** the matched reference is the original TM-CTC (2018), 23.6% audio-visual WER on LRS2 under 0 dB babble [[7]](#ref-7), against the paper's 23.7% and 27.9% at an unstated SNR (Table 2).

The claim that "the Wav2Lip+TM–CTC model has significant noise-rejection advantages over TM–CTC" (Sec. 4.2) fails on the system the paper proposes: noisy audio-visual WER rises from 23.7% to 27.9% on LRS2 and from 27.7% to 31.9% on LRS3, 4.2 points on both (Tables 2 and 3)<!--calc-->. The claim rests on audio-only rows instead: noisy LRS2 from 56.1% to 52% and LRS3 from 55.4% to 51.5% with beam search, 65.6% to 60.2% and 61.9% to 56.0% greedy (Tables 2 and 3). An audio-only model receives no frames (Sec. 3), so these 3.9 to 5.9 point gaps can only come from the audio side, such as more audio copies with fresh babble, or from run-to-run variation, which is not measured<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in BBC and TED video (LRS2, LRS3) | Public broadcast or lecture audio-visual corpora | – | standard |
| M02 Training-only supervision | Character transcripts with CTC | Character or subword transcripts | – | standard |
| M03 Training and adaptation | Wav2Lip-generated lip video added to training, plus flips, frame removal, babble | Recorded video only, no generated visual training input (343) | [[9]](#ref-9) 27.9% LRS3 visual-only WER, 438 h real plus synthetic video; 16.9% with added pseudo-labelled video (2023) | standard |
| M04 Use-time action | Voiced speech, audio and mouth video | Voiced speech, audio and video | – | standard |
| M05 Sensors | Microphone and mouth crops from broadcast or TED video | Microphone and mouth-region crops | – | standard |
| M06 Processing and decoding | TM-CTC (ResNet front-end, transformer encoder, CTC) | Transformer or conformer encoders with CTC and/or attention decoding | [[4]](#ref-4) 1.3% LRS2 audio-visual WER, clean, no LM (2026) | standard |
| M07 Lexicon and LM | Beam search (width 100) with an external language model | Beam search with an external language model | – | standard |
| M08 Output | Characters | Characters or subwords | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | LRS2 and LRS3 test sets, clean and babble; no repeated runs or spread reported | One WER per system on the corpus test sets, noise SNR stated | – | not reported |
| M13 Device and cost | A100 GPU named; no model size or timing | Not reported in most offline studies | – | not reported |

## Where the claims outrun the evidence

- The Conclusion says the augmentation "enhanced the performance of the AVSR frameworks in the wild" (Sec. 5); no visual-only or audio-visual row in Tables 2 and 3 supports it.
- Sec. 4.2 attributes the audio-only change to "using Wav2Lip to synchronize the generated video character mouthing with the input speech", which has no path into a model without video input (Sec. 3).
- On clean LRS3 both audio-visual models trail their audio-only twins (11.3% against 10.5%; 12.6% against 9.8%, Table 3), unlike the original TM-CTC (7.5% against 8.9%) [[7]](#ref-7).
- The baseline's noisy audio-visual cells, 23.7% (LRS2) and 27.7% (LRS3), sit at the source paper's 0 dB values of 23.6% and 27.7% [[7]](#ref-7), although the test SNR is unstated (Sec. 4.2).

## What the field needs next

- M03: generated lip video driven by new utterances, adding label sequences as in SynthVSR [[9]](#ref-9), with real-synthetic adaptation [[5]](#ref-5) and equal training updates.
- M12: repeated trainings to measure run spread, and the 0 dB babble test [[7]](#ref-7) beside any new noise condition.

## Questions for the authors

- Which audio drives each generated clip, how many were added, and were the originals kept?
- What SNR was used at test time, and were the TM-CTC baselines retrained or taken from the source paper?
- How many runs stand behind each row?

## Appendix: literature search

Target first public 2023-02 (Sensors, published 7 February 2023; no preprint). Prior means first public before 2022-08; [concurrent] 2022-08 to 2023-08; [later] after 2023-08.

- M03, synthetic-biosignal-training-data (topic table, appended). Inclusion rule: lip-reading, VSR and AVSR recognisers trained on visual input generated by a model (lip or face video driven by text or speech, visual features generated from audio, or real clips re-rendered in new poses), alone or with recorded video; talking-face generators with no recogniser trained on their output, generation only at test time or inside a loss, perception studies, surveys, datasets and related-work mentions excluded; versions merged by record key and real title. Population: 1,037 unique studies whose title or component record names lip reading, VSR or AVSR (target excluded): 458 prior, 58 [concurrent], 88 date unresolved, 363 [later], 70 undated. Prior decoders after screening: 349 (excluded: 79 with no decoding task, 19 datasets or observational studies, 8 surveys, 3 perception or human-training studies). Design search: generated, synthetic, animated or rendered lip, face, visual or video input within one sentence of train, augment, scale or pretrain, plus talking-face tool names (Wav2Lip, talking-face generation, speech-driven animation), main text only; pattern match (unique studies), every match decided. Usual design: recorded video only, 343 of 349. Generated visual input, 6 of 349: lip video generated from text or speech 3 (one with Wav2Lip), re-rendered real clips 1, visual features generated from audio for AVSR 2; generated lip video added to a sentence-level AVSR training set 0. Seven other prior matches name a talking-face tool in related work or as a separate task and are excluded. [concurrent]: SynthVSR included. [later]: the same authors' Wav2Lip-GAN AVSR study (Information, 2023-10). Known-item recall: 3 of 3 seeds (Kumar et al. 2019, DualLip 2020, Sen et al. 2021). Deciding priors read: [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8); system-level comparison read: [[7]](#ref-7), [[3]](#ref-3), [[2]](#ref-2); state of the art read: [[9]](#ref-9), [[4]](#ref-4).
- M12 has no topic table; the matched reference is the TM-CTC source paper's LRS2 and LRS3 table [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>He, Y., Seng, K. P., Ang, L. M. “Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild.” *Sensors*, 2023, 23(4), 1834. doi:[10.3390/s23041834](https://doi.org/10.3390/s23041834). Target. [wiki: doi-10.3390-s23041834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23041834/article.md) [wiki: pmc-9959127-avsrwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-avsrwild/article.md) [wiki: pmc-9959127-wav2lip-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-wav2lip-avsr/article.md)
2. <a id="ref-2"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Prior; best earlier LRS2 audio-visual result (2.6% without an external LM); same 5 dB babble training recipe. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: doi-10.18653-v1-2022.acl-long.308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2022.acl-long.308/article.md) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; best earlier conformer result on LRS2 audio-visual. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; best LRS2 audio-visual result today. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *arXiv preprint*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Prior; Wav2Lip-generated lip video trains a word lip reader. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/personalized-one-shot-lipreading-for-an-als-patient) [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
6. <a id="ref-6"></a>Su, R., Liu, X., Wang, L. “Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription.” *Interspeech 2018*, 2018, 3509-3513. doi:[10.21437/Interspeech.2018-1063](https://doi.org/10.21437/Interspeech.2018-1063). Prior; AVSR trained on visual features generated from audio. [wiki: isca-su18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su18b_interspeech/article.md) [wiki: isca-su18b-crossdomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su18b-crossdomain/article.md)
7. <a id="ref-7"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; source of the TM-CTC recogniser. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
8. <a id="ref-8"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition.” *AAAI Conference on Artificial Intelligence*, 2020. arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior; GAN clips driven by TTS audio train a lip reader. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
9. <a id="ref-9"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Concurrent; synthetic lip video for LRS3 visual speech recognition. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)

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
- [`components/M03/synthetic-biosignal-training-data.csv`](../../components/M03/synthetic-biosignal-training-data.csv): M03 topic "synthetic-biosignal-training-data", every candidate paper with its decision (1526 slot-filled, 13 pattern match, usual design in 8, 3 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition](../av-cpl-continuous-pseudo-labeling-for-audio-visual-speech-recognition/) (2023). Well below the best LRS3 lip-reading result of its time (45.3% vs 23.1% WER); new in relabelling unlabelled video during training, but with no shown accuracy gain over offline labelling.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation](../av-transpeech-audio-visual-robust-speech-to-speech-translation/) (2023). First direct speech-to-speech translation from lip and audio-visual input (45.2 / 33.6 BLEU), since passed by AV2AV (50.9 / 41.4); low-resource gains rest on extra audio data and pre-training.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
