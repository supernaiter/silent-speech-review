# "Notic My Speech" - Blending Speech Patterns With Multimedia

Dhruva Sahrawat, Yaman Kumar, Shashwat Aggarwal, Yifang Yin, Rajiv Ratn Shah, Roger Zimmermann. arXiv preprint, 2020. [arXiv:2006.08599](https://arxiv.org/abs/2006.08599)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced phrases, broadcast speech | Voiced read or broadcast speech |  | ● Standard (Audio unused at test.) |
| M02 Teacher signal | Viseme transcriptions; CTC loss as auxiliary task | Text or phoneme-level labels |  | ● Standard (Audio alignment only for the attention analysis.) |
| M03 Train / calibrate | Trained from scratch per corpus | Pre-training on larger corpora |  | ● Standard (CTC weights tuned on unstated data.) |
| M04 Use-time act | Offline recognition of recorded clips | Offline recognition |  | ● Standard (No real-time use.) |
| M05 Sensing | Five OuluVS2 views; one view on LRW and LRS3 | One camera view |  | ● Standard (Five views as in earlier OuluVS2 work; no subset test.) |
| M06 Decoding | Per-step view attention over per-view context vectors (hybrid CTC/attention) | Concatenated per-view streams, of 10 | 4 of 10 | ● Standard (Same weighting as audio-visual and microphone-array stream attention; not compared with concatenation.) |
| M07 Runtime aids | No language model or lexicon; beam width 5 | No language model on closed sets |  | ● Standard (Closed phrase set.) |
| M08 Output | Viseme sequence, 12 classes | Viseme labels from a phoneme-to-viseme map |  | ● Standard (Viseme map not given.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Viseme transcriptions of the prompts | Prompted transcripts |  | ● Standard (Phoneme-to-viseme mapping not given.) |
| M12 Evaluation | Viseme error rate; test speakers and runs not stated | Phrase accuracy, stated test speakers, of 9 | 7 of 9 | ▼ Behind (Headline margin is over the authors' own single-view model.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No hardware or latency figures for the compression use.) |

</details>

## Verdict

At publication the headline 13.70% viseme error rate on five-view OuluVS2 phrases [[1]](#ref-1) had no shared measure, since earlier recognisers report phrase accuracy, best 95.1% with all five views (mean of ten runs, 12 held-out speakers) [[2]](#ref-2); today the only phrase-accuracy figure for this architecture, 87.0% with three views in a later table of unstated provenance [[3]](#ref-3) [later], is 9.8 points below the best three-view result there (96.8%)<!--calc-->. The one changed component, view fusion, is standard: none of 10 earlier multi-view decoders weights views by learned attention (Appendix), but the same per-step weighting of per-stream context vectors was published for audio and video [[4]](#ref-4), which the paper cites, and for microphone arrays [[5]](#ref-5). The headline claim does not hold as worded: the "existing work" beaten by 4.99 points (Abstract) is the authors' own single-view model (Table 2), so four extra views and the attention are credited together. The evaluation is behind: 7 of 9 earlier OuluVS2 phrase recognisers report accuracy on stated held-out speakers (Appendix); this paper gives no phrase accuracy and no held-out speaker count or identity, and its "strong correlation" with human perception rests on 3 phrases per dataset and no statistic (Sec. 5.5).

## Against the field, component by component

### M06 Processing: fusion of five camera views

**Usual approach:** Of 10 earlier decoders combining simultaneous mouth views, 4 concatenate per-view features or streams [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), 2 pick a view combination with a pose classifier [[8]](#ref-8), [[9]](#ref-9), 1 fuses decisions with fixed weights [[10]](#ref-10), 1 stacks views at the input and 2 leave it unspecified (Appendix). The paper weights per-view context vectors by an attention recomputed at every output step; its CTC branch still concatenates (Sec. 3.2).

**State of the art:** In 2017, 95.6% mean (96.9% max) over ten runs with three views, 95.1% with five [[2]](#ref-2); since 2021, 96.8% with three views [[3]](#ref-3) [later], whose table lists this architecture (three views, figure of unstated source) at 87.0%, 9.8 points lower<!--calc-->.

No earlier multi-view lip reader uses learned attention over views (Appendix), but the mechanism exists: Zhou et al. replace the concatenation of per-stream context vectors with an attention-weighted sum at each decoding step, for audio and video [[4]](#ref-4), and stream attention over per-array encoders in a joint CTC/attention decoder already existed for multi-microphone recognition [[5]](#ref-5); the paper describes its module in nearly Zhou et al.'s words (Sec. 3.2). The decisive gap is the control: the hybrid baseline is frontal-only (Sec. 5.1) and the encoder-side variant is "less satisfactory" without a number (Sec. 3.2), so view attention is not compared with concatenation at five views (Table 2). Verdict: standard, a transfer of audio-visual stream attention whose advantage over concatenation is untested.

### M12 Evaluation: metric and test split

**Usual approach:** All 9 earlier recognisers on the ten OuluVS2 phrases report phrase accuracy, and 7 of 9 state their held-out test speakers, usually 12 [[2]](#ref-2), [[11]](#ref-11) (Appendix). The paper reports viseme error over 12 labels (Fig. 3) for "unseen speakers" (Sec. 5.1), with no speaker count, split or run count.

**State of the art:** Five views, 95.1% (ten runs, 12 test speakers) in 2017 [[2]](#ref-2); frontal only, 93.6% [[11]](#ref-11); three views, 96.8% in 2021 [[3]](#ref-3) [later]. None compares with 13.70% viseme error.

This undoes the headline: with no phrase accuracy, no comparison with existing work is possible, and the 4.99-point margin is 18.69% single-view minus 13.70% five-view, both the authors' models (Table 2), not a margin over published work, although the same group had reported OuluVS2 accuracy on 12 held-out speakers [[7]](#ref-7). The 13.46-point gain over CTC-only matches no pair in Table 2 (Sec. 5.1), and the "similar gains" on LRW and LRS3 come from single-camera sets (Table 1). Verdict: behind the best comparable work [[2]](#ref-2), [[11]](#ref-11), with five other earlier studies also meeting the condition (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced phrases, broadcast speech | Voiced read or broadcast speech | – | standard |
| M02 Training-only supervision | Viseme transcriptions; CTC loss as auxiliary task | Text or phoneme-level labels | – | standard |
| M03 Training and adaptation | Trained from scratch per corpus | Pre-training on larger corpora | – | standard |
| M04 Use-time action | Offline recognition of recorded clips | Offline recognition | – | standard |
| M05 Sensors | Five OuluVS2 views; one view on LRW and LRS3 | One camera view | – | standard |
| M06 Processing and decoding | Per-step view attention over per-view context vectors (hybrid CTC/attention) | Concatenated per-view streams, of 10 (4) | 96.8% phrase accuracy, three views [[3]](#ref-3) | standard |
| M07 Lexicon and LM | No language model or lexicon; beam width 5 | No language model on closed sets | – | standard |
| M08 Output | Viseme sequence, 12 classes | Viseme labels from a phoneme-to-viseme map | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Viseme transcriptions of the prompts | Prompted transcripts | – | standard |
| M12 Evaluation | Viseme error rate; test speakers and runs not stated | Phrase accuracy, stated test speakers, of 9 (7) | 95.1% five views, mean of ten runs [[2]](#ref-2) | behind |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **Human perception.** M-V of 0.8 and 0.9 (Sec. 5.5) is a preference for attention-guided over uniform downscaling at equal size, not a correlation, with no rater count; the same group's earlier test named five raters [[9]](#ref-9).
- **View dependence.** Table 5 comes from attention weights with no view removed; three views beat five in [[2]](#ref-2).
- **Inconsistencies.** Table 1 swaps the LRW and LRS3 sources given in Sec. 4; the cited Appendix (viseme classes, LRW and LRS3 attention, evaluation phrases; Secs. 5.1-5.5) is not in the arXiv version; Table 6 lacks the "Excuse me" row.
- The authors themselves attribute the 50.84% LRS3 error to missing pre-training (Sec. 5.1) and phrase confusions to vision-only input (Sec. 5.6).

## What the field needs next

- M06: five-view hybrid with concatenation against view attention, same encoder, repeated runs, phrase accuracy on the 12-speaker split.
- M12: a human study with a stated rater count and a per-frame statistic linking attention to human judgments.

## Questions for the authors

- Which speakers form the test set, and how were training and validation split?
- What phrase accuracy does the five-view model reach?
- Which phoneme-to-viseme map defines the 12 labels?
- On which data were the CTC weights 0.4 and 0.3 chosen (Sec. 3.4)?

## Appendix: literature search

**M06, multi-view-lipreading-view-fusion.** Inclusion rule: decoders (lip reading to text, or speech reconstruction from silent video) that combine two or more simultaneously recorded camera views of the mouth into one output, merged by real title, each labelled by how the views are combined. Single-view systems, pose normalisation or view-specific models used one view at a time, corpora, surveys, enhancement and non-camera uses of "multi-view" are excluded; decoders cited by the target or described by a read prior with no source text are counted with their stated design. Dated against 2020-06: prior before 2019-12, [concurrent] 2019-12 to 2020-12.

- Counts: 7,345 unique studies slot-filled for this component; 127 records (106 unique studies) with keyword matches in the main text (multi-view or OuluVS2 term plus a lip-reading or speech-reconstruction term), each decided; 10 prior decoders (7 with source text, 3 without: Lee et al. 2016 and MyLipper 2018, cited by the target, and Lucey and Potamianos 2006, described by [[2]](#ref-2)), 0 [concurrent], 2 [later].
- Design labels over the 10 prior decoders (confirmed, unique studies): concatenation of per-view features or streams 4; view-combination selection by a pose classifier 2; decision fusion with fixed weights 1; input-level stacking 1; not specified 2; learned, input-dependent attention over views 0. Cross-signal precedents: decoder-side attention over audio and video context vectors [[4]](#ref-4); stream attention over microphone-array encoders [[5]](#ref-5) (abstract).
- Read at the deciding passages: [[6]](#ref-6), [[2]](#ref-2), [[10]](#ref-10), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[12]](#ref-12), [[4]](#ref-4) (prior); [[3]](#ref-3) ([later]). Known-item recall 1.0 (4 of 4 cited multi-view decoders present in the collection).

**M12, ten-phrase-lipreading-temporal-model-and-test-split** (topic table filed under M06, appended for this review). Inclusion rule of the topic table: recognisers reporting a visual-only accuracy of their own for the ten OuluVS2 phrases, merged by real title; 7,345 unique studies slot-filled, 90 unique studies with keyword matches, 12 recognisers. Re-dated against 2020-06: 9 prior on OuluVS2 data (one study re-recording the phrases on its own corpus excluded), 0 [concurrent], 2 [later]. Labels over the 9 prior (confirmed, unique studies): phrase accuracy on a separate test set 9; held-out test speakers stated by count or challenge split 7; spread over repeated runs 2; viseme error rate 0. Read at the deciding passages: [[11]](#ref-11), [[2]](#ref-2), [[7]](#ref-7) (prior). Known-item recall 1.0 (2 of 2 OuluVS2 phrase recognisers cited by the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sahrawat, D., Kumar, Y., Aggarwal, S., Yin, Y., Shah, R. R., Zimmermann, R. “"Notic My Speech" - Blending Speech Patterns With Multimedia.” *arXiv preprint arXiv:2006.08599*, 2020. doi:[10.48550/arXiv.2006.08599](https://doi.org/10.48550/arXiv.2006.08599). arXiv:[2006.08599](https://arxiv.org/abs/2006.08599). Target. [wiki: arxiv-2006.08599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.08599/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *Proceedings of the British Machine Vision Conference (BMVC)*, 2017. doi:[10.5244/C.31.161](https://doi.org/10.5244/C.31.161). arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Prior; per-view streams concatenated and fused by a BLSTM, OuluVS2, 12 test subjects, ten runs. [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
3. <a id="ref-3"></a>Sepas-Moghaddam, A., Pereira, F., Correia, P. L., Etemad, A. “Multi-Perspective LSTM for Joint Visual Representation Learning.” *2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021. doi:[10.1109/CVPR46437.2021.01627](https://doi.org/10.1109/CVPR46437.2021.01627). arXiv:[2105.02802](https://arxiv.org/abs/2105.02802). Later; three-view OuluVS2 ten-phrase accuracy, speaker independent. [later] [wiki: arxiv-2105.02802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.02802/article.md)
4. <a id="ref-4"></a>Zhou, P., Yang, W., Chen, W., Wang, Y., Jia, J. “Modality Attention for End-to-End Audio-Visual Speech Recognition.” *ICASSP 2019 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019. doi:[10.1109/ICASSP.2019.8683733](https://doi.org/10.1109/ICASSP.2019.8683733). arXiv:[1811.05250](https://arxiv.org/abs/1811.05250). Prior; decoder-side attention over audio and video context vectors at every decoding step. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modality-attention-for-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-1811.05250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.05250/article.md)
5. <a id="ref-5"></a>Wang, X., Li, R., Mallidi, S. H., Hori, T., Watanabe, S., Hermansky, H. “Stream Attention-based Multi-array End-to-end Speech Recognition.” *ICASSP 2019 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019, 7105-7109. doi:[10.1109/ICASSP.2019.8682650](https://doi.org/10.1109/ICASSP.2019.8682650). arXiv:[1811.04903](https://arxiv.org/abs/1811.04903). Prior; per-array encoders with hierarchical stream attention in a joint CTC/attention decoder (abstract).
6. <a id="ref-6"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System.” *Computer Vision - ACCV 2016 Workshops*, 2017, 264-276. doi:[10.1007/978-3-319-54427-4_20](https://doi.org/10.1007/978-3-319-54427-4_20). arXiv:[1710.07161](https://arxiv.org/abs/1710.07161). Prior; per-view LSTM features concatenated into a tandem GMM-HMM in multiple-view experiments on OuluVS2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system) [wiki: arxiv-1710.07161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07161/article.md)
7. <a id="ref-7"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34, 2645-2652. doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior, same group; second BiLSTM fuses OuluVS2 views; 12 test speakers. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
8. <a id="ref-8"></a>Kumar, Y., Jain, R., Salik, K. M., Shah, R. R., Yin, Y., Zimmermann, R. “Lipper: Synthesizing Thy Speech using Multi-View Lipreading.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33, 2588-2595. doi:[10.1609/aaai.v33i01.33012588](https://doi.org/10.1609/aaai.v33i01.33012588). arXiv:[1907.01367](https://arxiv.org/abs/1907.01367). Prior, same group; view classifier selects the view combination. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipper-synthesizing-thy-speech-using-multi-view-lipreading) [wiki: arxiv-1907.01367](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1907.01367/article.md)
9. <a id="ref-9"></a>Uttam, S., Kumar, Y., Sahrawat, D., Aggarwal, M., Shah, R. R., Mahata, D., et al. “Hush-Hush Speak: Speech Reconstruction Using Silent Videos.” *Proc. Interspeech 2019*, 2019, 136-140. doi:[10.21437/Interspeech.2019-3269](https://doi.org/10.21437/Interspeech.2019-3269). Prior, same group; decision network selects the view combination; five raters named. [wiki: isca-uttam19-hushhush](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19-hushhush/article.md) [wiki: isca-uttam19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19_interspeech/article.md)
10. <a id="ref-10"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Combining Multiple Views for Visual Speech Recognition.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 47-52. doi:[10.21437/AVSP.2017-10](https://doi.org/10.21437/AVSP.2017-10). arXiv:[1710.07168](https://arxiv.org/abs/1710.07168). Prior; feature fusion compared with weighted decision fusion of OuluVS2 views. [wiki: arxiv-1710.07168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07168/article.md) [wiki: isca-zimmermann17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zimmermann17_avsp/article.md)
11. <a id="ref-11"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Prior; frontal OuluVS2 ten-phrase accuracy, 12 test subjects, ten runs. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
12. <a id="ref-12"></a>Kumar, Y., Aggarwal, M., Nawal, P., Satoh, S., Shah, R. R., Zimmermann, R. “Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed.” *Proceedings of the 26th ACM International Conference on Multimedia (MM '18)*, 2018, 1976-1983. doi:[10.1145/3240508.3241911](https://doi.org/10.1145/3240508.3241911). arXiv:[1807.00619](https://arxiv.org/abs/1807.00619). Prior, same group; multi-camera feed into one speech reconstructor. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed) [wiki: arxiv-1807.00619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.00619/article.md)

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
- [`components/M06/multi-view-lipreading-view-fusion.csv`](../../components/M06/multi-view-lipreading-view-fusion.csv): M06 topic "multi-view-lipreading-view-fusion", every candidate paper with its decision (7345 slot-filled, 106 pattern match, usual design in 4, 10 read in full)
- [`components/M06/ten-phrase-lipreading-temporal-model-and-test-split.csv`](../../components/M06/ten-phrase-lipreading-temporal-model-and-test-split.csv): M06 topic "ten-phrase-lipreading-temporal-model-and-test-split", every candidate paper with its decision (7345 slot-filled, 90 pattern match, usual design in 12, 4 read in full)


## More reviews in Other sensors

- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities](../silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities/) (2020). Below the 97.3% on ten silent digits of 2005 at publication (90%, ten classes); first image-pretrained features for speech EMG, but never tested against training from scratch.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis](../multi-view-temporal-alignment-for-non-parallel-articulatory-to-acoustic-speech-synthesis/) (2021). First articulator-to-speech system trained on audio aligned directly from another session or speaker: 7.65 dB distortion vs 7.81 dB oracle; shown only for reading aloud, not silent users.
- [Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface](../permanent-magnetic-articulograph-pma-vs-electromagnetic-articulograph-ema-in-articulation-to-speech/) (2019). First test of a wireless magnet tongue tracker against a commercial coil tracker for speech synthesis; the ranking is confounded by different speakers, labs and audio rates.
- [Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible](../rethinking-the-methods-and-algorithms-for-inner-speech-decoding-and-making-them-reproducible/) (2022). Below the best earlier result: 29.21% on six imagined words against 45.00% on the same recordings in 2021; the claimed state of the art does not hold, and the tuning gains rest on pooled-trial tests.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
