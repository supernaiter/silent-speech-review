# Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning

Lee, G., Oh, Y., Han, Y. · arXiv preprint · 2026 · [arXiv:2610.01012](https://arxiv.org/abs/2610.01012)

## Verdict

At first public in October 2026, WYS [[1]](#ref-1) was level with the best video-to-speech systems in its own Table 1, not ahead of them: on LRS3 its word error rate of 23.73% trails LipVoicer's 22.24% [[2]](#ref-2) and its LSE-C of 7.01 trails the 7.10 of Faces-to-Voices [[3]](#ref-3), while on LRS2 it leads synchronization (LSE-C 7.50 against 7.19 for V2SFlow-V); no later study changes this. It changes two components: lip-reader text as a learned input trained with ground-truth text, without a guiding classifier (M07), and a text-video attention fusion feeding a flow-matching decoder (M06). Both are standard: Hegde et al. [[4]](#ref-4) conditioned a visual text-to-speech model on noisy lip-reader text, video frames querying the text, in 2023, uncited by WYS. The abstract's synchronization "state-of-the-art" holds on LRS2 only. The strongest confound is the scorer: the lip reader that writes the input text and the ASR that grades the output both come from Auto-AVSR (Secs. 3.1, 4.3).

## Against the field, component by component

### M07 Lexicon and LM: lip-reader text as a learned condition

**Usual approach:** 154 of 157 earlier video-to-speech studies synthesize from video alone (Appendix). Of the three that use lip-reader text at use time, LipVoicer [[2]](#ref-2) and LipSody [[5]](#ref-5) steer a diffusion sampler with an ASR classifier, and Hegde et al. [[4]](#ref-4) feed the text into the synthesizer as an input. WYS takes Hegde's route, with ground-truth text during training (Sec. 1).

**State of the art:** As of 2026, LipVoicer remains the most intelligible system in WYS's Table 1 (LRS3 WER 22.24%, LRS2 18.90%, against 23.73% and 20.13%); SLD-L2S [[6]](#ref-6) re-scores LipVoicer with Auto-AVSR at 20.62% on LRS3, so two re-scorings of one system differ by more (1.62 points) than WYS differs from it (1.49 points)<!--calc-->.

Conditioning "without relying on external classifier guidance" (Sec. 1) is new against LipVoicer, not against Hegde et al., who condition on "the noisy text" and "the lip features" (Sec. 3.2). LipSody, which shares an author with WYS, is not compared either.

What WYS adds is evidence on where the words come from: lip-reader text in training doubles LRS2 WER (40.86% against 20.13%, Table 7(b)); ground-truth text at inference halves it (9.98%, Table 7(a)). The synthesizer passes on the lip reader's words and adds errors: output WER exceeds the WER of the text it is fed on LRS2 (20.13% against 14.60%) and LRS3 (23.73% against 19.10%, Table S3), a ceiling the authors concede (Conclusion). Its strongest result is against cascades fed the same text: 20.13% against 29.43% (CosyVoice) and 31.40% (XTTS-V2), LSE-C 7.50 against 3.71 and 3.12 (Table 7(c)). Verdict: standard, because the design has an earlier instance and the WER does not beat the best prior system.

### M06 Processing and decoding: text-video attention with flow matching

**Usual approach:** The five earlier systems that synthesize from video and text (Appendix) align the two by attention, either video frames querying the text [[4]](#ref-4) or cross-attention with monotonic alignment, and decode with a non-autoregressive, diffusion or flow model. WYS adds self-attention and a second cross-attention direction before conditional flow matching.

**State of the art:** On LRS3, LipVoicer (2024) leads WER (22.24% against 23.73%) and Faces-to-Voices (2025) leads LSE-C (7.10 against 7.01) in WYS's Table 1.

The LRS2 fusion ablation (Table 3) gives 50.65% WER for raw concatenation, 21.06% for video-query-to-text cross-attention alone and 20.13% for the full fusion, so Hegde's direction carries about 97% of the gain and the new parts add 0.93 points from one run each<!--calc-->, with no seeds reported (Sec. 4.2). Concatenation has the highest LSE-C (7.63 against 7.50), so the fusion does not carry the synchronization lead. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3 overt speech video | Recorded speech video | – | standard |
| M02 Training-only supervision | Paired-audio mel targets | Paired-audio targets | – | standard |
| M03 Training and adaptation | One run per setting | Training records | – | standard |
| M04 Use-time action | Overt speech, audio removed | Silent or overt | – | standard |
| M05 Sensors | Mouth video plus a face frame | Camera video | – | standard |
| M06 Processing and decoding | Text-video attention fusion, conditional flow matching | Attention alignment, non-autoregressive, diffusion or flow decoder (5) | [[2]](#ref-2): LRS3 WER 22.24%; [[3]](#ref-3): LSE-C 7.10 | standard |
| M07 Lexicon and LM | Lip-reader text as learned input, no classifier | Video only, no lip-reader text (154) | [[2]](#ref-2): LRS3 WER 22.24% (Auto-AVSR scorer) | standard |
| M08 Output | 16 kHz waveform via HiFi-GAN | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts and splits | Corpus references | – | standard |
| M12 Evaluation | WER, LSE-C/D, STOI-Net, DNSMOS, MOS | ASR WER plus lip-sync scores plus listener test | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- Synchronization "state-of-the-art" (Abstract): Faces-to-Voices has the higher LRS3 LSE-C in Table 1. On LRS2, WYS beats ground-truth audio (LSE-C 7.50 against 6.98; LSE-D 6.81 against 7.19), where the measure no longer tracks fidelity. Hegde et al. report LRS2 LSE-C 8.083 with another implementation (Table 3, [[4]](#ref-4)), and WYS names no SyncNet checkpoint (Sec. 4.3).
- "Text-guided models significantly outperform text-free baselines" (Sec. 5.3) is scored by an ASR from the same Auto-AVSR work as the lip reader that supplied the text (Secs. 3.1, 4.3); no second recognizer is used.
- "Significantly outperforms all baseline methods across every perceptual criterion" (Sec. 5.1): no test is named, ten samples per dataset were rated (Sec. 4.3), and the 95% intervals overlap V2SFlow-V on LRS2 quality (3.92±0.19 against 3.73±0.19) (Table 2).
- "Near-human naturalness" (Abstract): 4.00 against 4.27 for ground truth on LRS2 (Table 2).

## What the field needs next

- M07: one lip reader and one test list feeding classifier guidance, a learned text input and a cascade, so the three designs are compared on equal terms.
- M12: word error from a recognizer independent of the lip reader.
- M06: the Table 3 ablation over training seeds, to test whether the full fusion's 0.93-point gain exceeds run spread<!--calc-->.

## Questions for the authors

- Why is Hegde et al. (ACM MM 2023) neither cited nor compared?
- Which test items and train-test speaker overlap underlie Tables 1 to 8 (Sec. 4.1 gives corpus totals only)?
- Which seeds, runs and validation data chose the reported checkpoints?
- Which ASR and SyncNet checkpoints and text normalization produced the scores, and do the WER rankings hold with another recognizer?

## Appendix: literature search

**M07 lip-reader-text-guidance-for-video-to-speech.** Inclusion rule: the 165-study video-to-speech population of this topic table, classified by whether text predicted from the video by a lip reader is used at inference to condition or guide speech synthesis; text used only as a training loss or as an evaluation reference does not count; versions once. Counts: 119 unique studies slot-filled, 165 unique studies by pattern match. Dated against the target (first public 2026-10; prior before 2026-04): 157 prior, 6 [concurrent], 2 date unresolved (candidates with an empty index year resolved from their first page). Keyword matches over the main text (a sentence naming a lip reader, lip-to-text or VSR model together with text or transcripts and the words predicted, noisy, estimated, pseudo, inferred or recognized): 16 unique studies, each given an include or exclude decision; included prior designs: LipVoicer (2023-06, classifier guidance), Hegde et al. (2023-10, learned input, no classifier), LipSody (2026-02, classifier guidance); [concurrent]: LipAdapter [[7]](#ref-7). Usual design: video only, no lip-reader text at use time, 154 of 157 prior studies (pattern match, upper bound). Known-item recall of the topic table's own pattern: 1.0; of the keyword rule above: 3 of 4 (LipAdapter missed and added). Read: [[4]](#ref-4) (prior), [[5]](#ref-5) (prior), [[6]](#ref-6) (LipVoicer re-score), [[2]](#ref-2) (prior), the target.

**M06 text-and-video-to-speech-decoder.** Inclusion rule: studies that synthesize a speech waveform from talking-face or lip video together with text, either a given script or text predicted by a lip reader; plain video-to-speech without text conditioning, talking-head generation and recognition are excluded. Counts: 9 unique studies by pattern match, 7 included after merging versions; 5 prior to the target, 1 [concurrent], plus the target. Usual design: attention alignment of text and video feeding a non-autoregressive, diffusion or flow decoder, 5 of 5 prior studies (pattern match); 2 of the 5 use lip-reader text rather than a script. Read: [[4]](#ref-4) (prior, video-query-to-text attention).

## References

Numbered by first citation. BibTeX in the same order and keys: [watch-your-speech-text-aware-video-to-speech-synthesis-with-textual-conditioning.bib](watch-your-speech-text-aware-video-to-speech-synthesis-with-textual-conditioning.bib).

1. <a id="ref-1"></a>Lee, G., Oh, Y., Han, Y. “Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.01012](https://doi.org/10.48550/arXiv.2610.01012). arXiv:[2610.01012](https://arxiv.org/abs/2610.01012). Target. arXiv v1, 1 Oct 2026. [wiki: arxiv-2610.01012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012/article.md) [wiki: arxiv-2610.01012-wys](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012-wys/article.md)
2. <a id="ref-2"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Prior; lip-reader text through classifier guidance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
3. <a id="ref-3"></a>Kim, J., Choi, J., Kim, J., Jung, C., Chung, J. S. “From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2025, 15874-15884. arXiv:[2503.16956](https://arxiv.org/abs/2503.16956). Prior; baseline FTV in the target's Table 1. [wiki: arxiv-2503.16956](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.16956/article.md)
4. <a id="ref-4"></a>Hegde, S., Mukhopadhyay, R., Jawahar, C. V., Namboodiri, V. “Towards Accurate Lip-to-Speech Synthesis in-the-Wild.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023. doi:[10.1145/3581783.3611787](https://doi.org/10.1145/3581783.3611787). arXiv:[2403.01087](https://arxiv.org/abs/2403.01087). Prior; lip-reader text and lip features condition a visual TTS, video queries attend over text; not cited by the target. [wiki: arxiv-2403.01087](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01087/article.md)
5. <a id="ref-5"></a>Lee, J., Oh, Y., Lee, K. “LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency.” *arXiv preprint (accepted to ICASSP 2026)*, 2026. doi:[10.48550/arXiv.2602.01908](https://doi.org/10.48550/arXiv.2602.01908). arXiv:[2602.01908](https://arxiv.org/abs/2602.01908). Prior; same-group work keeping classifier guidance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsody-lip-to-speech-synthesis-with-enhanced-prosody-consistency) [wiki: arxiv-2602.01908](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01908/article.md)
6. <a id="ref-6"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). Prior; re-scores LipVoicer with AUTO-AVSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md)
7. <a id="ref-7"></a>Ghosh, S., Jawahar, C. V., Namboodiri, V. “LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-518](https://doi.org/10.21437/Interspeech.2026-518). Concurrent; predicted text aligned to video into a frozen TTS. [concurrent] [wiki: isca-ghosh26b-lipadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b-lipadapt/article.md) [wiki: isca-ghosh26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b_interspeech/article.md)
