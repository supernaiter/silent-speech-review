# Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs

Themos Stafylakis, Muhammad Haris Khan, Georgios Tzimiropoulos. Computer Vision and Image Understanding 176-177, 22-32, 2018. [doi:10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003) · [arXiv:1811.01194](https://arxiv.org/abs/1811.01194)

## Verdict

The headline lip-reading result of [[1]](#ref-1), 11.92% misclassification on LRW with word boundaries given (88.08% top-1), was level with the best at publication, because the same authors had reported the same network with the same 11.92% (15.67% without boundaries) thirteen months earlier [[2]](#ref-2); today SyncVSR [[3]](#ref-3) is 6.92 points higher with boundaries (95.0%) and 8.87 points higher without (93.2%), trained with audio-token targets<!--calc-->. Both changed components are standard: the processing chain (M06) reuses that visual network and adds log-spectral audio with intermediate or late fusion, after the audio-visual LRW system of a team including two of the authors [[4]](#ref-4); the boundary indicator (M07) comes from [[2]](#ref-2) and is extended here to audio with a frame-removal control. The main overreach is framing: §6.1 and §6.5 set V15 and V16 against 17.03% [[5]](#ref-5) as the state of the art, citing [[2]](#ref-2), which reported both numbers, only as keyword-spotting work (§9). The audio-visual results have no shared measure: Table 8 averages DEMAND noise from -10 to 20 dB with boundaries given, against 98.0% on clean audio without boundaries in [[4]](#ref-4). What holds is the within-paper evidence: 3D input, BiLSTMs, boundary indicators and late fusion each win against matched rows on the same data and labels.

## Against the field, component by component

### M06 Processing: 3D-conv ResNet-18 BiLSTM and audio-visual fusion

**Usual approach:** Of the 6 earlier LRW word-recognition decoders (Appendix), 3 put a 3D convolution and a ResNet before a recurrent back end [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4) and 3 use VGG-M networks [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Only [[4]](#ref-4) is audio-visual (concatenation and a BGRU, babble noise from -5 dB to 20 dB); none uses late fusion. The paper keeps the visual network of [[2]](#ref-2) and adds 161-bin log spectra, intermediate fusion, and late fusion with a visual weight of 0.40 (§5.2).

**State of the art:** visual only, SyncVSR ([later], 2024): 95.0% top-1 with and 93.2% without boundaries, mean of three runs, audio-token targets in training [[3]](#ref-3). Audio-visual, 98.76% on clean LRW, no boundary input described [[9]](#ref-9) ([later], 2023); the paper reports no clean audio-visual accuracy.

On the same LRW data and labels, 3D input lowers the BiLSTM system from 23.28% to 17.01% (V5 against V6, Table 3), and batch normalization plus dropout bring two BiLSTM layers to 11.92% against 13.65% and 14.52% without one of them (Table 5), repeating on 500 words an ablation run on 350 in [[2]](#ref-2). The gap to the frame-removal network of [[8]](#ref-8), 28.50% against 14.94%, is attributed to the 3D-ResNet "as the other ingredients of the two networks as very similar" (§6.5); that crosses papers and recipes, and the paper's own matched 2D-to-3D rows give 6.27 of the 13.56 points<!--calc-->. Under noise, late fusion (1.90%) beats intermediate fusion (2.20%) and audio alone (6.90%, Table 8); the authors concede intermediate integration needs work (§9). Modality dropout (probability 0.25 per stream, §5.2) lowers intermediate fusion from 2.79% to 2.20%; the authors credit it to [[7]](#ref-7). Verdict: standard. The visual network and its numbers are prior [[2]](#ref-2), and no audio-visual value is compared with [[4]](#ref-4) on a matched condition.

### M07 Auxiliary input: word-boundary indicators

**Usual approach:** 4 of the 6 earlier LRW decoders use no boundary information, [[8]](#ref-8) removes out-of-boundary frames (§2), and the binary in/out indicator comes from [[2]](#ref-2) (Appendix).

**State of the art:** SyncVSR ([later], 2024) gains 1.8 points from boundaries, 95.0% against 93.2% [[3]](#ref-3), against 3.75 points here (11.92% against 15.67%, Table 6)<!--calc-->; 13 of 155 LRW studies of all years name a boundary indicator (Appendix).

The new evidence is the matched control. Frame removal (V17, 14.94%) recovers 0.73 of the 3.75 points (Table 6)<!--calc-->, and the ordering repeats for audio (none 2.04%, frame removal 2.08%, indicator 1.38%, Table 7) and audio-visual fusion (3.17% without, 2.20% with, Table 8). Trained only on out-of-boundary frames, a network reaches 88.86% misclassification against 99.80% for chance (V18, §8.3): neighbouring words carry identity, so LRW scores mix lip reading with context, as the authors argue. Verdict: standard; [[2]](#ref-2) had already passed the indicator and stated that the LSTM uses boundaries without dropping frames (§3.1.3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC TV speech, no new recording | Benchmark broadcast speech | – | standard |
| M02 Training-only supervision | 500 word labels, cross-entropy | Word-class labels | – | standard |
| M03 Training and adaptation | Staged training; modality dropout 0.25 per stream | Staged training | – | standard |
| M04 Use-time action | Pre-cut 1.16 s word clips | Pre-cut word clips | – | standard |
| M05 Sensors | Grayscale mouth crops; 161-bin log spectra | Mouth crops | – | standard |
| M06 Processing and decoding | 3D-conv ResNet-18 + 2 BiLSTMs; audio pBiLSTM; late or intermediate fusion | 3D conv + ResNet + recurrent back end (3) | 95.0% top-1 with boundaries, visual only [[3]](#ref-3); 98.76% audio-visual, clean [[9]](#ref-9) | standard |
| M07 Lexicon and LM | Binary in/out boundary indicator, video and audio | No boundary input (4) | 95.0% with, 93.2% without boundaries [[3]](#ref-3) | standard |
| M08 Output | Closed-set argmax over 500 words | Closed-set word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRW labels and boundaries; DEMAND noise | Benchmark labels | – | standard |
| M12 Evaluation | MCR on LRW test; DEMAND -10 to 20 dB, two unseen noise types | Top-1 on clean LRW test | – | standard |
| M13 Device and cost | Not addressed | Not addressed | – | not applicable |

## Where the claims outrun the evidence

- §6.5 calls V16 "clearly superior" to 17.03%, yet [[2]](#ref-2) had reported 15.67% and 11.92% for the same configurations (Table 3): a repeated result presented as new, not an invented one.
- §7.2 names A/V3 as the basis for comparison with [[4]](#ref-4), but no comparison is made; noise database, SNR range and boundary condition differ (Table 8; [[4]](#ref-4) §4.3).
- Late beats intermediate fusion by 0.30 points (Table 8)<!--calc-->, but only late fusion has a tuned stream weight, set on noisy validation data of unstated noise types and levels (§5.2).

## What the field needs next

- M06: absolute clean and noisy audio-visual LRW results without boundaries, also under the babble protocol of [[4]](#ref-4), with tuned stream weights for both fusion types.
- M07: LRW results with and without boundaries, plus the context-only control of V18.

## Questions for the authors

- Why are V15 and V16 not compared with the identical values in [[2]](#ref-2)?
- Which absolute error rates underlie the 27% and 39% clean-speech audio-visual gains (§9)?
- Which noise types and SNRs form the validation set for the late-fusion weight?

## Appendix: literature search

Target first public 2018-11 (arXiv v1, 3 Nov 2018; journal record 1 Nov 2018); prior means first public before 2018-05, [concurrent] 2018-05 to 2019-05, [later] after; month from the arXiv id or earliest version, else year; versions merged by real title. One population for both topics: English LRW (500-word) word-recognition decoders, visual-only or audio-visual, plus every decoder the target cites.

- M06, lrw-audiovisual-word-recognition (topic table, appended). Inclusion rule: the table's LRW audio-visual studies together with the visual-only LRW decoders of the M07 topic, re-dated to this target and classified by visual front end, audio front end and fusion. Counts: slot-filled 7,345 and keyword matches 44 unique studies in the table. Prior population 6 (5 with source text; [[8]](#ref-8) has none; its design is the one the target reports in Sec. 2 and Table 2): 3D convolution plus ResNet with a recurrent back end 3, VGG-M 3; audio-visual 1, late fusion 0. Known-item recall 1.0 (3 of 3). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[9]](#ref-9).
- M07, lrw-word-boundary-input (new topic). Inclusion rule: English LRW word-recognition decoders, visual-only or audio-visual, merged by real title, plus every decoder the target cites, classified by how target-word boundaries enter the recognizer at test (binary indicator, out-of-boundary frame removal, none); other-language LRW variants, keyword spotting, synthesis, enhancement, separation, forgery detection and surveys excluded. Counts: slot-filled 119, keyword matches 155 unique studies (main text); 162 entries after merging versions and adding 9 cited works, all decided: 65 excluded, 6 prior, 9 [concurrent], 79 [later], 2 dated 2019 without month, 1 target. Prior: no boundary input 4 of 6, frame removal 1, binary indicator 1. All years, main text keyword matches: indicator 13, frame removal 4. Known-item recall 1.0 (5 of 5). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3).
- Same-group priors: [[5]](#ref-5) and [[2]](#ref-2) (both authors), [[4]](#ref-4) (with the first and third authors).

## References

Numbered by first citation. BibTeX in the same order and keys: [pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms.bib](pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms.bib).

1. <a id="ref-1"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Target. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior, same authors; LRW word identification with word-boundary indicators. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art for visual-only LRW. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
4. <a id="ref-4"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; the only earlier audio-visual LRW system. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
5. <a id="ref-5"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior, same authors. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
6. <a id="ref-6"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV)*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; LRW benchmark. [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)
7. <a id="ref-7"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
8. <a id="ref-8"></a>Chung, J. S., Zisserman, A. “Learning to lip read words by watching videos.” *Computer Vision and Image Understanding*, 2018, 173, 76-85. doi:[10.1016/j.cviu.2018.02.001](https://doi.org/10.1016/j.cviu.2018.02.001). Prior; cited by the target.
9. <a id="ref-9"></a>Ryumin, D., Ivanko, D., Ryumina, E. “Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices.” *Sensors*, 2023, 23(4), 2284. doi:[10.3390/s23042284](https://doi.org/10.3390/s23042284). Best clean audio-visual LRW accuracy. [later] [wiki: pmc-9967234-mobavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9967234-mobavsr/article.md) [wiki: doi-10.3390-s23042284](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23042284/article.md)
