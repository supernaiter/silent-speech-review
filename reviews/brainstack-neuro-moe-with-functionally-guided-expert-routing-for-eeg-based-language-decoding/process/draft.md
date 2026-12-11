# BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding

Ziyi Zhao, Jinzhao Zhou, Xiaowei Jiang, Beining Cao, Wenhao Ma, Yang Shen, Ren Li, Yu-kai Wang, Chin-Teng Lin. arXiv preprint, 2026. [arXiv:2601.21148](https://arxiv.org/abs/2601.21148)

## Verdict

At first public (January 2026) the paper's 41.87% mean accuracy on 24 silently repeated words over 10 subjects (chance 1 in 24) [[1]](#ref-1) had no earlier result to stand against, because its dataset is new and unreleased, and none has appeared since (Appendix); on the same held-out sessions it leads TCNet, the best earlier architecture the authors re-ran, at 29.50%, and its own uncited CTNet global expert [[2]](#ref-2) alone at 35.50%. Both changed components are standard: region-partitioned experts, which a covert-speech EEG decoder had ten months earlier [[3]](#ref-3), and distillation from the global expert to the regional experts, used for EEG ensembles since 2022 [[4]](#ref-4). The paper's own ablation undoes its title claim: without distillation the seven regional experts and the gate add 0.19 points over the global expert alone (Table 3), so the gain belongs to the training objective, not to functional modularity. The text also overstates its subject-level wins, and its generalization results are absent from the arXiv version.

## Against the field, component by component

### M06 Decoder: region-partitioned experts with a routing gate

**Usual approach:** 61 of 62 earlier EEG decoders of imagined, inner or silent speech encode all channels with one network (Appendix). BrainStack gives each of seven anatomical regions an EEGNet-style CNN [[5]](#ref-5), adds a CTNet global expert [[2]](#ref-2) and fuses the eight with a softmax gate.

**State of the art:** As of 2026, 41.87% is the best result on SS-EEG, the only study on it (Appendix). The closest region-partitioned covert-speech decoder (2025) reached 34.7% on five phrases over 57 subjects [[3]](#ref-3), a different task.

FAST [[3]](#ref-3) gives each of eight functional areas its own encoder (§IV-A) and finds that fewer regions lower accuracy (Table VI), as BrainStack's five-region variant does (37.19%). EEG2TEXT [[6]](#ref-6) grouped reading-EEG channels into ten regions under a global transformer, raising BLEU-1 from 0.431 to 0.442 (Table 6). BrainStack cites neither. No ablation isolates the gate. The deciding comparison is the paper's own: the global expert alone scores 35.50% and the full system without distillation 35.69% (Table 3); per subject the regional experts help on 4 of 10 subjects and hurt on 6 <!--calc-->. Verdict: standard.

### M03 Training: distillation from the global expert to the regional experts

**Usual approach:** All 62 earlier decoders in the population train on the word labels only (Appendix). BrainStack adds a KL term from the global expert to each regional expert (temperature 4.0) and a warm-up schedule (§3.2).

**State of the art:** As of 2026, the 41.87% on SS-EEG is the best result on this task (Appendix). Intra-ensemble distillation between EEG networks dates from 2022 [[4]](#ref-4), a paper the authors cite.

This component carries the result. Removing distillation costs 6.18 points and removing the warm-up 7.90 points, and the full model beats the global expert on all 10 subjects, by 1.82 to 15.58 points <!--calc-->. The device is not new for EEG [[4]](#ref-4), the evidence is one unreleased dataset, and Table 3 rows carry no seeds or spread (§3.4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Covert repetition of 24 English words shown on screen, 16 sessions per subject | Cued covert speech of a closed word set | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject training on 14 sessions; scheduled multi-objective loss with distillation from the global expert to each regional expert | Training on class labels only, out of 62 prior studies (62) | – | standard |
| M04 Use-time action | Same covert repetition, offline | Cued imagined speech, offline | – | standard |
| M05 Sensors | 128-channel scalp EEG at 1000 Hz with 4 EOG and 2 EMG channels | Scalp EEG | – | standard |
| M06 Processing and decoding | Seven anatomical regions, one compact CNN expert each, a CTNet global expert, softmax routing gate | One encoder over all channels, out of 62 prior studies (61) | – | standard |
| M07 Lexicon and LM | None (closed set of 24 words) | No lexicon | – | standard |
| M08 Output | One of 24 word labels per trial | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued word label | Cue as ground truth | – | standard |
| M12 Evaluation | Within subject, one held-out session per subject, mean accuracy over 10 subjects; baselines re-run by the authors | Within-subject held-out data | – | standard |
| M13 Device and cost | 128-channel wet-electrode laboratory system; 1.06M parameters | Laboratory EEG | – | standard |

## Where the claims outrun the evidence

- **Modularity.** The conclusion credits anatomical modularity (§4); Table 3 credits distillation.
- **Subject-level wins.** "8 out of 10 subjects" (§3.3) is 7 in Table 2: EEGNet leads on S05 (17.70% against 10.13%) and STTransformer on S06 and S08 (35.10% and 31.20%). The homogeneous row differs between Tables 2 and 3 on S04 (23.37% against 26.75%).
- **Baselines.** Most of the +12.37 points over TCNet (§3.3) is the uncited CTNet, not itself a baseline. LaBraM at 18.29% below EEGNet at 28.78% (Table 2) points to an untuned fine-tune.
- **Generalization.** The conclusion cites cross-subject and Thinking Out Loud results (§4) that sit in an appendix the arXiv version does not contain (§3.1).
- **What is decoded.** The word is shown for 1 s before 1.5 s of silent repetition and the decoding window is not stated (§3.1). The authors read the occipital expert's link with accuracy (r = 0.56, 10 subjects) as visual-cortex involvement in silent speech (§3.3); a visual trace of the displayed word explains it as well. The two EMG channels (Table 1) serve no articulation control.
- **Dataset.** "Over 120 hours" from 12 participants (§3.1) counts breaks and two dropped subjects; the 60,000 trials hold about 25 hours of imagery, still more trials than Chisco's 20,043 [[7]](#ref-7) or FAST's 5,700 [[3]](#ref-3) <!--calc-->. It is called publicly available yet unreleased.

## What the field needs next

- **M06:** region experts on random channel groups of equal size, with distillation held fixed.
- **M03:** the global expert alone with the same schedule and self-distillation, and seeds for every ablation row.
- **M04 / M05:** decoding from the display window and from the EMG channels alone, to rule out the shown word and articulation.

## Questions for the authors

- Which window after the cue forms each epoch, and does it overlap the word display?
- Were the Table 2 and Table 3 rows averaged over the three seeds?
- Where does the CTNet global expert come from, and why is it not a baseline?
- How were the baselines, LaBraM in particular, tuned?

## Appendix: literature search

- **M06 eeg-imagined-speech-region-partitioned-experts.** Inclusion rule: scalp-EEG decoders of imagined, inner, covert or silent speech (any output; EEG alone or fused with EMG or fMRI); design compared: channels partitioned by region with one encoder per region before fusion, against one encoder over all channels; channel selection, attention or graph edges inside one encoder, and per-signal or per-feature branches do not count; reviews, data descriptors without a decoder, neural analyses, speaker identification and intracranial recordings excluded; versions merged by title. Window: prior before 2025-07-29, [concurrent] to 2026-07-29. Counts: slot-filled 7,345 unique studies; keyword matches in study summaries 179 unique studies plus 51 further records in the main text; 324 records, 195 included and 129 excluded, merging into 110 studies: 62 prior, 23 [concurrent], 3 [later], 21 dated 2026 without a month, and the target. Usual design among prior studies: one encoder over all channels, 61 of 62 (keyword matches in the main text, reference lists removed); region-partitioned encoders 1 of 62 ([[3]](#ref-3), read at the architecture passage); gate over region experts 0 of 62. Outside the population: [[6]](#ref-6) (read, same design for reading EEG); the same group's earlier EEG spelling decoder (Neural Spelling) uses one CNN over all channels. Search of the collection for the dataset name: the target only. Known-item recall of the region keyword set: 1.0 (3 of 3 known region-partitioned EEG language decoders); recall of target-cited imagined-speech decoders: 1.0 (1 of 1).
- **M03 eeg-imagined-speech-inter-network-distillation.** Inclusion rule: same population and window; design compared: a distillation loss from one network to another against training on labels only; transfer or pretraining without a distillation loss does not count. Counts: as above. Usual design: labels only, 62 of 62 prior studies (keyword matches in the main text); distillation 0 of 62. Read: [[4]](#ref-4) at the abstract (motor imagery, outside the population). Known-item recall: 1.0 (the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding.bib](brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding.bib).

1. <a id="ref-1"></a>Zhao, Z., Zhou, J., Jiang, X., Cao, B., Ma, W., Shen, Y., et al. “BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2601.21148](https://doi.org/10.48550/arXiv.2601.21148). arXiv:[2601.21148](https://arxiv.org/abs/2601.21148). Target. [wiki: arxiv-2601.21148](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.21148/article.md)
2. <a id="ref-2"></a>Zhao, W., Jiang, X., Zhang, B., Xiao, S., Weng, S. “CTNet: a convolutional transformer network for EEG-based motor imagery classification.” *Scientific Reports*, 2024, 14, 20237. doi:[10.1038/s41598-024-71118-7](https://doi.org/10.1038/s41598-024-71118-7). Prior; the architecture of the target's global expert, not cited by the target.
3. <a id="ref-3"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Prior; region-partitioned encoders for covert-speech EEG; not cited by the target. [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
4. <a id="ref-4"></a>Zoumpourlis, G., Patras, I. “Motor Imagery Decoding Using Ensemble Curriculum Learning and Collaborative Training.” *2024 12th International Winter Conference on Brain-Computer Interface (BCI)*, 2024, 1–8. doi:[10.1109/BCI60775.2024.10480476](https://doi.org/10.1109/BCI60775.2024.10480476). arXiv:[2211.11460](https://arxiv.org/abs/2211.11460). Prior; intra-ensemble distillation for EEG; cited by the target (ref. 55).
5. <a id="ref-5"></a>Lawhern, V. J., Solon, A. J., Waytowich, N. R., Gordon, S. M., Hung, C. P., Lance, B. J. “EEGNet: a compact convolutional neural network for EEG-based brain-computer interfaces.” *Journal of Neural Engineering*, 2018, 15(5), 056013. doi:[10.1088/1741-2552/aace8c](https://doi.org/10.1088/1741-2552/aace8c). Prior; template of the target's regional experts; cited by the target (ref. 27).
6. <a id="ref-6"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2405.02165](https://doi.org/10.48550/arXiv.2405.02165). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior; region-grouped encoders with a global transformer for reading EEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
7. <a id="ref-7"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; imagined-sentence EEG corpus with a decoder. [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md)
