# Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study

Salomons, I., del Blanco, E., Navas, E., Hernáez, I. · Sensors 25(3), 781 · 2025 · [doi:10.3390/s25030781](https://doi.org/10.3390/s25030781)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences and CV syllables aloud | Prompted reading |  | ● Standard (Three sessions, one speaker.) |
| M02 Teacher signal | Phone labels by forced alignment of audio | Audio-aligned phone labels |  | ● Standard (Needs audible speech.) |
| M03 Train / calibrate | Per-session training, 5-fold CV on 80% | Session-dependent training |  | ● Standard (No cross-session model.) |
| M04 Use-time act | Audible speech, one laryngeal speaker | Audible or silent articulation |  | ● Standard (Target users are silent; not tested.) |
| M05 Sensing | Paired vs concentric; 14 channels ranked singly, 8 kept | Search over trained models, of 14 priors | 5 of 14 | ▼ Behind (5 of 14 prior subset studies score trained models; 4 read ones test combinations on several speakers.) |
| M06 Decoding | Stacked time-domain features, LDA; GMM, trees, NN | Time-domain features with LDA |  | ● Standard (Same features as group's 2023 work.) |
| M07 Runtime aids | None; frame classification | None for frame classification |  | – Not applicable (No lexicon or language model.) |
| M08 Output | Phone label per frame | Phone or word labels |  | ● Standard (29 classes for sentences.) |
| M09 Confirmation | Offline | Offline studies |  | – Not applicable (No interaction.) |
| M10 Correction | Offline | Offline studies |  | – Not applicable (No interaction.) |
| M11 Eval reference | Forced-aligned phone labels | Aligned labels |  | ● Standard (Aligner errors not assessed.) |
| M12 Evaluation | Validation folds for choices; one test split | Held-out test split |  | ✕ Not reported (Test unit, chance level and final-set accuracy not stated.) |
| M13 Hardware & limits | Lab amplifier, gel electrodes | Laboratory recording |  | ● Standard (Reattachment needed near the mouth.) |

</details>

## Verdict

On its only system-level number, frame-based phone accuracy for one Spanish speaker, the pilot reaches 48.42% with nine channels, best of three classifiers on the test set (Sec. 3.2) [[1]](#ref-1), level with the group's earlier result on the eight-channel set derived from these sessions (best session 50.54%, mean 41.68 ± 6.14% over 16 sessions from 6 speakers) [[2]](#ref-2); today the same set reaches 63.6 ± 0.6% frame-level phone accuracy from silent sEMG with a multi-speaker deep model (30 classes incl. silence) [[3]](#ref-3) [later]. The paper changes one component, sensing (M05), and is behind there: it ranks single channels on one speaker with one minute of training data and then edits the set on anatomy, whereas four earlier studies scored channel combinations with trained recognizers on several speakers (6 to 12 where stated) [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (Appendix). The paired-over-concentric choice rests on one recording per electrode type, with a p < 0.001 whose paired unit is not stated (Sec. 3.1). No accuracy is reported for the final eight-channel set: the 48.42% includes SBO, dropped afterwards, and LLS entered unranked (Table 2). The authors name the single speaker as the main limitation (Sec. 4).

## Against the field, component by component

### M05 Sensing: electrode type and channel selection

**Usual approach:** Of 14 surface-EMG speech studies first public before 2024-07 that evaluate electrode subsets or rank electrodes (Appendix), 5 search over trained models [[8]](#ref-8), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), 3 rank single channels, 1 ranks by mutual information [[9]](#ref-9), 1 picks muscle-targeted sites inside high-density arrays [[10]](#ref-10) and 4 are unresolved. The paper ranks single channels, then substitutes on anatomy (Sec. 2.3, Sec. 3.2).

**State of the art:** On the paper's own measure, the group's earlier eight-channel recordings give 50.54% at best and 41.68 ± 6.14% on average (session-dependent, same time-domain features, LDA and network) [[2]](#ref-2); the pilot's 48.42% is level with that. For choosing a subset, all 70 four-of-eight subsets were scored on single-speaker EMG-to-speech in 2026 (best 47.2% WER), and at least 10 beat the greedy subset [[11]](#ref-11) [later].

Meltzner et al. scored all 2,047 subsets of 11 sensors (best 10.4% WER with 8 sensors; subject count of the search unstated, the 11-sensor corpora hold 9 and 4) because algorithmic search "may not guarantee finding the best performing subset" [[6]](#ref-6); Deng et al. screened all 70 four-sensor subsets on six speakers [[4]](#ref-4); in laryngectomy speakers the best common four-sensor subset gave 13.6% mean WER against 10.3% for all eight (n = 7) [[5]](#ref-5). A per-channel ranking misses redundancy and complementarity between muscles, as the authors concede: channels were judged "individually", and sequential forward selection [[7]](#ref-7) is future work (Sec. 4).

The ranking data are thin: session 2 holds 01:00 of training and 00:15 of test speech (Table 3), electrodes near the mouth were reattached mid-session, and DLI fell from the top five after the first round (Sec. 3.2), so rank mixes adhesion with muscle content.

The type result compares two products, not geometries: 40 mm concentric against 24 mm single electrodes, each recorded once on the same 250 sentences in an unstated order (Sec. 2.1). Verdict: behind, against the best comparable work [[6]](#ref-6): four read priors score channel combinations across several speakers, the paper scores single channels on one speaker (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences and CV syllables aloud | Prompted reading | – | standard |
| M02 Training-only supervision | Phone labels by forced alignment of audio | Audio-aligned phone labels | – | standard |
| M03 Training and adaptation | Per-session training, 5-fold CV on 80% | Session-dependent training | – | standard |
| M04 Use-time action | Audible speech, one laryngeal speaker | Audible or silent articulation | – | standard |
| M05 Sensors | Paired vs concentric; 14 channels ranked singly, 8 kept | Search over trained models, of 14 priors (5) | 63.6% frame phone accuracy, same 8-channel set, silent, multi-speaker [[3]](#ref-3) (2026); 47.2% WER, best of 70 subsets [[11]](#ref-11) (2026) | behind |
| M06 Processing and decoding | Stacked time-domain features, LDA; GMM, trees, NN | Time-domain features with LDA | – | standard |
| M07 Lexicon and LM | None; frame classification | None for frame classification | – | not applicable |
| M08 Output | Phone label per frame | Phone or word labels | – | standard |
| M09 Confirmation | Offline | Offline studies | – | not applicable |
| M10 Correction | Offline | Offline studies | – | not applicable |
| M11 Reference construction | Forced-aligned phone labels | Aligned labels | – | standard |
| M12 Evaluation | Validation folds for choices; one test split | Held-out test split | – | not reported |
| M13 Device and cost | Lab amplifier, gel electrodes | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- **"Optimal setup" (Abstract).** The tested nine channels include SBO, removed afterwards for the stoma site, and LLS replaced LAO on anatomy alone (Sec. 3.2).
- **Pilot on audible speech.** The microphone records the voice and labels come from forced alignment of the audio (Sec. 2.1, Sec. 2.2), so the set for a silent interface for laryngectomized users is chosen on audible speech of a laryngeal speaker. The group notes that laryngectomee data cannot enter phone classification because aligned audio is needed [[2]](#ref-2).
- **Muscle naming.** The Abstract and Sec. 4 name the depressor labii superioris; Table 2 and the group's 2023 paper [[2]](#ref-2) name the same DLI channel depressor labii inferioris.
- **"More than the number used in related studies" (Sec. 4).** The authors compare only with muscle-targeted studies (refs. 13-26), yet region-targeted setups in their own Table 1 already used 8 differential bars, 8 monopolar electrodes or 11 bipolar bars.

## What the field needs next

1. M05: score all 255 non-empty subsets of the eight channels <!--calc--> on several ReSSInt speakers and sessions, selecting inside training data, as the authors plan (Sec. 4).
2. M04: repeat the ranking on silent articulation and on laryngectomized speakers, with labels from prompts or audible-silent pairs.
3. M05: compare electrode types with counterbalanced order over repeated sessions.

## Questions for the authors

1. In session 1, which electrode type was recorded first, and on the same day?
2. What was the paired unit of the Wilcoxon test: folds, classifiers or frames?
3. What is the test accuracy of the final eight-channel set on session 3, without SBO?
4. What is the "baseline" in Fig. 7? The group's Interspeech study gives 13.10% chance and 35.98% mean test accuracy over 28 sessions [[12]](#ref-12).
5. Is the DLI channel the depressor labii inferioris or superioris?

## Appendix: literature search

Window: prior = first public before 2024-07; [concurrent] = 2024-07 to 2025-07; [later] = after 2025-07 (target first public 2025-01, epub 28 January 2025). One setting across slots: surface-EMG speech decoders; versions merged; same-group papers count separately; every study the target cites given a decision.

**M05 / emg-speech-electrode-subset.** Inclusion rule: surface-EMG speech studies (recognition or synthesis) that evaluate a reduced subset of their electrodes or rank electrodes, classified by how the subset is chosen; fixed arrays without a subset comparison, sensor hardware papers, non-speech EMG and EEG-only studies excluded; versions count once. Counts: slot-filled 7,329; keyword matches 42 unique studies (all years, main text). Dated population: 14 prior unique studies: search over trained models 5 (greedy forward selection 1), single-channel ranking 3, mutual-information ranking 1, array-guided site selection 1, unresolved 4 (2 known only from the target's reference list). Searches over trained models that score combinations on more than one speaker and were read: 4. Same-group priors: [[2]](#ref-2), [[12]](#ref-12) (the eight-muscle set, no subset comparison). [concurrent]: 3 subset studies (neck-only subset ablation, limited-channel enhancement, electrode-to-feature association). Usual design at the target's time: search over trained models, 5 of 14 (design count, unique studies). Read in full: [[2]](#ref-2), [[12]](#ref-12), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7) (prior); [[11]](#ref-11), [[3]](#ref-3) (state of the art, [later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Salomons, I., del Blanco, E., Navas, E., Hernáez, I. “Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study.” *Sensors*, 2025, 25(3), 781. doi:[10.3390/s25030781](https://doi.org/10.3390/s25030781). [wiki: doi-10.3390-s25030781](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25030781/article.md) [wiki: pmc-11821129-emgelectrode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11821129-emgelectrode/article.md) [wiki: pmc-11821129-emgsetup](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11821129-emgsetup/article.md)
2. <a id="ref-2"></a>Salomons, I., del Blanco, E., Navas, E., Hernáez, I., de Zuazo, X. “Frame-Based Phone Classification Using EMG Signals.” *Applied Sciences*, 2023, 13(13), 7746. doi:[10.3390/app13137746](https://doi.org/10.3390/app13137746). [wiki: doi-10.3390-app13137746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app13137746/article.md)
3. <a id="ref-3"></a>del Blanco, E., Gimeno-Gómez, D., Navas, E., Martínez-Hinarejos, C., Hernáez, I. “Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading.” *arXiv preprint*, 2026. arXiv:[2606.09667](https://arxiv.org/abs/2606.09667). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading) [wiki: arxiv-2606.09667](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.09667/article.md)
4. <a id="ref-4"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
5. <a id="ref-5"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
6. <a id="ref-6"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
7. <a id="ref-7"></a>Zhu, M., Zhang, H., Wang, X., Wang, X., Yang, Z., Wang, C., et al. “Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography.” *Journal of Neural Engineering*, 2021, 18(1), 016005. doi:[10.1088/1741-2552/abca14](https://doi.org/10.1088/1741-2552/abca14). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-optimizing-electrode-configurations-for-silent-speech-recognition-based-on-high-density-surf) [wiki: doi-10.1088-1741-2552-abca14](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abca14/article.md)
8. <a id="ref-8"></a>Colby, G., Heaton, J. T., Gilmore, L. D., Sroka, J., Deng, Y., Cabrera, J., et al. “Sensor subset selection for surface electromyograpy based speech recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2009)*, 2009, 473-476. doi:[10.1109/ICASSP.2009.4959623](https://doi.org/10.1109/ICASSP.2009.4959623).
9. <a id="ref-9"></a>Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition.” *Proc. Interspeech 2010*, 2010, 1205-1208. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md) [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md)
10. <a id="ref-10"></a>Deng, Z., Zhang, X., Chen, X., Chen, X., Chen, X., Yin, E. “Silent Speech Recognition Based on Surface Electromyography Using a Few Electrode Sites Under the Guidance From High-Density Electrode Arrays.” *IEEE Transactions on Instrumentation and Measurement*, 2023, 72, 1-11. doi:[10.1109/TIM.2023.3244849](https://doi.org/10.1109/TIM.2023.3244849).
11. <a id="ref-11"></a>Hwang, I., Lee, J., Lee, K. “EMG-to-Speech with Fewer Channels.” *arXiv preprint*, 2026. arXiv:[2602.06460](https://arxiv.org/abs/2602.06460). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-with-fewer-channels) [wiki: arxiv-2602.06460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.06460/article.md)
12. <a id="ref-12"></a>Salomons, I., del Blanco, E., Navas, E., Hernáez, I. “Spanish Phone Confusion Analysis for EMG-Based Silent Speech Interfaces.” *Proc. Interspeech 2023*, 2023. doi:[10.21437/Interspeech.2023-1881](https://doi.org/10.21437/Interspeech.2023-1881). [wiki: isca-salomons23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-salomons23_interspeech/article.md) [wiki: doi-10.21437-interspeech.2023-1881](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2023-1881/article.md) [wiki: isca-salomons23-emgconf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-salomons23-emgconf/article.md)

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


## More reviews in Other sensors

- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
