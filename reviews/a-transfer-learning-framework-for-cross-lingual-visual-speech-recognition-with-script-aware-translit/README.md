# A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration

Chowdhury Isfatul Karim, Animesh Bhattacharjee, Md Golam Tawhid Fahad, Md Rafid Khan, Rawhatur Rabbi, Md Nafiz Ishtiaque Mahee, Aniqua Nusrat Zereen. arXiv preprint, 2026. [arXiv:2612.14327](https://arxiv.org/abs/2612.14327)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Public corpora (LRS2 checkpoint, LRW-AR, LipBengal) | Public corpora |  | – Not applicable (No training-time action.) |
| M02 Teacher signal | Labels transliterated to Latin by rule tables | Native-script labels or word classes; of 30 prior | 27 of 30 | ● Standard (Roman targets for Arabic in Zero-AVSR; pinyin since 2019.) |
| M03 Train / calibrate | LRS2 Visual-CE encoder fine-tuned; freeze and LR sweeps | English-pretrained transfer; of 32 prior | 17 of 32 | ● Standard (LRWR compared pretrained and scratch on Russian in 2021.) |
| M04 Use-time act | Voiced speech video | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | Grayscale lip crops, 135x280, 25 fps | Mouth crops |  | ● Standard (As in the LipBengal preprocessing.) |
| M06 Decoding | 3D CNN + ResNet-18, Efficient Conformer, CTC; word heads | 3D CNN front end with temporal back end |  | ● Standard (Burchi and Timofte lineage; scoring head unstated.) |
| M07 Runtime aids | No language model | None for isolated words |  | ● Standard (Top-K gaps proposed for reranking.) |
| M08 Output | One of 503 or 100 words, as Latin strings | Closed word list |  | ● Standard (Closed vocabulary, as the authors state.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRW-AR 16k/2k/2k; LipBengal 90/30/30 speakers | Dataset labels and splits |  | ● Standard (LipBengal clip count misreported; LRW-AR speaker overlap unstated.) |
| M12 Evaluation | One run each; scratch baseline 70.76% on LRW-AR | No spread; of 30 prior | 24 of 30 | ● Standard (One run each as usual; weak scratch baseline is a confound for the gap claim only.) |
| M13 Hardware & limits | 3.98 ms per clip, RTX 3060 | Rarely reported |  | ● Standard (Latency reported.) |

</details>

## Verdict

On LRW-AR the headline 79.77% top-1 word accuracy of the paper [[1]](#ref-1) was below the best earlier result on the same split, 85.85% (83.45% from video alone) [[2]](#ref-2), which the authors report as context (Sec. 4.2), and still is; on LipBengal its 45.83% has no shared measure, the [concurrent] native-script model scoring 21.85% exact match with unrestricted output [[3]](#ref-3). All three examined components are standard: Latin transliteration of labels (M02) follows the Roman-text targets Zero-AVSR used for Arabic [[4]](#ref-4); English-pretrained transfer (M03) and one run each (M12) are what most earlier cross-lingual lip-reading studies use (Appendix). The from-scratch LRW-AR baseline, 70.76%, sits below all five earlier systems on that split, so the 9.01-point transfer gain starts from a baseline the field had passed with no pretraining described.

## Against the field, component by component

### M02 Training targets: Latin transliteration of Bengali and Arabic labels

**Usual approach:** 27 of 30 earlier cross-lingual lip-reading studies train on native-script labels or word classes; 3 use a shared Roman or phonetic alphabet (Appendix).

**State of the art:** the [concurrent] native-script character model (2026) reaches 21.85 ± 1.45% exact match on LipBengal (five seeds, unrestricted output, no pretraining) [[3]](#ref-3).

Pinyin has served Mandarin lip reading since 2019 [[5]](#ref-5). The 35.23-point transliteration gain rests on one pair of 100-epoch runs, 100.18% to 64.95% WER (Table 2), the first a failed run rather than a property of Bengali script. The authors blame a grapheme inventory that "exceeds practical CTC vocabulary sizes" (Sec. 3.3), yet the inventory is small: up to 73 classes in the dataset's CTC baseline, 84.6% on a 60/20/20 partition made within each speaker's data, not the speaker-disjoint one the target credits to it (Sec. 3.2) [[6]](#ref-6), and 58 units in the [concurrent] model, against about 30 Latin symbols here. Verdict: standard.

### M03 Training and adaptation: English-pretrained encoder transfer

**Usual approach:** 17 of 32 earlier cross-lingual studies fine-tune an encoder trained on English or external video (Appendix).

**State of the art:** 85.85% top-1 on LRW-AR (video plus lip landmarks, 2000 epochs, Sec. 5.1), 83.45% from video alone [[2]](#ref-2).

The authors limit their "first systematic" claim to two benchmarks (Sec. 1); English-to-Mandarin [[7]](#ref-7), English-to-Russian (LRW pretraining 54% against 49% from scratch) [[8]](#ref-8) and English-to-Japanese transfer, the last cited by the target as reference 13 (Sec. 2) yet called "intra-script" (Sec. 1), predate it (Appendix). The best learning-rate multiplier, 1.0× of base 10−4 (Table 7), is twice the 5×10−5 peak rate stated in Table 4 and Sec. 3.4. Verdict: standard.

### M12 Evaluation: a scratch baseline below earlier work on the same split

**Usual approach:** 24 of 30 earlier cross-lingual studies report no run spread (Appendix); neither does the paper, as its authors state (Sec. 5).

**State of the art:** Ma et al. (2022) report ten-run standard deviations [[7]](#ref-7); on LRW-AR a video-only network reaches 83.45% with no pretraining described [[2]](#ref-2).

The five systems of one earlier study reach 78.60% to 85.85% on the same split (Tables 3 and 7) [[2]](#ref-2), all above the 70.76% scratch model (Table 5); the transferred model trails four, by 0.08 to 6.08 points<!--calc-->, two of them landmark-free video networks (83.23%, 83.45%), so the gap to 85.85% is not what "isolates the cost of script-agnostic transfer" (Sec. 4.2). The within-pipeline 9.01-point gain stands; a gain over a well-trained scratch model is not shown. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Public corpora (LRS2 checkpoint, LRW-AR, LipBengal) | Public corpora | – | not applicable |
| M02 Training-only supervision | Labels transliterated to Latin by rule tables | Native-script labels or word classes; of 30 prior (27) | [[3]](#ref-3) [concurrent] 21.85% exact match, LipBengal | standard |
| M03 Training and adaptation | LRS2 Visual-CE encoder fine-tuned; freeze and LR sweeps | English-pretrained transfer; of 32 prior (17) | [[2]](#ref-2) 85.85% LRW-AR top-1 | standard |
| M04 Use-time action | Voiced speech video | Voiced speech video | – | standard |
| M05 Sensors | Grayscale lip crops, 135x280, 25 fps | Mouth crops | – | standard |
| M06 Processing and decoding | 3D CNN + ResNet-18, Efficient Conformer, CTC; word heads | 3D CNN front end with temporal back end | – | standard |
| M07 Lexicon and LM | No language model | None for isolated words | – | standard |
| M08 Output | One of 503 or 100 words, as Latin strings | Closed word list | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRW-AR 16k/2k/2k; LipBengal 90/30/30 speakers | Dataset labels and splits | – | standard |
| M12 Evaluation | One run each; scratch baseline 70.76% on LRW-AR | No spread; of 30 prior (24) | [[2]](#ref-2) 83.45% visual-only LRW-AR | standard |
| M13 Device and cost | 3.98 ms per clip, RTX 3060 | Rarely reported | – | standard |

## Where the claims outrun the evidence

- LipBengal's 363,150 (Table 1) counts phoneme utterances; the [concurrent] speaker-disjoint partition holds 72,910 word clips, 43,749 for training, about 87 per word [[3]](#ref-3)<!--calc-->, not "∼20" (Sec. 1).
- Top-10 gaps of 14.87 and 28.90 points are 74% and 53% of LRW-AR and LipBengal errors<!--calc-->, not "∼15–30%" (Sec. 4.5).
- Sec. 3.3 and Table 9 give retroflex stops their own digraphs and viseme group; Sec. 4.5 calls the contrast "inherently invisible".
- The authors equate the best LRW-AR row with the 100-epoch 1.0× run (Sec. 4.2), yet at 0.5× the 100-epoch run (22.58% WER, Table 7) beats the full protocol (22.98%, Table 6), and the best freezing setting reaches 70.81% top-1 (Sec. 4.3), level with scratch (70.76%, Table 5); the best rows also lose top-5 accuracy to plain frontend transfer on both datasets (91.49% against 92.34%, 60.42% against 61.56%, Table 5).

## What the field needs next

1. M12: transfer over an LRW-AR scratch baseline at the 83.45% level, with several seeds.
2. M02: native-script, Latin-character and word-class targets under one budget on one LipBengal speaker split.

## Questions for the authors

- Which epoch budget produced the 70.76% scratch row, and since the LRW-AR split is by sample [[2]](#ref-2), how many test clips come from speakers seen in training?
- Which learning rate produced 20.23%: 10−4 or 5×10−5?

## Appendix: literature search

Target first public 2026-12 (arXiv v1, 9 Dec 2026); prior means first public before 2026-06, [concurrent] 2026-06 to 2027-06; month from the arXiv id or earliest version, else year. One setting for all three topics: lip-reading, VSR and AVSR decoders with text output that share or transfer a model across languages, merged by real title.

- M02, romanized-and-automatic-label-supervision-multilingual-avsr (topic table, appended). Inclusion rule: the table's setting re-dated to this target, each prior study classified by the script of its target-language training labels; pinyin-named class lists count as word classes. Counts: slot-filled 31, keyword matches 95 unique studies at the table date; all 278 candidate entries keep their decisions and 112 added entries were decided (target references 13 and 18 included without source text, reference 22 excluded, LRW-AR and LipBengal studies excluded as single-language). Population: 32 prior, 1 [concurrent], 1 date unresolved. Native-script or word-class targets 27 of 30 prior with text; Roman or phonetic 3 (Luo et al. 2020, Tujia 2023, Zero-AVSR) of 4 keyword matches. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3).
- M03, cross-lingual-encoder-transfer-to-video-speech (topic table, appended). Inclusion rule: the same 32 prior studies, classified by initialisation of the target-language model. Counts: slot-filled 1,526, keyword matches 468 unique studies in the table; here 20 keyword matches over 30 texts, transfer from another language 17 of 32 after the design check, other designs 15; the two prior studies without source text are classified by the target's own account of them (Sec. 2), hence 32 here against 30 in M02 and M12. Read in full: [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7).
- M12, multilingual-lipreading-run-spread-and-baselines (topic table, appended). Inclusion rule: the same population classified by run spread or interval (spread over test subsets excluded), plus every earlier LRW-AR and LipBengal result. Counts: slot-filled 6,960, keyword matches 9 unique studies in the table; here 8 keyword matches, spread or interval 6 of 30, none 24. LRW-AR: one earlier study, five systems, 78.60% to 85.85%, too few papers for a behind verdict. Read in full: [[2]](#ref-2), [[7]](#ref-7).
- Same-group priors: none in the collection.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Karim, C. I., Bhattacharjee, A., Fahad, M. G. T., Khan, M. R., Rabbi, R., Mahee, M. N. I., et al. “A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration.” *arXiv preprint (cs.CV)*, 2026. arXiv:[2612.14327](https://arxiv.org/abs/2612.14327).
2. <a id="ref-2"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large-Vocabulary Arabic Lipreading.” *Technologies*, 2025, 13(1), 26. doi:[10.3390/technologies13010026](https://doi.org/10.3390/technologies13010026). arXiv:[2402.11520](https://arxiv.org/abs/2402.11520). [wiki: arxiv-2402.11520](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.11520/article.md)
3. <a id="ref-3"></a>Uddin, A. H., Arif, A. S. M. “The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-11207165/v1](https://doi.org/10.21203/rs.3.rs-11207165/v1). [concurrent] [wiki: rs-11207165-banglavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-11207165-banglavsr/article.md) [wiki: rs-11207165-bangla-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-11207165-bangla-vsr/article.md) [wiki: rsquare-11207165-banglavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rsquare-11207165-banglavsr/article.md) [wiki: doi-10.21203-rs.3.rs-11207165-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-11207165-v1/article.md) [wiki: doi-10.21203-rs.3.rs-11207165.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-11207165.v1/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/ICCV51701.2025.00630](https://doi.org/10.1109/ICCV51701.2025.00630). arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md) [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md)
5. <a id="ref-5"></a>Zhang, X., Gong, H., Dai, X., Yang, F., Liu, N., Liu, M. “Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019. doi:[10.1609/aaai.v33i01.33019211](https://doi.org/10.1609/aaai.v33i01.33019211). [wiki: doi-10.1609-aaai.v33i01.33019211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v33i01.33019211/article.md)
6. <a id="ref-6"></a>Sahed, M. T. R., Aronno, M. T. I., Nyeem, H., Wahed, M. A., Ahsan, T., Islam, R. R., et al. “LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures.” *Data in Brief*, 2025, 58, 111254. doi:[10.1016/j.dib.2024.111254](https://doi.org/10.1016/j.dib.2024.111254). [wiki: pmc-11750490-lipbengal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11750490-lipbengal/article.md) [wiki: doi-10.1016-j.dib.2024.111254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.dib.2024.111254/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
8. <a id="ref-8"></a>Egorov, E., Kostyumov, V., Konyk, M., Kolesnikov, S. “LRWR: Large-Scale Benchmark for Lip Reading in Russian language.” *arXiv preprint*, 2021. arXiv:[2109.06692](https://arxiv.org/abs/2109.06692). [wiki: arxiv-2109.06692](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.06692/article.md)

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
- [`components/M02/romanized-and-automatic-label-supervision-multilingual-avsr.csv`](../../components/M02/romanized-and-automatic-label-supervision-multilingual-avsr.csv): M02 topic "romanized-and-automatic-label-supervision-multilingual-avsr", every candidate paper with its decision (31 slot-filled, 95 pattern match, usual design in 23, 2 read in full)
- [`components/M03/cross-lingual-encoder-transfer-to-video-speech.csv`](../../components/M03/cross-lingual-encoder-transfer-to-video-speech.csv): M03 topic "cross-lingual-encoder-transfer-to-video-speech", every candidate paper with its decision (1526 slot-filled, 468 pattern match, usual design in 43, 1 read in full)
- [`components/M12/multilingual-lipreading-run-spread-and-baselines.csv`](../../components/M12/multilingual-lipreading-run-spread-and-baselines.csv): M12 topic "multilingual-lipreading-run-spread-and-baselines", every candidate paper with its decision (6960 slot-filled, 9 pattern match, usual design in 5, 1 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition](../attention-guided-audio-visual-fusion-model-for-noise-robust-speech-recognition/) (2026). Cannot be placed on any benchmark: the test corpus is unnamed. Read as LRS2, its 6.2% clean WER trails 4.2% (2021) and 1.4% (2024). Its two-way cross-attention fusion has earlier uses.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
