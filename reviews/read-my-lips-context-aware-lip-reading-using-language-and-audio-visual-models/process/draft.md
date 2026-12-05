# Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models

Amir Razlighi, Zhuo Ning, Naomi Ken Korem, Nisarg Patel, Yiorgos Chrysanthou, Daniel Cohen-Or, Ali Mahdavi Amiri. arXiv preprint, 2026. [arXiv:2611.33117](https://arxiv.org/abs/2611.33117)

## Verdict

The paper [[1]](#ref-1) changes the use-time language stage (M07), where a fine-tuned LLM picks and edits a lip reader's N-best list using the speech still audible in the same window, and the decoder (M06), where an audio-video diffusion generator regenerates the window from video, damaged audio and that transcript. Both are standard: LLM correction of N-best lists, including joint audio and visual lists, is established [[2]](#ref-2), [[3]](#ref-3), and so is audio-visual inpainting of speech gaps from the surrounding audio [[4]](#ref-4), [[5]](#ref-5). The title's claim is not shown: no arm gives the LLM the N-best list without the audible context, and no LRS2 or LRS3 number places the lip-reading stage. The strongest confound: Whisper builds the context, scores the selection evidence, filters the scored cuts and transcribes the outputs.

## Against the field, component by component

### M07 Use-time language information: LLM correction with audible context

**Usual approach:** a neural language model, named in 70 of 539 prior sentence-level lip-reading studies (pattern match, Appendix); LLM correction of N-best lists in 7, among them DualHyp, which composes separate ASR and VSR lists [[2]](#ref-2), and LipGER, which conditions correction on lip motion [[3]](#ref-3). The paper adds the audible speech around a detected gap; none of the 539 fills a silenced span from audible context (Appendix).

**State of the art:** USR 2.0 Huge (2026) reaches 17.6% LRS3 visual-only WER with no external language model, from LRS2 and LRS3 labels plus about 2,500 h of unlabelled video [[6]](#ref-6); the paper's reader, Auto-AVSR (2023), reports 19.1% with 3,448 h [[7]](#ref-7). The paper gives no LRS2 or LRS3 result.

The language stage raises pooled exact span recovery from 30.7% to 36.2% (Table 24), 18% relative (inference), and from 30.7% to 33.7% on Spanish and French (Table 5b). Context alone recovers 3.2% (Table 24), so on TalkVid and VoxMM the gain comes from choosing among and editing visual hypotheses, as in the read priors; the context's own share is not separated. Verdict: standard.

### M06 Decoder: generative restoration and test-time selection

**Usual approach:** a mask or filter on the noisy mixture, named in 54 of 84 prior audio-visual restoration studies (pattern match, Appendix); generative resynthesis in 26; speech-gap inpainting from video and audio context in 3, none conditioned on a transcript [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5).

**State of the art:** audio-visual inpainting of 160 to 1600 ms gaps on GRID reaches PESQ 2.21 (2023) [[5]](#ref-5) with no word-recovery measure, so the paper's scale of 1 to 10 missing words is not comparable.

AlignDiT, named by citation and given the same LLM transcript plus the span location, recovers 35.7% of spans exactly against 39.3% (Table 2) [[9]](#ref-9); with the true transcript the generator recovers 96.6% (Sec. 5.6). The vote adds little over fixed R→L→G on silenced cuts (39.3% against 38.6%, Table 5a), and its noisy-speech lead over fixed R→G (27.2% against 29.0% WER) is not significant under Parakeet scoring, as the authors state (App. D.6). Verdict: standard.

### M12 Evaluation and reference construction (M11)

**Usual approach:** ASR WER on the synthesized speech in 6 of 7 prior text-and-video-to-speech studies (pattern match), a listener test in 7, SyncNet scores in 4, a confidence interval in none (Appendix).

**State of the art:** the paper exceeds this practice (2026) with paired bootstrap intervals over source videos, 16 raters and a second recognizer. Its weakness is the reference chain: TalkVid references come from WhisperX, and only cuts Whisper transcribes correctly from clean audio are scored, 91% of TalkVid and 85% of VoxMM cuts (App. A.3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | In-the-wild talking-face video | Voiced speech corpora | – | not applicable |
| M02 Training-only supervision | Reference transcripts and clean audio | Text labels and paired audio | – | standard |
| M03 Training and adaptation | LoRA on pretrained LLM and generator, about 12 h | Supervised fine-tuning | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | RGB video plus one audio track | RGB face video | – | standard |
| M06 Processing and decoding | Diffusion regeneration conditioned on a transcript; six-way vote | Mask or filter mentioned; of 84 prior (pattern match 54) | [[5]](#ref-5) PESQ 2.21, GRID, 160-1600 ms gaps | standard |
| M07 Lexicon and LM | LLM edits a 10-best lip-reading list using audible context | Neural LM mentioned; of 539 prior (pattern match 70) | [[6]](#ref-6) 17.6% LRS3, no LM, about 2,500 h unlabelled | standard |
| M08 Output | Restored speech plus transcript | Text or speech | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | WhisperX references; Whisper-verified cuts | No field count | – | standard |
| M12 Evaluation | Whisper-scored recovery and WER; bootstrap intervals; listeners | ASR WER mentioned; of 7 prior (pattern match 6) | – | standard |
| M13 Device and cost | Six passes of about 11 s per window on one H100 | Cost often reported | – | standard |

## Where the claims outrun the evidence

- "Context-aware lip reading": every R→L arm includes the context (Table 5a, Table 24), confounding context with ordinary N-best correction [[2]](#ref-2).
- "Best results across all metrics" (Sec. 5.1): with Auto-AVSR as reader the system ties USR 2.0 alone (App. D.1); with USR 2.0 the gain is 8 points (43.8% against 35.8%, Table 2), 22% relative (inference).
- The noisy average (25.5% against 52.0% for USR 2.0 with audio, Table 3) is driven by the competing talker (104.3%); at −5 dB babble the two are 26.6% and 28.8% (Table 3), and VisualVoice matches the system under a competing talker (App. D.1).
- The selection claim (Sec. 5.3) rests on Whisper scores; Whisper also computes the selection's audio evidence.
- Hard set (Sec. 5.4): 44 windows from 23 scenes, 16 from films and animation (App. A.1); context alone recovers 23.3% against 8.6% for the lip reader (Table 24); LLM pre-training overlap with film dialogue is not discussed (inference).
- The generator uses a fixed seed (Appendix B.1); no spread reported.

## What the field needs next

- M07: an N-best-only LLM arm and an LRS3 test of the R→L transcript against 17.6% [[6]](#ref-6).
- M11 and M12: scoring by a recognizer outside the pipeline, human-checked references, speaker-disjoint splits.
- M06: a shared benchmark with real damage (packet loss, codecs), scored by word recovery and PESQ [[5]](#ref-5).

## Questions for the authors

- Are TalkVid test speakers absent from training, or is the split only by video?
- Does the lip reader's beam search use an external language model?
- What does the LLM recover from the N-best list alone?
- Was LLM pre-training overlap with TalkVid or film transcripts checked?

## Appendix: literature search

Target first public 2026-11; prior means first public before 2026-05, [concurrent] 2026-05 to 2027-05; month from the arXiv id, else year.

- M06, audio-visual-speech-restoration (new table). Inclusion rule: studies that restore a target speaker's speech from talking-face or lip video together with damaged input audio (noise, competing talkers, missing segments); designs compared are mask or filter, generative resynthesis, gap inpainting and transcript conditioning; video-to-speech without input audio, text-only recognition and talking-head generation excluded; versions once by ledger key. Ledger counts: slot-filled 7,345; pattern match 92 unique studies (84 prior, 5 [concurrent], 3 date unresolved). Usual design: mask or filter, 54 of 84 prior (pattern match, mentions included); generative resynthesis 26; speech-gap inpainting 3 unique studies; transcript conditioning 0. Read in full: [[5]](#ref-5), [[4]](#ref-4). Known-item recall 1.0.
- M07, use-time-language-model-visual-speech (published table, appended). Inclusion rule: the sentence-level lip-reading population, classified by the use-time language information its full text names. Ledger counts: slot-filled 119; pattern match 633 unique studies (539 prior, 34 [concurrent], 60 date unresolved). Usual design: neural language model, 70 of 539 prior (pattern match); LLM named 69; LLM correction of N-best lists 7 unique studies (10 pattern matches, 2 false matches and one study under two keys); audible-context gap filling 0. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7). Known-item recall 1.0.
- M12, text-and-video-to-speech-evaluation (published table, appended). Inclusion rule: studies synthesizing speech from talking-face or lip video together with text, classified by how the synthesized speech is evaluated. Ledger counts: slot-filled 6,960; pattern match 9 unique studies (7 prior, 1 [concurrent], 1 date unresolved). Usual design: ASR WER, 6 of 7 prior; listener test 7; SyncNet scores 4; confidence interval 0 (pattern match).

## References

Numbered by first citation. BibTeX in the same order and keys: [read-my-lips-context-aware-lip-reading-using-language-and-audio-visual-models.bib](read-my-lips-context-aware-lip-reading-using-language-and-audio-visual-models.bib).

1. <a id="ref-1"></a>Razlighi, A., Ning, Z., Korem, N. K., Patel, N., Chrysanthou, Y., Cohen-Or, D., et al. “Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models.” *arXiv preprint*, 2026. arXiv:[2611.33117](https://arxiv.org/abs/2611.33117).
2. <a id="ref-2"></a>Kim, S., Jang, K., Cho, S., Chung, J. S., Kim, H., Yun, S. “Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses.” *Findings of the Association for Computational Linguistics: ACL 2026*, 2026, 544-564. arXiv:[2510.13281](https://arxiv.org/abs/2510.13281). [wiki: arxiv-2510.13281](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.13281/article.md) [wiki: arxiv-2510-13281-twoheads](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-13281-twoheads/article.md)
3. <a id="ref-3"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech 2024*, 2024, 1920-1924. doi:[10.21437/Interspeech.2024-1918](https://doi.org/10.21437/Interspeech.2024-1918). [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
4. <a id="ref-4"></a>Morrone, G., Michelsanti, D., Tan, Z., Jensen, J. “Audio-Visual Speech Inpainting with Deep Learning.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 6653-6657. doi:[10.1109/ICASSP39728.2021.9413488](https://doi.org/10.1109/ICASSP39728.2021.9413488). arXiv:[2010.04556](https://arxiv.org/abs/2010.04556). [wiki: arxiv-2010.04556](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.04556/article.md)
5. <a id="ref-5"></a>Montesinos, J. F., Michelsanti, D., Haro, G., Tan, Z., Jensen, J. “Speech inpainting: Context-based speech synthesis guided by video.” *Interspeech 2023*, 2023, 4459-4463. doi:[10.21437/Interspeech.2023-1020](https://doi.org/10.21437/Interspeech.2023-1020). arXiv:[2306.00489](https://arxiv.org/abs/2306.00489). [wiki: arxiv-2306.00489](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.00489/article.md) [wiki: isca-montesinos23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-montesinos23_interspeech/article.md)
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
7. <a id="ref-7"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
8. <a id="ref-8"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)
9. <a id="ref-9"></a>Choi, J., Kim, J., Sung-Bin, K., Oh, T., Chung, J. S. “AlignDiT: Multimodal Aligned Diffusion Transformer for Synchronized Speech Generation.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 10758-10767. doi:[10.1145/3746027.3754577](https://doi.org/10.1145/3746027.3754577). arXiv:[2504.20629](https://arxiv.org/abs/2504.20629). Named by citation; described through the target's Table 2 and Table 7.
