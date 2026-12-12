# Leveraging Visemes for Better Visual Speech Representation and Lip Reading

Javad Peymanfard, Vahid Saeedi, Mohammad Reza Mohammadi, Hossein Zeinali, Nasser Mozayani. arXiv preprint, 2023. [arXiv:2307.10157](https://arxiv.org/abs/2307.10157) · DOI [10.48550/arXiv.2307.10157](https://doi.org/10.48550/arXiv.2307.10157)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced broadcast speech (LRS2, Arman-AV) | Voiced speech |  | – Not applicable (No training-time task for a user.) |
| M02 Teacher signal | Viseme sequences replace characters when fine-tuning AV-HuBERT on LRS2 | No viseme targets, among 320 prior | 298 of 320 | ▲ Ahead (Viseme targets are old [@sterpu2018dnns; @peymanfard2022external]; fine-tuning a self-supervised encoder on them is new; 0.80 points over the untuned encoder, no repeated runs.) |
| M03 Train / calibrate | Encoder frozen after English fine-tuning; Persian heads trained on Arman-AV | English-pretrained encoder transferred to another language |  | ● Standard (Frozen English AV-HuBERT for Persian follows [@peymanfard2023armanav] and [@peymanfard2022plrw].) |
| M04 Use-time act | Voiced in-the-wild speech, offline | Voiced speech |  | ● Standard (Broadcast and web video.) |
| M05 Sensing | Lip video; audio in the audio-visual runs | Camera plus microphone |  | ● Standard (Mouth crops as in AV-HuBERT.) |
| M06 Decoding | AV-HuBERT Base encoder; LSTM attention decoder | Pre-trained transformer encoder |  | ● Standard (Heads from [@peymanfard2023armanav].) |
| M07 Runtime aids | Greedy and beam search; no language model stated | Beam search, often with a language model |  | ● Standard (Table I decoding not stated.) |
| M08 Output | Visemes per Sec. IV-D; CER and WER reported | Characters or sub-words |  | ✕ Not reported (Output unit and conversion to text not stated.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Arman-AV and Persian word-level test sets; LRS2 viseme labels from a semi-automatic phoneme transcription | Corpus transcripts |  | ✕ Not reported (Phoneme-to-viseme map and label procedure not named.) |
| M12 Evaluation | No repeated runs; no untuned-encoder row in Tables I and III | Error rates, no repeated runs |  | ✕ Not reported (Untuned encoder of [@peymanfard2023armanav] scores 44.98% against 44.18% (viseme) and 46.63% (character).) |
| M13 Hardware & limits | Not stated | Not stated |  | ✕ Not reported (No compute or size figures.) |

</details>

## Verdict

On Persian sentence-level lip reading on Arman-AV, the paper's 70.19% WER [[1]](#ref-1) is the lowest reported, 2.64 to 6.13 points below the only earlier report, the group's [concurrent] dataset paper (72.83% beam, 76.32% greedy) [[2]](#ref-2), but not under matched conditions: that system adds a viseme-to-character model trained on about a million external text utterances, and the target states neither its decoding mode nor whether Table I scores words or visemes; no later Arman-AV lip-reading result exists (Appendix)<!--calc-->. The one changed component, fine-tuning a self-supervised audio-visual encoder on viseme sequences instead of characters (M02), is ahead by design: none of 320 earlier lip-reading and audio-visual recognisers does this (Appendix), although viseme targets themselves are old [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). The reported gains are measured against a character-fine-tuned encoder that is worse than none: the dataset paper's run of what Sec. IV-E calls the same audio-visual model gave 44.98% greedy WER untuned [[2]](#ref-2), against 46.63% for character and 44.18% for viseme fine-tuning (Table III), so if the setups match, the viseme step gains 0.80 points over no fine-tuning<!--calc-->. The abstract's "9.1% relative to the best previous method" is measured from the character row (77.22%); against the dataset paper's 72.83% it is 3.6%<!--calc-->.

## Against the field, component by component

### M02 Training-only supervision: viseme targets for the visual encoder

**Usual approach:** 298 of 320 earlier lip-reading and audio-visual recognisers train their visual model without viseme targets (Appendix), and AV-HuBERT itself is fine-tuned on text [[6]](#ref-6). The paper fine-tunes AV-HuBERT on LRS2 viseme sequences instead and freezes it for Persian.

**State of the art:** viseme supervision of AV-HuBERT has moved to an auxiliary loss: VisG AV-HuBERT Large (2026) [later] cuts English LRS3 audio-visual WER from 13.59% to 6.60% at -10 dB speech noise [[7]](#ref-7). On Arman-AV lip reading the paper's 70.19% is still the lowest reported value (Appendix).

Viseme targets are not new: 22 of the 320 earlier decoders use them, 17 in non-neural viseme-class models such as [[8]](#ref-8) and 3 in neural sentence-level models (Appendix): a sequence-to-sequence network on 12 TCD-TIMIT visemes [[3]](#ref-3), an LRS2 viseme classifier [[4]](#ref-4), and the authors' own LRS2 video-to-viseme model with a separate viseme-to-character model [[5]](#ref-5). None of the 320 fine-tunes a self-supervised encoder on viseme targets and reuses it frozen for another language (Appendix). Two [concurrent] works come close: the dataset paper trains a video-to-viseme model on frozen AV-HuBERT features [[2]](#ref-2), and UniVPM learns viseme banks while fine-tuning AV-HuBERT [[9]](#ref-9); a third, Kim et al. [concurrent], learns lip-movement knowledge from a high-resource language by predicting speech units and transfers it to low-resource languages [[10]](#ref-10), the hypothesis left untested here. Ahead by design, narrowly: the combination is new, the target unit is not. The direction over character fine-tuning repeats in four settings; over the untuned encoder the gain is 0.80 to 1.11 points in two, without repeated runs<!--calc-->.

The labels are underspecified: LRS2 phonemes come from "a semi-automatic technique" and the phoneme-to-viseme map is not named (Sec. III-B). The authors state their transfer explanation, "less language-specific information", as a belief (Sec. IV-D).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced broadcast speech (LRS2, Arman-AV) | Voiced speech | – | not applicable |
| M02 Training-only supervision | Viseme sequences replace characters when fine-tuning AV-HuBERT on LRS2 | No viseme targets, among 320 prior (298) | [[1]](#ref-1) 70.19% WER, Arman-AV lip reading (lowest reported) | ahead |
| M03 Training and adaptation | Encoder frozen after English fine-tuning; Persian heads trained on Arman-AV | English-pretrained encoder transferred to another language | – | standard |
| M04 Use-time action | Voiced in-the-wild speech, offline | Voiced speech | – | standard |
| M05 Sensors | Lip video; audio in the audio-visual runs | Camera plus microphone | – | standard |
| M06 Processing and decoding | AV-HuBERT Base encoder; LSTM attention decoder | Pre-trained transformer encoder | – | standard |
| M07 Lexicon and LM | Greedy and beam search; no language model stated | Beam search, often with a language model | – | standard |
| M08 Output | Visemes per Sec. IV-D; CER and WER reported | Characters or sub-words | – | not reported |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Arman-AV and Persian word-level test sets; LRS2 viseme labels from a semi-automatic phoneme transcription | Corpus transcripts | – | not reported |
| M12 Evaluation | No repeated runs; no untuned-encoder row in Tables I and III | Error rates, no repeated runs | – | not reported |
| M13 Device and cost | Not stated | Not stated | – | not reported |

## Where the claims outrun the evidence

- **Missing baseline that shrinks the gain.** Tables I-III (p. 5) have no untuned-encoder row and no repeated runs, though the audio-visual model is the dataset paper's (Sec. IV-E), whose untuned run gave 44.98% greedy and 43.43% beam WER [[2]](#ref-2). If the setups match, character fine-tuning makes it worse (46.63% greedy) and viseme fine-tuning slightly better (44.18%, 42.63% beam): 0.80 points, 1.8% relative<!--calc-->. In Table II the untuned row (24.79%) beats character fine-tuning (23.66%), and viseme fine-tuning adds 1.11 points<!--calc-->.
- **The analysis uses another baseline.** Table IV (p. 6) compares with the pre-trained AV-HuBERT (silhouette 33.79% against 36.21%).
- **Output unit is inconsistent.** Sec. IV-D says the softmax gives "the output visemes", yet Table I (p. 5) reports Persian character and word error rates, with no viseme-to-character step described.
- **"State of the art" is the authors' own baseline.** The abstract's "outperforms the state-of-the-art methods in all these tasks" rests on one external row, the group's word-level baseline [[11]](#ref-11).

## What the field needs next

- M02: train the same Persian heads on four encoders (untuned, character, viseme, and character with an auxiliary viseme loss as in [[7]](#ref-7)) with several seeds each.
- M03: report English LRS2 or LRS3 results of the viseme encoder, and fine-tune on Persian visemes from the phoneme-level Arman-AV transcription, to separate unit from language.

## Questions for the authors

- How were the LRS2 phonemes obtained, and which phoneme-to-viseme maps were used?
- Does the Table I decoder output visemes or Persian characters? If visemes, how were CER and WER computed?
- Was Table I decoded greedily or with beam search?
- What do the untuned encoder's rows give in Tables I and III, on the Arman-AV paper's test portion?

## Appendix: literature search

**M02, viseme-target training of visual speech encoders.** Inclusion rule: lip-reading, VSR and AVSR text decoders of one filtered population (optical-camera input; title, processing or output record names lip reading, VSR, AVSR or speechreading; surveys, synthesis, video-to-speech, generation, enhancement, separation, forgery and perception titles removed; versions merged by real title; AV-HuBERT and the Arman-AV dataset paper added as works the target cites), target excluded, dated against arXiv:2307.10157 v1 (2023-07): prior before 2023-01, [concurrent] 2023-01 to 2024-01, [later] after 2024-01. Each prior study is labelled by what trains its visual model. Boundary: viseme error rates used only for evaluation, related-work discussion and human speechreading studies do not count.

- Counts: 638 unique studies by keyword match; M02 slot filled for 12 (slot-filled). Prior 320 (after excluding 12 non-decoders and merging 5 versions among the prior matches), [concurrent] 38, [later] 184, date unresolved 96.
- Design labels over the 320 prior studies (pattern match; every viseme match classified at the passage): no viseme training-target wording 253; viseme named without a viseme training target 43; viseme-to-text conversion only 2; HMM or other non-neural viseme-class models 17; other neural models on viseme classes 2; neural sentence-level models on viseme sequences 3 [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5); self-supervised encoder fine-tuned on viseme targets 0. Usual design: visual model trained without viseme targets, 298 of 320.
- Collection-wide step over 7,388 unique studies: viseme within 200 characters of self-supervised, pre-train, HuBERT or fine-tune wording, reference lists cut. No prior match fine-tunes a self-supervised encoder on viseme targets; [concurrent] with the design 2 [[2]](#ref-2), [[9]](#ref-9), and a related cross-language speech-unit transfer [[10]](#ref-10); date unresolved with the design 0; [later] include [[7]](#ref-7).
- Arman-AV lip-reading results: the dataset paper and this paper; two later works name the corpus without lip-reading results on it.
- Same-group priors: [[5]](#ref-5), [[11]](#ref-11).
- Papers read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) (prior); [[2]](#ref-2), [[10]](#ref-10) ([concurrent]); [[7]](#ref-7) ([later], state of the art). Known-item recall 7 of 7.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Peymanfard, J., Saeedi, V., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Leveraging Visemes for Better Visual Speech Representation and Lip Reading.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2307.10157](https://doi.org/10.48550/arXiv.2307.10157). arXiv:[2307.10157](https://arxiv.org/abs/2307.10157). Target. [wiki: arxiv-2307.10157](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.10157/article.md)
2. <a id="ref-2"></a>Peymanfard, J., Heydarian, S., Lashini, A., Zeinali, H., Mohammadi, M. R., Mozayani, N. “A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: The Arman-AV Dataset.” *Expert Systems with Applications*, 2024, 238, 121648. doi:[10.1016/j.eswa.2023.121648](https://doi.org/10.1016/j.eswa.2023.121648). arXiv:[2301.10180](https://arxiv.org/abs/2301.10180). Same group; Arman-AV lip-reading and AVSR results with the pre-trained AV-HuBERT; cited by the target as [18]. [concurrent] [wiki: arxiv-2301.10180](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.10180/article.md)
3. <a id="ref-3"></a>Sterpu, G., Saam, C., Harte, N. “Can DNNs Learn to Lipread Full Sentences?.” *2018 25th IEEE International Conference on Image Processing (ICIP)*, 2018, 16-20. doi:[10.1109/ICIP.2018.8451388](https://doi.org/10.1109/ICIP.2018.8451388). arXiv:[1805.11685](https://arxiv.org/abs/1805.11685). Prior; seq2seq lip reading trained on viseme sequences. [wiki: arxiv-1805.11685](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.11685/article.md)
4. <a id="ref-4"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Prior; viseme classifier on LRS2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues) [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md) [wiki: ieee-9272286-vislrs2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9272286-vislrs2/article.md)
5. <a id="ref-5"></a>Peymanfard, J., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Lip Reading Using External Viseme Decoding.” *2022 International Conference on Machine Vision and Image Processing (MVIP)*, 2022, 1-5. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Prior, same group; cited by the target as [2]. [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
6. <a id="ref-6"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. doi:[10.48550/arXiv.2201.02184](https://doi.org/10.48550/arXiv.2201.02184). arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; the encoder the target fine-tunes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
7. <a id="ref-7"></a>Papadopoulos, A., Jain, R., Harte, N. “VisG AV-HuBERT: Viseme-Guided AV-HuBERT.” *Pattern Recognition. ICPR 2026, Lecture Notes in Computer Science, vol. 16812*, 2026, 667-682. doi:[10.1007/978-3-032-31335-5_45](https://doi.org/10.1007/978-3-032-31335-5_45). arXiv:[2604.00982](https://arxiv.org/abs/2604.00982). Later; auxiliary viseme classification while fine-tuning AV-HuBERT. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visg-av-hubert-viseme-guided-av-hubert) [wiki: arxiv-2604.00982](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982/article.md) [wiki: arxiv-2604-00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604-00982-visg/article.md) [wiki: arxiv-2604.00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982-visg/article.md)
8. <a id="ref-8"></a>Bear, H. L., Harvey, R. “Decoding Visemes: Improving Machine Lip-Reading.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2009-2013. doi:[10.1109/ICASSP.2016.7472029](https://doi.org/10.1109/ICASSP.2016.7472029). arXiv:[1710.01169](https://arxiv.org/abs/1710.01169). Prior; HMM viseme classifiers; cited by the target as [1]. [wiki: arxiv-1710.01169](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01169/article.md)
9. <a id="ref-9"></a>Hu, Y., Li, R., Chen, C., Qin, C., Zhu, Q., Chng, E. S. “Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (ACL)*, 2023, 15213-15232. doi:[10.18653/v1/2023.acl-long.848](https://doi.org/10.18653/v1/2023.acl-long.848). arXiv:[2306.10563](https://arxiv.org/abs/2306.10563). Concurrent; viseme and phoneme banks with AV-HuBERT. [concurrent] [wiki: acl-2023-848-univpm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2023-848-univpm/article.md) [wiki: arxiv-2306.10563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10563/article.md)
10. <a id="ref-10"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15313-15325. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). Concurrent; speech-unit transfer from a high-resource language to low-resource lip reading. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md)
11. <a id="ref-11"></a>Peymanfard, J., Lashini, A., Heydarian, S., Zeinali, H., Mozayani, N. “Word-level Persian Lipreading Dataset.” *2022 12th International Conference on Computer and Knowledge Engineering (ICCKE)*, 2022, 225-230. doi:[10.1109/ICCKE57176.2022.9960105](https://doi.org/10.1109/ICCKE57176.2022.9960105). arXiv:[2304.04068](https://arxiv.org/abs/2304.04068). Prior, same group; word-level baseline cited by the target as [13]. [wiki: arxiv-2304.04068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.04068/article.md)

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
- [`components/M02/viseme-target-training-of-visual-speech-encoders.csv`](../../components/M02/viseme-target-training-of-visual-speech-encoders.csv): M02 topic "viseme-target-training-of-visual-speech-encoders", every candidate paper with its decision (12 slot-filled, 638 pattern match, usual design in 298, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
