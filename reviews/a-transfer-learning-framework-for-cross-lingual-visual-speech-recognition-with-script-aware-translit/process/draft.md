# A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration

Chowdhury Isfatul Karim, Animesh Bhattacharjee, Md Golam Tawhid Fahad, Md Rafid Khan, Rawhatur Rabbi, Md Nafiz Ishtiaque Mahee, Aniqua Nusrat Zereen. arXiv preprint, 2026. [arXiv:2612.14327](https://arxiv.org/abs/2612.14327)

## Verdict

On LRW-AR the headline 79.77% top-1 word accuracy of the paper [[1]](#ref-1) was below the best earlier result on the same split, 85.85% (83.45% from video alone) [[2]](#ref-2), and still is; on LipBengal its 45.83% has no shared measure, the [concurrent] native-script model scoring 21.85% exact match with unrestricted output [[3]](#ref-3). Both changed components are standard: Latin transliteration of labels (M02) follows the Roman-text targets Zero-AVSR used for Arabic [[4]](#ref-4), and English-pretrained transfer (M03) is the design of 17 of 32 earlier cross-lingual lip-reading studies (Appendix). The evaluation (M12) is behind: the from-scratch LRW-AR baseline, 70.76%, sits below all five earlier systems on that split, so the 9.01-point transfer gain starts from a level the field had passed without transfer. The 35.23-point transliteration gain starts from a native-script run at 100.18% WER, a failed run rather than a property of Bengali script.

## Against the field, component by component

### M02 Training targets: Latin transliteration of Bengali and Arabic labels

**Usual approach:** 27 of 30 earlier cross-lingual lip-reading studies train on native-script labels or word classes; 3 use a shared Roman or phonetic alphabet (Appendix).

**State of the art:** on LipBengal's speaker-disjoint split the [concurrent] native-script character model reaches 21.85 ± 1.45% exact match over five seeds, unrestricted output, no pretraining [[3]](#ref-3); Zero-AVSR (2025) trains Arabic on Roman text (81.4% WER, MuAViC sentences, audio-visual, Table 2) [[4]](#ref-4).

Pinyin has served Mandarin lip reading since 2019 [[5]](#ref-5). The evidence for transliteration is one pair of 100-epoch runs, 100.18% to 64.95% WER (Table 2). The authors blame a grapheme inventory that "exceeds practical CTC vocabulary sizes" (Sec. 3.3), yet the inventory is small: up to 73 classes in the dataset's CTC baseline, which reached 84.6% on a random split [[6]](#ref-6), and 58 units in the [concurrent] model, against about 30 Latin symbols here; Ma et al. decode Chinese characters on CMLR at 9.1 ± 0.05% CER [[7]](#ref-7). Verdict: standard.

### M03 Training and adaptation: English-pretrained encoder transfer

**Usual approach:** 17 of 32 earlier cross-lingual studies fine-tune an encoder trained on English or external video (Appendix); LRWR compared LRW-pretrained and from-scratch networks on Russian words, 54% against 49% (Table 2) [[8]](#ref-8).

**State of the art:** 85.85% top-1 on LRW-AR (Daou et al., 2025, video plus lip landmarks), 83.45% from video alone [[2]](#ref-2).

The claim of "The first systematic visual-only transfer study (to our knowledge) from an English-pretrained encoder to two typologically distinct non-Latin scripts" (Sec. 1) holds only for this benchmark pair; English-to-Mandarin [[7]](#ref-7) and English-to-Russian transfer [[8]](#ref-8) predate it (Appendix). The learning-rate result is solid: 20.13- and 15.80-point WER swings (Table 7) dwarf the 1.45-point seed spread on LipBengal [[3]](#ref-3). Verdict: standard.

### M12 Evaluation: a scratch baseline below earlier work on the same split

**Usual approach:** 24 of 30 earlier cross-lingual studies report no run spread (Appendix); neither does the paper, as its authors state (Sec. 5).

**State of the art:** Ma et al. (2022) report ten-run standard deviations [[7]](#ref-7); on LRW-AR the best earlier video-only network reaches 83.45%, with no pretraining described (Sec. 5.1) [[2]](#ref-2).

The paper's scratch model reaches 70.76% (Table 5); networks after Petridis et al., Zhao et al., Ma et al. and Daou et al. reach 78.60% to 85.85% on the same split (Table 3) [[2]](#ref-2). Five earlier systems, from four earlier designs, exceed this baseline; the strongest is the yardstick. The transferred model still trails three of them by 3.46 to 6.08 points, so the gap to 85.85% does not "isolate the cost of script-agnostic transfer" (Sec. 4.2). Verdict: behind, against the best comparable work.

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
| M12 Evaluation | Single runs; scratch baseline 70.76% on LRW-AR | No spread; of 30 prior (24) | [[2]](#ref-2) 83.45% visual-only LRW-AR | behind |
| M13 Device and cost | 3.98 ms per clip, RTX 3060 | Rarely reported | – | standard |

## Where the claims outrun the evidence

- LipBengal's 363,150 (Table 1) counts phoneme utterances; at 488 words per speaker [[6]](#ref-6) the corpus holds about 73,200 word clips, about 87 training clips per word from the [concurrent] split [[3]](#ref-3)<!--calc-->, not "∼20" (Sec. 1).
- The 14.87- and 28.90-point top-10 gaps are 74% and 53% of errors on LRW-AR and LipBengal<!--calc-->, not "∼15–30%" (Sec. 4.5); isolated words give a language model no context beyond word frequency.
- Sec. 3.3 gives retroflex stops their own digraphs for lip shape; Sec. 4.5 calls the contrast "inherently invisible".
- The best LRW-AR row (20.23%, 600-epoch protocol) equals the 100-epoch learning-rate row (Table 7, Sec. 4.1).

## What the field needs next

1. M12: an LRW-AR scratch baseline at the 83.45% level, then transfer over it, with several seeds.
2. M02: native-script characters, Latin characters and word-class heads under one budget on LipBengal's speaker-disjoint split.
3. M03: sentence-level Arabic (MuAViC), where transliteration changes the output space.

## Questions for the authors

- Does top-1 come from the word-classification head or a CTC decode matched to the lexicon?
- Do LRW-AR test speakers appear in training?
- Why does the full-protocol best equal the 100-epoch learning-rate row?

## Appendix: literature search

Target first public 2026-12 (arXiv v1, 9 Dec 2026); prior means first public before 2026-06, [concurrent] 2026-06 to 2027-06; month from the arXiv id or earliest version, else year. One setting for all three topics: lip-reading, VSR and AVSR decoders with text output that share or transfer a model across languages, merged by real title.

- M02, romanized-and-automatic-label-supervision-multilingual-avsr (topic table, appended). Inclusion rule: the table's setting re-dated to this target, each prior study classified by the script of its target-language training labels; pinyin-named class lists count as word classes. Counts: slot-filled 31, keyword matches 95 unique studies at the table date; all 278 candidate entries keep their decisions and 112 added entries were decided (target references 13 and 18 included without source text, reference 22 excluded, LRW-AR and LipBengal studies excluded as single-language). Population: 32 prior, 1 [concurrent], 1 date unresolved. Native-script or word-class targets 27 of 30 prior with text; Roman or phonetic 3 (Luo et al. 2020, Tujia 2023, Zero-AVSR) of 4 keyword matches. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3).
- M03, cross-lingual-encoder-transfer-to-video-speech (topic table, appended). Inclusion rule: the same 32 prior studies, classified by initialisation of the target-language model. Counts: slot-filled 1,526, keyword matches 468 unique studies in the table; here 20 keyword matches over 30 texts, transfer from another language 17 of 32 after the design check, other designs 15. Read in full: [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7).
- M12, multilingual-lipreading-run-spread-and-baselines (topic table, appended). Inclusion rule: the same population classified by run spread or interval (spread over test subsets excluded), plus every earlier LRW-AR and LipBengal result. Counts: slot-filled 6,960, keyword matches 9 unique studies in the table; here 8 keyword matches, spread or interval 6 of 30, none 24. LRW-AR: one earlier study, five systems, 78.60% to 85.85%. Read in full: [[2]](#ref-2), [[7]](#ref-7).
- Same-group priors: none in the collection.

## References

Numbered by first citation. BibTeX in the same order and keys: [a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit.bib](a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit.bib).

1. <a id="ref-1"></a>Karim, C. I., Bhattacharjee, A., Fahad, M. G. T., Khan, M. R., Rabbi, R., Mahee, M. N. I., et al. “A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration.” *arXiv preprint (cs.CV)*, 2026. arXiv:[2612.14327](https://arxiv.org/abs/2612.14327).
2. <a id="ref-2"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large-Vocabulary Arabic Lipreading.” *Technologies*, 2025, 13(1), 26. doi:[10.3390/technologies13010026](https://doi.org/10.3390/technologies13010026). arXiv:[2402.11520](https://arxiv.org/abs/2402.11520). [wiki: arxiv-2402.11520](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.11520/article.md)
3. <a id="ref-3"></a>Uddin, A. H., Arif, A. S. M. “The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-11207165/v1](https://doi.org/10.21203/rs.3.rs-11207165/v1). [concurrent] [wiki: rs-11207165-banglavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-11207165-banglavsr/article.md) [wiki: rs-11207165-bangla-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-11207165-bangla-vsr/article.md) [wiki: rsquare-11207165-banglavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rsquare-11207165-banglavsr/article.md) [wiki: doi-10.21203-rs.3.rs-11207165-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-11207165-v1/article.md) [wiki: doi-10.21203-rs.3.rs-11207165.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-11207165.v1/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/ICCV51701.2025.00630](https://doi.org/10.1109/ICCV51701.2025.00630). arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md) [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md)
5. <a id="ref-5"></a>Zhang, X., Gong, H., Dai, X., Yang, F., Liu, N., Liu, M. “Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019. doi:[10.1609/aaai.v33i01.33019211](https://doi.org/10.1609/aaai.v33i01.33019211). [wiki: doi-10.1609-aaai.v33i01.33019211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v33i01.33019211/article.md)
6. <a id="ref-6"></a>Sahed, M. T. R., Aronno, M. T. I., Nyeem, H., Wahed, M. A., Ahsan, T., Islam, R. R., et al. “LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures.” *Data in Brief*, 2025, 58, 111254. doi:[10.1016/j.dib.2024.111254](https://doi.org/10.1016/j.dib.2024.111254). [wiki: pmc-11750490-lipbengal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11750490-lipbengal/article.md) [wiki: doi-10.1016-j.dib.2024.111254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.dib.2024.111254/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
8. <a id="ref-8"></a>Egorov, E., Kostyumov, V., Konyk, M., Kolesnikov, S. “LRWR: Large-Scale Benchmark for Lip Reading in Russian language.” *arXiv preprint*, 2021. arXiv:[2109.06692](https://arxiv.org/abs/2109.06692). [wiki: arxiv-2109.06692](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.06692/article.md)
