# Towards Voice Reconstruction from EEG during Imagined Speech

Lee, Y.-E., Lee, S.-H., Kim, S.-H., Lee, S.-W. · Proceedings of the AAAI Conference on Artificial Intelligence 37(5) · 2023 · [doi:10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745) · [arXiv:2301.07173](https://arxiv.org/abs/2301.07173)

## Verdict

NeuroTalk [[1]](#ref-1) synthesizes words from imagined-speech scalp EEG with spoken-EEG pretraining (M03), a CTC loss through a frozen recognizer (M02) and a class-wise CSP embedding feeding a class-supervised GAN (M06). All three are standard: overt data entered imagined decoders in 7 of 20 prior studies [[2]](#ref-2), auxiliary unit losses guided synthesis in 3 prior studies [[3]](#ref-3), and acoustic features were regressed from imagined trials before [[4]](#ref-4), [[5]](#ref-5) (Appendix). The evaluation (M12) is behind the best comparable work, which scored imagined synthesis against a non-speech null [[6]](#ref-6). The main confound is the class structure: class-wise CSP, a class-supervised discriminator and the spoken recording of the same class as target are all met by a classifier that replays the class recording, as the authors note. The unseen-word claim fails as stated: the released code fits CSP on "stop" trials too (vector_embedding.m), and its 83.06% CER lies inside the 75–225% that emitting any trained word gives (inference).

## Against the field, component by component

### M03 Training and adaptation: spoken-EEG pretraining

**Usual approach:** Of 20 prior imagined-speech decoders with an overt condition (pattern match, screened, Appendix), 13 use imagined trials only, 3 apply an overt-trained model to imagined trials [[4]](#ref-4), [[6]](#ref-6) and 4, like NeuroTalk, bring overt data into imagined training.

**State of the art:** DAL (2021, same group) adds overt-speech EEG features to a four-word imagined classifier: 48.41% on 8 subjects, 7.42 points above imagined-only [[2]](#ref-2).

Without adaptation, imagined CER rises from 68.26% to 72.30% (Table 2), 5.6% relative (inference), with RMSE unchanged at 0.175 and one split. The target cites neither DAL nor Martin et al. Verdict: standard.

### M02 Training-only supervision: CTC through a frozen recognizer

**Usual approach:** Of 14 prior studies matching the auxiliary-loss pattern, 3 synthesize speech with an auxiliary unit loss (pattern match, screened, Appendix): ultrasound [[7]](#ref-7), video [[8]](#ref-8) and silent EMG [[3]](#ref-3). NeuroTalk applies CTC to a frozen HuBERT recognizer's output on its vocoded waveform (train.py).

**State of the art:** Gaddy and Klein (2021): removing the phoneme loss raises open-vocabulary silent-EMG WER from 42.2% to 51.7% for one speaker (Table 1) [[3]](#ref-3). NeuroTalk's removal raises closed-set CER from 68.26% to 76.90% (Table 2).

NeuroTalk scores with the HuBERT model it trained against (eval.py), so part of the gain is fit to the scorer. Verdict: standard.

### M06 Processing and decoding: class-wise CSP and GAN

**Usual approach:** Of 13 prior acoustic decoders from neural recordings of speech production (pattern match, screened, Appendix), 12 regress acoustic features, 5 use unit selection and 1 an adversarial generator; Clayton et al. did so from imagined-speech EEG, with unintelligible audio (§5.3) [[5]](#ref-5). NeuroTalk's input is "13 classes× 8 CSP features" (§Architectures).

**State of the art:** Wairagkar et al. (2025) [later]: median listener WER 43.75% from 256 intracortical electrodes, one man with ALS, attempted speech [[9]](#ref-9). For scalp EEG, Kim et al. (2025) [later] state that "challenges remain, particularly in accurately reconstructing imagined speech" [[10]](#ref-10).

Verdict: standard.

### M12 Evaluation: no null or classification baseline

**Usual approach:** Of the same 13 prior decoders, 10 use a chance, randomized or non-speech null (pattern match, Appendix); Martin et al. used resting data through the same DTW (Fig. 3) [[4]](#ref-4), Herff et al. a randomized baseline [[11]](#ref-11). NeuroTalk does not define its chance level (§Voice Reconstruction of Unseen Words).

**State of the art:** Kim et al. (2025) [later]: 30 sentences absent from training, 15 participants, chance from the most frequent phoneme (11%) [[10]](#ref-10).

Angrick et al. report imagined correlation 0.32 against 0.17 for non-speech data after the same warping [[6]](#ref-6). Using the spoken recording as imagined reference follows 3 of 13 prior studies (M11, Appendix). The needed baseline exists: the group's CSP and SVM classify the same 13 classes at 46.54 ± 9.37% (chance 7.7%, 9 subjects) and play the class as audio [[12]](#ref-12). Verdict: behind the best comparable work [[6]](#ref-6); Martin, Herff and Angrick all meet the condition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Spoken and imagined words | Production task | – | standard |
| M02 Training-only supervision | CTC via frozen HuBERT | Aux. unit loss (14 prior) (pattern match 3) | [[3]](#ref-3) (2021): WER 42.2% | standard |
| M03 Training and adaptation | Spoken pretraining, imagined fine-tuning | Imagined only (of 20 prior) (pattern match 13) | [[2]](#ref-2) (2021): 48.41%, 4 words | standard |
| M04 Use-time action | Imagined words | Use-time action | – | standard |
| M05 Sensors | 64-ch scalp EEG, 30-120 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Class-wise CSP, class-supervised GAN | Acoustic regression (of 13 prior) (pattern match 12) | [[9]](#ref-9) (2025): WER 43.75% | standard |
| M07 Lexicon and LM | None | Lexicon | – | not applicable |
| M08 Output | Mel, HiFi-GAN | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Spoken recording, DTW | Overt, time-warped (of 13 prior) (pattern match 3) | [[10]](#ref-10) (2025) | standard |
| M12 Evaluation | ASR CER, MOS; no null | Null reference (of 13 prior) (pattern match 10) | [[10]](#ref-10) (2025): 36.83%, chance 11% | behind |
| M13 Device and cost | Latency not measured | Latency | – | not reported |

## Where the claims outrun the evidence

- The authors concede the model "may be simply classifying the EEG as one of the training classes" (§Voice Reconstruction of Unseen Words); the abstract still claims voice reconstruction.
- "Much lower CER than chance level" for "stop" has no chance computation (§Voice Reconstruction of Unseen Words); 83.06 ± 14.54% is above the 75% of always emitting "TV" (inference).
- Spoken-EEG CER (40.21%) uses a 30–120 Hz band with EMG removal described for spoken trials only (§Pre-processing); the authors concede movement artifacts.
- The paper states a "5-fold" split and 8 CSP features per class (§Dataset Composition); the code draws one permutation per class and sets numcsp = 4 (vector_embedding.m).

## What the field needs next

- M12: classify-and-play and rest-EEG nulls through the same DTW and recognizer, per participant.
- M02, M06: several held-out words excluded from CSP, discriminator and CTC targets, scored by an independent recognizer.
- M03, M05: adaptation repeated across seeds and folds with a significance test; EMG recorded in both conditions.

## Questions for the authors

- Did the reported runs fit CSP with "stop" trials?
- How is CER computed for the silent class?
- What do the ± values denote?
- What are the leave-one-subject-out numbers?

## Appendix: literature search

Prior means first public before 2022-07; [concurrent] 2022-07 to 2023-07. Pattern counts include related-work mentions and a study counts under every design its text names.

- M03, overt-to-imagined-neural-transfer (new). Inclusion rule: decoders of imagined, covert or inner speech from scalp EEG, MEG, ECoG, sEEG or intracortical recordings in studies that also record overt speech, classified by how overt data enter the imagined decoder; reviews, perception studies and studies without an overt condition excluded; versions once. Ledger: 1,526 unique studies slot-filled for M03; 328 unique studies pattern match. Prior, screened on content: 20 included, 55 excluded, 6 further versions merged; 17 date unresolved; 233 [concurrent] or [later] (unclassified). Designs: imagined trials only 13, overt data in imagined training 4, overt model applied to imagined trials 3 (pattern match). Read in full: [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[13]](#ref-13). Known-item recall 1.0 (4 seeds).
- M02, auxiliary-phoneme-loss-in-speech-synthesis (published table, reused). Inclusion rule: synthesis from a non-acoustic signal whose training adds a phoneme, phone-state, CTC or text loss used only as guidance; recognition-only and recognize-then-synthesize systems excluded. Ledger: 31 unique studies slot-filled; 34 unique studies pattern match. Prior: 14 unique (1 date unresolved), screened to 3 synthesis studies with an auxiliary unit loss, 11 excluded (pattern match). Read in full: [[3]](#ref-3). Known-item recall 1.0.
- M06, neural-speech-synthesis-decoder (new). Inclusion rule: acoustic speech reconstruction from neural recordings during overt, attempted, mimed, whispered or imagined production; perception-only, text-only and classify-then-play systems excluded; versions once. Ledger: 7,345 unique studies slot-filled for M06; 179 unique studies pattern match. Prior, screened on content: 13 included, 31 excluded, 8 further versions merged; 4 date unresolved; 127 [concurrent] or [later] (unclassified). Designs: regression to acoustic features 12, unit selection or pattern matching 5, adversarial generator 1 (pattern match). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9). Known-item recall 1.0 (7 seeds).
- M11, imagined-speech-acoustic-reference (new). Inclusion rule: the M06 population, classified by the reference used for trials without audio. Ledger: 234 unique studies slot-filled for M11; same 13 prior. Non-overt condition 9; same participant's overt recording, time-warped, 3 (pattern match). Read in full: [[4]](#ref-4), [[6]](#ref-6), [[10]](#ref-10).
- M12, neural-speech-synthesis-null-reference (new). Inclusion rule: the M06 population, classified by whether reconstruction is scored against a chance, randomized, shuffled or non-speech null. Ledger: 6,960 unique studies slot-filled for M12; same 13 prior. Null or chance reference 10, ASR-scored 7, listening test 3 (pattern match). Read in full: [[4]](#ref-4), [[6]](#ref-6), [[11]](#ref-11), [[12]](#ref-12), [[10]](#ref-10).
- Priors in the target's reference list that are not in the ledger, described through the target's citation: EEG-to-acoustic synthesis by Krishna et al. [[14]](#ref-14); the same group's comparison of imagined and overt EEG representations [[15]](#ref-15).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-voice-reconstruction-from-eeg-during-imagined-speech.bib](towards-voice-reconstruction-from-eeg-during-imagined-speech.bib).

1. <a id="ref-1"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Target. [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
2. <a id="ref-2"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv preprint*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior, same group; deciding prior and state of the art for M03. [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
3. <a id="ref-3"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 2: Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior; deciding prior for M02. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
4. <a id="ref-4"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; deciding prior for M03, M11 and M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md)
5. <a id="ref-5"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding Imagined, Heard, and Spoken Speech: Classification and Regression of EEG Using a 14-Channel Dry-Contact Mobile Headset.” *Interspeech 2020*, 2020, 4886-4890. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Prior; deciding prior for M06. [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
6. <a id="ref-6"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior (bioRxiv 2020-12); best comparable work for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
7. <a id="ref-7"></a>Tóth, L., Gosztolya, G., Grósz, T., Markó, A., Csapó, T. G. “Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces.” *Interspeech 2018*, 2018, 3172-3176. doi:[10.21437/Interspeech.2018-1078](https://doi.org/10.21437/Interspeech.2018-1078). Prior. [wiki: isca-toth18-multitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18-multitask/article.md) [wiki: isca-toth18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_interspeech/article.md) [wiki: isca-toth18_mtlussi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_mtlussi/article.md)
8. <a id="ref-8"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
9. <a id="ref-9"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644(8075), 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). Later; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md)
10. <a id="ref-10"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *arXiv preprint*, 2025. arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Later, same group; state of the art for M11 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
11. <a id="ref-11"></a>Herff, C., Diener, L., Angrick, M., Mugler, E., Tate, M. C., Goldrick, M. A., et al. “Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices.” *Frontiers in Neuroscience*, 2019, 13, 1267. doi:[10.3389/fnins.2019.01267](https://doi.org/10.3389/fnins.2019.01267). Prior; deciding prior for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co) [wiki: doi-10.3389-fnins.2019.01267](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.01267/article.md) [wiki: pmc-6882773-b2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-b2speech/article.md) [wiki: pmc-6882773-braintospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-braintospeech/article.md)
12. <a id="ref-12"></a>Lee, S., Lee, Y., Lee, S. “Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1-4. doi:[10.1109/BCI53720.2022.9734827](https://doi.org/10.1109/BCI53720.2022.9734827). arXiv:[2112.08569](https://arxiv.org/abs/2112.08569). Prior, same group; same 13-class vocabulary. [wiki: arxiv-2112.08569](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.08569/article.md)
13. <a id="ref-13"></a>Lee, S., Lee, Y., Kim, S., Ko, B., Lee, S. “Towards Neural Decoding of Imagined Speech based on Spoken Speech.” *arXiv preprint*, 2022. arXiv:[2212.02047](https://arxiv.org/abs/2212.02047). Concurrent, same group. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-neural-decoding-of-imagined-speech-based-on-spoken-speech) [wiki: arxiv-2212.02047](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02047/article.md)
14. <a id="ref-14"></a>Krishna, G., Tran, C., Han, Y., Carnahan, M., Tewfik, A. H. “Speech Synthesis Using EEG.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 1235-1238. doi:[10.1109/ICASSP40776.2020.9053340](https://doi.org/10.1109/ICASSP40776.2020.9053340). Prior cited by the target; named by citation.
15. <a id="ref-15"></a>Lee, S., Lee, M., Lee, S. “EEG Representations of Spatial and Temporal Features in Imagined Speech and Overt Speech.” *Pattern Recognition (ACPR 2019), Lecture Notes in Computer Science*, 2020, 387-400. doi:[10.1007/978-3-030-41299-9_30](https://doi.org/10.1007/978-3-030-41299-9_30). Prior, same group, cited by the target; named by citation.
