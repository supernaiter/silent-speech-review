# Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video

Naoki Makishima, Naotaka Kawata, Taiga Yamane, Mana Ihori, Tomohiro Tanaka, Satoshi Suzuki, Shota Orihashi, Ryo Masumura. Interspeech 2025, pp. 1838-1842. DOI: [10.21437/Interspeech.2025-451](https://doi.org/10.21437/Interspeech.2025-451)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video (LRS3 TED talks) mixed into one- to three-talker overlaps | Voiced audio-visual corpora |  | ● Standard (Simulated overlaps of single-talker recordings.) |
| M02 Teacher signal | Transcripts, timestamp and face tags from the mixing script; pre-trained encoders | Paired transcripts |  | ● Standard (Timing and face labels come free from simulation.) |
| M03 Train / calibrate | Pre-trained encoders fine-tuned end to end on mixed one- to three-talker data | Supervised training on simulated mixtures |  | ● Standard (Same architecture for all compared models.) |
| M04 Use-time act | Overt speech, one to three overlapping talkers, offline | Overt speech, offline |  | ● Standard (–) |
| M05 Sensing | Single-channel audio; one 96x96 grayscale mouth crop per talker at 5 fps | Per-talker lip video with single- or multi-channel audio |  | ● Standard (5 fps video; padded with copied frames.) |
| M06 Decoding | One Transformer encoder over the mixture and all face streams concatenated in time, serialized decoder | Separation or masking per target talker, then recognition | 6 of 9 | ● Standard (Joint encoder over mixture and all lip streams already in Wu et al. 2021.) |
| M07 Runtime aids | No language model or lexicon | – |  | – Not applicable (No external model used; not a design choice the paper discusses.) |
| M08 Output | One token sequence of start tag, end tag, face tag and words per utterance | One transcript per queried target face, no timestamps | 6 of 9 | ▲ Ahead (One model emitting utterance timing with face tags is new; face attribution and frame-level activity were earlier.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 transcripts; timing and face labels from the mixing script; every face speaks | Simulated mixtures of benchmark recordings |  | ● Standard (No silent or off-screen faces; starts at least 0.5 s apart.) |
| M12 Evaluation | WER, new VWER and VTER on an own LRS3 resplit, one run each | WER on simulated mixtures |  | ● Standard (VWER lead over the cascade 0.8 to 1.4 points; 0.1 in the follow-up.) |
| M13 Hardware & limits | Claims the single model is much simpler; no parameter count, compute or latency | Cost figures where simplicity is claimed |  | ✕ Not reported (Simplicity claimed, not measured.) |

</details>

## Verdict

The paper is the first to emit utterance start and end tokens with face tags from one model and to score them (Appendix): 26.7% visual word error rate (VWER) and 1.5% visual time error rate (VTER) on two-talker LRS3 mixtures [[1]](#ref-1), although Rose and Siohan had already scored per-face activity in overlap (95.8% mAP) with per-face transcripts [[2]](#ref-2) and cascades had produced who-when-what output [[3]](#ref-3). Today the authors' follow-up lowers two-utterance VWER to 27.9% from 28.8% for this method re-run, but raises VTER to 3.6% from 3.2%, so on timing this method still holds the best reported result [[4]](#ref-4) [later]. The output design is ahead only in that narrow sense; feeding the mixture and every face to one encoder is standard, done by Wu et al. in 2021 [[5]](#ref-5). The claim to beat the combined system holds for "when" (VTER 2.8% to 1.5%) but not clearly for "what": VWER improves by 0.8 to 1.4 points across talker counts and tag orders, one run each, and by 0.1 points in the follow-up<!--calc-->. Every face speaks and starts are at least 0.5 s apart, so onset order can largely identify the speaker, as the follow-up suggests [[4]](#ref-4).

## Against the field, component by component

### M08 Output: who, when and what in one sequence

**Usual approach:** 6 of the 9 earlier systems decode one queried face at a time [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[2]](#ref-2); 1 of 9 takes timed speaker segments from a diarization front end [[3]](#ref-3); 0 of 9 emits utterance start and end from one model (Appendix). The paper emits start tag, end tag, face tag and words per utterance in one sequence, carrying serialized output training [[11]](#ref-11) and the group's audio-only timestamp tokens [[12]](#ref-12) into audio-visual recognition.

**State of the art:** the 2026 follow-up, 27.9% VWER for two utterances with all speakers on screen, where this method re-run keeps the best VTER, 3.2% against 3.6% [[4]](#ref-4) [later]. On real recordings the same output comes from audio-visual diarization-then-recognition cascades since MISP 2022 [[3]](#ref-3), continued in MISP 2025 [[13]](#ref-13) [concurrent], or an omni-modal model emitting "structured records of identities, timestamps, and transcribed content" [[14]](#ref-14) [later], on other metrics.

Face attribution itself was earlier: Rose and Siohan assigned "each of the decoded transcriptions to the face" of each overlapping speaker, one pass per mouth track [[2]](#ref-2), and scored frame-level per-face activity at 95.8% mAP; Wu et al. fixed outputs to faces by lip-stream order [[5]](#ref-5). What is new is utterance-level timing and face tags in one pass with a variable talker count: ahead by design. Without transcripts VTER is lower still (1.3% against 1.5%, two talkers), which the authors trace to transcription errors (Sec. 4.4).

### M06 Fusion: one encoder over the mixture and all faces

**Usual approach:** 6 of the 9 earlier systems separate or mask per target talker before recognition [[8]](#ref-8), [[15]](#ref-15), [[9]](#ref-9), [[2]](#ref-2), [[10]](#ref-10), [[3]](#ref-3). The paper concatenates speech and face encodings in time under one Transformer encoder.

**State of the art:** the 2026 follow-up keeps this encoder [[4]](#ref-4) [later]; 2026 real-video systems still recognize "for each target speaker" [[16]](#ref-16) [later].

Wu et al. already encoded the mixture and both lip streams jointly without separation [[5]](#ref-5), so the design is standard. Video moves single-talker WER only from 19.8% to 18.8% (Table 1). At 5 fps (Sec. 4.1) the faces probably supply onset timing more than phonetic detail.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video (LRS3 TED talks) mixed into one- to three-talker overlaps | Voiced audio-visual corpora | – | standard |
| M02 Training-only supervision | Transcripts, timestamp and face tags from the mixing script; pre-trained encoders | Paired transcripts | – | standard |
| M03 Training and adaptation | Pre-trained encoders fine-tuned end to end on mixed one- to three-talker data | Supervised training on simulated mixtures | – | standard |
| M04 Use-time action | Overt speech, one to three overlapping talkers, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; one 96x96 grayscale mouth crop per talker at 5 fps | Per-talker lip video with single- or multi-channel audio | – | standard |
| M06 Processing and decoding | One Transformer encoder over the mixture and all face streams concatenated in time, serialized decoder | Separation or masking per target talker, then recognition (6) | – | standard |
| M07 Lexicon and LM | No language model or lexicon | – | – | not applicable |
| M08 Output | One token sequence of start tag, end tag, face tag and words per utterance | One transcript per queried target face, no timestamps (6) | 27.9% VWER, two utterances, all on screen [[4]](#ref-4); best VTER there is this method re-run, 3.2% | ahead |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 transcripts; timing and face labels from the mixing script; every face speaks | Simulated mixtures of benchmark recordings | – | standard |
| M12 Evaluation | WER, new VWER and VTER on an own LRS3 resplit, one run each | WER on simulated mixtures | – | standard |
| M13 Device and cost | Claims the single model is much simpler; no parameter count, compute or latency | Cost figures where simplicity is claimed | – | not reported |

## Where the claims outrun the evidence

- "The proposed method outperforms the combined system in terms of both VTER and VWER" (Sec. 4.4): the VWER margins are 0.8 to 1.4 points with no spread (Table 1)<!--calc-->. In the follow-up this method scores 28.8% against 28.9% for a revised cascade, while the VTER lead survives (3.2% against 4.6%) [[4]](#ref-4); the drift from 26.7% to 28.8% is unexplained.
- The comparator is the authors' own "naive approach" (Sec. 4.3), not an earlier face-attributed design.
- Face assignment is eased in these mixtures, as the follow-up itself suggests [[4]](#ref-4): every face speaks, starts differ by at least 0.5 s, and padding with copied frames (Sec. 4.1) means a frozen face probably marks silence. The authors defer silent and off-screen faces (Sec. 4.4); a concurrent benchmark finds recognizers tuned to "consistently active speakers" [[17]](#ref-17) [concurrent], and later work argues that visual shortcuts let models bypass audio-visual binding [[14]](#ref-14).

## What the field needs next

- M11: test sets with silent faces, off-screen talkers and natural turn-taking, where onset order no longer identifies the speaker.
- M12: repeated runs and a published face-attributed baseline on the same mixtures.
- M05: full frame rate and shuffled face video, to show whether faces add words or only onsets.

## Questions for the authors

- How many mixtures and speakers are in the resplit test set?
- What is the run-to-run spread, and why does the follow-up report 28.8% VWER for this method?
- How is a silent face tagged?

## Appendix: literature search

Target first public 2025-08 (Interspeech 2025; no preprint found). Prior: before 2025-02-17; [concurrent]: 2025-02-17 to 2026-02-17; [later]: after. One population serves both topics.

Population (inclusion rule): audio-visual speech recognizers whose test input contains two or more simultaneously transcribed talkers (overlapped or multi-talker speech) and whose transcripts are tied to talkers, merged by real title, plus every decoder the target cites. Excluded: single-target systems that treat interfering speech as noise, multi-person video with one talker at a time [[18]](#ref-18), separation or extraction without transcription, active speaker detection or diarization without transcription, synthesis, datasets, perception studies and audio-only systems. Candidates: titles with a multi-talker and an audio-visual term, main texts (reference lists removed) with three or more multi-talker terms, an audio-visual term and an error-rate term, the target reference list, and the earlier MISP audio-visual diarization-and-recognition cascades that MISP 2025 describes: 101 candidate studies, every one decided, and every target reference decided. Included: 9 prior, 2 [concurrent], 5 [later]. Known-item recall: 2 of 2 cited overlapped-speech audio-visual recognizers with a record in the collection (1.0).

- M08, topic multi-talker-av-recognition-face-attributed-output. Inclusion rule: the population above, classified by how transcripts are attributed to faces and whether timing is output. Counts: slot-filled 3,271 unique studies; keyword matches 101 unique studies. Prior (per-study labels at the matching passage): one transcript per queried face 6 of 9; outputs fixed to faces by lip-stream order 1 of 9 [[5]](#ref-5); minimum-permutation scoring 1 of 9 [[15]](#ref-15); diarization-then-recognition cascade 1 of 9 [[3]](#ref-3); frame-level per-face activity scored from the recognizer 1 of 9 [[2]](#ref-2); utterance start and end from one model 0 of 9; one face-tagged sequence 0 of 9. Read: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[15]](#ref-15), [[4]](#ref-4), [[14]](#ref-14), [[13]](#ref-13). Known-item recall 1.0.
- M06, topic multi-talker-av-recognition-fusion-of-all-faces. Inclusion rule: the same population, classified by whether a separation or masking stage serves one target talker or one encoder takes the mixture and all faces. Counts: slot-filled 7,403 unique studies; keyword matches 101 unique studies. Prior: separation or masking per target talker 6 of 9 (5 face-conditioned, 1 diarization-guided); target-face fusion without separation 2 of 9 [[6]](#ref-6), [[7]](#ref-7); one encoder over the mixture and all lip streams 1 of 9 [[5]](#ref-5). Read: [[5]](#ref-5), [[2]](#ref-2), [[15]](#ref-15), [[4]](#ref-4). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Makishima, N., Kawata, N., Yamane, T., Ihori, M., Tanaka, T., Suzuki, S., et al. “Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video.” *Proc. Interspeech*, 2025, 1838-1842. doi:[10.21437/Interspeech.2025-451](https://doi.org/10.21437/Interspeech.2025-451). Target. [wiki: isca-makishima25b-unifiedav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima25b-unifiedav/article.md) [wiki: isca-makishima25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima25b_interspeech/article.md)
2. <a id="ref-2"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Proc. Interspeech*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). Prior; closest earlier face-attributed design. [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md) [wiki: isca-rose22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22_interspeech/article.md)
3. <a id="ref-3"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *arXiv preprint*, 2023. arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior; audio-visual diarization-then-recognition cascade (MISP 2022 AVDR). [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
4. <a id="ref-4"></a>Makishima, N., Yamada, S., Yamane, T., Ihori, M., Tanaka, T., Suzuki, S., et al. “Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants.” *Proc. Interspeech*, 2026, 6229-6233. doi:[10.21437/Interspeech.2026-1592](https://doi.org/10.21437/Interspeech.2026-1592). Later; same group; re-runs the target on the same split procedure with expanded data. [later] [wiki: isca-makishima26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima26b_interspeech/article.md)
5. <a id="ref-5"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Proc. Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Prior; joint encoder over mixture and both lip streams, outputs fixed to faces. [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
6. <a id="ref-6"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Proc. Interspeech*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). Prior. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
7. <a id="ref-7"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
8. <a id="ref-8"></a>Yu, J., Wu, B., Gu, R., Zhang, S., Chen, L., Xu, Y., et al. “Audio-Visual Multi-Channel Recognition of Overlapped Speech.” *Proc. Interspeech*, 2020, 3496-3500. doi:[10.21437/Interspeech.2020-2346](https://doi.org/10.21437/Interspeech.2020-2346). arXiv:[2005.08571](https://arxiv.org/abs/2005.08571). Prior. [wiki: arxiv-2005.08571](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08571/article.md) [wiki: isca-yu20f-avmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f-avmc/article.md) [wiki: isca-yu20f_avmcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f_avmcs/article.md)
9. <a id="ref-9"></a>Li, G., Yu, J., Deng, J., Liu, X., Meng, H. “Audio-Visual Multi-Channel Speech Separation, Dereverberation and Recognition.” *Proc. ICASSP*, 2022, 6042-6046. doi:[10.1109/ICASSP43922.2022.9747237](https://doi.org/10.1109/ICASSP43922.2022.9747237). arXiv:[2204.01977](https://arxiv.org/abs/2204.01977). Prior. [wiki: arxiv-2204.01977](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01977/article.md)
10. <a id="ref-10"></a>Li, G., Deng, J., Chen, Y., Geng, M., Hu, S., Li, Z., et al. “Joint Speaker Features Learning for Audio-visual Multichannel Speech Separation and Recognition.” *Proc. Interspeech*, 2024, 1925-1929. doi:[10.21437/Interspeech.2024-1063](https://doi.org/10.21437/Interspeech.2024-1063). Prior. [wiki: isca-li24v-multichannelav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24v-multichannelav/article.md)
11. <a id="ref-11"></a>Kanda, N., Gaur, Y., Wang, X., Meng, Z., Yoshioka, T. “Serialized Output Training for End-to-End Overlapped Speech Recognition.” *Proc. Interspeech*, 2020, 2797-2801. doi:[10.21437/Interspeech.2020-999](https://doi.org/10.21437/Interspeech.2020-999). Prior; audio-only serialized output the target extends.
12. <a id="ref-12"></a>Makishima, N., Suzuki, K., Suzuki, S., Ando, A., Masumura, R. “Joint Autoregressive Modeling of End-to-End Multi-Talker Overlapped Speech Recognition and Utterance-Level Timestamp Prediction.” *Proc. Interspeech*, 2023, 2913-2917. doi:[10.21437/Interspeech.2023-564](https://doi.org/10.21437/Interspeech.2023-564). Prior; same group, audio-only timestamp tokens.
13. <a id="ref-13"></a>Gao, M., Wu, S., Chen, H., Du, J., Lee, C., Watanabe, S., et al. “The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition.” *Proc. Interspeech*, 2025, 1888-1892. doi:[10.21437/Interspeech.2025-2017](https://doi.org/10.21437/Interspeech.2025-2017). arXiv:[2505.13971](https://arxiv.org/abs/2505.13971). Concurrent. [concurrent] [wiki: isca-gao25g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao25g_interspeech/article.md) [wiki: arxiv-2505.13971](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13971/article.md)
14. <a id="ref-14"></a>Bai, D., Wei, X., Ma, Z. “HumanOmni-Speaker: Identifying Who said What and When.” *arXiv preprint*, 2026. arXiv:[2603.21664](https://arxiv.org/abs/2603.21664). Later. [later] [wiki: arxiv-2603.21664](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21664/article.md)
15. <a id="ref-15"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-End Audio-Visual Speech Recognition for Overlapping Speech.” *Proc. Interspeech*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Prior. [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
16. <a id="ref-16"></a>Nguyen, T., Li, Z., Niehues, J., Waibel, A. “From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios.” *arXiv preprint*, 2026. arXiv:[2608.08510](https://arxiv.org/abs/2608.08510). Later. [later] [wiki: arxiv-2608.08510-mcorec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.08510-mcorec/article.md) [wiki: arxiv-2608.08510](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.08510/article.md)
17. <a id="ref-17"></a>Nguyen, T., Pham, N., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Proc. Interspeech*, 2025, 1828-1832. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cocktail-party-audio-visual-speech-recognition) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: isca-nguyen25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b_interspeech/article.md) [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md)
18. <a id="ref-18"></a>Braga, O., Makino, T., Siohan, O., Liao, H. “End-to-End Multi-Person Audio/Visual Automatic Speech Recognition.” *Proc. ICASSP*, 2020, 6994-6998. doi:[10.1109/ICASSP40776.2020.9053974](https://doi.org/10.1109/ICASSP40776.2020.9053974). Prior; cited by the target; one talker at a time.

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
- [`components/M06/multi-talker-av-recognition-fusion-of-all-faces.csv`](../../components/M06/multi-talker-av-recognition-fusion-of-all-faces.csv): M06 topic "multi-talker-av-recognition-fusion-of-all-faces", every candidate paper with its decision (7403 slot-filled, 101 pattern match, usual design in 6, 4 read in full)
- [`components/M08/multi-talker-av-recognition-face-attributed-output.csv`](../../components/M08/multi-talker-av-recognition-face-attributed-output.csv): M08 topic "multi-talker-av-recognition-face-attributed-output", every candidate paper with its decision (3271 slot-filled, 101 pattern match, usual design in 6, 7 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
