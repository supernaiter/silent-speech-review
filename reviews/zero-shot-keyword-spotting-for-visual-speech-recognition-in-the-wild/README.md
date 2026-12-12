# Zero-shot keyword spotting for visual speech recognition in-the-wild

Themos Stafylakis, Georgios Tzimiropoulos. Computer Vision - ECCV 2018 (LNCS), 2018. [doi:10.1007/978-3-030-01225-0_32](https://doi.org/10.1007/978-3-030-01225-0_32) · [arXiv:1807.08469](https://arxiv.org/abs/1807.08469)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced BBC speech (LRS2) | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Video-level labels; pronunciation targets dropped at test | Keyword labels, no pronunciation (5 of 6); 0 of 6 train-only targets |  | ● Standard (–) |
| M03 Train / calibrate | LRW-pretrained ResNet-18, fine-tuned on LRS2 words | Word-level pretrained front end |  | ● Standard (–) |
| M04 Use-time act | Voiced speech, video only | Voiced speech |  | ● Standard (–) |
| M05 Sensing | One camera, grayscale mouth crops | Mouth-region video |  | ● Standard (–) |
| M06 Decoding | Typed-query embedding fused per frame; no recognizer | Fixed keyword set (4 of 6); 0 of 6 typed query without a recognizer |  | ▲ Ahead (–) |
| M07 Runtime aids | No lexicon at use; queries of 6+ phonemes | Lexicon at search |  | ● Standard (–) |
| M08 Output | Posterior and peak frame | Detection score |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | LRS2 split; 635 unseen test words | Benchmark split |  | ● Standard (–) |
| M12 Evaluation | EER, Top-N, localisation; one run each | Detection and ranking metrics |  | ● Standard (–) |
| M13 Hardware & limits | Not given | Not reported |  | ✕ Not reported (–) |

</details>

## Verdict

With a 6.46% equal error rate (EER) and 34.14% Top-1 on 635 LRS2 keywords unseen in training, this was the first system to spot typed keywords in lip video without a recognizer (Appendix) [[1]](#ref-1); today, on a [later] protocol that also scores the location, a reimplementation of it gives 8.9% EER against 5.7% for KWS-Net, a five-checkpoint mean [[2]](#ref-2). The changed decoder (M06) is ahead by design and by a matched result: 4 of 6 earlier lip-video spotters fixed their keywords before search (Appendix) [[3]](#ref-3), and fusing the query with every frame beats an utterance-level version of the closest audio design by 6.46% against 32.09% EER on the same queries (Table 1). The training-only pronunciation targets (M02) are standard: a 0.8-point EER and 3-point Top-1 gain over grapheme targets, one run each<!--calc-->. The strongest overreach is the margin over recognition, shown against a lip reader with 71.4% WER and no EER (Sec. 5.2, 5.3); with a stronger lip reader the [later] protocol ranks recognition first at R@1, 41.9% against 22.8% for the reimplemented model [[2]](#ref-2).

## Against the field, component by component

### M06 Decoding: how the keyword is specified and matched

**Usual approach:** A fixed keyword set modelled before search: 4 of 6 earlier lip-video spotters (Appendix) [[4]](#ref-4), [[3]](#ref-3). One searches a typed query in phone lattices [[5]](#ref-5), one enrols examples of each new word [[6]](#ref-6), and 0 of 6 match a typed query without a recognizer. The paper needs neither recognizer nor lexicon at use time.

**State of the art:** KWS-Net (2020) reaches 5.7% EER on LRS2 unseen keywords of at least 6 phonemes with the location scored, where this model reimplemented gives 8.9% [[2]](#ref-2). Transpotter (2021) reaches 72.5% mAP on LRS2 [[7]](#ref-7), but its queries include words seen in training (Sec. 4.1 there), so it is not a zero-shot result.

Ahead by design and by matched result. Recognizer-free spotting of typed unseen words existed for audio, as the authors note (Sec. 2) [[8]](#ref-8); new is frame-level fusion "rather than from video-level representations" (Sec. 2), and on the same data, split and scorer it beats an implementation close to that audio design by 25 EER points<!--calc-->, far beyond any run spread (Table 1). It is also the first visual demonstration (Appendix): the one earlier visual typed-query search relied on phone lattices and never tested unseen words [[5]](#ref-5). [Concurrent] visual spotters fix their keywords [[9]](#ref-9) or query by example over 500 LRW words [[10]](#ref-10).

### M02 Training-only supervision: pronunciation targets for the query encoder

**Usual approach:** Keyword labels without pronunciation in 5 of 6 earlier studies, a lexicon at search time in 1 [[5]](#ref-5); 0 of 6 train a query representation with pronunciation targets dropped at use time (Appendix).

**State of the art:** In the [later] reimplementation (2020) the reverse mapping, phonemes in, gives 6.3% EER against 8.9% for this encoder, and KWS-Net with phoneme input 5.7% [[2]](#ref-2); both need a pronunciation at use time, which this paper avoids.

Standard. Pronunciation targets beat grapheme targets by 0.8 EER points, 6.46% against 7.26% (about 11% relative), and by 3 points at Top-1, 34.14% against 31.16%, one model per variant (Sec. 4.3), a loss the authors call "relatively small" (Sec. 5.3)<!--calc-->. If the target's run-to-run spread resembles the 0.2 to 0.4-point checkpoint spread KWS-Net reports [[2]](#ref-2), the EER gap is small but probably real<!--calc-->. Joint training adds nothing at Top-1 over a separate decoder (34.14% both); grapheme targets localise best, 97.86% (Table 2). Having any auxiliary decoder matters more: without one EER is 8.46% (Table 1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC speech (LRS2) | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Video-level labels; pronunciation targets dropped at test | Keyword labels, no pronunciation (5 of 6); 0 of 6 train-only targets | 6.3% vs 8.9% EER, reverse mapping (2020) [[2]](#ref-2) | standard |
| M03 Training and adaptation | LRW-pretrained ResNet-18, fine-tuned on LRS2 words | Word-level pretrained front end | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech | – | standard |
| M05 Sensors | One camera, grayscale mouth crops | Mouth-region video | – | standard |
| M06 Processing and decoding | Typed-query embedding fused per frame; no recognizer | Fixed keyword set (4 of 6); 0 of 6 typed query without a recognizer | 5.7% EER, location scored (2020) [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | No lexicon at use; queries of 6+ phonemes | Lexicon at search | – | standard |
| M08 Output | Posterior and peak frame | Detection score | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRS2 split; 635 unseen test words | Benchmark split | – | standard |
| M12 Evaluation | EER, Top-N, localisation; one run each | Detection and ranking metrics | – | standard |
| M13 Device and cost | Not given | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Outperforming the two baselines by a large margin" (Sec. 6) is shown against recognition only on ranking, 34.14% against 24.51% Top-1 (Table 2), with no EER for it (Sec. 5.3) and a recognizer at 71.4% WER (Sec. 5.2); the authors concede that lattice scoring exists (Sec. 5.3).
- The claim that the setting "has received no attention" (Abstract) omits Kalantari et al. [[5]](#ref-5), who searched open-vocabulary typed queries over lip video with a visual-only operating point; it holds only for recognizer-free spotting with an unseen-word test.
- Unseen means rare (Sec. 5.1), and no seen-word condition is reported; the [later] successor measured 5.7% against 5.1% EER [[2]](#ref-2).
- Location without supervision (Section 5.3) holds for the keywords, which never had location labels (Section 5.1), but the front end was trained on 1.5 s clips centred on 2000 words (Section 3.2), a likely source of the sharp peaks.

## What the field needs next

- M06: one unseen-keyword benchmark with one scoring rule; 6.46% and 8.9% EER come from two protocols.
- M02: lexicon-free against phoneme queries at matched training data, on out-of-dictionary words.
- M11: seen and unseen keyword sets matched in frequency and phoneme length.

## Questions for the authors

- Do any of the 635 queries belong to the 500 LRW words used to pretrain the front end while being absent from LRS2 transcripts (Sec. 3.2)?
- Is localisation accuracy computed over all 873 positive pairs or only detected ones?
- How are test words outside the CMU dictionary handled (Sec. 4.1)?

## Appendix: literature search

- M06, visual-keyword-spotting. Inclusion rule: decoders taking lip or face video, visual-only or audio-visual, that detect, retrieve or localise a specified word or keyword, or recognise words unseen in training, each labelled from its own method section, or for studies outside the collection from the citing paper's description, by how the keyword is specified (fixed keyword set; typed query searched in recognizer output; typed query matched without a recognizer; enrolled spoken examples; synthesised training examples). Closed-set word identification on pre-cut clips, forced alignment, still-image grounding and passing mentions do not count; audio-only spotters are excluded because their recognizers and features do not transfer to lip video, and the closest one is named [[8]](#ref-8); versions count once. Dated against 2018-07: prior before 2018-01, [concurrent] 2018-01 to 2019-01, [later] after. Counts: the topic table's camera-study query gives 18 unique studies (keyword matches), 7,345 with the processing step recorded (slot-filled); this review's candidate set adds a study-record query for spotting, wake-word, hotword, spoken-term, unseen-word and zero-shot terms, a main-text check of all camera and lip-reading studies for spotting terms (80 files), every decoder the target cites and the spotters named in the related work of Kalantari et al. and Momeni et al.: 144 candidate rows, each given an include or exclude decision. Included: 21 unique studies, the target, 6 prior, 3 [concurrent] and 11 [later]; 7 are outside the collection. Prior designs (confirmed, per-study labels; 4 without source text, labelled from Kalantari et al. Sec. 1 and Momeni et al. Sec. 2): fixed keyword set 4 [[4]](#ref-4), [[11]](#ref-11), [[12]](#ref-12), [[3]](#ref-3), typed query over phone lattices 1, enrolled examples 1, typed query without a recognizer 0. [Concurrent]: fixed keyword set 1 [[9]](#ref-9), query by example 1 [[10]](#ref-10), synthesised examples for unseen classes 1 [[13]](#ref-13). [Later]: fixed keyword or wake word 7 (including Yao et al. 2019, 1000 Mandarin keywords), typed query without a recognizer 2, enrolled examples 2. Of the 14 earlier main-text matches, 8 were read at the matching passage; only Kalantari et al. is a spotting system. Read: [[5]](#ref-5), [[6]](#ref-6); state of the art [[2]](#ref-2), [[7]](#ref-7). Known-item recall over in-collection seeds 1.0 (5 of 5); the topic table's own query 0.8 on its five seeds.
- M02, keyword-query-encoder-supervision. Inclusion rule: the same population and prior set, each included decoder labelled by the supervision that shapes its keyword representation (training-only pronunciation targets; lexicon or letter-to-sound at search time; phoneme sequences as query input; keyword or word-class labels only) and by the use of keyword time boundaries in training; supervision of the visual front end alone does not count. Counts: study-record query 22 unique studies (keyword matches), 31 with the training-only supervision slot recorded (slot-filled). Prior (6): training-only pronunciation targets 0, lexicon and letter-to-sound at search 1, keyword or word-class labels only 5 (confirmed, per-study labels). [Later] typed-query spotters: phoneme input with keyword boundaries in training 2 of 2, training-only pronunciation targets 0. Read: the same priors; matched comparison [[2]](#ref-2).
- Standing: no earlier result on LRS2 unseen-keyword spotting; [later] values on one shared protocol are 8.9% for the reimplemented target and 5.7% for KWS-Net [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Stafylakis, T., Tzimiropoulos, G. “Zero-shot keyword spotting for visual speech recognition in-the-wild.” *Computer Vision - ECCV 2018, Lecture Notes in Computer Science*, 2018, 536–552. doi:[10.1007/978-3-030-01225-0_32](https://doi.org/10.1007/978-3-030-01225-0_32). arXiv:[1807.08469](https://arxiv.org/abs/1807.08469). Target. [wiki: arxiv-1807-08469-zeroshotkws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807-08469-zeroshotkws/article.md) [wiki: arxiv-1807.08469](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.08469/article.md) [wiki: eccv18-stafylakis_zskws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eccv18-stafylakis_zskws/article.md) [wiki: ecva-stafylakis18-zerokws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-stafylakis18-zerokws/article.md)
2. <a id="ref-2"></a>Momeni, L., Afouras, T., Stafylakis, T., Albanie, S., Zisserman, A. “Seeing wake words: Audio-visual keyword spotting.” *British Machine Vision Conference (BMVC 2020)*, 2020. arXiv:[2009.01225](https://arxiv.org/abs/2009.01225). Later; reimplements the target on LRS2 unseen keywords. [later] [wiki: arxiv-2009-01225-wakewords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009-01225-wakewords/article.md) [wiki: arxiv-2009.01225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.01225/article.md)
3. <a id="ref-3"></a>Wu, P., Liu, H., Li, X., Fan, T., Zhang, X. “A novel lip descriptor for audio-visual keyword spotting based on adaptive decision fusion.” *IEEE Transactions on Multimedia*, 2016, 18(3), 326–338. doi:[10.1109/TMM.2016.2520091](https://doi.org/10.1109/TMM.2016.2520091). Prior; fixed keywords; not in the collection.
4. <a id="ref-4"></a>Liu, M., Xiong, Z., Chu, S. M., Zhang, Z., Huang, T. S. “Audio visual word spotting.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 2004)*, 2004, 3, iii-785–788. doi:[10.1109/ICASSP.2004.1326662](https://doi.org/10.1109/ICASSP.2004.1326662). Prior; fixed keywords; not in the collection.
5. <a id="ref-5"></a>Kalantari, S., Dean, D., Sridharan, S. “Incorporating visual information for spoken term detection.” *Interspeech 2015*, 2015, 558–562. doi:[10.21437/Interspeech.2015-203](https://doi.org/10.21437/Interspeech.2015-203). Prior; text-query search over audio-visual phone lattices. [wiki: isca-kalantari15b-std](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kalantari15b-std/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Tzimiropoulos, G. “Deep word embeddings for visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 4974–4978. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior (arXiv 2017-10); same group; enrolled examples of unseen words. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
7. <a id="ref-7"></a>Prajwal, K. R., Momeni, L., Afouras, T., Zisserman, A. “Visual keyword spotting with attention.” *British Machine Vision Conference (BMVC 2021)*, 2021. doi:[10.5244/C.35.212](https://doi.org/10.5244/C.35.212). arXiv:[2110.15957](https://arxiv.org/abs/2110.15957). Later; best LRS2 visual KWS (mAP). [later] [wiki: arxiv-2110-15957-vkwsattn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110-15957-vkwsattn/article.md) [wiki: arxiv-2110.15957](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.15957/article.md)
8. <a id="ref-8"></a>Audhkhasi, K., Rosenberg, A., Sethy, A., Ramabhadran, B., Kingsbury, B. “End-to-end ASR-free keyword search from speech.” *IEEE Journal of Selected Topics in Signal Processing*, 2017, 11(8), 1351–1359. doi:[10.1109/JSTSP.2017.2759726](https://doi.org/10.1109/JSTSP.2017.2759726). Prior; audio only; cited by the target.
9. <a id="ref-9"></a>Ding, R., Pang, C., Liu, H. “Audio-visual keyword spotting based on multidimensional convolutional neural network.” *25th IEEE International Conference on Image Processing (ICIP 2018)*, 2018, 4138–4142. doi:[10.1109/ICIP.2018.8451096](https://doi.org/10.1109/ICIP.2018.8451096). Concurrent; fixed keywords; not in the collection. [concurrent]
10. <a id="ref-10"></a>Jha, A., Namboodiri, V. P., Jawahar, C. V. “Word spotting in silent lip videos.” *IEEE Winter Conference on Applications of Computer Vision (WACV 2018)*, 2018, 150–159. doi:[10.1109/WACV.2018.00023](https://doi.org/10.1109/WACV.2018.00023). Concurrent; cited by the target; query by example over LRW words. [concurrent]
11. <a id="ref-11"></a>Liu, H., Fan, T., Wu, P. “Audio-visual keyword spotting based on adaptive decision fusion under noisy conditions for human-robot interaction.” *IEEE International Conference on Robotics and Automation (ICRA 2014)*, 2014, 6644–6651. doi:[10.1109/ICRA.2014.6907840](https://doi.org/10.1109/ICRA.2014.6907840). Prior; fixed keywords; not in the collection.
12. <a id="ref-12"></a>Liu, H., Fan, T., Wu, P. “Audio-visual keyword spotting for Mandarin based on discriminative local spatial-temporal descriptors.” *22nd International Conference on Pattern Recognition (ICPR 2014)*, 2014, 785–790. doi:[10.1109/ICPR.2014.145](https://doi.org/10.1109/ICPR.2014.145). Prior; fixed keywords; not in the collection.
13. <a id="ref-13"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for zero-shot learning of new classes in visual speech recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(03), 2645–2652. doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Concurrent (arXiv v1 2019-01, within six months by month); synthesised examples for unseen classes. [concurrent] [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)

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
- [`components/M02/keyword-query-encoder-supervision.csv`](../../components/M02/keyword-query-encoder-supervision.csv): M02 topic "keyword-query-encoder-supervision", every candidate paper with its decision (31 slot-filled, 22 pattern match, usual design in 5, 3 read in full)
- [`components/M06/visual-keyword-spotting.csv`](../../components/M06/visual-keyword-spotting.csv): M06 topic "visual-keyword-spotting", every candidate paper with its decision (7345 slot-filled, 18 pattern match, usual design in 12, 4 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Building Large-vocabulary Speaker-independent Lipreading Systems](../building-large-vocabulary-speaker-independent-lipreading-systems/) (2018). Level with the best TCD-TIMIT lip reader of 2018 (53.83% word accuracy, unseen speakers); the 68% from longer language models likely reflects sentences shared across speakers.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language](../deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language/) (2018). No shared measure: the paper reports no lip-reading result on its new Urdu corpus, only 62% audio word accuracy with no stated split; the visual network was never trained.
- [Deep Lip Reading: a comparison of models and an online application](../deep-lip-reading-a-comparison-of-models-and-an-online-application/) (2018). Standard: first CTC and Transformer lip readers side by side on LRS2, but objective and architecture are confounded and runs single; online decoding lacks partial-hypothesis accuracy and ms delay.
- [Deep Word Embeddings for Visual Speech Recognition](../deep-word-embeddings-for-visual-speech-recognition/) (2018). Best LRW lip reading of late 2017 without word boundaries (84.33%, 1.36 points over the prior best); its 88.08% needs boundaries given at test. First to enrol unseen words from examples.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
