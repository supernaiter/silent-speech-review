# Cross-Modal Mutual Learning for Cued Speech Recognition

Lei Liu, Li Liu. ICASSP 2023 (arXiv preprint December 2022). [doi:10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271) · [arXiv:2212.01083](https://arxiv.org/abs/2212.01083)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Recorded cuers | Recorded cuers |  | ● Standard (Hearing cuers read sentences; no training-time action beyond cueing.) |
| M02 Teacher signal | Sentence-level labels | Sentence-level labels |  | ● Standard (No frame-level labels, as in earlier CTC recognisers.) |
| M03 Train / calibrate | CTC on fused and codebook outputs | One final-layer loss |  | ● Standard (A second CTC on the codebook output adds a consistency term; no separate ablation of it.) |
| M04 Use-time act | Mandarin, French, British English | French | 8 of 8 | ▲ Ahead (First recogniser for Mandarin cued speech; a later same-group paper re-ran it at 9.81% against 9.7%.) |
| M05 Sensing | RGB video | RGB video |  | ● Standard (No extra sensor.) |
| M06 Decoding | Codebook cross-attention alignment | Concatenation, no alignment | 4 of 6 | ▲ Ahead (Ahead by design among cued speech recognisers; on shared French and British corpora it trails concatenation systems.) |
| M07 Runtime aids | None | None |  | ● Standard (Greedy phoneme or character output.) |
| M08 Output | Phoneme or character sequence | Phoneme sequence |  | ● Standard (Mandarin output also scored at word level.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline recognition study.) |
| M10 Correction | None | None |  | – Not applicable (Offline recognition study.) |
| M11 Eval reference | Corpus transcriptions | Corpus transcriptions |  | ● Standard (Labels as distributed or recorded with each corpus.) |
| M12 Evaluation | Random 4:1 split; no runs; sentence overlap unstated | Stated split, one result |  | ✕ Not reported (Whether test sentences recur in training and how many runs were made are not stated; Table 3 omits lower earlier results.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No model size, latency or compute.) |

</details>

## Verdict

On French cued speech (one cuer) the paper's 24.9% phoneme-level error [[1]](#ref-1) was not a new best: an earlier recogniser it cites had reached 20.37% with the same random 80/20 ratio over five splits [[2]](#ref-2), 4.5 points lower<!--calc-->, just beyond the roughly 4-point interval reported for this corpus [[3]](#ref-3), and no later system reports lower on it (Appendix). On its new Mandarin single-cuer set the 9.7% character error rate (CER) was the first result of its kind; the lowest value now, 1.82% [[4]](#ref-4) [later], relies on a lip reader pretrained on external data and a commercial multimodal model for hand cues. The lasting contribution is the Mandarin task and corpus (M04), ahead as a first demonstration: all 8 earlier recognisers were tested on French, three also on British English (Appendix). The fusion design (M06), cross-attention that re-aligns lip and hand streams to a shared linguistic codebook, is ahead by design, used by none of the 6 earlier lip-plus-hand recognisers (Appendix), but its benefit is shown only against baselines the authors trained. The claim to beat the state of the art on French and British English does not hold (M12): Table 3 omits lower earlier results.

## Against the field, component by component

### M06 Processing: aligning the lip and hand streams

**Usual approach:** Of the 6 earlier lip-plus-hand recognisers, 4 concatenate frame-level features or weight HMM streams with no alignment step [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2); one shifts the hand stream by a hand-preceding prior [[8]](#ref-8); one stacks stream-wise and joint Bi-GRUs trained with CTC [[3]](#ref-3) (Appendix).

**State of the art:** on the Mandarin single-cuer set with this split, 9% CER (2024) for the same group's later fusion transformer [[9]](#ref-9) [later], close to this paper's 9.7%; on French, 20.37% (2021) for a concatenation system [[2]](#ref-2), below this paper's 24.9%.

On Mandarin, self-attention alone gives 26.1% (one cuer) and 38.8% (four cuers), alignment without the codebook 14.7% and 31.6%, the full model 9.7% and 24.5% (Table 4). The codebook comes from audio-visual recognition [[10]](#ref-10), as the authors acknowledge (Sec. 2.1); using it to re-align hand and lips in time is new. Verdict: ahead by design, 0 of 6 (Appendix), with the gain repeated in both cuer settings. The benefit over the field is not shown: on shared corpora the paper trails concatenation systems, 24.9% against 20.37% on French and 33.6% against 26.16% on British English [[2]](#ref-2). The Mandarin margins are against re-implemented baselines; JLF+COS+CTC degrades from 33.5% with one cuer to 68.2% with four (Table 2), while its source does better with five British cuers than one, 77.5% against 71.4% accuracy [[7]](#ref-7).

### M04 Use: Mandarin Chinese cued speech

**Usual approach:** All 8 earlier recognisers were tested on French, three also on British English [[8]](#ref-8), [[7]](#ref-7), [[2]](#ref-2) (Appendix); the paper adds Mandarin with one cuer (1,000 sentences) and four cuers (Table 1).

**State of the art:** one cuer, 1.82% CER (2025) [[4]](#ref-4), using a pretrained lip reader (3.64% alone) and GPT-4o for hand cues; four cuers, 14.8% CER with sentence-disjoint splits [[11]](#ref-11) [later], and 3.50% phoneme error with folds over videos [[12]](#ref-12) [later].

A later paper from the same group re-ran this model on the single-cuer set at 9.81% against 9.7% here [[4]](#ref-4). The closest prior, the Mandarin system definition, only tests vowel separability with a Gaussian classifier [[13]](#ref-13). Verdict: ahead as a first demonstration, 0 of 8 earlier recognisers on Mandarin (Appendix), repeated across two cuer settings.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Recorded cuers | Recorded cuers | – | standard |
| M02 Training-only supervision | Sentence-level labels | Sentence-level labels | – | standard |
| M03 Training and adaptation | CTC on fused and codebook outputs | One final-layer loss | – | standard |
| M04 Use-time action | Mandarin, French, British English | French (8) | 1.82% CER, pretrained lip reader and GPT-4o [[4]](#ref-4) | ahead |
| M05 Sensors | RGB video | RGB video | – | standard |
| M06 Processing and decoding | Codebook cross-attention alignment | Concatenation, no alignment (4) | 9% CER, Mandarin one cuer [[9]](#ref-9) | ahead |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Phoneme or character sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcriptions | Corpus transcriptions | – | standard |
| M12 Evaluation | Random 4:1 split; no runs; sentence overlap unstated | Stated split, one result | – | not reported |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Superior recognition performance to the state-of-the-art by a large margin" (Abstract) rests on Mandarin baselines the authors trained. On French and British English, Table 3 shows leads of 0.9, 1.5 and 1.1 points<!--calc--> over JLF3, Wang et al.'s frame-level result, and omits lower earlier values: 21.0%, 28.6% and 21.4% from the same paper's CTC student [[7]](#ref-7)<!--calc-->, and 20.37%, 26.16% and a five-cuer mean of 19.9% [[2]](#ref-2)<!--calc-->, against this paper's 24.9%, 33.6% and 29.2%. Sankar et al. give a 95% interval of about 4 points on French [[3]](#ref-3), wider than all three leads. The authors concede the gain "is small due to the small data scale" (Sec. 3.1).
- Sec. 1 claims priority for needing only "sentence-level annotations to handle asynchronous issue", yet Sankar et al. train with CTC on phonetic transcriptions and call their joint Bi-GRU "crucial to automatically learn the time lag between the hand gesture and lip movement" [[3]](#ref-3).
- Sec. 2 says the authors "experimentally demonstrate" that hand regions carry shape and position; no table reports it, and Sec. 2.1 still adds separate hand-shape and hand-position features.
- The French corpus repeats sentences, so a shuffled split shares text between training and test [[3]](#ref-3); the paper does not say how repeats were split.

## What the field needs next

- M12: re-run French and British English on the comparators' splits, with intervals, against [[2]](#ref-2) and the CTC student of [[7]](#ref-7).
- M06: compare concatenation, joint recurrent layers, a hand-preceding shift [[8]](#ref-8) and codebook cross-attention with one front-end on all three languages.
- M04: a held-out-cuer test with unseen sentences; the four cuers share the same 1,000 sentences [[12]](#ref-12).

## Questions for the authors

- Later papers on this corpus state sentence-disjoint splits [[9]](#ref-9), [[11]](#ref-11); did your 4:1 split keep each sentence's recordings on one side?
- How many runs underlie Tables 2-4?
- Which experiment shows that hand regions carry position, and what input feeds the hand-position features (Sec. 2.1)?

## Appendix: literature search

**Population (both topics).** Automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables, characters or words) first public before 2022-06: 165 candidates (keyword matches in 44 unique studies, main text, plus 103 further entries naming cued speech in the main text), each given an include or exclude decision; 8 unique prior systems included, 6 of them combining lip and hand streams. Cue synthesis, perception and neuroimaging studies, analysis studies without a recogniser (Aboutabit et al. 2006), segmentation without recognition and system definitions (Liu and Feng 2019 [[13]](#ref-13)) are excluded; versions count once; first public within six months of 2022-12 (by month) is concurrent. References of the target without source text, excluded from the count: Heracleous et al. 2010 and 2012 (French, marker-based concatenation), Liu et al. 2018 (French hand-position classifier), Liu et al. 2019 (earlier version of [[8]](#ref-8)), Papadimitriou and Potamianos 2021 (French and British English). Concurrent (2023-06): Gao et al., a hand-preceding-time model on a Mandarin multi-cuer corpus evaluated by vowel recognition, and Sankar et al. 2023 on a newer French corpus. Later: [[11]](#ref-11), [[9]](#ref-9), [[4]](#ref-4), [[12]](#ref-12) and three others; none reports a French result below 20.37% on the corpus used here ([[12]](#ref-12) reports 8.35% on the newer French corpus and 16.23% on British English with 5-fold splits). Known-item recall 1.0 (6 of 6 cited lip-plus-hand recognisers found).

**M06 / cued-speech-lip-hand-stream-fusion.** Inclusion rule: the 6 prior lip-plus-hand systems, classified by how they combine the streams: concatenation or weighted HMM streams with no alignment step; explicit re-synchronisation with a hand-preceding prior; stream-wise then joint recurrent layers trained with CTC; attention alignment of both streams to a shared learned representation. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text). Usual design (confirmed): concatenation or weighted streams 4 of 6 (5 of 7 counting Heracleous et al. 2012, concatenation per the target's Sec. 1); re-synchronisation 1; stream-wise then joint recurrent layers 1; attention alignment to a shared representation 0 of 6. Closest design outside cued speech: the audio-video linguistic codebook of [[10]](#ref-10), with no temporal re-alignment. Read: [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0.

**M04 / cued-speech-recognition-language.** Inclusion rule: the 8 prior systems, classified by the cued language of their test data. Counts: slot-filled 5,595 unique studies; keyword matches 44 unique studies (main text). Usual design (confirmed): French 8 of 8, also British English 3, Mandarin Chinese 0 of 8 (0 of 10 counting Heracleous et al. 2012 and Papadimitriou and Potamianos 2021, which have no source text). Read: [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8), [[13]](#ref-13), [[4]](#ref-4). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, L., Liu, L. “Cross-Modal Mutual Learning for Cued Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271). arXiv:[2212.01083](https://arxiv.org/abs/2212.01083). [wiki: arxiv-2212.01083-cmlcsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.01083-cmlcsr/article.md)
2. <a id="ref-2"></a>Wang, J., Gu, N., Yu, M., Li, X., Fang, Q., Liu, L. “An Attention Self-Supervised Contrastive Learning Based Three-Stage Model for Hand Shape Feature Representation in Cued Speech.” *Interspeech 2021*, 2021, 626-630. doi:[10.21437/Interspeech.2021-440](https://doi.org/10.21437/Interspeech.2021-440). arXiv:[2106.14016](https://arxiv.org/abs/2106.14016). [wiki: arxiv-2106.14016](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.14016/article.md)
3. <a id="ref-3"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
4. <a id="ref-4"></a>Huang, G., Tsang, D. H. K., Liu, L. “Lend a Hand: Semi Training-Free Cued Speech Recognition via MLLM-Driven Hand Modeling for Barrier-free Communication.” *arXiv preprint*, 2025. arXiv:[2503.21785](https://arxiv.org/abs/2503.21785). [later] [wiki: arxiv-2503.21785](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21785/article.md)
5. <a id="ref-5"></a>Heracleous, P., Beautemps, D., Abboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
6. <a id="ref-6"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
7. <a id="ref-7"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
8. <a id="ref-8"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-Synchronization Using the Hand Preceding Model for Multi-Modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
9. <a id="ref-9"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
10. <a id="ref-10"></a>Yang, C., Fan, W., Yang, C., Wang, Y. F. “Cross-Modal Mutual Learning for Audio-Visual Speech Recognition and Manipulation.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36, 3036-3044. doi:[10.1609/aaai.v36i3.20210](https://doi.org/10.1609/aaai.v36i3.20210).
11. <a id="ref-11"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [later] [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
12. <a id="ref-12"></a>Papadimitriou, K., Potamianos, G. “A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition.” *Interspeech 2025*, 2025, 4543-4547. doi:[10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition) [wiki: isca-papadimitriou25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou25_interspeech/article.md)
13. <a id="ref-13"></a>Liu, L., Feng, G. “A Pilot Study on Mandarin Chinese Cued Speech.” *American Annals of the Deaf*, 2019, 164, 496-518. doi:[10.1353/aad.2019.0031](https://doi.org/10.1353/aad.2019.0031). arXiv:[2001.00731](https://arxiv.org/abs/2001.00731). [wiki: arxiv-2001.00731](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00731/article.md)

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
- [`components/M04/cued-speech-recognition-language.csv`](../../components/M04/cued-speech-recognition-language.csv): M04 topic "cued-speech-recognition-language", every candidate paper with its decision (5595 slot-filled, 44 pattern match, usual design in 8, 6 read in full)
- [`components/M06/cued-speech-lip-hand-stream-fusion.csv`](../../components/M06/cued-speech-lip-hand-stream-fusion.csv): M06 topic "cued-speech-lip-hand-stream-fusion", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 4, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.
- [Decoding of the speech envelope from EEG using the VLAAI deep neural network](../decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network/) (2023). Deep decoder, pooled training with fine-tuning, and unseen-subject and second-corpus tests are all standard; nonlinearity helps at equal span, but the block gain mixes depth with a longer EEG span.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
