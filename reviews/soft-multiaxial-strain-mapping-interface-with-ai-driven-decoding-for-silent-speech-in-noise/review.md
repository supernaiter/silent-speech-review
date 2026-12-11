# Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise

Hong, S., Yoo, J., Park, S.-M. · Cyborg and Bionic Systems 7, 0536 · 2026 · [doi:10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536)

## Verdict

At publication, 85.8% on 26 words from a neck-worn sensor [[1]](#ref-1) sat below the best earlier wearable closed-vocabulary results: 95.25% on 20 words from a textile strain choker, 3 participants pooled with an 80/20 split per word [[2]](#ref-2), and 97.4% on 93 words from lip and chin motion sensors, per-participant models trained on 30% of samples [[3]](#ref-3); it stands below them today. The sensor (M05) is ahead as a first: no earlier wearable speech decoder reads a marker-printed film with a worn close-range camera (Appendix), though two-axis gauges [[4]](#ref-4) and three-axis inertial sensing [[3]](#ref-3) already gave more than one axis per site. The wear-state input (M03) is ahead by design, but no accuracy with and without it is reported (Fig. 4, Discussion), so its benefit is asserted, not measured. The participant assignment of the claimed subject-independent split (M12) is given neither in the Methods nor in the released code. Vocal effort graded in decibels (Fig. 5) shows voiced speech in the robustness tests; the production mode of the 85.8% dataset is not stated.

## Against the field, component by component

### M05 Sensors: transduction and axes

**Usual approach:** resistive or piezoresistive strain with one scalar per channel, 5 of 12 earlier wearable skin-motion speech decoders (Appendix), as in a strain-sensor mask [[5]](#ref-5) and a textile choker [[2]](#ref-2); two used inertial units [[3]](#ref-3) and one an eyewear infrared distance sensor [[6]](#ref-6). The paper films a marker-printed silicone film and reads one displacement vector per marker.

**State of the art:** 95.25% on 20 words from a neck-worn choker in 2024 [[2]](#ref-2); the target is 9.45 points lower<!--calc-->, on more words and another split, so the sensor's effect on accuracy is not isolated.

The sensor is the group's 2023 joint-motion sensor [[7]](#ref-7); what is new is its use for speech. "Most previous studies have focused on single-axis capturing" (Results) passes over [[4]](#ref-4), which the paper cites but lists in the sEMG column of Table 1, and [[3]](#ref-3). The paper runs no second sensor on the same users and words. Processing latency limits the system to 50 Hz (Discussion), and the authors attribute Loud-condition errors to expansions "that exceed the sampling capability of the current hardware" (Results). Verdict: ahead (first demonstration for speech).

### M03 Training and adaptation: wear state and new users

**Usual approach:** no stated wear or user adaptation, 6 of 12 earlier studies (Appendix); 3 fine-tune or transfer [[4]](#ref-4) [[2]](#ref-2) [[8]](#ref-8), 2 test re-attachment only [[5]](#ref-5) [[6]](#ref-6). The closest prior design, [[3]](#ref-3), removes sensor misalignment by an online geometric calibration at donning; none of the 12 feeds a measured wear state into the classifier as a learned input (Appendix), as the paper does with its "initial residual stress map".

**State of the art:** – as of 2026; earlier new-user tests use other vocabularies [[2]](#ref-2) [[8]](#ref-8).

Fig. 3 shows strain patterns clustering with the initial map, but no classifier without the map is reported, and re-attachment rests on a 2-week demonstration and an unquantified "over 100 reattachments spanning several months" (Discussion). LoRA gives 80% on 26 words against 76% for fully connected fine-tuning at 20 samples per class (Fig. 4G); [[2]](#ref-2) reported 80% with 15 to 20 samples per class on 5 words, so the tasks differ in class count. Verdict: ahead (design); the gain is unmeasured.

### M12 Evaluation: the split

**Usual approach:** random splits with pooled or per-participant data in the closest priors [[2]](#ref-2) [[4]](#ref-4) [[3]](#ref-3).

**State of the art:** – as of 2026; no earlier study matches the vocabulary and split (Appendix).

The Methods apply "the partitioning procedure separately to each class while simultaneously enforcing subject-level separation", with 80/20 folds. Whole-participant folds over 6 participants would not all be 20%, and holding participants out per class would leave their other words in training, where the wear-state map carries each person's fit<!--calc-->. The released code holds only the real-time script, so the cross-user claim rests on an unreproducible split. The claim that "prior work has largely evaluated performance only under static postures" (Results) passes over walking tests [[5]](#ref-5) [[6]](#ref-6). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same word task | Same task in training and test | – | standard |
| M02 Training-only supervision | Word class labels only | Class labels | – | standard |
| M03 Training and adaptation | Wear-state map as classifier input; LoRA for a new user | No stated wear or user adaptation (6) | – | ahead |
| M04 Use-time action | Not stated (graded in dB of vocal effort) | Stated production mode | – | not reported |
| M05 Sensors | Worn camera on marker film, vector per marker, neck choker | Resistive strain, one scalar per channel (5) | [[2]](#ref-2): 95.25%, 20 words, 3 participants pooled, 80/20 per word | ahead |
| M06 Processing and decoding | CNN plus transformer classifier | CNN-based classifier | – | standard |
| M07 Lexicon and LM | Closed set of 26 NATO words | Closed-set classification | – | not applicable |
| M08 Output | Word class, then stored-word TTS | Word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word | Prompted label | – | standard |
| M12 Evaluation | Per-class 5-fold, described as subject-independent | Random or per-class split, participants pooled | – | not reported |
| M13 Device and cost | Raspberry Pi 5, distilled model 3.6 MB | Lab prototype | – | standard |

## Where the claims outrun the evidence

- Robustness at 90 dB (Fig. 6B) rests on one user's demonstration with no accuracy figure.
- "The highest signal stability reported to date for SSI systems (34 dB)" sets a maximum against ranges from other modalities (Table 1).
- Sentence-level SSI is said to face "clear limitations" (Discussion), while [[8]](#ref-8) reported 4.2% word error rate with a strain choker in 2024, in five dysarthric patients after fine-tuning, with language-model correction.
- The authors call the work a feasibility demonstration and plan more participants, sessions and words [[1]](#ref-1).

## What the field needs next

- M05: the same users and words with a resistive choker and the optical sensor; vector versus magnitude-only features.
- M03: accuracy with and without the wear-state input across re-attachments and days.
- M12: leave-one-subject-out folds with chance level (3.8% for 26 words<!--calc-->) and per-subject scores.
- M04: mouthed and voiced conditions with a microphone check.

## Questions for the authors

- Were the words voiced, whispered or mouthed in the 85.8% dataset?
- How were 6 participants assigned to 5 folds, and what is accuracy per held-out participant?
- What is accuracy without the initial residual stress map input?

## Appendix: literature search

- M05 wearable-mechanical-speech-sensor-transduction (new topic table). Inclusion rule: speech or silent-speech decoders whose sensor is worn on the skin of the face, jaw or neck and measures skin or articulator motion (strain, piezoresistive, piezoelectric, triboelectric, ionic hydrogel, inertial, worn infrared distance or worn optical marker sensing); the design compared is the transduction principle and whether a channel reports a scalar or a multi-axis quantity. External cameras, including marker motion capture filmed from a distance, are not worn and are excluded, as are radar, palatal plates, electrophysiological or biomagnetic muscle signals, reviews, datasets and studies without a decoder; reports of one study merged by title. Slot-filled 7,329 unique studies; pattern match 29 index keys plus 29 full-text keyword matches over the whole collection (marker, motion-capture, infrared, inertial and optical-sensor terms near speech-recognition terms), all decided: 19 included studies (12 prior, 5 [concurrent], 1 date unresolved, the target) and 23 excluded. Design labels (confirmed, 12 prior): resistive strain 5, triboelectric 2, inertial 2, ionic hydrogel 1, piezoelectric 1, infrared distance 1, worn optical marker tracking 0; more than one axis per site 3. Usual design: resistive strain, 5 of 12 (confirmed). State of the art: [[2]](#ref-2). Read in full for this topic: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6). Cited by the target but outside the collection: Ding 2022, Wei 2019, Tao 2017, Dinh Le 2019, Liu 2023, Cheng 2023, Yang 2023, Che 2024, and the group's joint-motion optical sensor [[7]](#ref-7). Known-item recall 1.0 (6 seeds).
- M03 wearable-mechanical-speech-decoder-wear-and-user-adaptation (new topic table). Inclusion rule: the same population; the design compared is how the decoder handles wear and new users, labelled from the main text of each study. Design labels (confirmed, 12 prior): none stated 6, fine-tuning or transfer 3, re-attachment test only 2, geometric misalignment calibration at donning 1 [[3]](#ref-3), learned wear-state input 0. Usual design: none stated, 6 of 12 (confirmed). Read in full for this topic: [[8]](#ref-8), [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3), [[6]](#ref-6). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). Target. Published online 2026-03-23. [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md) [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: pmc-13006734-strainssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-strainssi/article.md)
2. <a id="ref-2"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
3. <a id="ref-3"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10, eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). Prior. [wiki: pmc-11204283-lip-mocap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-lip-mocap/article.md)
4. <a id="ref-4"></a>Kim, T., Shin, Y., Kang, K., Kim, K., Kim, G., Byeon, Y., et al. “Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces.” *Nature Communications*, 2022, 13, 5815. doi:[10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in) [wiki: pmc-9530138-straingauges](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straingauges/article.md) [wiki: pmc-9530138-sinm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-sinm/article.md) [wiki: pmc-9530138-straintssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straintssi/article.md) [wiki: doi-10.1038-s41467-022-33457-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33457-9/article.md)
5. <a id="ref-5"></a>Kunimi, Y., Ogata, M., Hiraki, H., Itagaki, M., Kanazawa, S., Mochimaru, M. “E-MASK: A Mask-Shaped Interface for Silent Speech Interaction with Flexible Strain Sensors.” *Proc. Augmented Humans International Conference 2022 (AHs 2022)*, 2022, 26-34. doi:[10.1145/3519391.3519399](https://doi.org/10.1145/3519391.3519399). Prior. [wiki: doi-10.1145-3519391.3519399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3519391.3519399/article.md)
6. <a id="ref-6"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Sensor.” *Sensors*, 2024, 24(22), 7368. doi:[10.3390/s24227368](https://doi.org/10.3390/s24227368). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi) [wiki: pmc-11598394-eyewear-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11598394-eyewear-ssi/article.md)
7. <a id="ref-7"></a>Hong, S., Rachim, V. P., Baek, J., Park, S. “Real-time multiaxial strain mapping using computer vision integrated optical sensors.” *npj Flexible Electronics*, 2023, 7, 30. doi:[10.1038/s41528-023-00264-1](https://doi.org/10.1038/s41528-023-00264-1). Prior; same group; strain mapping of joint motion, no speech decoding.
8. <a id="ref-8"></a>Tang, C., Gao, S., Li, C., Yi, W., Jin, Y., Zhai, X., et al. “Wearable intelligent throat enables natural speech in stroke patients with dysarthria.” *Nature Communications*, 2026, 17, 293. doi:[10.1038/s41467-025-68228-9](https://doi.org/10.1038/s41467-025-68228-9). arXiv:[2411.18266](https://arxiv.org/abs/2411.18266). Prior; first public as arXiv:2411.18266. [wiki: arxiv-2411.18266](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.18266/article.md) [wiki: doi-10.1038-s41467-025-68228-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-68228-9/article.md) [wiki: pmc-12816716-intelligent-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12816716-intelligent-throat/article.md)
