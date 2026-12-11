# Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer

Jiang, Ding, Zhang, Teo, Fong, et al. arXiv (eess.SP), 2025; IEEE Journal of Biomedical and Health Informatics, 2026. [arXiv:2504.03762](https://arxiv.org/abs/2504.03762) · [doi:10.1109/JBHI.2026.3653025](https://doi.org/10.1109/JBHI.2026.3653025)

## Verdict

On the one benchmark it shares with earlier work, five-class Track 3 of the 2020 BCI Competition, FAST's 54.8% (per-subject 5-fold cross-validation) [[1]](#ref-1) was below the best earlier per-subject result on held-out released trials, 59.47% [[2]](#ref-2), and far below the 82.6% competition winner on the test trials [[3]](#ref-3), though above the 48.10% it cites [[4]](#ref-4); the 34.7% headline on the 57-subject in-house data has no outside comparator, then or now. The changed decoder (M06) is standard: region-grouped encoders come from the same group's LGGNet [[5]](#ref-5), and the paper's own ablation puts temporal electrodes alone within 0.5 points of the eight-region model<!--calc-->. Multi-utterance trials (M04) are standard, since earlier EEG trials already held repeated silent productions [[6]](#ref-6). Evaluation (M12) is standard in protocol but does not support "outperforms all": Table VII omits stronger Track 3 results, and on the in-house data the lead over TSception [[7]](#ref-7) is not significant. The on-screen word at every utterance leaves a visual contribution to the in-house accuracy open.

## Against the field, component by component

### M06 Decoder: region-grouped tokenizer with a transformer

**Usual approach:** Earlier imagined-speech EEG decoders run one encoder over all channels; none found by the region-grouping search uses region-specific encoders (Appendix). The design is the authors' own: channels are partitioned "similar to LGGNet" (Sec. III-A), their group's 2021 region-grouped EEG model [[5]](#ref-5).

**State of the art:** In-house data only (2025): FAST 34.7% against 31.2% for TSception, another of the group's 2021 models [[7]](#ref-7), after fine-tuning (Table II); the authors state that FAST is not significantly better than TSception there (Sec. VI-A).

Table VI does not credit the partition. Temporal electrodes alone (M=1) give 34.2% after fine-tuning against 34.7% for eight regions, and 27.4% against 26.9% after pretraining, although Supplement F states that the eight-region model beats every ablation in both stages. The "functional areas" idea is not shown to carry the gain. Verdict: standard.

### M04 Task: five covert utterances per trial

**Usual approach:** Public imagined-speech EEG sets cue one production per trial (Table IV). Repetition within a trial has precedent: a 2022 Persian-word study asked for at least three silent repetitions per trial [[6]](#ref-6).

**State of the art:** No matched result (2025); the closest is the paper's own sweep from one utterance, 28.4%, to five, 34.7% (Table III).

The sweep is useful, but each utterance adds 2 s of input and one more on-screen presentation of the word (Fig. 3), so repetition, length and visual exposure rise together. Verdict: standard.

### M12 Evaluation: the comparisons behind "outperforms all"

**Usual approach:** Three of four earlier Track 3 decoder studies train per subject and score held-out released trials (Appendix): validation trials [[2]](#ref-2), 5-fold over all 350 trials [[4]](#ref-4), and the test trials [[3]](#ref-3).

**State of the art:** 82.6% on the released test trials (2022) [[3]](#ref-3); outside the competition, 59.47% on the validation trials (2020) [[2]](#ref-2). A later study scored once on the test trials reports 31.3% (2026) [[8]](#ref-8): cross-validated and test-trial numbers here are not interchangeable.

"The FAST model outperformed all other approaches" (Supp. H) holds only against Table VII, which leaves out 59.47% and 82.6%. The baselines are weaker than their sources: Table VII gives EEGNet 40.6%, while Lee et al. report 58.27% for EEGNet on the same data [[2]](#ref-2), 17.67 points higher<!--calc-->. On the in-house data the 3.5-point lead over TSception<!--calc--> carries no significance mark (Table II), beside a subject spread of 10.7 points. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued covert and overt repetition of 5 robot-command words | Cued imagined words | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Leave-one-subject-out pretraining, then per-subject fine-tuning | Per-subject or held-out-subject training | – | standard |
| M04 Use-time action | Five covert utterances of one word per 10-s trial | One production per trial | – | standard |
| M05 Sensors | 64-channel EEG, 1-40 Hz, 200 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Region-grouped CNN tokenizer, then transformer | One encoder over all channels | 34.7% in-house; 54.8% Track 3 cross-validated (this paper) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 5 word labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued word; written word shown at each utterance | Cued class | – | standard |
| M12 Evaluation | Leave-one-block-out; Track 3 by 5-fold per subject | Per-subject training, held-out released trials (3) | 82.6% on Track 3 test trials (2022) [[3]](#ref-3) | standard |
| M13 Device and cost | Offline; healthy male adults | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- Visual confound: the written word is shown at each of the five utterance onsets (Fig. 3 caption). "Visual information does not contribute to decoding performance" (Sec. VI-B) rests on activation maps; Table VI tests no occipital-only model and no cue-matched control.
- Inconsistency: Supplement F says the eight-region model beats all ablations in both stages; Table VI shows the temporal-only model ahead after pretraining. FAST's pretraining spread is 6.9 in Tables II and VI and 6.3 in Tables III and V [[1]](#ref-1).
- Data scale: Table IV sets 1,000 repetitions per subject against 350 competition trials, but the 1,000 are utterances over overt and covert blocks; covert trials per subject number 100<!--calc-->, and Sec. VII says "1000 utterances per word" [[1]](#ref-1).
- The in-house dataset has no availability statement (Sec. I-VII), and the released code covers only Track 3 [[1]](#ref-1).

## What the field needs next

- M06: the same network with one all-channel encoder and with shuffled region assignments, at matched parameters and over several seeds.
- M04: cue the word once, or by sound, so that repetition count is separated from visual exposure; report an occipital-only decoder.
- M12: Track 3 scores on the released test trials against 82.6% [[3]](#ref-3); release of the in-house data.

## Questions for the authors

- How many training runs stand behind each Table II and Table VII value?
- How many subjects exceed chance individually?
- Were baselines tuned for Track 3, and why does EEGNet fall below the value Lee et al. report?
- Will the 57-subject dataset be released?

## Appendix: literature search

- Shared setting and window: imagined, covert or inner speech decoders from scalp EEG; prior = first public before 2024-10; [concurrent] 2024-10 to 2025-10; [later] after 2025-10.
- M12, bci2020-imagined-speech-benchmark (topic table, appended). Inclusion rule: decoder studies reporting five-class results on the 2020 International BCI Competition Track 3 data plus the organisers' review, versions merged, labelled by the trials scored and the subject scope of training. Counts: 6,960 unique studies slot-filled; 16 unique studies by pattern match in the table; 24 candidates decided, 4 prior decoder studies. Usual design: per-subject training scored on held-out released trials, 3 of 4 (confirmed, each labelled); the fourth (Shah et al. 2024) states 10-fold cross-validation without subject scope. Read: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3), [[8]](#ref-8). Known-item recall: 0.33 in the topic table; 0.5 (2 of 4) for this review's seeds.
- M06, imagined-speech-eeg-self-attention-decoder (topic table, appended). Inclusion rule: closed-set imagined, covert or inner speech decoders from scalp EEG; design compared: region-specific encoders fused across regions versus one encoder over all channels; precedents from any EEG task count. Counts: 7,345 unique studies slot-filled; 167 unique studies by pattern match in the table. Region-grouping keyword matches over the whole collection: 6 unique studies, each labelled; none is an earlier imagined-speech EEG decoder. Deciding prior: [[5]](#ref-5) (cited by the target). Known-item recall: 1.0 in the topic table; 1.0 (2 of 2) for this review's seeds.
- M04, imagined-speech-test-trial-averaging (topic table, appended). Inclusion rule: imagined, covert or inner speech decoders from EEG or MEG, labelled by whether one input trial holds one production or several repetitions of the same item. Counts: 5,595 unique studies slot-filled; 68 unique studies by pattern match. Read: [[6]](#ref-6). Known-item recall: 1.0 in the topic table; 0.5 (1 of 2) for this review's seeds.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer.bib](decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer.bib).

1. <a id="ref-1"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint (eess.SP)*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Target. arXiv v1 (2 April 2025). Later version: IEEE Journal of Biomedical and Health Informatics 30(6):4974-4984, 2026, doi:10.1109/JBHI.2026.3653025. [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
2. <a id="ref-2"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2012.03632](https://doi.org/10.48550/arXiv.2012.03632). arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; per-subject five-class Track 3 result on the released validation trials. [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
3. <a id="ref-3"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; organisers' review; Track 3 entries scored on the released test trials. [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
4. <a id="ref-4"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; per-subject 5-fold over all released Track 3 trials; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
5. <a id="ref-5"></a>Ding, Y., Robinson, N., Tong, C., Zeng, Q., Guan, C. “LGGNet: Learning From Local-Global-Graph Representations for Brain-Computer Interface.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(7), 9773-9786. doi:[10.1109/TNNLS.2023.3236635](https://doi.org/10.1109/TNNLS.2023.3236635). arXiv:[2105.02786](https://arxiv.org/abs/2105.02786). Prior, same group; region-grouped EEG encoder for non-speech tasks; cited by the target as the source of its partition.
6. <a id="ref-6"></a>Asghari Bejestani, M. R., Mohammad Khani, G. R., Nafisi, V. R., Darakeh, F. “EEG-Based Multiword Imagined Speech Classification for Persian Words.” *BioMed Research International*, 2022, 2022, 8333084. doi:[10.1155/2022/8333084](https://doi.org/10.1155/2022/8333084). Prior; several silent repetitions of the cued word per EEG trial. [wiki: pmc-8791746-persian](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8791746-persian/article.md)
7. <a id="ref-7"></a>Ding, Y., Robinson, N., Zhang, S., Zeng, Q., Guan, C. “TSception: Capturing Temporal Dynamics and Spatial Asymmetry From EEG for Emotion Recognition.” *IEEE Transactions on Affective Computing*, 2023, 14(3), 2238-2250. doi:[10.1109/TAFFC.2022.3169001](https://doi.org/10.1109/TAFFC.2022.3169001). arXiv:[2104.02935](https://arxiv.org/abs/2104.02935). Prior, same group; the target's strongest baseline.
8. <a id="ref-8"></a>Duhair, H. T. M., bin Mat Ibrahim, M., Alsayaydeh, J. A. J., Farid, M. “MDRG: Graph-Riemannian Multi-View Fusion for EEG Imagined Speech Decoding (code and results record).” *Zenodo*, 2026. doi:[10.5281/zenodo.22807204](https://doi.org/10.5281/zenodo.22807204). Later; subject-specific decoders scored once on the released Track 3 test trials. [later] [wiki: zenodo-mdrg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/zenodo-mdrg/article.md) [wiki: zenodo-22807204-mdrg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/zenodo-22807204-mdrg/article.md)
