# A Silent Password Recognition Framework Based on Lip Analysis

Mohamed Ezz, Ayman Mohamed Mostafa, Abdurrahman A. Nasr. IEEE Access 8, 55354-55371, 2020. [doi:10.1109/ACCESS.2020.2982359](https://doi.org/10.1109/ACCESS.2020.2982359)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ten Arabic digits, 20 speakers, 10 repetitions; silent or voiced not stated | Prompted words recorded per speaker |  | ✕ Not reported (Use without voice is described (Sec. IV Layer 1, Sec. IX); how the corpus was recorded is not stated (Sec. V).) |
| M02 Teacher signal | Digit labels from the prompt | Word labels from the prompt |  | ● Standard |
| M03 Train / calibrate | One HMM per descriptor, 2,000 training records | Per-class HMMs on the own corpus |  | ● Standard |
| M04 Use-time act | Digits mouthed after face recognition; lips carry only the content | Lip motion as credential, checked for identity |  | ● Standard (Visual passwords since 2014; the speaker-specific lip match is dropped.) |
| M05 Sensing | One laptop camera, 640 x 480, 30 fps | One frontal camera |  | ● Standard |
| M06 Decoding | SURF, HoG and Haar descriptors, one HMM each, majority vote | Audio-video decision fusion | 11 of 25 | ● Standard (Hard vote; no tie rule stated.) |
| M07 Runtime aids | None (closed set of ten digits) | None for isolated digits |  | – Not applicable |
| M08 Output | One digit per segment, concatenated into a password | Word or digit class |  | ● Standard |
| M09 Confirmation | Accept or reject by hash comparison; not evaluated | None |  | – Not applicable |
| M10 Correction | None (offline study) | None |  | – Not applicable |
| M11 Eval reference | Prompted digit as reference | Prompted word |  | ● Standard |
| M12 Evaluation | Per-digit accuracy on 2,000 test records; no impostor or attack trial | Impostor error reported | 4 of 5 | ▼ Behind (Undoes the authentication claims of Sec. VIII.) |
| M13 Hardware & limits | Laptop camera; digits combined by XOR | Desktop or laptop camera, offline |  | ● Standard |

</details>

## Verdict

The paper has no shared measure: its 96.2% is ten-digit accuracy on its own corpus of 20 Arabic speakers [[1]](#ref-1), while earlier visual lip-password systems report error against impostors, 7.63% to 20.51% average error in the worst tested scenario [[2]](#ref-2) and a 4.06% equal error rate on digit lip-passwords [[3]](#ref-3), [[4]](#ref-4); the [later] AuthNet reaches a 2.3% equal error rate on MIRACL-VC1 with impostor cases [[4]](#ref-4). Both changed components are standard: visual lip passwords date from 2014 [[2]](#ref-2), [[3]](#ref-3), and voting over descriptor-specific HMMs is a hard-label form of the decision fusion of visual recognisers in [[5]](#ref-5), [[6]](#ref-6). The evaluation is behind: the security conclusions of §VIII rest on no impostor, replay or shoulder-surfing trial, whereas 4 of 5 classifiable earlier lip-authentication systems report impostor error (Appendix). The voting gain over the best single descriptor is 1.3 points at the headline condition and 2.3 on average over N<!--calc-->, with no repeated runs.

## Against the field, component by component

### M04 Use-time action: digits mouthed as a password

**Usual approach:** earlier lip authentication uses lip movement to decide who speaks [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10). Here the face decides identity and the lips carry only the digits (§III-IV).

**State of the art:** the [later] AuthNet (2020) checks face and lip movement together against both impostor kinds, 2.3% equal error rate and 98.0% accuracy on MIRACL-VC1 (Table 3) [[4]](#ref-4).

Verdict: standard as a task: visual passwords date from 2014 [[2]](#ref-2), a work the paper does not cite. The design drops the speaker-specific lip match that [[2]](#ref-2), [[3]](#ref-3) use, so once the face is accepted, anyone who reads or replays the digits passes.

### M06 Decoding: three descriptors, one HMM each, majority vote

**Usual approach:** of 25 earlier lip-reading decoders whose main text names voting, ensembles or decision fusion, 11 fuse an audio and a video recogniser, 2 fuse recognisers of different visual representations, and none takes a hard majority vote over descriptor-specific recognisers (Appendix). Both visual cases fuse scores: patch and holistic HMMs in a two-stream HMM [[5]](#ref-5), per-view HMMs by Viterbi log-likelihood [[6]](#ref-6).

**State of the art:** no result on a shared Arabic digit corpus ranks it; the paper compares itself with English word architectures of 2018 [[11]](#ref-11) (§XI).

Verdict: standard. The hard vote discards the likelihoods the earlier visual fusions use, and no rule is given for a three-way disagreement (§IV). The gain over HoG alone is 2.8, 2.6, 2.9, 1.7 and 1.3 points at N = 2, 4, 6, 8 and 10, 2.3 on average<!--calc-->; the authors chose hand-crafted features and HMMs because Arabic lip data are scarce (§I).

### M12 Evaluation: no impostor or attack trial

**Usual approach:** 4 of 5 classifiable earlier lip-authentication systems report impostor error (Appendix), for example 95 impostor speakers against 200 clients [[8]](#ref-8); the closest tests impostors who know the password and who do not [[2]](#ref-2). The exception scores closed-set identification only [[7]](#ref-7).

**State of the art:** the [later] AuthNet (2020) puts impostor samples of both kinds in its test set, 2.3% equal error rate [[4]](#ref-4).

Verdict: behind (best comparable work, [[2]](#ref-2), read). §IX reports per-digit measures only, which undoes the §VIII statement that the framework "achieved better accuracy in authenticating users", a result reported nowhere, and its anti-spoofing claims.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten Arabic digits, 20 speakers, 10 repetitions; silent or voiced not stated | Prompted words recorded per speaker | – | not reported |
| M02 Training-only supervision | Digit labels from the prompt | Word labels from the prompt | – | standard |
| M03 Training and adaptation | One HMM per descriptor, 2,000 training records | Per-class HMMs on the own corpus | – | standard |
| M04 Use-time action | Digits mouthed after face recognition; lips carry only the content | Lip motion as credential, checked for identity | – | standard |
| M05 Sensors | One laptop camera, 640 x 480, 30 fps | One frontal camera | – | standard |
| M06 Processing and decoding | SURF, HoG and Haar descriptors, one HMM each, majority vote | Audio-video decision fusion (11) | – | standard |
| M07 Lexicon and LM | None (closed set of ten digits) | None for isolated digits | – | not applicable |
| M08 Output | One digit per segment, concatenated into a password | Word or digit class | – | standard |
| M09 Confirmation | Accept or reject by hash comparison; not evaluated | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | Prompted digit as reference | Prompted word | – | standard |
| M12 Evaluation | Per-digit accuracy on 2,000 test records; no impostor or attack trial | Impostor error reported (4) | – | behind |
| M13 Device and cost | Laptop camera; digits combined by XOR | Desktop or laptop camera, offline | – | standard |

## Where the claims outrun the evidence

- **Shoulder-surfing.** §IX shows the digits are readable from video at 96.2%, which suggests an onlooker's camera could read them too<!--calc-->; §VIII asserts the opposite without a test.
- **Speaker independence.** It is claimed because the face is captured first (§II); whether the 2000 test records come from the 20 training speakers is not stated (§V).
- **The comparison.** §XI ranks 96.2% on ten digits against EF-25, MT-1, MT-5, LF-5 and LSTM-5, English word architectures from television [[11]](#ref-11); the authors note the language gap, but vocabulary and data make the ranking void. Its 96.2% digit accuracy also does not compare with Liu and Cheung's 95.94% (§X), a verification rate against impostors. §X credits an Arabic sign-language result and English CUAVE results to papers that report neither.
- **Fig. 7.** It is described as accuracy per number of HMM states, while N is defined as the number of features or figures (§IX); voting falls from 95.8% at N = 6 to 95.6% at N = 8 despite the stated direct correlation.
- **Production mode.** §IV Layer 1 and §IX describe use without voice, but §V does not state that the corpus was recorded silently; Fig. 5 shows lips "whether the spoken words were silent or not".

## What the field needs next

- M12: false acceptance with impostors who know the password, replayed video and a printed face, on held-out speakers.
- M04: measure how readable the silent password is from an onlooker's camera.
- M06: compare the hard vote with likelihood fusion of the three HMMs, with the spread over repeated splits.

## Questions for the authors

- Do the 2000 test records come from the 20 training speakers, and how was the "different distribution" produced?
- Were the digits mouthed without voice during recording?
- What is N in Fig. 7, and how many HMM states and mixtures were used?
- How is a three-way disagreement of the vote resolved?

## Appendix: literature search

**M06 lip-reading-decision-fusion-of-visual-streams.** Inclusion rule: camera lip-reading, visual speech recognition or audio-visual speech recognition decoders first public before 2019-09 whose main text matches a voting, ensemble or decision-fusion term; each labelled from the matching passage. Perception, synthesis, enhancement, facial-expression and voice-activity studies excluded; versions merged by title.

- Window: prior before 2019-09; [concurrent] 2019-09 to 2020-09; [later] after 2020-09.
- Counts (unique studies): 7,345 slot-filled; 1,545 keyword matches on a camera lip-reading record; 452 further records matched only by the voting terms in the main text.
- Dated keyword population: 56 earlier records, 41 studies after merging versions; 16 excluded as non-decoders; 25 decoders labelled.
- Design labels (prior, confirmed): decision fusion of audio and video recognisers 11; decision fusion of separately trained recognisers of different visual representations 2 [[5]](#ref-5), [[6]](#ref-6); other voting (class-pair, frame-label or pixel voting) 4; term named without fusing the study's own recognisers 8; hard majority vote over descriptor-specific recognisers 0.
- Usual design: decision fusion of an audio and a video recogniser, 11 of 25 (confirmed labels within the keyword matches).
- Papers read: [[5]](#ref-5) Sec. 2; [[6]](#ref-6) Sec. 1.
- Recall sample: 30 main-text keyword matches outside the camera lip-reading records, read at the matching passage: 0 with the same design; one cued-speech recogniser fuses lip and hand-shape HMM likelihoods.
- Consistency check: the two visual decision-fusion decoders are recovered by the scan.

**M12 lip-motion-authentication-impostor-test.** Inclusion rule: systems that authenticate a person from lip or mouth motion (camera, ultrasonic or acoustic sensing; silent or voiced), first public before 2019-09, from the collection and from the decoders the target cites; labelled by whether an impostor or attack trial is reported. Audio-visual voice biometrics, murmur or articulograph speaker verification, mouth-motion stability analyses without an accept or reject decision, and datasets excluded.

- Counts (unique studies): 6,960 slot-filled; 26 keyword matches on an authentication term next to a lip or mouth term; 15 added by title search and from the target's reference list.
- Population: 8 prior systems: 3 with source text in the collection [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), 5 cited by the target without source text in the collection [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10) and two more from its reference list; 4 [later] systems; 29 records excluded.
- Design labels (prior): impostor error reported 4: [[8]](#ref-8), [[2]](#ref-2) from their own text; [[3]](#ref-3) and the Rabaneda thesis the target cites from the equal error rates the target reports for them (§II, §X), the former also in [[4]](#ref-4); closed-set identification only 1 [[7]](#ref-7); unclassified 3 (cited without source text).
- Usual design: impostor error reported, 4 of 5 classified; the behind verdict rests on [[2]](#ref-2) and [[8]](#ref-8) read in full plus two works described by equal error rate.
- Papers read: [[2]](#ref-2) Abstract, Sec. 1, Sec. 4; [[7]](#ref-7) Sec. 3-4; [[8]](#ref-8) Sec. 3.1; [[4]](#ref-4) Abstract, Introduction, Table 3.
- State of the art: [later] [[4]](#ref-4), 2.3% equal error rate on MIRACL-VC1 with impostor cases (Table 3).
- Recall check: main-text keyword scan for lip passwords and lip-based authentication over the whole collection, 51 matches, no further prior system.
- Known-item recall: 2 of 2 (the visual-password and lip-feature speaker-recognition systems).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ezz, M., Mostafa, A. M., Nasr, A. A. “A Silent Password Recognition Framework Based on Lip Analysis.” *IEEE Access*, 2020, 8, 55354-55371. doi:[10.1109/ACCESS.2020.2982359](https://doi.org/10.1109/ACCESS.2020.2982359). Target; published 20 March 2020. [wiki: doi-10.1109-access.2020.2982359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.2982359/article.md)
2. <a id="ref-2"></a>Hassanat, A. B. A. “Visual Passwords Using Automatic Lip Reading.” *International Journal of Sciences: Basic and Applied Research (IJSBAR)*, 2014, 13(1), 218-231. arXiv:[1409.0924](https://arxiv.org/abs/1409.0924). Prior; silent visual password with impostor trials; not cited by the target. [wiki: arxiv-1409.0924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1409.0924/article.md)
3. <a id="ref-3"></a>Liu, X., Cheung, Y. “Learning Multi-Boosted HMMs for Lip-Password Based Speaker Verification.” *IEEE Transactions on Information Forensics and Security*, 2014, 9(2), 233-246. doi:[10.1109/TIFS.2013.2293025](https://doi.org/10.1109/TIFS.2013.2293025). Prior; target ref. 58; lip-password speaker verification on digits.
4. <a id="ref-4"></a>Raghavendra, M., Omprakash, P., Mukesh, B. R., Kamath, S. “AuthNet: A Deep Learning Based Authentication Mechanism Using Temporal Facial Feature Movements.” *Proceedings of the AAAI Conference on Artificial Intelligence (Student Abstract)*, 2021, 35(18), 15873-15874. doi:[10.1609/aaai.v35i18.17933](https://doi.org/10.1609/aaai.v35i18.17933). arXiv:[2012.02515](https://arxiv.org/abs/2012.02515). Later; face and lip-movement password authentication with impostor cases on MIRACL-VC1. [later] [wiki: arxiv-2012.02515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.02515/article.md) [wiki: doi-10.1609-aaai.v35i18.17933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v35i18.17933/article.md)
5. <a id="ref-5"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-based analysis of visual speech from multiple views.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 69-73. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Prior; decision fusion of patch-based and holistic visual HMMs. [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
6. <a id="ref-6"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Combining Multiple Views for Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017. arXiv:[1710.07168](https://arxiv.org/abs/1710.07168). Prior; decision fusion of per-view visual GMM-HMM recognisers on OuluVS2. [wiki: isca-zimmermann17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zimmermann17_avsp/article.md) [wiki: arxiv-1710.07168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07168/article.md)
7. <a id="ref-7"></a>Wang, S. L., Liew, A. W. C. “Static and dynamic lip feature analysis for speaker verification.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/wang08_avsp.html> Prior; lip-based speaker verification, 40 speakers. [wiki: isca-wang08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang08_avsp/article.md)
8. <a id="ref-8"></a>Dean, D., Sridharan, S., Lucey, P. “Cascading Appearance-Based Features for Visual Speaker Verification.” *Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-148](https://doi.org/10.21437/Interspeech.2008-148). Prior; visual speaker verification from the lip region with client and impostor tests on XM2VTSDB. [wiki: isca-dean08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean08_interspeech/article.md)
9. <a id="ref-9"></a>Tan, J., Wang, X., Nguyen, C., Shi, Y. “SilentKey: A New Authentication Framework through Ultrasonic-based Lip Reading.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2018, 2(1), 1-18. doi:[10.1145/3191768](https://doi.org/10.1145/3191768). Prior; target ref. 48.
10. <a id="ref-10"></a>Lu, L., Yu, J., Chen, Y., Liu, H., Zhu, Y., Kong, L., et al. “Lip Reading-Based User Authentication Through Acoustic Sensing on Smartphones.” *IEEE/ACM Transactions on Networking*, 2019, 27(1), 447-460. doi:[10.1109/TNET.2019.2891733](https://doi.org/10.1109/TNET.2019.2891733). Prior; target ref. 49.
11. <a id="ref-11"></a>Chung, J. S., Zisserman, A. “Learning to lip read words by watching videos.” *Computer Vision and Image Understanding*, 2018, 173, 76-85. doi:[10.1016/j.cviu.2018.02.001](https://doi.org/10.1016/j.cviu.2018.02.001). Prior; target ref. 1; source of the EF-25, MT-1, MT-5, LF-5 and LSTM-5 architectures.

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
- [`components/M06/lip-reading-decision-fusion-of-visual-streams.csv`](../../components/M06/lip-reading-decision-fusion-of-visual-streams.csv): M06 topic "lip-reading-decision-fusion-of-visual-streams", every candidate paper with its decision (7345 slot-filled, 1545 pattern match, usual design in 11, 3 read in full)
- [`components/M12/lip-motion-authentication-impostor-test.csv`](../../components/M12/lip-motion-authentication-impostor-test.csv): M12 topic "lip-motion-authentication-impostor-test", every candidate paper with its decision (6960 slot-filled, 26 pattern match, usual design in 4, 5 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Disentangling Homophemes in Lip Reading using Perplexity Analysis](../disentangling-homophemes-in-lip-reading-using-perplexity-analysis/) (2020). First pre-trained language model as a lip-reading word stage, but tested only on perfect visemes from transcripts (18.0% LRS2 WER); no bigram baseline, and a later GRU halves the error.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
