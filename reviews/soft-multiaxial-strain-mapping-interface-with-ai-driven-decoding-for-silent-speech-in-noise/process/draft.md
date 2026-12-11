# Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise

Hong, S., Yoo, J., Park, S.-M. · Cyborg and Bionic Systems 7, 0536 · 2026 · [doi:10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536)

## Verdict

At publication, 85.8% on 26 words from a neck-worn sensor [[1]](#ref-1) sat below the best earlier neck-worn closed-vocabulary result, 95.25% on 20 words with a textile strain choker [[2]](#ref-2), and below 87.53% on 100 words from face-mounted gauges [[3]](#ref-3); it stands below them today. The sensor (M05) is ahead by design: none of 9 earlier mechanical-sensor speech decoders tracks printed markers with a camera (Appendix), though perpendicular gauge pairs had already given two-axis strain [[3]](#ref-3). The wear-state input to the classifier (M03) is also ahead by design, but no accuracy with and without it is reported (Results, Discussion), so its benefit is asserted, not measured. The split (M12) is incoherent: a per-class random shuffle into five subsets does not keep each of 6 participants on one side. Vocal effort graded in decibels (Fig. 5) implies the words were voiced, not silent.

## Against the field, component by component

### M05 Sensors: transduction and axes

**Usual approach:** resistive or piezoresistive strain with one scalar per channel, 5 of 9 earlier mechanical-sensor speech decoders (Appendix), as in a strain-sensor mask [[4]](#ref-4) and a textile choker [[2]](#ref-2). The paper films a marker-printed silicone film and reads one displacement vector per marker.

**State of the art:** 95.25% on 20 words from a graphene-textile choker in 2024, 3 participants pooled, 80/20 per word [[2]](#ref-2); the target is 9.45 points lower<!--calc-->, on more words and another split, so the sensor's effect on accuracy is not isolated.

The group's earlier optical sensor mapped joint motion, not speech [[5]](#ref-5). "Multiaxial" is less new than claimed: "most previous studies have focused on single-axis capturing" (Results) passes over [[3]](#ref-3), which the paper cites but lists in the sEMG column of Table 1. Gauge factor 3,625 and SNR up to 33.75 dB are bench metrics; no resistive sensor is run on the same users and words. The camera caps sampling at 50 Hz, and the authors attribute Loud-condition errors to expansions "that exceed the sampling capability of the current hardware" (Results). Verdict: ahead (design).

### M03 Training and adaptation: wear state and new users

**Usual approach:** no stated wear or user adaptation, 5 of 9 earlier studies (Appendix); 3 fine-tune or transfer [[3]](#ref-3) [[2]](#ref-2) [[6]](#ref-6) and 1 tests re-attachment only [[4]](#ref-4); none of the 9 feeds a measured wear state to the decoder (Appendix). The paper joins an "initial residual stress map" to the strain features and adds LoRA for a new user.

**State of the art:** in 2024, 92.2% token accuracy after 25 repetitions per word of few-shot fine-tuning on dysarthric patients, with a strain choker [[6]](#ref-6).

Fig. 3 shows strain patterns clustering with the initial map, but no classifier without the map is reported, and re-attachment rests on a 2-week demonstration and an unquantified "over 100 reattachments spanning several months" (Discussion). LoRA gives 80% against 76% for fully connected fine-tuning at 20 samples per class, level with the 80% that [[2]](#ref-2) reached with 15 to 20 samples per class. Verdict: ahead (design); the gain is unmeasured.

### M12 Evaluation: the split

**Usual approach:** random or per-class splits with pooled participants in the closest priors [[2]](#ref-2) [[3]](#ref-3).

**State of the art:** in 2024, cross-user evidence came from fine-tuning new users [[2]](#ref-2) [[6]](#ref-6), as in M03.

The Methods shuffle samples per class into 5 subsets "ensuring that no data originating from the same individual appeared in both the training and testing folds"; with 6 participants, that guarantee does not follow. The paper's own numbers agree: had 85.8% been measured on unseen participants, a new user fine-tuned with 20 samples per class should not drop to 76% or 80%<!--calc-->. This undoes the claim of generalisation across users. The motion test (39.72% while nodding, Fig. 5G) is candid, though "only under static postures" overlooks walking tests at 79.1% [[4]](#ref-4). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same word task | Same task in training and test | – | standard |
| M02 Training-only supervision | Word class labels only | Class labels | – | standard |
| M03 Training and adaptation | Wear-state map as classifier input; LoRA for a new user | No stated wear or user adaptation (5) | [[6]](#ref-6): 92.2% token accuracy after 25 repetitions | ahead |
| M04 Use-time action | Not stated (graded in dB of vocal effort) | Stated production mode | – | not reported |
| M05 Sensors | Camera-tracked marker film, vector per marker, neck choker | Resistive strain, one scalar per channel (5) | [[2]](#ref-2): 95.25%, 20 words, neck choker | ahead |
| M06 Processing and decoding | CNN plus transformer classifier | CNN-based classifier | – | standard |
| M07 Lexicon and LM | Closed set of 26 NATO words | Closed-set classification | – | not applicable |
| M08 Output | Word class, then stored-word TTS | Word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word | Prompted label | – | standard |
| M12 Evaluation | Per-class 5-fold, described as subject-independent | Random or per-class split, participants pooled | – | not reported |
| M13 Device and cost | Raspberry Pi 5, distilled model 3.6 MB | Lab prototype | – | standard |

## Where the claims outrun the evidence

- Silent speech: participants "pronounce" the words at Soft <59 dB to Loud >67 dB (Results, Fig. 5); a throat sensor may then rely on laryngeal vibration.
- Robustness at 90 dB (Fig. 6B) rests on one user's demonstration with no accuracy figure.
- "The highest signal stability reported to date for SSI systems (34 dB)" sets a maximum against ranges from other modalities (Table 1).
- Sentence-level SSI is said to face "clear limitations" (Discussion), while [[6]](#ref-6) reported 4.2% word error rate with a strain choker in 2024.
- The authors call the work a feasibility demonstration and plan more participants, sessions and words [[1]](#ref-1).

## What the field needs next

- M05: the same users and words with a resistive choker and the optical sensor, and vector versus magnitude-only features.
- M03: accuracy with and without the wear-state input across re-attachments and days.
- M12: leave-one-subject-out folds with chance level (3.8% for 26 words<!--calc-->) and per-subject scores.
- M04: mouthed and voiced conditions with a microphone check.

## Questions for the authors

- Were the words voiced, whispered or mouthed in the 85.8% dataset?
- How were 6 participants assigned to 5 folds, and what is accuracy per held-out participant?
- What is accuracy without the initial residual stress map input?

## Appendix: literature search

- M05 wearable-mechanical-speech-sensor-transduction (new topic table). Inclusion rule: speech or silent-speech decoders whose sensor is a skin- or platform-mounted mechanical sensor on the face, jaw or neck; the design compared is the transduction principle and whether a channel reports a scalar or a multi-axis quantity; radar, palatal plates, reviews and studies without a decoder excluded; reports of one study merged by title. Slot-filled 7,329 unique studies; pattern match 29 index keys, 23 studies after merging by title: 14 included (9 prior, 2 [concurrent], 2 date unresolved, the target) and 9 excluded. Design labels (confirmed, 9 prior): resistive strain 5, triboelectric 2, ionic hydrogel 1, piezoelectric 1, optical marker tracking 0; two-axis gauge pairs 1 [[3]](#ref-3). Usual design: resistive strain, 5 of 9 (confirmed). State of the art: [[2]](#ref-2). Read in full for this topic: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Cited by the target but outside the collection: Ding 2022, Wei 2019, Tao 2017, Dinh Le 2019, Liu 2023, Cheng 2023, Yang 2023, Che 2024, and the group's joint-motion optical sensor [[5]](#ref-5); the target's Table 1 labels every earlier SSI column as electric sensing. Known-item recall 1.0 (4 seeds).
- M03 wearable-mechanical-speech-decoder-wear-and-user-adaptation (new topic table). Inclusion rule: the same population; the design compared is how the decoder handles wear and new users, labelled from the main text of each study. Design labels (confirmed, 9 prior): none stated 5, fine-tuning or transfer 3, re-attachment test only 1, wear-state input 0. Usual design: none stated, 5 of 9 (confirmed). State of the art: [[6]](#ref-6). Read in full for this topic: [[6]](#ref-6), [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise.bib](soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise.bib).

1. <a id="ref-1"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). Target. Published online 2026-03-23. [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md) [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: pmc-13006734-strainssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-strainssi/article.md)
2. <a id="ref-2"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
3. <a id="ref-3"></a>Kim, T., Shin, Y., Kang, K., Kim, K., Kim, G., Byeon, Y., et al. “Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces.” *Nature Communications*, 2022, 13, 5815. doi:[10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in) [wiki: pmc-9530138-straingauges](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straingauges/article.md) [wiki: pmc-9530138-sinm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-sinm/article.md) [wiki: pmc-9530138-straintssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straintssi/article.md) [wiki: doi-10.1038-s41467-022-33457-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33457-9/article.md)
4. <a id="ref-4"></a>Kunimi, Y., Ogata, M., Hiraki, H., Itagaki, M., Kanazawa, S., Mochimaru, M. “E-MASK: A Mask-Shaped Interface for Silent Speech Interaction with Flexible Strain Sensors.” *Proc. Augmented Humans International Conference 2022 (AHs 2022)*, 2022, 26-34. doi:[10.1145/3519391.3519399](https://doi.org/10.1145/3519391.3519399). Prior. [wiki: doi-10.1145-3519391.3519399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3519391.3519399/article.md)
5. <a id="ref-5"></a>Hong, S., Rachim, V. P., Baek, J., Park, S. “Real-time multiaxial strain mapping using computer vision integrated optical sensors.” *npj Flexible Electronics*, 2023, 7, 30. doi:[10.1038/s41528-023-00264-1](https://doi.org/10.1038/s41528-023-00264-1). Prior; same group; strain mapping of joint motion, no speech decoding.
6. <a id="ref-6"></a>Tang, C., Gao, S., Li, C., Yi, W., Jin, Y., Zhai, X., et al. “Wearable intelligent throat enables natural speech in stroke patients with dysarthria.” *Nature Communications*, 2026, 17, 293. doi:[10.1038/s41467-025-68228-9](https://doi.org/10.1038/s41467-025-68228-9). arXiv:[2411.18266](https://arxiv.org/abs/2411.18266). Prior; first public as arXiv:2411.18266. [wiki: arxiv-2411.18266](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.18266/article.md) [wiki: doi-10.1038-s41467-025-68228-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-68228-9/article.md) [wiki: pmc-12816716-intelligent-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12816716-intelligent-throat/article.md)
