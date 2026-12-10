# LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition

Bowen Hao, Dongliang Zhou, Xiaojie Li, Xingyu Zhang, Liang Xie, Jianlong Wu, Erwei Yin. ICASSP 2025, 1-5, 2025. [doi:10.1109/ICASSP49660.2025.10889163](https://doi.org/10.1109/ICASSP49660.2025.10889163) · [arXiv:2501.04204](https://arxiv.org/abs/2501.04204)

## Verdict

LipGen's 92.8% LRW top-1 accuracy [[1]](#ref-1) was below the best when it appeared and still is: SyncVSR, public seven months earlier, reaches 93.2% without and 95.0% with word boundaries from LRW data alone, with audio-token targets, mean of three runs [[2]](#ref-2), and Ma et al. had 92.8% for a single model with boundaries [[3]](#ref-3); LipGen does not say whether it uses boundaries. Both changed components are standard: generated training faces (M03) follow 9 earlier systems (Appendix), among them SynthVSR [[4]](#ref-4) and pose re-rendering on LRW [[5]](#ref-5), and add 0.2 points; viseme labels (M02) are a fixed function of the word label and add 0.4 points. The strongest overreach is the claimed lead: the "additional 0.4% improvement over the prior state-of-the-art" sets 92.8% against the 92.4% reported for [[6]](#ref-6), while the authors' own baseline scores 89.5% (Table III) and LipGen trains on 400,000 extra clips. The 2.3-point step from that baseline to the undefined "LipGen w/ LRW" row (91.8%) exceeds all named components together<!--calc-->. "Validated on multiple lip reading datasets" (Sec. IV) rests on LRW and a pose-transformed copy of its test set.

## Against the field, component by component

### M03 Training data: faces animated from LRW audio

**Usual approach:** Recorded video only, in 493 of 502 earlier lip-reading and audio-visual recognisers (Appendix). Of the other 9, 5 train on video generated from text or speech, among them SynthVSR on LRS3 [[4]](#ref-4) and Wav2Lip augmentation on LRS2 and LRS3 [[7]](#ref-7); only Cheng et al. work on LRW, re-rendering real clips in new poses [[5]](#ref-5). LipGen animates nearly 100,000 still faces with LRW audio (§II-A, §III-A).

**State of the art:** On LRW, SyncVSR [[2]](#ref-2) (2024) at 93.2% / 95.0%, with no generated video. With generated video, SynthVSR cuts LRS3 WER from 36.7% to 28.4% at 438 labelled hours [[4]](#ref-4); on LRW, LipGen's 92.0% against 91.8% (Table III) is the only entry. AudioVSR [[8]](#ref-8) [concurrent] mixes Wav2Lip and real video on LRS2 and LRS3.

The clips reuse LRW speech, so they add faces and poses but no new words or utterances: 400,000 clips beside 488,766 real ones give 0.2 points, which the authors call modest and attribute to the synthetic-real gap (§III-D). On their pose-transformed test the gain is 1.3 points (80.5% to 81.8%, Table II), a relative 1.6%, not the "relative improvement of 1.3%" stated<!--calc-->. Cheng et al. saw the same pattern with re-rendered clips, +0.30 points on LRW and +9.52 on their own pose test [[5]](#ref-5)<!--calc-->; LipGen faults that approach (§I) but never runs it on its pose set. Generated video can hurt: Wav2Lip augmentation raised visual-only LRS2 WER from 61.60% to 73.00% in [[7]](#ref-7). Verdict: standard; 9 earlier systems share the design (Appendix) and the LRW gain is 0.2 points from one run each.

### M02 Training-only supervision: multi-label viseme targets

**Usual approach:** Word labels only, in 59 of 68 earlier LRW and LRW-1000 word-level decoders (Appendix); 8 add audio-derived targets and 1 trains on dictionary phoneme sequences [[9]](#ref-9); none uses visemes (Appendix), which appear only outside this group, for Persian [[10]](#ref-10). LipGen maps each word to an unordered set of 18 viseme classes and adds a multi-label branch with class-wise attention pooling (TAFM, Sec. II-B, II-C).

**State of the art:** SyncVSR [[2]](#ref-2) (2024), with frame-level audio-token targets: 93.2% / 95.0%, against 92.8% here.

The viseme set follows from the word label, so it adds no information and can only regularise; the "bet" and "bat" pairs the paper names (§II-B) receive identical targets, so the branch gives no signal for the confusions that limit word-level lip reading. Audio tokens carry information from the signal and sit 0.4 points (without boundaries) to 2.2 points (with them) higher<!--calc-->. Both sides of each ablation step share data and labels: visemes add 0.4 points and TAFM 0.4 more (Table III), one run each and only on top of the generated data. Verdict: standard; dictionary phonetic targets on LRW came first [[9]](#ref-9), and the gain rests on one dataset.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW speech; faces animated from LRW audio | Benchmark broadcast speech | – | standard |
| M02 Training-only supervision | Word labels plus 18-class viseme set | Word labels only (59) | 95.0% / 93.2%, audio tokens [[2]](#ref-2) | standard |
| M03 Training and adaptation | 400,000 clips animated from LRW audio | Recorded video only (493) | 93.2% / 95.0%, no generated video [[2]](#ref-2) | standard |
| M04 Use-time action | Pre-cut 1.16 s word clips | Pre-cut word clips | – | standard |
| M05 Sensors | 96x96 grayscale mouth crops | Mouth crops | – | standard |
| M06 Processing and decoding | 3D ResNet-18 + TSM, DC-TCN | ResNet-18 with temporal convolution | – | standard |
| M07 Lexicon and LM | Word-boundary input not stated | Boundary input in its lineage | 95.0% with, 93.2% without [[2]](#ref-2) | not reported |
| M08 Output | Closed-set argmax over 500 words | Closed-set word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRW labels; own pose test copy | Benchmark labels | – | standard |
| M12 Evaluation | LRW top-1, one run per row | LRW top-1, no run spread | 95.0%, three-run mean [[2]](#ref-2) | standard |
| M13 Device and cost | One RTX 4090; generation cost not given | Training hardware | – | standard |

## Where the claims outrun the evidence

- "achieving new state-of-the-art performance" (Sec. I) ignores SyncVSR's 93.2% and 95.0% [[2]](#ref-2) and Ma et al.'s 92.8% single and 93.4% ensemble [[3]](#ref-3); Table I lists the latter at 92.1%, its row without self-distillation.
- Table I mixes boundary conditions: the MS-TCN and DC-TCN rows are without boundaries, the Feng et al. and Ma et al. rows with them [[3]](#ref-3), who measured 1.7 points from boundaries alone.
- The text names the cro-TSM model as the baseline (Sec. III-C), but Table III's baseline is 89.5%, 2.9 points under the 92.4% reported for [[6]](#ref-6)<!--calc-->.
- "a 3% performance improvement over the baseline" is 3.3 points, of which the named components give 1.0 (§III-D)<!--calc-->.
- The title's "viseme-guided" generation is driven by audio and a reference image (§II-A); visemes enter only the recogniser's loss (§II-B).

## What the field needs next

- M03: generated faces against re-rendered real clips [[5]](#ref-5) at equal counts, on one shared pose test.
- M03: clips driven by speech outside LRW, as [[4]](#ref-4) did for sentences.
- M02: viseme, phoneme and audio-token targets on one backbone, with and without boundaries, over several seeds [[2]](#ref-2).

## Questions for the authors

- Are word boundaries used in training or at test?
- Which LRW split supplied the audio for the generated clips?
- What does "LipGen w/ LRW" add to the baseline, and is that baseline a reproduction of the cro-TSM model?
- Is the viseme branch used at inference, and how many runs stand behind each row?

## Appendix: literature search

Target first public 2025-01 (arXiv v1, 8 Jan 2025; ICASSP 2025). Prior: first public before 2024-07; [concurrent]: 2024-07 to 2025-07; [later]: after; month from the arXiv id or earliest version, else year (2024 and 2025 without a month: date unresolved). Versions merged by record key and real title.

- M03, topic synthetic-biosignal-training-data (topic table, appended). Inclusion rule: lip-reading or audio-visual recognisers trained on visual input generated by a model (lip or face video driven by speech or text, visual features generated from audio, or real clips re-rendered in new poses), alone or with recorded video; human perception studies, frames used only inside a loss, and related-work mentions excluded. Counts across all signals and years: slot-filled 1,526 unique studies; pattern match 13 unique studies. Lip-reading and audio-visual population: 1,039 unique studies; 647 prior (two undated studies dated by venue), 144 removed (99 without a decoding task, 29 dataset or observational only, 12 surveys, 4 perception), two records of one study merged, leaving 502 decoders. Main-text pattern matches, every one decided: 9 prior included (lip or face video from text or speech 5, among them [[4]](#ref-4) and [[7]](#ref-7); re-rendered real clips 1 [[5]](#ref-5); generated visual features for audio-visual recognition 3); 1 included as trained and tested on LRW. [concurrent]: 1 included [[8]](#ref-8). Read: [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2).
- M02, topic word-lipreading-phonetic-auxiliary-targets (new topic). Inclusion rule: word-level lip-reading decoders reporting top-1 accuracy on English LRW or LRW-1000, merged by real title, plus every decoder the target cites, classified by training supervision besides the word label (dictionary phonetic units, audio-derived targets, word labels only); sentence-level decoders using LRW only for pre-training, keyword spotting, synthesis, enhancement, other-language corpora and surveys excluded. Counts: slot-filled 7 and pattern match 243 unique studies (161 entries of the topic table lrw-word-boundary-input, which holds English LRW keyword matches and the works its own target cites; 61 further lip-reading decoders naming LRW or LRW-1000 in the main text, after merging versions; 21 references of this target not already present), every one decided: 95 included (68 prior, 9 [concurrent], 12 [later], 6 date unresolved), 148 excluded. Prior design: word labels only 59 (4 without source text, decided on the citing paper's description), audio-derived targets 8, dictionary phonetic units 1 [[9]](#ref-9), viseme labels 0. No [later] or [concurrent] LRW result in the population exceeds [[2]](#ref-2). Read: [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3).
- Target references: 12 of 32 are LRW word-level decoders (included, among them [[6]](#ref-6), [[3]](#ref-3) and [[5]](#ref-5)); the other 20 (sentence-level systems, corpora, the animation model, image and fashion models, optimisers) are excluded.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hao, B., Zhou, D., Li, X., Zhang, X., Xie, L., Wu, J., et al. “LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889163](https://doi.org/10.1109/ICASSP49660.2025.10889163). arXiv:[2501.04204](https://arxiv.org/abs/2501.04204). Target. [wiki: arxiv-2501.04204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04204/article.md)
2. <a id="ref-2"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; best LRW result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
3. <a id="ref-3"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; LRW recipe of the target's baseline lineage. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
4. <a id="ref-4"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; generated lip video for VSR training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
5. <a id="ref-5"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 4357-4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). Prior; re-rendered LRW clips for training. [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
6. <a id="ref-6"></a>Xiang, Y., Mamut, M., Yadikar, N., Ibrahim, G., Ubul, K. “The Collaboration of 3D Convolutions and CRO-TSM in Lipreading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 4890-4894. doi:[10.1109/ICASSP48485.2024.10446453](https://doi.org/10.1109/ICASSP48485.2024.10446453). Prior; the target's stated baseline, value as reported by the target (Table I).
7. <a id="ref-7"></a>He, Y., Seng, K. P., Ang, L. M. “Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild.” *Sensors*, 2023, 23(4), 1834. doi:[10.3390/s23041834](https://doi.org/10.3390/s23041834). Prior; Wav2Lip augmentation for AVSR and VSR training. [wiki: pmc-9959127-avsrwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-avsrwild/article.md) [wiki: doi-10.3390-s23041834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23041834/article.md) [wiki: pmc-9959127-wav2lip-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-wav2lip-avsr/article.md)
8. <a id="ref-8"></a>Yang, X., Cheng, X., Duan, J., Qiu, H., Hong, M., Fang, M., et al. “AudioVSR: Enhancing Video Speech Recognition with Audio Data.” *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2024, 15352-15361. doi:[10.18653/v1/2024.emnlp-main.858](https://doi.org/10.18653/v1/2024.emnlp-main.858). Concurrent; generated lip video mixed with real video. [concurrent] [wiki: acl-2024emnlp858-audiovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2024emnlp858-audiovsr/article.md)
9. <a id="ref-9"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). Prior; phoneme-sequence targets on LRW and LRW-1000. [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
10. <a id="ref-10"></a>Peymanfard, J., Saeedi, V., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Leveraging Visemes for Better Visual Speech Representation and Lip Reading.” *arXiv preprint*, 2023. arXiv:[2307.10157](https://arxiv.org/abs/2307.10157). Prior; viseme targets for Persian lip reading. [wiki: arxiv-2307.10157](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.10157/article.md)
