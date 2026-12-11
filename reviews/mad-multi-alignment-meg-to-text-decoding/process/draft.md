# MAD: Multi-Alignment MEG-to-Text Decoding

Yang Y, Jo H, Duan Y, Zhang Q, Zhou J, Hu X, Lee WH, Xu R, Xiong H. arXiv preprint, 2024. [arXiv:2406.01512](https://arxiv.org/abs/2406.01512)

## Verdict

When it appeared in June 2024, MAD [[1]](#ref-1) was the first decoder to generate text from listened MEG on held-out stories without word timings (Appendix), reporting 10.44 BLEU-1 (v1 Abstract); the current version reports 6.86 against 5.86 for random test sentences (Table 2), and the best result on that split today is 0.18 BLEU for a [later] word-level decoder that uses word onsets, against 0.07 for MAD and 0.04 for random selection [[2]](#ref-2). The changed component, the training target (M02), is ahead by design: none of the 4 earlier listened-speech text decoders trains on targets derived from the heard audio (Appendix), and the ablation places the gain on alignment to Whisper encoder states (6.42 BLEU-1 alone against 1.48 for the Mel target alone, Table 4). The headline does not support "significantly outperforming" (Abstract): MAD leads random sentences by 1.00 BLEU-1 point<!--calc-->, trails them on ROUGE-1, BERTScore and CER (Table 2), and its BLEU-1 has been reported as 10.44, 6.94 and 6.86 with the other cells unchanged (v1 Table 2; [[3]](#ref-3), Table 3). The claim that speech alignment beats text alignment (Sec. 1) lacks a text-only row on the same trainable module (Table 4).

## Against the field, component by component

### M02 Training-only supervision: speech-derived alignment targets

**Usual approach:** Three of the 4 earlier decoders that generate language from listened scalp EEG or MEG train on text labels only [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); the fourth aligns MEG contrastively to language-model word embeddings and decodes with word timings given [[7]](#ref-7) (Appendix). MAD aligns a brain module to the Mel spectrogram of the heard audio (CLIP loss) and to Whisper's encoder states for it (MMD loss), and its best model drops the text loss (Sec. 3.2, Table 4).

**State of the art:** On the same split, the group's [concurrent] NeuGPT (2024) reports 12.92 BLEU-1 and lists MAD at 6.94 [[3]](#ref-3); the [later] decoder of Jayalath et al. (2025) reaches 0.18 BLEU against 0.07 for MAD [[2]](#ref-2).

A speech-derived target for a text decoder has no earlier instance among listened-speech decoders (0 of 4, Appendix). Its parts are known: the Mel CLIP loss and brain module come from Défossez et al., who align MEG to wav2vec 2.0 representations for segment retrieval, not text [[8]](#ref-8), and the group's [concurrent] NeuSpeech feeds MEG into Whisper with a text loss [[9]](#ref-9). Verdict: ahead by design.

Adding the Mel loss to the encoder-state loss gives +0.44 BLEU-1, which the authors call "marginal but consistent" (Sec. 4.5) on one comparison<!--calc-->; adding the text loss lowers BLEU-1 to 4.35 or 4.29 (Table 4). The "superiority of aligning with speech over text" (Sec. 1) rests on NeuSpeech, which trains LoRA rather than the brain module (Table 2); the first public version credited the text loss with "a crucial role" (v1 Sec. 6).

### M12 Evaluation: margin over brain-free baselines

**Usual approach:** Three of the 4 earlier listened-speech text decoders test on sentences that also occur in training, with no brain-free control [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); the fourth holds out a session and scores against language-model-only nulls [[7]](#ref-7) (Appendix). MAD holds out a story and adds noise and random-sentence baselines (Table 2).

**State of the art:** Jayalath et al. (2025, [later]) report 0.18 BLEU against their own random baseline at 0.04, and state that NeuSpeech "does not surpass chance in BLEU or ROUGE" and "MAD is similar" (Sec. 4) [[2]](#ref-2).

The controls are better than the field's, and they undo the main conclusion. Against random test sentences MAD gains 1.00 BLEU-1 (17% relative<!--calc-->) and loses on ROUGE-1 (6.93 vs 7.20), BERTScore (83.39 vs 83.73) and CER (89.82 vs 87.30, Table 2). The noise control (3.87 BLEU-1) falls below random sentences, so it bounds a degenerate decoder, not the brain contribution. No row reports repeated runs or intervals (Sec. 4.2), so the 1.00-point margin has no spread to compare with. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to four English stories | Listening to speech or stories | – | standard |
| M02 Training-only supervision | Mel CLIP loss and MMD to Whisper encoder states of the heard audio; text loss dropped in the best model | Text labels only, of 4 earlier listened-speech text decoders (3) | NeuGPT 12.92 BLEU-1, same split, 2024 [concurrent] [[3]](#ref-3) | ahead |
| M03 Training and adaptation | 27 listeners pooled; brain module trained, Whisper frozen; 5 epochs | Pooled or per-subject training | – | standard |
| M04 Use-time action | Perception only | Perception | – | not applicable |
| M05 Sensors | MEG-MASC MEG, 1-40 Hz, 100 Hz | Laboratory MEG or EEG | – | standard |
| M06 Processing and decoding | Brain module of Défossez et al. feeding a pretrained Whisper encoder-decoder | Recogniser trained on brain features | – | standard |
| M07 Lexicon and LM | Whisper decoder, no external language model | No external language model | – | standard |
| M08 Output | Open-vocabulary text from 4-second windows | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Story transcripts aligned to 4-second windows | Stimulus transcripts | – | standard |
| M12 Evaluation | Held-out story, noise input and random-sentence baselines, no teacher forcing; no repeated runs | Test text seen in training, no brain-free control, of 4 (3) | 0.18 BLEU with word onsets, same split, 2025 [later] [[2]](#ref-2) | standard |
| M13 Device and cost | Laboratory MEG, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- The headline BLEU-1 fell from 10.44 (v1 Table 2, June 2024) to 6.86 (v2 Table 2) with ROUGE-1, BERTScore, CER and Self-BLEU unchanged, a 34% drop<!--calc-->; NeuGPT lists 6.94 [[3]](#ref-3). The change is not explained.
- "Significantly surpasses the previous state-of-the-art" (Sec. 1): no significance test, and the baseline, NeuSpeech at 5.49, is below random sentences (Table 2).
- The Lm+Le row gives Self-BLEU 85.66 in Table 2 and 85.28 in Table 4.
- The CER citation is a 1991 phylogenetics simulation study (Sec. 6, reference 18).
- "The first end-to-end framework" (Sec. 1) holds for end-to-end only; listened-MEG text generation on held-out data predates it [[7]](#ref-7) (Appendix) and is not cited.

## What the field needs next

- M12: all text metrics against random-sentence baselines, with seeds and a shuffled-MEG control.
- M02: a text-loss-only model with the same trainable brain module and data.
- M12: per-listener results and a held-out-listener test.

## Questions for the authors

- Why did BLEU-1 change from 10.44 to 6.86 between versions while the other metrics did not, and which BLEU implementation and tokenisation give each value?
- How many runs underlie each row of Tables 2 and 4?
- Was NeuSpeech retrained on the story split with the same schedule?

## Appendix: literature search

- M02 listened-speech-text-decoder-speech-derived-training-target. Inclusion rule: decoders of listened (heard) speech from scalp EEG or MEG whose output is generated language or acoustic speech; closed-set classification or retrieval, envelope reconstruction, attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets, re-evaluations, reviews and neurophysiology excluded; versions merged by title; works the target cites screened by the same rule. Prior = first public before 2023-12; [concurrent] 2023-12 to 2024-12; [later] after. Population from the topic table listened-speech-noninvasive-text-decoding-route: slot-filled 7,345 unique studies scanned, keyword matches 95 unique studies (main text), 356 records all decided; 5 prior studies, 4 with text output. Designs among the 4: text labels only 3, contrastive alignment to language-model word embeddings 1 [[7]](#ref-7), speech-derived target 0. [concurrent]: NeuSpeech, text labels through Whisper [[9]](#ref-9); NeuGPT [[3]](#ref-3). Term search (main text, all signals, first public before 2024): 30 non-invasive and 28 intracranial hits; same design 0; closest are Défossez et al. (speech-model target, retrieval) [[8]](#ref-8) and HuBERT-unit speech synthesis from ECoG. Read at the deciding passages: [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[3]](#ref-3). Known-item recall 1.0 (8 of 8).
- M12 listened-speech-text-generation-test-controls. Inclusion rule: the same population and window as M02. Keyword matches 95 unique studies (main text). Designs among the 4 prior text decoders: test text also in training without a brain-free control 3, held-out session with a language-model-only null 1, random-sentence baseline 0, repeated runs 0. Read at the deciding passages: [[7]](#ref-7), [[4]](#ref-4), [[9]](#ref-9), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0 (8 of 8).

## References

Numbered by first citation. BibTeX in the same order and keys: [mad-multi-alignment-meg-to-text-decoding.bib](mad-multi-alignment-meg-to-text-decoding.bib).

1. <a id="ref-1"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Target. First public as arXiv:2406.01512v1 (3 Jun 2024); compared with v2 (26 Dec 2025), which revises the headline BLEU-1. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
2. <a id="ref-2"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
3. <a id="ref-3"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Same group as the target. [concurrent] [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
4. <a id="ref-4"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
5. <a id="ref-5"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
6. <a id="ref-6"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
7. <a id="ref-7"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
8. <a id="ref-8"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
9. <a id="ref-9"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Same group as the target; cited by it as [8]. [concurrent] [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
