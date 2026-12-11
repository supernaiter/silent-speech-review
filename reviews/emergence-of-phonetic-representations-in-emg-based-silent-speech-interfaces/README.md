# Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces

Guillaume Toussaint, Deborah Pereg, Kevin Scheck, Tanja Schultz, Jürgen Schmidhuber, Michael Wand. Interspeech 2026. DOI [10.21437/Interspeech.2026-2499](https://doi.org/10.21437/Interspeech.2026-2499)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent and vocalized reading, one speaker | Reading tasks |  | ● Standard (Unchanged 2020 corpus [@gaddy2020digital].) |
| M02 Teacher signal | Mel regression, phone cross-entropy, or both | Acoustic targets; auxiliary phone loss in a minority |  | ● Standard (Mixed loss from [@gaddy2021improved], credited in §3.) |
| M03 Train / calibrate | Contrastive masked pretraining taken from emg2vec | Training from scratch on the target corpus |  | ● Standard (Pretrained features probe at the level of random initialization (Table 1).) |
| M04 Use-time act | Silent and vocalized EMG, test mode unstated | Silent or covert test |  | ✕ Not reported (Probe test utterances not specified.) |
| M05 Sensing | 8-channel facial surface EMG | Surface EMG |  | ● Standard (Unchanged hardware; one speaker.) |
| M06 Decoding | Linear phone and mel probes per layer across four objectives | No analysis of learned representations against speech units | 86 of 93 | ▲ Ahead (First for EMG decoders; the layer-wise probe itself comes from audio and lip-video work [@belinkov2017analyzing] [@shi2022avhubert].) |
| M07 Runtime aids | No language model | No language model |  | – Not applicable (Probes and synthesis use no lexicon.) |
| M08 Output | Mel spectrogram, vocoder unstated | Audio output |  | ✕ Not reported (Vocoder and recognizer checkpoint not named.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Forced-aligned phones, DTW transfer to silent | Within-corpus splits |  | ● Standard (Probe train and test split not stated.) |
| M12 Evaluation | Probe accuracy and Wav2Vec2 WER, one run each | One run per system |  | ● Standard (Table 1 and Table 2 give different values for the same layer.) |
| M13 Hardware & limits | Laboratory, offline | Laboratory, offline |  | ● Standard (No latency result.) |

</details>

## Verdict

The headline result [[1]](#ref-1) has no earlier EMG counterpart: a linear phone probe reaches at most 84.68% frame accuracy with silence counted and 52.84% without on the Gaddy and Klein corpus [[2]](#ref-2), a measure no earlier EMG decoder reports (Appendix); the corpus's system-level figures, 26.75% against 25.14% silent-EMG synthesis WER under one 10-seed protocol [[3]](#ref-3) [concurrent], come from trained decoders and do not rank a probe. The paper changes one component, the analysis of what an EMG decoder learns (M06), and it is ahead as a first demonstration for EMG: layer-wise phone probing was established for audio [[4]](#ref-4) and lip-video models [[5]](#ref-5), but none of 93 earlier EMG decoder studies probes hidden layers for speech units outside the training objective (Appendix). The main claim holds: synthesis-only features give 43.48% phone accuracy on non-silent frames against 4.24% for random initialization (Table 1). Two secondary conclusions outrun the data: synthesis training beating a phone-trained baseline holds at layers 8 to 11 of Table 2 but reverses at the last layer, in one run against an unvalidated baseline; and the numbers do not rule out an under-converged pretraining run against the claim that contrastive pretraining learns an unrelated space. The probe split, test speaking mode and vocoder are not stated (§2).

## Against the field, component by component

### M06 Processing: probing what an EMG decoder learns

**Usual approach:** 86 of 93 earlier surface-EMG speech decoders never examine learned representations against speech units (Appendix). Most of the other seven score outputs or input features: Gaddy and Klein analyse their phoneme head's confusions [[6]](#ref-6), Hwang et al. score that head under channel removal [[7]](#ref-7), and Tang et al. project a word classifier's features by its own classes [[8]](#ref-8). The paper fits linear phone and mel probes to frozen layers of decoders trained for four objectives.

**State of the art:** the closest probing design (2025) is emg2speech, which fits layer-wise linear maps between self-supervised speech-model layers and EMG power, reaching r = 0.85 [[9]](#ref-9); it probes a speech model, not an EMG decoder, so no shared number exists.

In other signals the method is old: phone probes on every layer of a character-CTC audio recognizer [[4]](#ref-4), per-layer phone clustering of lip-video models [[5]](#ref-5), word classification from frozen layers [[10]](#ref-10). The boundary stays at EMG because phone-like features in models of muscle activity do not follow from acoustic or visual results; the paper supplies that evidence. The repetition behind the verdict is the consistent ordering of objectives across layers 8 to 11 (Table 2). Phone content is linearly readable from models trained on mel targets only (74.57%) or on characters only (80.57%), well above the 38.46% of a random-initialization probe, close to what predicting silence would give<!--calc--> (Table 1). Verdict: ahead (first demonstration for EMG).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent and vocalized reading, one speaker | Reading tasks | – | standard |
| M02 Training-only supervision | Mel regression, phone cross-entropy, or both | Acoustic targets; auxiliary phone loss in a minority | – | standard |
| M03 Training and adaptation | Contrastive masked pretraining taken from emg2vec | Training from scratch on the target corpus | – | standard |
| M04 Use-time action | Silent and vocalized EMG, test mode unstated | Silent or covert test | – | not reported |
| M05 Sensors | 8-channel facial surface EMG | Surface EMG | – | standard |
| M06 Processing and decoding | Linear phone and mel probes per layer across four objectives | No analysis of learned representations against speech units (86) | Layer-wise linear probes of speech-model layers against EMG [[9]](#ref-9) | ahead |
| M07 Lexicon and LM | No language model | No language model | – | not applicable |
| M08 Output | Mel spectrogram, vocoder unstated | Audio output | – | not reported |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Forced-aligned phones, DTW transfer to silent | Within-corpus splits | – | standard |
| M12 Evaluation | Probe accuracy and Wav2Vec2 WER, one run each | One run per system | – | standard |
| M13 Device and cost | Laboratory, offline | Laboratory, offline | – | standard |

## Where the claims outrun the evidence

- The conclusion that synthesis features "yield a better classification accuracy compared to a baseline system trained only on phone prediction" (§4) holds in Table 2 at layers 8 to 11, where EMG-to-speech leads by 1.48 to 4.22 points<!--calc--> but the order reverses at the last layer in both tables (74.54% against 75.23%; 74.57% against 75.35%, and 43.48% against 45.43% without silence). The phone baseline probes below a character model that never saw phones (75.35% against 80.57%), and its own head accuracy is absent from Tables 1 to 3, so it may be under-trained.
- Table 1 and Table 2 give last-layer values up to 0.41 points apart (84.68% against 84.27%)<!--calc-->, the only run spread exposed; it covers the supervised-versus-fine-tuned gap, not the layer gaps above<!--calc-->.
- The CKA claim that fine-tuned models resemble supervised ones (§3) holds for multi-task models (0.949, Fig. 4), not for character recognition (0.495), where the probe gap is largest (80.57% against 76.87%).
- The pretrained setup probes at the level of random initialization (37.56% against 38.46% with silence, 4.45% against 4.24% without, Table 1). The authors give three explanations (§4): unaligned contrastive classes, an unsuitable method, or too little data. A fourth, untested, is an under-converged run at the learning rate of 10^-6 copied from emg2vec [[11]](#ref-11)<!--calc-->. The CKA pattern argues against it, since pretrained features sit closer to every trained model (0.100 to 0.197, Fig. 4) than random features do (0.055 to 0.109), and the recipe helped EMG-to-text (§3). Without the pretraining loss or a shared-initialization statement, the introduction's hedged attribution (§1) stays one reading among four.

## What the field needs next

- M06: probes on disjoint utterances, reported for silent and vocalized EMG, with the majority-class rate.
- M03: contrastive pretraining at several learning rates with its loss curve, probed at each stage.
- M01: the same probes on a multi-speaker corpus, as the authors propose (§4).

## Questions for the authors

- Which utterances train and test the probes, and are test frames from silent or vocalized EMG?
- What phone accuracy does the EMG-to-phones model's own head reach?
- Which vocoder and Wav2Vec2 checkpoint produce and score the probe audio?
- Did the contrastive loss decrease during the 1000 pretraining epochs, and do the pretrained and random setups start from the same weights?

## Appendix: literature search

M06, emg-decoder-learned-representation-analysis. Inclusion rule: surface-EMG speech decoders (phone, word or sentence recognition, EMG-to-speech synthesis, phone, articulatory-feature or prosody decoding), any year, versions merged by title; excluded are EEG studies, gesture or prosthesis EMG, speech-to-EMG generation, affect or speaker-attribute decoding, physiology, surveys and corpora without a decoder. Candidates: 265 records from the collection's EMG modality and EMG titles (210 unique studies by keyword match on EMG in the slot record, 7,345 unique studies slot-filled for M06) plus 53 records from a keyword search of the whole collection for probing terms (linear probe, probing classifier, layer-wise probe, diagnostic classifier), all outside the EMG population; 164 records included, 93 prior unique studies (first public before 2026-03), 13 [concurrent], 1 date unresolved. Design labels over the 93 prior studies (confirmed): no analysis of learned representations against speech units 86; 2-D projection of a trained word classifier by its own training classes 2; analysis of phone-head or phone-classifier outputs 3; projection of input EMG features 1; layer-wise linear probes of speech-model layers against EMG 1; linear probes of an EMG decoder's hidden layers for units outside its objective 0. Every EMG decoder the target cites that is in the collection is in the population; emg2vec [[11]](#ref-11), same group, is not in the collection and is excluded from the count (the target describes its phone classification as a downstream task, §1). Recall sample: 30 records of the probing-term search, each with a decision (29 non-EMG studies excluded, 1 the target); none adds an EMG decoder with a hidden-layer probe. Precedents in other signals, outside the EMG boundary: [[4]](#ref-4), [[5]](#ref-5), [[10]](#ref-10). A synonym search (feature space, PCA of hidden or learned features, hidden activations, interpretability) over the 86 studies labelled as having no such analysis found none. Papers read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5), [[10]](#ref-10) (priors), [[3]](#ref-3) (state of the art on the corpus).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Toussaint, G., Pereg, D., Scheck, K., Schultz, T., Schmidhuber, J., Wand, M. “Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces.” *Proc. Interspeech 2026*, 2026, 4837-4841. doi:[10.21437/Interspeech.2026-2499](https://doi.org/10.21437/Interspeech.2026-2499). Target. [wiki: isca-toussaint26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toussaint26_interspeech/article.md)
2. <a id="ref-2"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
3. <a id="ref-3"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026, 5419-5423. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). [concurrent] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
4. <a id="ref-4"></a>Belinkov, Y., Glass, J. “Analyzing Hidden Representations in End-to-End Automatic Speech Recognition Systems.” *Advances in Neural Information Processing Systems 30 (NIPS 2017)*, 2017. arXiv:[1709.04482](https://arxiv.org/abs/1709.04482).
5. <a id="ref-5"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
6. <a id="ref-6"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proceedings of ACL-IJCNLP 2021 (Volume 2: Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
7. <a id="ref-7"></a>Hwang, I., Lee, J., Lee, K. “EMG-to-Speech with Fewer Channels.” *arXiv*, 2026. arXiv:[2602.06460](https://arxiv.org/abs/2602.06460). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-with-fewer-channels) [wiki: arxiv-2602.06460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.06460/article.md)
8. <a id="ref-8"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multichannel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md)
9. <a id="ref-9"></a>Gowda, H. T., Comstock, D. C., Miller, L. M. “emg2speech: synthesizing speech from electromyography using self-supervised speech models.” *arXiv*, 2025. arXiv:[2510.23969](https://arxiv.org/abs/2510.23969). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models) [wiki: arxiv-2510.23969](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.23969/article.md)
10. <a id="ref-10"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio through Self-supervision.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). arXiv:[2106.09171](https://arxiv.org/abs/2106.09171). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision) [wiki: arxiv-2106.09171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.09171/article.md) [wiki: isca-ma21c-lira](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c-lira/article.md)
11. <a id="ref-11"></a>Hou, Q., van Gogh, S., Scheck, K., Ren, Z., Schultz, T., Wand, M., et al. “emg2vec: Self-supervised Pretraining in Electromyography-based Silent Speech Interfaces.” *2024 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2024, 1-5. doi:[10.1109/EMBC53108.2024.10781736](https://doi.org/10.1109/EMBC53108.2024.10781736). Cited by the target as [26].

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
- [`components/M06/emg-decoder-learned-representation-analysis.csv`](../../components/M06/emg-decoder-learned-representation-analysis.csv): M06 topic "emg-decoder-learned-representation-analysis", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Surface EMG

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish](../adaptive-phone-wise-weighted-loss-for-silent-speech-restoration-in-continuous-spanish/) (2026). First Whisper CER for silent Spanish speech synthesis on ReSSInt (27.1% lip, 61.0% sEMG); the phone-weighted loss is new, but its 1.7-3.6 point gains sit within unpaired error bars from one run.
- [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/) (2026). Cross-day reuse and a live 21-day test depart from the usual design but have priors, so standard. The live test scores a different model and cannot validate the 92.24% holdout.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 studies (output, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/) (2026). Best result on its own new 24-word silent-speech EEG set (42%, 10 subjects), but its ablation shows the brain-region experts help only with distillation; the dataset is unreleased.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
