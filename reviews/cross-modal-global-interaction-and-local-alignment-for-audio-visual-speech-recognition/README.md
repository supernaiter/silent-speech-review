# Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition

Yuchen Hu, Ruizhe Li, Chen Chen, Heqing Zou, Qiushi Zhu, Eng Siong Chng. Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence (IJCAI 2023), 2023. [doi:10.24963/ijcai.2023/564](https://doi.org/10.24963/ijcai.2023/564) [arXiv:2305.09212](https://arxiv.org/abs/2305.09212)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 and LRS2 speech | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Within- and cross-layer audio-visual contrastive losses | No audio-visual contrastive loss (0 uses among keyword matches, 124 prior) |  | ● Standard (No prior AVSR decoder trains with one; temporally local audio-visual contrastive learning evaluated on lip reading in 2021 [@ma2021globallocal]; the cross-layer term adds 4% to 6% relative on LRS3 only (Table 4), no spread reported.) |
| M03 Train / calibrate | From scratch, AV-HuBERT fine-tuning recipe, MUSAN noise; dual clean and noisy loss (DA) | Supervised training on transcribed audio-visual speech |  | ● Standard (Training partition not named; DA contributes 13.35% to 11.14% N-WER (Transformer, Table 1).) |
| M04 Use-time act | Voiced speech, face visible | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone and face video | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Two-way cross-attention with a bottleneck refinement, three layers | Concatenation named, among 124 prior | 85 of 8,995 | ● Standard (Cross-modal attention used by 4 of 124 prior AVSR decoders, one-way [@sterpu2020transformer]; attention bottleneck 0 of 124, its effect shown on LRS3 only; no spread reported.) |
| M07 Runtime aids | No language model, beam 50 | Varies |  | ● Standard (Unchanged; the authors state that the compared 2.3% cell uses LM rescoring.) |
| M08 Output | 1,000 unigram subwords | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS3 and LRS2 transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Four noise types, five SNRs, copied baselines, no spread | Stated-SNR noise named, among 124 prior | 72 of 8,995 | ● Standard (Transformer baseline (3.75%, 17.22%) weaker than the published from-scratch row (3.5%, 14.8%) [@shi2022robust], which Table 1 omits; the Conformer baseline (2.64%, 11.89%) beats it.) |
| M13 Hardware & limits | Offline; 465M and 529M parameters | Offline benchmark |  | ● Standard (Training cost compared with pre-training, not with the from-scratch baseline.) |

</details>

## Verdict

GILA [[1]](#ref-1) replaces concatenation with two-way cross-attention plus a bottleneck that refines both streams (M06) and adds training-only audio-visual contrastive losses within and across layers (M02); both are standard because their gains rest on LRS3 ablations with no spread. Cross-modal attention predates it in AVSR (4 of 124 prior decoders, one-way, stacked in [[2]](#ref-2); Appendix), and temporally local audio-visual contrastive learning in lip reading [[3]](#ref-3) and AVSR pre-training [[4]](#ref-4); the attention bottleneck has no AVSR precedent (0 of 124, Appendix). The strongest confound is the Transformer baseline (3.75% clean, 17.22% N-WER, Table 1), weaker than the backbone authors' from-scratch model on the same noise protocol (3.5%, 14.8%) [[5]](#ref-5), which Table 1 omits; against that row the two components cut N-WER by 9.8%, not 22.5% (inference). The Conformer baseline (2.64%, 11.89%, Table 1) beats that row, and no published from-scratch Conformer exists to check its gains. The supervised SOTA claim rests on one copied comparator per corpus, with no spread.

## Against the field, component by component

### M06 Processing: cross-attention with a bottleneck

**Usual approach:** Of 124 prior AVSR decoders, 85 name concatenation, as the authors say (Sec. 1); 4 use cross-modal attention, all one-way, e.g. audio querying video [[2]](#ref-2); none uses attention-bottleneck fusion (keyword matches, Appendix). Audio-visual cross-attention in other tasks is cited in Sec. 1 (Lee et al. 2020; Appendix).

**State of the art:** In 2024, cross-modal attention on AV-HuBERT pre-trained on noise-augmented LRS3 + VoxCeleb2 reaches 4.9% N-WER on the same noise types and SNRs [[6]](#ref-6) [later], against GILA's 7.03%. Over the same pre-trained backbone (5.8%) Kim's design gains 16% (inference); the rest is pre-training. No later decoder reports this protocol without pre-training (Appendix).

Table 3 (LRS3 only): the bottleneck adds 0.21 and 0.14 points clean over cross-attention (6.0% and 5.7%) and 15.90% to 15.06% N-WER on the Transformer (5.3%) (inference), no spread. Standard: the design departs from the usual approach, but the bottleneck, its new part, is shown on one corpus without spread.

### M02 Training-only supervision: within- and cross-layer contrastive alignment

**Usual approach:** None of 124 prior AVSR decoders trains with an audio-visual contrastive or synchronisation loss; one uses a frame-level contrastive loss in pre-training [[4]](#ref-4) (Appendix). Contrasting visual features at each time step with the corresponding audio was evaluated on lip reading in 2021 [[3]](#ref-3); the authors call within-layer alignment popular (Sec. 1).

**State of the art:** In 2024, training-only video temporal-dynamics targets, no contrastive term, give 4.9% N-WER with pre-training [[6]](#ref-6) [later]; [concurrent] are the same group's contrastive mutual-information term [[7]](#ref-7) and audio-visual synchronisation regularisation [[8]](#ref-8).

Adding the cross-layer term to within-layer alignment (Table 4) takes 3.03% to 2.88% clean and 13.92% to 13.35% N-WER (Transformer), 2.13% to 2.04% and 9.53% to 8.97% (Conformer): 4% to 6% relative (inference), LRS3 only, no spread. Standard: precedents from other speech-video tasks count, and the new cross-layer part is shown on one corpus.

### M12 Evaluation: baseline and noise protocol

**Usual approach:** Of 124 prior AVSR decoders, 72 name stated-SNR noise and at most 10 any run variability (mention counts, Appendix).

**State of the art:** In 2026, mean and SD over three seeds [[9]](#ref-9) [later]; on GILA's protocol the best value, 4.9% N-WER [[6]](#ref-6) [later], has no spread.

The noise categories, partitions and SNRs are those of Shi et al. (App. A.4) [[5]](#ref-5). Table 1's 5.8% cell is their noise-pre-trained row; their from-scratch row at 433 h (3.5%, 14.8%) is absent. The Transformer baseline is 0.25 and 2.42 points worse (7% and 16% relative) (inference); against the published row, the Transformer without DA (2.88%, 13.35%) gains 17.7% clean and 9.8% noisy, not 23.2% and 22.5% (inference). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 and LRS2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Within- and cross-layer audio-visual contrastive losses | No audio-visual contrastive loss (0 uses among keyword matches, 124 prior) | [[6]](#ref-6) 4.9% N-WER with pre-training (2024) | standard |
| M03 Training and adaptation | From scratch, AV-HuBERT fine-tuning recipe, MUSAN noise; dual clean and noisy loss (DA) | Supervised training on transcribed audio-visual speech | – | standard |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Two-way cross-attention with a bottleneck refinement, three layers | Concatenation named, among 124 prior (pattern match 85) | [[6]](#ref-6) 4.9% N-WER with pre-training (2024) | standard |
| M07 Lexicon and LM | No language model, beam 50 | Varies | – | standard |
| M08 Output | 1,000 unigram subwords | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Four noise types, five SNRs, copied baselines, no spread | Stated-SNR noise named, among 124 prior (pattern match 72) | [[9]](#ref-9): mean ± SD over three seeds | standard |
| M13 Device and cost | Offline; 465M and 529M parameters | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "New supervised learning SOTA ... up to 16.2%" (Sec. 4.2): the authors state that Ma et al. [[10]](#ref-10) use LM rescoring and extra front-end pre-training data (Sec. 4.2, Table 1 caption); these favour the comparator (595 h for LRS3; 157 h plus 224 h for LRS2). The claim still rests on one copied cell per corpus, no spread, and an unnamed training partition (Sec. 4.1, App. A.1).
- "The first AVSR work to model deep A-V correlations from both global and local perspectives" (Sec. 1) holds for AVSR decoders (Appendix), not for lip reading [[3]](#ref-3).
- "Significant" gains (Sec. 4.2) carry no test or spread.

## What the field needs next

- M06: GILA against two-way cross-attention alone and concatenation, on the published from-scratch recipe [[5]](#ref-5), three seeds.
- M02: cross-layer contrastive alignment on a pre-trained AV-HuBERT [[6]](#ref-6).
- M12: the from-scratch row, LRS2 ablations and run spread.

## Questions for the authors

- Which LRS3 and LRS2 partitions train GILA and its baseline?
- Did the baseline train for 60K steps where the AV-HuBERT recipe fine-tunes for 100K at 433 h [[5]](#ref-5)?
- How were the cross-layer pairs chosen, and how many runs and seeds underlie each cell?
- Were the 1,200 validation utterances held out of training?

## Appendix: literature search

- Dating and population: target first public 2023-05 (arXiv:2305.09212 v1); prior before 2022-11, [concurrent] 2022-11 to 2023-11, [later] after 2023-11; month from the arXiv id or venue, else year (2022 or 2023 without a month: date unresolved). One shared population for every slot, the AVSR population of the published fusion, noise-protocol and auxiliary-supervision tables: AVSR decoders named in the title or study summary, with surveys, datasets without decoders, perception, enhancement or separation without recognition, synthesis and keyword spotting removed, versions merged, target excluded; u-HuBERT (arXiv:2207.07036), an AVSR decoder the target cites, added: 274 unique studies (124 prior, 23 [concurrent], 116 [later], 11 date unresolved). Yardstick: typical of the field for every slot. Same-group work: no earlier same-group AVSR decoder; the target cites the group's audio-only noise-robust ASR work, interactive feature fusion of enhanced and noisy speech (Hu et al. 2022b, ICASSP 2022) and dual-path style learning (Hu et al. 2022a, arXiv:2203.14838), the latter among its contrastive alignment works (Sec. 1); [[4]](#ref-4) comes from co-author Zhu's group (five of its six authors also wrote Zhu et al. 2022, cited by the target); [concurrent] same-group or same-author AVSR decoders: [[11]](#ref-11), arXiv:2306.10563, [[7]](#ref-7) and VATLM (arXiv:2211.11275, co-author Zhu). Known-item recall over the AVSR decoders the target cites: 11 of 11.
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: decoders of the shared population classified by fusion design: concatenation; cross-modal attention between the audio and visual streams; attention-bottleneck fusion; uses and mentions separated on the matched passage; decoder attention over an encoder output, modality-weighting attention and bottleneck features of one network excluded. Counts: 7,345 unique studies slot-filled for M06; published table 349 unique AVSR studies with keyword matches. Prior (124), mention counts: concatenation 85; cross-modal attention 13, 4 uses (arXiv:2004.08250, [[2]](#ref-2), arXiv:2012.07467, arXiv:2207.06020); bottleneck 3, 0 uses. [Concurrent] (23): concatenation 13, cross-modal attention 5. [Later] (116): cross-modal attention 63, bottleneck 4; N-WER reported without pre-training 0. Audio-visual cross-attention outside AVSR cited by the target (Sec. 1-2): Lee et al. 2020 (weakly supervised action localisation), Goncalves and Busso 2022 (emotion recognition), Mercea et al. 2022 (generalised zero-shot learning). Usual design: concatenation, 85 of 124 (mention count). Read in full: [[2]](#ref-2), [[5]](#ref-5) (prior); [[6]](#ref-6) (state of the art). Known-item recall 1.0.
- M02, avsr-visual-stream-auxiliary-supervision (published table, appended). Inclusion rule: decoders of the shared population classified by training-only contrastive or synchronisation losses between the audio and visual streams, within or across layers; unimodal contrastive pre-training, contrastive divergence, reference entries and mentions excluded; pre-training-only use recorded apart. Counts: 31 unique studies slot-filled for M02; published table 349 unique AVSR studies with keyword matches. Prior (124): contrastive 6, synchronisation or alignment loss 1; 0 decoder-training uses; 1 pre-training use ([[4]](#ref-4)). [Concurrent] (23): contrastive 8, alignment 2; designs [[7]](#ref-7), [[8]](#ref-8). Keyword matches over every source text in the collection (7,388 unique studies, all signal types) for frame-level audio-visual contrastive wording: 19 unique studies, 5 prior: [[3]](#ref-3), [[4]](#ref-4), a lip-to-speech generator with a synchronisation contrastive term (arXiv:2204.01726), a synchronisation model (arXiv:2204.02090), a survey; all 19 classified. Cited by the target for frame-level audio-visual contrastive alignment (Sec. 1-2): Korbar et al. 2018 and Morgado et al. 2021 (self-supervised audio-visual representation learning), Hu et al. 2022a (same group). Usual design: no audio-visual contrastive or synchronisation loss, 124 of 124 (0 uses among the keyword matches). Read in full: [[3]](#ref-3), [[4]](#ref-4) (prior); [[6]](#ref-6) (state of the art). Known-item recall 1.0.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: decoders of the shared population classified by stated-SNR noise, MUSAN, run or test-set variability and training without pre-training; mention counts. Counts: 6,960 unique studies slot-filled for M12; published table 349 unique AVSR studies with keyword matches. Prior (124): stated-SNR noise 72, MUSAN 5, variability 10, no pre-training 17. [Concurrent] (23): stated SNRs 9, MUSAN 8, variability 0. Usual design: stated-SNR noise named in 72 of 124; at most 10 report any variability, so at least 114 of 124 give one value per condition. Read in full: [[5]](#ref-5) (prior); [[6]](#ref-6), [[9]](#ref-9) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hu, Y., Li, R., Chen, C., Zou, H., Zhu, Q., Chng, E. S. “Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition.” *Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence (IJCAI 2023)*, 2023, 5076-5084. doi:[10.24963/ijcai.2023/564](https://doi.org/10.24963/ijcai.2023/564). arXiv:[2305.09212](https://arxiv.org/abs/2305.09212). Target; first public as arXiv:2305.09212 v1 (2023-05). [wiki: arxiv-2305.09212](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.09212/article.md)
2. <a id="ref-2"></a>Sterpu, G., Saam, C., Harte, N. “Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition.” *Interspeech 2020*, 2020, 3506-3509. doi:[10.21437/Interspeech.2020-2480](https://doi.org/10.21437/Interspeech.2020-2480). arXiv:[2005.09297](https://arxiv.org/abs/2005.09297). Prior; stacked cross-modal attention layers (audio queries, video keys) between the stream encoders and the decoder. [wiki: arxiv-2005.09297](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.09297/article.md) [wiki: isca-sterpu20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu20_interspeech/article.md) [wiki: isca-sterpu20-transformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu20-transformer/article.md)
3. <a id="ref-3"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior; global and temporally local audio-visual contrastive objectives, evaluated on lip reading. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
4. <a id="ref-4"></a>Zhang, Z., Zhang, J., Zhang, J., Wu, M., Fang, X., Dai, L. “Learning Contextually Fused Audio-Visual Representations for Audio-Visual Speech Recognition.” *2022 IEEE International Conference on Image Processing (ICIP)*, 2022, 1346-1350. doi:[10.1109/ICIP46576.2022.9897235](https://doi.org/10.1109/ICIP46576.2022.9897235). arXiv:[2202.07428](https://arxiv.org/abs/2202.07428). Prior; frame-level contrastive loss on audio and visual embeddings in self-supervised pre-training for AVSR. [wiki: arxiv-2202.07428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.07428/article.md)
5. <a id="ref-5"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; the AV-HuBERT backbone, the noise protocol the target follows, and the from-scratch row (Table 3) the target does not list. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
6. <a id="ref-6"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Cross-modal attention and video temporal-dynamics targets on pre-trained AV-HuBERT Large; same four noise types and five SNRs; lists GILA-Conformer in Table 1. [later] [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
7. <a id="ref-7"></a>Hu, Y., Chen, C., Li, R., Zou, H., Chng, E. S. “MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 11610-11625. doi:[10.18653/v1/2023.acl-long.649](https://doi.org/10.18653/v1/2023.acl-long.649). arXiv:[2306.10567](https://arxiv.org/abs/2306.10567). Same group; frame-level modality-invariant representations with a contrastive mutual-information term. [concurrent] [wiki: arxiv-2306.10567](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10567/article.md)
8. <a id="ref-8"></a>Ma, P., Moritz, N., Petridis, S., Fuegen, C., Pantic, M. “Streaming Audio-Visual Speech Recognition with Alignment Regularization.” *Interspeech 2023*, 2023, 1598-1602. doi:[10.21437/Interspeech.2023-487](https://doi.org/10.21437/Interspeech.2023-487). arXiv:[2211.02133](https://arxiv.org/abs/2211.02133). Regularisation that synchronises audio and visual encoder outputs. [concurrent] [wiki: arxiv-2211.02133](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2211.02133/article.md)
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Mean and standard deviation over three seeds (M12 protocol state of the art in the published topic table). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
10. <a id="ref-10"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; the supervised baseline whose LRS3 and LRS2 cells the target copies (Hyb-Conformer). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
11. <a id="ref-11"></a>Chen, C., Hu, Y., Zhang, Q., Zou, H., Zhu, B., Chng, E. S. “Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(11), 12607-12615. doi:[10.1609/aaai.v37i11.26484](https://doi.org/10.1609/aaai.v37i11.26484). arXiv:[2212.05301](https://arxiv.org/abs/2212.05301). Same group; RL fusion on AV-HuBERT. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l) [wiki: arxiv-2212.05301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.05301/article.md)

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
- [`components/M02/avsr-visual-stream-auxiliary-supervision.csv`](../../components/M02/avsr-visual-stream-auxiliary-supervision.csv): M02 topic "avsr-visual-stream-auxiliary-supervision", every candidate paper with its decision (31 slot-filled, 349 pattern match, usual design in 84, 7 read in full)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC (M02) and Efficient Conformer back-ends (M06): standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech (M06) and modality dropout (M03) are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels (M02) are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder (M03): standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [High-Quality Automatic Voice Over with Accurate Alignment: Supervision through Self-Supervised Discrete Speech Units](../high-quality-automatic-voice-over-with-accurate-alignment-supervision-through-self-supervised-discrete-speech-units/) (2023). An automatic voice-over system that supervises alignment by predicting self-supervised discrete speech units from text and lip video, improving lip-sync and speech quality on a single-speaker dataset. Not an SSI paper.
- [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/) (2023). Joint normal-silent training does most of the gap closing; the viseme KL terms add 0.93 WER points with no run count reported, so the metric-learning gain is not established.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
