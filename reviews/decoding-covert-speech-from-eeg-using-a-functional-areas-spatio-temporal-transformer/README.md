# Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer

Jiang, Ding, Zhang, Teo, Fong, et al. arXiv (eess.SP), 2025; IEEE Journal of Biomedical and Health Informatics, 2026. [arXiv:2504.03762](https://arxiv.org/abs/2504.03762) · [doi:10.1109/JBHI.2026.3653025](https://doi.org/10.1109/JBHI.2026.3653025)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued covert and overt repetition of 5 robot-command words | Cued imagined words |  | ● Standard (Overt and covert blocks alternate.) |
| M02 Teacher signal | Word class labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Leave-one-subject-out pretraining, then per-subject fine-tuning | Per-subject or held-out-subject training |  | ● Standard (Skipped on Track 3 (Supp. G).) |
| M04 Use-time act | Five covert utterances of one word per 10-s trial | One production per trial |  | ● Standard (Repeated silent production per trial, auditory cue, precedes it [@asghari2022persian].) |
| M05 Sensing | 64-channel EEG, 1-40 Hz, 200 Hz | Scalp EEG |  | ● Standard (57 subjects.) |
| M06 Decoding | Region-grouped CNN tokenizer, then transformer | One encoder over all channels |  | ● Standard (Partition from LGGNet [@ding2024lggnet]; temporal-only nearly equal (Table VI).) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set.) |
| M08 Output | One of 5 word labels | Class label |  | ● Standard (Closed set.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued word; written word shown at each utterance | Cued class |  | ● Standard (Visual cue repeats in every trial.) |
| M12 Evaluation | Leave-one-block-out; Track 3 by 5-fold per subject | Per-subject training, held-out released trials | 4 of 8,995 | ● Standard (Omits stronger earlier Track 3 results.) |
| M13 Hardware & limits | Offline; healthy male adults | Offline, healthy participants |  | ● Standard (Authors note the male-only sample.) |

</details>

## Verdict

On the one benchmark it shares with earlier work, five-class Track 3 of the 2020 BCI Competition, FAST's 54.8% (per-subject 5-fold cross-validation over the 350 released trials) [[1]](#ref-1) leads the only earlier result on that split, 48.10% [[2]](#ref-2), but is below earlier per-subject results on fixed held-out trials, 66.93% [[3]](#ref-3) and the 82.6% competition winner [[4]](#ref-4), which use a different split; the 34.7% headline on the 57-subject in-house data has no outside comparator, then or now. The changed decoder (M06) is standard: region-grouped encoders come from the same group's LGGNet [[5]](#ref-5), and the paper's own ablation puts temporal electrodes alone within 0.5 points of the eight-region model<!--calc-->. Multi-utterance trials (M04) are standard, since earlier EEG trials already held repeated silent productions [[6]](#ref-6). Evaluation (M12) is standard in protocol but does not support "outperforms all": Table VII omits stronger Track 3 results, and the in-house lead over TSception [[7]](#ref-7) is not significant. The on-screen word at every utterance leaves a visual contribution to the in-house accuracy open.

## Against the field, component by component

### M06 Decoder: region-grouped tokenizer with a transformer

**Usual approach:** No earlier imagined-speech EEG decoder in the Appendix uses region-specific encoders; one encoder covers all channels. The design is the authors' own: channels are partitioned "similar to LGGNet" (Sec. III-A), their group's 2021 region-grouped EEG model [[5]](#ref-5).

**State of the art:** No outside result on the in-house data (2025); the nearest is TSception, another of the group's 2021 models [[7]](#ref-7), at 31.2% against 34.7% (Table II), a lead the authors themselves call not significant (Sec. VI-A).

Table VI does not credit the partition. Temporal electrodes alone (M=1) give 34.2% after fine-tuning against 34.7% for eight regions, and 27.4% against 26.9% after pretraining, although Supplement F states that the eight-region model beats every ablation in both stages. Verdict: standard.

### M04 Task: five covert utterances per trial

**Usual approach:** Public imagined-speech EEG sets cue one production per trial (Table IV). Repetition has precedent: a 2022 Persian-word study had each decoded word instance hold at least three silent repetitions, cued by sound with eyes closed [[6]](#ref-6).

**State of the art:** No matched result (2025); the closest is the paper's own sweep from one utterance, 28.4%, to five, 34.7% (Table III).

The sweep is useful, but each utterance adds 2 s of input and one more on-screen presentation of the word (Fig. 3), so repetition, length and visual exposure rise together. Verdict: standard.

### M12 Evaluation: the comparisons behind "outperforms all"

**Usual approach:** Four of eight earlier Track 3 decoder studies are confirmed to train per subject and score held-out released trials (Appendix): validation trials [[8]](#ref-8), 5-fold over all 350 trials [[2]](#ref-2), and the test trials [[4]](#ref-4) [[3]](#ref-3).

**State of the art:** 82.6% on the released test trials (2022) [[4]](#ref-4); outside the competition, 66.93% on the same test trials (2024) [[3]](#ref-3). The strongest later per-subject figure is 80.13% on the validation trials (2026) [[9]](#ref-9).

"The FAST model outperformed all other approaches" (Supp. H) holds only against Table VII, which leaves out 66.93%, 59.47% [[8]](#ref-8) and 82.6%. Table VII's EEGNet, 40.6%, is also below two other per-subject Track 3 evaluations, 50.26% on the test trials [[3]](#ref-3) and 58.27% on the validation trials with cropped training [[8]](#ref-8); the splits differ, but the gap suggests the baselines were not tuned for Track 3<!--calc-->. On the in-house data the 3.5-point lead over TSception<!--calc--> carries no significance mark (Table II), beside a subject spread of 10.7 points. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued covert and overt repetition of 5 robot-command words | Cued imagined words | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Leave-one-subject-out pretraining, then per-subject fine-tuning | Per-subject or held-out-subject training | – | standard |
| M04 Use-time action | Five covert utterances of one word per 10-s trial | One production per trial | – | standard |
| M05 Sensors | 64-channel EEG, 1-40 Hz, 200 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Region-grouped CNN tokenizer, then transformer | One encoder over all channels | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 5 word labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued word; written word shown at each utterance | Cued class | – | standard |
| M12 Evaluation | Leave-one-block-out; Track 3 by 5-fold per subject | Per-subject training, held-out released trials (4) | 82.6% on Track 3 test trials (2022) [[4]](#ref-4) | standard |
| M13 Device and cost | Offline; healthy male adults | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- Visual confound: the written word is shown at each of the five utterance onsets (Fig. 3 caption). "Visual information does not contribute to decoding performance" (Sec. VI-B) rests on activation maps; Table VI tests no occipital-only model and no cue-matched control.
- Inconsistency: Supplement F says the eight-region model beats all ablations in both stages; Table VI shows the temporal-only model ahead after pretraining. FAST's pretraining spread is 6.9 in Tables II and VI and 6.3 in Tables III and V [[1]](#ref-1).
- Data scale: Table IV sets 1,000 repetitions per subject against 350 competition trials, but the 1,000 are utterances over overt and covert blocks; covert trials per subject number 100<!--calc-->, and Sec. VII says "1000 utterances per word" [[1]](#ref-1).
- The in-house dataset has no availability statement (Sec. I-VII) [[1]](#ref-1).

## What the field needs next

- M06: the same network with one all-channel encoder and with shuffled region assignments, at matched parameters and over several seeds.
- M04: cue the word once, or by sound as in [[6]](#ref-6), so that repetition count is separated from visual exposure; report an occipital-only decoder.
- M12: Track 3 scores on the released test trials against 82.6% [[4]](#ref-4); release of the in-house data.

## Questions for the authors

- How many training runs stand behind each Table II and Table VII value?
- How many subjects exceed chance individually?
- Were the baselines' hyperparameters tuned for Track 3?
- Will the 57-subject dataset be released?

## Appendix: literature search

- Shared setting and window: imagined, covert or inner speech decoders from scalp EEG; prior = first public before 2024-10; [concurrent] 2024-10 to 2025-10; [later] after 2025-10.
- M12, bci2020-imagined-speech-benchmark (topic table, appended). Inclusion rule: decoder studies reporting five-class results on the 2020 International BCI Competition Track 3 data plus the organisers' review, versions merged, labelled by the trials scored and the subject scope of training. Counts: 6,960 unique studies slot-filled; 16 unique studies by pattern match in the table; 28 candidates decided, 8 prior decoder studies. Usual design: per-subject training scored on held-out released trials, 4 of 8 (confirmed, each labelled); Shah et al. 2024 states 10-fold cross-validation without subject scope (73%) [[10]](#ref-10); Ko et al. 2022 (70.19%) [[11]](#ref-11), Li et al. 2024 (69.00%) [[12]](#ref-12) and Zheng et al. 2023 (58.51%) [[13]](#ref-13) carry values from a later comparison table [[9]](#ref-9) without a stated protocol. Read: [[8]](#ref-8), [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3). Known-item recall: 0.33 in the topic table; 0.5 (2 of 4) for this review's seeds.
- M06, imagined-speech-eeg-self-attention-decoder (topic table, appended). Inclusion rule: closed-set imagined, covert or inner speech decoders from scalp EEG; design compared: region-specific encoders fused across regions versus one encoder over all channels; precedents from any EEG task count. Counts: 7,345 unique studies slot-filled; 167 unique studies by pattern match in the table. Region-grouping keyword matches over the whole collection: 6 unique studies, each labelled; none is an earlier imagined-speech EEG decoder. Deciding prior: [[5]](#ref-5) (cited by the target). Known-item recall: 1.0 in the topic table; 1.0 (2 of 2) for this review's seeds.
- M04, imagined-speech-test-trial-averaging (topic table, appended). Inclusion rule: imagined, covert or inner speech decoders from EEG or MEG, labelled by whether one input trial holds one production or several repetitions of the same item. Counts: 5,595 unique studies slot-filled; 68 unique studies by pattern match. Read: [[6]](#ref-6). Known-item recall: 1.0 in the topic table; 0.5 (1 of 2) for this review's seeds.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint (eess.SP)*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Target. arXiv v1 (2 April 2025). Later version, retitled "Decoding Covert Speech From EEG by Functional Areas Spatio-Temporal Transformer": IEEE Journal of Biomedical and Health Informatics 30(6):4974-4984, 2026, doi:10.1109/JBHI.2026.3653025. [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; per-subject 5-fold over all released Track 3 trials; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
3. <a id="ref-3"></a>Rousis, G., Kalaganis, F. P., Nikolopoulos, S., Kompatsiaris, I., Petrantonakis, P. C. “Combining EEGNet with SPDNet Towards an End-To-End Architecture for Imagined Speech Decoding.” *2024 32nd European Signal Processing Conference (EUSIPCO)*, 2024, 1531-1535. doi:[10.23919/EUSIPCO63174.2024.10715364](https://doi.org/10.23919/EUSIPCO63174.2024.10715364). Prior; per-subject Track 3 result on the released test trials.
4. <a id="ref-4"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; organisers' review; Track 3 entries scored on the released test trials. [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
5. <a id="ref-5"></a>Ding, Y., Robinson, N., Tong, C., Zeng, Q., Guan, C. “LGGNet: Learning From Local-Global-Graph Representations for Brain-Computer Interface.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(7), 9773-9786. doi:[10.1109/TNNLS.2023.3236635](https://doi.org/10.1109/TNNLS.2023.3236635). arXiv:[2105.02786](https://arxiv.org/abs/2105.02786). Prior, same group; region-grouped EEG encoder for non-speech tasks; cited by the target as the source of its partition.
6. <a id="ref-6"></a>Asghari Bejestani, M. R., Mohammad Khani, G. R., Nafisi, V. R., Darakeh, F. “EEG-Based Multiword Imagined Speech Classification for Persian Words.” *BioMed Research International*, 2022, 2022, 8333084. doi:[10.1155/2022/8333084](https://doi.org/10.1155/2022/8333084). Prior; several silent repetitions of the cued word per EEG trial. [wiki: pmc-8791746-persian](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8791746-persian/article.md)
7. <a id="ref-7"></a>Ding, Y., Robinson, N., Zhang, S., Zeng, Q., Guan, C. “TSception: Capturing Temporal Dynamics and Spatial Asymmetry From EEG for Emotion Recognition.” *IEEE Transactions on Affective Computing*, 2023, 14(3), 2238-2250. doi:[10.1109/TAFFC.2022.3169001](https://doi.org/10.1109/TAFFC.2022.3169001). arXiv:[2104.02935](https://arxiv.org/abs/2104.02935). Prior, same group; the target's strongest baseline.
8. <a id="ref-8"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2012.03632](https://doi.org/10.48550/arXiv.2012.03632). arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; per-subject five-class Track 3 result on the released validation trials. [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
9. <a id="ref-9"></a>Shalhoub, F., Al Mawla, M., Chaccour, K., López-Espejo, I., Fares, H. “EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture.” *arXiv preprint (cs.SD)*, 2026. doi:[10.48550/arXiv.2607.03844](https://doi.org/10.48550/arXiv.2607.03844). arXiv:[2607.03844](https://arxiv.org/abs/2607.03844). Later; Track 3 scored on the released validation trials. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture) [wiki: arxiv-2607-03844-cnnsnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-03844-cnnsnn/article.md) [wiki: arxiv-2607.03844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.03844/article.md) [wiki: arxiv-2607.03844-cnnsnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.03844-cnnsnn/article.md)
10. <a id="ref-10"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Prior; 10-fold cross-validation on Track 3, subject scope not stated. [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
11. <a id="ref-11"></a>Ko, W., Jeon, E., Suk, H. “Spectro-Spatio-Temporal EEG Representation Learning for Imagined Speech Recognition.” *Pattern Recognition (ACPR 2021), Lecture Notes in Computer Science*, 2022, 335-346. doi:[10.1007/978-3-031-02444-3_25](https://doi.org/10.1007/978-3-031-02444-3_25). Prior; Track 3 accuracy as tabulated by a later study.
12. <a id="ref-12"></a>Li, A., Wang, Z., Zhao, X., Xu, T., Zhou, T., Hu, H. “Enhancing Word-Level Imagined Speech BCI Through Heterogeneous Transfer Learning.” *2024 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2024, 1-4. doi:[10.1109/EMBC53108.2024.10782407](https://doi.org/10.1109/EMBC53108.2024.10782407). Prior; Track 3 accuracy as tabulated by a later study.
13. <a id="ref-13"></a>Zheng, X., Ling, B. W., Zheng, S., Li, C. “Supervised categorized principal component analysis for imagined speech classification via applying singular value decomposition on a symmetry matrix.” *Biomedical Signal Processing and Control*, 2023, 86, 105324. doi:[10.1016/j.bspc.2023.105324](https://doi.org/10.1016/j.bspc.2023.105324). Prior; Track 3 accuracy as tabulated by a later study.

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
- [`components/M04/imagined-speech-test-trial-averaging.csv`](../../components/M04/imagined-speech-test-trial-averaging.csv): M04 topic "imagined-speech-test-trial-averaging", every candidate paper with its decision (5595 slot-filled, 68 pattern match, usual design in 9, 1 read in full)
- [`components/M06/imagined-speech-eeg-self-attention-decoder.csv`](../../components/M06/imagined-speech-eeg-self-attention-decoder.csv): M06 topic "imagined-speech-eeg-self-attention-decoder", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 22, 5 read in full)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
