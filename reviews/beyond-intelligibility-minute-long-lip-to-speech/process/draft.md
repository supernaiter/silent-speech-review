# Beyond Intelligibility: Minute-Long Lip-to-Speech

Hayata Yuasa, Hiroki Nishizawa, Hirokatsu Kataoka, Shigeo Morishima. arXiv preprint (cs.CV), 2026. [arXiv:2612.12748](https://arxiv.org/abs/2612.12748)

## Verdict

The paper [[1]](#ref-1) changes four lip-to-speech components: passage-level LLM correction of lip-read text (M07), a streaming recognizer-to-speech cascade (M06), one-minute test passages (M11) and LLM-judged content measures (M12). All four are standard: each is new to lip-to-speech by the Appendix counts, but each predates it in lip reading, audio-visual recognition or enhancement. The LLM carries the results; without it the cascade trails AlignDiT, the closest prior design, reported only in the appendix. The headline ratios of "about half" the best existing system's information loss in streaming and "a third" offline omit AlignDiT. For naturalness, the content measures add to WER only on one-minute monologues and presentations, under one LLM judge.

## Against the field, component by component

### M07 Use-time language information: passage-level LLM correction

**Usual approach:** none of the 151 prior video-to-speech studies corrects lip-read text with a language model before synthesis (Appendix); LipVoicer [[2]](#ref-2) and its successors pass the lip reader's text on as is. In lip reading, LLM correction of hypotheses is named in at most 20 of 542 prior studies, LipGER among them [[3]](#ref-3), and EMG silent speech uses it too [[4]](#ref-4). C3LS feeds a whole minute and about eight overlapping window decodes instead of an N-best list.

**State of the art:** the best public-data LRS3 visual-only WER without an external language model is 17.6% (USR 2.0, 2026) [[5]](#ref-5); the corrected C3LS text reaches 15.53%, 2.59 points below its own reproduction (Table 9), with a web-trained hosted LLM.

The evidence is strong: window decodes give 1.67 points over the transcript alone (Table 8), three LLMs land at 12.70–13.09%, and the reduction grows with context, C −47% on short segments against −70% on the same clips at one minute (Table 5). Verdict: standard, since the component predates in lip reading.

### M06 Decoder: recognizer-to-speech cascade in streaming

**Usual approach:** direct, offline video-to-speech; at least 137 of 151 prior studies name no lip-reading-to-TTS route and none synthesizes from silent video in streaming (Appendix). Real-time audio-visual systems exist with noisy audio as input [[6]](#ref-6), and the lip-and-text flow-matching synthesizer follows AlignDiT [[7]](#ref-7).

**State of the art:** LipVoicer holds the lowest prior LRS3 WER of synthesized speech, 21.4% (2023) [[2]](#ref-2), 20.62% when re-scored in 2026 [[8]](#ref-8). Under one scorer C3LS reaches 16.72% against 24.09% for the released LipVoicer (Table 7), 31% lower (inference).

Without the LLM, C3LS trails AlignDiT offline (WER 17.34% against 16.11%; Fi-loss 9.4 against 9.8, Table S31), so the synthesis stage adds no content gain over the closest prior. Streaming is the real departure: 347 of 360 clips keep pace at RTF 0.564, AlignDiT runs at RTF 1.50 (Sec. M). Verdict: standard; one benchmark, unrepeated runs with clip-bootstrap intervals (Sec. F).

### M12 Evaluation: content measures

**Usual approach:** a listener test (81 of 151 prior studies) and ASR WER (59); one study scores meaning-level similarity and none tests a content measure against listener ratings (Appendix).

**State of the art:** SLD-L2S (2026) adds SpeechBERTScore (best 0.8306 on LRS3) to WER and listeners [[8]](#ref-8). Fi, C and Fl separate error kinds and explain 11.6% of naturalness variance against 7.1% for WER on one-minute monologues and presentations (CI [+2.1, +7.9]), but 4.3% against 6.0% on short clips and about the same as WER in dialogues (Sec. 6.5). Verdict: standard; the gain holds in one of three conditions.

### M11 Reference construction: one-minute test passages

**Usual approach:** sentence-level items, GRID named in 55 and LRS3 in 33 of 151 prior studies; none scores items of 30 s or more (Appendix).

**State of the art:** MISP-Meeting (2025) scores long-form audio-visual meetings with manual references, 20.27% CER with audio input [[9]](#ref-9). AVOLA-360 brings that unit to silent-video synthesis (360 speakers, Sec. B.3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Talking-face video | Voiced corpora | – | not applicable |
| M02 Training-only supervision | LRS2, LRS3, VoxCeleb2, AVSpeech; LTTS on LRS3 | Paired audio and text | – | standard |
| M03 Training and adaptation | USR2.0 as is; LTTS from F5-TTS, one seed | Supervised training | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Face view, mouth crops, landmarks | RGB video | – | standard |
| M06 Processing and decoding | Lip reader, LLM, lip-and-text TTS; 2-s streaming | Direct, offline; of 151 prior (pattern match 137) | [[8]](#ref-8) 20.62% LRS3 WER | standard |
| M07 Lexicon and LM | LLM corrects a minute from window decodes | No LM correction; of 151 prior (pattern match 151) | [[5]](#ref-5) 17.6% LRS3 VSR WER | standard |
| M08 Output | Speech in another voice, plus text | Speech | – | standard |
| M09 Confirmation | Commits never revised | Mostly absent | – | standard |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | 360 one-minute passages | Sentence items, GRID; of 151 prior (pattern match 55) | [[9]](#ref-9) 20.27% CER, audio input | standard |
| M12 Evaluation | WER plus Fi, C, Fl (LLM judge) | Listener test; of 151 prior (pattern match 81) | [[8]](#ref-8) SpeechBERTScore 0.8306 | standard |
| M13 Device and cost | RTF 0.564, hosted LLM | Cost often reported | – | standard |

## Where the claims outrun the evidence

- The headline ratios (Sec. 1) omit AlignDiT, which meets the baseline rule of Sec. 6.1: offline Fi-loss 9.8 against 5.3 is a ratio of 0.54, not a third (inference), and the streaming difference is −0.20 [−0.72, +0.33] (Sec. M).
- "Short utterances overestimate existing systems" (Sec. 6.3) compares listener ratings on LRS3 with AVOLA-360, confounding length with corpus; content errors fall at one minute for every system (Table 5), and the authors decline a per-length reading.
- The dialogue naturalness lead (0.52–1.95 points, Sec. 6.4) rests on about 39 responses per condition and setting.
- USR2.0 trains on four corpora, the baselines on LRS2 or LRS3 (Table 9; corpora in Sec. B.3), so the no-LLM gap mixes data with design.
- Settings and the LLM were chosen on 30 or 90 of the 360 test clips (Table 8; Sec. F); the authors report a 0.14-point margin.
- One LLM judge scores all three measures, validated on LLM-written edits (Sec. 7).

## What the field needs next

- M07: run the corrector on AlignDiT's and LipVoicer's text with one recognizer.
- M11: rate AVOLA-short and the same one-minute clips in one listener test; add mouthed speech.
- M12: a second judge and human-labelled errors in real outputs.

## Questions for the authors

- Would the abstract's ratios hold with AlignDiT, run in Sec. M, in Table 6?
- How much do Table 6 values vary over LTTS seeds?
- Do Fi, C and Fl rank systems the same under another judge?

## Appendix: literature search

Target first public 2026-12; prior means first public before 2026-06, [concurrent] 2026-06 to 2027-06; month from the arXiv id, else year. Keyword matches use the text with the reference list removed, related-work mentions included (upper bounds), versions once.

- M07, lip-reader-text-guidance-for-video-to-speech (published table, appended). Inclusion rule: the video-to-speech population, classified by whether a language model corrects lip-read text at use time before synthesis; text used only as a training loss or reference does not count. Counts: slot-filled 119; keyword matches 165 unique studies (151 prior, 3 [concurrent], 11 date unresolved). LLM text correction: 1 prior match, an EMG system, excluded after the design check, so 0 of 151. Lip-reading population (633 unique studies, 542 prior): LLM error correction 20 prior matches, 2 [concurrent]. Read in full: [[5]](#ref-5), [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4). Known-item recall 1.0.
- M06, video-to-speech-synthesis (published table, appended). Inclusion rule: systems synthesizing speech from talking-face or lip video, classified by a text interface and a streaming regime; enhancement with noisy audio, talking heads and text-only lip reading excluded. Counts: slot-filled 7,345; keyword matches 165 unique studies, 151 prior. Lip-reading-to-TTS route named in 14 prior studies; streaming terms 7 prior matches, 0 after the design check. Read in full: [[8]](#ref-8), [[6]](#ref-6). Known-item recall 1.0.
- M12, video-to-speech-output-evaluation (published table, appended). Inclusion rule: the same population, classified by how the content of synthesized speech is scored. Counts: slot-filled 6,960; keyword matches 165 unique studies, 151 prior: listener test 81, ASR WER 59, STOI 53, SyncNet 20, DNSMOS 9, UTMOS 9, meaning-level similarity 2 matches (1 after the design check), measure against listener ratings 5 matches (0 after the design check). Known-item recall 1.0.
- M11, conversational-av-speech-test-corpus (published table, appended). Inclusion rule: test sets scoring video-to-speech output, plus the conversational (59 unique studies, 42 prior) and in-the-wild (271, 226 prior) audio-visual benchmark populations, classified by a test unit of 30 s or more with checked references. Counts: slot-filled 234; video-to-speech: GRID 55, LRS3 33, LRS2 21, long-form 2 matches, 0 after the design check; conversational long-form 3 matches, 1 study (MISP-Meeting); in-the-wild 8 matches, 0. Read in full: [[9]](#ref-9). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [beyond-intelligibility-minute-long-lip-to-speech.bib](beyond-intelligibility-minute-long-lip-to-speech.bib).

1. <a id="ref-1"></a>Yuasa, H., Nishizawa, H., Kataoka, H., Morishima, S. “Beyond Intelligibility: Minute-Long Lip-to-Speech.” *arXiv preprint (cs.CV)*, 2026. arXiv:[2612.12748](https://arxiv.org/abs/2612.12748).
2. <a id="ref-2"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
3. <a id="ref-3"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech 2024*, 2024, 1920-1924. doi:[10.21437/Interspeech.2024-1918](https://doi.org/10.21437/Interspeech.2024-1918). [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
4. <a id="ref-4"></a>Sivasubramaniam, N. “From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach.” *arXiv preprint*, 2025. arXiv:[2509.04507](https://arxiv.org/abs/2509.04507). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/from-silent-signals-to-natural-language-a-dual-stage-transformer-llm-approach) [wiki: arxiv-2509.04507-dualstg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.04507-dualstg/article.md) [wiki: arxiv-2509.04507](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.04507/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Ma, T., Yin, S., Yang, L., Zhang, S. “Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations.” *arXiv preprint*, 2025. arXiv:[2507.21448](https://arxiv.org/abs/2507.21448). [wiki: arxiv-2507.21448](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.21448/article.md)
7. <a id="ref-7"></a>Choi, J., Kim, J., Sung-Bin, K., Oh, T., Chung, J. S. “AlignDiT: Multimodal Aligned Diffusion Transformer for Synchronized Speech Generation.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 10758-10767. doi:[10.1145/3746027.3754577](https://doi.org/10.1145/3746027.3754577). arXiv:[2504.20629](https://arxiv.org/abs/2504.20629).
8. <a id="ref-8"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)
9. <a id="ref-9"></a>Chen, H., Yang, C. H., Gu, J., Siniscalchi, S. M., Du, J. “MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization.” *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2025, 15479-15492. doi:[10.18653/v1/2025.acl-long.753](https://doi.org/10.18653/v1/2025.acl-long.753). [wiki: acl-2025acl753-misp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025acl753-misp/article.md)
