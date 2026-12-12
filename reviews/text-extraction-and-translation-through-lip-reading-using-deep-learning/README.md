# Text Extraction and Translation Through Lip Reading using Deep Learning

Sai Teja Krithik Putcha, Yelagandula Sai Venkata Rajam, K. Sugamya, Sushank Gopala. International Journal of Advanced Computer Science and Applications 15(6), 1569-1576, 2024. [doi:10.14569/IJACSA.2024.01506156](https://doi.org/10.14569/IJACSA.2024.01506156)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Not stated | Recorded speech video of known prompts or transcripts |  | ✕ Not reported (No training data are described.) |
| M02 Teacher signal | Transcripts implied; not stated | Text transcripts paired with video |  | ✕ Not reported |
| M03 Train / calibrate | Not stated; the Grid Corpus is named only for conventional methods (Sec. III) | Training on a public corpus with a standard split |  | ✕ Not reported |
| M04 Use-time act | Not stated whether speech is voiced or silent | Voiced speech recorded on video |  | ✕ Not reported |
| M05 Sensing | Video with lip region found by a CNN detector; audio integration claimed without detail | One camera, mouth region of interest |  | ● Standard (Audio integration asserted in Sec. V only.) |
| M06 Decoding | 3D CNN with RNN (Sec. V); sequence-to-sequence with attention (Sec. I) | 3D convolution front-end with recurrent back-end (LipNet family) |  | ● Standard (Layers, loss and output unit not given.) |
| M07 Runtime aids | Not stated | Language model or lexicon in decoding |  | ✕ Not reported |
| M08 Output | Transcript translated by a Transformer translation model; no language pair or translation output reported | Translation scored with BLEU against reference translations | 3 of 3 | ▼ Behind (No translation score reported; the cascade lost to end-to-end in MixSpeech and led it in the concurrent VSP-LLM.) |
| M09 Confirmation | None described | None |  | – Not applicable |
| M10 Correction | None described | None |  | – Not applicable |
| M11 Eval reference | Not stated | Corpus transcripts and reference translations |  | ✕ Not reported |
| M12 Evaluation | One accuracy figure, 75%, with no corpus, split, metric unit or language | Standard benchmark split and metric |  | ✕ Not reported (Undoes the Sec. I claim of beating the state of the art on a standard benchmark.) |
| M13 Hardware & limits | Real time claimed; processing time left as a placeholder | Offline evaluation, latency measured when real time is claimed |  | ✕ Not reported |

</details>

## Verdict

The paper has no shared measure: its one result, 75% accuracy for a 3D CNN and RNN lip reader (§V), names no corpus, split, vocabulary or unit, and sits below LipNet's 95.2% word accuracy on GRID sentences that its own Table I lists [[1]](#ref-1), [[2]](#ref-2); for the translation in its title the best prior result is 18.5 BLEU English to Spanish from lip video alone on AVMuST-TED [[3]](#ref-3), the [concurrent] VSP-LLM reaches 22.7 on MuAViC [[4]](#ref-4), and the paper reports no translation result. The one changed component, translating the lip-read transcript with a Transformer model, is behind: all 3 earlier systems that translate from lip or face video score translations against references (Appendix), and the paper scores none. Whether its cascade design costs accuracy is open: a cascade of the same kind fell 1.3 to 1.6 BLEU below an end-to-end AV-HuBERT model on AVMuST-TED [[3]](#ref-3) but led it on MuAViC [[4]](#ref-4). The main claim, that the system "surpasses the performance of existing state-of-the-art lip reading systems when tested on a standard benchmark dataset" (§I), is unsupported: no benchmark is named, and 75% is below 5 of the 8 accuracies in its own Table I<!--calc-->.

## Against the field, component by component

### M08 Output: lip-read text translated into another language

**Usual approach:** 3 of 3 earlier systems that translate from lip or face video report BLEU against reference translations (Appendix). MuAViC scores audio and audio-visual input [[5]](#ref-5); MixSpeech [[3]](#ref-3) and AV-TranSpeech [[6]](#ref-6) also score lip video alone. The paper passes recognised text to a Transformer translation model (§VI) and names no language pair, translation corpus or score.

**State of the art:** from lip video alone, MixSpeech (2023) reaches 18.5 BLEU English to Spanish on AVMuST-TED [[3]](#ref-3) and AV-TranSpeech (2023) 25.0 for speech output on LRS3-T [[6]](#ref-6); the [concurrent] VSP-LLM reaches 22.7 on MuAViC, a different corpus [[4]](#ref-4). The paper's distance from any of them is unknown.

Verdict: behind (best comparable work, [[3]](#ref-3), read), because the paper reports no translation score. Its design, a lip reader followed by Transformer translation, is the kind of cascade MixSpeech built as a baseline 15 months earlier<!--calc-->, with "a transformer-based machine translation model trained on the paired translated text corpus" (Sec. 4.3); there an end-to-end AV-HuBERT model beat it by 1.3 to 1.6 BLEU on all four pairs [[3]](#ref-3), while on MuAViC the cascade scored 22.4 BLEU English to Spanish against 21.7 end-to-end [[4]](#ref-4). The reference list cites none of the 3 earlier systems (Appendix), and the "state of the art" of §IV is a paper the authors call "hypothetical". The authors concede limited data for some languages (§V).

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
| M08 Output | Transcript translated by a Transformer translation model; no language pair or translation output reported | Translation scored with BLEU against reference translations (3) | [[3]](#ref-3) 18.5 BLEU En-Es, lip video only, AVMuST-TED; [concurrent] [[4]](#ref-4) 22.7 on MuAViC | behind |
| M09 Confirmation | None described | None | – | not applicable |
| M10 Correction | None described | None | – | not applicable |
| M11 Reference construction | Not stated | Corpus transcripts and reference translations | – | not reported |
| M12 Evaluation | One accuracy figure, 75%, with no corpus, split, metric unit or language | Standard benchmark split and metric | – | not reported |
| M13 Device and cost | Real time claimed; processing time left as a placeholder | Offline evaluation, latency measured when real time is claimed | – | not reported |

## Where the claims outrun the evidence

- **The headline.** 75% (§V) has no corpus, split, speaker count, vocabulary, language or accuracy unit. The claim of beating the state of the art on "a standard benchmark dataset" (§I) names no benchmark, and the paper's own Table I contradicts it: LipNet's 95.2% [[2]](#ref-2) and four other rows are higher.
- **Table I.** Its rows and the sentence before it reproduce Table 1 of LipNet [[2]](#ref-2), yet neither the table nor the reference list cites LipNet; the only entry naming it is a 2020 attack on LipNet (reference 11).
- **Robustness.** §V says the 75% holds under "diverse accents and variable lighting conditions"; no condition is varied, and the authors' own limitations concede that "non-standard lip movements can affect accuracy in challenging conditions" (§V).
- **Decoder.** §I describes a sequence-to-sequence model with attention, §V and §VI 3D CNNs and RNNs, with no layers, loss or output unit.
- **Audio, real time, deployment.** §V reports "a substantial enhancement in transcription accuracy" from audio with no number, a processing time of "[insert time metric]", and "successful real-world deployments in educational, communication, and accessibility settings" described nowhere.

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
- Design labels (prior, confirmed): translations scored against reference translations 3 of 3 [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6); lip video alone as input 2 of 3 [[3]](#ref-3), [[6]](#ref-6); end-to-end 3 of 3, with a lip-reading and translation cascade as a measured baseline in 1 [[3]](#ref-3).
- Usual design: translation scored with BLEU against reference translations, 3 of 3 (confirmed labels).
- Works the target cites: 25 references, none a translation system; all excluded.
- Papers read: [[3]](#ref-3) Sec. 1, Sec. 4.1, Sec. 4.3, Table 2; [[4]](#ref-4) [concurrent] Sec. 4.3.1, Table 2; [[6]](#ref-6) Fig. 1, Sec. 3.5, Table 2; [[5]](#ref-5) Tables 2-3; [[2]](#ref-2) Abstract, Table 1.
- State of the art: [[3]](#ref-3), 18.5 BLEU English to Spanish from lip video alone on AVMuST-TED (Table 2); [concurrent] [[4]](#ref-4), 22.7 on MuAViC (Table 2).
- Recall sample: 30 main-text keyword matches read at the matching passage: none translates.
- Known-item recall: 3 of 3 (MuAViC, MixSpeech, AV-TranSpeech).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Putcha, S. T. K., Rajam, Y. S. V., Sugamya, K., Gopala, S. “Text Extraction and Translation Through Lip Reading using Deep Learning.” *International Journal of Advanced Computer Science and Applications*, 2024, 15(6), 1569-1576. doi:[10.14569/IJACSA.2024.01506156](https://doi.org/10.14569/IJACSA.2024.01506156). Target; Vol. 15, No. 6, June 2024. [wiki: doi-10.14569-ijacsa.2024.01506156](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.14569-ijacsa.2024.01506156/article.md)
2. <a id="ref-2"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; source of the target's Table I; not in the target's reference list. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
3. <a id="ref-3"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689-15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). Prior; visual speech translation with a measured cascade baseline; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation) [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). [concurrent]; visual speech translation on MuAViC with cascade and end-to-end baselines. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
5. <a id="ref-5"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; audio-visual speech-to-text translation corpus and baselines; not cited by the target. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
6. <a id="ref-6"></a>Huang, R., Liu, H., Cheng, X., Ren, Y., Li, L., Ye, Z., et al. “AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 8590-8604. doi:[10.18653/v1/2023.acl-long.479](https://doi.org/10.18653/v1/2023.acl-long.479). arXiv:[2305.15403](https://arxiv.org/abs/2305.15403). Prior; visual-only and audio-visual speech-to-speech translation; not cited by the target. [wiki: arxiv-2305.15403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.15403/article.md)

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
- [`components/M08/lip-video-speech-translation.csv`](../../components/M08/lip-video-speech-translation.csv): M08 topic "lip-video-speech-translation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
