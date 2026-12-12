# Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy

Dengshi Li, Yu Gao, Chenyi Zhu, Qianrui Wang, Ruoxi Wang. Sensors 23(4), 2053, 2023. [doi:10.3390/s23042053](https://doi.org/10.3390/s23042053)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced broadcast speech (LRS2, LRW) | Recorded voiced speech corpora |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Paired audio in a multi-head key-value memory, recalled from video | Distillation from an audio model, 5 of 11 earlier studies |  | ● Standard (MVM memory taken unchanged; 43.2% to 40.1% over the same front end.) |
| M03 Train / calibrate | Self-supervised front ends; audio, video, then fusion stages; babble at 5 dB | Staged training with self-supervised front ends |  | ● Standard (Recipe of the baseline [@pan2022unimodal].) |
| M04 Use-time act | Voiced speech; audio and video at test | Voiced articulation |  | ● Standard (Unchanged.) |
| M05 Sensing | 16 kHz audio; grayscale mouth crop | Microphone plus mouth crop from video |  | ● Standard (Unchanged.) |
| M06 Decoding | Joint cross-attention fusion; Transformer encoder; CTC/attention | No cross-modal attention, 125 of 131 earlier decoders |  | ● Standard (Not ablated; clean WER no better than the baseline.) |
| M07 Runtime aids | No external language model | Often an external language model |  | ● Standard (Unchanged from the baseline.) |
| M08 Output | 40 characters, sentence text | Character-level sentence transcription |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline recognition) | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline recognition) | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS2 broadcast transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | LRS2 WER under synthetic noise, one run per entry | Additive-noise test at stated SNRs |  | ● Standard (Baseline listed at 2.8%, reported 2.6%.) |
| M13 Hardware & limits | No parameter count, compute or latency | Model size reported |  | ✕ Not reported (Fusion matrices sized by batch size.) |

</details>

## Verdict

