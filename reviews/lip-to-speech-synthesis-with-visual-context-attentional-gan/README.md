# Lip to Speech Synthesis with Visual Context Attentional GAN

Kim, M., Hong, J., Ro, Y. M. NeurIPS 2021 (Advances in Neural Information Processing Systems 34), 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID, TCD-TIMIT, LRW | Speech video |  | ● Standard (Unchanged.) |
| M02 Teacher signal | GAN losses; contrastive sync loss | Regression only, no sync loss | 12 of 14 | ● Standard (Sync loss new; no spread.) |
| M03 Train / calibrate | A lone run per setting | Multi-speaker training |  | ● Standard (Predates it.) |
| M04 Use-time act | Overt speech, audio muted | Overt speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Lip crop, ResNet-18 | Camera video |  | ● Standard (Unchanged.) |
| M06 Decoding | Attention to bi-GRU context, 2D GAN | Recurrent context, non-AR decoder | 11 of 14 | ● Standard (Prior GAN lower WER.) |
| M07 Runtime aids | No speaker input | No speaker input |  | ● Standard (Unchanged.) |
| M08 Output | 16 kHz waveform | Waveform |  | ● Standard (Folded into M06.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prior splits | Corpus references |  | ● Standard (Unchanged.) |
| M12 Evaluation | Mixed recognizers; MOS | No real-audio WER | 12 of 14 | ● Standard (Mixed scorers, like most.) |
| M13 Hardware & limits | Titan RTX; 25.89 ms | Cost |  | ● Standard (Timed with postnet.) |

</details>

## Verdict

VCA-GAN [[1]](#ref-1) changes the generator (M06), attention from three mel resolutions into a bi-GRU lip summary, and the losses (M02), multi-scale discriminators and a contrastive synchronization loss. All are standard: the synchronization loss is new among video-to-speech synthesizers (0 of 14 prior, Appendix) but takes its idea from SyncNet (§3.2), and each module is shown once, on one GRID split, for WER gains of 0.11 to 0.41 points (Table 1)<!--calc-->. The prior GAN of Mira et al. [[2]](#ref-2) had already trained on LRW and all 33 GRID speakers without speaker embeddings, so "rarely been handled" (§2) fails; under one recognizer its journal version has lower GRID WER in all three settings [[3]](#ref-3) [later]. The evaluation (M12) is standard: like 12 of 14 priors it omits its recognizer's real-audio WER, and its baseline WERs mix recognizers; a re-scoring puts seen-speaker GRID ESTOI about 0.1 lower [[3]](#ref-3).

## Against the field, component by component

### M06 Processing and decoding: global visual context in the generator

**Usual approach:** 11 of 14 prior synthesizers name a whole-clip recurrent layer (mention count, Appendix), as Mira et al. do with a two-layer bidirectional GRU [[2]](#ref-2); 2 of 14 decode autoregressively with attention, Lip2Wav among them [[4]](#ref-4). VCA-GAN keeps a bi-GRU (§3.1) but attends to it from three generator resolutions, as 0 of 14 priors do (Appendix).

**State of the art:** Scoring each system's samples with one GRID recognizer (0.1% WER on real audio), Kefalas et al. (2024) [later] list Mira et al.'s journal version at 4.07% WER on four seen speakers against 5.62% for VCA-GAN (Table IV) [[3]](#ref-3); on LRW the same work puts SVTS [[5]](#ref-5) [concurrent] at 12.90% against 37.07% (Table VIII).

"The first work to explicitly model the local and global lip movements" (§1) describes the 11-of-14 default (Appendix); only where context enters is new, backed by lone runs on 33-speaker GRID, WER 5.43% to 5.02% (Table 1). Under one recognizer it trails the prior GAN at 33 speakers (5.10% against 4.59%; SVTS-S [concurrent] 2.37%) but leads it on LRW (37.07% against 42.38%) [[3]](#ref-3). Verdict: standard.

### M02 Training-only supervision: adversarial and synchronization losses

**Usual approach:** 12 of 14 prior synthesizers use regression losses alone (text checked, Appendix); Vougioukas et al. [[6]](#ref-6) and Mira et al., the latter with two critics on waveform and power views [[2]](#ref-2), add an adversarial loss. None of 14 prior and 6 [concurrent] synthesizers trains with a synchronization objective (Appendix); the authors take it from SyncNet (§3.2).

**State of the art:** SLTS (2023) [later] corrects the audio-video offset during training and reaches 2.92% k-WER (a Kaldi recognizer trained on four GRID speakers) against 8.50% for VCA-GAN retrained by the same authors under a 70k-iteration cap; time-aligned ESTOI 0.592 against 0.552 (Table 2) [[7]](#ref-7).

The synchronization loss lowers WER from 5.02% to 4.91% in lone runs (Table 1). Niu and Mak [[7]](#ref-7) [later] report GRID offsets within one video frame, so a sync-loss gain on GRID is small<!--calc-->. Multi-discriminators remove 0.11 WER points (4.91% to 4.80%)<!--calc-->; the GAN loss itself is never ablated (Table 1). Verdict: standard for both.

### M12 Evaluation: recognizers and baselines

**Usual approach:** 12 of 14 prior synthesizers give no real-audio WER for their recognizer (designs checked in text, Appendix); Vougioukas et al. (4%) [[6]](#ref-6) and Mira et al. (4.23%) [[2]](#ref-2) do. VCA-GAN gives none (§4.3).

**State of the art:** On the 33-speaker unseen GRID split one recognizer gives 16.05% WER for Mira et al.'s journal version against 24.52% for VCA-GAN (Kefalas et al., 2024, Table VII) [[3]](#ref-3) [later].

Table 2 claims Google-API WERs "for fair comparison" (§4.3.2), yet it copies four rows from Lip2Wav's Table 2 [[4]](#ref-4), whose 1D GAN 26.64% and Lip2AudSpec 32.51% are the values Vougioukas et al. obtained with their own recognizer [[6]](#ref-6); the vocoder row mixes Michelsanti et al.'s ESTOI 0.455 and PESQ 1.900 [[8]](#ref-8) with a STOI and WER the paper does not attribute. Table 5 gives the 1D GAN 38.51%; its source gives 40.5%. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID, TCD-TIMIT, LRW | Speech video | – | standard |
| M02 Training-only supervision | GAN losses; contrastive sync loss | Regression only, no sync loss (12) | [[7]](#ref-7) (2023): GRID k-WER 2.92% | standard |
| M03 Training and adaptation | Lone runs per setting | Multi-speaker training | – | standard |
| M04 Use-time action | Overt speech, audio muted | Overt speech | – | standard |
| M05 Sensors | Lip crop, ResNet-18 | Camera video | – | standard |
| M06 Processing and decoding | Attention to bi-GRU context, 2D GAN | Recurrent context, non-AR decoder (11) | [[3]](#ref-3) (2024): GRID WER 4.07% | standard |
| M07 Lexicon and LM | No speaker input | No speaker input | – | standard |
| M08 Output | 16 kHz waveform | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Prior splits | Corpus references | – | standard |
| M12 Evaluation | Mixed recognizers; MOS | No real-audio WER (12) | [[3]](#ref-3) (2024): unseen WER 16.05% | standard |
| M13 Device and cost | Titan RTX; 25.89 ms | Cost | – | standard |

## Where the claims outrun the evidence

- GRID ESTOI depends on the scorer: re-scoring the authors' samples gives 0.510 against 0.609 (four speakers), 0.505 against 0.604 (33) and 0.283 against 0.336 (unseen) [[3]](#ref-3) with PESQ unchanged (2.03 against 2.008), so the gap lies in the scoring, not the samples<!--calc-->; a capped retraining gives 0.500 [[7]](#ref-7).
- Table 6 labels LipNet's no-language-model baseline (2.0% CER, 5.6% WER) as LipNet; with its language model LipNet reports 1.9% and 4.8% on that split [[9]](#ref-9), a tie with VCA-GAN.
- §1 says "all the above methods" handle "1 to 4 speakers", yet one of them, Lip2Wav [[4]](#ref-4), trains on LRW.
- The released code (main branch) reads one list for multi-speaker validation and test, keeps the best-STOI checkpoint, averages each test video with its mirror and scores narrowband PESQ; §4.2 omits all four, and Table 1's 0.11-point steps come from that setting.
- The authors concede weak unseen-speaker quality (§5) and non-comparable LRW WERs (§4.3.4).

## What the field needs next

- M12 and M06: score released samples with one recognizer of stated real-audio WER, over seeds, against a matched recurrent-context generator.
- M02: ablate the sync loss on offset-corrected pairs with time-aligned metrics [[7]](#ref-7).

## Questions for the authors

- Which recognizer and source gave each baseline WER in Tables 2 and 5, and what does each recognizer score on real audio?
- Were multi-speaker checkpoints chosen on test utterances, was mirror averaging used, and how many runs underlie Table 1?

## Appendix: literature search

Population for all four topics: the 187 candidate folders of the published video-to-speech table, screened one by one at the target date (NeurIPS 2021, first public 2021-11 on OpenReview): 19 included, 8 merged as versions, 1 target, 81 excluded (enhancement or separation with audio at test, talking-head and audio-visual text-to-speech synthesis, tongue-imaging input, reviews, perception studies), 78 first public after 2022-05 and not counted, 0 unclassified. Result: 14 prior studies (first public before 2021-05) and 6 [concurrent] (2021-05 to 2022-05), among them Oneata et al. [[10]](#ref-10); the 19 included folders give 20 studies because the same group's memory-bridging paper [[11]](#ref-11) [concurrent] enters through its merged arXiv version. Same group: 0 earlier video-to-speech synthesizers; Visual Voice Memory (Hong et al., IEEE/ACM TASLP 29, 2021, doi 10.1109/TASLP.2021.3126925, online 2021-11) [concurrent] is a further same-group synthesizer outside the ledger. The target's reference list adds no synthesizer outside this set except Yadav et al. 2020, which is not in the ledger. Counts below are over the 14 prior studies unless stated; "mention count" marks pattern counts that include related-work mentions.

- M06 video-to-speech-synthesis. Inclusion rule: synthesizers of speech from lip or face video alone at test; enhancement, talking heads, tongue imaging and text-to-speech pipelines excluded; versions once; designs counted only when used in the study's own synthesizer. Ledger counts: slot-filled 7,345 unique studies (M06); pattern match 165 unique studies. Usual design at the target date: recurrent layer over the whole clip feeding a non-autoregressive decoder, 11 of 14 (pattern match, mention count). Autoregressive attention decoder 2 of 14 and attention from several generator resolutions into a global visual sequence 0 of 14 (pattern match, designs checked in text); trained on more than four speakers 4 of 14 (checked in text). Known-item recall of the published table 1.0. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3) [later], target.
- M02 adversarial-loss-non-acoustic-to-speech. Inclusion rule: published all-signal table (slot-filled 31 unique studies, M02; pattern match 400 unique studies), redrawn to the 14 prior video-to-speech synthesizers; adversarial loss on the mapping network itself; off-the-shelf GAN vocoders and domain-adversarial losses excluded. Usual design: regression loss only, 12 of 14 (pattern match, designs checked in text); adversarial loss on the mapping 2 of 14; several critics on different output views 1 of 14. Read in full: [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3) [later].
- M02 audio-visual-synchronization-loss-video-to-speech. Inclusion rule: training-only synchronization objective between paired audio and video (contrastive or SyncNet-style) in the video-to-speech population (slot-filled 31 unique studies, M02; pattern match 165 unique studies); synchronization used only for evaluation does not count. Sync models for detection (SyncNet, credited by the target; UltraSync for ultrasound) and lip-sync losses in speech-to-video generation are outside the count, which covers the component changed: speech generated from video. Usual design: no synchronization objective, 14 of 14 prior (pattern match, text checked); 0 of 6 [concurrent]. Whole-wiki full-text check through 2021 (4,089 folders, reference lists removed): 7 hits, 0 speech synthesizers with a synchronization loss. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7) [later].
- M12 video-to-speech-output-evaluation. Inclusion rule: the same population compared by evaluation protocol; WER from a lip-reading decoder is not ASR WER on the output. Ledger counts: slot-filled 6,960 unique studies (M12); pattern match 165 unique studies. Usual design at the target date for the compared condition: no real-audio WER reported for the recognizer, 12 of 14 (pattern match, designs checked in text); real-audio WER reported 2 of 14; unseen-speaker test 3 of 14; repeated runs 0 of 14. Read in full: [[8]](#ref-8), [[6]](#ref-6), [[2]](#ref-2), [[4]](#ref-4), [[9]](#ref-9) (Table 2), [[3]](#ref-3) [later], target and released code. Known-item recall of the published table 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*, 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Target. Version: arXiv v1 (2022-04-04), NeurIPS 2021 text; first public 2021-11 (OpenReview). [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
2. <a id="ref-2"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-To-Speech Synthesis using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). Prior (arXiv v1 2021-04-27), not cited by the target; deciding prior for M06, M02 and M12. [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
3. <a id="ref-3"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 2255-2268. doi:[10.1109/TASLP.2024.3382500](https://doi.org/10.1109/TASLP.2024.3382500). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Later; re-scores the target's own test samples with one recognizer (Tables IV-VIII). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
4. <a id="ref-4"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *2020 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). Prior; the target's main baseline (Lip2Wav). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md)
5. <a id="ref-5"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Concurrent; scores the target on GRID and LRW. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
6. <a id="ref-6"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). arXiv:[1906.06301](https://arxiv.org/abs/1906.06301). Prior; the target's 1D GAN-based baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
7. <a id="ref-7"></a>Niu, Z., Mak, B. “On the Audio-visual Synchronization for Lip-to-Speech Synthesis.” *2023 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 7809-7818. doi:[10.1109/ICCV51070.2023.00721](https://doi.org/10.1109/ICCV51070.2023.00721). arXiv:[2303.00502](https://arxiv.org/abs/2303.00502). Later; retrains the target and compares synchronization handling (Table 2). [later] [wiki: arxiv-2303.00502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00502/article.md) [wiki: cvf-niu23-slts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-niu23-slts/article.md) [wiki: cvf-niu23-slts-avsync](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-niu23-slts-avsync/article.md)
8. <a id="ref-8"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). Prior; source of the target's Vocoder-based baseline rows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
9. <a id="ref-9"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; source of the target's Table 6 comparison row. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
10. <a id="ref-10"></a>Oneata, D., Stan, A., Cucu, H. “Speaker disentanglement in video-to-speech conversion.” *2021 29th European Signal Processing Conference (EUSIPCO)*, 2021, 46-50. doi:[10.23919/EUSIPCO54536.2021.9616266](https://doi.org/10.23919/EUSIPCO54536.2021.9616266). arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). Concurrent (arXiv 2021-05), not cited by the target; multi-speaker GRID video-to-speech. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
11. <a id="ref-11"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video.” *2021 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021, 296-306. doi:[10.1109/ICCV48922.2021.00036](https://doi.org/10.1109/ICCV48922.2021.00036). arXiv:[2204.01265](https://arxiv.org/abs/2204.01265). Concurrent, same group; target reference [19]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video) [wiki: cvf-kim21-mabm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim21-mabm/article.md) [wiki: arxiv-2204.01265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01265/article.md)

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
- [`components/M02/adversarial-loss-non-acoustic-to-speech.csv`](../../components/M02/adversarial-loss-non-acoustic-to-speech.csv): M02 topic "adversarial-loss-non-acoustic-to-speech", every candidate paper with its decision (31 slot-filled, 400 pattern match, usual design in 129, 3 read in full)
- [`components/M02/audio-visual-synchronization-loss-video-to-speech.csv`](../../components/M02/audio-visual-synchronization-loss-video-to-speech.csv): M02 topic "audio-visual-synchronization-loss-video-to-speech", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/video-to-speech-synthesis.csv`](../../components/M06/video-to-speech-synthesis.csv): M06 topic "video-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 49, 3 read in full)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
