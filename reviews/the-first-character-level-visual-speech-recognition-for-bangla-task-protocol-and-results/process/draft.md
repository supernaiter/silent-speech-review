# The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results

Abdul Hasib Uddin, Abu Shamim Mohammad Arif. Research Square preprint, 2026. [doi:10.21203/rs.3.rs-11207165/v1](https://doi.org/10.21203/rs.3.rs-11207165/v1)

## Verdict

At publication the paper [[1]](#ref-1) gave the first character-level error values for Bangla lip reading on speakers absent from training, 78.15 ± 1.45% charWER (21.85% exact match) and 63.48% code-point CER over 30 unseen LipBengal speakers and five seeds, against no earlier value on any matched measure: the LipBengal baseline reports only 84.6% word accuracy on a split not stated as speaker-disjoint [[2]](#ref-2) and nothing later on this split has passed it. The evaluation protocol (M12) is ahead as a first demonstration; character output itself (M08) is standard, because the LipBengal baseline decoded video into Unicode-split units with CTC in 2024 [[2]](#ref-2). The headline "first character-level" claim is too broad: the LipBengal paper it cites [[2]](#ref-2) contradicts the statement that no published Bangla system emits characters (Sec. 2.1). The central framing also overreaches: every test label occurs in training (Sec. 3), so exact match here is a 509-way closed-set accuracy, and a word classifier on the same speaker split is the comparator the paper omits.

## Against the field, component by component

### M08 Output: character strings instead of word labels

**Usual approach:** 5 of the 6 earlier Bangla visual speech decoders choose one label from a closed list of words or vowels (Appendix); the paper generates a string over 58 character units fitted to training text only (Sec. 3).

**State of the art:** the only earlier sequence decoder, the LipBengal LipNet baseline (2024), reports 84.6% word accuracy on a 60/20/20 split with no character error value [[2]](#ref-2); no other character-level result on the paper's split appears before or after it (Appendix).

LipBengal's LipNet baseline maps video frame sequences to text with CTC over up to 73 classes produced by Unicode string splitting of the words (Secs. 4.4, 4.6) [[2]](#ref-2). That is a character-unit decoder; the paper calls the same experiment "a closed-set choice among the recorded labels" (Sec. 2.1). The authors are right that LipBengal "does not report a character-sequence benchmark" (Sec. 2.1): it names WER and CER but gives no value. The new element is the measured benchmark, not the output design. Verdict: standard.

### M12 Evaluation: speaker-disjoint split, five seeds, error in two units

**Usual approach:** none of the 6 earlier Bangla decoders reports a character-level error value on speakers held out of training (Appendix).

**State of the art:** two-unit error reporting for a composed script has a precedent in a 2024 Korean sentence-level lip reader, 30.71% jamo error and 37.27% syllable error [[3]](#ref-3); for Bangla, this paper's 63.48% code-point and 71.73% grapheme-cluster CER (2026) are the only values (Appendix).

The protocol is the real contribution, and careful: test speakers p121–p150 are disjoint from training (Sec. 4.1), the vocabulary is fitted to training text only (Sec. 3), checkpoint selection uses validation speakers (Sec. 4.3), and five seeds give a 1.45-point spread (Table 3). The authors themselves concede that seed spread "does not bound" variation over test speakers and that no significance test is offered (Sec. 6). The archived clip-level predictions and scorer make every number recomputable (Sec. 7). The two-unit CER follows the Korean precedent in design, so the verdict rests on a first demonstration: the first Bangla character-level result measured on unseen speakers, with LipBengal as the closest prior (Appendix). Verdict: ahead.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LipBengal public corpus; no training-time action | Public corpora | – | not applicable |
| M02 Training-only supervision | Text labels only; no audio | Text labels | – | standard |
| M03 Training and adaptation | From scratch, five seeds | From scratch or pretrained | – | standard |
| M04 Use-time action | Voiced isolated words on video | Voiced speech video | – | standard |
| M05 Sensors | Grayscale mouth crops, 96x96 | Mouth crops | – | standard |
| M06 Processing and decoding | 3D conv + ResNet + Zipformer transducer, auxiliary CTC | 3D CNN front end with temporal back end | – | standard |
| M07 Lexicon and LM | No language model, beam 4 | None for isolated words | – | standard |
| M08 Output | Character string over 58 units | Closed-list label; of 6 prior Bangla decoders (5) | [[2]](#ref-2) 84.6% word accuracy, LipNet CTC, split not speaker-disjoint | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | 509 recorded strings, unnormalized; speakers p1-90/91-120/121-150 | Dataset labels and splits | – | standard |
| M12 Evaluation | charWER, code-point and grapheme CER, five seeds, unseen speakers | No character error on held-out speakers; of 6 prior (6) | – | ahead |
| M13 Device and cost | Not in the paper | Rarely reported | – | not reported |

## Where the claims outrun the evidence

- "No published Bangla system emits characters" (Sec. 2.1) is contradicted by the CTC text decoder of the LipBengal paper it cites [[2]](#ref-2); "first" holds only for a reported character-level benchmark on held-out speakers.
- The authors hold that classification and character-level numbers are not comparable (Sec. 3), yet every test label seen in training (Sec. 3) and charWER defined as 100% minus exact match (Sec. 4.2) make 21.85% exact match directly comparable with the top-1 accuracy of a 509-way classifier on the same speakers. The [concurrent] transliteration study reports 17.13% top-1 from scratch and 45.83% with LRS2 pretraining on a 90/30/30 speaker-disjoint LipBengal split [[4]](#ref-4); whether that split matches p1–p90/p91–p120/p121–p150 is not stated.
- The label set has 509 distinct recorded strings (Sec. 4.1), while LipBengal records at most 503 distinct words per speaker [[2]](#ref-2); the difference suggests spelling variants of one word that unnormalized exact-string scoring counts as errors<!--calc-->.

## What the field needs next

1. M12: a closed-set word classifier and the character transducer on one speaker split, exact match for both, with spread over test speakers as well as seeds.
2. M08: a split with words held out of training, the test of the open-output claim that the authors flag (Sec. 3).
3. M03: the same transducer with pretrained visual weights, since the [concurrent] gain from LRS2 pretraining on LipBengal is large [[4]](#ref-4).

## Questions for the authors

- Do any of the 509 reference strings spell the same word differently, and how many test errors do they cause?
- What is the per-speaker spread of exact match over the 30 test speakers?
- How many parameters does the transducer have?

## Appendix: literature search

Target first public 2026-10 (Research Square v1, 1 Oct 2026); prior means first public before 2026-04, [concurrent] 2026-04 to 2027-04. One setting for both topics: Bangla or Bengali visual speech decoders (video or lip-image input), from the whole collection plus every work the target cites, merged by real title.

- M08, bangla-lip-reading-output-space. Inclusion rule: Bangla visual speech decoders first public before 2026-04, classified by output space (closed-list label against generated character string); dataset deposits with no system, studies without a Bengali result, reviews, audio-only and sign-language systems excluded. Counts: slot-filled 3,268 unique studies; keyword matches 5 unique studies, plus 6 further studies matched only in the main text, all decided. Population: 6 prior (BenAV 2021, Rahman et al. 2022, Uddin and Arif 2023, Bhuiyan and Uddin 2024, LipBengal 2024, Mahjabin and Ahsan 2025), 1 [concurrent]. Closed-list label 5 of 6 (classified by the target's Table 1, no source text in the collection); CTC over character units 1 of 6 (LipBengal). Excluded: LRW-B and LRV-B (dataset deposits, same first author), Ahmed et al. 2024 (no Bengali result), Hu et al. 2026 (review), six main-text matches (Persian, audio, sign-language and overview papers). Read in full: [[2]](#ref-2).
- M12, bangla-lip-reading-evaluation-protocol. Inclusion rule: the same 6 prior studies, classified by whether a character-level error value is reported on speakers absent from training; two-unit error reporting checked against the closest non-Bangla prior. Counts: slot-filled 6,960 unique studies; keyword matches 5 unique studies. No such value 6 of 6. Read in full: [[2]](#ref-2), [[3]](#ref-3).
- Same-group priors: the vowel classifier (2023) and two dataset deposits (2024), all closed-list or without a system.

## References

Numbered by first citation. BibTeX in the same order and keys: [the-first-character-level-visual-speech-recognition-for-bangla-task-protocol-and-results.bib](the-first-character-level-visual-speech-recognition-for-bangla-task-protocol-and-results.bib).

1. <a id="ref-1"></a>Uddin, A. H., Arif, A. S. M. “The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-11207165/v1](https://doi.org/10.21203/rs.3.rs-11207165/v1). [wiki: doi-10.21203-rs.3.rs-11207165-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-11207165-v1/article.md) [wiki: doi-10.21203-rs.3.rs-11207165.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-11207165.v1/article.md) [wiki: rs-11207165-bangla-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-11207165-bangla-vsr/article.md) [wiki: rs-11207165-banglavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-11207165-banglavsr/article.md) [wiki: rsquare-11207165-banglavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rsquare-11207165-banglavsr/article.md)
2. <a id="ref-2"></a>Sahed, M. T. R., Aronno, M. T. I., Nyeem, H., Wahed, M. A., Ahsan, T., Islam, R. R., et al. “LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures.” *Data in Brief*, 2025, 58, 111254. doi:[10.1016/j.dib.2024.111254](https://doi.org/10.1016/j.dib.2024.111254). [wiki: pmc-11750490-lipbengal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11750490-lipbengal/article.md) [wiki: doi-10.1016-j.dib.2024.111254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.dib.2024.111254/article.md)
3. <a id="ref-3"></a>Cho, S., Yoon, S. “Korean Lip-Reading: Data Construction and Sentence-Level Lip-Reading.” *Journal of the Korea Institute of Military Science and Technology*, 2024, 27(2), 167-176. doi:[10.9766/kimst.2024.27.2.167](https://doi.org/10.9766/kimst.2024.27.2.167). [wiki: doi-10.9766-kimst.2024.27.2.167](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.9766-kimst.2024.27.2.167/article.md)
4. <a id="ref-4"></a>Karim, C. I., Bhattacharjee, A., Fahad, M. G. T., Khan, M. R., Rabbi, R., Mahee, M. N. I., et al. “A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration.” *arXiv preprint (cs.CV)*, 2026. arXiv:[2612.14327](https://arxiv.org/abs/2612.14327). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit)
