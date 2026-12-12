# Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs

Themos Stafylakis, Muhammad Haris Khan, Georgios Tzimiropoulos. Computer Vision and Image Understanding 176-177, 22-32, 2018. [doi:10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003) · [arXiv:1811.01194](https://arxiv.org/abs/1811.01194)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced BBC TV speech | Benchmark broadcast speech |  | ● Standard (From LRW.) |
| M02 Teacher signal | 500 word labels, cross-entropy | Word-class labels |  | ● Standard (As in earlier LRW work.) |
| M03 Train / calibrate | Staged; multimodal dropout 0.25 | Staged training |  | ● Standard (Credited to WLAS by the authors.) |
| M04 Use-time act | Pre-cut 1.16 s word clips | Pre-cut word clips |  | ● Standard (From LRW.) |
| M05 Sensing | Mouth crops; log spectra | Mouth crops |  | ● Standard (Spectral audio, as usual.) |
| M06 Decoding | 3D-conv ResNet-18, 2 BiLSTMs; audio; late or intermediate fusion | 3D conv + ResNet + RNN, tied with VGG-M | 3 of 6 | ● Standard (Prior: Oct 2017 preprint by two of the authors.) |
| M07 Runtime aids | Boundary indicator, video and audio | No boundary input | 4 of 6 | ● Standard (Prior: same preprint; frame-removal control new.) |
| M08 Output | Closed-set argmax over 500 words | Closed-set word class |  | ● Standard (LRW task.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW labels; DEMAND noise | Benchmark labels |  | ● Standard (Boundaries come with LRW.) |
| M12 Evaluation | MCR; DEMAND -10 to 20 dB | Top-1 on clean LRW test |  | ● Standard (No run spread.) |
| M13 Hardware & limits | Not addressed | Not addressed |  | – Not applicable (Offline benchmark study.) |

</details>

## Verdict

The headline lip-reading result of [[1]](#ref-1), 11.92% misclassification on LRW with word boundaries given (88.08% top-1), was level with the best at publication: a preprint by two of the same authors had reported the same architecture with the same 11.92%, and the same 15.67% without boundaries, a year earlier [[2]](#ref-2); today SyncVSR [[3]](#ref-3) is 6.92 points higher with boundaries (95.0%) and 8.87 points higher without (93.2%), with audio-token targets in training<!--calc-->. Both changed components are standard: the processing chain (M06) reuses that architecture and adds audio with intermediate or late fusion after [[4]](#ref-4); the boundary indicator (M07) comes from [[2]](#ref-2) and gains a frame-removal control. The main overreach is framing: §6.1 and §6.5 set V15 and V16 against 17.03% [[5]](#ref-5) as the state of the art, while [[2]](#ref-2), matching them to two decimals despite different stated dropout (0.4 and 0.2 there, 0.30 and 0.15 here), is cited only as keyword-spotting work (§9). The audio-visual results have no shared measure: DEMAND noise from -10 to 20 dB with boundaries (Table 8), against 98.0% on clean audio without boundaries in [[4]](#ref-4). Label-matched rows support 3D input and boundary indicators; the BiLSTM gain carries the authors' caveat that the convolutional back end was kept simple (footnote 2), and late fusion wins only with a tuned weight.

## Against the field, component by component

### M06 Processing: 3D-conv ResNet-18 BiLSTM and audio-visual fusion

**Usual approach:** Of the 6 earlier LRW word-recognition decoders (Appendix), 3 put a 3D convolution and a ResNet before a recurrent back end, all from the authors' group [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4), and 3 use VGG-M networks [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Only [[4]](#ref-4) reports audio-visual LRW results (concatenation and a BGRU, babble from -5 dB to 20 dB); none uses late fusion. The paper adds 161-bin log spectra, intermediate fusion, and late fusion with a visual weight of 0.40 (§5.2).

**State of the art:** visual only, SyncVSR ([later], 2024) as in the Verdict; from word labels alone, 92.8% single and 93.4% ensemble with boundaries [[9]](#ref-9) ([later], 2022). Audio-visual, 98.76% on clean LRW without boundaries [[10]](#ref-10) ([later], 2023); the paper gives clean audio-visual error only in Fig. 5 and as relative gains (§9), implying about 99.2% for late fusion if the base is the 1.38% audio network (Table 7), with boundaries given<!--calc-->.

On the same LRW data and labels, 3D input lowers the BiLSTM system without boundaries from 23.28% to 17.01% (V5 against V6, Table 3). Table 5 extends to 500 words a partly different ablation run on 350 in [[2]](#ref-2) (Table 2), whose N4 shares V14's 12.15%. §6.5 credits the 3D-ResNet with the cross-paper gap to [[8]](#ref-8) (28.50% against 14.94%), but its own 2D-to-3D rows (without boundaries) give 6.27 of those 13.56 points<!--calc-->. Under noise, late fusion (1.90%) beats intermediate fusion (2.20%) and audio alone (6.90%, Table 8); the authors conclude that intermediate integration needs more effort (§7.2). Multimodal training (each modality and the boundary indicator dropped with probability 0.25, §5.2), credited to [[7]](#ref-7), lowers intermediate fusion from 2.79% to 2.20%. Verdict: standard: the architecture and its numbers are prior [[2]](#ref-2), and no audio-visual value meets [[4]](#ref-4) on a matched condition.

### M07 Auxiliary input: word-boundary indicators

**Usual approach:** 4 of the 6 earlier LRW decoders use no boundary information, [[8]](#ref-8) removes out-of-boundary frames (§2), and the binary in/out indicator comes from [[2]](#ref-2) (Appendix).

**State of the art:** SyncVSR ([later], 2024) gains 1.8 points from boundaries [[3]](#ref-3), against 3.75 points here (11.92% against 15.67%, Table 6)<!--calc-->.

The matched control is new. Frame removal (V17, 14.94%) recovers 0.73 of the 3.75 points<!--calc-->. For audio the indicator also wins (1.38% against 2.04% with none), while frame removal is slightly worse than nothing (2.08%, Table 7), as the authors note (§7.1.2); fused, 2.20% against 3.17% without (AV3, Table 8). Out-of-boundary frames alone give 88.86% misclassification against 99.80% for chance (V18, §8.3): LRW scores mix lip reading with context, as the authors argue. Verdict: standard; [[2]](#ref-2) had already passed the indicator and stated that the LSTM uses boundaries without dropping frames (§3.1.3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC TV speech | Benchmark broadcast speech | – | standard |
| M02 Training-only supervision | 500 word labels, cross-entropy | Word-class labels | – | standard |
| M03 Training and adaptation | Staged; multimodal dropout 0.25 | Staged training | – | standard |
| M04 Use-time action | Pre-cut 1.16 s word clips | Pre-cut word clips | – | standard |
| M05 Sensors | Mouth crops; log spectra | Mouth crops | – | standard |
| M06 Processing and decoding | 3D-conv ResNet-18, 2 BiLSTMs; audio; late or intermediate fusion | 3D conv + ResNet + RNN, tied with VGG-M (3) | 95.0% with boundaries, audio-token targets [[3]](#ref-3); 92.8% from word labels alone [[9]](#ref-9) | standard |
| M07 Lexicon and LM | Boundary indicator, video and audio | No boundary input (4) | 95.0% with, 93.2% without boundaries, audio-token targets [[3]](#ref-3) | standard |
| M08 Output | Closed-set argmax over 500 words | Closed-set word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRW labels; DEMAND noise | Benchmark labels | – | standard |
| M12 Evaluation | MCR; DEMAND -10 to 20 dB | Top-1 on clean LRW test | – | standard |
| M13 Device and cost | Not addressed | Not addressed | – | not applicable |

## Where the claims outrun the evidence

- §7.2 names AV3 as the basis for comparison with [[4]](#ref-4), but none is made; noise database, SNR range and boundary condition differ ([[4]](#ref-4) §4.3).
- Late beats intermediate fusion by 0.30 points (Table 8)<!--calc-->, but only late fusion has a tuned weight, set on noisy validation data of unstated type and level (§5.2).

## What the field needs next

- M06: absolute audio-visual LRW results without boundaries, also under the babble protocol of [[4]](#ref-4), with tuned weights for both fusion types.
- M07: the context-only control of V18 under current recipes.

## Questions for the authors

- V15 and V16 equal N6 and N5 of [[2]](#ref-2) to two decimals although the stated dropout differs; are they the same trained models?
- Which absolute clean error rates underlie the 27% and 39% audio-visual gains (§9)?

## Appendix: literature search

Target first public 2018-11 (arXiv v1, 3 Nov 2018; journal record 1 Nov 2018); prior means first public before 2018-05, [concurrent] 2018-05 to 2019-05, [later] after; month from the arXiv id or earliest version, else year; versions merged by real title. One population for both topics: English LRW (500-word) word-recognition decoders, visual-only or audio-visual, plus every decoder the target cites.

- M06, lrw-audiovisual-word-recognition (topic table, appended). Inclusion rule: the table's LRW audio-visual studies together with the visual-only LRW decoders of the M07 topic, re-dated to this target and classified by visual front end, audio front end and fusion. Counts: slot-filled 7,345 and keyword matches 44 unique studies in the table. Prior population 6 (5 with their own source text; [[8]](#ref-8) from the design and value the target reports, Sec. 2 and Table 2): 3D convolution plus ResNet with a recurrent back end 3, VGG-M 3; audio-visual 1, late fusion 0. Known-item recall 1.0 (2 of 2, target excluded). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10).
- M07, lrw-word-boundary-input (new topic). Inclusion rule: English LRW word-recognition decoders, visual-only or audio-visual, merged by real title, plus every decoder the target cites, classified by how target-word boundaries enter the recognizer at test (binary indicator, out-of-boundary frame removal, none); other-language LRW variants, keyword spotting, synthesis, enhancement, separation, forgery detection and surveys excluded. Counts: slot-filled 119, keyword matches 155 unique studies (main text); 162 entries after merging versions and adding 9 cited works, all decided: 67 excluded, 6 prior, 7 [concurrent], 79 [later], 2 dated 2019 without month, 1 target. Prior: no boundary input 4 of 6, frame removal 1, binary indicator 1. All years, main text: 13 of the 155 keyword-matched studies mention a boundary indicator and 4 frame removal (mention counts, before exclusions). Known-item recall 1.0 (5 of 5). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3).
- Same-group priors: [[5]](#ref-5) and [[2]](#ref-2) (written by the first and third authors), [[4]](#ref-4) (co-authored by them).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Target. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior preprint (30 Oct 2017) by two of the target authors; same architecture and LRW values. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art for visual-only LRW. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
4. <a id="ref-4"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; the only earlier audio-visual LRW system. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
5. <a id="ref-5"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior, same authors. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
6. <a id="ref-6"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV)*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; LRW benchmark. [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)
7. <a id="ref-7"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
8. <a id="ref-8"></a>Chung, J. S., Zisserman, A. “Learning to lip read words by watching videos.” *Computer Vision and Image Understanding*, 2018, 173, 76-85. doi:[10.1016/j.cviu.2018.02.001](https://doi.org/10.1016/j.cviu.2018.02.001). Prior; cited by the target.
9. <a id="ref-9"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-reading.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Best LRW result trained on word labels alone. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
10. <a id="ref-10"></a>Ryumin, D., Ivanko, D., Ryumina, E. “Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices.” *Sensors*, 2023, 23(4), 2284. doi:[10.3390/s23042284](https://doi.org/10.3390/s23042284). Best clean audio-visual LRW accuracy. [later] [wiki: pmc-9967234-mobavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9967234-mobavsr/article.md) [wiki: doi-10.3390-s23042284](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23042284/article.md)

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
- [`components/M06/lrw-audiovisual-word-recognition.csv`](../../components/M06/lrw-audiovisual-word-recognition.csv): M06 topic "lrw-audiovisual-word-recognition", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 29, 3 read in full)
- [`components/M07/lrw-word-boundary-input.csv`](../../components/M07/lrw-word-boundary-input.csv): M07 topic "lrw-word-boundary-input", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Building Large-vocabulary Speaker-independent Lipreading Systems](../building-large-vocabulary-speaker-independent-lipreading-systems/) (2018). Level with the best TCD-TIMIT lip reader of 2018 (53.83% word accuracy, unseen speakers); the 68% from longer language models likely reflects sentences shared across speakers.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language](../deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language/) (2018). No shared measure: the paper reports no lip-reading result on its new Urdu corpus, only 62% audio word accuracy with no stated split; the visual network was never trained.
- [Deep Lip Reading: a comparison of models and an online application](../deep-lip-reading-a-comparison-of-models-and-an-online-application/) (2018). Standard: first CTC and Transformer lip readers side by side on LRS2, but objective and architecture are confounded and runs single; online decoding lacks partial-hypothesis accuracy and ms delay.
- [Deep Word Embeddings for Visual Speech Recognition](../deep-word-embeddings-for-visual-speech-recognition/) (2018). Best LRW lip reading of late 2017 without word boundaries (84.33%, 1.36 points over the prior best); its 88.08% needs boundaries given at test. First to enrol unseen words from examples.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
