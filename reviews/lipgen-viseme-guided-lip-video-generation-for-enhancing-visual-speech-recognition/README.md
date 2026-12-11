# LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition

Bowen Hao, Dongliang Zhou, Xiaojie Li, Xingyu Zhang, Liang Xie, Jianlong Wu, Erwei Yin. ICASSP 2025, 1-5, 2025. [doi:10.1109/ICASSP49660.2025.10889163](https://doi.org/10.1109/ICASSP49660.2025.10889163) · [arXiv:2501.04204](https://arxiv.org/abs/2501.04204)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW speech plus animated faces | Benchmark broadcast speech |  | ● Standard (LRW training data plus generated clips.) |
| M02 Teacher signal | Word labels plus 18-class viseme set | Word labels only | 48 of 56 | ● Standard (Phoneme targets on LRW since 2020.) |
| M03 Train / calibrate | 400,000 clips animated from LRW audio | Recorded video only | 493 of 502 | ● Standard (9 earlier systems; +0.2 points on LRW.) |
| M04 Use-time act | Pre-cut 1.16 s word clips | Pre-cut word clips |  | ● Standard (LRW protocol.) |
| M05 Sensing | 96x96 grayscale mouth crops | Mouth crops |  | ● Standard (Pre-processing of Feng et al.) |
| M06 Decoding | 3D ResNet-18 + TSM, DC-TCN | ResNet-18 with temporal convolution |  | ● Standard (Recipe of Ma et al. 2022.) |
| M07 Runtime aids | Word-boundary input not stated | No word-boundary input at test |  | ✕ Not reported (Ma et al. measured 1.7 points from boundaries.) |
| M08 Output | Closed-set argmax over 500 words | Closed-set word class |  | ● Standard (LRW task.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW labels; own pose test copy | Benchmark labels |  | ● Standard (Test copy built by the authors.) |
| M12 Evaluation | LRW top-1; λ chosen on reported scores | LRW top-1, no run spread |  | ✕ Not reported (Lead over cro-TSM 0.1-0.4 points by λ.) |
| M13 Hardware & limits | One RTX 4090 | Training hardware |  | ● Standard (Training hardware only.) |

</details>

## Verdict

LipGen's 92.8% LRW top-1 accuracy [[1]](#ref-1) was below the best when it appeared and still is, under either word-boundary condition: SyncVSR, public seven months earlier<!--calc-->, reaches 93.2% without and 95.0% with boundaries, from 157 h of LRW video with audio tokens from a pretrained quantizer, mean of three runs [[2]](#ref-2). If LipGen used boundaries (not stated), it is level with the best single word-label model, 92.8% [[3]](#ref-3). Both changed components are standard: generated training faces (M03) add 0.2 points and viseme targets (M02) 0.4. The strongest overreach is the claimed lead: the "additional 0.4% improvement over the prior state-of-the-art" sets 92.8% against the 92.4% reported for [[4]](#ref-4), with λ picked on the same LRW scores and an own baseline of 89.5% (Table III). The step from that baseline to "LipGen w/ LRW" (2.3 points on LRW, 0.9 on the pose test) exceeds all named components together and is never explained<!--calc-->.

## Against the field, component by component

### M03 Training data: faces animated from LRW audio

**Usual approach:** Recorded video only, in 493 of 502 earlier lip-reading and audio-visual recognisers (Appendix). Of the other 9, 5 train on video generated from text or speech, such as SynthVSR [[5]](#ref-5) and Wav2Lip augmentation [[6]](#ref-6); on LRW, Cheng et al. re-render real clips in new poses [[7]](#ref-7).

**State of the art:** SyncVSR [[2]](#ref-2) (2024) on LRW, without generated video. With it, SynthVSR cuts LRS3 WER from 36.7% to 28.4% [[5]](#ref-5).

The clips reuse LRW speech, adding faces and poses but no new words: 400,000 clips beside 488,766 real ones give 0.2 points, which the authors attribute to the synthetic-real gap (§III-D). On the pose test the 1.3-point step (80.5% to 81.8%, Table II) is an upper bound: the paper does not list what else separates the rows<!--calc-->. Re-rendered clips gave +0.30 points on LRW and +9.52 on a pose test [[7]](#ref-7)<!--calc-->; Wav2Lip augmentation raised visual-only LRS2 WER from 61.60% to 73.00% with greedy decoding [[6]](#ref-6). Verdict: standard; 9 earlier systems train on generated visual input (Appendix).

### M02 Training-only supervision: multi-label viseme targets

**Usual approach:** Word labels only, in 48 of 56 earlier LRW and LRW-1000 word-level decoders (Appendix); 7 add audio-derived targets and 1 dictionary phoneme sequences [[8]](#ref-8). None reports word accuracy with viseme targets, nor did a search of every study's main text find one (Appendix); visemes were trained earlier on LRW clips without word accuracy [[9]](#ref-9), on English sentences [[10]](#ref-10) [[11]](#ref-11) and for Persian [[12]](#ref-12).

**State of the art:** SyncVSR [[2]](#ref-2) (2024), with audio-token targets.

The viseme set follows from the word label (§II-B), so it carries no clip information beyond that label, only dictionary knowledge of which words share mouth shapes, as SBL's phoneme targets do; the paper's "bet" and "bat" get identical sets. Visemes add 0.4 points and TAFM 0.4 more (Table III), one run each, and the TAFM step is the best of three λ settings (M12). Verdict: standard; dictionary phonetic targets on LRW came first [[8]](#ref-8).

### M12 Evaluation: λ chosen on the reported LRW scores

**Usual approach:** LRW top-1, one number per system, as in every row of Table I.

**State of the art:** SyncVSR [[2]](#ref-2) (2024) reports a three-run mean and spread.

Table III scores λ = 0.05, 0.1 and 0.2 at 92.6%, 92.8% and 92.5% on LRW, and §III-D picks λ from them; no validation split is named, though LRW has 25,000 validation clips (§III-A). The headline 92.8% and the TAFM gain are thus the best of three settings on the reported set. At λ = 0.05 the lead over cro-TSM's 92.4% falls to 0.2 points, at λ = 0.2 to 0.1<!--calc-->, which undoes the claimed lead. Verdict: not reported; no selection split is stated.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW speech plus animated faces | Benchmark broadcast speech | – | standard |
| M02 Training-only supervision | Word labels plus 18-class viseme set | Word labels only (48) | 93.2% without / 95.0% with boundaries [[2]](#ref-2) | standard |
| M03 Training and adaptation | 400,000 clips animated from LRW audio | Recorded video only (493) | 93.2% without / 95.0% with boundaries [[2]](#ref-2) | standard |
| M04 Use-time action | Pre-cut 1.16 s word clips | Pre-cut word clips | – | standard |
| M05 Sensors | 96x96 grayscale mouth crops | Mouth crops | – | standard |
| M06 Processing and decoding | 3D ResNet-18 + TSM, DC-TCN | ResNet-18 with temporal convolution | – | standard |
| M07 Lexicon and LM | Word-boundary input not stated | No word-boundary input at test | 93.2% without / 95.0% with boundaries [[2]](#ref-2) | not reported |
| M08 Output | Closed-set argmax over 500 words | Closed-set word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRW labels; own pose test copy | Benchmark labels | – | standard |
| M12 Evaluation | LRW top-1; λ chosen on reported scores | LRW top-1, no run spread | – | not reported |
| M13 Device and cost | One RTX 4090 | Training hardware | – | standard |

## Where the claims outrun the evidence

- "achieving new state-of-the-art performance" (Sec. I) ignores SyncVSR [[2]](#ref-2) and Ma et al.'s 93.4% ensemble; Table I gives Ma et al. 92.1%, matching two of its rows, not its best single model [[3]](#ref-3).
- The text names cro-TSM as the baseline (Sec. III-C), but Table III's baseline is 89.5%, 2.9 points under its reported 92.4% [[4]](#ref-4)<!--calc-->.
- "a 3% performance improvement over the baseline" is 3.3 points, of which the named components give 1.0 (§III-D)<!--calc-->.
- The title's "viseme-guided" generation is driven by audio and a reference image (§II-A), though Fig. 3 labels frames "Viseme-driven"; visemes enter only the loss (§II-B).
- "validated on multiple lip reading datasets" (§IV): only LRW and its pose-transformed test copy.

## What the field needs next

- M03: generated faces against re-rendered real clips [[7]](#ref-7) at equal counts, on one pose test.
- M02: viseme, phoneme and audio-token targets on one backbone, over several seeds [[2]](#ref-2).

## Questions for the authors

- Are word boundaries used in training or at test?
- Which LRW split supplied the audio for the generated clips?
- What separates "LipGen w/ LRW" from the baseline?
- On which split was λ chosen, how many runs stand behind each row, and is the viseme branch used at inference?

## Appendix: literature search

Target first public 2025-01 (arXiv v1, 8 Jan 2025; ICASSP 2025). Prior: first public before 2024-07; [concurrent]: 2024-07 to 2025-07; [later]: after; month from the arXiv id or earliest version, else year (2024 and 2025 without a month: date unresolved). Versions merged by record key and real title.

- M03, topic synthetic-biosignal-training-data (topic table, appended). Inclusion rule: lip-reading or audio-visual recognisers trained on visual input generated by a model (lip or face video driven by speech or text, visual features generated from audio, or real clips re-rendered in new poses), alone or with recorded video; human perception studies, frames used only inside a loss, and related-work mentions excluded. Counts across all signals and years: slot-filled 1,526 unique studies; keyword matches 13 unique studies. Lip-reading and audio-visual population: 1,039 unique studies; 647 prior (two undated studies dated by venue), 144 removed (99 without a decoding task, 29 dataset or observational only, 12 surveys, 4 perception), two records of one study merged, leaving 502 decoders. Prior main-text keyword matches, 42, every one decided: 9 included (lip or face video from text or speech 5, among them [[5]](#ref-5) and [[6]](#ref-6); re-rendered real clips 1 [[7]](#ref-7); generated visual features for audio-visual recognition 3), 6 named exclusions and 27 talking-face tool mentions excluded; of the 9, 1 trains and tests on LRW. [concurrent]: 1 included, read in full [[13]](#ref-13). Read: [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2).
- M02, topic word-lipreading-phonetic-auxiliary-targets (new topic). Inclusion rule: word-level lip-reading classifiers reporting top-1 accuracy on English LRW or LRW-1000, merged by real title, plus every decoder the target cites, sorted by training supervision besides the word label (dictionary phonetic units, audio-derived targets, word labels only); sentence-level decoders using LRW only for pre-training or as a frozen front end, works using only its vocabulary, keyword spotting, synthesis, enhancement, other-language corpora and surveys excluded. Counts: slot-filled 7 and keyword matches 241 unique studies (161 entries of the topic table lrw-word-boundary-input, which holds English LRW keyword matches and the works its own target cites; 61 further lip-reading decoders naming LRW or LRW-1000 in the main text; 21 references of this target not already present; two more version pairs merged), every one decided: 83 included (56 prior, 9 [concurrent], 12 [later], 6 date unresolved), 158 excluded. Prior design: word labels only 48 (4 without source text, decided on the citing paper's description), audio-derived targets 7, dictionary phonetic units 1 [[8]](#ref-8), viseme targets 0. Main-text viseme search over every study with source text: sentences naming visemes with a loss, label, target, classifier or auxiliary task match 241 records (169 studies); recall sample, the 23 prior records (20 studies) that also name LRW, each read at the matching sentences: none is an LRW or LRW-1000 word classifier with viseme targets reporting top-1. Viseme targets appear in [[9]](#ref-9) (viseme error rate on LRW clips), [[10]](#ref-10) and [[11]](#ref-11) (English sentences) and [[12]](#ref-12) (Persian). No [later] or [concurrent] LRW result in the population exceeds [[2]](#ref-2). Read: [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[3]](#ref-3).
- Target references: 12 of 32 are LRW word-level decoders (included, among them [[4]](#ref-4), [[3]](#ref-3) and [[7]](#ref-7)); the other 20 (sentence-level systems, corpora, the animation model, image and fashion models, optimisers) are excluded.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hao, B., Zhou, D., Li, X., Zhang, X., Xie, L., Wu, J., et al. “LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889163](https://doi.org/10.1109/ICASSP49660.2025.10889163). arXiv:[2501.04204](https://arxiv.org/abs/2501.04204). Target. [wiki: arxiv-2501.04204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04204/article.md)
2. <a id="ref-2"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; best LRW result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
3. <a id="ref-3"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; LRW recipe of the target's baseline lineage. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
4. <a id="ref-4"></a>Xiang, Y., Mamut, M., Yadikar, N., Ibrahim, G., Ubul, K. “The Collaboration of 3D Convolutions and CRO-TSM in Lipreading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 4890-4894. doi:[10.1109/ICASSP48485.2024.10446453](https://doi.org/10.1109/ICASSP48485.2024.10446453). Prior; the target's stated baseline, value as reported by the target (Table I).
5. <a id="ref-5"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; generated lip video for VSR training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
6. <a id="ref-6"></a>He, Y., Seng, K. P., Ang, L. M. “Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild.” *Sensors*, 2023, 23(4), 1834. doi:[10.3390/s23041834](https://doi.org/10.3390/s23041834). Prior; Wav2Lip augmentation for AVSR and VSR training. [wiki: pmc-9959127-avsrwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-avsrwild/article.md) [wiki: doi-10.3390-s23041834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23041834/article.md) [wiki: pmc-9959127-wav2lip-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-wav2lip-avsr/article.md)
7. <a id="ref-7"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 4357-4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). Prior; re-rendered LRW clips for training. [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
8. <a id="ref-8"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). Prior; phoneme-sequence targets on LRW and LRW-1000. [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
9. <a id="ref-9"></a>Sahrawat, D., Kumar, Y., Aggarwal, S., Yin, Y., Shah, R. R., Zimmermann, R. “"Notic My Speech" -- Blending Speech Patterns With Multimedia.” *arXiv preprint*, 2020. arXiv:[2006.08599](https://arxiv.org/abs/2006.08599). Prior; viseme recognition trained on LRW clips, viseme error rate only. [wiki: arxiv-2006.08599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.08599/article.md)
10. <a id="ref-10"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Prior; viseme classifier for English sentence lip reading (LRS2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues) [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md) [wiki: ieee-9272286-vislrs2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9272286-vislrs2/article.md)
11. <a id="ref-11"></a>Peymanfard, J., Reza Mohammadi, M., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *International Conference on Machine Vision and Image Processing (MVIP)*, 2022, 1-5. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Prior; video-to-viseme then viseme-to-character decoding on LRS2 and LRS3. [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
12. <a id="ref-12"></a>Peymanfard, J., Saeedi, V., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Leveraging Visemes for Better Visual Speech Representation and Lip Reading.” *arXiv preprint*, 2023. arXiv:[2307.10157](https://arxiv.org/abs/2307.10157). Prior; viseme targets for Persian lip reading. [wiki: arxiv-2307.10157](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.10157/article.md)
13. <a id="ref-13"></a>Yang, X., Cheng, X., Duan, J., Qiu, H., Hong, M., Fang, M., et al. “AudioVSR: Enhancing Video Speech Recognition with Audio Data.” *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2024, 15352-15361. doi:[10.18653/v1/2024.emnlp-main.858](https://doi.org/10.18653/v1/2024.emnlp-main.858). Concurrent; generated lip video mixed with real video. [concurrent] [wiki: acl-2024emnlp858-audiovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2024emnlp858-audiovsr/article.md)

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
- [`components/M02/word-lipreading-phonetic-auxiliary-targets.csv`](../../components/M02/word-lipreading-phonetic-auxiliary-targets.csv): M02 topic "word-lipreading-phonetic-auxiliary-targets", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M03/synthetic-biosignal-training-data.csv`](../../components/M03/synthetic-biosignal-training-data.csv): M03 topic "synthetic-biosignal-training-data", every candidate paper with its decision (1526 slot-filled, 13 pattern match, usual design in 8, 3 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
