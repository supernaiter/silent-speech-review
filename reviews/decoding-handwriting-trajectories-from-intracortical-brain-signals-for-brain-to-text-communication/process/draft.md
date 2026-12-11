# Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication

Xu, Wang, Xu, Zhu, Zhang, Wang, Hao. Advanced Science 2025 (first public July 2024 as a medRxiv preprint). [doi:10.1002/advs.202505492](https://doi.org/10.1002/advs.202505492) [doi:10.1101/2024.07.02.24309802](https://doi.org/10.1101/2024.07.02.24309802)

## Verdict

At first public (medRxiv, July 2024) this was the first decoder of attempted Chinese handwriting from intracortical activity into text, at 91.1% within a 1000-character library offline [[1]](#ref-1), with no earlier Chinese result; on the one shared measure, the public English single-letter data, its trajectory route reaches 76.61% k-nearest-neighbour accuracy over 26 letters against 94.1% over 31 characters for the same classifier on the neural activity [[2]](#ref-2); no later study uses this protocol, and the group's [later] work reaches 29.22% to 49.96% in a 190-character library under other labels [[3]](#ref-3). The training loss (M06) is ahead: neither of the 2 earlier handwriting decoders fits pen trajectories with a loss tolerant to shape and timing distortion (Appendix), and its gain over mean squared error recurs in two participants. The text output (M08) is ahead as a first demonstration: text from single-trial trajectories of characters held out of decoder training. The headline overstates what it measures: 91.1% is template matching in a library that includes every test character (Experimental Section), while the open-vocabulary route, a generic recogniser, reaches 52.2% (Sec. 2.4). The released code picks checkpoints on the held-out fold, so absolute rates are optimistic, and no test was online (Discussion).

## Against the field, component by component

### M06 Decoder training: shape- and time-tolerant loss for trajectory regression

**Usual approach:** both earlier handwriting decoders classify characters (2 of 2, Appendix), one trained with CTC, an alignment-free loss [[4]](#ref-4); pen trajectories were decoded only from trial-averaged activity [[2]](#ref-2). The paper fits single-trial velocity with the DILATE loss instead of point-wise mean squared error.
**State of the art:** no later trajectory recognition on this protocol; the closest is a state-dependent decoder of 306 Chinese characters, 69% better than baseline models in reconstruction ([later], 2025) [[5]](#ref-5).

With the same LSTM, data and split, DILATE raises generic-recogniser accuracy from 27.2% to 37.2% for 180 Chinese characters and from 22.93% to 36.47% for English letters, where k-nearest-neighbour accuracy rises from 65.71% to 76.61% (Sec. 2.3, 2.5): the gain belongs to the loss. A [concurrent] ECoG study puts DTW into a network loss for speech onsets [[6]](#ref-6); no earlier neural decoder in the Appendix search trains continuous trajectories this way. Verdict: ahead by design, repeated in two participants.

### M08 Output: text from decoded trajectories

**Usual approach:** a classifier over the characters seen in training, 2 of 2 earlier decoders (94.1% raw online at 90 characters per minute [[2]](#ref-2); 93.84% over 403 days [[4]](#ref-4)). The paper recognises integrated trajectories with generic software or by DTW against a library of speed profiles.
**State of the art:** 29.22% DTW recognition from 2D velocity, 49.96% with 3D velocity and pressure, 190-character library from healthy writers ([later], 2026) [[3]](#ref-3); its labels differ, so it does not supersede 91.1%.

No earlier decoder produced text from a single-trial trajectory of a character absent from decoder training (Appendix); the closest prior shows held-out characters only as trial-averaged drawings [[2]](#ref-2). That is a first demonstration, repeated on English letters (Sec. 2.5). The price is accuracy: a support vector machine on the same sessions separates each session's 30 characters at 98.2% (Sec. 2), and on English data direct classification wins with more classes [[2]](#ref-2), as does a [concurrent] classifier at 92.66% [[7]](#ref-7).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted handwriting, 180 Chinese characters; public English letters | Cued attempted handwriting | – | standard |
| M02 Training-only supervision | Cued pen velocity | Cue-derived labels | – | standard |
| M03 Training and adaptation | Leave-one-character-out; multi-day fusion | Per-session supervised training | – | standard |
| M04 Use-time action | Attempted handwriting | Attempted handwriting | – | standard |
| M05 Sensors | Two 96-channel Utah arrays | Intracortical arrays | – | standard |
| M06 Processing and decoding | LSTM velocity decoder, DILATE loss | Character classification, 2 of 2 earlier (2) | – | ahead |
| M07 Lexicon and LM | None | No language model in offline character decoding | – | standard |
| M08 Output | DTW against a 180-1000 character library, or generic recogniser | Classifier over trained characters, 2 of 2 earlier (2) | 29.22%, 190-character library [[3]](#ref-3) | ahead |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | 180 characters x 3, one participant | Single-participant cued data | – | standard |
| M12 Evaluation | Leave-one-character-out | Held-out evaluation with separate selection | – | not reported |
| M13 Device and cost | Offline; pseudo-online timing | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- "Generalizability to any written characters" (Discussion) rests on the generic recogniser, 52.2% at best (Sec. 2.4); 91.1% uses a library that includes all 180 test characters (Experimental Section, Trajectory Recognition), a 1000-way classifier with templates.
- The released offline script keeps the checkpoint with the lowest error on the held-out character (public code, offline decoding script). Both losses share the rule, so the DILATE gain stands, but the rates of Sec. 2.3-2.4 are selected on test data.
- The English k-nearest-neighbour result averages 100 random 90/10 splits (Sec. 2.5), but the released analysis script fixes one split (public code, random_state=42).
- The simulation (100% against 16.7%, Sec. 2.2) resamples time while keeping shape, the distortion DILATE is built to absorb: mechanism, not effect size.
- The authors concede that the multi-day gain (52.2% against 37.2%) is confounded by distinct characters per session and that no online test was run (Discussion); a [later] study from the same centre wrote characters online with a robotic arm [[5]](#ref-5).

## What the field needs next

1. M08: an open-set test with characters missing from both decoder training and the library, reported as character error rate.
2. M06: DILATE against CTC training on the same English data, on one scale with classification.
3. M12: checkpoint selection on a validation fold separate from the held-out character.
4. M11: the same characters repeated across sessions, to separate data volume from character diversity.

## Questions for the authors

- How much do 91.1% and 52.2% fall with checkpoints chosen without the held-out character?
- What is the recognition rate when the test character is removed from the template library, and what is chance in each library?
- Is the English result the mean of 100 splits or the released fixed split?

## Appendix: literature search

**M06, handwriting-bci-trajectory-decoder.** Inclusion rule: decoders that turn neural activity (any signal) during attempted or imagined handwriting into characters, text or pen trajectories, first public before 2024-01 (target first public 2024-07; [concurrent] 2024-01 to 2025-01; [later] after); reviews, surveys, typing and speech decoders excluded; versions counted once. Counts: 7,345 slot-filled (unique studies); 32 keyword matches in the main text (unique studies), each with a decision. Population: 12 decoders, 2 prior [[2]](#ref-2), [[4]](#ref-4); 1 [concurrent] [[7]](#ref-7); 9 [later], including [[5]](#ref-5) and [[3]](#ref-3). Usual design: character classification, 2 of 2 (confirmed); CTC 1 of 2; shape- and time-tolerant loss for continuous trajectories 0 of 2. Keyword search for DTW-type training losses over the whole collection: 7 records (4 studies), none an earlier neural decoder; [[6]](#ref-6) is [concurrent]. Read: [[2]](#ref-2) Fig. 1d, [[4]](#ref-4) Sec. 4 (prior); [[5]](#ref-5) Abstract ([later]). Known-item recall 1.0 (1 seed, [[2]](#ref-2)).

**M08, handwriting-bci-text-output.** Inclusion rule and population as above. Counts: 3,268 slot-filled (unique studies); 32 keyword matches (unique studies). Usual design: classifier over the trained character set, 2 of 2 (confirmed); text from single-trial trajectories of untrained characters 0 of 2. Read: [[2]](#ref-2) Fig. 1e, [[4]](#ref-4) Abstract (prior); [[3]](#ref-3) Fig. 5c ([later]). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-handwriting-trajectories-from-intracortical-brain-signals-for-brain-to-text-communication.bib](decoding-handwriting-trajectories-from-intracortical-brain-signals-for-brain-to-text-communication.bib).

1. <a id="ref-1"></a>Xu, G., Wang, Z., Xu, K., Zhu, J., Zhang, J., Wang, Y., et al. “Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication.” *Advanced Science*, 2025, 12(40), e05492. doi:[10.1002/advs.202505492](https://doi.org/10.1002/advs.202505492). First public as medRxiv preprint doi:10.1101/2024.07.02.24309802 (2024-07-05) [wiki: doi-10.1002-advs.202505492](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202505492/article.md) [wiki: pmc-12561361-b2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-b2text/article.md) [wiki: pmc-12561361-handtraj](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-handtraj/article.md) [wiki: pmc-12561361-handwrite-b2t](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-handwrite-b2t/article.md) [wiki: doi-10.1101-2024.07.02.24309802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.07.02.24309802/article.md)
2. <a id="ref-2"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
3. <a id="ref-3"></a>Wang, Z., Xu, G., Yu, B., Xu, K., Zhu, J., Pan, G., et al. “Cortical representation of multidimensional handwriting movement and implications for neuroprostheses.” *Nature Communications*, 2026, 17, 3966. doi:[10.1038/s41467-026-70536-7](https://doi.org/10.1038/s41467-026-70536-7). [later] [wiki: doi-10.1038-s41467-026-70536-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-026-70536-7/article.md) [wiki: pmc-13133357-handwmv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13133357-handwmv/article.md) [wiki: pmc-13133357-handwriting3d](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13133357-handwriting3d/article.md)
4. <a id="ref-4"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems (NeurIPS 2023)*, 2023. arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md) [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md)
5. <a id="ref-5"></a>Qi, Y., Zhu, X., Xiong, X., Yang, X., Ding, N., Wu, H., et al. “Human motor cortex encodes complex handwriting through a sequence of stable neural states.” *Nature Human Behaviour*, 2025, 9(6), 1260-1271. doi:[10.1038/s41562-025-02157-x](https://doi.org/10.1038/s41562-025-02157-x). [later] [wiki: pmc-12185313-hwstates](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12185313-hwstates/article.md)
6. <a id="ref-6"></a>Rabbani, Q., Shah, S., Milsap, G., Fifer, M., Hermansky, H., Crone, N. “Iterative alignment discovery of speech-associated neural activity.” *Journal of Neural Engineering*, 2024, 21(4), 046056. doi:[10.1088/1741-2552/ad663c](https://doi.org/10.1088/1741-2552/ad663c). [concurrent] [wiki: doi-10.1088-1741-2552-ad663c](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad663c/article.md) [wiki: pmc-11351572-iaddtw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11351572-iaddtw/article.md) [wiki: pmc-11351572-iad-dtw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11351572-iad-dtw/article.md)
7. <a id="ref-7"></a>Xu, M., Zhou, W., Shen, X., Qiu, J., Li, D. “Temporal-spatial cross attention network for recognizing imagined characters.” *Scientific Reports*, 2024, 14, 15432. doi:[10.1038/s41598-024-59263-5](https://doi.org/10.1038/s41598-024-59263-5). [concurrent] [wiki: pmc-11224314-imgchars](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11224314-imgchars/article.md)
