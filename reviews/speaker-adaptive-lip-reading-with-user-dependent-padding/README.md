# Speaker-adaptive Lip Reading with User-dependent Padding

Kim, M., Kim, H., Ro, Y. M. · ECCV 2022 · 2022 · [doi:10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33) · [arXiv:2208.04498](https://arxiv.org/abs/2208.04498)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID sentences, LRW words | Read or broadcast speech |  | ● Standard (Pretrained published models.) |
| M02 Teacher signal | Text labels only | Text labels |  | ● Standard (No training-speaker labels.) |
| M03 Train / calibrate | Per-speaker padding, frozen front end | Normalisation named, of 322 | 49 of 322 | ▲ Ahead (0 of 322 lip-reading priors; ties speaker code at 1 min.) |
| M04 Use-time act | Offline clips | Offline clips |  | ● Standard (Unchanged.) |
| M05 Sensing | Grayscale mouth crops | Mouth RoI |  | ● Standard (Unchanged.) |
| M06 Decoding | LipNet-style CTC; ResNet-18 + MS-TCN | Published backbones |  | ● Standard (Unchanged.) |
| M07 Runtime aids | Beam width 100 on GRID | Closed vocabulary |  | ✕ Not reported (LM use not stated.) |
| M08 Output | Words and word sequences | Words or sentences |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW labels by face clustering | Recording-protocol labels |  | ✕ Not reported (No purity estimate (Sec. 3.2).) |
| M12 Evaluation | Per-speaker adaptation/test halves | Speaker-independent test named, of 322 | 139 of 322 | ● Standard (Pooled mean; no spread or tests.) |
| M13 Hardware & limits | 0.15M parameters per LRW-ID speaker | Not reported |  | ● Standard (No device test.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes speaker adaptation (M03), tuning only the padding of a frozen front end per speaker, and evaluation (M11, M12), relabelling LRW as LRW-ID. M03 is ahead for lip reading: none of the 322 prior lip-reading decoders learns padding or input prompts (Appendix), the closest priors use i-vectors [[2]](#ref-2) or adversarial retraining [[3]](#ref-3), and the gain repeats on two corpora; ASR speaker codes (the paper's ref. 1) learned an input to a fixed network before it. Its margin is narrow: it ties the transplanted speaker code at one minute on GRID (Table 5), fine-tuning overtakes it with more data (Fig. 3), and [concurrent] prompt tuning [[4]](#ref-4) and [later] LSHUC [[5]](#ref-5) beat it, on LRW-ID mostly through stronger unadapted models; on GRID prompt tuning wins from a weaker start (12.04% to 3.8% WER; padding 11.12% to 5.67%). M12 is standard, below the best prior protocol with development speakers and paired tests [[3]](#ref-3). The unsupervised state-of-the-art claim (Table 7) is not like-for-like: the padding adapts on the scored test videos (Sec. 4.1), most rivals do not adapt. M11 label accuracy after manual merging of duplicate clusters is not reported (Sec. 3.2).

## Against the field, component by component

### M03 Training and adaptation: speaker-specific padding in a frozen front end

**Usual approach:** Of 322 prior lip-reading decoders, 273 name no speaker-adaptation design; feature or speaker normalisation is named in 49, MLLR or MAP of visual HMMs in 22 (pattern match, Appendix) [[6]](#ref-6), [[7]](#ref-7); 1 adapts a visual-only lip reader with i-vectors needing training-speaker labels [[2]](#ref-2); adversarial speaker removal (9) retrains the network [[3]](#ref-3). The paper tunes 0.15M padding values per LRW-ID speaker.

**State of the art:** [Later] LSHUC (2023) [[5]](#ref-5) on the same split reaches 90.45% at 5 minutes from 87.91% unadapted, against 87.91% from 85.85% here; 2.06 of the 2.54-point gap predate adaptation (inference).

The design transplants ASR speaker codes and LHUC (the paper's refs. 1 and 52), which 4 adaptor hits apply with acoustic input (Appendix) [[8]](#ref-8). Against the authors' speaker code the gains are mixed: GRID 6.80% against 6.77% WER at one minute, 5.67% against 6.21% at five; on LRW-ID speaker code drops below the unadapted 85.85% at one minute (85.50%, as the authors note, Sec. 4.3) while padding reaches 87.06% (Table 5). Fine-tuning (LRW-ID only, Fig. 3) has no learning rate or stopping rule; the authors concede it wins above 50% (Sec. 4.3). Verdict ahead for lip reading (Appendix).

### M11 Reference construction: speaker identities for LRW

**Usual approach:** Corpora take speaker identity from the recording protocol, as on GRID [[2]](#ref-2); of 322 priors, 2 match face or speaker clustering, neither labelling speakers that way (Appendix). The paper clusters LRW face embeddings into 17,580 speakers (Sec. 3.2).

**State of the art:** [Concurrent] prompt tuning [[4]](#ref-4) and [later] LSHUC (2023) reuse the division, LSHUC without a purity figure (Sec. 4.1) [[5]](#ref-5).

The authors report "multiple clusters of the same speaker" after automatic merging and inspect boundary candidates manually (Sec. 3.2), but give no purity estimate for the final labels; a test-speaker cluster left in training makes that speaker seen; the 20 test speakers, chosen for more than 900 videos, are most exposed (inference). Verdict not reported.

### M12 Evaluation: unseen-speaker adaptation protocol

**Usual approach:** Unseen-speaker testing is named in 139 of 322 priors (pattern match, Appendix); 3 name separate adaptation and test sets, Seko et al. reporting a closed condition (adapt and test on the same data) beside an open one [[7]](#ref-7); 7 name development speakers; the paper has none and reports means only.

**State of the art:** The strongest protocol is prior (2017): separate development and evaluation speakers, paired t-tests [[3]](#ref-3).

The LRW-ID "Mean" is pooled over test videos: weighting Table 4 by the Table 1 test counts reproduces 85.85 and 87.91, while the unweighted 20-speaker mean moves from 82.82 to 85.65 (inference). Five-minute gains range from 0.28 points (S4) to 8.32 (S11) (inference); S19 falls from 90.17% to 89.74% between 3 and 5 minutes (Table 4). With no deviation or test, "robustly enhances" (Sec. 4.3) holds for the pooled mean only. Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID sentences, LRW words | Read or broadcast speech | – | standard |
| M02 Training-only supervision | Text labels only | Text labels | – | standard |
| M03 Training and adaptation | Per-speaker padding, frozen front end | Normalisation named, of 322 (pattern match 49) | [[5]](#ref-5) (2023): LRW-ID 90.45%, 5 min | ahead |
| M04 Use-time action | Offline clips | Offline clips | – | standard |
| M05 Sensors | Grayscale mouth crops | Mouth RoI | – | standard |
| M06 Processing and decoding | LipNet-style CTC; ResNet-18 + MS-TCN | Published backbones | – | standard |
| M07 Lexicon and LM | Beam width 100 on GRID | Closed vocabulary | – | not reported |
| M08 Output | Words and word sequences | Words or sentences | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRW labels by face clustering | Recording-protocol labels | – | not reported |
| M12 Evaluation | Per-speaker adaptation/test halves | Speaker-independent test named, of 322 (pattern match 139) | [[3]](#ref-3) (2017): development speakers, paired t-tests | standard |
| M13 Device and cost | 0.15M parameters per LRW-ID speaker | Not reported | – | standard |

## Where the claims outrun the evidence

- The unsupervised result (Table 7) is Seko's closed condition [[7]](#ref-7): "all data from the test speakers are utilized for the test" (Sec. 4.1), as the authors state. Its rows are unadapted models and visual i-vectors (7.3% from an 8.6% baseline) [[2]](#ref-2); 7.2% against 7.3% is a 35% against a 15% relative reduction from different baselines (inference); [later] LSHUC reaches 6.99% in the same setting [[5]](#ref-5).
- "effective and practical even if enough adaptation data is available" (Sec. 4.3) rests on parameter count (43.58M against 811.6M), not accuracy (Fig. 3).
- Unsupervised GRID speaker adaptation from 15 to 20 seconds of untranscribed data [[3]](#ref-3) is not cited.

## What the field needs next

- M12: per-speaker spread, equal speaker weighting and paired tests, with settings chosen on development speakers.
- M11: a purity audit of LRW-ID labels, with no test-speaker cluster left in training.
- M03: padding, prompts, LSHUC and fine-tuning at equal minutes on one model; unsupervised adaptation on target data held out from scoring.

## Questions for the authors

- Were adaptation and test halves split at random or by broadcast?
- How many adaptation steps were run, and on which data was stopping chosen?
- What is the spread across folds?
- Did GRID decoding use a language model?

## Appendix: literature search

Population (one for both topics): lip-reading, VSR or AVSR decoders with camera input whose ledger text or title names the task, plus 22 decoders from an earlier full-text recall check; versions merged by key and real title; non-decoders (perception, neuroimaging, enhancement, separation, synthesis, corpora without a decoder, surveys, voice activity detection, speaker or emotion recognition) removed by a checked list and a recognizer-term filter, prior and [concurrent] titles checked; both target versions excluded. Dating against 2022-08: prior before 2022-02, [concurrent] 2022-02 to 2023-02, [later] after; months from arXiv ids, else year. Result: 322 prior, 31 [concurrent], 356 [later], 49 date unresolved. Counts are full-text mention counts, related-work mentions included (upper bounds).

**M03, visual-speech-speaker-adaptation** (published table, appended). Inclusion rule: the population classified by the speaker-adaptation design its text names: feature or speaker mean normalisation, MLLR or MAP, speaker adaptation named, fine-tuning on target-speaker data, speaker vectors or adaptors (i-vectors, speaker codes, LHUC, user-dependent padding), adversarial speaker removal, learned padding or input prompts, adaptation from unlabelled target data. Ledger: slot-filled M03 1526 unique studies; pattern match 76 unique studies. Prior (322): no adaptation design named 273, normalisation 49, speaker adaptation named 40, MLLR or MAP 22, adversarial 9, adaptors 5, unlabelled target 2, fine-tuning 0, learned padding or prompt 0. The 5 adaptor hits, read: 1 visual-only lip reader [[2]](#ref-2); 4 adapt recognizers with acoustic input, among them [[8]](#ref-8). Whole-wiki full-text check, all signals (8,995 folders; learned padding, prompts, prompt or prefix tuning, reprogramming, speaker codes): 52 prior studies match, snippets read; 0 learn padding or an input prompt for a fixed network (46 stimulus prompts or other senses of reprogramming, 6 speaker-code mentions). The boundary is lip reading: learned inputs to fixed networks predate the target in ASR speaker codes, vision and language. Priors named through the target's citations, absent from the population: Almajai et al. 2016 (SAT with MLLT for lip reading, ref. 6), Abdel-Hamid and Jiang 2013 (ref. 1), Swietojanski and Renals 2014 (ref. 52), Meng et al. 2018 (ref. 40). Same-group prior designs for speaker adaptation: 0. [Concurrent] (31): learned padding or prompt 1 [[4]](#ref-4). [Later] (356): learned padding or prompt 27, adaptors 43. Usual design: none named (273 of 322); most named design normalisation, 49 of 322 (pattern match). Read priors: [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[6]](#ref-6), [[9]](#ref-9); state of the art [[5]](#ref-5). Known-item recall 1.0.

**M12, lipreading-speaker-dependence-protocol** (published table, appended). Inclusion rule: the population classified by the protocol its text names: speaker-independent, speaker-dependent, separate adaptation and test sets for a target speaker, speaker labels by face or speaker clustering, development or validation speakers, standard deviation, interval or significance test; adaptation-set and clustering hits read in full. Ledger: slot-filled M12 6960 unique studies; pattern match 975 unique studies. Prior (322): speaker-independent 139, speaker-dependent 103, spread or significance 106, development speakers 7, adaptation and test sets 3, clustering labels 2 hits, 0 on reading. [Concurrent] (31): speaker-independent 11. [Later] (356): speaker-independent 93, clustering labels or LRW-ID 8. Usual design: speaker-independent evaluation named, 139 of 322 (pattern match). Read priors: [[7]](#ref-7), [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5) (later); state of the art [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision -- ECCV 2022, Lecture Notes in Computer Science*, 2022, 576-593. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Target. [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md)
2. <a id="ref-2"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors as additional hidden-layer input in training and test; GRID speakers 1, 2, 20, 22 held out. [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
3. <a id="ref-3"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Domain-adversarial adaptation to unseen GRID speakers from untranscribed target data; development and evaluation speakers separate; paired t-tests. [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
4. <a id="ref-4"></a>Kim, M., Kim, H., Ro, Y. M. “Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2025, 47(2), 1042-1055. doi:[10.1109/TPAMI.2024.3484658](https://doi.org/10.1109/TPAMI.2024.3484658). arXiv:[2302.08102](https://arxiv.org/abs/2302.08102). Same group; addition, padding and concatenation prompts tuned on target-speaker adaptation data. [concurrent] [wiki: arxiv-2302.08102](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08102/article.md)
5. <a id="ref-5"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). LRW-ID and GRID unseen-speaker adaptation on the target's division. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Speaker-independent audio-visual HMMs adapted to one subject with MLLR and MAP; separate training, adaptation and test sets. [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
7. <a id="ref-7"></a>Seko, T., Ukai, N., Tamura, S., Hayamizu, S. “Improvement of Lipreading Performance Using Discriminative Feature and Speaker Adaptation.” *Proc. Auditory-Visual Speech Processing (AVSP 2013)*, 2013. <https://www.isca-archive.org/avsp_2013/seko13_avsp.html> MAP adaptation of visual HMMs in a closed (adapt and test on the same data) and an open condition. [wiki: isca-seko13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seko13_avsp/article.md)
8. <a id="ref-8"></a>Liu, S., Geng, M., Hu, S., Xie, X., Cui, M., Yu, J., et al. “Recent Progress in the CUHK Dysarthric Speech Recognition System.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2267-2281. doi:[10.1109/TASLP.2021.3091805](https://doi.org/10.1109/TASLP.2021.3091805). arXiv:[2201.05845](https://arxiv.org/abs/2201.05845). LHUC-based speaker adaptive training of the acoustic DNN in a dysarthric ASR and AVSR system. [wiki: arxiv-2201.05845](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.05845/article.md)
9. <a id="ref-9"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Speaker-dependent visual digit models built by per-speaker MLLR adaptation of the HMMs. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)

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

- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory (M02) and multi-head, multi-depth addressing (M06) are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end (M06) are standard; 9.14x mel speedup is real, but evaluation (M12) drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). AV-HuBERT's masked audio-visual cluster pre-training (M03) was a large step past distillation, but its LRS3 gains lack repeated runs and later work beats it at matched budgets.
- [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/) (2022). Unimodal self-supervised front ends (M03) were new to AVSR but stay standard: one test set, no spread. The AVSR gain is the audio pipeline's; the visual side lacks an ImageNet control.
- [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/) (2022). VAE-GAN lip-to-speech with a reference-audio voice: a standard design whose gains are in distribution and sync metrics; no WER is reported, behind its own lineage on evaluation.
- [Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition](../lipreading-architecture-based-on-multiple-convolutional-neural-networks/) (2022). Stacked 3D CNN, 3D DenseNet and fused head on GRID: standard, as D3D (2018) and branch fusion (2019) came first; no spread, dropout and capacity confounds leave the gain unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
