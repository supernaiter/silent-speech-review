# LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers

Feng Xue, Yu Li, Deyin Liu, Yincen Xie, Lin Wu, Richang Hong. IEEE Transactions on Circuits and Systems for Video Technology 33(9), 2023; arXiv February 2023. [DOI 10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224) · [arXiv 2302.02141](https://arxiv.org/abs/2302.02141)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID and CMLR voiced speech | Public read or broadcast speech video |  | ● Standard (No new recording.) |
| M02 Teacher signal | Pinyin then characters on CMLR | Character or subword transcripts |  | ● Standard (Pinyin cascade as in CSSMCM.) |
| M03 Train / calibrate | Trained from scratch per corpus | Training on the target corpus |  | ● Standard (No pre-training.) |
| M04 Use-time act | Voiced speech, video only | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | 160×80 mouth crops plus 68 dlib points | Mouth crops from face video |  | ● Standard (Landmarks come from the same video.) |
| M06 Decoding | Lip-angle Bi-GRU beside 3D-CNN, cross-attention | Pixel-only front end; of 35 classified prior GRID or CMLR decoders | 33 of 35 | ● Standard (Shape plus appearance since 2009; cross-attention adds 0.3–0.6 points.) |
| M07 Runtime aids | Search and language model not stated | Greedy or beam search, with or without a language model |  | ✕ Not reported (Bears on every compared number.) |
| M08 Output | Character text | Text |  | ● Standard (As in the field.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard (As in the field.) |
| M12 Evaluation | LipNet's GRID splits; own 9/2-speaker CMLR split; one run each | LipNet's held-out GRID speakers; of 13 prior unseen-speaker GRID results | 8 of 13 | ▼ Behind (Lower earlier results left out; LipNet row unsourced.) |
| M13 Hardware & limits | No parameter count or run time | Parameter count or run time |  | ✕ Not reported (Cost of the second stream not given.) |

</details>

## Verdict

LipFormer's headline, a 9.64% word error rate (WER) on GRID's held-out speakers [[1]](#ref-1), was not the best result when it appeared in February 2023: 5.059% had been reported on the same four speakers [[2]](#ref-2) and 6.2% by a study the paper cites [[3]](#ref-3), and 5.059% is still the lowest on that split (Appendix). On seen CMLR speakers its 27.79% character error rate (CER) trailed the 9.1% (10.7% video-only) of a cited study [[4]](#ref-4), so the state-of-the-art claim (Sec. I) holds only against the rows the authors chose. The component it changes, a landmark stream fused with the lip-pixel stream (M06), is standard: an earlier GRID decoder already joined lip shape with appearance (Appendix), and its ablation does not isolate an unseen-speaker effect. Evaluation (M12) is behind: the LipNet row reads 17.5% against LipNet's published 11.4%, and every lower earlier figure is missing.

## Against the field, component by component

### M06 Processing: landmark-angle stream and cross-attention fusion

**Usual approach:** 33 of 35 classified earlier GRID and CMLR sentence decoders use a pixel-only front end on mouth crops, as LipNet [[5]](#ref-5) and CSSMCM [[6]](#ref-6) do (Appendix). LipFormer adds a Bi-GRU over frame differences of 340 dlib lip-to-jaw angles, fused with a 3D-CNN lip stream by cross-attention (Sec. III-B).

**State of the art:** The lowest unseen-speaker GRID WER on LipNet's split is still 5.059%, from a pixel-only multi-CNN (2021) [[2]](#ref-2); LipFormer's 9.64% is 91% higher<!--calc-->. The [later] landmark-guided system of Wu et al. reports 10.21% [[7]](#ref-7).

Shape beside appearance predates the paper, as its own citation of Chan (2001) shows: Lan et al. on GRID in 2009 [[8]](#ref-8), and a lip-landmark graph beside an image branch on LRW-BBC words, 84.25% accuracy [[9]](#ref-9). What LipFormer adds is the angle encoding and cross-attention, and the latter gains only 0.6 WER points on unseen GRID and 0.3 CER points on unseen CMLR over plain fusion (Tables VI and VII), one run each<!--calc-->. The landmark stream carries the gain, but the authors' reading that it fixes speaker variation (Sec. IV-F) is not separated from a general gain: on GRID it cuts WER by 2.11 points (17%) on unseen and 0.62 (22%) on seen speakers, on CMLR by 4.66 (9.7%) and 1.15 (3.9%), one run each<!--calc-->. The visual-only baseline is also weak: 12.35% is above the 11.6% the paper lists for the authors' LCSNet, [concurrent] (Table V) [[10]](#ref-10). Verdict: standard.

### M12 Evaluation: comparison rows on GRID and CMLR

**Usual approach:** 8 of the 13 earlier GRID decoders with an unseen-speaker result hold out LipNet's speakers 1, 2, 20 and 22, and the three read ones that beat 9.64% there list LipNet's published 11.4% [[11]](#ref-11), [[3]](#ref-3), [[2]](#ref-2) (Appendix). LipFormer uses LipNet's split (Sec. IV-A) but lists LipNet at 17.5% with no source (Table V).

**State of the art:** GRID: 5.059% WER on unseen and 1.011% on overlapped speakers (2021) [[2]](#ref-2); [later] SIFLip 0.79 on seen speakers, labelled CER [[12]](#ref-12). CMLR: 9.1% CER, official split, ten runs, audio-feature auxiliary targets and a language model, 10.7% video-only (2022) [[4]](#ref-4), 7.89% today with pinyin-guided language-model refinement, [later] [[13]](#ref-13); on LipFormer's unseen-speaker division, 32.16 from the same group's SIFLip (2025) [[12]](#ref-12).

Those three report 5.059%, 6.2% and 8.6% on LipNet's held-out speakers [[2]](#ref-2), [[3]](#ref-3), [[11]](#ref-11), and LipSound2 7.3% on another held-out split after external pre-training [[14]](#ref-14); Table V omits all of them, although the paper cites Zhang et al. On CMLR it cites Ma et al. and CTCH-LipNet (Sec. II-B), yet Table IV omits their 9.1% and 22.0% [[4]](#ref-4), [[15]](#ref-15); LipSound2 had reported 36.56% on held-out CMLR speakers S1 and S6, so held-out CMLR testing was not new, and the 43.18% rests on two unnamed speakers (Sec. IV-A). The behind rule is met by the three read studies on LipNet's split, best Jeon et al.; the shortfall undoes the third contribution, state-of-the-art performance. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID and CMLR voiced speech | Public read or broadcast speech video | – | standard |
| M02 Training-only supervision | Pinyin then characters on CMLR | Character or subword transcripts | – | standard |
| M03 Training and adaptation | Trained from scratch per corpus | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | 160×80 mouth crops plus 68 dlib points | Mouth crops from face video | – | standard |
| M06 Processing and decoding | Lip-angle Bi-GRU beside 3D-CNN, cross-attention | Pixel-only front end; of 35 classified prior GRID or CMLR decoders (33) | [[2]](#ref-2) 5.059% WER, GRID unseen speakers (2021) | standard |
| M07 Lexicon and LM | Search and language model not stated | Greedy or beam search, with or without a language model | – | not reported |
| M08 Output | Character text | Text | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | LipNet's GRID splits; own 9/2-speaker CMLR split; one run each | LipNet's held-out GRID speakers; of 13 prior unseen-speaker GRID results (8) | [[2]](#ref-2) 5.059% WER GRID unseen; [[4]](#ref-4) 9.1% CER CMLR seen | behind |
| M13 Device and cost | No parameter count or run time | Parameter count or run time | – | not reported |

## Where the claims outrun the evidence

- "Reduced the WER by 7.86 %" is measured from the unsourced 17.5% LipNet row [[1]](#ref-1); from LipNet's published 11.4% with a language model it is 1.76 points, and 3.96 from its 13.6% without one<!--calc-->; the row pairs that unseen figure with LipNet's published 4.8% overlapped. The CMLR gain is called a WER reduction though the metric is CER.
- Fig. 9's diagonal attention map is offered as evidence of alignment, but both streams come from the same frames, so a diagonal is expected.
- Generalisation rests on four GRID and two CMLR test speakers with no repeated runs [[1]](#ref-1); the authors themselves name side-view speakers as future work.

## What the field needs next

- M06: the landmark gain reported as unseen-minus-seen improvement, over repeated runs, from a visual baseline as strong as the best pixel-only system on the split.
- M12: GRID comparisons carrying LipNet's published 11.4% and the lowest earlier unseen-speaker result; CMLR held-out speakers named.

## Questions for the authors

- Which decoder, beam width and language model produced the GRID results, given that CTC was replaced on CMLR (Sec. IV-E)?
- Where do the 17.5% LipNet and 14.6% WAS unseen-speaker GRID figures come from (Table V)?
- Which two CMLR speakers form the unseen test set?

## Appendix: literature search

Target first public 2023-02 (arXiv v1, 4 February 2023; journal issue 2023-09). Prior: first public before 2022-08; [concurrent] 2022-08 to 2023-08; year-only dates spanning two bins are date unresolved.

- M06, lip-landmark-geometric-stream. Inclusion rule: GRID and CMLR sentence-level text decoders (the GRID decision list of the topic table, the CMLR decoders of the CMLR topic below, and every GRID or CMLR decoder the target cites), versions merged by title, labelled by whether landmark coordinates or shape parameters enter the recognizer next to the pixel stream; landmarks used only to crop or align do not count; word-level, LRS-only and other-corpus decoders, synthesis-only systems, datasets and surveys are excluded. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 1,116 unique lip-reading, VSR or AVSR studies, of which 368 name a pixel-only front end (mention count, all years). Design labels (confirmed) over 39 prior decoders: pixel-only 33; shape with appearance 1 (Lan et al. 2009 [[8]](#ref-8)); geometric features without pixels 1; unclassified 4 (CTCH-LipNet, CALLip and Fung and Mak 2018, not in the collection; one GRID study with no stated feature choice). [concurrent] 4 (pixel-only 3; LCSNet unclassified); date unresolved 3; [later] 23 (landmark plus pixels 2). Outside the population, word level: Liu et al. 2020 [[9]](#ref-9). Known-item recall over the 9 GRID or CMLR decoders the target cites that are in the collection: 8 of 9 (0.89); Wand et al. 2018 was missed and added; the topic table's own seed set gives 1.0. Outside the population, cited by the target: Chan 2001 (its reference 26), geometric with appearance features in an HMM recognizer. Read: [[9]](#ref-9), [[2]](#ref-2).
- M12, grid-sentence-lipreading-protocol. Inclusion rule: GRID decoders with per-study split labels (source text, 2016-01 to 2025-05, plus earlier unseen-speaker results listed in read papers' tables), LipSound2 added; condition: an unseen-speaker result on LipNet's held-out speakers, compared with LipNet's published figure and the lowest earlier result. Topic-table counts: slot-filled 6,960 unique studies; keyword matches 93 unique GRID studies. Design labels (confirmed) over 27 prior GRID decoders: unseen-speaker result 13, of which 8 on LipNet's speakers (LipSound2's GRID setup follows Vougioukas et al. 2019); lower unseen-speaker WER than the target on LipNet's speakers 4 (Jeon et al. 5.059, Zhang et al. 6.2, Margam et al. 8.6, LRNeuNet 9.5 as listed by Jeon et al.); on other or unstated splits LipSound2 7.3 and TVSR-Net 9.1 (2020, as listed in LipSound2 Table VI, not in the collection). No [concurrent] or [later] study in the population reports a lower unseen-speaker WER on LipNet's held-out speakers than 5.059. Known-item recall 1.0 (topic-table seeds). Read: [[5]](#ref-5), [[11]](#ref-11), [[14]](#ref-14), [[3]](#ref-3) (publisher HTML), [[2]](#ref-2); [later] [[12]](#ref-12).
- M12, cmlr-lipreading-comparison-coverage. Inclusion rule: lip-reading decoders reporting a CMLR CER, dated against 2023-02. Topic-table counts: slot-filled 6,960 unique studies; keyword matches 20 unique studies, 31 records found only by source-text search. Prior 6, classified 4 (CSSMCM, LIBS, LipSound2, Ma et al.): one CER per system with no run spread 3 of 4; unseen-speaker CER 1 of 4 (LipSound2, 36.56 with S1 and S6 held out); CTCH-LipNet and CALLip not in the collection. Known-item recall 1.0 (topic-table seeds). Read: [[4]](#ref-4), [[14]](#ref-14); [later] [[12]](#ref-12); [later] [[13]](#ref-13) at the matching passage.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior; online 2021-12-23. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Zhang, T., He, L., Li, X., Feng, G. “Efficient End-to-End Sentence-Level Lipreading with Temporal Convolutional Networks.” *Applied Sciences*, 2021, 11(15), 6975. doi:[10.3390/app11156975](https://doi.org/10.3390/app11156975). Prior; cited by the target as [9]. GRID WER 6.2% unseen and 1.1% seen speakers (Table 3).
4. <a id="ref-4"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4(11), 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; cited by the target as [35]. CMLR CER 9.1 (mean of ten runs). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proceedings of the ACM Multimedia Asia (MMAsia '19)*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
7. <a id="ref-7"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). [later] [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
8. <a id="ref-8"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
9. <a id="ref-9"></a>Liu, H., Chen, Z., Yang, B. “Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion.” *Interspeech*, 2020, 3520-3524. doi:[10.21437/Interspeech.2020-3146](https://doi.org/10.21437/Interspeech.2020-3146). [wiki: isca-liu20r-lipgraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r-lipgraph/article.md) [wiki: isca-liu20r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r_interspeech/article.md)
10. <a id="ref-10"></a>Xue, F., Yang, T., Liu, K., Hong, Z., Cao, M., Guo, D., et al. “LCSNet: End-to-end Lipreading with Channel-aware Feature Selection.” *ACM Transactions on Multimedia Computing, Communications, and Applications*, 2023, 19(1s), 1-21. doi:[10.1145/3524620](https://doi.org/10.1145/3524620). Same group; cited by the target as [40]; online 2023-01-23. [concurrent]
11. <a id="ref-11"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., A K, P., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
12. <a id="ref-12"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Same group as the target; reuses the division of the target. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-speaker-invariant-visual-features-for-lipreading) [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
13. <a id="ref-13"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.20032](https://doi.org/10.48550/arXiv.2512.20032). arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-pin-uncertainty-factorized-visual-speech-recognition-for-mandarin-with-pinyin-guidance) [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md) [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md)
14. <a id="ref-14"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
15. <a id="ref-15"></a>Ma, S., Wang, S., Lin, X. “A Transformer-based Model for Sentence-Level Chinese Mandarin Lipreading.” *IEEE Fifth International Conference on Data Science in Cyberspace (DSC)*, 2020, 78-81. doi:[10.1109/DSC50466.2020.00020](https://doi.org/10.1109/DSC50466.2020.00020). Cited by the target as [34]; CMLR CER 22.0 as listed in Ma et al. 2022, Table 3.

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
- [`components/M06/lip-landmark-geometric-stream.csv`](../../components/M06/lip-landmark-geometric-stream.csv): M06 topic "lip-landmark-geometric-stream", every candidate paper with its decision (7345 slot-filled, 1116 pattern match, usual design in 368, 5 read in full)
- [`components/M12/cmlr-lipreading-comparison-coverage.csv`](../../components/M12/cmlr-lipreading-comparison-coverage.csv): M12 topic "cmlr-lipreading-comparison-coverage", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/grid-sentence-lipreading-protocol.csv`](../../components/M12/grid-sentence-lipreading-protocol.csv): M12 topic "grid-sentence-lipreading-protocol", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
