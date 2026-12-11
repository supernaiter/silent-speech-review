# Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces

Hyeseong Jeon, Jangjay Sohn, Chang-Hwan Im. Research Square (preprint), 2026. [doi:10.21203/rs.3.rs-10426456/v1](https://doi.org/10.21203/rs.3.rs-10426456/v1)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued silent articulation, 100 English words, five passes | Cued isolated-word trials |  | ● Standard (Healthy participants (§4).) |
| M02 Teacher signal | None | None |  | – Not applicable (Word labels only.) |
| M03 Train / calibrate | Held-out words stored as prototypes of a frozen network; per-user metric training first | Unseen words without examples, of 24 earlier studies | 10 of 10 | ▲ Ahead (First for EMG speech; same scheme on lip video [@stafylakis2017deep].) |
| M04 Use-time act | Silent isolated words, offline | Silent isolated words, offline |  | ● Standard (No online use.) |
| M05 Sensing | Six gel electrodes, face and submental, 2,048 Hz | Wet facial EMG electrodes |  | ● Standard (Nasal reference (§2.1.2).) |
| M06 Decoding | CNN-LSTM embedding with submental differential path | CNN or recurrent EMG classifiers |  | ● Standard (No extractor ablation.) |
| M07 Runtime aids | Vocabulary = enrolled words | Fixed trained vocabulary |  | ● Standard (Follows from enrolment.) |
| M08 Output | One of 20 enrolled words (or 100) | One of N words |  | ● Standard (Larger vocabulary left to future work (§4).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-timed 4-s windows | Cue-timed labels |  | ● Standard (No articulation check.) |
| M12 Evaluation | 20 participants, 20 word partitions, session-wise five-fold | Per-participant cross-validation |  | ● Standard (Support and queries from one sitting (§2.1.3).) |
| M13 Hardware & limits | Offline desktop GPU; data on request | Offline evaluation |  | ✕ Not reported (Edge benefit not measured; authors concede (§4).) |

</details>

## Verdict

On one-shot enrolment of silently articulated words that the network never saw in training, the paper's 82.85% (20 words, chance 5%; 90.17% with three examples) [[1]](#ref-1) is the first surface-EMG result and still the only one (Appendix); the nearest earlier results are on lip video, 56.2% one-shot on 150 held-out voiced words [[2]](#ref-2) and 81.7% one-shot on 30 silent commands registered from one voiced example each [[3]](#ref-3), with other signals, class counts and protocols<!--calc-->. The changed component, enrolling new words as stored prototypes of a frozen network, is ahead only within EMG speech, as a first demonstration: none of the 12 earlier EMG decoders in the population enrols a word from the user's examples (Appendix). Across signals the scheme dates from 2017 on lip video [[2]](#ref-2); the credit is for making it work on EMG. Registration without weight updates holds per word but not per user: the best setting adds a training stage on the participant's own recordings (§3.1), and support and queries come from one sitting (§2.1.3). The lead over fine-tuning is large with one example (82.85% vs 66.39%) but 2.91 points at four (91.12% vs 88.21%); the baseline's epochs, updated layers and pre-training are unstated (§2.5)<!--calc-->.

## Against the field, component by component

### M03 Training and adaptation: enrolling words the network was not trained on

**Usual approach:** Among 24 earlier decoders that use few-shot learning, metric matching or words absent from training (Appendix), the largest single design, 10 studies, handles unseen words without any examples through sub-word units or open-vocabulary output; 6 apply few-shot or metric matching only to trained classes and 4 adapt to a new user on a fixed vocabulary. Only 4 enrol new words from user examples. The paper instead enrols 20 held-out words as stored prototypes.

**State of the art:** The paper (2026) holds the only EMG result (Appendix): 82.85% one-shot, 91.12% four-shot. On lip video, LipLearner (2023) reached 81.67% one-shot on silent queries and 98.75% five-shot after live incremental learning, 30 commands (20 user-defined), frozen encoder plus per-user linear classifier [[3]](#ref-3); the protocols differ, so neither ranks the other.

Satterlee et al. say new classes need no retraining of their Siamese network, but their reference and training samples share the same 11 classes [[4]](#ref-4). Walliczek et al. recognised EMG words absent from training through phoneme models, 62.4% word accuracy for two speakers [[5]](#ref-5), and open-vocabulary EMG decoders the paper itself cites need no examples of new words [[6]](#ref-6), [[7]](#ref-7); both contradict its statement that conventional classifiers require retraining whenever new words are added (§1). The same enrolment scheme, a frozen network trained on other words with new words modelled from a few examples in its embedding, was shown with PLDA scoring on lip video: 43.8% top-1 error with one example and 23.7% with four on 150 held-out LRW words [[2]](#ref-2). The paper places Kanagachalam and Kim [[8]](#ref-8), its other few-shot precedent, in synthesis (§1), and cites few-shot new-class learning for EMG hand gestures (§1), so the claim is limited to EMG speech.

Verdict: ahead, as the first EMG-speech demonstration, repeated over 20 participants and 20 random word partitions (§2.4.1). The credit is the enrolment design's, not the Prototypical head's: with one example it ties the Siamese network (adjusted p = 1.000 in §3.2, 0.982 in §3.3) and leads only from two examples (§3.3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent articulation, 100 English words, five passes | Cued isolated-word trials | – | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | Held-out words stored as prototypes of a frozen network; per-user metric training first | Unseen words without examples, of 24 earlier studies (10) | [[1]](#ref-1): 82.85% one-shot, 20 held-out words, EMG | ahead |
| M04 Use-time action | Silent isolated words, offline | Silent isolated words, offline | – | standard |
| M05 Sensors | Six gel electrodes, face and submental, 2,048 Hz | Wet facial EMG electrodes | – | standard |
| M06 Processing and decoding | CNN-LSTM embedding with submental differential path | CNN or recurrent EMG classifiers | – | standard |
| M07 Lexicon and LM | Vocabulary = enrolled words | Fixed trained vocabulary | – | standard |
| M08 Output | One of 20 enrolled words (or 100) | One of N words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue-timed 4-s windows | Cue-timed labels | – | standard |
| M12 Evaluation | 20 participants, 20 word partitions, session-wise five-fold | Per-participant cross-validation | – | standard |
| M13 Device and cost | Offline desktop GPU; data on request | Offline evaluation | – | not reported |

## Where the claims outrun the evidence

- **Per-word, not per-user, freedom from retraining.** The best strategy adds "participant-specific metric learning" (Abstract; §3.1): a new user first records the system vocabulary and waits for a training run, a cost the paper does not quantify.
- **One sitting.** The five sessions have no stated electrode removal or interval (§2.1.3); one is the support set, four are queries (§2.4.1). Enrolment on one day and use on another is untested (§2.4).
- **"Existing SSI systems rely on predefined vocabularies" (Abstract).** User-defined silent commands [[3]](#ref-3), one-shot personalised lipreading [[9]](#ref-9) and EMG recognition of unseen words [[5]](#ref-5), [[10]](#ref-10) predate the paper.
- **Unreported run spread.** Tables 1 and 2 give the same 80-word one-shot cells as 82.93% vs 82.85% (Prototypical), 66.37% vs 66.39% (fine-tuning) and 72.36% vs 72.35% (Relation), likely the two one-shot protocols of §2.4.1 run separately: negligible beside the lead over fine-tuning, but the paper's only trace of run-to-run spread.

## What the field needs next

- M03: enrol a new user from support examples alone, on a network trained on other users.
- M12: enrol on one day and test on another after the electrodes have been re-attached.
- M03: compare, on the same encoder, a frozen encoder with a linear classifier [[3]](#ref-3) and PLDA scoring of held-out words [[2]](#ref-2).
- M08: reject words that were not enrolled; the authors already call for a larger vocabulary (§4).

## Questions for the authors

- Which layers does the fine-tuning baseline update, for how many epochs, after which pre-training strategy (§2.5)?
- Were electrodes removed between sessions, and how long separated them (§2.1.3)?
- How many of the participant's recordings does the participant-specific stage use, and does it include system-word trials from the query session (§3.1)?

## Appendix: literature search

M03 few-shot-user-vocabulary-enrollment. Inclusion rule: word or command decoders from any non-acoustic signal (EMG, EEG, ECoG, intracortical, lip video, strain, acoustic sensing) whose main text enrols vocabulary items after network training from a user's examples, tests words absent from training, or applies few-shot, one-shot or metric matching (Siamese, prototypical, triplet, PLDA on embeddings) to word classes. Design compared: how a word that the network was not trained on enters the decoder. Speaker identification and authentication enrolment, synthesis voice conditioning, pruning, reviews, perception-only and non-speech decoders are excluded; versions merged by title and counted once; prior = first public before 2026-01-23, [concurrent] 2026-01-23 to 2027-01-23. The design is compared across signals; demonstration claims are bounded to EMG speech.

- Counts: 1,526 slot-filled studies for the training slot; 30 unique studies with keyword matches in the topic table (main text). Candidates: the topic table, 77 records whose title or summary matches few-shot, one-shot, Siamese, prototypical, metric-learning, triplet, meta-learning, user-defined, customizable or unseen-word terms, the decoders the target cites, and a main-text scan of all surface-EMG records (34 matches for open-vocabulary, unseen-word, few-shot, one-shot, new-word, user-defined, prototypical or Siamese terms), merged by title. Every candidate has an include or exclude decision in the topic table (42 excluded, the target among them).
- Prior population: 24 unique studies; 6 further studies [concurrent].
- Design counts (per-study decisions, unique prior studies): new words matched in a frozen embedding 1 [[2]](#ref-2); new words through a linear classifier on a frozen encoder 1 [[3]](#ref-3); new words by fine-tuning network weights 2 [[9]](#ref-9), [[11]](#ref-11); unseen words without examples 10 [[5]](#ref-5), [[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7), [[12]](#ref-12), [[13]](#ref-13); few-shot or metric matching on the trained classes only 6 [[4]](#ref-4), [[14]](#ref-14); user adaptation on a fixed vocabulary 4.
- Usual design: unseen words without examples, 10 of 24. Surface-EMG studies among the 24: 12; enrolling a new word from examples: 0 of 12 (the EMG main-text scan finds none).
- Read at the matching passage: [[2]](#ref-2) (§3.2, Table 4), [[3]](#ref-3) (§5.2, §8.2.2), [[4]](#ref-4) (§2.5), [[14]](#ref-14) (§2), [[5]](#ref-5) (§5.2, Table 3), [[9]](#ref-9) (§4, Table 2), [[11]](#ref-11) (Abstract), [[6]](#ref-6) (§2.2), [[10]](#ref-10) (Table 1).
- Known-item recall of this run's keyword candidates: 0.33 (1 of 3 decoders cited by the target that meet the rule; the two by Gaddy and Klein were added from the citation screen). Recall stored for the topic's earlier seeds: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jeon, H., Sohn, J., Im, C. “Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-10426456/v1](https://doi.org/10.21203/rs.3.rs-10426456/v1). Target. Version 1, posted 23 July 2026, CC BY 4.0. [wiki: doi-10.21203-rs.3.rs-10426456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426456/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 4974-4978. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior; low-shot identification of 150 LRW words held out of network training, PLDA on frozen embeddings. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
3. <a id="ref-3"></a>Su, Z., Fang, S., Rekimoto, J. “LipLearner: Customizable Silent Speech Interactions on Mobile Devices.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*, 2023. doi:[10.1145/3544548.3581465](https://doi.org/10.1145/3544548.3581465). arXiv:[2302.05907](https://arxiv.org/abs/2302.05907). Prior; silent commands registered by each user from one voiced example (20 of 30 user-defined), frozen encoder with per-user linear classifier. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices) [wiki: arxiv-2302-05907-liplearner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302-05907-liplearner/article.md) [wiki: arxiv-2302.05907](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.05907/article.md) [wiki: doi-10.1145-3544548.3581465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3544548.3581465/article.md)
4. <a id="ref-4"></a>Satterlee, N., Zuo, X., Moon, K., Lee, S. Q., Peterson, M., Kang, J. S. “Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model.” *Sensors*, 2025, 25(19), 6168. doi:[10.3390/s25196168](https://doi.org/10.3390/s25196168). Prior; cited by the target; Siamese network on EMG/EEG, reference and training samples from the same word classes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model) [wiki: doi-10.3390-s25196168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25196168/article.md) [wiki: pmc-12526642-emg-eeg-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emg-eeg-ssi/article.md) [wiki: pmc-12526642-emgeeg-snn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emgeeg-snn/article.md)
5. <a id="ref-5"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). Prior; EMG recognition of words absent from training through phoneme and syllable models. [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
6. <a id="ref-6"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Prior; cited by the target; EMG voicing with an open-vocabulary condition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
7. <a id="ref-7"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics (Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior; cited by the target; open-vocabulary EMG voicing. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
8. <a id="ref-8"></a>Kanagachalam, S., Kim, D. “Uncertainty-aware few-shot learning for silent speech decoding.” *Biomedical Signal Processing and Control*, 2026, 112. doi:[10.1016/j.bspc.2025.108700](https://doi.org/10.1016/j.bspc.2025.108700). Prior; cited by the target, which describes it as probabilistic meta-learning for silent speech synthesis.
9. <a id="ref-9"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *British Machine Vision Conference (BMVC 2021)*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Prior; one-shot lipreading on personalized vocabularies by training an LRW-initialised network on the examples. [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
10. <a id="ref-10"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). Prior; EMG recognition with test words not seen in training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
11. <a id="ref-11"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024, 8. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). Prior; new words added by transfer learning with 30 samples per class. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md)
12. <a id="ref-12"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; open-vocabulary silent EMG recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
13. <a id="ref-13"></a>Gowda, H. T., Miller, L. M. “Non-invasive electromyographic speech neuroprosthesis: a geometric perspective.” *arXiv preprint*, 2025. arXiv:[2502.05762](https://arxiv.org/abs/2502.05762). Prior; EMG decoding with test sentences absent from training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-invasive-electromyographic-speech-neuroprosthesis-a-geometric-perspective) [wiki: arxiv-2502.05762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05762/article.md)
14. <a id="ref-14"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). Prior; Siamese reference vectors drawn from the trained classes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors) [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md)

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
- [`components/M03/few-shot-user-vocabulary-enrollment.csv`](../../components/M03/few-shot-user-vocabulary-enrollment.csv): M03 topic "few-shot-user-vocabulary-enrollment", every candidate paper with its decision (1526 slot-filled, 30 pattern match, usual design in 7, 3 read in full)


## More reviews in Other sensors

- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/) (2026). First causal silent-EMG voice synthesis with a selectable voice (32 ms, 17 speakers); silent-speech error rates stay at 60.1-68.6% and the cross-speaker gain is set against from-scratch models.
- [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/) (2026). No earlier match: speech decoded from the MRI of four held-out speakers reaches 4.5-11.1% dWER on read speech, but the speaker path is never ablated and voice similarity barely separates gender.
- [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/) (2026). Lowest reported tongue-only error on the TaL speaker (15.93% vs 27.9% earlier), but scored by another recognizer without a natural-speech reference, and three of six baselines failed.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
