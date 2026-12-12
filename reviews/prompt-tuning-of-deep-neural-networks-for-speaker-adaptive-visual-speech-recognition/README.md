# Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition

Kim, M., Kim, H.-I., Ro, Y. M. · IEEE Transactions on Pattern Analysis and Machine Intelligence · 2025 (arXiv 2023) · [doi:10.1109/TPAMI.2024.3484658](https://doi.org/10.1109/TPAMI.2024.3484658) · [arXiv:2302.08102](https://arxiv.org/abs/2302.08102)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID sentences, LRW words | Read or broadcast speech |  | ● Standard (Published corpora.) |
| M02 Teacher signal | Text labels only | Text labels |  | ● Standard (No training-speaker labels needed.) |
| M03 Train / calibrate | Addition, padding and concatenation prompts on a frozen model | No adaptation design named, of 331 | 246 of 331 | ▲ Ahead (Ahead by GRID result over the earlier padding and by design for addition and concatenation prompts.) |
| M04 Use-time act | Offline clips | Offline clips |  | ● Standard (Unchanged.) |
| M05 Sensing | Grayscale mouth crops | Mouth RoI |  | ● Standard (Unchanged.) |
| M06 Decoding | 3D/2D CNN or ResNet-18 front end, Transformer back end | Published backbones |  | ● Standard (Unchanged.) |
| M07 Runtime aids | GRID decoding not stated | Closed vocabulary |  | ✕ Not reported (Beam and language model not stated.) |
| M08 Output | Words and word sequences | Words or sentences |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW-ID speaker labels from the earlier paper | Recording-protocol labels |  | ● Standard (Reused from [@kim2022udp].) |
| M12 Evaluation | Per-speaker adaptation/test halves, one run, settings chosen on test | Speaker-independent test named, of 331 | 143 of 331 | ● Standard (Fine-tuning margins set by test-speaker choices; no folds or spread.) |
| M13 Hardware & limits | 168.29K prompt values per LRW-ID speaker | Not reported |  | ● Standard (Parameter saving is the supported advantage.) |

</details>

## Verdict

At first posting the paper [[1]](#ref-1) set the best labelled-adaptation result on GRID's four unseen speakers, 3.80% WER with 5 minutes per speaker against 5.67% for the same group's earlier user-dependent padding [[2]](#ref-2), and 89.99% on LRW-ID against 88.48% for that padding with speaker-invariant training; today [later] He et al. [[3]](#ref-3) report 2.73% and 91.17% under the same protocol. Speaker adaptation (M03) is ahead: on GRID it beats the earlier padding by 1.87 points on the same speakers and minutes <!--calc-->, a gain carried by the adaptation, and none of the 331 other earlier lip-reading decoders learns an input prompt (Appendix); the closest priors use visual i-vectors [[4]](#ref-4), fMLLR [[5]](#ref-5) or adversarial retraining [[6]](#ref-6). The padding form is the group's own earlier method, and on LRW-ID most of the lead comes from a stronger unadapted model. The claim that prompts "even outperform the finetuning methods" on LRW-ID with under 5 minutes (Sec. 5.2) holds in direction at 1 and 3 minutes, but the 5-minute lead is 0.08 points for a combination picked on the test speakers, with no spread, and full fine-tuning wins on GRID (Table 8). Evaluation (M12) is standard and weaker than the group's own earlier protocol, which averaged 5 folds of adaptation samples [[2]](#ref-2).

## Against the field, component by component

### M03 Training and adaptation: speaker prompts on a frozen lip reader

**Usual approach:** Of 331 earlier lip-reading decoders besides the same group's padding, 246 name no speaker-adaptation design; 49 name normalisation and 22 MLLR or MAP [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5); one feeds visual i-vectors to the hidden layers [[4]](#ref-4); 10 remove speaker information adversarially [[6]](#ref-6); none learns an input prompt (Appendix). The earlier user-dependent padding [[2]](#ref-2) learns CNN padding; the paper adds input-frame and Transformer-input prompts, 168.29K values per LRW-ID speaker (Table 4).

**State of the art:** [Later] He et al. (2024) [[3]](#ref-3) reach 2.73% WER on GRID and 91.17% on LRW-ID at 5 minutes, from unadapted 9.73% and 88.48%, averaging five draws; full fine-tuning of their model gives 2.51% and 91.13%. The paper reaches 3.80% and 89.99% from 12.04% and 87.54%: about 1.07 points behind on GRID today, much of it the starting model <!--calc-->.

Against the earlier padding [[2]](#ref-2) the GRID gain is carried by the adaptation: 12.04% to 3.80% WER against 11.12% to 5.67%, a 68% against a 49% relative reduction <!--calc-->. He et al. confirm the order on one baseline (3.80% against 4.45%) [[3]](#ref-3). On LRW-ID the 1.51-point lead over padding with speaker-invariant training (88.48%) is matched by a 0.99-point higher unadapted start (87.54% against 86.55%) <!--calc-->. In the paper, padding alone gives 89.62% on LRW-ID against 89.99% for the best combination (Table 6), and addition alone beats padding on GRID (4.17% against 4.99%, Table 5). Verdict ahead by result on GRID and by design for the addition and concatenation forms; learned inputs to fixed networks predate it in ASR speaker codes and vision and language prompting (the paper's refs. 24, 32-35, 41-42).

### M12 Evaluation: prompt tuning against fine-tuning

**Usual approach:** Unseen-speaker testing is named in 143 of 331 earlier lip-reading decoders, spread or significance in 107, development speakers in 7, separate adaptation and test sets in 3 (Appendix) [[9]](#ref-9). The paper reports one mean per cell (Sec. 4.1).

**State of the art:** The strongest protocol is prior (2017): separate development and evaluation speakers and paired t-tests [[6]](#ref-6); [later] He et al. average five draws [[3]](#ref-3).

The conclusion that prompt tuning "even outperform[s]" fine-tuning on LRW-ID with under 5 minutes (Sec. 5.2) rests on 88.53% against 88.41% at 1 minute, 89.45% against 89.15% at 3 and 89.99% against 89.91% at 5 (Table 9). The 1- and 3-minute direction repeats earlier padding results [[2]](#ref-2) and [later] ones [[3]](#ref-3); at 5 minutes the margin is 0.08 points and A+P+C falls below fine-tuning (89.75%). The margins are set by choices made on the test speakers: the best of seven combinations (Sec. 5.2), prompt length and padding depth (Sec. 5.5), against fine-tuning at one learning rate (Sec. 4.3). No folds or spread are reported, although the earlier padding paper averaged 5 folds [[2]](#ref-2). On GRID full fine-tuning leads at 1, 3 and 5 minutes (5.07%, 4.04%, 3.60% against at best 5.25%, 4.31%, 3.80%, Table 8), as the authors acknowledge (Sec. 5.3). Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID sentences, LRW words | Read or broadcast speech | – | standard |
| M02 Training-only supervision | Text labels only | Text labels | – | standard |
| M03 Training and adaptation | Addition, padding and concatenation prompts on a frozen model | No adaptation design named, of 331 (246) | [[3]](#ref-3) (2024): GRID 2.73% WER, LRW-ID 91.17%, 5 min | ahead |
| M04 Use-time action | Offline clips | Offline clips | – | standard |
| M05 Sensors | Grayscale mouth crops | Mouth RoI | – | standard |
| M06 Processing and decoding | 3D/2D CNN or ResNet-18 front end, Transformer back end | Published backbones | – | standard |
| M07 Lexicon and LM | GRID decoding not stated | Closed vocabulary | – | not reported |
| M08 Output | Words and word sequences | Words or sentences | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRW-ID speaker labels from the earlier paper | Recording-protocol labels | – | standard |
| M12 Evaluation | Per-speaker adaptation/test halves, one run, settings chosen on test | Speaker-independent test named, of 331 (143) | [[6]](#ref-6) (2017): development speakers, paired t-tests | standard |
| M13 Device and cost | 168.29K prompt values per LRW-ID speaker | Not reported | – | standard |

## Where the claims outrun the evidence

- The contribution list (Sec. 1) presents prompt tuning as new to VSR, but the padding prompt is the group's earlier user-dependent padding [[2]](#ref-2), the one earlier lip reader with a learned input (Appendix); the paper cites it (Sec. 2.2) without running it as a baseline.
- In the 2024 revision (Table 10) attention adapters beat the best prompts at 1 minute (88.93% against 88.55%), so the small-data advantage does not extend to other parameter-efficient methods.
- The 56% relative gain at 1 minute (Sec. 5.1) is measured from a 12.04% baseline, weaker than the earlier padding paper's 11.12% [[2]](#ref-2) and [later] 9.59% and 9.73% [[10]](#ref-10), [[3]](#ref-3).

## What the field needs next

- M12: settings chosen on development speakers, repeated folds and paired per-speaker tests against fine-tuning.
- M03: prompts, LSHUC and adapters on one strong unadapted model at equal minutes, as He et al. began for GRID [[3]](#ref-3).

## Questions for the authors

- How many adaptation steps were run?
- Which clips form the 1, 3 and 5 minutes, and how do results vary across draws?
- Was the GRID output decoded with a beam or a language model?

## Appendix: literature search

Population (one for both topics): lip-reading, VSR or AVSR decoders with camera input whose classification text or title names the task, plus 22 decoders from an earlier recall check of source texts; versions merged by key and real title; non-decoders (perception, neuroimaging, enhancement, separation, synthesis, talking heads, deepfake detection, forced alignment, corpora without a decoder, surveys, voice activity detection, speaker or emotion recognition) removed by a checked list and a recognizer-term filter, prior and [concurrent] titles checked; target excluded. Dating against 2023-02: prior before 2022-08, [concurrent] 2022-08 to 2023-08, [later] after; months from arXiv ids, else year. Result: 331 prior, 42 [concurrent], 322 [later], 49 date unresolved. Counts are mention counts in the source texts, related-work mentions included (upper bounds). The same group's user-dependent padding [[2]](#ref-2) (arXiv 2022-08-09) falls in the boundary month and is counted [concurrent] in the tallies, but it precedes the target (arXiv 2023-02-16) by six months and a week and is treated as a same-group prior in the text: 1 of 332 earlier lip readers learns padding, none learns addition or concatenation prompts.

**M03, visual-speech-speaker-adaptation** (topic table, appended). Inclusion rule: the population classified by the speaker-adaptation design its text names: normalisation, MLLR or MAP, speaker adaptation named, fine-tuning on target-speaker data, speaker vectors or adaptors (i-vectors, speaker codes, LHUC, user-dependent padding), adversarial speaker removal, learned padding or input prompts, adapters or low-rank adaptation, adaptation from unlabelled target data. Counts: slot-filled M03 1526 unique studies; pattern match 76 unique studies. Prior (331): no design named 246, normalisation 49, speaker adaptation named 40, MLLR or MAP 22, adversarial 10, speaker vectors or adaptors 6 (1 visual-only lip reader [[4]](#ref-4), 1 speaker-verification probe, 4 acoustic, among them [[11]](#ref-11)), unlabelled target 2, fine-tuning 0, learned padding or prompt 0, adapters or low-rank adaptation 0. Check of every source text in the collection, all signals (8,995 entries; learned padding, prompt, prefix or soft-prompt tuning, reprogramming, speaker codes): 53 prior studies match, each read at the matching passage; 0 learn padding or an input prompt for a fixed network. [Concurrent] (42): learned padding or prompt 5 keyword matches, 2 by design (user-dependent padding [[2]](#ref-2), the same-group prior above; cluster prompt tuning for domain shift). [Later] (322): learned padding or prompt 24, adapters or low-rank adaptation 51. Usual design: none named (246 of 331); most named design normalisation, 49 of 331 (pattern match). Read priors: [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[11]](#ref-11), [[12]](#ref-12), and the target's ref. 78 [[5]](#ref-5); state of the art [[3]](#ref-3), earlier [later] [[10]](#ref-10). Known-item recall 1.0.

**M12, lipreading-speaker-dependence-protocol** (topic table, appended). Inclusion rule: the population classified by the protocol its text names: speaker-independent, speaker-dependent, separate adaptation and test sets for a target speaker, development or validation speakers, standard deviation, interval or significance test. Counts: slot-filled M12 6960 unique studies; pattern match 975 unique studies. Prior (331): speaker-independent 143, speaker-dependent 104, spread or significance 107, development speakers 7, adaptation and test sets 3. [Concurrent] (42): speaker-independent 14, spread or significance 6, adaptation and test sets 1 [[2]](#ref-2). [Later] (322): speaker-independent 81, spread or significance 115. Usual design: speaker-independent evaluation named, 143 of 331 (pattern match). Read priors: [[6]](#ref-6), [[9]](#ref-9), [[2]](#ref-2); state of the art [[6]](#ref-6); [later] five-draw averaging [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, M., Kim, H., Ro, Y. M. “Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2025, 47(2), 1042-1055. doi:[10.1109/TPAMI.2024.3484658](https://doi.org/10.1109/TPAMI.2024.3484658). arXiv:[2302.08102](https://arxiv.org/abs/2302.08102). Target. [wiki: arxiv-2302.08102](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08102/article.md)
2. <a id="ref-2"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision -- ECCV 2022, Lecture Notes in Computer Science*, 2022, 576-593. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Same group, arXiv 2022-08-09 (six months and a week before the target); per-speaker learned padding in a frozen lip reader; LRW-ID speaker labels; 5 folds of adaptation samples. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md)
3. <a id="ref-3"></a>He, Y., Yang, L., Wang, H., Zhu, Y., Wang, S. “Speaker-Adaptive Lipreading Via Spatio-Temporal Information Learning.” *Proc. IEEE ICASSP 2024*, 2024, 10411-10415. doi:[10.1109/ICASSP48485.2024.10447378](https://doi.org/10.1109/ICASSP48485.2024.10447378). Convolutional LoRA, temporal weighting and an adapter on a frozen lip reader; same GRID and LRW-ID speakers and minutes; five random draws of adaptation data. [later]
4. <a id="ref-4"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors as additional hidden-layer input in training and test; GRID speakers 1, 2, 20, 22 held out. [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
5. <a id="ref-5"></a>Almajai, I., Cox, S., Harvey, R., Lan, Y. “Improved Speaker Independent Lip Reading Using Speaker Adaptive Training and Deep Neural Networks.” *Proc. IEEE ICASSP 2016*, 2016, 2722-2726. doi:[10.1109/ICASSP.2016.7472172](https://doi.org/10.1109/ICASSP.2016.7472172). Speaker adaptive training with per-speaker fMLLR, applied to the held-out test speaker, before a DNN lip reader; cited by the target as ref. 78.
6. <a id="ref-6"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Domain-adversarial adaptation to unseen GRID speakers from untranscribed target data; development and evaluation speakers separate; paired t-tests. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Speaker-independent audio-visual HMMs adapted to one subject with MLLR and MAP; separate training, adaptation and test sets. [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
8. <a id="ref-8"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Speaker-dependent visual digit models built by per-speaker MLLR adaptation of the HMMs. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
9. <a id="ref-9"></a>Seko, T., Ukai, N., Tamura, S., Hayamizu, S. “Improvement of Lipreading Performance Using Discriminative Feature and Speaker Adaptation.” *Proc. Auditory-Visual Speech Processing (AVSP 2013)*, 2013. <https://www.isca-archive.org/avsp_2013/seko13_avsp.html> MAP adaptation of visual HMMs in a closed (adapt and test on the same data) and an open condition. [wiki: isca-seko13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seko13_avsp/article.md)
10. <a id="ref-10"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). LRW-ID and GRID unseen-speaker adaptation on the target's division. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
11. <a id="ref-11"></a>Liu, S., Geng, M., Hu, S., Xie, X., Cui, M., Yu, J., et al. “Recent Progress in the CUHK Dysarthric Speech Recognition System.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2267-2281. doi:[10.1109/TASLP.2021.3091805](https://doi.org/10.1109/TASLP.2021.3091805). arXiv:[2201.05845](https://arxiv.org/abs/2201.05845). LHUC-based speaker adaptive training of the acoustic DNN in a dysarthric ASR and AVSR system. [wiki: arxiv-2201.05845](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.05845/article.md)
12. <a id="ref-12"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). Unsupervised MLLR session adaptation of an EMG recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)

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
- [`components/M03/visual-speech-speaker-adaptation.csv`](../../components/M03/visual-speech-speaker-adaptation.csv): M03 topic "visual-speech-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
