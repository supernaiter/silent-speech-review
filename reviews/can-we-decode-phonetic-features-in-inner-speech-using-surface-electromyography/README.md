# Can we decode phonetic features in inner speech using surface electromyography?

Nalborczyk, L., Grandchamp, R., Koster, E. H. W., Perrone-Bertolotti, M., Lœvenbruck, H. · PLOS ONE 15(5) · 2020 · [doi:10.1371/journal.pone.0233282](https://doi.org/10.1371/journal.pone.0233282)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Trained on the tested condition | Training on the tested mode |  | ● Standard (Unchanged; one forest per condition, no cross-condition training.) |
| M02 Teacher signal | Prompted class label | Prompted labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | One forest per condition | Per-condition training (speaker pooling judged under M12) |  | ● Standard (Unchanged as training; the pooling is judged under M12.) |
| M04 Use-time act | Inner, overt, listening; same 20 nonwords | Silent articulation as the non-vocalized mode | 26 of 65 | ● Standard (26 of 65 prior sEMG decoders test silent articulation without a no-movement condition; 2 test no visible movement with internal articulation allowed and 2 no articulation, 1 of them with an overt condition on the same items (Meltzner et al. 2008); 0 record listening.) |
| M05 Sensing | Five single-muscle sensors, four on the face | Several sites around the mouth and neck |  | ● Standard (Unchanged; placement per muscle, not per accuracy.) |
| M06 Decoding | Random forest on mean amplitude | Classifier on per-channel EMG features |  | ● Standard (Unchanged; four amplitude predictors per one-second trial.) |
| M07 Runtime aids | None | None |  | – Not applicable (Two classes.) |
| M08 Output | Binary class per trial | Class or word label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Designed nonword classes | Prompted items |  | ● Standard (One item flagged by the authors (Table 1).) |
| M12 Evaluation | One forest over all participants; trial-level 80/20 split | Within-speaker training and test | 39 of 65 | ▼ Behind (39 of 65 prior sEMG decoders train and test within each speaker; 26 unresolved; closest work Kapur et al. 2018 (per-user split).) |
| M13 Hardware & limits | Laboratory, offline | Laboratory, offline |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the use-time action (M04), still-face inner speech paired with overt and listening conditions, and the evaluation (M12), one random forest over all participants on a trial-level split. M04 is standard: of 65 earlier sEMG decoders, 2 instruct no articulation, and Meltzner et al. [[2]](#ref-2) had paired that condition with overt speech in the same speakers and found it no better than random (Appendix). M12 is behind the best comparable work: earlier decoders [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4) score each speaker, so the pooled 0.472 cannot test the paper's claim for two participants. The Bayesian null is weaker than it looks: both tables' BF01 (64.45 OOI, 532.81 ZYG) come from the Gaussian model (code, Rmd line 795), whose BF01 of 52.11 also accompanies the skew-normal overt OOI class effect of 1.42 (Table 4). The authors trace the gap to AlterEgo's 92% [[4]](#ref-4) to tuned sensor placement (p. 21) and instructions (pp. 21-22), untested<!--calc-->.

## Against the field, component by component

### M04 Use-time action: still-face inner speech with overt and listening conditions

**Usual approach:** Silent articulation without a no-movement condition is tested in 26 of 65 earlier sEMG decoders; 2 allow internal articulation without visible movement, 2 instruct none, 1 of them with an overt condition on the same items and speakers [[2]](#ref-2), and 0 with listening (Appendix). The paper keeps that pairing, adds listening, and monitors the face by video (p. 6).

**State of the art:** At the time, 92% median word accuracy on 10 digits (chance 10%)<!--calc-->, per-user 80/20 splits [[4]](#ref-4) (2018). Today, Wang et al. report 0.90 on nine words plus a null class with unequal labels, pooled random split, a task their abstract calls mimed [[5]](#ref-5) [later] (2020); Ahmadi et al. pair overt and covert phases and reach 0.42 on four classes (chance 0.25) in held-out subjects, 0.46 with covert EMG suppressed [[6]](#ref-6) [later] (2026). The target's 0.472 on two classes is at chance.

Motor content, which the authors also invoke (pp. 21-22), plausibly separates the positive priors from the nulls<!--calc-->: AlterEgo describes "subtle movements of internal speech articulators" [[4]](#ref-4); Wang et al. assert "no articulator motion" without a check (Sec. 2) [[5]](#ref-5); Meltzner et al., with submental and neck sensors (Sec. 2.1.2), found rehearsal flat despite task engagement (Sec. 4). Verdict: standard. Listening is new among sEMG decoders but has EEG and MEG precedents (Appendix).

### M12 Evaluation: one pooled forest, trial-level split

**Usual approach:** 39 of 65 earlier sEMG decoders train and test within each speaker, 26 unresolved (Appendix): Maier-Hein et al. report accuracy "for each speaker" [[3]](#ref-3), Meltzner et al. per subject (Table 1) [[2]](#ref-2), Kapur et al. split each user's data [[4]](#ref-4). The target drops the participant column and splits trial rows of all participants (code, Rmd line 973).

**State of the art:** Per-participant 25-fold cross-validation against a 100-repeat label-shuffle chance; facial sEMG alone reaches 39.3% on five emotion classes (chance 20%) in a five-participant imagined-vocalisation subsample [[7]](#ref-7) [later] (2026).

The forest is labelled exploratory (p. 13). Neither Bayesian specification lets the class effect vary by participant, and the skew-normal one has no participant term (code, Rmd lines 369, 633), against the varying intercept stated on p. 9. The two participants are found "by visual inspection of the 2D plot" (p. 21), with no per-participant decoder or chance test. Verdict: behind; 39 within-speaker designs meet the rule, of which [[3]](#ref-3) and [[2]](#ref-2) were read; the closest, [[4]](#ref-4), scores each user.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Trained on the tested condition | Training on the tested mode | – | standard |
| M02 Training-only supervision | Prompted class label | Prompted labels | – | standard |
| M03 Training and adaptation | One forest per condition | Per-condition training (speaker pooling judged under M12) | – | standard |
| M04 Use-time action | Inner, overt, listening; same 20 nonwords | Silent articulation as the non-vocalized mode (26) | [[5]](#ref-5) (2020): 0.90, 9 words + null class, imagined/mimed, pooled split | standard |
| M05 Sensors | Five single-muscle sensors, four on the face | Several sites around the mouth and neck | – | standard |
| M06 Processing and decoding | Random forest on mean amplitude | Classifier on per-channel EMG features | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary class per trial | Class or word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Designed nonword classes | Prompted items | – | standard |
| M12 Evaluation | One forest over all participants; trial-level 80/20 split | Within-speaker training and test (39) | [[7]](#ref-7) (2026): per-participant shuffle chance; 39.3%, 5 classes | behind |
| M13 Device and cost | Laboratory, offline | Laboratory, offline | – | standard |

## Where the claims outrun the evidence

- Tables 5-7 print each forest's out-of-bag confusion on the training partition (code, Rmd lines 1007, 1078, 1130), while 0.847, 0.472 and 0.46 come from the 20% test partition; Table 6 sums to 1,815 trials, against about 450 test trials, the size its exact binomial interval [0.426, 0.52] implies<!--calc-->.
- The authors say more sensors "could improve the sensitivity of the present approach" (p. 21); the paper tests no larger montage, and AlterEgo also decodes 1.3-50 Hz signals (p. 46) [[4]](#ref-4), below this study's 20 Hz high-pass.
- "it seems to support the abstraction view" (p. 21): four mean amplitudes per one-second trial (p. 16) measure gross OOI and ZYG activity, not articulatory planning<!--calc-->.
- The 25 participants are those left after the processing script drops S_07, S_11, S_24 and S_28 for a sensor bug (code, R line 27; Rmd line 158), an exclusion the paper does not report although it states that it reports "all data exclusions" (p. 5)<!--calc-->.

## What the field needs next

- M12: per-participant inner-speech decoders scored against label-permutation chance, as [[7]](#ref-7) do for emotion.
- M04: a graded series in the same participants (overt, mouthed, minimal internal articulation, still-face inner speech) with video.
- M05: added sites such as the risorius, as the authors propose, on the same trials.

## Questions for the authors

- Were Table 4's Bayes factors computed from the skew-normal model, and how do they change under narrower priors?
- Why do Tables 5-7 show out-of-bag training counts rather than the test confusion?
- What do per-participant forests give, S_15 and S_17 included, against a permutation chance?
- How many inner-speech trials did video show with visible movement?

## Appendix: literature search

**Setting and window.** One population for both topics: surface-EMG speech decoders first public before 2019-03 (target first public 2019-09 as a PsyArXiv preprint, PLOS ONE 2020-05; [concurrent] 2019-03 to 2020-03; [later] after 2020-03), 65 unique studies after merging versions by title. Candidates: the surface-EMG rows of the collection, a scan of all other collection texts with three or more EMG mentions (rows lacking a surface-EMG tag or a year), and the members of earlier sEMG topic tables; each received a decision (member, version, excluded, [concurrent], [later] or date unresolved). Excluded are EMG analyses without a decoder, intramuscular EMG physiology, reviews, toolkits and non-speech EMG. The covert-speech EMG analyses the target builds on are the design ancestry and stay out of the decoder counts: McGuigan and Winstead 1974 [[8]](#ref-8), McGuigan and Dollins 1989, Locke 1970, Locke and Fehr 1970, Livesay et al. 1996, and the same group's Rapin et al. 2013 and Nalborczyk et al. 2017 [[9]](#ref-9). Same-group priors: no earlier sEMG decoder by any of the five authors. [concurrent]: an AlterEgo continuous-recognition thesis (2019-06), a tattoo-like sEMG patch (2020), audible and silent Thai number words (2020). Date unresolved: nine Thai syllables (2019). Same boundary in both slots.

**M04 covert-speech-decoding-with-paired-overt-condition.** Inclusion rule: surface-EMG speech decoders before 2019-03 classified by the production modes tested in the same speakers (vocalized only; silent articulation; no visible movement with internal articulation allowed; no articulation instructed), and for no-movement studies whether an overt condition on the same items and a listening condition are recorded; EEG, MEG and intracranial decoders are cross-signal precedents only. Counts (M04 topic table, all years, all signals): slot-filled 5,595 unique studies; keyword matches (main text) 777 unique studies. At the target's time (65, keyword matches; 3 read): vocalized only 16, silent articulation without a no-movement condition 26, no visible movement with internal articulation allowed 2 (Jorgensen et al. 2003, Kapur et al. 2018), no articulation instructed 2 (Jorgensen and Binsted 2005, Meltzner et al. 2008), mode unresolved 19; of the 4, overt condition on the same items 1, listening 0 (keyword search of the 40 member texts in the collection: no recorded listening condition). Meltzner et al. 2008 report rehearsal as "no better than random" (Sec. 3.2) without a chance figure; Jorgensen and Binsted 2005 report 72% on 15 words from 5 speakers as Meltzner et al. describe it (Sec. 1). Usual design: silent articulation, 26 of the 30 that test a non-vocalized condition. Known-item recall: M04 topic table 0.5; this population 1.0 (2 of 2 target-cited sEMG decoders). Read: [[2]](#ref-2), [[4]](#ref-4); state of the art [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).

**M12 emg-decoder-speaker-and-session-count.** Inclusion rule: the M04 population classified by how test data relate to speakers: one speaker, per-speaker or per-session models, or one model pooled over speakers. Counts (M12 topic table, all years): slot-filled 6,960 unique studies; keyword matches (main text) 126 unique studies. At the target's time (65): one speaker 6, per-speaker or per-session models 33 (keyword matches; Maier-Hein et al. 2005, Meltzner et al. 2008 and Kapur et al. 2018 read), unresolved 26. Usual design: within-speaker training and test, 39 of 65. Known-item recall: M12 topic table 0.67; this population 1.0 (2 of 2). Read: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4); state of the art [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nalborczyk, L., Grandchamp, R., Koster, E. H. W., Perrone-Bertolotti, M., Lœvenbruck, H. “Can we decode phonetic features in inner speech using surface electromyography?.” *PLOS ONE*, 2020, 15(5), e0233282. doi:[10.1371/journal.pone.0233282](https://doi.org/10.1371/journal.pone.0233282). Preprint posted on PsyArXiv (8v5yd) on 27 September 2019 [wiki: doi-10.1371-journal.pone.0233282](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0233282/article.md) [wiki: pmc7252628_innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc7252628_innerspeech/article.md)
2. <a id="ref-2"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md)
3. <a id="ref-3"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
4. <a id="ref-4"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proc. 23rd International Conference on Intelligent User Interfaces (IUI 2018)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
5. <a id="ref-5"></a>Wang, Y., Zhang, M., Wu, R., Gao, H., Yang, M., Luo, Z., et al. “Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities.” *Brain Sciences*, 2020, 10(7), 442. doi:[10.3390/brainsci10070442](https://doi.org/10.3390/brainsci10070442). [later] [wiki: doi-10.3390-brainsci10070442](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci10070442/article.md) [wiki: pmc-7407985-spectrogram-emg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7407985-spectrogram-emg/article.md)
6. <a id="ref-6"></a>Ahmadi, H., Santamaría-Vázquez, E., Mesin, L., Hornero, R. “Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-9365678/v1](https://doi.org/10.21203/rs.3.rs-9365678/v1). [later] [wiki: doi-10.21203-rs.3.rs-9365678-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9365678-v1/article.md)
7. <a id="ref-7"></a>Tang, Y., Corballis, P. M., Hallum, L. E. “Involuntary facial muscle activity during imagined vocalisation contaminates EEG and enables emotion decoding.” *Journal of Neural Engineering*, 2026, 23(5), 056052. doi:[10.1088/1741-2552/aeb073](https://doi.org/10.1088/1741-2552/aeb073). [later] [wiki: doi-10.1088-1741-2552-aeb073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aeb073/article.md)
8. <a id="ref-8"></a>McGuigan, F. J., Winstead, C. L. “Discriminative relationship between covert oral behavior and the phonemic system in internal information processing.” *Journal of Experimental Psychology*, 1974, 103(5), 885-890. doi:[10.1037/h0037379](https://doi.org/10.1037/h0037379).
9. <a id="ref-9"></a>Nalborczyk, L., Perrone-Bertolotti, M., Baeyens, C., Grandchamp, R., Polosan, M., Spinelli, E., et al. “Orofacial electromyographic correlates of induced verbal rumination.” *Biological Psychology*, 2017, 127, 53-63. doi:[10.1016/j.biopsycho.2017.04.013](https://doi.org/10.1016/j.biopsycho.2017.04.013).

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
- [`components/M04/covert-speech-decoding-with-paired-overt-condition.csv`](../../components/M04/covert-speech-decoding-with-paired-overt-condition.csv): M04 topic "covert-speech-decoding-with-paired-overt-condition", every candidate paper with its decision (5595 slot-filled, 777 pattern match, usual design in 10, 6 read in full)
- [`components/M12/emg-decoder-speaker-and-session-count.csv`](../../components/M12/emg-decoder-speaker-and-session-count.csv): M12 topic "emg-decoder-speaker-and-session-count", every candidate paper with its decision (6960 slot-filled, 126 pattern match, usual design in 80, 5 read in full)


## More reviews in Surface EMG

- [Digital Voicing of Silent Speech](../digital-voicing-of-silent-speech/) (2020). Silent-EMG target transfer extends a 2016 DTW recipe; the open corpus scored by WER became the shared test bed. Headline 94% gain is closed-vocabulary, 20 clips, one evaluator.
- [An Improved Model for Voicing Silent Speech](../an-improved-model-for-voicing-silent-speech/) (2021). Conv-plus-Transformer EMG encoder is reused by the 2026 state of the art; the phoneme loss follows 2018 ultrasound work. No spread; ablations explain 16.3 of 25.8 points.
- [Decoding covert speech for intuitive control of brain-computer interfaces based on single-trial EEG: a feasibility study](../decoding-covert-speech-for-intuitive-control-of-brain-computer-interfaces-based-on-single-trial-eeg-/) (2019). Covert-word EEG decoder (67% over three words and idle) with no shared benchmark; blocked recording scored by random folds leaves its above-chance result unexplained by speech.
- [A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient](../a-novel-silent-speech-recognition-approach-based-on-parallel-inception-convolutional-neural-network/) (2022). New best on its own 101-class corpus (90.76% vs the group's 88.44% of 2021), but PICNN and MFSC were already in that paper, the speech is voiced and the pooled split is not cross-subject.
- [Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language](../sequence-to-sequence-voice-reconstruction-for-silent-speech-in-a-tonal-language/) (2022). Duration-regulated seq2seq with toneme loss voices silent Mandarin EMG; gains rest on the auxiliary loss, not the architecture, and prompt grouping in the utterance split is unreported.
- [AlterEgo: A Personalized Wearable Silent Speech Interface](../alterego-a-personalized-wearable-silent-speech-interface/) (2018). Wearable headset that recognizes silently articulated words from face and jaw neuromuscular signals and answers through bone-conduction audio; abstract reports 92% median word accuracy in user studies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
