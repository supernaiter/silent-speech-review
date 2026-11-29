# The challenge of multispeaker lip-reading

Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B.-J. · AVSP 2008 · 2008 · [ISCA Archive](https://www.isca-archive.org/avsp_2008/cox08_avsp.html)

## Verdict

The paper [[1]](#ref-1) changes evaluation (M12), running speaker-dependent, multi-speaker and speaker-held-out tests on one five-speaker corpus, and adaptation (M03), MLLR of visual HMMs to unseen speakers; both are standard. Within-speaker and held-out-speaker visual-only tests [[2]](#ref-2) and MLLR of speaker-independent visual HMMs to an unseen subject [[3]](#ref-3) came first, and 31 of 79 prior lip-reading decoders name speaker-independent tests (mention count, Appendix). What lasts is the AVLetters2 five-fold speaker-held-out protocol, still used as a benchmark [[4]](#ref-4), [[5]](#ref-5). The main problem is internal: Sec. 3 gives speaker-independent AAM accuracy 0.21, Table 2's held-out column averages 0.083 (inference) with no modality named, and later work quotes the lower figure [[4]](#ref-4), [[5]](#ref-5). "Red herring" (Sec. 6) rests on five speakers from one sitting, no repeated runs and configurations picked from up to 1,440 combinations without a validation set.

## Against the field, component by component

### M12 Evaluation: three speaker partitions on one corpus

**Usual approach:** Of 79 prior lip-reading decoders (mention counts, pattern match, Appendix), 31 name speaker-independent tests, 18 speaker-dependent and 15 multi-speaker; the authors call multi-speaker testing "widely adopted" (Sec. 3).

**State of the art:** On AVLetters2 under this protocol, Petridis et al. (2019) report 36.8% (SD 2.9, ten runs) visual-only, end-to-end raw-image model [[4]](#ref-4) [later]; Makar and Vashkevich (2026) report 14.3%, 3.9 to 31.9% across held-out speakers [[5]](#ref-5) [later]. The 2019 gain is about 16 points over the paper's 0.21 and about 28 over the 8.3% that paper lists for it (inference).

Meier et al. "trained on 6 speakers and tested on 1 new speaker" over all seven permutations, beside speaker-dependent results [[2]](#ref-2); of 9 prior studies naming both partitions, these two measure held-out speakers against within-speaker or adapted models [[2]](#ref-2), [[3]](#ref-3) (Appendix). The addition is the matched audio contrast, MFCC 0.87 on the same folds (Sec. 3). Repetition is five speakers from one sitting (Sec. 2) without repeated runs. Verdict: standard.

### M03 Adaptation: MLLR to a held-out speaker

**Usual approach:** Of the 79 prior decoders (mention counts, pattern match, Appendix), 19 name feature or speaker mean normalisation and 7 MLLR or MAP. The paper uses both, MLLR with up to 160 of 182 utterances (Table 2).

**State of the art:** Luo et al. (2023) reach 90.45% on LRW-ID (500 words, 20 unseen speakers, disjoint adaptation and test sets) with 5 minutes of adaptation data, from 87.91% [[6]](#ref-6) [later]; the paper's MLLR column (0.324 to 0.894, 26 letters, split unstated) is not comparable (inference).

Potamianos and Neti cut an unseen subject's visual-only digit WER from 48.016% to 16.667% with MLLR and 8.531% with Mat+MAP+MLLR, on separate adaptation and test sets [[3]](#ref-3); Lucey et al. used per-speaker MLLR on CUAVE (MRDCT 42.74% to 21.03% WER), test speakers seen in training [[7]](#ref-7). The authors' own reading that MLLR "is often not sufficient" (Sec. 4) fits these. The defect is protocol: each speaker's best adaptation count (160, 145, 160, 115, 160) is picked after the fact (Sec. 4) and no adaptation/test split is given. Verdict: standard.

### M05 Camera and region: 1920×1080 capture, mouth-only AAM

**Usual approach:** 68 of 79 prior decoders name a mouth or lip RoI; one fed whole-face AAM features to the recognizer, "with limited success" [[8]](#ref-8); 0 name high-definition capture and 11 standard-definition frame sizes (mention counts, Appendix).

**State of the art:** Zhang et al. (2022) find face input better than lip input on LRS3, 34.6% against 40.3% visual-only WER with lip-derived pretraining targets and 433 h labelled [[9]](#ref-9) [later].

Mouth-only AAMs are reported to beat full-face AAMs, with no full-face number (Sec. 3). Resolution is not varied, and the AAM is first fitted at about 6000 pixels (Sec. 2), so the value of 1920×1080 is untested. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read isolated letters, five speakers | Read speech | – | standard |
| M02 Training-only supervision | Hand-labelled AAM landmarks | Hand-labelled shape models | – | standard |
| M03 Training and adaptation | Mean normalisation and MLLR to a held-out speaker | Mean normalisation, of 79 (pattern match 19) | [[6]](#ref-6) (2023): LRW-ID 90.45%, 5 min adaptation | standard |
| M04 Use-time action | Segmented isolated letters, offline | Isolated words | – | standard |
| M05 Sensors | 1920×1080 video; mouth-only AAM | Mouth or lip RoI, of 79 (pattern match 68) | [[9]](#ref-9) (2022): LRS3 face 34.6% vs lip 40.3% WER | standard |
| M06 Processing and decoding | AAM and sieve features, word HMMs | HMM with hand-crafted features | – | standard |
| M07 Lexicon and LM | Closed 26-letter vocabulary, no LM | Word HMMs, no LM | – | standard |
| M08 Output | Isolated letter | Word classes | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Prompt labels | Corpus references | – | standard |
| M12 Evaluation | Three speaker partitions on one corpus | Speaker-independent test named, of 79 (pattern match 31) | [[4]](#ref-4) (2019): AVLetters2, speaker held out, 36.8% | standard |
| M13 Device and cost | Laboratory, near-ideal (Sec. 6) | Laboratory study | – | not applicable |

## Where the claims outrun the evidence

- **Two speaker-independent figures.** Sec. 3 gives AAM (0.21, 0.05) and Sieve (0.06, 0.01); the Table 2 held-out column (0.044 to 0.132) matches neither and names no feature, so later lists of 8.3% [[4]](#ref-4) and 8.0% [[5]](#ref-5) rest on it (inference).
- **Selection on reported folds.** "Here we test them all and select the best" (Sec. 2) over 160 AAM and 1,440 Sieve combinations (Table 1), with no validation set, biases the "very close" to audio results upward (Abstract).
- **No chance level.** With 26 classes chance is about 0.038; held-out speakers 2 and 4 score 0.0495 and 0.044 (Table 2) (inference).
- **Speaker identity dominating visual features** (Fig. 4) was shown for DCT features by Lucey et al. [[7]](#ref-7).
- The authors concede near-ideal conditions and an unclosed gap (Sec. 6).

## What the field needs next

- M12: per-fold AVLetters2 results with chance, repeated runs and settings fixed on held-out speakers, as in [[4]](#ref-4), and a second session.
- M03: adaptation curves on disjoint adaptation and test utterances, as LRW-ID does [[6]](#ref-6).
- M05: full-face against mouth input, and native against downsampled video.

## Questions for the authors

- Which features, modality and HMM settings produced Table 2, and how does it relate to the 0.21 of Sec. 3?
- Which utterances adapted the HMMs and which were scored, and was the adaptation count chosen on the scored ones?
- What did the full-face AAMs score?
- Which data fitted the AAM feature normalisation?

## Appendix: literature search

Population (one for all topics): lip-reading, VSR or AVSR decoders whose ledger names optical-camera input and whose ledger text or title names the task (index titles filled from wiki manifests), plus 22 decoders found by a full-text recall check of folders dated 2009 or earlier; versions merged by ledger key and by non-empty real title; non-decoders removed by a checked list (perception, neuroimaging, education, speaker identification or verification, synthesis, tracking, voice activity detection, corpora, enhancement, separation, toolboxes, surveys) and by a recognizer-term filter, hand-checked for prior and [concurrent] studies; target excluded. Dating against 2008-09: prior before 2008-03, [concurrent] 2008-03 to 2009-03, [later] after; months from arXiv ids and ISCA venues (September), six 2008–2009 journal and book items checked by hand. Result: 79 prior, 10 [concurrent], 808 [later]. Counts are full-text pattern matches (mention counts, upper bounds) with ligatures normalised and reference lists removed.

**M12, lipreading-speaker-dependence-protocol** (published table, appended). Inclusion rule: the population classified by the evaluation partition its full text names (speaker-independent, speaker-dependent, multi-speaker, cross-validation or round robin) and by variability reporting; prior studies naming both speaker-independent and speaker-dependent tests read by hand. Ledger: slot-filled M12 6960 unique studies; pattern match 975 unique studies. Prior (79): speaker-independent 31, speaker-dependent 18, multi-speaker 15, cross-validation or round robin 13, standard deviation, standard error, interval or significance 16; both partitions named 9, of which 2 measure visual-only held-out speakers next to within-speaker or adapted models [[2]](#ref-2), [[3]](#ref-3). [Concurrent] (10): speaker-independent 6. [Later] (808): speaker-independent 271, speaker-dependent 212, multi-speaker 182. Usual design: speaker-independent test named, 31 of 79 (pattern match). Read: [[2]](#ref-2), [[3]](#ref-3); state of the art [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (published table).

**M03, visual-speech-speaker-adaptation** (new). Inclusion rule: the population classified by how it adapts or normalises a visual recognizer to a speaker: MLLR or MAP, feature or speaker mean normalisation, fine-tuning on target-speaker data, speaker embeddings or adaptors, adversarial speaker removal; acoustic-only adaptation excluded. Ledger: slot-filled M03 1526 unique studies; pattern match 76 unique studies. Prior (79): mean normalisation 19, speaker adaptation named 8, MLLR or MAP 7, fine-tuning 0, embeddings or adaptors 0, adversarial 0. [Concurrent] (10): mean normalisation 5. [Later] (808): speaker adaptation named 77, embeddings or adaptors 73, adversarial 25, MLLR or MAP 18. Usual design: mean normalisation, 19 of 79 (pattern match). Read: [[3]](#ref-3), [[7]](#ref-7); state of the art [[6]](#ref-6). Known-item recall 1.0 (6 seeds).

**M05, visual-speech-roi-selection** (published table, appended). Inclusion rule: the population classified by the facial region its full text names (mouth or lip RoI, lower face, whole face) and by capture resolution named; whole-face hits read by hand. Ledger: slot-filled M05 7329 unique studies; pattern match 1108 unique studies. Prior (79): mouth or lip RoI 68, whole face 14 (whole-face features as decoder input 1 [[8]](#ref-8)), lower face 13, high definition 0, standard-definition frame sizes 11. [Concurrent] (10): whole face 1, used for tracking only. [Later] (808): high definition 92. Usual design: mouth or lip RoI, 68 of 79 (pattern match). Read: [[8]](#ref-8); state of the art [[9]](#ref-9). Known-item recall 1.0 (published table).

## References

Numbered by first citation. BibTeX in the same order and keys: [the-challenge-of-multispeaker-lip-reading.bib](the-challenge-of-multispeaker-lip-reading.bib).

1. <a id="ref-1"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Target. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
2. <a id="ref-2"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; deciding prior for M12 (speaker-dependent and round-robin speaker-independent visual-only tests on seven speakers). [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
3. <a id="ref-3"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Prior; deciding prior for M03 and M12 (speaker-independent visual-only HMMs adapted to an unseen subject with MLLR and MAP). [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
4. <a id="ref-4"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Later; state of the art for M12 (AVLetters2, the target's speaker-held-out protocol, ten runs). [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
5. <a id="ref-5"></a>Makar, D., Vashkevich, M. “Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition.” *Doklady BGUIR*, 2026, 24(1), 75-82. doi:[10.35596/1729-7648-2026-24-1-75-82](https://doi.org/10.35596/1729-7648-2026-24-1-75-82). Later; AVLetters2 speaker-independent five-fold result and citation of the target at 8.0%. [later] [wiki: bguir-2026-makarvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bguir-2026-makarvsr/article.md) [wiki: w7133723049-doklady](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7133723049-doklady/article.md)
6. <a id="ref-6"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Later; state of the art for M03 (LRW-ID and GRID unseen-speaker adaptation). [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
7. <a id="ref-7"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Prior; deciding prior for M03 (per-speaker MLLR on visual-only HMMs) and for the speaker-separation argument (DCT features). [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
8. <a id="ref-8"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (JSALT 2000 summer workshop final report).” *IDIAP Research Report RR-00-35*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Prior; deciding prior for M05 (whole-face AAM features against mouth pixel features). [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
9. <a id="ref-9"></a>Zhang, J., Wan, G., Pan, J. “Is Lip Region-of-Interest Sufficient for Lipreading?.” *arXiv preprint*, 2022. arXiv:[2205.14295](https://arxiv.org/abs/2205.14295). Later; state of the art for M05 (face against lip RoI on LRS3). [later] [wiki: arxiv-2205.14295](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.14295/article.md)
