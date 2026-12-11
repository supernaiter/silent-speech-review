# Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces

Guillaume Toussaint, Deborah Pereg, Kevin Scheck, Tanja Schultz, Jürgen Schmidhuber, Michael Wand. Interspeech 2026. DOI [10.21437/Interspeech.2026-2499](https://doi.org/10.21437/Interspeech.2026-2499)

## Verdict

The headline result [[1]](#ref-1) has no earlier counterpart: a linear phone probe reaches at most 84.68% frame accuracy with silence counted and at most 52.84% without it on the Gaddy and Klein corpus [[2]](#ref-2), a measure no earlier EMG decoder reports (Appendix), while the nearest system-level figures on that corpus, silent-EMG synthesis WER of 42.2% in 2021 [[3]](#ref-3) and 25.14% today [[4]](#ref-4) [concurrent], come from trained decoders scored by other recognizers and do not rank a probe. The paper changes one component, the analysis of what an EMG decoder learns (M06), and it is ahead by design: none of 93 earlier EMG decoder studies probes hidden layers for speech units outside the training objective (Appendix). The main claim holds: a synthesis-only model's features give 43.48% phone accuracy on non-silent frames against 4.24% for random initialization (Table 1). Two secondary conclusions outrun the data: that synthesis training beats a phone-trained baseline, which rests on one layer of one run against a baseline the paper does not validate (Tables 1 and 2), and that contrastive pretraining learns an unrelated space, which the numbers cannot separate from a pretraining run that barely moved the network. The probe split, the speaking mode of the test utterances and the vocoder are not stated (§2), so the synthesis probe WER does not compare with any decoder.

## Against the field, component by component

### M06 Processing: probing what an EMG decoder learns

**Usual approach:** 86 of 93 earlier surface-EMG speech decoders report task accuracy or WER and never examine their learned representations against speech units (Appendix). Of the other seven, most score outputs or input features rather than hidden layers: Gaddy and Klein analyse the confusions of their auxiliary phoneme head [[3]](#ref-3), Hwang et al. score that head under channel removal [[5]](#ref-5), and Tang et al. project a word classifier's features by its own training classes [[6]](#ref-6). The paper instead fits linear phone and mel probes to frozen layers of decoders trained for four objectives.

**State of the art:** the closest probing design (2025) is emg2speech, which fits layer-wise linear maps between self-supervised speech-model layers and EMG power, reaching r = 0.85 [[7]](#ref-7); it probes a speech model, not an EMG decoder, and reports no phone accuracy, so no shared number exists.

The design is repeated across eight setups and five layers, the repetition this verdict rests on. Its value is the cross-objective comparison: phone content is linearly readable from models trained on mel targets only (74.57%) or on characters only (80.57%), well above the 38.46% that silence frames alone give a random-initialization probe (Table 1). The authors themselves bound the emergence claim to one speaker and 18.6 hours (§4). Verdict: ahead (design rule).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent and vocalized reading, one speaker | Reading tasks | – | standard |
| M02 Training-only supervision | Mel regression, phone cross-entropy, or both | Acoustic targets; auxiliary phone loss in a minority | – | standard |
| M03 Training and adaptation | Contrastive masked pretraining taken from emg2vec | Training from scratch on the target corpus | – | standard |
| M04 Use-time action | Silent and vocalized EMG, test mode unstated | Silent or covert test | – | not reported |
| M05 Sensors | 8-channel facial surface EMG | Surface EMG | – | standard |
| M06 Processing and decoding | Linear phone and mel probes per layer across four objectives | No analysis of learned representations against speech units (86) | Layer-wise linear probes of speech-model layers against EMG [[7]](#ref-7) | ahead |
| M07 Lexicon and LM | No language model | No language model | – | not applicable |
| M08 Output | Mel spectrogram, vocoder unstated | Audio output | – | not reported |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Forced-aligned phones, DTW transfer to silent | Within-corpus splits | – | standard |
| M12 Evaluation | Probe accuracy and Wav2Vec2 WER, one run each | One run per system | – | standard |
| M13 Device and cost | Laboratory, offline | Laboratory, offline | – | standard |

## Where the claims outrun the evidence

- The conclusion that synthesis features "yield a better classification accuracy compared to a baseline system trained only on phone prediction" (§4) rests on Table 2, layer 10 (80.08%) against the phone model's best layer (77.73%), a gap of 2.35 points<!--calc-->. At the last layer the order reverses in Table 1 (74.57% against 75.35%, and 43.48% against 45.43% without silence). The phone-trained baseline itself probes below a character-trained model that never saw phones (75.35% against 80.57%), and its own output-head accuracy is absent from Tables 1 to 3, so it may simply be under-trained.
- Table 1 and Table 2 report the same last layer with different values, up to 0.41 points apart (84.68% against 84.27%)<!--calc-->, the only run-to-run spread the paper exposes. It covers the gap between supervised and fine-tuned models, which the paper reads as similar, and the synthesis-probe gap of 35.99% against 35.26% WER is below the roughly one-point seed spread measured on this corpus [[4]](#ref-4).
- The CKA reading that fine-tuned models resemble their supervised counterparts (§3) holds for the multi-task models (0.949, Fig. 4) but not for character recognition (0.495, Fig. 4), where the probe gap is also the largest (80.57% against 76.87%).
- The pretrained setup probes below random initialization (37.56% against 38.46%), and its features are more similar to random initialization (0.246, Fig. 4) than to any trained model. With pretraining at a learning rate of 10^-6 copied from emg2vec [[8]](#ref-8) and no pretraining loss reported, the data fit a pretraining run that changed little as well as one that learned an unrelated space; the authors list both readings (§4), but the introduction presents the second as shown (§1).

## What the field needs next

- M06: probes trained and tested on disjoint utterances, reported separately for silent and vocalized EMG, with the majority-class rate stated.
- M03: contrastive pretraining at several learning rates with its own loss curve, probed at each stage, before concluding that the objective rather than the run fails.
- M05: the same probes on a multi-speaker corpus, as the authors propose (§4).

## Questions for the authors

- Which utterances train and test the probes, and are test frames from silent or vocalized EMG?
- What is the phone accuracy of the EMG-to-phones model's own output head on the same frames?
- Which vocoder converts probe mel spectrograms to audio, and which Wav2Vec2 checkpoint scores them?
- Did the contrastive loss decrease during the 1000 pretraining epochs?

## Appendix: literature search

M06, emg-decoder-learned-representation-analysis. Inclusion rule: surface-EMG speech decoders (phone, word or sentence recognition, EMG-to-speech synthesis, phone, articulatory-feature or prosody decoding), any year, versions merged by title; excluded are EEG studies, gesture or prosthesis EMG, speech-to-EMG generation, affect or speaker-attribute decoding, physiology, surveys and corpora without a decoder. Candidates: 265 records from the collection's EMG modality and EMG titles (137 unique studies by keyword match on EMG in the slot record, 7,345 unique studies slot-filled for M06); 164 records included, 93 prior unique studies (first public before 2026-03), 13 [concurrent], 1 date unresolved. Design labels over the 93 prior studies (confirmed): no analysis of learned representations against speech units 86; 2-D projection of a trained word classifier by its own training classes 2; analysis of phone-head or phone-classifier outputs 3; projection of input EMG features 1; layer-wise linear probes of speech-model layers against EMG 1; linear probes of an EMG decoder's hidden layers for units outside its objective 0. Every EMG decoder the target cites that is in the collection is in the population; emg2vec [[8]](#ref-8) is cited through the target. A synonym search (feature space, PCA of hidden or learned features, hidden activations, interpretability) over the 86 studies labelled as having no such analysis found none. Papers read: [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (priors), [[4]](#ref-4) (state of the art on the corpus).

## References

Numbered by first citation. BibTeX in the same order and keys: [emergence-of-phonetic-representations-in-emg-based-silent-speech-interfaces.bib](emergence-of-phonetic-representations-in-emg-based-silent-speech-interfaces.bib).

1. <a id="ref-1"></a>Toussaint, G., Pereg, D., Scheck, K., Schultz, T., Schmidhuber, J., Wand, M. “Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces.” *Proc. Interspeech 2026*, 2026, 4837-4841. doi:[10.21437/Interspeech.2026-2499](https://doi.org/10.21437/Interspeech.2026-2499). Target. [wiki: isca-toussaint26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toussaint26_interspeech/article.md)
2. <a id="ref-2"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
3. <a id="ref-3"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proceedings of ACL-IJCNLP 2021 (Volume 2: Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
4. <a id="ref-4"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026, 5419-5423. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). [concurrent] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
5. <a id="ref-5"></a>Hwang, I., Lee, J., Lee, K. “EMG-to-Speech with Fewer Channels.” *arXiv*, 2026. arXiv:[2602.06460](https://arxiv.org/abs/2602.06460). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-with-fewer-channels) [wiki: arxiv-2602.06460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.06460/article.md)
6. <a id="ref-6"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multichannel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md)
7. <a id="ref-7"></a>Gowda, H. T., Comstock, D. C., Miller, L. M. “emg2speech: synthesizing speech from electromyography using self-supervised speech models.” *arXiv*, 2025. arXiv:[2510.23969](https://arxiv.org/abs/2510.23969). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models) [wiki: arxiv-2510.23969](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.23969/article.md)
8. <a id="ref-8"></a>Hou, Q., van Gogh, S., Scheck, K., Ren, Z., Schultz, T., Wand, M., et al. “emg2vec: Self-supervised Pretraining in Electromyography-based Silent Speech Interfaces.” *2024 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2024, 1-5. doi:[10.1109/EMBC53108.2024.10781736](https://doi.org/10.1109/EMBC53108.2024.10781736). Cited by the target as [26].