On LRS2 audio-visual recognition without a language model the system [[1]](#ref-1) was nominally the best at 0 dB babble when it appeared, 22.4% WER against 24.5% for its baseline (copied, not rerun on the same noise draw), but behind it on clean speech, 2.8% against 2.6% [[2]](#ref-2); today the same 0 dB recipe stands at 19.5% [[3]](#ref-3) [later] and clean LRS2 at 1.4% with Whisper's 680k-hour audio pre-training [[4]](#ref-4) [later]. Both changed components are borrowed and standard: the lip reader's audio memory is MVM's [[5]](#ref-5), adopted unchanged (Sec. 3.2.2), and the fusion is a joint cross-attention model from emotion recognition [[6]](#ref-6), new to 131 earlier audio-visual recognisers (Appendix) but never tested on its own; neither carries a demonstrated share of the lead. The best-supported result is the lip reader's 43.2% to 40.1% over the front end it reuses; clean-speech parity rests on listing the baseline at 2.8% although Sec. 2.2 gives 2.6%.

## Against the field, component by component

### M02 Training-only supervision: audio memory in the lip reader

**Usual approach:** lip readers that use audio in training mostly distil from an audio or speech-recognition model, 5 of 11 earlier audio-to-video transfer studies (Appendix); three recall audio from a learned memory, all from one group [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5). The paper puts MVM's memory behind its baseline's MoCo v2 front end [[2]](#ref-2) (Sec. 3.2).

**State of the art:** with the same LRW and LRS2 data but an external language model, Ma et al. (2022) predict audio representations of a pre-trained recogniser and reach 29.5 ± 0.4% mean WER over ten runs, 28.7% best [[9]](#ref-9), not matched on the language model; LRS2 lip reading now stands at 14.6% with 3,448 hours [[10]](#ref-10) [concurrent].

Without a language model on the same data the gain is label-matched: 43.2% for the reused front end [[2]](#ref-2) to 40.1%, 7% relative<!--calc-->, against MVM's own 5.3 points (49.8% to 44.5%) on a weaker baseline with LRS3 pre-training data [[5]](#ref-5). The claimed "2.3% lower than the latest model" (Sec. 4.3.2) is against 42.4%, an ablation row of a paper reporting 37.9% (Tables 2-3 of [[11]](#ref-11)), whose LRW-pretrained audio-visual 3.7% is also listed as 4.2%; it omits the 32.9% that Sec. 2.1 calls the best and wrongly calls language-model-free (Sec. 3.5 of [[9]](#ref-9)). Verdict: standard, a prior design reapplied.

### M06 Processing and decoding: joint cross-attention fusion

**Usual approach:** 125 of 131 earlier audio-visual recognisers fuse without cross-modal attention, by concatenation as the baseline does [[2]](#ref-2) or by stream weighting; six use cross-modal attention, five in one direction [[12]](#ref-12), [[13]](#ref-13) and one in both [[14]](#ref-14). None computes attention from each stream's correlation with the concatenated features (Appendix).

**State of the art:** under the same babble recipe (20 LRS2 utterances, 0 dB) Yang et al. (2023) reach 19.5%, 2.1% clean, with a Transformer-encoder fusion [[3]](#ref-3) [later]; their audio-only 22.3% matches this paper's 22.4%, suggesting the audio front end more than fusion explains that margin, though their fusion choices span 19.5% to 25.9%. Whisper-Flamingo gets 11.9-16.4% at 0 dB under other babble sources (Table A3 of [[4]](#ref-4)) [later].

The fusion is never ablated in Tables 4-6: lip reader and fusion change together (Section 3.6), so the 2.1- and 1.7-point gains at 0 dB under babble and human noise cannot be divided between them (Section 4.3.2), and clean speech gains nothing over concatenation. Eqs. 4-8 size the learnable matrices by B, the batch size (Sec. 3.3), so as written fused features depend on the batch. Verdict: standard; new to this task, but not shown to carry any gain.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced broadcast speech (LRS2, LRW) | Recorded voiced speech corpora | – | standard |
| M02 Training-only supervision | Paired audio in a multi-head key-value memory, recalled from video | Distillation from an audio model, 5 of 11 earlier studies | LRS2, LRW + LRS2 data: 29.5% mean with an external LM, not LM-matched [[9]](#ref-9) | standard |
| M03 Training and adaptation | Self-supervised front ends; audio, video, then fusion stages; babble at 5 dB | Staged training with self-supervised front ends | – | standard |
| M04 Use-time action | Voiced speech; audio and video at test | Voiced articulation | – | standard |
| M05 Sensors | 16 kHz audio; grayscale mouth crop | Microphone plus mouth crop from video | – | standard |
| M06 Processing and decoding | Joint cross-attention fusion; Transformer encoder; CTC/attention | No cross-modal attention, 125 of 131 earlier decoders | LRS2, same babble, 0 dB: 19.5% [[3]](#ref-3) | standard |
| M07 Lexicon and LM | No external language model | Often an external language model | – | standard |
| M08 Output | 40 characters, sentence text | Character-level sentence transcription | – | standard |
| M09 Confirmation | None (offline recognition) | None | – | not applicable |
| M10 Correction | None (offline recognition) | None | – | not applicable |
| M11 Reference construction | LRS2 broadcast transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | LRS2 WER under synthetic noise, one run per entry | Additive-noise test at stated SNRs | – | standard |
| M13 Device and cost | No parameter count, compute or latency | Model size reported | – | not reported |

## Where the claims outrun the evidence

- Clean parity (Sec. 4.3.2) holds only against the baseline listed at 2.8% in Tables 4-5; Sec. 2.2 and the baseline paper give 2.6% [[2]](#ref-2).
- Baseline rows mix sources: 24.5% and 6.3% are copied from the baseline paper's Table 8 [[2]](#ref-2), though the test babble is the authors' own (Sec. 4.3.2) and their audio-only row, called the baseline model (Sec. 4.3.1), reads 7.2% at 5 dB against 6.8%. 88.9%, 88.2% and 77.1% have no source there; the Table 6 row can only come from its Fig. 3, which gives no values.
- The abstract's 4.0-point gain at −15 dB is Table 5's first column, headed "15 dB" with the minus sign lost (column order and the 97% audio-only value show −15 dB): a gain between two failing systems, 88.9% to 84.9%, against an unattributed baseline value. Its "10.1% reduction compared to speech recognition" is the 0 dB gap, 32.5% to 22.4%<!--calc-->.

## What the field needs next

- M06: concatenation against joint cross-attention with the lip reader fixed, several seeds, at 0 and −5 dB.
- M02: the memory added to a lip reader at the 29.5% level of [[9]](#ref-9), with and without its language model.
- M12: a released noise draw for LRS2 babble tests, so that papers mixing 20 LRS2 utterances [[2]](#ref-2), [[3]](#ref-3) can be compared.

## Questions for the authors

- Are the baseline values below 0 dB and in Table 6 your own runs, and with which noise draw?
- Why does Table 4 list the baseline at 2.8% when Sec. 2.2 gives 2.6%?
- Is B in Eqs. 4-8 the batch size, and what batch size is used at test?

## Appendix: literature search

**M06, topic avsr-stream-fusion-and-weighting.** Inclusion rule: audio-visual speech recognisers of the topic table's shared population (versions merged), plus AV-HuBERT as a decoder the target cites, dated against 2023-02-11 (prior before 2022-08-11, [concurrent] to 2023-08-11); each prior study classified at the matching passage as cross-modal attention, joint cross-attention or neither; related-work mentions are not uses. Counts (tier: pattern match, unique studies): 349 keyword matches in the topic table, 7,345 slot-filled; 272 decoders after filtering: 131 prior, 28 [concurrent], 113 [later]. Prior designs: no cross-modal attention 125, cross-modal attention 6 (one direction 5, both directions 1), joint cross-attention 0. Whole-collection keyword search for joint cross-attention wording: 4 matches, the target's three copies and one [concurrent] keyword spotter that cites the emotion-recognition paper only in its references. Known-item recall: 1.0 for the topic table's seeds; 6 of 7 (0.86) for this review's seeds, the AVSR decoders the target cites, with the missed one added. Read at the matching passage: [[14]](#ref-14), [[12]](#ref-12), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Cited by the target outside the collection: Song et al. 2022 (IEEE TNNLS), attention-based fusion; Sterpu et al. 2018 [[15]](#ref-15), cross-modal attention, whose journal version is among the six.

**M02, topic audio-knowledge-transfer-to-video.** Inclusion rule: lip-reading and video-to-speech studies that take only video at test and use paired audio or a speech model in training (distillation, audio-feature regression or prediction, discrete audio units, audio memory), every candidate of the topic table plus the decoders the target cites, dated against 2023-02 with the same window; audio-visual models needing audio at test, video-teacher self-distillation and audio-visual self-supervised pre-training excluded. Counts (tier: pattern match, unique studies): 54 keyword matches in the topic table, 31 slot-filled; prior: 10 included, 14 excluded, plus CroMM-VSR [[8]](#ref-8) outside the collection, 11 in all; designs among the 11: distillation 5, audio-feature regression or prediction 2, discrete audio units 1, audio memory 3 (same group); [concurrent] 3 and [later] 11 included. Known-item recall: 1.0 for the topic table's seeds; 3 of 4 (0.75) for the target's cited audio-transfer lip readers, the missed one added. Read: [[5]](#ref-5), [[9]](#ref-9), [[2]](#ref-2), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, D., Gao, Y., Zhu, C., Wang, Q., Wang, R. “Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy.” *Sensors*, 2023, 23(4), 2053. doi:[10.3390/s23042053](https://doi.org/10.3390/s23042053). Target. [wiki: doi-10.3390-s23042053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23042053/article.md) [wiki: pmc-9963439-avsrnoisy](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9963439-avsrnoisy/article.md) [wiki: pmc-9963439-lipnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9963439-lipnoise/article.md)
2. <a id="ref-2"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Prior; the target's baseline: 2.6% clean and 24.5% at 0 dB babble on LRS2 without a language model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md)
3. <a id="ref-3"></a>Yang, S., Gong, Z., Kang, J. “An Improved End-to-End Audio-Visual Speech Recognition Model.” *Interspeech 2023*, 2023, 3093-3097. doi:[10.21437/Interspeech.2023-2256](https://doi.org/10.21437/Interspeech.2023-2256). Later; 19.5% at 0 dB and 2.1% clean on LRS2 with the same babble recipe. [later] [wiki: isca-yang23w-e2eavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang23w-e2eavsr/article.md)
4. <a id="ref-4"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). 1.4% clean LRS2 audio-visual WER with Whisper (680k hours of speech). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
5. <a id="ref-5"></a>Kim, M., Yeo, J. H., Ro, Y. M. “Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(1), 1174-1182. doi:[10.1609/aaai.v36i1.20003](https://doi.org/10.1609/aaai.v36i1.20003). arXiv:[2204.01725](https://arxiv.org/abs/2204.01725). Prior; the multi-head key-value memory the target adopts. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading) [wiki: arxiv-2204.01725](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01725/article.md)
6. <a id="ref-6"></a>Praveen, R. G., de Melo, W. C., Ullah, N., Aslam, H., Zeeshan, O., Denorme, T., et al. “A Joint Cross-Attention Model for Audio-Visual Fusion in Dimensional Emotion Recognition.” *2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2022, 2485-2494. doi:[10.1109/CVPRW56347.2022.00278](https://doi.org/10.1109/CVPRW56347.2022.00278). Prior, emotion recognition; source of the target's fusion design (target ref. 9).
7. <a id="ref-7"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021, 296-306. arXiv:[2204.01265](https://arxiv.org/abs/2204.01265). Prior; single audio memory recalled from video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video) [wiki: arxiv-2204.01265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01265/article.md) [wiki: cvf-kim21-mabm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim21-mabm/article.md)
8. <a id="ref-8"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “CroMM-VSR: Cross-Modal Memory Augmented Visual Speech Recognition.” *IEEE Transactions on Multimedia*, 2022, 24, 4342-4355. doi:[10.1109/TMM.2021.3115626](https://doi.org/10.1109/TMM.2021.3115626). Prior; audio memory lip reader from the MVM group.
9. <a id="ref-9"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; 29.5% mean (28.7% best) LRS2 lip reading with LRW + LRS2 data and an external language model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
10. <a id="ref-10"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). 14.6% LRS2 lip reading with 3,448 h. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
11. <a id="ref-11"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; 37.9% visual-only and 3.7% audio-visual on LRS2 with LRW pre-training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
12. <a id="ref-12"></a>Sterpu, G., Saam, C., Harte, N. “Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition.” *Interspeech 2020*, 2020, 3506-3509. doi:[10.21437/Interspeech.2020-2480](https://doi.org/10.21437/Interspeech.2020-2480). arXiv:[2005.09297](https://arxiv.org/abs/2005.09297). Prior; cross-modal attention, audio queries over video keys. [wiki: arxiv-2005.09297](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.09297/article.md)
13. <a id="ref-13"></a>Hong, J., Kim, M., Yoo, D., Ro, Y. M. “Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2838-2842. doi:[10.21437/Interspeech.2022-11311](https://doi.org/10.21437/Interspeech.2022-11311). arXiv:[2207.06020](https://arxiv.org/abs/2207.06020). Prior; cross-modal attention producing a noise-reduction mask. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-context-driven-audio-feature-enhancement-for-robust-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-2207.06020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.06020/article.md)
14. <a id="ref-14"></a>Liu, H., Chen, Z., Yang, B. “Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion.” *Interspeech 2020*, 2020, 3520-3524. doi:[10.21437/Interspeech.2020-3146](https://doi.org/10.21437/Interspeech.2020-3146). Prior; cross-modal attention in both directions. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-graph-assisted-audio-visual-speech-recognition-using-bidirectional-synchronous-fusion) [wiki: isca-liu20r-lipgraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r-lipgraph/article.md)
15. <a id="ref-15"></a>Sterpu, G., Saam, C., Harte, N. “Attention-based Audio-Visual Fusion for Robust Automatic Speech Recognition.” *Proceedings of the 20th ACM International Conference on Multimodal Interaction (ICMI)*, 2018, 111-115. doi:[10.1145/3242969.3243014](https://doi.org/10.1145/3242969.3243014). Prior; AV Align cross-modal attention, cited by the target as ref. 18.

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M02/audio-knowledge-transfer-to-video.csv`](../../components/M02/audio-knowledge-transfer-to-video.csv): M02 topic "audio-knowledge-transfer-to-video", every candidate paper with its decision (31 slot-filled, 54 pattern match, usual design in 40, 8 read in full)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
