# Zero-shot keyword spotting for visual speech recognition in-the-wild

Themos Stafylakis, Georgios Tzimiropoulos. Computer Vision - ECCV 2018 (LNCS), 2018. [doi:10.1007/978-3-030-01225-0_32](https://doi.org/10.1007/978-3-030-01225-0_32) · [arXiv:1807.08469](https://arxiv.org/abs/1807.08469)

## Verdict

With a 6.46% equal error rate (EER) and 34.14% Top-1 on 635 LRS2 keywords unseen in training, this was the first system to spot typed keywords in lip video without a recognizer (Appendix) [[1]](#ref-1); today, on a [later] protocol that also scores the location, a reimplementation of it gives 8.9% EER against 5.7% for KWS-Net [[2]](#ref-2), and the best LRS2 visual spotter reaches 72.5% mAP on a looser query set [[3]](#ref-3). The changed decoder (M06) is ahead as a first demonstration: the one earlier typed-query search over lip video ran through phone lattices on a 14-speaker laboratory corpus [[4]](#ref-4), and the group's earlier embeddings needed recorded examples of each new word [[5]](#ref-5). The training-only pronunciation targets (M02) are standard: a 0.8-point EER gain over grapheme targets from one run each, with a tie at Top-1<!--calc-->. The strongest overreach is localisation "without any information about the location of the keywords" (Sec. 5.3), since the front end was fine-tuned on clips cut at LRS2 word boundaries (Sec. 3.2). The margin over recognition rests on a lip reader with 71.4% WER (Sec. 5.2); with a stronger one the [later] Top-1 ordering reverses, 41.9% against 22.8% for the reimplemented model [[2]](#ref-2).

## Against the field, component by component

### M06 Decoding: how the keyword is specified and matched

**Usual approach:** No design prevailed: of the 2 earlier lip-video studies that spot words or handle unseen words (Appendix), 1 searches a typed query in audio-visual phone lattices with a lexicon and letter-to-sound rules [[4]](#ref-4) and 1 enrols spoken examples of each new word [[5]](#ref-5). The paper needs neither recognizer nor lexicon at use time. Of the 10 [later] studies, 6 spot a fixed wake word (Appendix).

**State of the art:** KWS-Net (2020) reaches 5.7% EER on LRS2 unseen keywords of at least 6 phonemes with the location scored, where this model reimplemented gives 8.9% [[2]](#ref-2); Transpotter (2021) reports 72.5% mAP with every test word of at least 3 phonemes as a query [[3]](#ref-3), a protocol with no number for this paper.

Ahead under the first-demonstration rule: no earlier system detected a typed, never-trained word from lip video without transcribing it (Appendix). The design existed for audio, and the authors credit it (Sec. 2) [[6]](#ref-6); their addition is fusion at every frame, which carries the result, 6.46% against 32.09% EER for an utterance-vector version of the audio design (Table 1). The [concurrent] closest visual work spots only the 500 LRW words by example [[7]](#ref-7). The authors' claim to be "the first to study Query-by-Text visual KWS for words unseen during training" (Section 1) holds only for recognizer-free systems: the lattice search of Kalantari et al. took open-vocabulary typed queries over lip video in 2015 (Appendix) [[4]](#ref-4).

### M02 Training-only supervision: pronunciation targets for the query encoder

**Usual approach:** Neither earlier study trains a query representation with pronunciation targets dropped at use time (0 of 2, Appendix): one applies a lexicon at search time [[4]](#ref-4), the other uses word-class labels [[5]](#ref-5). The paper adds a grapheme-to-phoneme decoder trained on the CMU dictionary as an auxiliary loss.

**State of the art:** In the [later] reimplementation (2020) the reverse mapping, phonemes in, gives 6.3% EER against 8.9% for this encoder, and KWS-Net with phoneme input 5.7% [[2]](#ref-2); both need a pronunciation at use time, which this paper avoids.

Standard. Pronunciation targets beat grapheme targets by 0.8 EER points, 6.46% against 7.26% (about 11% relative), one model per variant (Sec. 4.3), a loss the authors call "relatively small" (Sec. 5.3)<!--calc-->. KWS-Net reports checkpoint spreads of 0.2 to 0.4 points on LRS2 [[2]](#ref-2), so the gap is real but small<!--calc-->. Ranking does not separate the variants: decoder-only training matches joint training at 34.14% Top-1 and grapheme targets localise best, 97.86% (Table 2). Having any auxiliary decoder matters more: without one EER is 8.46% (Table 1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC speech (LRS2) | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Video-level labels; pronunciation targets dropped at test | Lexicon at search, or none (0 of 2 train-only targets) | 6.3% vs 8.9% EER, reverse mapping (2020) [[2]](#ref-2) | standard |
| M03 Training and adaptation | LRW-pretrained ResNet-18, fine-tuned on LRS2 words | Word-level pretrained front end | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech | – | standard |
| M05 Sensors | One camera, grayscale mouth crops | Mouth-region video | – | standard |
| M06 Processing and decoding | Typed-query embedding fused per frame; no recognizer | Lattice search 1 of 2; enrolled examples 1 of 2 | 5.7% EER, location scored (2020) [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | No lexicon at use; queries of 6+ phonemes | Lexicon at search | – | standard |
| M08 Output | Posterior and peak frame | Detection score | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRS2 split; 635 unseen test words | Benchmark split | – | standard |
| M12 Evaluation | EER, Top-N, localisation; one run each | Detection and ranking metrics | – | standard |
| M13 Device and cost | Not given | Not reported | – | not reported |

## Where the claims outrun the evidence

- Location without supervision (Sec. 5.3) holds for the back end only: the front end was trained with word labels on 1.5 s clips centred on 2000 words, cut at annotated word boundaries (Sec. 3.2).
- "Outperforming the two baselines by a large margin" (Sec. 6) is shown against recognition only on ranking, 34.14% against 24.51% Top-1 (Table 2), with no EER for it (Sec. 5.3) and a recognizer at 71.4% WER (Sec. 5.2); the authors concede lattice scoring exists (Sec. 5.3).
- Unseen means rare: queries are words absent from training transcripts (Sec. 5.1) and no seen-word condition is reported; the [later] successor measured 5.7% against 5.1% EER [[2]](#ref-2).

## What the field needs next

- M06: one unseen-keyword benchmark with one scoring rule; 6.46%, 8.9% and 72.5% come from three protocols.
- M02: lexicon-free against phoneme queries at matched training data, on words outside the pronunciation dictionary.
- M11: seen and unseen keyword sets matched in frequency and length, with front-end training words removed from the queries.

## Questions for the authors

- Do any of the 635 queries appear among the 500 LRW words or the 2000 LRS2 words used to train the front end (Sec. 3.2)?
- Is localisation accuracy computed over all 873 positive pairs or only detected ones?
- How are test words outside the CMU dictionary handled (Sec. 4.1)?

## Appendix: literature search

- M06, visual-keyword-spotting. Inclusion rule: decoders taking lip or face video, visual-only or audio-visual, that detect, retrieve or localise a specified word or keyword, or recognise words unseen in training, each labelled from its own method section by how the keyword is specified (fixed keyword or wake-word set; typed query searched in recognizer output; typed query matched without a recognizer; enrolled spoken examples; synthesised training examples). Closed-set word identification on pre-cut clips, forced alignment of a given transcript, still-image grounding and passing mentions do not count; audio-only spotters are excluded; versions count once. Dated against 2018-07: prior before 2018-01, [concurrent] 2018-01 to 2019-01, [later] after. Counts: the topic table's camera-study query gives 18 unique studies (keyword matches), 7,345 with the processing step recorded (slot-filled); this review's candidate set adds a study-record query for spotting, wake-word, hotword, spoken-term, unseen-word and zero-shot terms, a main-text check of all camera and lip-reading studies for spotting terms (80 files), and every decoder the target cites: 138 candidate rows, each given an include or exclude decision. Included: 15 unique studies, the target, 2 prior, 2 [concurrent] and 10 [later]; one, Jha et al. [[7]](#ref-7), is outside the collection. Prior designs (confirmed, per-study labels): typed query over phone lattices 1, enrolled examples 1, typed query without a recognizer 0, fixed keyword set 0. [Concurrent]: query by example 1 [[7]](#ref-7), synthesised examples for unseen classes 1 [[8]](#ref-8). [Later]: fixed wake word 6, typed query without a recognizer 2, enrolled examples 2. Excluded as audio only: Audhkhasi et al. [[6]](#ref-6). Of the 14 earlier main-text matches, 8 were read at the matching passage; only Kalantari et al. is a spotting system. Read: [[4]](#ref-4), [[5]](#ref-5); state of the art [[2]](#ref-2), [[3]](#ref-3). Known-item recall of this population 1.0 (5 of 5); the topic table's own query 0.8 on its five seeds.
- M02, keyword-query-encoder-supervision. Inclusion rule: the same population and prior set, each included decoder labelled by the supervision that shapes its keyword representation (training-only pronunciation targets; lexicon or letter-to-sound at search time; phoneme sequences as query input; word-class labels only) and by the use of keyword time boundaries in training; supervision of the visual front end alone does not count. Counts: study-record query 22 unique studies (keyword matches), 31 with the training-only supervision slot recorded (slot-filled). Prior (2): training-only pronunciation targets 0, lexicon and letter-to-sound at search 1, word-class labels only 1 (confirmed, per-study labels). [Later] typed-query spotters: phoneme input with keyword boundaries in training 2 of 2, training-only pronunciation targets 0. Read: the same priors; matched comparison [[2]](#ref-2).
- Standing: no earlier result on LRS2 unseen-keyword spotting; [later] values on one shared protocol are 8.9% for the reimplemented target and 5.7% for KWS-Net [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [zero-shot-keyword-spotting-for-visual-speech-recognition-in-the-wild.bib](zero-shot-keyword-spotting-for-visual-speech-recognition-in-the-wild.bib).

1. <a id="ref-1"></a>Stafylakis, T., Tzimiropoulos, G. “Zero-shot keyword spotting for visual speech recognition in-the-wild.” *Computer Vision - ECCV 2018, Lecture Notes in Computer Science*, 2018, 536–552. doi:[10.1007/978-3-030-01225-0_32](https://doi.org/10.1007/978-3-030-01225-0_32). arXiv:[1807.08469](https://arxiv.org/abs/1807.08469). Target. [wiki: arxiv-1807-08469-zeroshotkws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807-08469-zeroshotkws/article.md) [wiki: arxiv-1807.08469](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.08469/article.md) [wiki: eccv18-stafylakis_zskws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eccv18-stafylakis_zskws/article.md) [wiki: ecva-stafylakis18-zerokws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-stafylakis18-zerokws/article.md)
2. <a id="ref-2"></a>Momeni, L., Afouras, T., Stafylakis, T., Albanie, S., Zisserman, A. “Seeing wake words: Audio-visual keyword spotting.” *British Machine Vision Conference (BMVC 2020)*, 2020. arXiv:[2009.01225](https://arxiv.org/abs/2009.01225). Later; reimplements the target on LRS2 unseen keywords. [later] [wiki: arxiv-2009-01225-wakewords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009-01225-wakewords/article.md) [wiki: arxiv-2009.01225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.01225/article.md)
3. <a id="ref-3"></a>Prajwal, K. R., Momeni, L., Afouras, T., Zisserman, A. “Visual keyword spotting with attention.” *British Machine Vision Conference (BMVC 2021)*, 2021. doi:[10.5244/C.35.212](https://doi.org/10.5244/C.35.212). arXiv:[2110.15957](https://arxiv.org/abs/2110.15957). Later; best LRS2 visual KWS (mAP). [later] [wiki: arxiv-2110-15957-vkwsattn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110-15957-vkwsattn/article.md) [wiki: arxiv-2110.15957](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.15957/article.md)
4. <a id="ref-4"></a>Kalantari, S., Dean, D., Sridharan, S. “Incorporating visual information for spoken term detection.” *Interspeech 2015*, 2015, 558–562. doi:[10.21437/Interspeech.2015-203](https://doi.org/10.21437/Interspeech.2015-203). Prior; text-query search over audio-visual phone lattices. [wiki: isca-kalantari15b-std](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kalantari15b-std/article.md)
5. <a id="ref-5"></a>Stafylakis, T., Tzimiropoulos, G. “Deep word embeddings for visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 4974–4978. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior (arXiv 2017-10); same group; enrolled examples of unseen words. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
6. <a id="ref-6"></a>Audhkhasi, K., Rosenberg, A., Sethy, A., Ramabhadran, B., Kingsbury, B. “End-to-end ASR-free keyword search from speech.” *IEEE Journal of Selected Topics in Signal Processing*, 2017, 11(8), 1351–1359. doi:[10.1109/JSTSP.2017.2759726](https://doi.org/10.1109/JSTSP.2017.2759726). Prior; audio only; cited by the target.
7. <a id="ref-7"></a>Jha, A., Namboodiri, V. P., Jawahar, C. V. “Word spotting in silent lip videos.” *IEEE Winter Conference on Applications of Computer Vision (WACV 2018)*, 2018, 150–159. doi:[10.1109/WACV.2018.00023](https://doi.org/10.1109/WACV.2018.00023). Concurrent; cited by the target; query by example over LRW words. [concurrent]
8. <a id="ref-8"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for zero-shot learning of new classes in visual speech recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(03), 2645–2652. doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Concurrent; synthesised examples for unseen classes. [concurrent] [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
