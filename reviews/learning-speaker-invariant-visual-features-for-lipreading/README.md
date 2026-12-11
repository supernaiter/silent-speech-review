# Learning Speaker-Invariant Visual Features for Lipreading

Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., Hong, R. · arXiv preprint · 2025 · [arXiv:2506.07572](https://arxiv.org/abs/2506.07572)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | CMLR and GRID sentences | Corpus speech |  | ● Standard (Existing corpora.) |
| M02 Teacher signal | Transcripts; audio-aligned frame labels; speaker IDs | Sentence transcripts |  | ● Standard (Audio in training only.) |
| M03 Train / calibrate | Frame-level visual-text contrast + speaker reversal | No visual-text contrastive term, of 24 | 24 of 24 | ▲ Ahead (First in sentence lipreading; speaker branch not new.) |
| M04 Use-time act | Offline sentence clips | Offline clips |  | ● Standard (Unchanged.) |
| M05 Sensing | 160x80 mouth crops, DLib | Mouth RoI |  | ● Standard (Unchanged.) |
| M06 Decoding | 3D-CNN, BiGRU, Transformer, seq2seq | Published backbones |  | ● Standard (LipFormer and LCSNet lineage.) |
| M07 Runtime aids | No language model | No LM on CMLR and GRID |  | ● Standard (Ma et al. add an LM [@ma2022visual].) |
| M08 Output | Words; characters via pinyin | Characters or words |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | One CER per system, weights from test curves | One CER per system, of 9 CMLR decoders | 8 of 9 | ● Standard (Omits the 9.1% prior; GRID values are WER.) |
| M13 Hardware & limits | Offline; no cost reported | Offline |  | – Not applicable (Offline study.) |

</details>

## Verdict

At first posting the unseen-speaker CMLR result [[1]](#ref-1) was a new best on a matched split, and no [later] result there is lower: 32.16% CER on two held-out speakers against 43.18 for the group's LipFormer [[2]](#ref-2). On the LipNet GRID unseen split, 6.23 (WER per the text) was below the best: Jeon et al. reported 5.059% WER on the same four held-out speakers in 2021 [[3]](#ref-3), a result the comparison omits, as it omits the 9.1% on seen CMLR speakers obtained with a language model and auxiliary audio targets [[4]](#ref-4) against the paper's 20.55. The training objective (M03) is ahead as the first frame-level contrastive term between visual features and text embeddings in a sentence lipreader: it carries the gain, from 47.86 to 33.13 on unseen CMLR in one ablation run per variant (Table 2), and none of 24 earlier visual speech decoders that mention contrastive or text-alignment objectives trains such a term for transcription (Appendix). Speaker removal by gradient reversal is not new [[5]](#ref-5), [[6]](#ref-6), and on top of the contrastive term it moves unseen CER by under one point (Tables 2, 3)<!--calc-->. The frame labels come from forced alignment of the training audio (Sec. 4.1.3), so the advantage "with visual unimodal input" (Sec. 4.2) holds at test time only.

## Against the field, component by component

### M03 Training objective: frame-level visual-text contrast and a reversed-gradient speaker branch

**Usual approach:** None of 24 earlier visual speech decoders that mention contrastive or text-alignment objectives trains a contrastive term between visual features and text embeddings for transcription (Appendix); LipFormer uses the sequence loss alone [[2]](#ref-2). The closest prior design is keyword spotting, which scores visual features against phoneme embeddings on positive and negative pairs [[7]](#ref-7).

**State of the art:** On unseen CMLR, 32.16 is still the lowest; the [later] cascade-free model (2026), with its own semantic-guided contrastive loss, reaches 38.23 on two held-out speakers (s2, s6) and compares it directly with LipFormer's 43.18 [[8]](#ref-8). On unseen GRID, the prior Jeon et al. (2021) reach 5.059% WER without target-speaker data [[3]](#ref-3), and LSHUC (2023) 3.59% with about 5 minutes of labelled target data [[9]](#ref-9).

Added to the same backbone, the visual-text term takes unseen CMLR CER from 47.86 to 33.13 and seen from 28.52 to 21.49 (Table 2), a 31% relative cut on unseen speakers<!--calc-->. The lead over LipFormer repeats on unseen GRID (3.41 points, Table 1), though GRID is not a new best; the attribution rests on one CMLR ablation, one run per variant. It reappears in [concurrent] UniCUE [[10]](#ref-10) and four [later] decoders (Appendix); the same first author's [concurrent] CFLip [[11]](#ref-11) pursues the same invariance (26.20 seen CMLR, 1.01 GRID, as listed by [[12]](#ref-12)). Verdict: ahead, by the matched-split CMLR result and as a first demonstration in sentence decoding. Qualifications: the term needs audio forced-alignment boundaries, which LipFormer does not use, no ablation trains a frame-level word classifier on those labels without contrast, and dropping either part alone costs only 0.79 or 1.41 points (Table 3)<!--calc-->.

The speaker branch is standard: 4 of 11 earlier non-acoustic decoders in the speaker-adversary population remove identity from lip or face video (Appendix), among them domain-adversarial adaptation with untranscribed target video [[5]](#ref-5) and mutual-information regularization at 10.21% unseen GRID WER [[6]](#ref-6); DVSR-Net [[13]](#ref-13) disentangles speaker-independent lipreading features. Alone it takes the base from 47.86 to 39.02 (Table 2); on top of the contrastive term it gives 32.16 against 33.13, and 33.07 without reversal (Table 3).

### M12 Evaluation: comparison set, metric labels, weight selection

**Usual approach:** 8 of 9 earlier CMLR decoders report one CER per system with no run spread, and 4 of the 5 published after Ma et al. omit its result (Appendix); the paper does both.

**State of the art:** On the official CMLR test, Ma et al. (2022) report 9.1% CER over ten runs (SD 0.05) with auxiliary audio-feature targets and a language model on CMLR and news2016zh text [[4]](#ref-4); the paper's 20.55 is 11.45 points higher<!--calc-->.

This undoes one named conclusion: "achieves state-of-the-art performance" (Sec. 5) fails for seen CMLR speakers, where the comparison stops at LipFormer's 27.79 (Table 1). Table 1 is headed CER while the text names WER (Sec. 4.1.1); its GRID column repeats LipFormer's WER values, 9.64 and 1.45 [[2]](#ref-2). The paper describes no validation split; its only selection curves are on the seen and unseen test speakers (Sec. 4.5, Figs. 6-7). Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CMLR and GRID sentences | Corpus speech | – | standard |
| M02 Training-only supervision | Transcripts; audio-aligned frame labels; speaker IDs | Sentence transcripts | – | standard |
| M03 Training and adaptation | Frame-level visual-text contrast + speaker reversal | No visual-text contrastive term, of 24 (24) | Lowest unseen CMLR CER; [later] 38.23 [[8]](#ref-8) | ahead |
| M04 Use-time action | Offline sentence clips | Offline clips | – | standard |
| M05 Sensors | 160x80 mouth crops, DLib | Mouth RoI | – | standard |
| M06 Processing and decoding | 3D-CNN, BiGRU, Transformer, seq2seq | Published backbones | – | standard |
| M07 Lexicon and LM | No language model | No LM on CMLR and GRID | – | standard |
| M08 Output | Words; characters via pinyin | Characters or words | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | One CER per system, weights from test curves | One CER per system, of 9 CMLR decoders (8) | 9.1% CER seen CMLR [[4]](#ref-4) | standard |
| M13 Device and cost | Offline; no cost reported | Offline | – | not applicable |

## Where the claims outrun the evidence

- "explicitly disentangle" (Abstract): no probe of speaker information in the features is reported (Secs. 3.3, 4.3, 4.4), and the reversal's share is 0.91 points with no repeated runs (Table 3)<!--calc-->.
- The GRID unseen comparison lists LipNet at 17.5 (Table 1), not its published 11.4% [[14]](#ref-14), and omits the 5.059% of [[3]](#ref-3) and the 7.8 tabulated by [[9]](#ref-9), which the target cites.

## What the field needs next

- M03: a frame-level word classifier on the same labels, and the contrastive term with audio-free boundaries, on LipFormer's unseen CMLR split.
- M03: a speaker-identification probe with and without reversal, over several seeds, against [[6]](#ref-6) on unseen GRID.
- M12: a validation speaker for the loss weights.

## Questions for the authors

- Are the GRID values in Table 1 word or character error rates?
- Which data selected alpha and beta, and how many runs stand behind each entry?
- How does SIFLip relate to CFLip [[11]](#ref-11), and what are CFLip's unseen-speaker values?

## Appendix: literature search

- M03, topic lipreading-visual-text-contrastive-objective. Inclusion rule: visual speech decoders (lip or face video in, text out: lip reading, audio-visual recognition, cued speech) whose main text matches the keyword set for contrastive or alignment objectives with text, word or linguistic embeddings, each labelled by whether its training objective contrasts visual features with text or word embeddings; audio-visual or self-supervised contrast with no text, supervised contrast among clips of the same word, contrastive decoding, synthesis, separation, perception studies, surveys and non-video signals excluded or labelled no; versions merged by title; dated against 2025-06. Counts: 1,526 slot-filled unique studies; 38 unique studies by keyword matches in records plus 31 records by main-text keyword matches; after labelling, 42 unique visual speech decoders: 24 prior, 8 [concurrent], 10 [later]; 2 prior keyword spotters, found by a synonym scan (similarity map, joint embedding), score visual features against phoneme or word embeddings for detection [[7]](#ref-7). Visual-text contrastive objective for transcription: prior 0 of 24, [concurrent] 1 of 8 [[10]](#ref-10), [later] 4 of 10. Usual design: no visual-text contrastive term, 24 of 24 prior (confirmed). Read: [[2]](#ref-2), [[15]](#ref-15), [[7]](#ref-7), [[14]](#ref-14) (prior), [[8]](#ref-8) (state of the art). Known-item recall 0.75 (4 seeds; the missed one, [[10]](#ref-10), came from a second keyword scan and is included).
- M03, topic adversarial-speaker-removal-from-signal-encoder. Inclusion rule: non-acoustic speech decoders whose signal encoder is trained against a speaker, subject or session classifier; dataset or speaking-mode adversaries labelled separately; dated against 2025-06. Counts: 1,526 slot-filled unique studies; 18 unique studies by keyword matches. Labelled: 11 prior, of which 4 lip or face video decoders with a speaker adversary (two lipreaders, two video-to-speech, among them [[16]](#ref-16)), 1 EMG session adversary, 1 speaking-mode adversary, 5 none; 2 [concurrent] (dataset and subject adversaries); 1 [later]; outside the collection, DVSR-Net [[13]](#ref-13) (disentangled speaker-independent lipreading, 7.8% unseen GRID WER as tabulated by [[9]](#ref-9)). Read for this topic: [[5]](#ref-5), [[6]](#ref-6), [[16]](#ref-16), [[17]](#ref-17) (prior).
- M12, topic cmlr-lipreading-comparison-coverage. Inclusion rule: lip-reading decoders reporting CMLR CER (official or unseen-speaker split), dated against 2025-06. Counts: 6,960 slot-filled unique studies; 20 unique studies by keyword matches. Prior: 14 studies, 5 with no source text, 9 classified: run spread 1, unseen-speaker CMLR test 2, published after Ma et al. 5, of which listing Ma et al. 1. Read: [[4]](#ref-4) (state of the art), [[2]](#ref-2) (prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Target. [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
2. <a id="ref-2"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Same group; defines the CMLR unseen-speaker split the target uses; sequence loss with landmarks. [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
3. <a id="ref-3"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). GRID speakers 1, 2, 20, 22 held out (3,971 test videos): 5.059% WER unseen; 1.011% WER overlapped (255 sentences per speaker). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
4. <a id="ref-4"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Official CMLR split, ten runs, language model on CMLR and news2016zh text. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
5. <a id="ref-5"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Reversed-gradient speaker classifier on a GRID word lipreader; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
6. <a id="ref-6"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *arXiv preprint*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). Max-min mutual-information speaker regularization; GRID LipNet unseen split 10.21% WER; not cited by the target. [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
7. <a id="ref-7"></a>Momeni, L., Afouras, T., Stafylakis, T., Albanie, S., Zisserman, A. “Seeing wake words: Audio-visual Keyword Spotting.” *arXiv preprint*, 2020. arXiv:[2009.01225](https://arxiv.org/abs/2009.01225). KWS-Net: similarity map between phoneme embeddings and visual features, positive and negative keyword pairs, detection. [wiki: arxiv-2009.01225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.01225/article.md) [wiki: arxiv-2009-01225-wakewords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009-01225-wakewords/article.md)
8. <a id="ref-8"></a>Yang, L., He, Y., Wu, F., Wang, S. “Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment.” *arXiv preprint*, 2026. arXiv:[2603.21808](https://arxiv.org/abs/2603.21808). CMLR seen and unseen-speaker CER with a semantic-guided local contrastive loss. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment) [wiki: arxiv-2603.21808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21808/article.md) [wiki: arxiv-2603-21808-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-21808-mandarin/article.md)
9. <a id="ref-9"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Prior; GRID LipNet unseen split: Table 5 lists methods without adaptation data (DVSR-Net 7.8% WER); 3.59% WER with about 5 minutes of labelled data. [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
10. <a id="ref-10"></a>Wang, J., Yang, S., Li, C., Dong, Y., Liu, L. “UniCUE: Unified Recognition and Generation Framework for Chinese Cued Speech Video-to-Speech Generation.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40(39), 33548-33556. doi:[10.1609/aaai.v40i39.40643](https://doi.org/10.1609/aaai.v40i39.40643). arXiv:[2506.04134](https://arxiv.org/abs/2506.04134). Cued speech; video-text and pose-text contrastive learning. [concurrent] [wiki: arxiv-2506.04134](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.04134/article.md)
11. <a id="ref-11"></a>Li, Y., Xue, F., Guo, D., Tang, S., Li, P., Li, S., et al. “CFLip: Generalizing Lipreading to Unseen Speakers by Learning Common Features.” *IEEE Transactions on Computational Social Systems*, 2026, 13(1), 180-195. doi:[10.1109/TCSS.2025.3586845](https://doi.org/10.1109/TCSS.2025.3586845). Same first author; common-feature learning for unseen speakers. [concurrent]
12. <a id="ref-12"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40, 11505-11513. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). Same group; text-contrastive disambiguation; lists CFLip. [later] [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
13. <a id="ref-13"></a>Zhang, Q., Wang, S., Chen, G. “Speaker-Independent Lipreading by Disentangled Representation Learning.” *Proc. IEEE ICIP 2021*, 2021, 2493-2497. doi:[10.1109/ICIP42928.2021.9506396](https://doi.org/10.1109/ICIP42928.2021.9506396). DVSR-Net; 7.8% WER on unseen GRID speakers without adaptation data as tabulated by LSHUC (Table 5).
14. <a id="ref-14"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-Reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). GRID speakers 1, 2, 20, 22 held out; 8.6% WER baseline without target data, 7.3% with test-speaker i-vectors. [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md)
15. <a id="ref-15"></a>Kim, M., Kim, C. W., Ro, Y. M. “Deep Visual Forced Alignment: Learning to Align Transcription with Talking Face Video.” *arXiv preprint*, 2023. arXiv:[2303.08670](https://arxiv.org/abs/2303.08670). Frame-level alignment of a given transcript to video by cross-modal attention; an aligner, no contrastive loss. [wiki: arxiv-2303.08670](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08670/article.md)
16. <a id="ref-16"></a>Oneata, D., Stan, A., Cucu, H. “Speaker disentanglement in video-to-speech conversion.” *arXiv preprint*, 2021. arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). Speaker adversary on a lip-video encoder for video-to-speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
17. <a id="ref-17"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). Unsupervised MLLR session adaptation of an EMG recognizer, no adversary. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)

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
- [`components/M03/adversarial-speaker-removal-from-signal-encoder.csv`](../../components/M03/adversarial-speaker-removal-from-signal-encoder.csv): M03 topic "adversarial-speaker-removal-from-signal-encoder", every candidate paper with its decision (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- [`components/M03/lipreading-visual-text-contrastive-objective.csv`](../../components/M03/lipreading-visual-text-contrastive-objective.csv): M03 topic "lipreading-visual-text-contrastive-objective", every candidate paper with its decision (1526 slot-filled, 38 pattern match, usual design in 22, 5 read in full)
- [`components/M12/cmlr-lipreading-comparison-coverage.csv`](../../components/M12/cmlr-lipreading-comparison-coverage.csv): M12 topic "cmlr-lipreading-comparison-coverage", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
