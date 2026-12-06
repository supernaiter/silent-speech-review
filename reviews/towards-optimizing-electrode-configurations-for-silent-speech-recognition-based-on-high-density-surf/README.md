# Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography

Zhu, M., Zhang, H., Wang, X., Wang, X., Yang, Z., Wang, C., Samuel, O. W., Chen, S., Li, G. · Journal of Neural Engineering · 2021 · [doi:10.1088/1741-2552/abca14](https://doi.org/10.1088/1741-2552/abca14)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Practice from audible to silent speech | Cued repetitions per subject |  | ● Standard (Practice amount not stated.) |
| M02 Teacher signal | Digit and rest labels only | Class labels |  | ● Standard (No audio or text target.) |
| M03 Train / calibrate | Per-subject LDA; per-subject SFS | Per-subject training |  | ● Standard (Selection data not stated.) |
| M04 Use-time act | Silent articulation, microphone check | Silent or overt |  | ● Standard (Retry when voice detected.) |
| M05 Sensing | 120-electrode grid; greedy SFS subsets | Search over trained models, of 9 priors | 4 of 9 | ● Standard (4 of 9 prior subset studies search over trained models; exhaustive 2,047-subset search predates it.) |
| M06 Decoding | Four time-domain features + LDA | Handcrafted features + linear classifier |  | ● Standard (Limb myoelectric baseline.) |
| M07 Runtime aids | None; closed set | None for closed sets |  | ● Standard (No language model.) |
| M08 Output | Digit or rest label per window | Class label |  | ● Standard (Window, not word, decisions.) |
| M09 Confirmation | Offline | Offline studies |  | – Not applicable (No interaction.) |
| M10 Correction | Offline | Offline studies |  | – Not applicable (No interaction.) |
| M11 Eval reference | Prompted digits 0-9 plus rest | Closed word set |  | ● Standard (Labels are the prompts.) |
| M12 Evaluation | Five-fold CV over windows; unit unstated | Within-session or unresolved, of 18 priors | 16 of 18 | ✕ Not reported (Fold unit, selection data, sessions unstated.) |
| M13 Hardware & limits | Lab grid; subsets simulated offline | Laboratory recording |  | ● Standard (No reduced layout worn.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, sensing (M05): a 120-electrode face and neck grid cut per subject by greedy sequential forward selection (SFS). That is standard: search over trained models is the commonest prior subset design (4 of 9, Appendix), and all 2,047 subsets of 11 sensors had been scored in [[2]](#ref-2), which the target cites only for its 91.1% rate and feasibility (Sec. 1, Sec. 4). New is the bilingual comparison; a grid start was preceded by [[3]](#ref-3) (Appendix), and the saturation repeats [[4]](#ref-4) (Sec. 4). The strongest confound is selection: SFS keeps the channel with the highest CA (Sec. 2.5), CA is defined as test-fold accuracy over overlapping 200 ms windows of one trial per word (Eq. 10) and no selection set is named, so ten selected electrodes likely face fixed 40-electrode groups on a test-chosen maximum (inference). Evaluation (M12) is not reported: fold unit, selection data and sessions are missing; a session-independent test halved accuracy in [[5]](#ref-5). Neck over face holds in the Fig. 5 example on equal counts; the placement guideline does not.

## Against the field, component by component

### M05 Sensing: high-density grid and greedy channel subset

**Usual approach:** Of 9 surface-EMG speech studies before 2020-05 that evaluate electrode subsets (pattern match, unique studies, Appendix), 4 search over trained models, all from one group [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[2]](#ref-2), 3 rank single channels, 1 ranks by mutual information [[8]](#ref-8) and 1 is unresolved [[3]](#ref-3).

**State of the art:** Without reduction, 64 HD-sEMG electrodes in four arrays, about half the target's grid, give 97.17 ± 1.53% on 33 silent Chinese phrases, 15 subjects, subject-specific 60/20/20 split (2023) [[9]](#ref-9) [later]. For reduction, all 70 four-of-eight subsets were scored on single-speaker EMG-to-speech (best 47.2% WER, no separate selection set), and at least 10 beat the greedy subset (2026) [[10]](#ref-10) [later].

Meltzner et al. ran all 2,047 subsets because algorithmic search "may not guarantee finding the best performing subset" (best 10.4% WER, 8 of 11 sensors) [[2]](#ref-2); the target tests neither exhaustive nor random subsets (Sec. 1 to Sec. 5). Sridhar et al. chose 5 of 11 sensors on training data before recognition: 80.6% against 79.6% with all 11 [[8]](#ref-8). SFS, from the group's limb-motion work (refs. 49 and 50), was chosen "because it is easy to implement" (Sec. 4) and faces no other selector. Verdict: standard; the grid start has one prior (1 of 9, Appendix); the gain rests on unstated selection data and one session.

### M12 Evaluation: split, selection data and sessions

**Usual approach:** Of 18 closed-set sEMG classifiers before 2020-05 (pattern match, unique studies, Appendix), 7 state a within-session or pooled split, 2 hold out a session and 9 leave it unresolved; the paper is among the unresolved: fold unit, SFS selection data and session count are not stated (Sec. 2.2, Sec. 2.4).

**State of the art:** 8 silent commands plus rest (9 classes), 4 subjects, 14 dry channels: 77.5 ± 6.6% with sessions shared, 59.3 ± 2.2% on an unseen day (2026) [[11]](#ref-11) [later]. At the target's time, 9 speakers on 65 mouthed words fell from 80.77% session-dependent to 38.85% session-independent (2010) [[5]](#ref-5), a 52% relative loss (inference).

Each word's 28 repetitions form one trial (Sec. 2.2), so class equals recording block. With 200 ms windows at a 100 ms step (Sec. 2.4), random folds split overlapping halves (inference). Rest is one of 11 classes; chance, about 9.1% (inference), is unreported (Sec. 3.1). Fig. 5 spread is across patterns, not subjects; the ANOVA unit is unstated (Sec. 2.6). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Practice from audible to silent speech | Cued repetitions per subject | – | standard |
| M02 Training-only supervision | Digit and rest labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject LDA; per-subject SFS | Per-subject training | – | standard |
| M04 Use-time action | Silent articulation, microphone check | Silent or overt | – | standard |
| M05 Sensors | 120-electrode grid; greedy SFS subsets | Search over trained models, of 9 priors (pattern match 4) | 97.17%, 33 phrases, 64 electrodes [[9]](#ref-9) (2023); greedy subset beaten [[10]](#ref-10) (2026) | standard |
| M06 Processing and decoding | Four time-domain features + LDA | Handcrafted features + linear classifier | – | standard |
| M07 Lexicon and LM | None; closed set | None for closed sets | – | standard |
| M08 Output | Digit or rest label per window | Class label | – | standard |
| M09 Confirmation | Offline | Offline studies | – | not applicable |
| M10 Correction | Offline | Offline studies | – | not applicable |
| M11 Reference construction | Prompted digits 0-9 plus rest | Closed word set | – | standard |
| M12 Evaluation | Five-fold CV over windows; unit unstated | Within-session or unresolved, of 18 priors (pattern match 16) | 59.3% on an unseen day, 9 classes, 4 subjects [[11]](#ref-11) (2026) | not reported |
| M13 Device and cost | Lab grid; subsets simulated offline | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- **"40 non-optimized electrodes" (Abstract).** The 86% and 94% headline is the Fig. 5 example, called typical with no subject named (Sec. 3.1). English S_10ch gives 86.1%, between F_40ch 73.6% and N_40ch 90.2%; against All_120ch (96.8%) error rises from 3.2% to 13.9% (inference). No random ten-electrode subset is shown (Sec. 3.1).
- **"Placed empirically without prior quantitative analysis" (Abstract).** [[2]](#ref-2), [[4]](#ref-4), [[7]](#ref-7) and [[8]](#ref-8) chose subsets quantitatively, and the paper cites the first two.
- **Placement guidelines (Abstract, Sec. 5).** The authors concede that more subjects are needed before guidelines (Sec. 4), yet offer them: the mean count needed rises from 6.3 to 25.3 (English) and 5.5 to 22.8 (Chinese) between 80% and 95% (Fig. 8), and the most frequent electrode recurs 7 or 8 times across 12 subjects (Fig. 9).
- **Language effect (Abstract, Sec. 5).** The authors attribute part of the gap to fluency of native Chinese speakers (Sec. 4), yet state it as a finding with no test on channel counts (Fig. 8: 25.3 vs 22.8 at 95%).

## What the field needs next

1. M05: select inside the training folds, test once, and compare SFS with exhaustive and random subsets of equal size [[2]](#ref-2), [[10]](#ref-10).
2. M12: score whole utterances on a second session after re-attaching the grid, with randomized word order.
3. M13: record a fixed reduced neck layout in new subjects and patients, as the authors plan (Sec. 4).

## Questions for the authors

1. Did SFS rank channels on testing folds, training folds or a separate set?
2. Were folds formed over windows, repetitions or trials, and was rest taken from the 40 s baseline?
3. Whose data are Figs. 5 and 6? Why 12 Chinese channels for 95% in Fig. 6 but 22.8 in Fig. 8?
4. Per-subject spread and ANOVA unit for Figs. 5 and 6?

## Appendix: literature search

Window: prior = first public before 2020-05; [concurrent] = 2020-05 to 2021-05; [later] = after 2021-05 (target first public 2020-11, accepted manuscript of 12 November 2020). One setting across slots: surface-EMG speech decoders; versions merged; same-group papers count separately; the target's reference list checked for missing priors.

**M05 / emg-speech-electrode-subset.** Inclusion rule: surface-EMG speech studies (recognition or synthesis) that evaluate a reduced subset of their electrodes or rank electrodes, classified by how the subset is chosen; studies with a fixed array only, sensor hardware without a subset comparison, non-speech EMG and EEG-only studies excluded; versions count once. Ledger counts: slot-filled 7,329; pattern match 42 unique studies (all years). Dated population: 9 prior unique studies (search over trained models 4, single-channel ranking 3, mutual-information ranking 1, unresolved 1; greedy forward selection 0; grid start 1, its size unresolved; classified from their own text 7, from a later description 2: Colby 2009 by its group [[4]](#ref-4) (Sec. I), Kubo 2014 by the target, ref. 16), 1 [concurrent] (channel combinations, Thai syllables). Usual design at the target's time: search over trained models, 4 of 9 (pattern match, unique studies). Read in full: [[8]](#ref-8), [[2]](#ref-2) (prior); [[9]](#ref-9), [[10]](#ref-10) (state of the art, [later]).

**M12 / wearable-sensor-word-test-split.** Inclusion rule: word or command classification studies with a wearable non-acoustic face or neck sensor, classified by how test samples are separated from training samples; reviews and acoustic-only studies excluded. Ledger counts: slot-filled 6,960; pattern match 143 unique studies (all years); known-item recall 0.75. Dated population, surface-EMG closed-set classifiers: 18 prior unique studies (13 from the ledger, 5 from the target's reference list); within-session or pooled split stated 7, held-out or session-independent test 2, unresolved 9 (within-session or unresolved 16); classified from their own text 13, from the target's description 5; 2 [concurrent]. Read in full: [[5]](#ref-5) (prior); [[11]](#ref-11) (state of the art, [later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhu, M., Zhang, H., Wang, X., Wang, X., Yang, Z., Wang, C., et al. “Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography.” *Journal of Neural Engineering*, 2021, 18(1), 016005. doi:[10.1088/1741-2552/abca14](https://doi.org/10.1088/1741-2552/abca14). [wiki: doi-10.1088-1741-2552-abca14](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abca14/article.md)
2. <a id="ref-2"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
3. <a id="ref-3"></a>Kubo, T., Yoshida, M., Hattori, T., Ikeda, K. “Towards excluding redundancy in electrode grid for automatic speech recognition based on surface EMG.” *Neurocomputing*, 2014, 134, 15-19. doi:[10.1016/j.neucom.2012.12.072](https://doi.org/10.1016/j.neucom.2012.12.072).
4. <a id="ref-4"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
5. <a id="ref-5"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
6. <a id="ref-6"></a>Colby, G., Heaton, J. T., Gilmore, L. D., Sroka, J., Deng, Y., Cabrera, J., et al. “Sensor subset selection for surface electromyograpy based speech recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2009)*, 2009, 473-476. doi:[10.1109/ICASSP.2009.4959623](https://doi.org/10.1109/ICASSP.2009.4959623).
7. <a id="ref-7"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
8. <a id="ref-8"></a>Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition.” *Proc. Interspeech 2010*, 2010, 1205-1208. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md) [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md)
9. <a id="ref-9"></a>Chen, X., Zhang, X., Chen, X., Chen, X. “Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31, 2069-2078. doi:[10.1109/TNSRE.2023.3266299](https://doi.org/10.1109/TNSRE.2023.3266299). [later] [wiki: tnsre-3266299-hdsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tnsre-3266299-hdsemg/article.md) [wiki: doi-10.1109-tnsre.2023.3266299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2023.3266299/article.md)
10. <a id="ref-10"></a>Hwang, I., Lee, J., Lee, K. “EMG-to-Speech with Fewer Channels.” *arXiv preprint*, 2026. arXiv:[2602.06460](https://arxiv.org/abs/2602.06460). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-with-fewer-channels) [wiki: arxiv-2602.06460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.06460/article.md)
11. <a id="ref-11"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)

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
- [`components/M05/emg-speech-electrode-subset.csv`](../../components/M05/emg-speech-electrode-subset.csv): M05 topic "emg-speech-electrode-subset", every candidate paper with its decision (7329 slot-filled, 42 pattern match, usual design in 10, 4 read in full)
- [`components/M12/wearable-sensor-word-test-split.csv`](../../components/M12/wearable-sensor-word-test-split.csv): M12 topic "wearable-sensor-word-test-split", every candidate paper with its decision (6960 slot-filled, 143 pattern match, usual design in 65, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes (M05) and 10-h wear tests (M13) are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (M12, behind); all-weather rests on 4-8 word subsets.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder (M06) and word addition (M03) are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.
- [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/) (2021). Speech-latent target (M02) has a 2017 precedent and small, mixed gains with no spread reported; spectrogram-loss-only end-to-end loses to WORLD (M06); a preference test replaces listener transcription (M12).
- [High-performance brain-to-text communication via handwriting](../high-performance-brain-to-text-communication-via-handwriting/) (2021). Attempted handwriting (M04) is a new text-entry action, shown in one participant; label timing (M02) and decoder (M06) are standard and untested against alternatives.
- [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/) (2021). Sentence decoding from a person who cannot speak holds for 50 words and one participant; the decoder is standard for 2021, and an LM restricted to the test vocabulary drives the gain.
- [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/) (2021). Closed-loop sEEG word synthesis (M06) and audible-to-imagined transfer (M04) are standard; one participant; imagined output gets no word-content test (M12 behind Martin 2014).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
