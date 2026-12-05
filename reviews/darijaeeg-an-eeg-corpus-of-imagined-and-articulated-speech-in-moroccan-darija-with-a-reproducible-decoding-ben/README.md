# DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark

Sanae Belfrouh, Fatima Zahra Salmam, Rahhal Errattahi, Owais Mujtaba Khanday, Mohamed Baha Ben Ticha, Marc Ouellet, Jose A. Gonzalez-Lopez. arXiv preprint, 2026. [arXiv:2612.06184](https://arxiv.org/abs/2612.06184)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued production | Cued trials |  | ● Standard (No training phase for the participant.) |
| M02 Teacher signal | Word labels only | Class labels |  | ● Standard (Fifteen word labels.) |
| M03 Train / calibrate | Per-participant training; optional unsupervised recentring | Per-participant training |  | ● Standard (Recentring raised articulated tangent-space decoding from 16.3 to 23.8%.) |
| M04 Use-time act | One speaker, eight days, paired conditions | No multi-session term | 100 of 100 | ● Standard (A prior corpus pairs overt and covert speech over many sessions; conceded confounds.) |
| M05 Sensing | 64-channel EEG and audio, no EMG | No EMG term | 71 of 71 | ▼ Behind (Three read in-setting priors record EMG [@nieto2022thinking; @csaky2025towards; @suppes1997brain].) |
| M06 Decoding | Ten linear pipelines, two CNNs | EEGNet-family CNN | 38 of 38 | ● Standard (No pretrained model; networks untuned.) |
| M07 Runtime aids | None; closed set | None |  | – Not applicable (Closed set of fifteen words.) |
| M08 Output | One of fifteen word labels | Class label |  | ● Standard (Offline classification.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels; audio check | Cue-defined labels |  | ● Standard (26 of 1800 imagined trials exceeded the articulated audio floor.) |
| M12 Evaluation | Held-out days, nested selection, controls | Random or k-fold split | 56 of 56 | ▲ Ahead (Held-out day, nested selection and permutation null together in no prior (Appendix); eight held-out days.) |
| M13 Hardware & limits | Offline; 64-channel gel cap | Offline laboratory EEG |  | ● Standard (No online use.) |

</details>

## Verdict

The paper changes the recording design (M04) and the evaluation protocol (M12) [[1]](#ref-1). M12 is ahead: held-out recording days, pipeline selection nested in the training days and a label-permutation null occur together in none of 114 prior scalp-EEG studies (pattern match) nor in the 21 whole-wiki full-text matches (Appendix), and the protocol separates an articulated effect from an imagined null across eight held-out days. M04 is standard: three speakers with overt and covert speech, EEG and facial EMG over many sessions were recorded before it [[2]](#ref-2). M05 is behind three prior imagined-speech studies that record EMG [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). The main claim holds: the nested imagined estimate, 7.62%, is below the 8.13% bound at 80% power (§3.4, §2.9). Describing each result as generalisation to "a recording day the decoder has not seen" (§2.8) is stronger than the transductive projection the authors disclose (§2.7).

## Against the field, component by component

### M04 Use-time action: deep single-speaker recording

**Usual approach:** no multi-session or held-out-day term in 100 of 114 prior studies (pattern match, Appendix); Nieto et al. record pronounced and inner speech in three sessions on one day [[3]](#ref-3). DarijaEEG records one speaker on eight days (§2.3).

**State of the art:** in 2026, three speakers in overt and covert tasks with EEG, facial EMG and audio over many sessions, without a decoder [[2]](#ref-2). The same group's [concurrent] UGR-MINDVOICE, named by citation, pairs overt and covert speech over 1–2 sessions [[6]](#ref-6); ten EEG sessions of one participant exist for inner speech [[4]](#ref-4), not cited by the paper.

Darija adds data, not design. The authors concede the confounds: "the imagined block always came first" (§5), the participant "was a member of the research team" (§2.1), and "a contribution of the written cue cannot be excluded" (§5). Verdict: standard.

### M05 Measurement: no EMG derivation

**Usual approach:** no EMG term in 71 of 114 (pattern match, Appendix); DarijaEEG records 64 EEG channels and audio (§2.4).

**State of the art:** facial EMG with EEG and audio in every session, overt and covert (2026) [[2]](#ref-2).

The authors read their articulated maps as "consistent with a large peripheral contribution" that cannot be separated "without electromyography" (§3.3), and recommend an EMG derivation (§5). Verdict: behind three prior imagined-speech studies read in full that record EMG during speech [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5); the best comparable is the EMG control for mouth movement of Nieto et al.

### M06 Decoding: reference pipelines

**Usual approach:** EEGNet-family CNNs are the most frequent named architecture (38 of 114, pattern match), tangent-space features next (25); the paper runs both (§2.7).

**State of the art:** in 2025, MultiDiffNet with Mixup reaches 12.12% (base 11.62%, EEGNet 10.61%) on held-out subjects, 11 classes, near 9.1% chance (inference), normalizing with the scored subjects' own trials (Sec. 3.3) [[7]](#ref-7). Held-out subject and held-out day differ, so the values do not rank.

The networks are untuned (§2.7); pretrained models are left to the same group's [concurrent] benchmark [[8]](#ref-8). Verdict: standard.

### M12 Evaluation: partitions, selection and controls

**Usual approach:** random or k-fold split, 56 of 114 (pattern match, Appendix); held-out session 14, nested selection 3, permutation null 7. The paper holds out each of eight days (§2.8).

**State of the art:** in 2026, nested cross-validation on nine datasets left within-category decoding mostly at chance, best 62.7% pairwise [[9]](#ref-9); [concurrent] covert-speech EEG pairs leave-one-block-out with a within-block permutation null (20.01%) over 57 participants [[10]](#ref-10).

Each read prior lacks a part: Csaky et al. pool sessions and could not evaluate transfer [[4]](#ref-4); Van Dyck and Van Hulle split within subjects [[9]](#ref-9); Maghsoudi and Shamma hold out MEG sessions but apply the shuffled-label null to held-out subjects [[11]](#ref-11); Bhadra et al. recalibrate each day [[12]](#ref-12). As the authors conclude, three apparent imagined results "did not pass its checks" (§6). Verdict: ahead, repeated over eight held-out days in two conditions; one participant confines it to one corpus (§5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued production | Cued trials | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-participant training; optional unsupervised recentring | Per-participant training | – | standard |
| M04 Use-time action | One speaker, eight days, paired conditions | No multi-session term (pattern match 100) | Overt and covert, EEG+EMG, many sessions (2026) [[2]](#ref-2) | standard |
| M05 Sensors | 64-channel EEG and audio, no EMG | No EMG term (pattern match 71) | Facial EMG with EEG, every session (2026) [[2]](#ref-2) | behind |
| M06 Processing and decoding | Ten linear pipelines, two CNNs | EEGNet-family CNN (pattern match 38) | 12.12% held-out subjects, 11 classes (2025) [[7]](#ref-7) | standard |
| M07 Lexicon and LM | None; closed set | None | – | not applicable |
| M08 Output | One of fifteen word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels; audio check | Cue-defined labels | – | standard |
| M12 Evaluation | Held-out days, nested selection, controls | Random or k-fold split (pattern match 56) | Nested CV, nine datasets, 62.7% pairwise (2026) [[9]](#ref-9) | ahead |
| M13 Device and cost | Offline; 64-channel gel cap | Offline laboratory EEG | – | standard |

## Where the claims outrun the evidence

- §2.7 discloses that the projection uses the test session's unlabelled trials; §2.8 still calls every result generalisation to "a recording day the decoder has not seen", §2.10 does not exclude it, and the covariance rows of Table 4, including the nested estimate, use it.
- §3.3 says a weak imagined result "cannot be attributed to a failure of the pipeline", but the control is a strong signal the authors call possibly peripheral; the simulated-recording check (Data availability) gives no effect size.
- The statement that few deep corpora exist (§5) omits [[4]](#ref-4).

## What the field needs next

- M05: jaw or perioral EMG with every articulated block, EMG-only decoding reported.
- M12: exclude test-day statistics from the benchmark, or report both.
- M04: counterbalanced order, an auditory cue, more Darija speakers.
- M06: a pretrained EEG model under the same partitions.

## Questions for the authors

- How does Table 4 change when projection and recentring exclude the test session?
- How many seeds lie behind the network values, and what is the per-session spread?
- What effect size was implanted in the simulated recordings?

## Appendix: literature search

Population for all four topics: scalp-EEG imagined, covert or inner-speech classifiers and corpora with a decoder (ledger pattern of the published M06 word-classification table: 256 folders, 167 unique studies); 13 excluded by title (reviews, surveys, competition reports, intracranial); 154 included, of which 114 prior (before 2026-06), 11 [concurrent] and 29 first public in 2026 with the month unresolved, counted apart. Design counts are full-text pattern matches over the body text, unique studies, upper bounds.

- M04 imagined-speech-eeg-sessions-and-paired-overt-condition. inclusion rule: the population above; design compared: overt condition on the same items, and one participant over several sessions or days. Ledger: 5,595 slot-filled, 167 pattern match (unique studies). Usual design: no multi-session or held-out-day term, 100 of 114 (pattern match); overt-condition term 63 of 114; both terms 7 of 114. Combined design outside the decoder population: [[2]](#ref-2) (no decoder); same group, named by citation: [[6]](#ref-6). Read in full: [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2).
- M05 imagined-speech-eeg-emg-derivation. inclusion rule: the population above; design compared: dedicated EMG derivation recorded during the speech conditions. Ledger: 7,329 slot-filled, 167 pattern match. Usual design: no EMG term, 71 of 114; EMG term 43 of 114 (pattern match, includes artifact mentions); EMG derivation confirmed in 3 read priors: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5).
- M06 imagined-speech-eeg-word-classification (published table, appended). inclusion rule: published rule; design terms at target time. Ledger: 7,345 slot-filled, 167 pattern match. Prior counts of 114: EEGNet 38, Riemannian or tangent space 25, ShallowConvNet or DeepConvNet 13, xDAWN 1, foundation or pretrained model 11. Read in full: [[7]](#ref-7), [[8]](#ref-8). Known-item recall of the published table: 1.0.
- M12 imagined-speech-neural-test-partition-and-artifact-controls (published table, appended). inclusion rule: the population above; design compared: held-out recording day, nested selection in the training days, label-permutation null. Ledger: 6,960 slot-filled, 309 pattern match (all-signal table population). Prior counts of 114: random or k-fold split 56, held-out session or day 14, held-out subject 49, nested selection 3, permutation null 7, power or detectability term 10; held-out session with nested selection 1, held-out session with permutation null 0. Whole-wiki full-text step (imagined-speech and EEG terms, 716 folders): 21 folders carry a held-out-session and a permutation term, all 21 snippets read, 0 with the design. Deciding priors read: [[4]](#ref-4), [[9]](#ref-9), [[11]](#ref-11), [[12]](#ref-12); from the published table, none pairing a held-out day with a label-permutation null and nested selection: [[13]](#ref-13) (across-day EEG, confidence-bound chance), [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16), [[5]](#ref-5); same group, [concurrent]: [[17]](#ref-17). Known-item recall of the published table: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Belfrouh, S., Salmam, F. Z., Errattahi, R., Khanday, O. M., Ben Ticha, M. B., Ouellet, M., et al. “DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark.” *arXiv preprint*, 2026. arXiv:[2612.06184](https://arxiv.org/abs/2612.06184). Target.
2. <a id="ref-2"></a>Sato, M., Horiguchi, I., Inoue, M., Tomeoka, K., Hatakeyama, E., Kita, Y., et al. “A 1000-hour EEG-EMG-audio dataset of Japanese speech production.” *arXiv preprint*, 2026. arXiv:[2606.01264](https://arxiv.org/abs/2606.01264). Prior (v1 31 May 2026); data descriptor without a decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production) [wiki: arxiv-2606.01264](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.01264/article.md)
3. <a id="ref-3"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; preprint bioRxiv 2021; EMG control channels. [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md)
4. <a id="ref-4"></a>Csaky, R., van Es, M. W. J., Parker Jones, O., Woolrich, M. “Towards decoding inner speech from EEG and MEG.” *bioRxiv*, 2025. doi:[10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161). Prior; one participant over ten EEG sessions pooled under cross-validation; jaw EMG; not cited by the target. [wiki: doi-10.1101-2025.10.13.682161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.10.13.682161/article.md)
5. <a id="ref-5"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; EMG sensors recorded in all conditions. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
6. <a id="ref-6"></a>Vales Cortina, I., Khanday, O. M., Ouellet, M., Pérez-Córdoba, J. L., Rodríguez-San Esteban, P., Miccoli, L., et al. “UGR-MINDVOICE: A multimodal EEG-audio dataset for overt and covert Iberian Spanish speech production.” *Computer Speech & Language*, 2026, 100, 101964. doi:[10.1016/j.csl.2026.101964](https://doi.org/10.1016/j.csl.2026.101964). Same group; named by citation (target ref. 13). [concurrent]
7. <a id="ref-7"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). Two of 14 imagined-speech subjects held out, per its published review. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md)
8. <a id="ref-8"></a>Khanday, O. M., Ben Ticha, M. B., Belfrouh, S., Ouellet, M., Gonzalez-Lopez, J. A. “Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding.” *arXiv preprint*, 2026. arXiv:[2607.27268](https://arxiv.org/abs/2607.27268). Same group. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding) [wiki: arxiv-2607.27268](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.27268/article.md) [wiki: arxiv-2607-27268-eegfm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-27268-eegfm/article.md) [wiki: arxiv-2607-27268-eegfmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-27268-eegfmspeech/article.md) [wiki: arxiv-2607.27268-eegf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.27268-eegf/article.md)
9. <a id="ref-9"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Prior; posted 2026-05-21. [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
10. <a id="ref-10"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Guo, Z., Zhang, S., et al. “Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI.” *Communications Biology*, 2026. doi:[10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1). [concurrent] [wiki: commsbio-11102-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/commsbio-11102-covtsig/article.md) [wiki: doi-s42003-026-11102-1-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-s42003-026-11102-1-covtsig/article.md)
11. <a id="ref-11"></a>Maghsoudi, M., Shamma, S. “Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping.” *arXiv preprint*, 2026. arXiv:[2605.08075](https://arxiv.org/abs/2605.08075). Prior; MEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-shot-imagined-speech-decoding-via-imagined-to-listened-meg-mapping) [wiki: arxiv-2605.08075-i2lmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.08075-i2lmeg/article.md) [wiki: arxiv-2605.08075](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.08075/article.md) [wiki: arxiv-2605-08075-zeromeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-08075-zeromeg/article.md)
12. <a id="ref-12"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). Prior; bioRxiv 2023. [wiki: doi-10.1038-s42003-025-07464-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-025-07464-7/article.md) [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md) [wiki: pmc-11842755-bcilearn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearn/article.md) [wiki: pmc-11842755-bcilearning](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearning/article.md) [wiki: pmc-pmc11842755](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11842755/article.md)
13. <a id="ref-13"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; across-day EEG evaluation with a 95% confidence chance bound, no label-permutation null or nested selection. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
14. <a id="ref-14"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; ECoG; label-shuffling test, no held-out day. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md)
15. <a id="ref-15"></a>Pei, X., Barbour, D. L., Leuthardt, E. C., Schalk, G. “Decoding vowels and consonants in spoken and imagined words using electrocorticographic signals in humans.” *Journal of Neural Engineering*, 2011, 8(4), 046028. doi:[10.1088/1741-2560/8/4/046028](https://doi.org/10.1088/1741-2560/8/4/046028). Prior; ECoG; random-label test, no held-out day. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h) [wiki: pmc-3772685-vowelcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3772685-vowelcons/article.md) [wiki: doi-10.1088-1741-2560-8-4-046028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-4-046028/article.md)
16. <a id="ref-16"></a>Dash, D., Ferrari, P., Malik, S., Montillo, A., Maldjian, J. A., Wang, J. “Determining the Optimal Number of MEG Trials: A Machine Learning and Speech Decoding Perspective.” *Brain Informatics (BI 2018), Lecture Notes in Computer Science*, 2018, 11309, 163–172. doi:[10.1007/978-3-030-05587-5_16](https://doi.org/10.1007/978-3-030-05587-5_16). Prior; MEG; 70/15/15 split. [wiki: pmc-6876632-megtrials](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6876632-megtrials/article.md) [wiki: doi-10.1007-978-3-030-05587-5_16](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-030-05587-5_16/article.md)
17. <a id="ref-17"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Proc. Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 144–150. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Same group; [concurrent]. [concurrent] [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md) [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md)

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
- [`components/M04/imagined-speech-eeg-sessions-and-paired-overt-condition.csv`](../../components/M04/imagined-speech-eeg-sessions-and-paired-overt-condition.csv): M04 topic "imagined-speech-eeg-sessions-and-paired-overt-condition", every candidate paper with its decision (5595 slot-filled, 167 pattern match, usual design in 100, 5 read in full)
- [`components/M05/imagined-speech-eeg-emg-derivation.csv`](../../components/M05/imagined-speech-eeg-emg-derivation.csv): M05 topic "imagined-speech-eeg-emg-derivation", every candidate paper with its decision (7329 slot-filled, 167 pattern match, usual design in 71, 4 read in full)
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv`](../../components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv): M12 topic "imagined-speech-neural-test-partition-and-artifact-controls", every candidate paper with its decision (6960 slot-filled, 309 pattern match, usual design in 14, 5 read in full)


## More reviews in Surface EMG

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/) (2026). Cross-day reuse (M03) and a live 21-day test (M12) depart from the usual design but have priors, so standard. The live test scores a different model and cannot validate the 92.24% holdout.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 ledger studies (M08, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.
- [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/) (2026). Speech synthesis from fused sEMG and lip video is new to the ledger (M05, ahead); span masking (M03) adds a non-significant clean gain; seen speakers only (M12, behind).
- [CS-ETS: Chaos-Inspired Samba-Based EMG-To-Speech Synthesis with Nonlinear Chaotic Losses](../cs-ets-chaos-inspired-samba-based-emg-to-speech-synthesis-with-nonlinear-chaotic-losses/) (2026). Smaller chaos-inspired Samba-based EMG-to-speech model with nonlinear losses; WER improves modestly from 42.20% to 41.26% while parameters drop from 54.10M to 32.03M.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
