# MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding

Mengchun Zhang, Kateryna Shapovalenko, Yucheng Shao, Eddie Guo, Parusha Pradhan. NeurIPS 2025 Workshop: Foundation Models; arXiv preprint, November 2025. [arXiv:2511.18294](https://arxiv.org/abs/2511.18294)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Tasks of four public EEG corpora | Corpus task |  | ● Standard (Taken from the source corpora.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal; reconstruction and contrastive terms use the same EEG and labels.) |
| M03 Train / calibrate | Pooled subjects; unseen latent normalized on scored trials | Pooled training without test-subject statistics |  | ✕ Not reported (Calibration count and its exclusion from scoring are not stated (Sec. 3.3).) |
| M04 Use-time act | Imagined speech prompts | Instructed imagery |  | ● Standard (As in the source corpus.) |
| M05 Sensing | Scalp EEG of source corpora | Scalp EEG |  | ● Standard (As in the source corpus.) |
| M06 Decoding | DDPM, autoencoder, supervised contrastive term; latent classifier | DDPM, conditional autoencoder, latent classifier; of 5 prior | 3 of 5 | ● Standard (Own ablation: the configuration without diffusion scores higher on unseen imagined speech.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set classifier.) |
| M08 Output | Class label (11 prompts) | Class labels |  | ● Standard (As in the source corpus.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus labels; own seen and unseen split | Corpus labels |  | ● Standard (Corpus labels.) |
| M12 Evaluation | 2 of 14 subjects held out | Leave-one-subject-out, where unseen subjects are tested; of 12 prior | 5 of 12 | ▼ Behind (5 of 12 earlier KARA ONE decoders test every subject as unseen; the Mixup lead rests on two held-out people.) |
| M13 Hardware & limits | Laboratory, offline | Laboratory recording |  | – Not applicable (Offline study.) |

</details>

## Verdict

On 11-prompt KARA ONE imagined speech, MultiDiffNet's 11.62% (12.12% with Mixup) on two held-out subjects (Table 1) [[1]](#ref-1) stood below the best earlier result on unseen subjects without their labels, 35.82% under leave-one-subject-out over 14 subjects [[2]](#ref-2), and far below few-shot prototypical networks that use labeled trials of the test subject [[3]](#ref-3), 93.84% in a [concurrent] system [[4]](#ref-4); the paper cites none of them (References). The decoder (M06) is standard: 3 of 5 earlier diffusion EEG decoders share its design (Appendix), and the paper's own ablation scores 13.76% on unseen imagined-speech subjects without diffusion against 11.62% with it (Table 17). The evaluation (M12) is behind: 5 of 12 earlier KARA ONE decoders test every subject as unseen (Appendix), this paper 2 of 14, so its 1.51-point Mixup lead rests on two people<!--calc-->. In the released code, unseen-subject normalization (M03) uses statistics of trials that are then scored; the paper gives no count.

## Against the field, component by component

### M06 Decoder: diffusion model trained with the classifier

**Usual approach:** 3 of 5 earlier diffusion EEG decoders train a DDPM with a conditional autoencoder and classify from its latent (Appendix), all from one group [[5]](#ref-5) [[6]](#ref-6) [[7]](#ref-7). MultiDiffNet adds a supervised contrastive term, absent from the 4 with source text (Appendix).

**State of the art:** No earlier diffusion decoder reports unseen subjects (Appendix); within subjects, Diff-E (2023) reached 60.63% on 13 classes [[5]](#ref-5).

The authors say Diff-E "did not address cross-subject generalization" (Sec. 2): the new element is the setting, not the decoder. Removing diffusion drops Diff-E from 60.63% to 46.59% [[5]](#ref-5) and the overt-speech ensemble from 85.47% to 68.12% [[6]](#ref-6). Without diffusion, MultiDiffNet scores 13.76% on unseen imagined-speech subjects against 11.62% (Table 17) and 85.58% against 84.72% on SSVEP (Table 13). Its own data do not show that the diffusion latent drives generalization. Standard.

### M12 Evaluation: two held-out subjects instead of leave-one-subject-out

**Usual approach:** 6 of 12 earlier KARA ONE decoders test no unseen subject; 5 use leave-one-subject-out over every subject [[8]](#ref-8) [[9]](#ref-9) [[2]](#ref-2) [[10]](#ref-10), 1 few-shot meta-testing [[3]](#ref-3), none a fixed held-out subset (Appendix). MultiDiffNet holds out 2 of 14 (config.py), calling leave-one-subject-out "computationally expensive" (Sec. 4.1).

**State of the art:** Without test-subject labels, Sharon and Murthy (2020) report 35.82% on 11 prompts, leave-one-subject-out over 14 subjects, with spoken-phase EEG in training [[2]](#ref-2). With few labeled trials of the test subject, prototypical networks report near-perfect 11-class accuracy on 12 subjects [[3]](#ref-3) and 93.84% under leave-one-subject-out [[4]](#ref-4) [concurrent].

The protocol undoes the imagined-speech conclusion of Sec. 4.3. With 9.09% chance, EEGNet sits 1.5 points above it and MultiDiffNet 2.5, or 3.0 with Mixup<!--calc-->. The base model's 1.01-point lead is inside its 1.29 seed spread; the 1.51-point Mixup lead clears both spreads, but on the same two people<!--calc-->. The high figures are not settled either: Sharon's grid search does not name its subjects (Sec. 4) [[2]](#ref-2), the few-shot figures use labeled test-subject trials<!--calc-->, a 2026 re-evaluation [concurrent] puts within-category KARA ONE pairs at 48.8 to 55.7% against 50% chance but phone-word pairs at 93.2% [[11]](#ref-11), and a [later] leakage-controlled analysis finds no cross-subject KARA ONE cell above threshold [[12]](#ref-12). Seen-subject accuracy (17.57%, Mixup) trails 53.36% on a mixed-subject test with a phonological-feature stage (28.08% without) [[9]](#ref-9) and 57.15% on 8 subjects within-subject [[13]](#ref-13). Behind.

### M03 Training and adaptation: unseen-subject normalization

**Usual approach:** Leave-one-subject-out KARA ONE decoders "train the network on the data of 13 subjects and test on the 14th subject" [[9]](#ref-9), with no per-subject step.

**State of the art:** Diff-E (2023) tests held-out trials of training subjects and needs no such step [[5]](#ref-5).

Sec. 3.3 takes unseen-subject statistics from "their own calibration trials" without a count; the released code uses label-free latent statistics of the first half of each unseen imagined-speech subject's samples, all then scored (main.py). This is transductive adaptation, not label leakage, and is not stated. Not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Tasks of four public EEG corpora | Corpus task | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Pooled subjects; unseen latent normalized on scored trials | Pooled training without test-subject statistics | – | not reported |
| M04 Use-time action | Imagined speech prompts | Instructed imagery | – | standard |
| M05 Sensors | Scalp EEG of source corpora | Scalp EEG | – | standard |
| M06 Processing and decoding | DDPM, autoencoder, supervised contrastive term; latent classifier | DDPM, conditional autoencoder, latent classifier; of 5 prior (3) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Class label (11 prompts) | Class labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus labels; own seen and unseen split | Corpus labels | – | standard |
| M12 Evaluation | 2 of 14 subjects held out | Leave-one-subject-out, where unseen subjects are tested; of 12 prior (5) | 35.82%, 11 prompts, leave-one-subject-out, no test-subject labels [[2]](#ref-2) | behind |
| M13 Device and cost | Laboratory, offline | Laboratory recording | – | not applicable |

## Where the claims outrun the evidence

- "State-of-the-art generalization" (Abstract) holds for SSVEP (84.72% vs 81.08%); on unseen P300 subjects MultiDiffNet trails all five baselines (79.47% vs 85.63 to 87.24%), on motor imagery EEGNet (39.24% vs 46.18%), as the authors concede (Table 1, Sec. 4.3).
- "Consistently reduces the seen–unseen accuracy gap across all tasks" (Sec. 4.3) fails on P300 (5.88 vs 1.55 points) and imagined speech (3.93, 5.45 with Mixup, vs 0.65) (Table 1)<!--calc-->.
- Appendix Table 2 gives MultiDiffNet 76.26% unseen P300 accuracy, Table 1 79.47%, while EEGNet matches (87.24%); on motor imagery EEGNet's lead shrinks from 6.94 to 3.64 points (46.18 vs 39.24; 43.89 vs 40.25)<!--calc-->.

## What the field needs next

- M12: leave-one-subject-out on all 14 KARA ONE subjects for MultiDiffNet, EEGNet, Sharon and Murthy's model and a few-shot prototypical network, with a permutation null and the test subject's labels kept out.
- M06: the full model against the same network without diffusion, on that protocol.

## Questions for the authors

- How many calibration trials per unseen subject, and are they scored?
- Which of Table 1 and Appendix Table 2 is final for P300 and motor imagery?

## Appendix: literature search

Window: prior = first public before 2025-05; [concurrent] 2025-05 to 2026-05; [later] after 2026-05, by month (target first public November 2025, arXiv:2511.18294v1). Candidates merged by title; the target's 46 references screened by the same rules.

- M06, diffusion-model-eeg-decoding. Inclusion rule: EEG decoding studies that train a denoising diffusion model as part of the decoder, jointly with a classifier, as a feature learner, as an output generator or to generate training samples; diffusion used only to synthesize EEG without a decoding result, reviews and non-generative uses of the word excluded. Slot-filled 7,345 unique studies; keyword matches 13 unique studies, plus 5 records from the target's references. Prior unique studies 5 (4 with source text, 1 cited by the target without source text): DDPM with conditional autoencoder and latent classifier 3 [[5]](#ref-5) [[6]](#ref-6) [[7]](#ref-7); diffusion vocoder as output stage 1; diffusion-generated training samples 1 (from title); supervised contrastive term on the latent 0; result on unseen subjects 0 of the 4 with source text. Excluded from the target's references: three EEG synthesis studies with no decoding result. [concurrent] 2, [later] 2. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), target. Known-item recall 1.0.
- M12, kara-one-imagined-speech-cross-subject-test. Inclusion rule: decoders that report imagined-speech classification from KARA ONE, any class subset; reviews, dataset papers, studies that only cite the corpus, overt-only analyses and non-decoders excluded; design compared: accuracy on subjects absent from training, whether labeled trials of the test subject are used, and whether it covers all 11 prompts. Slot-filled 6,960 unique studies; keyword matches 16 unique studies in study records and 69 further records by source-text search; 91 records screened (with the corpus paper from the target's references and three works found in the citing literature), 23 unique studies included. Prior 12, all classified (the corpus paper as described by Saha et al., Hernandez-Galvan et al. as described by two later works): no result on subjects absent from training 6 (within-subject 4, mixed-subject 2); leave-one-subject-out over every subject 5 [[8]](#ref-8) [[9]](#ref-9) [[2]](#ref-2) [[10]](#ref-10); few-shot meta-testing with labeled test-subject support 1 [[3]](#ref-3); 11-prompt accuracy on unseen subjects without their labels 1 [[2]](#ref-2); fixed held-out subset 0. [concurrent] 5 besides the target, one with 11-class accuracy on unseen subjects, few-shot [[4]](#ref-4); [later] 5, one leakage-controlled cross-subject analysis [[12]](#ref-12). Read in full: [[2]](#ref-2), [[9]](#ref-9), [[13]](#ref-13), [[11]](#ref-11), [[12]](#ref-12), target. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint; preliminary version at the NeurIPS 2025 Workshop: Foundation Models*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). Target. Fixed version arXiv:2511.18294v1 (49 pages); code at https://github.com/eddieguo-1128/DualDiff. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)
2. <a id="ref-2"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
3. <a id="ref-3"></a>Hernandez-Galvan, A., Ramirez-Alonso, G., Ramirez-Quintana, J. “A prototypical network for few-shot recognition of speech imagery data.” *Biomedical Signal Processing and Control*, 2023, 86, 105154. doi:[10.1016/j.bspc.2023.105154](https://doi.org/10.1016/j.bspc.2023.105154).
4. <a id="ref-4"></a>Zhang, Y., Ding, Y., Chen, F. “Towards Telepathic Communication: A Multi-Band EEG Model for Imaginary Speech Decoding.” *Asia Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC)*, 2025. doi:[10.1109/APSIPAASC65261.2025.11248991](https://doi.org/10.1109/APSIPAASC65261.2025.11248991). [concurrent]
5. <a id="ref-5"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Interspeech*, 2023. arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Fixed version arXiv:2307.14389v1 (26 Jul 2023). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md)
6. <a id="ref-6"></a>Kim, S., Jo, H., Ko, E. “EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models.” *arXiv preprint*, 2024. arXiv:[2411.09302](https://arxiv.org/abs/2411.09302). [wiki: arxiv-2411.09302](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09302/article.md)
7. <a id="ref-7"></a>Park, J., Lee, S., Kim, S., Lee, S. “Towards Dynamic Neural Communication and Speech Neuroprosthesis Based on Viseme Decoding.” *arXiv preprint*, 2025. arXiv:[2501.14790](https://arxiv.org/abs/2501.14790). [wiki: arxiv-2501.14790](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.14790/article.md)
8. <a id="ref-8"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts) [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
9. <a id="ref-9"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech*, 2019. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
10. <a id="ref-10"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md)
11. <a id="ref-11"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). [concurrent] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
12. <a id="ref-12"></a>Adeika, B. I., Osuagwu, O. “Cross-subject decoding of imagined speech from scalp EEG: a leakage-controlled evaluation on three public corpora.” *arXiv preprint*, 2026. arXiv:[2610.20954](https://arxiv.org/abs/2610.20954). [later]
13. <a id="ref-13"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *IEEE India Council International Conference (INDICON)*, 2019. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation-2026-12-11.md`](evaluation-2026-12-11.md): independent evaluation by a second reviewer
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/cross-subject-pooled-training.csv`](../../components/M03/cross-subject-pooled-training.csv): M03 topic "cross-subject-pooled-training", every candidate paper with its decision (1526 slot-filled, 370 pattern match, usual design in 90, 4 read in full)
- [`components/M06/diffusion-model-eeg-decoding.csv`](../../components/M06/diffusion-model-eeg-decoding.csv): M06 topic "diffusion-model-eeg-decoding", every candidate paper with its decision (7345 slot-filled, 13 pattern match, usual design in 3, 3 read in full)
- [`components/M12/eeg-held-out-subject-test.csv`](../../components/M12/eeg-held-out-subject-test.csv): M12 topic "eeg-held-out-subject-test", every candidate paper with its decision (6960 slot-filled, 153 pattern match, usual design in 46, 2 read in full)
- [`components/M12/kara-one-imagined-speech-cross-subject-test.csv`](../../components/M12/kara-one-imagined-speech-cross-subject-test.csv): M12 topic "kara-one-imagined-speech-cross-subject-test", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 6, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
