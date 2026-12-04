# Speaker-adaptive Lip Reading with User-dependent Padding

Kim, M., Kim, H., Ro, Y. M. · ECCV 2022 · 2022 · [doi:10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33) · [arXiv:2208.04498](https://arxiv.org/abs/2208.04498)

## Verdict

The paper [[1]](#ref-1) changes speaker adaptation (M03), tuning only the padding of a frozen visual front end per speaker, and evaluation (M11, M12), relabelling LRW as LRW-ID. M03 is ahead as a design: none of the 322 prior lip-reading decoders learns padding or input prompts (Appendix), the closest priors use i-vectors [[2]](#ref-2) or adversarial retraining [[3]](#ref-3), and the gain repeats on two corpora. Its margin is narrow: it ties the transplanted speaker code at one minute on GRID (Table 5), fine-tuning overtakes it with more data (Fig. 3), and [concurrent] prompt tuning [[4]](#ref-4) and [later] LSHUC [[5]](#ref-5) beat it mostly through stronger unadapted models. M12 is standard, below the best prior protocol with development speakers and paired tests [[3]](#ref-3). The unsupervised state-of-the-art claim (Table 7) fails: the padding is self-trained on the test videos it is scored on. LRW-ID label accuracy (M11) is not reported, though duplicate clusters are conceded (Sec. 3.2).

## Against the field, component by component

### M03 Training and adaptation: speaker-specific padding in a frozen front end

**Usual approach:** Among 322 prior lip-reading decoders, adaptation is mostly MLLR or MAP of visual HMMs (22, pattern match, Appendix) [[6]](#ref-6), [[7]](#ref-7); speaker vectors adapt a visual-only lip reader in 1 study, visual i-vectors needing training-speaker labels [[2]](#ref-2); adversarial speaker removal (9) retrains the whole network [[3]](#ref-3). The paper tunes 0.15M padding values per speaker in a frozen network.

**State of the art:** [Later] LSHUC (2023) [[5]](#ref-5) on the same split reaches 90.45% at 5 minutes from 87.91% unadapted, against 87.91% from 85.85% here (GRID: 3.59% against 5.67% WER); 2.06 of the 2.54-point gap predate adaptation, and errors fall 21.0% against 14.6% (inference).

The design transplants the ASR speaker-code and LHUC family (the paper's refs. 1 and 52), which the 4 other adaptor hits apply to recognizers with acoustic input (Appendix) [[8]](#ref-8). Against the authors' speaker code the gains are mixed: GRID 6.80% against 6.77% WER at one minute, 5.67% against 6.21% at five; on LRW-ID speaker code drops below the unadapted 85.85% at one minute (85.50%) while padding reaches 87.06% (Table 5). Fine-tuning appears only for LRW-ID (Fig. 3), with no learning rate or stopping rule; its "10%" spans 47 to 724 videos as adaptation sets range from 468 to 7,239 (Table 1) (inference); the authors concede it wins above 50% (Sec. 4.3). Verdict ahead: 0 of 322 (Appendix), priors read, two corpora.

### M11 Reference construction: speaker identities for LRW

**Usual approach:** Corpora take speaker identity from the recording protocol, as on GRID [[2]](#ref-2); of 322 priors, 2 texts match face or speaker clustering and neither labels speakers that way (Appendix). The paper clusters LRW face embeddings into 17,580 speakers (Sec. 3.2).

**State of the art:** [Concurrent] prompt tuning [[4]](#ref-4) and [later] LSHUC (2023) reuse the division, LSHUC without a purity figure (Sec. 4.1) [[5]](#ref-5).

The authors concede "multiple clusters of the same speaker" after merging (Sec. 3.2) but give no purity estimate; a leftover test-speaker cluster in training makes that speaker seen, and the 20 test speakers, chosen for more than 900 videos, are the most exposed (inference). Verdict not reported.

### M12 Evaluation: unseen-speaker adaptation protocol

**Usual approach:** Unseen-speaker testing is named in 139 of 322 priors (pattern match, Appendix); 3 name separate adaptation and test sets, Seko et al. reporting a closed condition (adapt on and recognize the same test data) beside an open one [[7]](#ref-7); 7 name development speakers. The paper has no development speakers; means only.

**State of the art:** The strongest protocol is prior (2017): separate development and evaluation speakers, paired t-tests [[3]](#ref-3).

The LRW-ID "Mean" is pooled over test videos: weighting Table 4 by the Table 1 test counts reproduces 85.85 and 87.91, while the unweighted 20-speaker mean moves from 82.82 to 85.65 (inference). Five-minute gains range from 0.28 points (S4) to 8.32 (S11) (inference); S19 falls from 90.17% to 89.74% between 3 and 5 minutes (Table 4). No deviation or test is given, so "robustly enhances" (Sec. 4.3) holds for the pooled mean only. Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID sentences, LRW words | Read or broadcast speech | – | standard |
| M02 Training-only supervision | Text labels only | Text labels | – | standard |
| M03 Training and adaptation | Per-speaker padding, frozen front end | MLLR or MAP named, of 322 (pattern match 22) | [[5]](#ref-5) (2023): LRW-ID 90.45%, 5 min | ahead |
| M04 Use-time action | Offline clips | Offline clips | – | standard |
| M05 Sensors | Grayscale mouth crops | Mouth RoI | – | standard |
| M06 Processing and decoding | LipNet-style CTC; ResNet-18 + MS-TCN | Published backbones | – | standard |
| M07 Lexicon and LM | Beam width 100 on GRID | Closed vocabulary | – | not reported |
| M08 Output | Words and word sequences | Words or sentences | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRW labels by face clustering | Recording-protocol labels | – | not reported |
| M12 Evaluation | Per-speaker adaptation/test halves | Speaker-independent test named, of 322 (pattern match 139) | [[3]](#ref-3) (2017): development speakers, paired t-tests | standard |
| M13 Device and cost | 0.15M parameters per speaker | Not reported | – | standard |

## Where the claims outrun the evidence

- The unsupervised result (Table 7) is Seko's closed condition [[7]](#ref-7): "all data from the test speakers are utilized for the test" (Sec. 4.1). Its rows are unadapted models (the paper's baselines, CroMM-VSR, two GRID models named by citation) and visual i-vectors (7.3% from an 8.6% baseline) [[2]](#ref-2); 7.2% against 7.3% pits a 35% relative reduction against 15% from different baselines (inference).
- "Effective and practical even if enough adaptation data is available" (Sec. 4.3) rests on parameter count (43.58M against 811.6M), not accuracy (Fig. 3).
- Unsupervised GRID speaker adaptation from 15 to 20 seconds of untranscribed data [[3]](#ref-3) is not cited.

## What the field needs next

- M12: per-speaker spread, equal speaker weighting and paired tests, with settings chosen on development speakers.
- M11: a purity audit of LRW-ID labels and a check that no test-speaker cluster remains in training.
- M03: padding, prompts, LSHUC and fine-tuning at equal minutes on one pretrained model, and unsupervised adaptation on target data held out from the scored videos.

## Questions for the authors

- Were adaptation and test halves split at random or by broadcast?
- How many adaptation steps were run, and on which data was stopping chosen?
- Is the LRW-ID mean pooled over videos? What is the spread across folds?
- Did GRID decoding use a language model?

## Appendix: literature search

Population (one for both topics): lip-reading, VSR or AVSR decoders with camera input whose ledger text or title names the task, plus 22 decoders from an earlier full-text recall check; versions merged by key and real title; non-decoders (perception, neuroimaging, enhancement, separation, synthesis, corpora without a decoder, surveys, voice activity detection, speaker or emotion recognition) removed by a checked list and a recognizer-term filter, titles of prior and [concurrent] studies hand-checked; both target versions excluded. Dating against 2022-08: prior before 2022-02, [concurrent] 2022-02 to 2023-02, [later] after; months from arXiv ids, else year. Result: 322 prior, 31 [concurrent], 356 [later], 49 date unresolved. Counts are full-text mention counts, related-work mentions included (upper bounds).

**M03, visual-speech-speaker-adaptation** (published table, appended). Inclusion rule: the population classified by the speaker-adaptation design its text names: MLLR or MAP, speaker adaptation named, fine-tuning on target-speaker data, speaker vectors or adaptors (i-vectors, speaker codes, LHUC, user-dependent padding), adversarial speaker removal, learned padding or input prompts, adaptation from unlabelled target data. Ledger: slot-filled M03 1526 unique studies; pattern match 76 unique studies. Prior (322): speaker adaptation named 40, MLLR or MAP 22, adversarial 9, adaptors 5, unlabelled target 2, fine-tuning 0, learned padding or prompt 0. Hand check of the 5 adaptor hits: 1 visual-only lip reader [[2]](#ref-2); 4 adapt recognizers with acoustic input, among them [[8]](#ref-8). [Concurrent] (31): learned padding or prompt 1 [[4]](#ref-4). [Later] (356): learned padding or prompt 27, adaptors 43. Usual design: MLLR or MAP named, 22 of 322 (pattern match). Read priors: [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[6]](#ref-6), [[9]](#ref-9); state of the art [[5]](#ref-5). Known-item recall 1.0.

**M12, lipreading-speaker-dependence-protocol** (published table, appended). Inclusion rule: the population classified by the protocol its text names: speaker-independent, speaker-dependent, separate adaptation and test sets for a target speaker, speaker labels by face or speaker clustering, development or validation speakers, standard deviation, interval or significance test; adaptation-set and clustering hits read by hand. Ledger: slot-filled M12 6960 unique studies; pattern match 975 unique studies. Prior (322): speaker-independent 139, speaker-dependent 103, spread or significance 106, development speakers 7, adaptation and test sets 3, clustering labels 2 hits and 0 after reading. [Concurrent] (31): speaker-independent 11. [Later] (356): speaker-independent 93, clustering labels or LRW-ID 8. Usual design: speaker-independent evaluation named, 139 of 322 (pattern match). Read priors: [[7]](#ref-7), [[3]](#ref-3), [[2]](#ref-2); state of the art [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [speaker-adaptive-lip-reading-with-user-dependent-padding.bib](speaker-adaptive-lip-reading-with-user-dependent-padding.bib).

1. <a id="ref-1"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision -- ECCV 2022, Lecture Notes in Computer Science*, 2022, 576-593. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Target. [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md)
2. <a id="ref-2"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors as additional hidden-layer input in training and test; GRID speakers 1, 2, 20, 22 held out. [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
3. <a id="ref-3"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Domain-adversarial adaptation to unseen GRID speakers from untranscribed target data; development and evaluation speakers separate; paired t-tests. [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
4. <a id="ref-4"></a>Kim, M., Kim, H., Ro, Y. M. “Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2302.08102](https://arxiv.org/abs/2302.08102). Same group; addition, padding and concatenation prompts tuned on target-speaker adaptation data. [concurrent] [wiki: arxiv-2302.08102](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08102/article.md)
5. <a id="ref-5"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). LRW-ID and GRID unseen-speaker adaptation on the target's division. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Speaker-independent visual-only HMMs adapted to one subject with MLLR and MAP; separate adaptation and test sets. [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
7. <a id="ref-7"></a>Seko, T., Ukai, N., Tamura, S., Hayamizu, S. “Improvement of Lipreading Performance Using Discriminative Feature and Speaker Adaptation.” *Proc. Auditory-Visual Speech Processing (AVSP 2013)*, 2013. <https://www.isca-archive.org/avsp_2013/seko13_avsp.html> MAP adaptation of visual HMMs in a closed (adapt and test on the same data) and an open condition. [wiki: isca-seko13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seko13_avsp/article.md)
8. <a id="ref-8"></a>Liu, S., Geng, M., Hu, S., Xie, X., Cui, M., Yu, J., et al. “Recent Progress in the CUHK Dysarthric Speech Recognition System.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2267-2281. doi:[10.1109/TASLP.2021.3091805](https://doi.org/10.1109/TASLP.2021.3091805). arXiv:[2201.05845](https://arxiv.org/abs/2201.05845). LHUC-based speaker adaptive training of the acoustic DNN in a dysarthric ASR and AVSR system. [wiki: arxiv-2201.05845](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.05845/article.md)
9. <a id="ref-9"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Per-speaker MLLR on visual-only digit HMMs; test speakers seen in training. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
