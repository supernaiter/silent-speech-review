# Text Extraction and Translation Through Lip Reading using Deep Learning

Sai Teja Krithik Putcha, Yelagandula Sai Venkata Rajam, K. Sugamya, Sushank Gopala. International Journal of Advanced Computer Science and Applications 15(6), 1569-1576, 2024. [doi:10.14569/IJACSA.2024.01506156](https://doi.org/10.14569/IJACSA.2024.01506156)

## Verdict

The paper has no shared measure: its one result, 75% accuracy for a 3D CNN and RNN lip reader (§V), names no corpus, split, vocabulary or unit, so it ranks against nothing, and it sits below the 95.2% sentence-level GRID accuracy of LipNet that the paper's own Table I lists [[1]](#ref-1), [[2]](#ref-2); for the translation task in its title the best prior result is 18.5 BLEU from lip video alone, English to Spanish on AVMuST-TED [[3]](#ref-3), and the paper reports no translation result. The one changed component, translating the lip-read transcript with a Transformer translation model, is behind: all 3 earlier systems that translate from lip or face video score their translations against reference translations (Appendix), and the best of them measured exactly this cascade and found it 1.3 to 1.6 BLEU worse than an end-to-end model [[3]](#ref-3). The decoder is the LipNet family [[2]](#ref-2) and is described in too little detail to check. The main claim, that the system "surpasses the performance of existing state-of-the-art lip reading systems when tested on a standard benchmark dataset" (§I), is unsupported: no benchmark is named, and 75% is below 5 of the 8 accuracies in its own Table I<!--calc-->. Audio integration, real time and deployments are asserted in §V without a number.

## Against the field, component by component

### M08 Output: lip-read text translated into another language

**Usual approach:** systems that translate from lip or face video train and score the translation on a corpus with reference translations: 3 of 3 earlier systems report BLEU (Appendix). MuAViC scores audio and audio-visual input [[4]](#ref-4); MixSpeech [[3]](#ref-3) and AV-TranSpeech [[5]](#ref-5) also score lip video alone. The paper passes recognised text to a Transformer translation model (§VI) and names no language pair, translation corpus or score.

**State of the art:** for text output from lip video alone, MixSpeech (2023) reaches 18.5 BLEU English to Spanish on the AVMuST-TED test set, against 12.7 BLEU for a cascade of a lip reader and a Transformer translation model [[3]](#ref-3); for speech output, AV-TranSpeech (2023) reaches 25.0 BLEU English to Spanish from lip video on LRS3-T [[5]](#ref-5). The paper reports no translation result, so its distance from either is unknown.

Verdict: behind (best comparable work, [[3]](#ref-3), read). The design the paper proposes is the cascade MixSpeech built as its baseline 15 months earlier<!--calc-->, a lip reader followed by "a transformer-based machine translation model trained on the paired translated text corpus" (Sec. 4.3), and the end-to-end model beat it by 1.3 to 1.6 BLEU on all four language pairs [[3]](#ref-3). The reference list cites none of the 3 earlier translation systems (Appendix), and the "state of the art" of §IV is a paper the authors themselves call "hypothetical". The authors concede that limited data for some languages and accents limits adaptability (§V); the paper gives no language for which it has data.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Not stated | Recorded speech video of known prompts or transcripts | – | not reported |
| M02 Training-only supervision | Transcripts implied; not stated | Text transcripts paired with video | – | not reported |
| M03 Training and adaptation | Not stated; the Grid Corpus is named only for conventional methods (Sec. III) | Training on a public corpus with a standard split | – | not reported |
| M04 Use-time action | Not stated whether speech is voiced or silent | Voiced speech recorded on video | – | not reported |
| M05 Sensors | Video with lip region found by a CNN detector; audio integration claimed without detail | One camera, mouth region of interest | – | standard |
| M06 Processing and decoding | 3D CNN with RNN (Sec. V); sequence-to-sequence with attention (Sec. I) | 3D convolution front-end with recurrent back-end (LipNet family) | – | standard |
| M07 Lexicon and LM | Not stated | Language model or lexicon in decoding | – | not reported |
| M08 Output | Transcript translated by a Transformer translation model; no language pair or translation output reported | Translation scored with BLEU against reference translations (3) | [[3]](#ref-3) 18.5 BLEU En-Es, lip video only, AVMuST-TED | behind |
| M09 Confirmation | None described | None | – | not applicable |
| M10 Correction | None described | None | – | not applicable |
| M11 Reference construction | Not stated | Corpus transcripts and reference translations | – | not reported |
| M12 Evaluation | One accuracy figure, 75%, with no corpus, split, metric unit or language | Standard benchmark split and metric | – | not reported |
| M13 Device and cost | Real time claimed; processing time left as a placeholder | Offline evaluation, latency measured when real time is claimed | – | not reported |

## Where the claims outrun the evidence

- **The headline.** 75% (§V) has no corpus, split, speaker count, vocabulary, language or accuracy unit. The claim of beating the state of the art on "a standard benchmark dataset" (§I) names no benchmark, and against the paper's own Table I it fails: LipNet's 95.2% on GRID sentences [[2]](#ref-2) and four other rows are higher.
- **Table I.** Its rows and the sentence that precedes it reproduce Table 1 of LipNet [[2]](#ref-2), including the GRID row for LipNet itself, yet LipNet is not in the reference list. The table is the state of 2016, presented eight years later as the overview of the field.
- **Robustness.** §V says the 75% holds under "diverse accents and variable lighting conditions"; no condition is varied, and the authors' own limitations concede that lighting, accents and "non-standard lip movements can affect accuracy in challenging conditions" (§V).
- **Audio.** §V reports "a substantial enhancement in transcription accuracy" from audio, with no audio-visual model and no number.
- **Decoder.** §I describes a sequence-to-sequence model with attention, §V and §VI 3D CNNs and RNNs, with no layers, loss or output unit.
- **Real time and deployment.** The processing time reads "[insert time metric]" (§V), and the "successful real-world deployments in educational, communication, and accessibility settings" (§V) are not described anywhere.

## What the field needs next

- M08: translation from lip video scored with BLEU on a corpus with reference translations, cascade against end-to-end on the same split, as in [[3]](#ref-3).
- M12: lip-reading results on a named public benchmark with its standard split and metric, so that a claim of state of the art can be tested.

## Questions for the authors

- On which corpus, split, vocabulary and language was the 75% measured, and is it word, character or sentence accuracy?
- Which source and target languages does the translation stage handle, on what parallel text was it trained, and what is its BLEU?
- How is audio combined with the lip features, and what is the accuracy with and without it?
- Where, and with how many users, were the deployments of §V carried out?

## Appendix: literature search

**M08 lip-video-speech-translation.** Inclusion rule: decoders that take lip or face video (alone or with audio) and output text or speech in a language other than the one spoken, first public before 2023-12, from the collection and from the works the target cites; each labelled by input, design (cascade or end-to-end) and whether translations are scored against reference translations. Monolingual lip reading or audio-visual recognition, multilingual recognition without translation, audio- or text-driven dubbing and talking-face generation, sign-language translation, surveys and datasets without a translation model excluded; versions merged by title.

- Window: prior before 2023-12; [concurrent] 2023-12 to 2024-12; [later] after 2024-12.
- Counts (unique studies): 3,268 slot-filled; 48 keyword matches on a camera record mentioning translation; 44 further records matched only by the visual speech translation terms in the main text.
- Population: 103 candidate records; 3 prior systems, 6 [concurrent] and 3 [later] included; 91 records excluded (versions merged, the target, recognisers, perception, synthesis, surveys, sign-language and audio-only translation).
- Design labels (prior, confirmed): translations scored against reference translations 3 of 3 [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5); lip video alone as input 2 of 3 [[3]](#ref-3), [[5]](#ref-5); end-to-end 3 of 3, with a lip-reading and translation cascade as a measured baseline in 1 [[3]](#ref-3).
- Usual design: translation scored with BLEU against reference translations, 3 of 3 (confirmed labels).
- Works the target cites: 25 references, none a translation system; all excluded.
- Papers read: [[3]](#ref-3) Sec. 1, Sec. 4.1, Sec. 4.3, Table 2; [[5]](#ref-5) Fig. 1, Sec. 3.5, Table 2; [[4]](#ref-4) Tables 2-3; [[2]](#ref-2) Abstract, Table 1.
- State of the art: [[3]](#ref-3), 18.5 BLEU English to Spanish from lip video alone on AVMuST-TED (Table 2).
- Recall sample: 30 main-text keyword matches read at the matching passage: none translates.
- Known-item recall: 3 of 3 (MuAViC, MixSpeech, AV-TranSpeech).

## References

Numbered by first citation. BibTeX in the same order and keys: [text-extraction-and-translation-through-lip-reading-using-deep-learning.bib](text-extraction-and-translation-through-lip-reading-using-deep-learning.bib).

1. <a id="ref-1"></a>Putcha, S. T. K., Rajam, Y. S. V., Sugamya, K., Gopala, S. “Text Extraction and Translation Through Lip Reading using Deep Learning.” *International Journal of Advanced Computer Science and Applications*, 2024, 15(6), 1569-1576. doi:[10.14569/IJACSA.2024.01506156](https://doi.org/10.14569/IJACSA.2024.01506156). Target; Vol. 15, No. 6, June 2024. [wiki: doi-10.14569-ijacsa.2024.01506156](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.14569-ijacsa.2024.01506156/article.md)
2. <a id="ref-2"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; source of the target's Table I; not in the target's reference list. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
3. <a id="ref-3"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689-15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). Prior; visual speech translation with a measured cascade baseline; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation) [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
4. <a id="ref-4"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; audio-visual speech-to-text translation corpus and baselines; not cited by the target. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
5. <a id="ref-5"></a>Huang, R., Liu, H., Cheng, X., Ren, Y., Li, L., Ye, Z., et al. “AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation.” *arXiv preprint*, 2023. arXiv:[2305.15403](https://arxiv.org/abs/2305.15403). Prior; visual-only and audio-visual speech-to-speech translation; not cited by the target. [wiki: arxiv-2305.15403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.15403/article.md)
