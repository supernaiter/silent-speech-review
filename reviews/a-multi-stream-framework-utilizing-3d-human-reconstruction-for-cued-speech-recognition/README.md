# A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition

Papadimitriou, Potamianos. Interspeech 2025, pp. 4543-4547. [doi:10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | French, British and Mandarin cued sentences | Cued speech sentences |  | ● Standard (Three existing corpora; no new recordings.) |
| M02 Teacher signal | Phoneme sequences only | Phoneme labels |  | ● Standard (No frame-level labels; same as the CTC-based priors.) |
| M03 Train / calibrate | CTC plus short-term CTC and KL losses | HMM or one final-layer loss | 10 of 15 | ▲ Ahead (Carries most of the matched French lead: 19.25% with CTC alone, 8.35% with both auxiliary losses; nearest earlier designs are CMML and FedCSR auxiliary CTC terms.) |
| M04 Use-time act | Recorded cuers | Recorded cuers |  | ● Standard (Single cuer for French and British, four cuers for Mandarin.) |
| M05 Sensing | RGB video | RGB video |  | ● Standard (No extra sensor; pose is estimated from the video.) |
| M06 Decoding | Upper-body crop; pose graph with joint rotations | Segmented hand and lip regions | 15 of 15 | ▲ Ahead (Ahead by design; the crop is never compared with a region-cropped model, and the pose stream adds 0.75 to 2.25 points.) |
| M07 Runtime aids | No lexicon or language model | No lexicon or language model |  | ● Standard (Phoneme output decoded without language knowledge.) |
| M08 Output | Phoneme sequence | Phoneme sequence |  | ● Standard (No word or sentence output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline recognition study.) |
| M10 Correction | None | None |  | – Not applicable (Offline recognition study.) |
| M11 Eval reference | Corpus transcriptions | Corpus transcriptions |  | ● Standard (Labels as distributed with each corpus.) |
| M12 Evaluation | Mandarin split over videos, sentence overlap not stated; runs not stated | Sentence-disjoint Mandarin split | 2 of 3 | ✕ Not reported (Split disjointness and runs not stated; the first held-out-cuer claim is preceded by FedCSR (32.6%), which the paper beats at 28.63%.) |
| M13 Hardware & limits | Two pose extractors per frame; cost not given | Not reported |  | ✕ Not reported (No latency or per-frame cost for the two pose extractors.) |

</details>

## Verdict

On the French CSF22 test set (108 sentences, one cuer) the paper's 8.35% phoneme error rate (PER) [[1]](#ref-1) was a new best against 22.5% for the best earlier system on the same sentences [[2]](#ref-2)<!--calc-->, and it is still the lowest among the works compared (Appendix), below the authors' [concurrent] Conformer system at 11.25% [[3]](#ref-3). The lead comes from the training objective (M03): a short-term CTC loss plus a KL term, carried over from sign-language recognition [[4]](#ref-4), takes the fused system from 19.25% to 8.35% (Table 1); earlier cued speech systems added CTC or distillation terms on other representations [[5]](#ref-5), [[6]](#ref-6), but none of the 15 used this pair (Appendix). Whole upper-body input and joint rotations in the pose stream (M06) are ahead by design, absent from all 15 (Appendix), but the crop is never compared with a region-cropped model and the pose stream adds only 0.75 to 2.25 points (Sec. 4). The British and Mandarin leads are not matched (M12): British uses another split than the priors, and the Mandarin multi-cuer split is over videos with sentence overlap not stated. The cuer-independent 28.63% is called "the first such result in the literature", yet FedCSR, which the paper cites, reported 32.6% with each cuer held out [[6]](#ref-6); the target is lower, against a federated system.

## Against the field, component by component

### M03 Training: auxiliary CTC and consistency losses

**Usual approach:** Of the 15 earlier recognisers, 10 train HMMs (6) or one final-layer sequence loss (4) [[7]](#ref-7), [[2]](#ref-2); one distils from an audio teacher [[8]](#ref-8); two add CTC or distillation terms on non-output representations of a linguistic branch, CMML's hybrid CTC [[5]](#ref-5) and FedCSR's [[6]](#ref-6), the nearest designs; none puts CTC on short-term temporal-convolution posteriors with a KL term to the long-term ones (Appendix).

**State of the art:** this paper (2025), 8.35% PER on CSF22; best earlier 22.5%, CTC only (2023) [[2]](#ref-2)<!--calc-->.

With the final CTC alone the fused system reaches 19.25%, 3.25 points below the best earlier result<!--calc-->; the short-term CTC gives 11.58% and the KL term 8.35% (Table 1), 57% relative<!--calc-->. On the RGB stream alone the [concurrent] companion paper repeats the pattern with a Conformer, 22.94% to 12.40% [[3]](#ref-3). The design comes from sign-language recognition [[4]](#ref-4), as the authors say. Verdict: ahead on result; it carries most of the 14.15-point matched lead<!--calc-->, far outside the ±1.8 interval of the comparator [[2]](#ref-2). Repetition is one French ablation plus the companion paper's RGB-stream replication; runs are not stated.

### M06 Processing: whole upper-body input and rotation-aware pose stream

**Usual approach:** All 15 earlier recognisers, and all 9 that decode phonemes from hand and lips together, read segmented regions: crops [[8]](#ref-8), [[9]](#ref-9), contours or markers, or landmarks [[7]](#ref-7); 3 use pose coordinates, none joint rotations (Appendix). The paper crops the upper body for a ResNet18 stream and builds a pose graph from MediaPipe positions, PIXIE rotations and 50 face parameters (Sec. 2.1-2.2).

**State of the art:** this paper (2025), 8.35% PER on CSF22; the [concurrent] same-group system with whole-frame input and coordinates only, 11.25% [[3]](#ref-3).

Rotations together with face parameters help the pose stream: 18.60% with positions alone, 12.80% with all features (Table 1); the [concurrent] coordinate-only stream also scores 18.60% [[3]](#ref-3). Table 1 has no positions-plus-rotations row, so rotations are not isolated. At system level the gain is small: appearance alone gives 9.10% on French, and fusion subtracts 0.75, 0.97 and 2.25 points (Sec. 4). The claimed "advantage of a holistic approach over region-specific processing" (Sec. 4) rests on other papers' systems, not on a region-cropped model with this backbone. Verdict: ahead by design (0 of 15, Appendix); the benefit of the crop is not shown.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | French, British and Mandarin cued sentences | Cued speech sentences | – | standard |
| M02 Training-only supervision | Phoneme sequences only | Phoneme labels | – | standard |
| M03 Training and adaptation | CTC plus short-term CTC and KL losses | HMM or one final-layer loss (10) | 8.35% PER, CSF22 [[1]](#ref-1) | ahead |
| M04 Use-time action | Recorded cuers | Recorded cuers | – | standard |
| M05 Sensors | RGB video | RGB video | – | standard |
| M06 Processing and decoding | Upper-body crop; pose graph with joint rotations | Segmented hand and lip regions (15) | 8.35% PER, CSF22 [[1]](#ref-1) | ahead |
| M07 Lexicon and LM | No lexicon or language model | No lexicon or language model | – | standard |
| M08 Output | Phoneme sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcriptions | Corpus transcriptions | – | standard |
| M12 Evaluation | Mandarin split over videos, sentence overlap not stated; runs not stated | Sentence-disjoint Mandarin split (2) | 14.8% CER multi-cuer, 32.6% held-out cuers [[6]](#ref-6) | not reported |
| M13 Device and cost | Two pose extractors per frame; cost not given | Not reported | – | not reported |

## Where the claims outrun the evidence

- **French column of Table 2**: no CSF22 row gives 20.7% or 25.8%. The nearest to 20.7% is a shuffled CSF18 split (79.2% accuracy) that its authors call biased [[7]](#ref-7) (Sec. 3.4); 25.8% equals Wang et al.'s CSF18 JLF3, 74.2% [[8]](#ref-8) (Table 1). The best CSF22 row without lexicon, language model or oracle selection is 77.5%, 22.5% PER [[2]](#ref-2) (Table 1)<!--calc-->, so the matched lead is 14.15, not 12.35 points<!--calc-->.
- **"Student CTC" 28.6% for British** (Table 2): that row is 68.6% accuracy; 71.4% is the distilled cos+CTC model, on an 80/10/10 split [[8]](#ref-8) (Table 2).
- **Mandarin multi-cuer lead** (Table 3): 3.50% against 14.8% from a sentence-disjoint split [[6]](#ref-6); EcoCued's 22.2% [[9]](#ref-9) is missing though cited.
- **"Outperforms state-of-the-art methods across three benchmark datasets"** (Sec. 5): matched for French only.
- The authors attribute the spread across languages to dataset size (Sec. 4).

## What the field needs next

- M06: a lip-and-hand crop model with the same backbone and losses on CSF22.
- M03: the auxiliary losses added to a region-based recogniser such as [[2]](#ref-2), with repeated runs.
- M12: Mandarin results on a sentence-disjoint split and on held-out cuers under FedCSR's protocol [[6]](#ref-6).

## Questions for the authors

- Are a sentence's four recordings kept in one fold of the Mandarin multi-cuer split?
- Where do the French 20.7% and 25.8% and the British 28.6% in Table 2 come from?
- What does a skeleton stream with positions and rotations but no face parameters score?
- How many runs stand behind each cell, and what does "reduced by a factor of 0.5 per iteration" (Sec. 3) mean?

## Appendix: literature search

**Population (all topics).** Automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables or words) first public before 2025-02: 165 candidates (keyword matches in 44 unique studies, main text, plus 103 further entries naming cued speech in the main text), each given an include or exclude decision; 15 unique prior systems included (24 entries counting versions), 9 of them decoding phonemes or sentences from hand and lips together; a 2011 book chapter restating the Heracleous et al. marker-based HMM experiments is treated as a report of that system. Cue synthesis, perception and neuroimaging studies, segmentation without recognition and system definitions are excluded; first public within six months of 2025-08 is concurrent. References of the target without source text, excluded from the count: Heracleous et al. 2010 and 2012, Liu et al. 2018 (ICASSP) and 2019 (EUSIPCO), and the authors' own 2021 EUSIPCO and UAHCI systems; the target describes all of them as segmenting hand and mouth regions, with joint coordinates at most (Sec. 1), so the zero counts below stand. Concurrent: the same group's Conformer system [[3]](#ref-3) and three systems on a different Mandarin corpus. CSF22 results among prior and concurrent systems: 22.5% PER from 77.5% phone accuracy [[2]](#ref-2) and 11.25% [[3]](#ref-3). Known-item recall 1.0 (8 of 8 cited recognisers found).

**M03 / cued-speech-auxiliary-alignment-losses.** Inclusion rule: the 15 prior systems, classified by training objective: HMM training; one sequence loss on the final layer; final-layer CTC plus distillation from an audio teacher; extra CTC or distillation terms on non-output representations; segment classifiers; CTC on short-term temporal-convolution posteriors with a KL term to the long-term posteriors. Counts: slot-filled 1,526 unique studies; keyword matches 44 unique studies (main text). Usual design (confirmed): HMM training 6 and single final-layer sequence loss 4 (10 of 15); audio-teacher distillation 1; extra CTC or distillation on non-output representations 2 (CMML, FedCSR); segment classifiers 2; short-term CTC with KL to long-term posteriors 0 of 15 (0 of 9 hand-and-lip recognisers). Closest design outside cued speech: the visual alignment constraint for sign-language recognition [[4]](#ref-4). Read: [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0.

**M06 / cued-speech-visual-input-region.** Inclusion rule: the 15 prior systems, classified by the visual region their streams read: lip contours or marker parameters; lip and/or hand crops; landmark coordinates of hand and lips or face; the whole upper-body frame without segmentation. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text). Usual design (confirmed): segmented regions 15 of 15 (crops 8, contour or marker parameters 4, landmark coordinates 3), 9 of 9 hand-and-lip recognisers; whole upper-body frame 0. Read: [[7]](#ref-7), [[2]](#ref-2), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8). Known-item recall 1.0.

**M06 / cued-speech-pose-feature-representation.** Inclusion rule: the 15 prior systems, classified by pose representation: none (hand position alone does not count); landmark coordinates; joint-rotation parameters. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text). Usual design (confirmed): no multi-joint pose features 12 of 15; landmark coordinates 3 (2 of 9 hand-and-lip recognisers); joint rotations 0. Read: [[7]](#ref-7), [[2]](#ref-2). Known-item recall 1.0.

**M12 / cued-speech-mandarin-split-protocol.** Inclusion rule: prior systems evaluated on the Mandarin four-cuer corpus (1,000 sentences, 4,000 videos), classified by whether the split keeps sentences disjoint and whether held-out cuers are tested. Counts: slot-filled 6,960 unique studies; keyword matches 44 unique studies (main text); 3 systems on this corpus. Usual design (confirmed): sentence-disjoint split stated 2 of 3 (EcoCued, FedCSR); CMML splits 3,200/800 items without a statement on repeated sentences; held-out-cuer test 1 of 3. Read: [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Papadimitriou, K., Potamianos, G. “A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition.” *Interspeech 2025*, 2025, 4543-4547. doi:[10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195). [wiki: isca-papadimitriou25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou25_interspeech/article.md)
2. <a id="ref-2"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech 2023*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md) [wiki: isca-sankar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23_interspeech/article.md)
3. <a id="ref-3"></a>Papadimitriou, K., Potamianos, G. “Conformer-Based Multi-Modal Learning for Cued Speech Recognition from Videos.” *33rd European Signal Processing Conference (EUSIPCO 2025)*, 2025, 775-779. doi:[10.23919/EUSIPCO63237.2025.11226352](https://doi.org/10.23919/EUSIPCO63237.2025.11226352). [concurrent]
4. <a id="ref-4"></a>Min, Y., Hao, A., Chai, X., Chen, X. “Visual Alignment Constraint for Continuous Sign Language Recognition.” *IEEE/CVF International Conference on Computer Vision (ICCV 2021)*, 2021, 11522-11531. doi:[10.1109/ICCV48922.2021.01134](https://doi.org/10.1109/ICCV48922.2021.01134).
5. <a id="ref-5"></a>Liu, L., Liu, L. “Cross-Modal Mutual Learning for Cued Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271). arXiv:[2212.01083](https://arxiv.org/abs/2212.01083). [wiki: arxiv-2212.01083-cmlcsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.01083-cmlcsr/article.md)
6. <a id="ref-6"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
7. <a id="ref-7"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
8. <a id="ref-8"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
9. <a id="ref-9"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)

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
- [`components/M03/cued-speech-auxiliary-alignment-losses.csv`](../../components/M03/cued-speech-auxiliary-alignment-losses.csv): M03 topic "cued-speech-auxiliary-alignment-losses", every candidate paper with its decision (1526 slot-filled, 44 pattern match, usual design in 13, 5 read in full)
- [`components/M06/cued-speech-pose-feature-representation.csv`](../../components/M06/cued-speech-pose-feature-representation.csv): M06 topic "cued-speech-pose-feature-representation", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 12, 3 read in full)
- [`components/M06/cued-speech-visual-input-region.csv`](../../components/M06/cued-speech-visual-input-region.csv): M06 topic "cued-speech-visual-input-region", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 15, 6 read in full)
- [`components/M12/cued-speech-mandarin-split-protocol.csv`](../../components/M12/cued-speech-mandarin-split-protocol.csv): M12 topic "cued-speech-mandarin-split-protocol", every candidate paper with its decision (6960 slot-filled, 44 pattern match, usual design in 3, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
