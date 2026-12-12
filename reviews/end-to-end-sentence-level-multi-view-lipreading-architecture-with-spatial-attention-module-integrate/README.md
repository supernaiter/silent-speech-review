# End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC

Sanghun Jeon, Mun Sang Kim. Sensors 22(9):3597, 2022. [doi:10.3390/s22093597](https://doi.org/10.3390/s22093597)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | OuluVS2 speakers, ten everyday phrases | Corpus video of read phrases |  | ● Standard (Standard ten-phrase corpus.) |
| M02 Teacher signal | Character transcripts of the phrases | Phrase class labels |  | ● Standard (Character targets for CTC, as in LipNet.) |
| M03 Train / calibrate | From scratch; mirroring and frame-repeat augmentation; Adam | Supervised training on the corpus |  | ● Standard (Augmentation contradicted (Sec. 5).) |
| M04 Use-time act | Overt spoken phrases | Overt speech |  | ● Standard (Corpus speech.) |
| M05 Sensing | RGB mouth crop 100x50, one view per model at 0, 30, 45, 60 degrees | Single-view mouth crops, five angles |  | ● Standard (90 degree view dropped (Sec. 3.1).) |
| M06 Decoding | Dense and multi-scale 3D CNN with spatial attention; Bi-GRU; local self-attention; CTC | Phrase classification: 12 of 13 earlier ten-phrase studies | 12 of 13 | ● Standard (Each block has a lip-reading precedent.) |
| M07 Runtime aids | CTC beam search; lexicon or phrase constraint not stated | Closed ten-phrase set |  | ✕ Not reported (Phrase constraint unstated.) |
| M08 Output | Character string | Phrase label |  | ● Standard (Mapping of strings to phrases unstated.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | Corpus phrase labels; 12 test speakers | Standard 12-speaker test split |  | ● Standard (Training list repeats test speakers.) |
| M12 Evaluation | Character scores against phrase accuracies; epoch t-tests | Phrase accuracy: 12 of 13 earlier ten-phrase studies | 12 of 13 | ▼ Behind (Lead not on a shared measure.) |
| M13 Hardware & limits | Parameter counts and epoch times | Offline benchmark |  | ● Standard (5.3 M parameters; no latency.) |

</details>

## Verdict

At publication the headline, a 97.55% four-view mean and 98.31% frontal on the ten OuluVS2 phrases (Table 2) [[1]](#ref-1), was on the paper's own evidence a character-level score (Sec. 5 calls the Tables 2-3 comparison one of "SOTA CER", and Fig. 11 names the measure character accuracy rate), so it shared no measure with the phrase accuracies it claims to beat by 4.95 points on the mean (92.60% mean and 95.00% frontal for Han et al. 2017 in its Table 3) or with the best frontal result over repeated runs, 93.6% (ten runs) [[2]](#ref-2); no later study reports per-view phrase accuracy on the same 12 test speakers (Appendix). Both decoder changes are standard: the encoder adds a spatial-attention branch to the authors' [concurrent] GRID encoder [[3]](#ref-3) after a spatial attention mask had been used in a lip-reading front end in 2018 [[4]](#ref-4), and the transcription layer repeats LCANet's cascaded attention before CTC [[5]](#ref-5) with a local window. The real departure on OuluVS2 is character output: 12 of 13 earlier ten-phrase studies classify phrases, and the one that decoded with CTC came two years earlier [[6]](#ref-6) (Appendix). Evaluation is behind and undoes the state-of-the-art conclusion, which rests on character-level against phrase-level values and on t-tests over the last 10 epochs of a training, with no repeated runs reported (Fig. 10).

## Against the field, component by component

### M06 Decoding: spatial-attention encoder and local self-attention before CTC

**Usual approach:** 12 of 13 earlier ten-phrase OuluVS2 recognizers classify the phrase with a temporal back end, typically an encoder and BLSTM [[7]](#ref-7), [[2]](#ref-2), and none of the 13 has spatial attention in the visual encoder (Appendix). The paper instead decodes characters with CTC (Table 1).

**State of the art:** the best earlier one-run values are 95.00, 93.10 and 90.60% at 0, 30 and 60 degrees (Han et al. 2017, listed in the target's Table 3) and 92.21% at 45 degrees [[8]](#ref-8); the only result with a spread is 93.6% frontal, s.d. 1.0 over ten runs (2019) [[2]](#ref-2). No later per-view phrase result on 12 held-out speakers exists (Appendix).

The 3D CNN stack and Bi-GRU come from the authors' GRID paper [[3]](#ref-3) (Sec. 2); the spatial branch is CBAM's (Sec. 2.1), with a 2018 lip-reading precedent [[4]](#ref-4), so the "first time" claim (Sec. 5) covers only this stack. LCANet placed cascaded attention between a Bi-GRU and CTC to relax CTC's conditional independence on GRID [[5]](#ref-5); the paper uses the same argument (Sec. 2.3) but cites LCANet only among frontal-view studies (Sec. 1). CTC decoding of OuluVS2 phrases, scored by viseme error rate, preceded it [[6]](#ref-6), cited (Sec. 1) but not compared. The ablation, one block at a time: 92.08% without attention, 93.03% with global and 97.55% with local attention (Table 2); local beats global by 4.52 points<!--calc--> at equal parameter count (Table 4), unexplained. The verdict is standard: no block is new to lip reading, and the gain has no matched comparison.

### M12 Evaluation: metric and run spread

**Usual approach:** 12 of 13 earlier ten-phrase studies report phrase accuracy on held-out speakers; 4 of 13, all from one group, give repeated runs with a spread (Appendix) [[7]](#ref-7).

**State of the art:** 93.6% frontal, s.d. 1.0 over ten runs (2019) [[2]](#ref-2); single-view s.d. of 0.6 to 1.6 points (2017) [[7]](#ref-7).

Table 2 is headed "Top 10 Accuracy", but Sec. 3.4 defines only CER, Sec. 5 states the comparison with Tables 2 and 3 "in terms of SOTA CER", the 12.24-point gain over Model D (Sec. 4.4) is the Table 2 mean difference, and Fig. 11 calls that measure character accuracy rate. A character score credits partly correct strings, so the 4.95-point lead over phrase accuracies (Abstract, Table 3) is not established. The t-tests of Fig. 10 use the last 10 epochs of a training, which are not independent runs, and no repeated runs are reported. The verdict is behind against the best comparable work [[2]](#ref-2), which reports phrase accuracy over ten runs on the same 12 test speakers; 12 earlier studies meet the phrase-accuracy condition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | OuluVS2 speakers, ten everyday phrases | Corpus video of read phrases | – | standard |
| M02 Training-only supervision | Character transcripts of the phrases | Phrase class labels | – | standard |
| M03 Training and adaptation | From scratch; mirroring and frame-repeat augmentation; Adam | Supervised training on the corpus | – | standard |
| M04 Use-time action | Overt spoken phrases | Overt speech | – | standard |
| M05 Sensors | RGB mouth crop 100x50, one view per model at 0, 30, 45, 60 degrees | Single-view mouth crops, five angles | – | standard |
| M06 Processing and decoding | Dense and multi-scale 3D CNN with spatial attention; Bi-GRU; local self-attention; CTC | Phrase classification: 12 of 13 earlier ten-phrase studies (12) | [[8]](#ref-8) 92.21% at 45 degrees; [[2]](#ref-2) 93.6% frontal, ten runs | standard |
| M07 Lexicon and LM | CTC beam search; lexicon or phrase constraint not stated | Closed ten-phrase set | – | not reported |
| M08 Output | Character string | Phrase label | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Corpus phrase labels; 12 test speakers | Standard 12-speaker test split | – | standard |
| M12 Evaluation | Character scores against phrase accuracies; epoch t-tests | Phrase accuracy: 12 of 13 earlier ten-phrase studies (12) | [[2]](#ref-2) 93.6% frontal, s.d. 1.0 over ten runs | behind |
| M13 Device and cost | Parameter counts and epoch times | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- **Augmentation.** Sec. 5 claims the result "without requiring external data or even data augmentation"; the Table 2 footnote marks every model as trained with augmentation.
- **Split.** Sec. 3.1 lists the test speakers again as training speakers and names no validation speakers, although validation losses are plotted (Figs. 5 to 7).
- **Views.** The 90 degree view was dropped because lips could not be extracted (Sec. 3.1); the authors concede automatic cropping may fail off-frontal (Sec. 5). The profile view (91.2% in [[7]](#ref-7)) is untested.
- **Attention window.** It is 12 in Sec. 2.3 and 15 in Table 1.

## What the field needs next

- M12: report phrase accuracy beside CER, as mean and s.d. over several seeds on the 12-speaker split.
- M06: compare local, global and LCANet-style attention at matched windows and seeds.
- M05: add the 90 degree view and automatically detected mouth crops.

## Questions for the authors

- Are the Table 2 values character or phrase accuracy, and how is a decoded string assigned to a phrase in Figs. 12 to 14?
- Which speakers trained the models and which gave the validation curves; how was the checkpoint chosen?
- How many runs stand behind each Table 2 value?

## Appendix: literature search

**M06, topic ten-phrase-lipreading-temporal-model-and-test-split (also used for M12).** Inclusion rule: recognizers with a visual-only result of their own on the ten OuluVS2 phrases (or the iBUG corpus that reuses them), any metric, merged by real title, plus every OuluVS2 phrase decoder the target cites; labelled from method and results passages by decision unit (phrase class or CTC character or viseme sequence), spatial attention in the visual encoder, metric, and repeated runs. Boundary: digits, sentence-only tasks, audio-visual results, frontalization without a phrase result, related-work mentions and surveys are excluded; the authors' GRID encoder paper is lineage, not counted. Dated against first public 2022-05: prior 23 (13 with source text, 10 cited by the target without source text, labelled only by the phrase accuracy its Table 3 lists), [concurrent] 0, [later] 1 (a frame-level 80/20 split, not the 12 test speakers). Prior with source text: phrase-class decision 12 of 13, CTC sequence 1 of 13 [[6]](#ref-6), spatial attention in the encoder 0 of 13, phrase accuracy on held-out speakers 12 of 13, repeated runs with a spread 4 of 13. Topic-table tallies over all years: slot filled 7345 unique studies, keyword matches 90 unique studies (pattern match), 12 confirmed phrase-accuracy recognizers. Known-item recall of this run 1.0 (7 of 7 OuluVS2 phrase decoders cited by the target with source text). Read in full or at the deciding passage: [[8]](#ref-8), [[7]](#ref-7), [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jeon, S., Kim, M. S. “End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC.” *Sensors*, 2022, 22(9), 3597. doi:[10.3390/s22093597](https://doi.org/10.3390/s22093597). Target. [wiki: doi-10.3390-s22093597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22093597/article.md) [wiki: pmc-9099765-mvlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9099765-mvlip/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Prior (arXiv 2019-04; journal 2020); OuluVS2 frontal phrase accuracy 93.6% (s.d. 1.0) over ten runs, 12 test subjects. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Same group; GRID encoder the target builds on. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md)
4. <a id="ref-4"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Prior; pixel-level attention mask in a lip-reading front end. [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
5. <a id="ref-5"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *2018 13th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2018)*, 2018, 548-555. doi:[10.1109/FG.2018.00088](https://doi.org/10.1109/FG.2018.00088). arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). Prior; Bi-GRU with cascaded attention-CTC on GRID. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
6. <a id="ref-6"></a>Sahrawat, D., Kumar, Y., Aggarwal, S., Yin, Y., Shah, R. R., Zimmermann, R. “"Notic My Speech" -- Blending Speech Patterns With Multimedia.” *arXiv preprint*, 2020. arXiv:[2006.08599](https://arxiv.org/abs/2006.08599). Prior; CTC and hybrid CTC/attention viseme decoding on OuluVS2. [wiki: arxiv-2006.08599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.08599/article.md)
7. <a id="ref-7"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *Proceedings of the British Machine Vision Conference (BMVC)*, 2017. doi:[10.5244/C.31.161](https://doi.org/10.5244/C.31.161). arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Prior; OuluVS2 single-view phrase accuracy, mean and s.d. of ten runs. [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
8. <a id="ref-8"></a>Isobe, S., Tamura, S., Hayamizu, S., Gotoh, Y., Nose, M. “Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition.” *Future Internet*, 2021, 13(7), 182. doi:[10.3390/fi13070182](https://doi.org/10.3390/fi13070182). Prior; best earlier one-run phrase accuracies at 45 degrees on OuluVS2. [wiki: mdpi-fi13070182](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-fi13070182/article.md)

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
- [`components/M06/ten-phrase-lipreading-temporal-model-and-test-split.csv`](../../components/M06/ten-phrase-lipreading-temporal-model-and-test-split.csv): M06 topic "ten-phrase-lipreading-temporal-model-and-test-split", every candidate paper with its decision (7345 slot-filled, 90 pattern match, usual design in 12, 4 read in full)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Lip-Reading Open Cloud-Based Speech Architecture](../end-to-end-lip-reading-open-cloud-based-speech-architecture/) (2022). No shared benchmark: 90-95% word accuracy on its own 20-command kiosk test vs 75-94% for the cloud recogniser alone; its audio baseline is not limited to the 20 words, so the lip gain is not isolated.
- [End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module](../end-to-end-multi-talker-audio-visual-asr-using-an-active-speaker-attention-module/) (2022). Level with the group's 2021 design on new encoders (14.1% vs 14.5% WER); the encoder swap, not the attention module, carries most of the gain. Face attribution is never scored.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
