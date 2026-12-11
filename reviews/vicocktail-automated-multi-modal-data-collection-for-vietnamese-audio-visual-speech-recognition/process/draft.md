# ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition

Thai-Binh Nguyen, Thi Van Nguyen, Quoc Truong Do, Chi Mai Luong. Interspeech 2025; arXiv June 2025. DOI: [10.21437/Interspeech.2025-1559](https://doi.org/10.21437/Interspeech.2025-1559); arXiv: [2506.04635](https://arxiv.org/abs/2506.04635)

## Verdict

No earlier audio-visual recognizer had been scored on Vietnamese (Appendix), so the paper's 9.40% WER on clean speech, 12.78% averaged over nine cocktail-party conditions and 18.39% in the worst one [[1]](#ref-1) opened the measure, and no later system in the Appendix reports on this test set. The corpus is ahead as the first Vietnamese sentence-level audio-visual training and test set. Everything used to build it is standard: the collection chain, the ASR-generated labels and the English-pretrained initialisation follow 2023-2024 work, ViSpeR above all [[2]](#ref-2), which the paper does not cite. The robustness claim holds but is shown against the wrong baselines: A1 and A2 got no interfering-speech training, the audio-visual models trained on the test-time simulation (Sec. 3.1). Against the paper's own audio-only model from the same setup the gain survives, 57.67% against 18.39% in the worst condition (Table 2).

## Against the field, component by component

### M01 Corpus: Vietnamese audio-visual speech

**Usual approach:** non-English audio-visual training sets come from TED talks or YouTube in widely spoken languages, 9 in MuAViC [[3]](#ref-3) and four in ViSpeR [[2]](#ref-2); none of the 28 earlier cross-language decoders (Appendix) covers Vietnamese.

**State of the art:** this corpus (2025), 269 h of training video and a 2 h, 36-speaker test set with manual transcripts (Table 1); Zero-AVSR (2025) added 32.9 h of automatically labelled Vietnamese video for training only [[4]](#ref-4) [concurrent].

Ahead as a first demonstration, with a test set others can score on: "the first-ever A VSR dataset for Vietnamese" (Sec. 1) holds against prior work (Appendix), MARC being [concurrent]. The pipeline is not new: shot detection, face tracking, SyncNet with active speaker detection and ASR transcripts (Sec. 2.1) are ViSpeR's chain, released with its data a year earlier [[2]](#ref-2), although the paper says such a solution "is still lacking" (Sec. 1).

### M02 Training labels: ASR transcripts of unlabelled video

**Usual approach:** 24 of the 27 earlier cross-language decoders with source text train on human transcripts, word classes or synthetic data; 3 use ASR transcripts of unlabelled video [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2) (Appendix).

**State of the art:** Burchi et al. (2024) add Whisper transcripts of VoxCeleb2 and AVSpeech and bring German audio-visual WER on MuAViC from 46.8% to 23.6% [[6]](#ref-6).

Standard. Yeo et al. report 7% to 12% labeller WER against human transcripts [[5]](#ref-5); this paper gives none (Sec. 2.1), its labeller's 7.53% on the clean test (Table 2) being the only proxy. Since the audio-visual models learn the labeller's output, AV1's 9.40% on clean speech fits a ceiling set by the labeller<!--calc-->.

### M03 Initialisation: English against multilingual checkpoints

**Usual approach:** 15 of the 28 earlier cross-language decoders start from an encoder trained on another language, mostly English (Appendix); fine-tuning the English AV-HuBERT on a new language is MuAViC's recipe [[3]](#ref-3), applied to German and French audio-visual recognition by Li et al. [[7]](#ref-7).

**State of the art:** Zinonos et al. (2023), with equal pretraining hours, found multilingual better than English-only pretraining in every non-English language (Mandarin CER 15.9% against 16.2%) [[8]](#ref-8).

Standard. The paper ranks English initialisation first, 9.40% against 14.28% WER (Table 2), but its two MuAViC checkpoints share one English self-supervised model and differ in fine-tuning data, 436 h of English against 708 h in eight other languages (Sec. 3.2). That compares two checkpoints, not English with multilingual knowledge, and does not overturn Zinonos et al. The authors themselves offer their explanation of the AV-HuBERT advantage only as "may contribute" (Sec. 4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 269 h of Vietnamese YouTube video; 2 h speaker-disjoint test set | Corpora in languages other than Vietnamese (28) | – | ahead |
| M02 Training-only supervision | Vietnamese wav2vec2 ASR transcripts | Human target-language transcripts (24) | German AV WER on MuAViC 46.8% to 23.6% with Whisper transcripts added [[6]](#ref-6) | standard |
| M03 Training and adaptation | English or multilingual checkpoints, fine-tuned | Encoder pretrained on another language, then fine-tuned (15) | Multilingual 15.9% vs English-only 16.2% CER, CMLR [[8]](#ref-8) | standard |
| M04 Use-time action | Overt speech, offline | Overt speech, offline | – | standard |
| M05 Sensors | 16 kHz audio and 96x96 mouth crops | Single-channel audio with mouth-region video | – | standard |
| M06 Processing and decoding | AV-HuBERT or Conformer, CTC/attention | Pretrained audio-visual encoder with CTC/attention | – | standard |
| M07 Lexicon and LM | No language model reported | No external language model | – | standard |
| M08 Output | Vietnamese subword text (2,057 units) | Subword text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Manual transcripts, held-out speakers, simulated interferers | Human transcripts of held-out speakers | – | standard |
| M12 Evaluation | WER over nine noise conditions; one run each | One WER per system on a fixed test set | – | standard |
| M13 Device and cost | No compute or latency figures | No cost figures | – | standard |

## Where the claims outrun the evidence

- "Significantly outperform it in noisy conditions" (Sec. 1): the audio-visual models train with up to two interferers at −5 to 10 dB and are tested with the same simulation, interferers drawn from the test set (Sec. 3.1); A1 and A2 get no such training. The fair contrast, A3 against AV1, is 57.67% against 18.39% at −5 dB with two interferers and 12.55% against 9.40% clean.
- "Can match a strong ASR baseline on clean audio" (Sec. 1): 9.40% against 7.53% is 25% higher relative<!--calc-->, and that baseline produced the training labels.
- Visual-only models "surpass almost all audio-only models in noisy environments" (Sec. 4): V1 (41.34%) beats A1 only at −5 dB; at 0 dB A1 gives 24.48% and 27.41% (Table 2).
- A3 is not monotonic: with one interferer, 32.46% at 0 dB, 42.26% at 5 dB, 38.78% at 10 dB (Table 2).
- Table 1 gives 2375 training speakers, Sec. 3.1 "approximately 2475".

## What the field needs next

- M12: audio-only baselines trained on the same interfering speech.
- M02: the labeller's WER on a human-transcribed training sample.
- M03: English against multilingual checkpoints matched in hours and recipe.

## Questions for the authors

- What is the labeller's WER on human transcripts of training videos, and does its training data overlap the test videos?
- Why is A3 worse at 5 dB than at 0 dB?
- Are there 2375 or 2475 training speakers, and do training and test share YouTube channels?

## Appendix: literature search

Target first public 2025-06 (arXiv v1, 5 Jun 2025; Interspeech 2025, same text). Prior means first public before 2024-12, [concurrent] 2024-12 to 2025-12, [later] after; month from the arXiv id or earliest version. One setting for M02 and M03: lip-reading, VSR and AVSR decoders with text output whose own experiments share or transfer a model across two or more languages, merged by real title. Population: 28 prior, 4 [concurrent], 2 [later]; every candidate entry of the topic tables keeps its decision. Target references in the population: AV-HuBERT and MuAViC; the other cited decoders are English-only, and the cited corpora are single-language. Same-group priors: none.

- M01, vietnamese-audio-visual-speech-recognition. Inclusion rule: lip-reading, VSR and AVSR decoders with text output trained or tested on Vietnamese speech (whole-collection keyword search for "Vietnamese" in source text and "vietnam" in the study records), plus the language coverage of the 28 prior cross-language decoders. Excluded: datasets without a decoder, perception, prosody, articulatory and sign-language studies. Counts: slot-filled 3,882 unique studies; keyword matches 11 unique studies in the study records and 29 further source texts, every one decided. Earlier Vietnamese decoders: 0; earlier cross-language decoders covering Vietnamese: 0 of 28. [concurrent]: Zero-AVSR (MARC, 32.9 h Vietnamese, training only); a Vietnamese word-level lip-reading dataset record (2025-07) without a decoder is excluded. [later]: AVSRBench cites the target without results on its test set [[9]](#ref-9). Read: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4).
- M02, romanized-and-automatic-label-supervision-multilingual-avsr (topic table, appended). Inclusion rule: the setting above, each prior study classified by the source of its target-language training transcripts. Counts: slot-filled 31, keyword matches 95 unique studies at the table date. ASR transcripts of unlabelled video 3 of 27 prior studies with source text; human transcripts, word classes or synthetic data 24; 1 without source text left unclassified. Read: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6).
- M03, cross-lingual-encoder-transfer-to-video-speech (topic table, appended). Inclusion rule: the same 28 prior studies, classified by initialisation of the target-language model. Counts: slot-filled 1,526, keyword matches 468 unique studies in the table. Transfer from another language 15 of 28, of which 4 are audio-visual (the one study without source text is classified as in the topic table, hence 28 here against 27 in M02); English-only against multilingual initialisation compared in 1 (Zinonos et al.). Read: [[3]](#ref-3), [[8]](#ref-8), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [vicocktail-automated-multi-modal-data-collection-for-vietnamese-audio-visual-speech-recognition.bib](vicocktail-automated-multi-modal-data-collection-for-vietnamese-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Nguyen, T., Nguyen, T. V., Do, Q. T., Luong, C. M. “ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-1559](https://doi.org/10.21437/Interspeech.2025-1559). arXiv:[2506.04635](https://arxiv.org/abs/2506.04635). [wiki: arxiv-2506.04635](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.04635/article.md) [wiki: arxiv-2506.04635-vicocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.04635-vicocktail/article.md) [wiki: isca-nguyen25d-vicocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25d-vicocktail/article.md) [wiki: isca-nguyen25d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25d_interspeech/article.md)
2. <a id="ref-2"></a>Narayan, S., Djilali, Y. A. D., Singh, A., Le Bihan, E., Hacid, H. “ViSpeR: Multilingual Audio-Visual Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2406.00038](https://arxiv.org/abs/2406.00038). [wiki: arxiv-2406.00038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.00038/article.md)
3. <a id="ref-3"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *ICCV 2025*, 2025. arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md) [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper.” *ICASSP 2024*, 2024. arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
6. <a id="ref-6"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *arXiv preprint*, 2024. arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
7. <a id="ref-7"></a>Li, Z., Blumenberg, P., Liu, J., Graave, T., Lohrenz, T., Kunzmann, S., et al. “Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-503](https://doi.org/10.21437/Interspeech.2024-503). [wiki: in24-interleaved-av](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-interleaved-av/article.md) [wiki: isca-li24i_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24i_interspeech/article.md) [wiki: isca-li24i-interleavedav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24i-interleavedav/article.md)
8. <a id="ref-8"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
9. <a id="ref-9"></a>Jain, R., Harte, N. “AVSRBench: A Multi-Condition AVSR Benchmark.” *arXiv preprint*, 2026. arXiv:[2609.10366](https://arxiv.org/abs/2609.10366). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/avsrbench-a-multi-condition-avsr-benchmark) [wiki: arxiv-2609.10366-avsrbench](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.10366-avsrbench/article.md)
