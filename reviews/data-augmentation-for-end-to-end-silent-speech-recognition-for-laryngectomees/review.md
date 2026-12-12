# Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees

Cao, B., Teplansky, K., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., Mau, T., Wang, J. · Proc. Interspeech 2022, 3653-3657 · 2022 · [doi:10.21437/Interspeech.2022-10868](https://doi.org/10.21437/Interspeech.2022-10868)

## Verdict

No earlier laryngectomee result shares the paper's [[1]](#ref-1) condition: its best values, 56.79% phoneme error rate (PER) for the tracheo-esophageal speaker and 29.85% for the electrolarynx speaker (Fig. 2), use patient fine-tuning and no language model, while the one earlier laryngectomee PER, 56.0% for two tracheo-esophageal speakers [[2]](#ref-2), had a language model, shared phrases and silent articulation; on the nearest matched setting, healthy-only training, the paper's tracheo-esophageal speaker reaches 84.76% (Fig. 2), and no later study reports PER from laryngectomee articulation (Appendix). The one changed component, perturbing the training trajectories (M03), is standard: the winning operation is the time mask of SpecAugment [[3]](#ref-3), and SpecAugment as a whole (warping, frequency and time masks) had already cut character error from 18.7% to 10.1% on ultrasound and lip-image features of one silent speaker [[4]](#ref-4), one of four earlier articulatory decoders known to perturb their training input (Appendix). The healthy result holds: time masking alone of five perturbations reaches significance, lowering PER from 39.31% to 35.57% speaker-dependent and from 60.06% to 53.71% speaker-independent over eight speakers (Table 2). The patient conclusions rest on one speaker per voicing mode and 20 or 40 test recordings, with no repeated runs, spread or test reported (Sec. 4, Fig. 2), and no condition is silent: every recording carries audible or alaryngeal voicing (Sec. 2).

## Against the field, component by component

### M03 Training: perturbing articulatory training data

**Usual approach:** training on unperturbed recordings; among 364 screened earlier studies with articulatory or muscle-signal records, three perturb their training input: white noise on permanent-magnet articulography [[5]](#ref-5), SpecAugment warping and masking on ultrasound and lip-image features [[4]](#ref-4), and time scaling of acoustic-sensing lip signals [[6]](#ref-6); a fourth, a convolutional classifier of ultrasound tongue gestures, is reported to use extensive augmentation [[7]](#ref-7) (Appendix). The paper moves these operations to EMA flesh-point trajectories and compares five of them.

**State of the art:** the paper's own 2022 values, 56.79% and 29.85% with masking during patient fine-tuning (Fig. 2), are the latest laryngectomee PERs (Appendix); the earlier 56.0% [[2]](#ref-2) had no patient data in training but a language model, shared phrases and silent articulation, so the two are not matched.

The healthy gain, 9.5% and 10.6% relative<!--calc-->, is smaller than the earlier non-acoustic gains of 46% relative for SpecAugment on one speaker with 2342 utterances [[4]](#ref-4) and 25% for time scaling, word error 11.2% to 8.4% on a 54-sentence vocabulary [[6]](#ref-6)<!--calc-->. Tasks, units and data sizes differ, so masking transfers to EMA only at a modest size. The paper's random scaling repeats that time scaling and its 40 Hz sinusoid replaces white input noise [[5]](#ref-5); neither is significant (Table 2). In [concurrent] work, noise on EMA trajectories over three seeds "only mildly improved" synthesized naturalness [[8]](#ref-8).

Standard: the authors call their masking "similar to the time masking in the SpecAugment" (Sec. 3.2.1), and SpecAugment already worked on non-acoustic features [[4]](#ref-4). The finding the field keeps is placement: masking during healthy pretraining raised PER for both patients, from 70.07% to 77.08% and from 34.55% to 42.46%, while masking during fine-tuning lowered it (Fig. 2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences: Harvard (healthy), 132-phrase AAC list (patients) | Prompted read sentences or phrases | – | standard |
| M02 Training-only supervision | Phoneme sequences from the prompt text, CTC | Phone or text labels from the prompt | – | standard |
| M03 Training and adaptation | Time masking and four other perturbations; healthy pretraining, patient fine-tuning | Unperturbed recordings (3) | – | standard |
| M04 Use-time action | Articulation with audible or alaryngeal voicing | Silent or vocalized articulation | – | standard |
| M05 Sensors | NDI Wave EMA, 4 points, 2 dimensions, 100 Hz | EMA flesh points | – | standard |
| M06 Processing and decoding | CNN plus bidirectional GRU, CTC over 39 phonemes | Neural sequence recognizer | – | standard |
| M07 Lexicon and LM | No language model, greedy decoding | Language model or closed vocabulary | – | standard |
| M08 Output | Phoneme sequence | Text or phonemes | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompt text | – | standard |
| M12 Evaluation | PER; t-tests over 8 healthy speakers; no repeated runs reported for patients | Error rate on held-out items | – | standard |
| M13 Device and cost | Two male laryngectomees and 8 healthy speakers | Healthy speakers | – | standard |

## Where the claims outrun the evidence

- "CTM was effective for both healthy and alaryngeal speech" (Sec. 6) generalizes from two patients with no repeated runs or test reported; the authors concede the small data (Sec. 5.2). Trained on healthy speakers only, masking moved patient PER by about one point or less, as the authors note (Sec. 5.2, Fig. 2)<!--calc-->.
- The ranking confounds type with strength: consecutive masking zeroes up to 80 frames in 80% of samples (Sec. 3.2.1), intermittent masking 5 segments of 10 frames (Sec. 3.2.2), each tuned separately (Sec. 3.2). Its explanation (Sec. 5.1) is untested.
- "Improved the SD performance ... by 20.64%" (Sec. 5.2) is percentage points from an 88.7% baseline, 23.3% relative<!--calc-->; masked training alone (68.06%) only matches unmasked pretraining (70.07%, Fig. 2).
- "It is unknown if they also work on extracted features or signals of other modalities (e.g., ultrasound" (Sec. 5.2) contradicts the paper's own citation of image-based augmentation (Sec. 1), which worked on ultrasound-derived features [[4]](#ref-4).
- Healthy data are read aloud (Sec. 2.2) and the two patients, as in [[9]](#ref-9), were recorded with alaryngeal audio (Sec. 2.1); Kim et al.'s patients were silent [[2]](#ref-2).

## What the field needs next

- M03: masking types compared at equal masked fraction, with repeated seeds and paired tests as the [concurrent] EMA study did [[8]](#ref-8).
- M12 and M13: more laryngectomees per voicing mode, per-sentence statistics and a word-level score comparable with [[2]](#ref-2).
- M04: silent mouthing by laryngectomees without alaryngeal voicing.

## Questions for the authors

- Was the t-test paired over the eight speakers' mean PERs or over sentences, and was any correction applied across the five comparisons?
- How many training runs underlie each patient value in Fig. 2, and what is their spread?
- Was mask length tuned for patient data, given that settings came from healthy validation only (Sec. 3.2)?

## Appendix: literature search

- Topic: M03 articulatory-signal-training-augmentation (perturbation of articulatory or muscle-signal training data).
- Inclusion rule: speech decoders (recognition, classification or synthesis) whose input is an articulatory or muscle signal (EMA, permanent-magnet articulography, surface or intramuscular EMG, ultrasound tongue imaging, radar, active acoustic sensing, strain, vibration or contact sensors) that perturb their real training recordings to enlarge or regularize the training set. Lip-video-only and neural recordings, perturbation of the audio or text target, of an intermediate acoustic representation or of test inputs only, synthetic signals, augmentation named only as future work, non-decoders and reviews are excluded; versions of one study count once. Prior means first public before 2022-03; [concurrent] 2022-03 to 2023-03.
- Counts: 8,995 records scanned (7,388 unique studies); M03 slot-filled in 1,526 unique studies; keyword matches on augmentation terms dispositioned one by one: 229 records (197 unique studies); 364 unique studies with articulatory or muscle-signal records and source text, first public through 2021, screened with a second set of synonyms (perturb, random shift, scaling, cropping or masking, added noise). The 364 are records screened, not only decoders (they include reviews, phonetic studies and tongue-contour trackers). Records first public in January-February 2022 and records with no index year were screened with the first keyword set only.
- Usual design among them: input perturbation of any type in 3 of 364 screened earlier studies (confirmed, unique studies): additive noise 1 [[5]](#ref-5), SpecAugment warping and masking 1 [[4]](#ref-4), time scaling 1 [[6]](#ref-6). Time masking appears in 1 of the 3. One further earlier study with no record of its own, Xu et al.'s ultrasound tongue-gesture classifier, is reported by [[7]](#ref-7) to use extensive augmentation, making four. [concurrent]: 3 studies, among them [[8]](#ref-8), an ultrasound corpus and an sEMG voice-parameter study; [later]: 15 studies. 13 records first public through 2021 with no source text (one a review) are excluded from the count.
- Recall: known item, the augmentation prior the target cites [[4]](#ref-4), found (1 of 1). Random sample of 30 screened earlier records checked at their training passages: 0 additional studies perturb training input; one adds noise to test inputs only and is excluded.
- Standing: the later laryngectomy-tested decoders in this topic and in the laryngectomy-participant topic table (an sEMG pilot, a lip-reading application, a myoelectric thesis) report no PER from articulation.
- Read at the deciding passages: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cao, B., Teplansky, K., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., et al. “Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees.” *Proc. Interspeech 2022*, 2022, 3653-3657. doi:[10.21437/Interspeech.2022-10868](https://doi.org/10.21437/Interspeech.2022-10868). [wiki: isca-cao22b-ssaugment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao22b-ssaugment/article.md) [wiki: isca-cao22b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao22b_interspeech/article.md)
2. <a id="ref-2"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2323-2336. doi:[10.1109/TASLP.2017.2758999](https://doi.org/10.1109/TASLP.2017.2758999). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm) [wiki: doi-10.1109-taslp-2017-2758999](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2758999/article.md)
3. <a id="ref-3"></a>Park, D. S., Chan, W., Zhang, Y., Chiu, C., Zoph, B., Cubuk, E. D., et al. “SpecAugment: A Simple Data Augmentation Method for Automatic Speech Recognition.” *Proc. Interspeech 2019*, 2019, 2613-2617. doi:[10.21437/Interspeech.2019-2680](https://doi.org/10.21437/Interspeech.2019-2680). arXiv:[1904.08779](https://arxiv.org/abs/1904.08779).
4. <a id="ref-4"></a>Kimura, N., Su, Z., Saeki, T. “End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge.” *Proc. Interspeech 2020 (Show and Tell)*, 2020, 1025-1026. <https://www.isca-archive.org/interspeech_2020/kimura20_interspeech.html> [wiki: isca-kimura20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kimura20_interspeech/article.md) [wiki: isca-kimura20-sschallenge](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kimura20-sschallenge/article.md)
5. <a id="ref-5"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Proc. Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). [wiki: isca-gonzalez17-magdeep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17-magdeep/article.md) [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md)
6. <a id="ref-6"></a>Luo, J., Wang, J., Cheng, N., Jiang, G., Xiao, J. “End-to-End Silent Speech Recognition with Acoustic Sensing.” *2021 IEEE Spoken Language Technology Workshop (SLT)*, 2021, 606-612. doi:[10.1109/SLT48900.2021.9383622](https://doi.org/10.1109/SLT48900.2021.9383622). arXiv:[2011.11315](https://arxiv.org/abs/2011.11315). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing) [wiki: arxiv-2011.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.11315/article.md)
7. <a id="ref-7"></a>Ji, Y., Liu, L., Wang, H., Liu, Z., Niu, Z., Denby, B. “Updating the Silent Speech Challenge benchmark with deep learning.” *Speech Communication*, 2018, 98, 42-50. doi:[10.1016/j.specom.2018.02.002](https://doi.org/10.1016/j.specom.2018.02.002). arXiv:[1709.06818](https://arxiv.org/abs/1709.06818). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning) [wiki: doi-10.1016-j.specom.2018.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2018.02.002/article.md) [wiki: arxiv-1709.06818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.06818/article.md)
8. <a id="ref-8"></a>Halpern, B. M., Rebernik, T., Tienkamp, T., van Son, R., van den Brekel, M., Wieling, M., et al. “Manipulation of Oral Cancer Speech Using Neural Articulatory Synthesis.” *Proc. Interspeech 2022*, 2022. arXiv:[2203.17072](https://arxiv.org/abs/2203.17072). [concurrent] [wiki: arxiv-2203.17072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.17072/article.md)
9. <a id="ref-9"></a>Cao, B., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., Mau, T., et al. “Investigating Speech Reconstruction for Laryngectomees for Silent Speech Interfaces.” *Proc. Interspeech 2021*, 2021, 651-655. doi:[10.21437/Interspeech.2021-1842](https://doi.org/10.21437/Interspeech.2021-1842). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/investigating-speech-reconstruction-for-laryngectomees-for-silent-speech-interfaces) [wiki: isca-cao21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao21_interspeech/article.md) [wiki: isca-cao21-laryngectomy](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao21-laryngectomy/article.md)
