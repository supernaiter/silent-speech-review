# Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication

Xu, Wang, Xu, Zhu, Zhang, Wang, Hao. Advanced Science 2025 (first public July 2024 as a medRxiv preprint). [doi:10.1002/advs.202505492](https://doi.org/10.1002/advs.202505492) [doi:10.1101/2024.07.02.24309802](https://doi.org/10.1101/2024.07.02.24309802)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted handwriting, 180 Chinese characters; public English letters | Cued attempted handwriting |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Cued pen velocity | Cue-derived labels |  | ● Standard (The cue is the label.) |
| M03 Train / calibrate | Leave-one-character-out; multi-day fusion | Per-session supervised training |  | ● Standard (Multi-day gain confounded by character set (authors).) |
| M04 Use-time act | Attempted handwriting | Attempted handwriting |  | ● Standard (Unchanged.) |
| M05 Sensing | Two 96-channel Utah arrays | Intracortical arrays |  | ● Standard (Unchanged.) |
| M06 Decoding | LSTM velocity decoder, DILATE loss | Character classification, 3 of 3 earlier | 3 of 3 | ▲ Ahead (Over MSE: 37.2% vs 27.2% (Chinese), 36.47% vs 22.93% (English).) |
| M07 Runtime aids | None | No language model in offline character decoding |  | ● Standard (Unchanged.) |
| M08 Output | DTW against a 180-1000 character library, or generic recogniser | Classifier over trained characters, 3 of 3 earlier | 3 of 3 | ▲ Ahead (First text from single-trial trajectories of untrained characters; 91.1% closed library.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline study.) |
| M11 Eval reference | 180 characters x 3, one participant | Single-participant cued data |  | ● Standard (Data on request.) |
| M12 Evaluation | Leave-one-character-out | Held-out evaluation with separate selection |  | ✕ Not reported (Code selects checkpoints on the test fold.) |
| M13 Hardware & limits | Offline; pseudo-online timing | Offline evaluation |  | ● Standard (No online use (authors).) |

</details>

## Verdict

At first public (medRxiv, July 2024) this was the first decoder of attempted Chinese handwriting from intracortical activity into text, at 91.1% within a 1000-character library offline [[1]](#ref-1), with no earlier Chinese result; on the public English single-letter data its trajectory route reaches 76.61% k-nearest-neighbour accuracy over 26 letters, against 94.1% over 31 characters for a k-nearest-neighbour classifier on the neural activity [[2]](#ref-2) and 92.66% over the same 26 letters for a [concurrent] classifier [[3]](#ref-3), 16.05 to 17.49 points lower<!--calc-->; no later study uses this protocol, and the group's [later] work reaches 29.22% to 49.96% in a 190-character library under other labels [[4]](#ref-4). The training loss (M06) is ahead: none of the 3 earlier handwriting decoders fits pen trajectories with a loss tolerant to shape and timing distortion (Appendix), and its gain over mean squared error recurs in two participants. The text output (M08) is ahead as a first demonstration: text from single-trial trajectories of characters held out of decoder training; a [concurrent] study from the same group decoded such trajectories without recognising them [[5]](#ref-5). The headline overstates what it measures: 91.1% is template matching in a library that includes every test character (Experimental Section), while the open-vocabulary route, a generic recogniser, reaches 52.2% (Sec. 2.4). The released single-day script picks checkpoints on the held-out character, so those rates are optimistic, and no test was online (Discussion).

## Against the field, component by component

### M06 Decoder training: shape- and time-tolerant loss for trajectory regression

**Usual approach:** all 3 earlier handwriting decoders classify characters (Appendix), one with CTC, an alignment-free loss [[6]](#ref-6), one from scalp EEG [[7]](#ref-7); pen trajectories were decoded only from trial-averaged activity [[2]](#ref-2). The paper fits single-trial velocity with the DILATE loss instead of point-wise mean squared error.
**State of the art:** no later trajectory recognition on this protocol; the closest is a state-dependent decoder of 306 Chinese characters, 69% better than baseline models in reconstruction ([concurrent], same group, 2024) [[5]](#ref-5).

With the same LSTM, data and split, DILATE lifts generic recognition from 27.2% to 37.2% for 180 Chinese characters and from 22.93% to 36.47% for English letters, where k-nearest-neighbour accuracy rises from 65.71% to 76.61% (Sec. 2.3, 2.5): the gain belongs to the loss. Silent-speech EMG regression used DTW-aligned targets, time only [[8]](#ref-8), and a [concurrent] ECoG study puts DTW into a loss [[9]](#ref-9); no earlier neural decoder (Appendix) trains trajectories with a shape-and-time loss. Verdict: ahead by design, repeated in two participants.

### M08 Output: text from decoded trajectories

**Usual approach:** a classifier over the characters seen in training, 3 of 3 earlier decoders (94.1% raw online at 90 characters per minute [[2]](#ref-2); 93.84% over 403 days [[6]](#ref-6)). The paper recognises trajectories with generic software or by DTW against speed-profile templates.
**State of the art:** no result on the same condition; the [later] (2026) 29.22% (2D velocity) to 49.96% (3D velocity and pressure) uses a 190-character library and labels from healthy writers [[4]](#ref-4).

No earlier decoder produced text from a single-trial trajectory of a character absent from decoder training (Appendix); the closest prior shows such characters only as trial-averaged drawings [[2]](#ref-2), a [concurrent] same-group study decodes them unrecognised [[5]](#ref-5), and a [concurrent] EEG study classifies decoded kinematics over trained letters [[10]](#ref-10). The first is text output (Appendix), repeated on English letters (Sec. 2.5). The price is accuracy: a support vector machine on the same sessions separates each session's 30 characters at 98.2% (Sec. 2.1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted handwriting, 180 Chinese characters; public English letters | Cued attempted handwriting | – | standard |
| M02 Training-only supervision | Cued pen velocity | Cue-derived labels | – | standard |
| M03 Training and adaptation | Leave-one-character-out; multi-day fusion | Per-session supervised training | – | standard |
| M04 Use-time action | Attempted handwriting | Attempted handwriting | – | standard |
| M05 Sensors | Two 96-channel Utah arrays | Intracortical arrays | – | standard |
| M06 Processing and decoding | LSTM velocity decoder, DILATE loss | Character classification, 3 of 3 earlier (3) | – | ahead |
| M07 Lexicon and LM | None | No language model in offline character decoding | – | standard |
| M08 Output | DTW against a 180-1000 character library, or generic recogniser | Classifier over trained characters, 3 of 3 earlier (3) | – | ahead |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | 180 characters x 3, one participant | Single-participant cued data | – | standard |
| M12 Evaluation | Leave-one-character-out | Held-out evaluation with separate selection | – | not reported |
| M13 Device and cost | Offline; pseudo-online timing | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- "Generalizability to any written characters" (Discussion) rests on the generic recogniser, 52.2% at best (Sec. 2.4); 91.1% uses a library that includes all 180 test characters (Experimental Section, Trajectory Recognition), a 1000-way classifier with templates.
- The released single-day script keeps the checkpoint with the lowest error on the held-out character (public code). Both losses share it, so the DILATE gain stands, but the single-day rates of Sec. 2.3 are selected on test data; no multi-day script is released, and if those runs used the same rule, 52.2% and 91.1% (Sec. 2.4) are too<!--calc-->.
- The English k-nearest-neighbour result averages 100 random splits (Sec. 2.5); the released script fixes one (random_state=42).
- The authors concede that the multi-day gain (52.2% against 37.2%) is confounded by distinct characters per session and that no online test was run (Discussion); a [concurrent] same-group study wrote characters online with a robotic arm [[5]](#ref-5).

## What the field needs next

1. M08: an open-set test, characters absent from training and library, as character error rate.
2. M06: DILATE against CTC training on the same English data.
3. M12: checkpoint selection on a validation fold separate from the held-out character.
4. M11: characters repeated across sessions, separating data volume from character diversity.

## Questions for the authors

- How much do 91.1% and 52.2% fall with checkpoints chosen without the held-out character?
- What is the recognition rate when the test character is removed from the template library, and what is chance in each library?

## Appendix: literature search

**M06, handwriting-bci-trajectory-decoder.** Inclusion rule: decoders that turn neural activity (any signal) during attempted or imagined handwriting into characters, text or pen trajectories, first public before 2024-01 (target first public 2024-07; [concurrent] 2024-01 to 2025-01; [later] after); reviews, surveys, typing and speech decoders excluded; versions counted once. Counts: 7,345 slot-filled (unique studies); 32 keyword matches in the main text (unique studies), each with a decision. Population: 17 decoders<!--calc-->, 3 prior [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7) (the last through the target's ref. 11); 5 [concurrent] [[3]](#ref-3), [[5]](#ref-5), [[10]](#ref-10) and the target's refs 13-14<!--calc-->; 9 [later], including [[4]](#ref-4) and the target's ref. 15<!--calc-->. Usual design: character classification, 3 of 3 (confirmed); CTC 1 of 3; shape- and time-tolerant loss for continuous trajectories 0 of 3. Keyword search for DTW-type training losses over the whole collection: 7 records (4 studies), none an earlier neural decoder; [[9]](#ref-9) is [concurrent]. DTW-aligned regression targets outside neural decoding: [[8]](#ref-8) (prior, EMG, time only). Read: [[2]](#ref-2) Fig. 1d, [[6]](#ref-6) Sec. 4, [[8]](#ref-8) Sec. 1 (prior); [[5]](#ref-5) Abstract ([concurrent]). Known-item recall: of 6 handwriting decoders the target cites (refs 7, 11-15), 1 is in the collection and was found; the other 5 were added from the reference list.

**M08, handwriting-bci-text-output.** Inclusion rule and population as above. Counts: 3,268 slot-filled (unique studies); 32 keyword matches (unique studies). Usual design: classifier over the trained character set, 3 of 3 (confirmed); text from single-trial trajectories of untrained characters 0 of 3. Read: [[2]](#ref-2) Fig. 1e, [[6]](#ref-6) Abstract (prior); [[4]](#ref-4) Fig. 5c ([later]). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xu, G., Wang, Z., Xu, K., Zhu, J., Zhang, J., Wang, Y., et al. “Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication.” *Advanced Science*, 2025, 12(40), e05492. doi:[10.1002/advs.202505492](https://doi.org/10.1002/advs.202505492). First public as medRxiv preprint doi:10.1101/2024.07.02.24309802 (2024-07-05) [wiki: doi-10.1002-advs.202505492](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202505492/article.md) [wiki: pmc-12561361-b2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-b2text/article.md) [wiki: pmc-12561361-handtraj](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-handtraj/article.md) [wiki: pmc-12561361-handwrite-b2t](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-handwrite-b2t/article.md) [wiki: doi-10.1101-2024.07.02.24309802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.07.02.24309802/article.md)
2. <a id="ref-2"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
3. <a id="ref-3"></a>Xu, M., Zhou, W., Shen, X., Qiu, J., Li, D. “Temporal-spatial cross attention network for recognizing imagined characters.” *Scientific Reports*, 2024, 14, 15432. doi:[10.1038/s41598-024-59263-5](https://doi.org/10.1038/s41598-024-59263-5). [concurrent] [wiki: pmc-11224314-imgchars](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11224314-imgchars/article.md)
4. <a id="ref-4"></a>Wang, Z., Xu, G., Yu, B., Xu, K., Zhu, J., Pan, G., et al. “Cortical representation of multidimensional handwriting movement and implications for neuroprostheses.” *Nature Communications*, 2026, 17, 3966. doi:[10.1038/s41467-026-70536-7](https://doi.org/10.1038/s41467-026-70536-7). [later] [wiki: doi-10.1038-s41467-026-70536-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-026-70536-7/article.md) [wiki: pmc-13133357-handwmv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13133357-handwmv/article.md) [wiki: pmc-13133357-handwriting3d](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13133357-handwriting3d/article.md)
5. <a id="ref-5"></a>Qi, Y., Zhu, X., Xiong, X., Yang, X., Ding, N., Wu, H., et al. “Human motor cortex encodes complex handwriting through a sequence of stable neural states.” *Nature Human Behaviour*, 2025, 9(6), 1260-1271. doi:[10.1038/s41562-025-02157-x](https://doi.org/10.1038/s41562-025-02157-x). First public as bioRxiv preprint doi:10.1101/2024.02.05.578548 (2024-02-06) [concurrent] [wiki: pmc-12185313-hwstates](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12185313-hwstates/article.md)
6. <a id="ref-6"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems (NeurIPS 2023)*, 2023. arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md) [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md)
7. <a id="ref-7"></a>Pei, L., Ouyang, G. “Online recognition of handwritten characters from scalp-recorded brain activities during handwriting.” *Journal of Neural Engineering*, 2021, 18, 046070. doi:[10.1088/1741-2552/ac01a0](https://doi.org/10.1088/1741-2552/ac01a0).
8. <a id="ref-8"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of EMNLP 2020*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md)
9. <a id="ref-9"></a>Rabbani, Q., Shah, S., Milsap, G., Fifer, M., Hermansky, H., Crone, N. “Iterative alignment discovery of speech-associated neural activity.” *Journal of Neural Engineering*, 2024, 21(4), 046056. doi:[10.1088/1741-2552/ad663c](https://doi.org/10.1088/1741-2552/ad663c). [concurrent] [wiki: doi-10.1088-1741-2552-ad663c](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad663c/article.md) [wiki: pmc-11351572-iaddtw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11351572-iaddtw/article.md) [wiki: pmc-11351572-iad-dtw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11351572-iad-dtw/article.md)
10. <a id="ref-10"></a>Crell, M. R., Müller-Putz, G. R. “Handwritten character classification from EEG through continuous kinematic decoding.” *Computers in Biology and Medicine*, 2024, 182, 109132. doi:[10.1016/j.compbiomed.2024.109132](https://doi.org/10.1016/j.compbiomed.2024.109132). bioRxiv 10.1101/2024.04.26.591369 [concurrent]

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
- [`components/M06/handwriting-bci-trajectory-decoder.csv`](../../components/M06/handwriting-bci-trajectory-decoder.csv): M06 topic "handwriting-bci-trajectory-decoder", every candidate paper with its decision (7345 slot-filled, 32 pattern match, usual design in 2, 3 read in full)
- [`components/M08/handwriting-bci-text-output.csv`](../../components/M08/handwriting-bci-text-output.csv): M08 topic "handwriting-bci-text-output", every candidate paper with its decision (3268 slot-filled, 32 pattern match, usual design in 2, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
