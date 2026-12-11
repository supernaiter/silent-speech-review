# Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics

Heejin Choi, Sungmin Jung, Jangjay Sohn, Chang-Hwan Im. Research Square preprint, 2026. [doi:10.21203/rs.3.rs-10442598/v1](https://doi.org/10.21203/rs.3.rs-10442598/v1)

## Verdict

No earlier system shares this task: 92.30% on 100 silent words with five of ten face and neck accelerometers (20 participants, session split) [[1]](#ref-1) sits below the same group's 95.58% on 40 words with four accelerometers [[2]](#ref-2) and 97.4% on 93 words from lip and chin inertial sensors (random 30/70 split, sound recorded) [[3]](#ref-3), but vocabularies and protocols differ, and it is still the only result on its word set (Appendix). The changed component, an exhaustive search over all 1,023 subsets of ten accelerometer sites, is standard: scoring subsets with trained decoders is the usual design (8 of 22 earlier studies, Appendix), and a 2018 search over all 2047 subsets of 11 face and neck EMG sensors reported the best subset per size [[4]](#ref-4). Its claim to be the first systematic placement study holds only for accelerometers, and there the same group had compared five sites [[2]](#ref-2) (Appendix). The regional-coverage strategy compares group maxima of unequal groups on the test folds that chose them, and coverage is tied to single-site quality, so the 1.01-point lead of full coverage at five sensors is not shown to come from coverage<!--calc-->. Transfer is untested: re-attachment is not stated (Sec. 2.2.2), and a second word set changed the best five-sensor set (Table 7).

## Against the field, component by component

### M05 Sensors: site count and placement

**Usual approach:** worn-sensor decoders that reduce their sensor set mostly score subsets with trained decoders, 8 of 22 earlier studies (Appendix), from greedy selection over 120 electrodes [[5]](#ref-5) to exhaustive search over 11 sensors [[4]](#ref-4). The paper runs the exhaustive variant on ten accelerometers and groups sites into labial, buccal-mandibular and submental regions.

**State of the art:** nothing else reports this task (Appendix), so the gap has no sign, then or now. The closest design remains the 2018 search, best 8 of 11 sensors at 10.4% WER on subvocal speech [[4]](#ref-4). Two face inertial sensors reached 97.4% on 93 words in 2024 [[3]](#ref-3), but on a random sample split with sound recorded, which does not show five sites to be too many.

Region comparisons are rare, not new: 2 of 22 earlier studies compare regions, neck-only against neck-and-face EMG [[6]](#ref-6) and face-only against around-ear magnetometers, 71.45% against 74.87% on 12 silent commands [[7]](#ref-7). The same group had dropped a zygomatic site from five [[2]](#ref-2) and added an under-chin site [[8]](#ref-8) (Sec. 1). New are the accelerometer scale and the region grouping. Verdict: standard. Randomizing which side carried Sensors 1 to 5 (Sec. 2.1.1) is a sound control.

### M12 Evaluation: selecting and comparing on the same test folds

**Usual approach:** subset studies pick the best combination from the accuracies they report [[4]](#ref-4); the paper does the same and tests group bests against each other (Sec. 2.4).

**State of the art:** the [concurrent] 2026 ranking of all 70 four-of-eight EMG subsets also chooses on reported accuracies [[9]](#ref-9); the paper is level with the field.

The coverage conclusion compares group maxima. At three sensors the groups hold 6, 78 and 36 sets (Sec. 2.4.2): the single-region maximum trails the two-region one by 2.71 points, yet the three-region maximum only ties it (90.98% against 90.95%, p = 0.75)<!--calc-->. At five sensors 204 of 252 subsets span all regions and 48 span two; the larger group wins by 1.01 points (p = 0.0009), and a maximum over 4.25 times as many candidates is expected to be higher with no regional effect<!--calc-->. Base rates carry the consistency claim (Sec. 4): 81% of five-sensor and 93% of six-sensor subsets span all regions<!--calc-->. Coverage is also tied to quality: a five-sensor set missing a region must lose Sensor 7 (85.69% alone), Sensors 4 and 8 (81.47% and 79.44%) or Sensor 5 (77.32%) (Sec. 4). The authors' point that the best pair {7, 8} does not extend to the best triple {1, 4, 5} (Sec. 4) favors coverage but rests on one triple. Verdict: standard, as the field selects the same way; raised because it undoes the coverage claim.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted silent repetitions, five sessions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Subject-dependent, three sessions to train | Per-speaker training | – | standard |
| M04 Use-time action | Silent English words, 20 Korean speakers | Silent articulation by healthy speakers | – | standard |
| M05 Sensors | Ten face and neck accelerometers, all 1,023 subsets scored, five kept | Subsets scored with trained decoders (8) | – | standard |
| M06 Processing and decoding | CNN-BiLSTM from the 2023 system | Neural network classifier | – | standard |
| M07 Lexicon and LM | None, closed set of 100 words | None (closed set) | – | not applicable |
| M08 Output | Word class | Word or phrase class | – | standard |
| M09 Confirmation | Predicted word shown in a demonstration video | None | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word labels | Prompted labels | – | standard |
| M12 Evaluation | Session folds; sets chosen and compared on the same test folds | Selection on reported accuracies | – | standard |
| M13 Device and cost | Wired sensors, shoulder units, Wi-Fi to a PC | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- **First placement study.** Claimed in Secs. 1 and 4; true for accelerometers only, and the design matches the 2018 EMG search [[4]](#ref-4), which the paper cites only as a recognizer (Sec. 1).
- **A general strategy.** On the second word set the best five-sensor set changed (Table 7); the "generalizable design strategy" (Sec. 4) rests on coverage that most large subsets have anyway.
- **One set for all users.** For 8 of 20 participants their own best set is significantly better (Fig. 11)<!--calc-->; the authors raise this themselves (Sec. 4).
- **The reduced {5, 7, 8} set** was picked after all results were known, and its 90.14% and 89.82% come from the same data (Sec. 4).

## What the field needs next

- M05: compare sets of matched single-site accuracy that differ only in region count.
- M12: choose the set on some participants or sessions and report it on others; compare group means, not maxima.
- M13: re-attach the sensors on another day and retest the five sites.
- M03: test the efficient set across speakers, the authors' stated next step (Sec. 4).

## Questions for the authors

- Were the sensors re-attached between the five sessions, and were sessions on separate days?
- What are the mean accuracies of the full- and partial-coverage five-sensor groups?
- How does the efficient set score when chosen without the data it is tested on?

## Appendix: literature search

Setting: speech decoders (recognition or synthesis, silent or voiced) from sensors worn on the face, neck or ear that record muscle activity or skin motion (surface EMG, accelerometers or inertial units, wearable magnetometers) and that evaluate reduced sensor subsets, rank sites or compare placements; strain, piezoelectric and triboelectric films, radar, video, ultrasound and articulography are outside, because the target frames its comparison against surface EMG. Candidates: the keyword candidates of the two topics below and every work in the target reference list, versions merged by title, same-group papers counted as separate designs. Prior = first public before 2026-01 (target posted 2026-07-23); [concurrent] 2026-01 to 2027-01.

- **M05 / emg-speech-electrode-subset.** Inclusion rule (topic table): surface-EMG speech studies that evaluate a reduced electrode subset or rank electrodes, by how the subset is chosen; widened here to the setting above. Counts: 7,329 slot-filled (papers with any sensor entry, not topic-specific); 42 unique studies by keyword matches in the main text. Dated population: 22 earlier unique studies (19 surface EMG, 2 accelerometer, 1 magnetometer). Designs: subsets scored with trained decoders 8 (exhaustive over every subset size 2: Colby et al. 2009 and [[4]](#ref-4); partial or greedy 6: Deng et al. 2014, Meltzner et al. 2017, [[5]](#ref-5), Zhu et al. 2024, [[2]](#ref-2), [[7]](#ref-7)); single-channel ranking 4; information-theoretic or association ranking 2; fixed removals or additions 3 ([[6]](#ref-6), [[8]](#ref-8), Tang et al. 2025); array-guided site selection 1; unresolved 4. Region-level comparisons: 2 of 22 ([[6]](#ref-6), [[7]](#ref-7)). Usual design: subsets scored with trained decoders, 8 of 22 (confirmed, unique studies). [concurrent]: [[9]](#ref-9); Kaushal et al. 2026, unsupervised selection per subject. Known-item recall, three EMG subset studies in the target reference list: 2 of 3 (0.67); the missed one, [[4]](#ref-4), was added to the population.
- **M05 / wearable-inertial-silent-speech-sensing.** Inclusion rule (topic table): silent-speech studies with wearable accelerometers, gyroscopes or inertial units on the face, jaw or neck, by the inertial quantity used and whether sensor count, subsets or axes are compared. Counts: 7,329 slot-filled; 13 unique studies by keyword matches plus 8 found only in the main text, 20 unique. Of these, [[7]](#ref-7) enters the population; [[3]](#ref-3) and Xie et al. 2025 (six face accelerometers) compare no subsets and are excluded from the count; [[2]](#ref-2) and [[8]](#ref-8) enter from the target reference list and have no source text in the collection. Nearest inertial word result: 97.4% on 93 words [[3]](#ref-3); no other result on the target's word set. Known-item recall, two inertial systems in the target reference list: 2 of 2 (1.0).

Read in full or at the matching passage: [[4]](#ref-4), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[5]](#ref-5) (topic table).

## References

Numbered by first citation. BibTeX in the same order and keys: [efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces.bib](efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces.bib).

1. <a id="ref-1"></a>Choi, H., Jung, S., Sohn, J., Im, C. “Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-10442598/v1](https://doi.org/10.21203/rs.3.rs-10442598/v1). Target. [wiki: rs-10442598-accssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10442598-accssi/article.md)
2. <a id="ref-2"></a>Kwon, J., Nam, H., Chae, Y., Lee, S., Kim, I. Y., Im, C. “Novel three-axis accelerometer-based silent speech interface using deep neural network.” *Engineering Applications of Artificial Intelligence*, 2023, 120, 105909. doi:[10.1016/j.engappai.2023.105909](https://doi.org/10.1016/j.engappai.2023.105909). Cited by the target (Sec. 1); no source text in the collection.
3. <a id="ref-3"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10(26), eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). [wiki: doi-10.1126-sciadv.ado9576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.ado9576/article.md) [wiki: pmc-11204283-liplang-wearable](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-liplang-wearable/article.md) [wiki: pmc-11204283-lip-mocap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-lip-mocap/article.md) [wiki: pmc-11204283-wearlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlip/article.md) [wiki: pmc-11204283-wearlipiface](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlipiface/article.md)
4. <a id="ref-4"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
5. <a id="ref-5"></a>Zhu, M., Zhang, H., Wang, X., Wang, X., Yang, Z., Wang, C., et al. “Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography.” *Journal of Neural Engineering*, 2021, 18(1), 016005. doi:[10.1088/1741-2552/abca14](https://doi.org/10.1088/1741-2552/abca14). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-optimizing-electrode-configurations-for-silent-speech-recognition-based-on-high-density-surf) [wiki: doi-10.1088-1741-2552-abca14](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abca14/article.md)
6. <a id="ref-6"></a>Wu, P., Kaveh, R., Nautiyal, R., Zhang, C., Guo, A., Kachinthaya, A., et al. “Towards EMG-to-Speech with a Necklace Form Factor.” *Proc. Interspeech 2024*, 2024. arXiv:[2407.21345](https://arxiv.org/abs/2407.21345). [wiki: doi-10.48550-arxiv.2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.48550-arxiv.2407.21345/article.md) [wiki: arxiv-2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21345/article.md)
7. <a id="ref-7"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv (preprint)*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-with-wearable-magnetometers) [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
8. <a id="ref-8"></a>Kwon, J., Hwang, J., Sung, J. E., Im, C. “Speech synthesis from three-axis accelerometer signals using conformer-based deep neural network.” *Computers in Biology and Medicine*, 2024, 182, 109090. doi:[10.1016/j.compbiomed.2024.109090](https://doi.org/10.1016/j.compbiomed.2024.109090). Cited by the target (Sec. 1); no source text in the collection.
9. <a id="ref-9"></a>Hwang, I., Lee, J., Lee, K. “EMG-to-Speech with Fewer Channels.” *arXiv preprint*, 2026. arXiv:[2602.06460](https://arxiv.org/abs/2602.06460). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-with-fewer-channels) [wiki: arxiv-2602.06460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.06460/article.md)
