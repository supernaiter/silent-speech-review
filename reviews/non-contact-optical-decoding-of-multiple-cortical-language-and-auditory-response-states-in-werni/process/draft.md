# Non-contact optical decoding of multiple cortical language and auditory response states in Wernicke's area

Natalya Segal, Daniel Rubinstein, Moshe Bar, Yehor Krapovnytskyi, Sergey Agdarov, Yafim Beiderman, Zeev Zalevsky. Research Square (preprint), 2026. [doi:10.21203/rs.3.rs-10789510/v1](https://doi.org/10.21203/rs.3.rs-10789510/v1)

## Verdict

This is the first decoder of more than two heard-sound states from a sensor at a distance from the head (Appendix): 96.65% macro-accuracy over five classes on 160 ms segments [[1]](#ref-1), where the closest earlier multi-class decoder with languages and music among its classes reached 21.35% over six classes from fNIRS in 2021 [[2]](#ref-2) and the only earlier remote decoder separated two languages at 89% [[3]](#ref-3); no later work outside the same group has repeated it (Appendix). The figures are not like-for-like: the fNIRS study presents categories in pseudo-randomized order, while here each 10 s clip holds one class and the recording order is not reported. Widening the output to five states (M08) is ahead as a first demonstration; the encoder pretrained on Broca's-area inner speech (M03) is standard, because no run without it is reported and the same transfer appeared in the group's [concurrent] binary preprint [[4]](#ref-4). The evaluation (M12) is behind and undoes the reading that the classes reflect language processing in Wernicke's area: no control site was analysed for the five-class data, and the cited forehead control ranked the two languages in reverse (AUC 0.19) rather than at chance. As in the group's Broca's-area study [[5]](#ref-5), the paper shows that recordings of different classes differ, not that the difference is cortical.

## Against the field, component by component

### M08 Output: five heard-sound states

**Usual approach:** 6 of 7 earlier decoders of heard-sound categories use MEG or fMRI and 1 uses fNIRS, none a remote sensor; 3 of the 7 separate three or more categories (Appendix). The paper decodes five states from laser speckle.

**State of the art:** 21.35% over six classes including English, non-English and music (2021, fNIRS, chance 16.7%) [[2]](#ref-2); the only earlier remote decoder is the group's two-class study (2025, 89%, tested hours after training) [[3]](#ref-3).

No earlier remote system separated three or more heard states (Appendix), so M08 is ahead as a first demonstration, repeated over 13 participants (Table 1) and in a four-class set of 14 (96.05%, Fig. 7). The lead is itself a warning: a 75-point gap over hemodynamic decoding of similar categories, from a signal the paper attributes to "minute surface tilts associated with cerebral hemodynamics" (Methods)<!--calc-->.

### M03 Training and adaptation: borrowed encoder

**Usual approach:** per-participant training, as in the group's earlier study with 10 morning videos per class [[3]](#ref-3); here a frozen encoder pretrained on other people's Broca's-area inner speech plus 4 s or 2 s per class.

**State of the art:** the group's [concurrent] preprint (2026) uses the same encoder for English against Swedish: 95.69% with 20 s per class [[4]](#ref-4); here 96.65% and 93.10% (Tables 1 and 2).

The claim that "cross-regional transfer extends from binary to multi-class decoding" (Abstract) rests on no comparison: no classifier on raw frames, on an untrained encoder or on Wernicke's-area pretraining is reported on the same split (Tables 1, 2 and 4). M03 is standard.

### M12 Evaluation: one class per clip, no control site

**Usual approach:** classes interleaved or randomized within each run in 6 of 7 earlier heard-sound decoders (Appendix), e.g. randomized mini blocks that "ensured that no block and run order effects appeared" [[6]](#ref-6), random order [[7]](#ref-7), and speech and silence alternating in an audiobook with test sessions on another day [[8]](#ref-8). Here each 10 s clip holds one class, and neither clip order nor test session is reported (Methods).

**State of the art:** 21.35% over six interleaved categories (2021) [[2]](#ref-2).

One class per block is a known confound: for five imagined words, 71.65% within one block per word fell to 62.94% with two blocks mixed [[9]](#ref-9). The group itself found thresholds "varied across subjects and recording sessions due to differences in lighting conditions and camera gain" [[3]](#ref-3); such clip-level differences separate 160 ms segments of different clips as well as a brain state would<!--calc-->. The forehead control is cited, not measured: it covers only the earlier English-Swedish data (Methods), with AUC 0.19 [[3]](#ref-3) and 0.26 [[4]](#ref-4), which orders 81% of pairs correctly once labels are swapped<!--calc-->. M12 is behind four read earlier studies (best comparable work [[2]](#ref-2)), and this undoes the conclusion that the classes reflect language-related cortical processing.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to one stimulus class per 10 s clip | Listening to interleaved stimuli | – | standard |
| M02 Training-only supervision | Class labels; unlabelled pretraining | Class labels | – | standard |
| M03 Training and adaptation | Encoder pretrained on others' Broca inner speech; 2-4 s per class | Per-participant training | – | standard |
| M04 Use-time action | Listening to native, English, Swedish, music; silence | Listening to heard sounds | – | standard |
| M05 Sensors | 532 nm laser speckle, defocused camera, 1000 fps | Scanner or contact sensors | – | standard |
| M06 Processing and decoding | Frozen video encoder, four 40 ms embeddings, boosted trees | Per-study classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Five-class heard-state label | Heard-sound category label from scanner or contact sensors (7) | [[2]](#ref-2) (2021): 21.35%, six heard categories, fNIRS, interleaved | ahead |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Stimulus class of each clip | Stimulus identity | – | standard |
| M12 Evaluation | One class per clip; order and test session unreported; no control site | Classes interleaved or randomized within each run (6) | [[2]](#ref-2) (2021): 21.35%, six heard categories, fNIRS, interleaved | behind |
| M13 Device and cost | Laboratory, head stabilization, eye protection | Laboratory | – | standard |

## Where the claims outrun the evidence

- The authors concede unmatched native-language stimuli and a room that was not soundproof, yet read music-versus-speech separation as "distinct cortical processing states" [[1]](#ref-1).
- The four-class set is "an additional cohort" (Results), but 13 of its 14 participants are the five-class participants (Table 3)<!--calc-->.
- Methods give 9 autoencoders, but Table 1 lists 10 excluded subjects<!--calc-->.
- The physiological origin was not measured, yet the Abstract reports "classification of cortical responses" [[1]](#ref-1).

## What the field needs next

- M12: the five classes in randomized order within each run, a later test session, and forehead recordings of the same protocol.
- M03: the same split from raw frames and an untrained encoder.

## Questions for the authors

- In what order, and in how many sessions, were the clips recorded?
- What does the pipeline give on forehead recordings, or with labels shuffled across clips?

## Appendix: literature search

- **M08 / heard-sound-category-decoder-class-set.** Inclusion rule: decoders whose classes are categories of a heard sound (speech in different languages or of different intelligibility, music, silence or rest, other sound categories), from brain or head signals with any sensor, reporting a classification result; prior = first public before 2026-03-08, [concurrent] = 2026-03-08 to 2027-03-08; versions and reports of one study once; produced, attempted or imagined speech, words, phonemes, tones or phonetic contrasts as classes, encoding or tracking analyses without a category classifier, animal recordings, reviews and datasets without their own decoder, and sensors on the face, mouth or tongue excluded. Collection counts: 3,268 studies with the slot filled; 111 unique studies from the record keyword pattern; 95 main-text keyword matches among brain-signal entries, each checked at the matching passage; every candidate decided. Prior population: 7 studies; sensor: scanner (MEG or fMRI) 6, contact (fNIRS) 1, remote 0; classes: three or more 3, two 3, not classified 1. Date unresolved: 1 (MEG, two classes). [concurrent]: 2 (the group's binary speckle preprint [[4]](#ref-4); an intracranial dataset, two classes). Keyword matches for speckle outside the same group are ultrasound, radar or lip-reading entries. Same-group remote work outside the collection: [[3]](#ref-3) (prior, two classes). Known-item recall 1.0 (4 seeds). Read: [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3).
- **M12 / heard-sound-category-decoder-class-order.** Inclusion rule: the M08 population. Design counts (confirmed): classes interleaved or randomized within each run 6 of 7 (4 read; 2 on the same audiobook recordings as [[8]](#ref-8)); not classified 1; one class per clip with the order unreported 0; test sessions recorded on another day 1 of 7. Deciding prior outside the population on block order: [[9]](#ref-9). Known-item recall 1.0 (4 seeds). Read: [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [non-contact-optical-decoding-of-multiple-cortical-language-and-auditory-response-states-in-werni.bib](non-contact-optical-decoding-of-multiple-cortical-language-and-auditory-response-states-in-werni.bib).

1. <a id="ref-1"></a>Segal, N., Rubinstein, D., Bar, M., Krapovnytskyi, Y., Agdarov, S., Beiderman, Y., et al. “Non-contact optical decoding of multiple cortical language and auditory response states in Wernicke's area.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-10789510/v1](https://doi.org/10.21203/rs.3.rs-10789510/v1). Target; Research Square preprint v1, posted 2026-09-08 [wiki: doi-10.21203-rs.3.rs-10789510-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10789510-v1/article.md)
2. <a id="ref-2"></a>Yoo, S., Santosa, H., Kim, C., Hong, K. “Decoding Multiple Sound-Categories in the Auditory Cortex by Neural Networks: An fNIRS Study.” *Frontiers in Human Neuroscience*, 2021, 15, 636191. doi:[10.3389/fnhum.2021.636191](https://doi.org/10.3389/fnhum.2021.636191). [wiki: pmc-8113416-fnirssoundcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8113416-fnirssoundcat/article.md)
3. <a id="ref-3"></a>Segal, N., Kalyuzhner, Z., Agdarov, S., Beiderman, Y., Beiderman, Y., Zalevsky, Z. “AI-powered remote monitoring of brain responses to clear and incomprehensible speech via speckle pattern analysis.” *Journal of Biomedical Optics*, 2025, 30(6), 067001. doi:[10.1117/1.JBO.30.6.067001](https://doi.org/10.1117/1.JBO.30.6.067001). Prior, same group; cited by the target as [19]
4. <a id="ref-4"></a>Segal, N., Bar, M., Rubinstein, D., Krapovnytskyi, Y., Agdarov, S., Beiderman, Y., et al. “Contactless optical decoding of cortical language responses via region-transferable speckle dynamics.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-9141990/v1](https://doi.org/10.21203/rs.3.rs-9141990/v1). Same group; cited by the target as [21] [concurrent] [wiki: doi-10.21203-rs.3.rs-9141990-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9141990-v1/article.md)
5. <a id="ref-5"></a>Segal, N., Bar, M., Rubinstein, D., Agdarov, S., Beiderman, Y., Beiderman, Y., et al. “Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis.” *Journal of Physics: Photonics*, 2026, 8, 035025. doi:[10.1088/2515-7647/ae869f](https://doi.org/10.1088/2515-7647/ae869f). Prior, same group; Research Square preprint doi:10.21203/rs.3.rs-8703722/v1 posted 2026-01-30; cited by the target as [23] and [24] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/remote-optical-decoding-of-inner-speech-in-broca-s-area-via-ai-based-speckle-pattern-analysis) [wiki: doi-10.1088-2515-7647.ae869f](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-2515-7647.ae869f/article.md) [wiki: preprint-rs-8703722](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/preprint-rs-8703722/article.md) [wiki: doi-10.21203-rs.3.rs-8703722-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-8703722-v1/article.md)
6. <a id="ref-6"></a>Staib, M., Frühholz, S. “Distinct functional levels of human voice processing in the auditory cortex.” *Cerebral Cortex*, 2023, 33, 1170-1185. doi:[10.1093/cercor/bhac128](https://doi.org/10.1093/cercor/bhac128). [wiki: pmc-9930621-voiceprocessing](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9930621-voiceprocessing/article.md)
7. <a id="ref-7"></a>Cheng, T. Z., Chen, K., Schubert, J., Chen, Y., Brown, T., Iversen, J. “Similar Hierarchical Representation of Speech and Other Complex Sounds In the Brain and Deep Residual Networks: An MEG Study.” *Proc. Interspeech 2023*, 2023, 5182-5186. doi:[10.21437/Interspeech.2023-1347](https://doi.org/10.21437/Interspeech.2023-1347). [wiki: isca-cheng23e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cheng23e_interspeech/article.md)
8. <a id="ref-8"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/libribrain-over-50-hours-of-within-subject-meg-to-improve-speech-decoding-methods-at-scale) [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
9. <a id="ref-9"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
