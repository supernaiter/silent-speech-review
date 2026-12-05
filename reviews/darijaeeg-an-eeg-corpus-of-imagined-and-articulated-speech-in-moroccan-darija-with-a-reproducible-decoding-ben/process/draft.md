# DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark

Sanae Belfrouh, Fatima Zahra Salmam, Rahhal Errattahi, Owais Mujtaba Khanday, Mohamed Baha Ben Ticha, Marc Ouellet, Jose A. Gonzalez-Lopez. arXiv preprint, 2026. [arXiv:2612.06184](https://arxiv.org/abs/2612.06184)

## Verdict

The paper changes the recording design (M04: one speaker over eight days, paired imagined and articulated words) and the evaluation protocol (M12: held-out days, nested selection, a detectability bound, source controls) [[1]](#ref-1). Both are standard: ten EEG sessions of one participant were already recorded [[2]](#ref-2), uncited here, and the protocol, though stricter than the random or k-fold split of 56 of 114 prior studies (pattern match, Appendix), is shown on one participant. Measurement (M05) is behind corpora that record EMG [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2). The main claim holds: the nested imagined estimate of 7.62% is below the 8.13% bound at 80% power (§3.4, §2.9). Two statements outrun the design: the "unseen day" enters a projection through its unlabelled trials (§2.7), and the articulated positive control is largely peripheral by the paper's own maps (§3.3).

## Against the field, component by component

### M04 Use-time action: deep single-speaker recording

**Usual approach:** several participants, one session or day each: 100 of 114 prior studies carry no held-out-session or multi-day term (pattern match, Appendix); Thinking out loud records three sessions on one day [[3]](#ref-3). DarijaEEG records one speaker on eight days (§2.3).

**State of the art:** the deepest single-speaker EEG corpus (2024) is overt, 175 h with 48% top-1 on 512 phrases [[4]](#ref-4); for inner speech, ten EEG sessions of one participant gave mostly chance [[2]](#ref-2), and Chisco spans 5 days [[5]](#ref-5). Darija adds data, not design.

Three confounds, all conceded: fixed block order (§5), a team-member participant (§2.1), and a written cue that may explain the only time-resolved imagined information, before the go signal (§3.4, §5). Verdict: standard.

### M05 Measurement: no EMG derivation

**Usual approach:** no EMG term in 71 of 114 prior studies (pattern match, Appendix); DarijaEEG records 64 EEG channels and audio (§2.4).

**State of the art:** perioral EMG with EEG and audio over 175 h (2024) [[4]](#ref-4); EMG controls for mouth movement [[3]](#ref-3) and jaw EMG [[2]](#ref-2) in imagined-speech corpora.

The paper's own maps point to a peripheral source: 43 of 64 single electrodes decode articulated words, peaking at jaw-exposed FT9 (§3.3); eight occipital electrodes reach 8.8 to 12.0%; activity above 55 Hz reaches 14.3 to 17.2% (§3.4). Verdict: behind the best comparable work, three prior corpora read in full; the authors recommend EMG themselves (§5).

### M06 Decoding: reference pipelines

**Usual approach:** EEGNet-family CNNs are the most frequent named architecture (38 of 114, pattern match), tangent-space features next (25 of 114); the paper runs both (§2.7).

**State of the art:** in 2025, on an unseen-subject split, 11 classes and 14 subjects, MultiDiffNet reaches 12.12% against 10.61% for EEGNet [[6]](#ref-6), near 9.1% chance (inference). Held-out subject and held-out day differ, so the values do not rank.

The networks are untuned (§2.7) and no pretrained model is run, though §4 proposes fine-tuning foundation models. Verdict: standard.

### M12 Evaluation: partitions, selection and controls

**Usual approach:** random or k-fold split, 56 of 114 (pattern match, Appendix); held-out session 14, nested selection 3, permutation null 7. The paper holds out each of eight days (§2.8).

**State of the art:** in 2026, subject-specific nested cross-validation on nine datasets left within-category decoding mostly at chance, best 62.7% pairwise [[7]](#ref-7); DarijaEEG agrees under a held-out day.

None of the 114 prior studies pairs a held-out-session term with a label-permutation term (pattern match, Appendix); Csaky et al. hold out sessions without a label-permutation null [[2]](#ref-2); Van Dyck and Van Hulle nest selection and use sign-flip permutation tests, but within-subject 5-fold splits [[7]](#ref-7). The checks overturn three apparent imagined results: the best of 32 configurations (8.18%, pHolm 0.19), articulated-to-imagined transfer (8.68%, 7.46% without the jaw ring) and a pre-go cluster (§3.4). Held-out speakers, tested by the same group in [concurrent] work [[8]](#ref-8), are impossible here (§5). Verdict: standard, shown on one participant.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued production | Cued trials | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-participant training; optional unsupervised recentring | Per-participant training | – | standard |
| M04 Use-time action | One speaker, eight days, paired conditions | Several participants, one session each (pattern match 100) | 175 h overt EEG, one speaker (2024) [[4]](#ref-4) | standard |
| M05 Sensors | 64-channel EEG and audio, no EMG | No EMG term (pattern match 71) | Perioral EMG with EEG (2024) [[4]](#ref-4) | behind |
| M06 Processing and decoding | Ten linear pipelines, two CNNs | EEGNet-family CNN (pattern match 38) | 12.12%, unseen subjects, 11 classes (2025) [[6]](#ref-6) | standard |
| M07 Lexicon and LM | None; closed set | None | – | not applicable |
| M08 Output | One of fifteen word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels; audio check | Cue-defined labels | – | standard |
| M12 Evaluation | Held-out days, nested selection, controls | Random or k-fold split (pattern match 56) | Nested CV, nine datasets, 62.7% pairwise (2026) [[7]](#ref-7) | standard |
| M13 Device and cost | Offline; 64-channel gel cap | Offline laboratory EEG | – | standard |

## Where the claims outrun the evidence

- "Unseen day": the projection uses the mean covariance of all sessions, test session included (§2.7); §2.10 does not forbid it, and Table 4 uses it.
- Positive control: §3.3 says a weak imagined result "cannot be attributed to a failure of the pipeline". A signal at 43 of 64 electrodes that gains 14.1 points from xDAWN (§3.3) tests a strong signal, not a weak one; the simulated-recording check (Data availability) gives no effect size.
- The 8.13% bound assumes independent trials, as the authors note (§2.9).

## What the field needs next

- M05: perioral or jaw EMG with every articulated block, with EMG-only decoding reported.
- M12: exclude test-day statistics, or report both variants.
- M04: counterbalanced order, an auditory cue, more Darija speakers.
- M06: a pretrained EEG model under the same partitions.

## Questions for the authors

- How does Table 4 change when projection and recentring exclude the test session?
- How many seeds lie behind the network values, and what is the per-session spread?
- What effect size was implanted in the simulated recordings?

## Appendix: literature search

Population for all four topics: scalp-EEG imagined, covert or inner-speech classifiers and corpora with a decoder (ledger pattern of the published M06 word-classification table: 256 folders, 167 unique studies); 13 excluded by title (reviews, surveys, competition reports, intracranial); 154 included, of which 114 prior (before 2026-06), 11 [concurrent] and 29 first public in 2026 with the month unresolved, counted apart. Design counts are full-text pattern matches over the body text, unique studies, upper bounds.

- M04 imagined-speech-eeg-sessions-and-paired-overt-condition. inclusion rule: the population above; design compared: overt condition on the same items, and one participant over several sessions or days. Ledger: 5,595 slot-filled, 167 pattern match (unique studies). Usual design: no held-out-session or multi-day term, 100 of 114 (pattern match); overt-condition term 63 of 114; both terms 7 of 114. Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4).
- M05 imagined-speech-eeg-emg-derivation. inclusion rule: the population above; design compared: dedicated EMG derivation recorded during the speech conditions. Ledger: 7,329 slot-filled, 167 pattern match. Usual design: no EMG term, 71 of 114; EMG term 43 of 114 (pattern match, includes artifact mentions); EMG derivation confirmed in 3 read priors: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4).
- M06 imagined-speech-eeg-word-classification (published table, appended). inclusion rule: published rule; design terms at target time. Ledger: 7,345 slot-filled, 167 pattern match. Prior counts of 114: EEGNet 38, Riemannian or tangent space 25, ShallowConvNet or DeepConvNet 13, xDAWN 1, foundation or pretrained model 11. Read in full: [[6]](#ref-6). Known-item recall of the published table: 1.0.
- M12 imagined-speech-neural-test-partition-and-artifact-controls (published table, appended). inclusion rule: the population above; design compared: random or k-fold split, held-out session or subject, nested selection, permutation null, detectability bound. Ledger: 6,960 slot-filled, 309 pattern match (all-signal table population). Prior counts of 114: random or k-fold split 56, held-out session or day 14, held-out subject 49, nested selection 3, permutation null 7, power or detectability term 10; held-out session with nested selection 1, held-out session with permutation null 0. Read in full: [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8). Known-item recall of the published table: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [darijaeeg-an-eeg-corpus-of-imagined-and-articulated-speech-in-moroccan-darija-with-a-reproducible-decoding-ben.bib](darijaeeg-an-eeg-corpus-of-imagined-and-articulated-speech-in-moroccan-darija-with-a-reproducible-decoding-ben.bib).

1. <a id="ref-1"></a>Belfrouh, S., Salmam, F. Z., Errattahi, R., Khanday, O. M., Ben Ticha, M. B., Ouellet, M., et al. “DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark.” *arXiv preprint*, 2026. arXiv:[2612.06184](https://arxiv.org/abs/2612.06184). Target.
2. <a id="ref-2"></a>Csaky, R., van Es, M. W. J., Parker Jones, O., Woolrich, M. “Towards decoding inner speech from EEG and MEG.” *bioRxiv*, 2025. doi:[10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161). Prior; one participant over ten EEG sessions, jaw EMG. [wiki: doi-10.1101-2025.10.13.682161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.10.13.682161/article.md)
3. <a id="ref-3"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; preprint bioRxiv 2021; EMG control channels. [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md)
4. <a id="ref-4"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). Prior; one participant, perioral EMG. [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
5. <a id="ref-5"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; three participants over 5 days. [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md) [wiki: doi-10.1038-s41597-024-04114-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-04114-1/article.md)
6. <a id="ref-6"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md)
7. <a id="ref-7"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Prior; posted 2026-05-21. [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
8. <a id="ref-8"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Proc. Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 144–150. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Same group. [concurrent] [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md) [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md)
