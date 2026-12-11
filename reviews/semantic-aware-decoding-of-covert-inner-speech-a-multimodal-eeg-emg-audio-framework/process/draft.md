# Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework

Hossein Ahmadi, Eduardo Santamaría-Vázquez, Luca Mesin, Roberto Hornero. Research Square preprint, 2026. [doi:10.21203/rs.3.rs-9365678/v1](https://doi.org/10.21203/rs.3.rs-9365678/v1)

## Verdict

There is no shared measure for this result: on the authors' own four-command Spanish recordings, covert-test accuracy is 0.416 against 0.25 chance with the held-out subject's overt trials in training, and 0.38 without them (Table II, Table III) [[1]](#ref-1); no other group reports on these data, and in the nearest public setting, four Spanish inner-speech words from 10 people scored on held-out subjects, a [concurrent] model reaches 27.50% to 30.37% per subject [[2]](#ref-2). The components named in the title do not carry the result: dropping EMG and audio from overt training raises covert accuracy from 0.42 to 0.52, and dropping the sentence-embedding prototypes only moves it to 0.39 (Table III). The overt-to-covert transfer is standard: trial-paired alignment of overt and covert epochs follows Sharon and Murthy's multi-phase correlation network [[3]](#ref-3), and 10 of 46 earlier imagined-speech decoders with an overt condition add overt data to imagined training (Appendix). The "semantic" decoding is four-way classification against four fixed sentence vectors with no unseen sentence or class, so it shows class separation, not meaning. Ablation gaps of 0.01 to 0.05 come as means without spread, so the ranking of the alignment terms is unsupported.

## Against the field, component by component

### M02 Training signal: overt EMG and audio, sentence-embedding prototypes

**Usual approach:** Imagined-speech EEG decoders train on cue labels; the paper adds overt-phase EMG and audio as training co-inputs and pulls a semantic head toward frozen sentence-embedding prototypes of the four commands (§II-C to §II-E).

**State of the art:** Earlier imagined-speech decoders already tie neural features to pretrained language models for open output, fNIRS through prompt tuning of Llama2 (2024) [[4]](#ref-4) and Spanish EEG embeddings fed to BERT (2025) [[5]](#ref-5); neither reports four closed commands, so there is no matched number.

Both additions fail on the paper's own evidence. EEG-only overt training (S3-C) gives 0.52; EEG+audio 0.45 and EEG+EMG 0.43 (Table III). The authors themselves call EEG-only supervision "the most robust" there, yet the conclusion credits multimodal overt supervision (§V). EMG helps only within subjects (0.55, S2-L), where no transfer across people is needed. Without prototypes (P1) accuracy is 0.39 against 0.42, which the authors call close to the baseline (§III-E). The retrieval score (top-1 0.458, Table II) ranks four fixed vectors, one per class, on overt-validation trials, not on the covert test. Verdict: standard.

### M03 Training procedure: overt-to-covert transfer with paired-trial and covariance alignment

**Usual approach:** Of 46 earlier imagined-speech decoders with an overt condition, 26 train on imagined trials only, 9 apply an overt-trained model and 10 add overt data to imagined training (Appendix); the paper takes the third route, with a trial-paired NT-Xent stage and CORAL covariance matching (§II-G).

**State of the art:** The largest earlier gain from overt data on a closed imagined set is DAL's, 48.41% on four words within subjects (2021) [[6]](#ref-6); speaker-independently, articulated-speech EEG did not improve imagined vowels [[7]](#ref-7). Here removing the paired stage costs 0.05 and removing CORAL 0.02 (Table III).

Sharon and Murthy already used inter-phase information in training "to strengthen single phase unit discrimination" [[3]](#ref-3), and overt EEG entered imagined training again in 2025 [[8]](#ref-8), [[9]](#ref-9). The paper cites neither, and its claim of an approach no one had combined (§I) holds only for the conjunction with EMG, audio and the held-out-subject test, given the 10 earlier designs with overt data in imagined training (Appendix). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued perception, overt, covert, rest per trial | Cued production | – | standard |
| M02 Training-only supervision | Overt EMG and audio co-inputs; sentence-embedding prototypes | Cue labels | – | standard |
| M03 Training and adaptation | Four-stage overt-to-covert transfer, paired NT-Xent, CORAL | Imagined-only, of 46 (26) | – | standard |
| M04 Use-time action | Four Spanish commands, closed set | Small closed set | – | standard |
| M05 Sensors | 63 EEG + 2 surface EMG channels | Scalp EEG | – | standard |
| M06 Processing and decoding | EEGNet-style CNN, audio CNN, ArcFace head | Compact EEG CNN | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Command class | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue as label | Cue as label | – | standard |
| M12 Evaluation | Held-out-subject covert test with the subject's overt trials in training | Held-out subjects or within-subject CV | – | standard |
| M13 Device and cost | Offline, 10 healthy adults | Offline, healthy adults | – | standard |

## Where the claims outrun the evidence

- The claim that multimodal supervision and semantic alignment "contribute to robust and interpretable representations" (§V) is contradicted for accuracy by S3-C (0.52) and P1 (0.39) in Table III.
- Table III gives one mean per variant without spread (§III-E), with the backbone not retuned per variant (§IV); the R2 note "small but systematic loss" rests on 0.40 against 0.42.
- The baseline is not the best row of its own table (§III-E): C1 (0.46) and S3-C (0.52) both beat it.
- Overt trials are split at trial level across subjects (§II-F), so overt validation shares runs with training, and the temperature fitted there is applied to the covert test (§II-H).
- Covert EMG enters the decoder input (§II-C), whereas the public four-word inner-speech corpus records EMG only to check mouth movement [[10]](#ref-10); no EMG-only covert result bounds what residual articulation contributes.
- Eight of ten per-subject covert accuracies are multiples of 1/96 (Table II, §III-B), while Table I lists 480 trials per subject<!--calc-->; the test-set size is not stated.

## What the field needs next

- M02: sentences or classes held out of training, so that prototype alignment can show meaning beyond class labels.
- M03: alignment ablations over seeds with confidence intervals, against a tuned EEG-only baseline.
- M05: an EMG-only covert decoder beside a covert EEG decoder with EMG regressed out.
- M12: per-subject trial counts, with the strict leave-one-subject-out result as the headline.

## Questions for the authors

1. How many covert test trials per held-out subject enter Table II?
2. Why is the full multimodal model, not the EEG-only variant at 0.52, the baseline?
3. What is the run-to-run spread of the Table III variants?
4. How well does the sentence model separate the four Spanish command sentences?
5. What does an EMG-only decoder reach on covert trials?

## Appendix: literature search

M03 overt-to-imagined-neural-transfer. Inclusion rule: decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt or mouthed condition; design compared: how overt data enter the imagined decoder (none; an overt-trained model applied to imagined trials; overt data used in imagined training, including joint training, paired-trial alignment, fine-tuning and domain adaptation). Reviews, perception studies, data descriptors without a decoder, speech-mode classification, speaker identification, attempted speech by paralysed users and studies without an overt condition are excluded; versions counted once; prior = first public before 2025-10-10, [concurrent] 2025-10-10 to 2026-10-10.

- Counts: 1,526 slot-filled studies for the training slot; 328 unique studies with keyword matches for the topic (main text). The topic table's 2025-02 population of 40 unique studies was extended by a screen of 26 candidates dated 2022-01 to 2026-04, including the date-unresolved records (6 included; 20 excluded, among them the target, one [concurrent] work and seven studies without an overt condition).
- Prior population: 46 unique studies (43 with records plus three works counted by citation).
- Designs (pattern match tier, unique studies): imagined trials only 26; overt-trained model applied to imagined trials 9 (one by citation); overt data in imagined training 10 (two by citation); other cross-condition decoding 1. Trial-paired cross-phase alignment within the third design: 1, [[3]](#ref-3).
- Same-group priors: five earlier or [concurrent] works by the authors (semantic EEG features, visual imagery, ERP and motor-imagery decoders); excluded (no imagined-speech decoder with an overt condition).
- Usual design: imagined trials only, 26 of 46 (pattern match).
- Read at the matching passage: [[3]](#ref-3) (Abstract, Sec. 1), [[7]](#ref-7) (Abstract), [[6]](#ref-6) (Abstract), [[8]](#ref-8) (Methods), [[9]](#ref-9) (Abstract), [[2]](#ref-2) [concurrent] (Table 8), [[10]](#ref-10) (Technical validation); for the training-signal comparison, [[4]](#ref-4) (Abstract) and [[5]](#ref-5) (Abstract).
- Known-item recall: 1.0 (6 of 6 works the target cites on overt and imagined speech decoding that have records).

## References

Numbered by first citation. BibTeX in the same order and keys: [semantic-aware-decoding-of-covert-inner-speech-a-multimodal-eeg-emg-audio-framework.bib](semantic-aware-decoding-of-covert-inner-speech-a-multimodal-eeg-emg-audio-framework.bib).

1. <a id="ref-1"></a>Ahmadi, H., Santamaría-Vázquez, E., Mesin, L., Hornero, R. “Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework.” *Research Square*, 2026. doi:[10.21203/rs.3.rs-9365678/v1](https://doi.org/10.21203/rs.3.rs-9365678/v1). Target. Preprint posted 10 April 2026. [wiki: doi-10.21203-rs.3.rs-9365678-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9365678-v1/article.md)
2. <a id="ref-2"></a>Dong, L., Shao, H., Zhang, L., Li, L. “STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition.” *Sensors*, 2025, 25(21), 6541. doi:[10.3390/s25216541](https://doi.org/10.3390/s25216541). Concurrent (published 23 October 2025). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stcca-spatial-temporal-coupled-cross-attention-through-hierarchical-network-for-eeg-based-speech-recognition) [wiki: pmc-12610093-stcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12610093-stcca/article.md) [wiki: doi-10.3390-s25216541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25216541/article.md)
3. <a id="ref-3"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Prior. [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
4. <a id="ref-4"></a>Zhang, S., Alam, E., Baber, J., Bianco, F., Turner, E., Chamanzar, M., et al. “MindSpeech: Continuous Imagined Speech Decoding using High-Density fNIRS and Prompt Tuning for Advanced Human-AI Interaction.” *arXiv*, 2024. arXiv:[2408.05362](https://arxiv.org/abs/2408.05362). Prior. [wiki: arxiv-2408.05362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.05362/article.md)
5. <a id="ref-5"></a>Rastogi, S., Dadwal, H., Modi, K., Bedi, J., Singh, J. “Towards Sentence Level Imagined Speech Generation from EEG signals.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-2670](https://doi.org/10.21437/Interspeech.2025-2670). Prior. [wiki: isca-rastogi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25_interspeech/article.md)
6. <a id="ref-6"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior. [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
7. <a id="ref-7"></a>Bras, C., Patel, T., Scharenborg, O. “Using articulated speech EEG signals for imagined speech decoding.” *Interspeech 2024*, 2024, 407-411. doi:[10.21437/Interspeech.2024-1289](https://doi.org/10.21437/Interspeech.2024-1289). Prior. [wiki: isca-bras24-articeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bras24-articeeg/article.md)
8. <a id="ref-8"></a>Alonso-Vázquez, D., Mendoza-Montoya, O., Caraza, R., Martinez, H. R., Antelis, J. M. “From pronounced to imagined: improving speech decoding with multi-condition EEG data.” *Frontiers in Neuroinformatics*, 2025, 19, 1583428. doi:[10.3389/fninf.2025.1583428](https://doi.org/10.3389/fninf.2025.1583428). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/from-pronounced-to-imagined-improving-speech-decoding-with-multi-condition-eeg-data) [wiki: doi-10.3389-fninf.2025.1583428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2025.1583428/article.md) [wiki: pmc-12245923-imaginedeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-imaginedeeg/article.md) [wiki: pmc-12245923-multicond](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-multicond/article.md) [wiki: pmc-12245923-pron2img-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-pron2img-eeg/article.md)
9. <a id="ref-9"></a>Li, P., Chen, F., Wu, X. “EEG-based Speech Decoding Based on Multi-mode Joint Modeling.” *Interspeech 2025*, 2025, 5598-5602. doi:[10.21437/Interspeech.2025-769](https://doi.org/10.21437/Interspeech.2025-769). Prior. Interspeech 2025, 17-21 August 2025. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-speech-decoding-based-on-multi-mode-joint-modeling) [wiki: isca-li25j-multimode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25j-multimode/article.md) [wiki: isca-li25j_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25j_interspeech/article.md)
10. <a id="ref-10"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; data descriptor. [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md)
