# Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces

Hyeseong Jeon, Jangjay Sohn, Chang-Hwan Im. Research Square (preprint), 2026. [doi:10.21203/rs.3.rs-10426456/v1](https://doi.org/10.21203/rs.3.rs-10426456/v1)

## Verdict

On one-shot enrolment of silently articulated words that the network never saw in training, the paper's 82.85% (20 words, chance 5%; 90.17% with three examples) [[1]](#ref-1) is the first surface-EMG result and still the only one (Appendix); the nearest earlier results are on lip video, 56.2% one-shot on 150 held-out voiced words [[2]](#ref-2) and 81.7% one-shot on 30 user-registered silent commands [[3]](#ref-3), with other signals, class counts and protocols<!--calc-->. The changed component, enrolling new words as stored embeddings or prototypes of a frozen network, is ahead for EMG as a first demonstration: none of the five earlier EMG decoders in the population enrols a word from the user's examples (Appendix). The design itself is a port of lip-reading work from 2017 and 2023 that the paper does not cite [[2]](#ref-2), [[3]](#ref-3). Registration without weight updates holds per word but not per user: the best setting adds a training stage on the participant's own recordings (§3.1), and support and queries come from one sitting (§2.1.3). The lead over fine-tuning is large with one example (82.85% vs 66.39%) but 2.91 points at four (91.12% vs 88.21%), with the fine-tuning settings unstated (§2.5)<!--calc-->.

## Against the field, component by component

### M03 Training and adaptation: enrolling words the network was not trained on

**Usual approach:** Of 17 earlier decoders that use few-shot learning, metric matching or words absent from training (Appendix), 9 never add a word after training: they match only the classes the network was trained on, or adapt to a new user on a fixed vocabulary. Only 4 enrol new words from user examples, and 4 handle unseen words without examples. The paper instead holds 20 of 100 words out of all training and enrols them as stored prototypes.

**State of the art:** The paper (2026) holds the only EMG result (Appendix): 82.85% one-shot, 91.12% four-shot. On lip video, LipLearner (2023) reached 81.7% one-shot and 98.75% five-shot on 30 user-registered commands in a live test, with a frozen encoder and a per-user linear classifier [[3]](#ref-3); signal, class count and protocol differ, so neither ranks the other.

Satterlee et al. state that adding new classes does not require retraining their Siamese network, but draw reference and training samples from the same 11 classes [[4]](#ref-4). Walliczek et al. recognised EMG words absent from training through phoneme models, 62.4% word accuracy for two speakers with no examples of the test words [[5]](#ref-5), which contradicts the paper's statement that conventional classifiers require retraining whenever new words are added (§1). The paper's exact design, a network trained on other words, frozen, with new words modelled from a few examples in its embedding, is Stafylakis and Tzimiropoulos's: 43.8% top-1 error with one example and 23.7% with four on 150 held-out LRW words [[2]](#ref-2). The paper places Kanagachalam and Kim [[6]](#ref-6), its other few-shot precedent, in synthesis (§1).

Verdict: ahead, as the first EMG demonstration, repeated over 20 participants and 20 random word partitions (§2.4.1). The credit is the enrolment design's, not the Prototypical head's: with one example it ties the Siamese network (adjusted p = 1.000 in §3.2, 0.982 in §3.3) and leads only from two examples (§3.3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent articulation, 100 English words, five passes | Cued isolated-word trials | – | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | Held-out words stored as prototypes of a frozen network; per-user metric training first | No word added after training, of 17 earlier studies (9) | [[1]](#ref-1): 82.85% one-shot, 20 held-out words, EMG | ahead |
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
- **One sitting.** Each session is one pass through the 100 words, with no stated electrode removal or interval (§2.1.3); one session is the support set and the other four are queries (§2.4.1). Enrolment on one day and use on another is untested (§2.4).
- **"Existing SSI systems rely on predefined vocabularies" (Abstract).** User-defined silent commands [[3]](#ref-3), one-shot personalised lipreading [[7]](#ref-7) and EMG recognition of unseen words [[5]](#ref-5) predate the paper.
- **One condition, two values.** One-shot Prototypical accuracy with 80 system words is 82.93% in §3.1 and Table 1 but 82.85% in Table 2 and the Abstract; fine-tuning is 66.37% versus 66.39%.

## What the field needs next

- M03: enrol a new user from support examples alone, on a network trained on other users.
- M12: enrol on one day and test on another after the electrodes have been re-attached.
- M03: compare, on the same encoder, a frozen encoder with a linear classifier [[3]](#ref-3) and probabilistic scoring of held-out words [[2]](#ref-2).
- M08: reject words that were not enrolled and grow the set beyond 100 words; the combined 100-word result is in Fig. 6 only.

## Questions for the authors

- Which layers does the fine-tuning baseline update, for how many epochs, after which pre-training strategy (§2.5)?
- Were electrodes removed between sessions, and how long separated them (§2.1.3)?
- How many of the participant's recordings does the participant-specific stage use, and does it include system-word trials from the query session (§3.1)?
- Why do Tables 1 and 2 differ for the same 80-word, one-shot condition?

## Appendix: literature search

M03 few-shot-user-vocabulary-enrollment. Inclusion rule: word or command decoders from any non-acoustic signal (EMG, EEG, ECoG, intracortical, lip video, strain, acoustic sensing) whose main text enrols vocabulary items after network training from a user's examples, tests words absent from training, or applies few-shot, one-shot or metric matching (Siamese, prototypical, triplet, PLDA on embeddings) to word classes. Design compared: how a word that the network was not trained on enters the decoder. Speaker identification and authentication enrolment, synthesis voice conditioning, pruning, reviews, perception-only and non-speech decoders are excluded; versions merged by title and counted once; prior = first public before 2026-01-23, [concurrent] 2026-01-23 to 2027-01-23.

- Counts: 1,526 slot-filled studies for the training slot; 30 unique studies with keyword matches in the topic table (main text). Candidates: the topic table plus 77 records whose title or summary matches few-shot, one-shot, Siamese, prototypical, metric-learning, triplet, meta-learning, user-defined, customizable or unseen-word terms, merged by title. Every candidate has an include or exclude decision in the topic table (30 excluded, the target among them).
- Prior population: 17 unique studies; 4 further studies [concurrent].
- Designs (pattern match tier, unique prior studies): new words matched in a frozen embedding 1 [[2]](#ref-2); new words through a linear classifier on a frozen encoder 1 [[3]](#ref-3); new words by fine-tuning network weights 2 [[7]](#ref-7), [[8]](#ref-8); unseen words without examples 4 [[5]](#ref-5); few-shot or metric matching on the trained classes only 6 [[4]](#ref-4), [[9]](#ref-9); user adaptation on a fixed vocabulary 3.
- Usual design: no word added after training, 9 of 17 (pattern match). Surface-EMG studies among the 17: 5; enrolling a new word from examples: 0 of 5.
- Read at the matching passage: [[2]](#ref-2) (§3.2, Table 4), [[3]](#ref-3) (§5.2, §8.2.2), [[4]](#ref-4) (§2.5), [[9]](#ref-9) (§2), [[5]](#ref-5) (§5.2, Table 3), [[7]](#ref-7) (§4, Table 2), [[8]](#ref-8) (Abstract).
- Known-item recall: 1.0 (1 of 1: the few-shot silent-speech decoders cited by the target that are in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph.bib](metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph.bib).

1. <a id="ref-1"></a>Jeon, H., Sohn, J., Im, C. “Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-10426456/v1](https://doi.org/10.21203/rs.3.rs-10426456/v1). Target. Version 1, posted 23 July 2026, CC BY 4.0. [wiki: doi-10.21203-rs.3.rs-10426456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426456/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 4974-4978. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior; low-shot identification of 150 LRW words held out of network training, PLDA on frozen embeddings. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
3. <a id="ref-3"></a>Su, Z., Fang, S., Rekimoto, J. “LipLearner: Customizable Silent Speech Interactions on Mobile Devices.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*, 2023. doi:[10.1145/3544548.3581465](https://doi.org/10.1145/3544548.3581465). arXiv:[2302.05907](https://arxiv.org/abs/2302.05907). Prior; user-defined silent commands on lip video, frozen encoder with per-user linear classifier. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices) [wiki: arxiv-2302-05907-liplearner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302-05907-liplearner/article.md) [wiki: arxiv-2302.05907](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.05907/article.md) [wiki: doi-10.1145-3544548.3581465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3544548.3581465/article.md)
4. <a id="ref-4"></a>Satterlee, N., Zuo, X., Moon, K., Lee, S. Q., Peterson, M., Kang, J. S. “Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model.” *Sensors*, 2025, 25(19), 6168. doi:[10.3390/s25196168](https://doi.org/10.3390/s25196168). Prior; cited by the target; Siamese network on EMG/EEG, reference and training samples from the same word classes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model) [wiki: doi-10.3390-s25196168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25196168/article.md) [wiki: pmc-12526642-emg-eeg-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emg-eeg-ssi/article.md) [wiki: pmc-12526642-emgeeg-snn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emgeeg-snn/article.md)
5. <a id="ref-5"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). Prior; EMG recognition of words absent from training through phoneme and syllable models. [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
6. <a id="ref-6"></a>Kanagachalam, S., Kim, D. “Uncertainty-aware few-shot learning for silent speech decoding.” *Biomedical Signal Processing and Control*, 2026, 112. doi:[10.1016/j.bspc.2025.108700](https://doi.org/10.1016/j.bspc.2025.108700). Prior; cited by the target, which describes it as probabilistic meta-learning for silent speech synthesis.
7. <a id="ref-7"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *British Machine Vision Conference (BMVC 2021)*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Prior; one-shot lipreading on personalized vocabularies by training an LRW-initialised network on the examples. [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
8. <a id="ref-8"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). Prior; new words added by transfer learning with 30 samples per class. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md)
9. <a id="ref-9"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). Prior; Siamese reference vectors drawn from the trained classes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors) [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md)
