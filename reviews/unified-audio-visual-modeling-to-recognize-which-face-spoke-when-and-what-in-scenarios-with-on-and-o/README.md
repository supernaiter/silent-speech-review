# Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants

Naoki Makishima, Suzuka Yamada, Taiga Yamane, Mana Ihori, Tomohiro Tanaka, Satoshi Suzuki, Shota Orihashi, Ryo Masumura. Interspeech 2026, pp. 6229-6233. DOI: [10.21437/Interspeech.2026-1592](https://doi.org/10.21437/Interspeech.2026-1592)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3 TED video mixed into one- to three-utterance overlaps | Voiced audio-visual corpora |  | ● Standard (Simulated overlaps of single-talker recordings.) |
| M02 Teacher signal | Transcripts, time, face and off-screen tags from the mixing script | Paired transcripts |  | ● Standard (Labels come free from simulation.) |
| M03 Train / calibrate | 2025 pre-training; trained without, then with off-screen talkers | Supervised training on simulated mixtures |  | ● Standard (The conventional model never sees off-screen data.) |
| M04 Use-time act | Overt speech, offline | Overt speech, offline |  | ● Standard (–) |
| M05 Sensing | Single-channel audio; 96x96 mouth crops at 5 fps, three faces per training sample | Per-talker lip video |  | ● Standard (Short videos padded with copied frames.) |
| M06 Decoding | One encoder over mixture and face streams, serialized decoder (as in 2025) | Separation or masking per target talker, then recognition |  | ● Standard (Unchanged from the 2025 model.) |
| M07 Runtime aids | No language model or lexicon | – |  | – Not applicable (No external model used.) |
| M08 Output | Face tag per utterance, or [None] for a talker with no visible face | Every transcript tied to a visible or queried face | 11 of 11 | ▲ Ahead (Off-screen label new among overlapped-speech recognizers.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 transcripts; labels from the mixing script | Simulated mixtures of benchmark recordings |  | ● Standard (Off-screen talkers simulated by withholding the face video.) |
| M12 Evaluation | WER, VWER, VTER on an own resplit, one run each | WER on simulated mixtures |  | ● Standard (Test-set size and on/off-screen pattern shares not stated.) |
| M13 Hardware & limits | No cost claim | – |  | – Not applicable (No deployment claim.) |

</details>

## Verdict

On two-utterance LRS3 mixtures with off-screen talkers, the method reaches 30.4% visual word error rate (VWER) and 3.5% visual time error rate (VTER), the first result from a single overlapped-speech recognizer on that condition and still the only one (Appendix), against 34.8% and 6.4% for the authors' own lip-movement cascade [[1]](#ref-1). Its one change, a [None] face tag for a talker with no visible face, is ahead by design within overlapped-speech recognition: none of the 11 earlier multi-talker audio-visual recognizers can label such a talker (Appendix), though subtitling cascades named non-visible speakers [[2]](#ref-2) and diarization modelled face visibility [[3]](#ref-3). The gain is in attribution only: plain WER with off-screen talkers is 25.8% for both systems at two utterances, and with every face on screen the method is within 1 point of the model it extends [[4]](#ref-4), 27.9% against 28.8% VWER and 3.6% against 3.2% VTER for two utterances (Table 1). At one utterance the claim to beat both baselines does not hold: both systems attribute every word correctly (VWER equals WER), and the cascade is 0.2 points lower on WER<!--calc-->. Off-screen talkers are simulated by withholding face tracks; real occlusion is untested.

## Against the field, component by component

### M08 Output: a tag for talkers with no visible face

**Usual approach:** all 11 earlier multi-talker audio-visual recognizers tie every transcript to a visible or queried face and have no output for a talker without one (Appendix): per-face decoding [[5]](#ref-5), [[6]](#ref-6), lip-stream order [[7]](#ref-7) or best-permutation scoring [[8]](#ref-8), a face-tagged sequence in which every face speaks [[4]](#ref-4), and diarization-then-recognition cascades on panoramic video of all participants [[9]](#ref-9), [[10]](#ref-10). The paper lets any number of utterances take [None] (Sec. 3.2).

**State of the art:** in 2026 this paper holds the only off-screen result from a recognizer of overlapped speech (Appendix). Subtitling cascades on TV episodes name speakers whether or not they are visible [[2]](#ref-2), [[11]](#ref-11), but transcribe one talker per segment and report diarization error. With all faces on screen the 2025 model re-run keeps the best VTER (3.2% against 3.6%) and this paper the best VWER (27.9% against 28.8%, Table 1). A [concurrent] omni-modal model emits who-when-what records with no off-screen label [[12]](#ref-12).

The 2025 paper had left scenes where "the speakers not included in the video speak" to future work [[4]](#ref-4); Nguyen et al. added silent visible faces, not faceless talkers [[13]](#ref-13). Audio-visual diarization handled off-screen speech before, as the authors note in Section 1; AVR-Net, from the AVA-AVD paper they cite [[14]](#ref-14), and AFL-Net [[3]](#ref-3) carry a face-visibility embedding. Moving it into a recognizer's output holds at two and three utterances: against the cascade, VWER falls by 4.4 and 2.3 points (12.6% and 5.1% relative) and VTER by 2.9 and 1.3 points (45% and 16% relative)<!--calc-->. WER is 25.8% for both systems at two utterances and 33.7% against 33.4% at three (Table 1). The WER-to-VWER gap grows from 2.5 points on screen to 4.6 with off-screen talkers at two utterances, and from 4.5 to 8.9 at three<!--calc-->, which the authors trace to the loss of lip-onset order (Sec. 4.4). Verdict: ahead by design, at two talker counts on one simulated corpus.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3 TED video mixed into one- to three-utterance overlaps | Voiced audio-visual corpora | – | standard |
| M02 Training-only supervision | Transcripts, time, face and off-screen tags from the mixing script | Paired transcripts | – | standard |
| M03 Training and adaptation | 2025 pre-training; trained without, then with off-screen talkers | Supervised training on simulated mixtures | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; 96x96 mouth crops at 5 fps, three faces per training sample | Per-talker lip video | – | standard |
| M06 Processing and decoding | One encoder over mixture and face streams, serialized decoder (as in 2025) | Separation or masking per target talker, then recognition | – | standard |
| M07 Lexicon and LM | No language model or lexicon | – | – | not applicable |
| M08 Output | Face tag per utterance, or [None] for a talker with no visible face | Every transcript tied to a visible or queried face (11) | Off-screen, two utterances: this paper only, 30.4% VWER, 3.5% VTER; all on screen: 27.9% VWER (this paper), 3.2% VTER (2025 model re-run) [[4]](#ref-4) | ahead |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 transcripts; labels from the mixing script | Simulated mixtures of benchmark recordings | – | standard |
| M12 Evaluation | WER, VWER, VTER on an own resplit, one run each | WER on simulated mixtures | – | standard |
| M13 Device and cost | No cost claim | – | – | not applicable |

## Where the claims outrun the evidence

- "The proposed method outperforms conventional methods both in VWER and VTER when off-screen speakers are included" (Sec. 4.4) holds at two and three utterances only (Table 1). Besides the authors' own "naive approach" (Sec. 4.3), the conventional model "was trained only with videos of visible speaking and non-speaking participants" (Sec. 4.3), so its 71.9% VWER, given "for reference" (Sec. 4.4), shows an untrained condition, not a weaker design.
- "Almost the same performance" on screen (Sec. 4.4) covers losses of 0.9 VWER and 0.6 VTER points at one utterance and 0.4 VTER at two<!--calc-->; with one run each and no test-set size (Table 1), neither parity nor loss is resolved.
- The same 2025 model scored 26.7% VWER and 1.5% VTER for two talkers in its own paper [[4]](#ref-4) and 28.8% and 3.2% here (Table 1); the added non-speaking visible faces (Sec. 4.3) and the expanded data (Sec. 1) are the likely cause, and the 0.5 s start separation of the 2025 setup is no longer stated (Sec. 4.1).
- Simulation eases association: the authors concede on-screen faces can be matched "in the order of lip movement onset" (Sec. 4.4), and padded copied frames are read as silence by the cascade's detector (Sec. 4.3).

## What the field needs next

- M11: test sets with real off-screen talkers, such as broadcast drama or one-camera meetings.
- M08: separate labels for several off-screen talkers, using diarization's face-visibility embeddings [[3]](#ref-3).
- M12: repeated runs, the test-set size, and a conventional model trained on the off-screen mixtures with faceless utterances removed.
- M05: distractor faces whose lips move to unrelated speech.

## Questions for the authors

- How many test mixtures and speakers are there, and what share of each on- and off-screen pattern?
- Are non-speaking participants clips with moving lips, or still frames?
- What is the run-to-run spread of VWER and VTER?

## Appendix: literature search

Target first public 2026-09 (Interspeech 2026, 27 September to 1 October 2026; no preprint found). Months compared: prior 2026-02 or earlier; [concurrent] 2026-03 to 2027-03; [later] after. HumanOmni-Speaker (arXiv v1 2026-03-23) is 6 months and 4 days before the target's issue date (2026-09-27): inside the window by month, outside by day; no verdict depends on it.

- M08, topic multi-talker-av-recognition-face-attributed-output. Inclusion rule: audio-visual recognizers whose test input holds two or more simultaneously transcribed talkers and whose transcripts are tied to talkers, merged by real title, plus every decoder the target cites; classified by whether the output can mark a transcribed talker as having no visible face. Excluded: character-aware subtitling cascades that name visible and non-visible speakers but transcribe one talker per segment [[2]](#ref-2), [[11]](#ref-11), audio-visual diarization or active speaker detection without transcription, single-talker recognition with occluded lips, separation without transcription, synthesis, datasets and perception studies. Counts: slot-filled 3,271 unique studies; keyword matches 101 candidate studies, every one decided, and all 33 target references decided. Included: 11 prior, 2 [concurrent] (USTC-NERCSLIP MCoRec systems, HumanOmni-Speaker), 2 date unresolved (CHiME-9 MCoRec system descriptions, 2026). Per-study labels, prior: off-screen or no-face label 0 of 11; every transcript tied to a visible or queried face 11 of 11; silent visible faces in test 1 of 11 [[13]](#ref-13); one face-tagged sequence 1 of 11 [[4]](#ref-4). Both [concurrent] works also lack the label. Absence check over the main text of every record (off-screen, offscreen, out of camera or frame or view, invisible speaker, absent from the video; widened to occlusion and no-visible-face terms for the 101 candidates): 68 records hit; recognizers among them are the target and two [concurrent] works that name off-screen speech as a difficulty without labelling it; diarization handles it with a face-visibility embedding [[3]](#ref-3). Read: [[2]](#ref-2), [[11]](#ref-11), [[4]](#ref-4), [[13]](#ref-13), [[3]](#ref-3), [[12]](#ref-12), [[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0 (5 of 5 cited multi-talker recognizers with a record in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Makishima, N., Yamada, S., Yamane, T., Ihori, M., Tanaka, T., Suzuki, S., et al. “Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants.” *Proc. Interspeech*, 2026, 6229-6233. doi:[10.21437/Interspeech.2026-1592](https://doi.org/10.21437/Interspeech.2026-1592). Target. [wiki: isca-makishima26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima26b_interspeech/article.md)
2. <a id="ref-2"></a>Korbar, B., Huh, J., Zisserman, A. “Look, Listen and Recognise: Character-Aware Audio-Visual Subtitling.” *Proc. ICASSP*, 2024, 2975-2979. doi:[10.1109/ICASSP48485.2024.10446480](https://doi.org/10.1109/ICASSP48485.2024.10446480). arXiv:[2401.12039](https://arxiv.org/abs/2401.12039). Prior; subtitling cascade that names visible and non-visible speakers.
3. <a id="ref-3"></a>Yin, Y., Li, X., Shan, Y., Zou, Y. “AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Diarization in the Wild.” *Proc. Interspeech*, 2024, 42-46. doi:[10.21437/Interspeech.2024-764](https://doi.org/10.21437/Interspeech.2024-764). Prior; audio-visual diarization with off-screen speakers. [wiki: isca-yin24-aflnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yin24-aflnet/article.md)
4. <a id="ref-4"></a>Makishima, N., Kawata, N., Yamane, T., Ihori, M., Tanaka, T., Suzuki, S., et al. “Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video.” *Proc. Interspeech*, 2025, 1838-1842. doi:[10.21437/Interspeech.2025-451](https://doi.org/10.21437/Interspeech.2025-451). Prior; same group; the method the target extends. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-audio-visual-modeling-for-recognizing-which-face-spoke-when-and-what-in-multi-talker-overlap) [wiki: isca-makishima25b-unifiedav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima25b-unifiedav/article.md) [wiki: isca-makishima25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima25b_interspeech/article.md)
5. <a id="ref-5"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Proc. Interspeech*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). Prior. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
6. <a id="ref-6"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Proc. Interspeech*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). Prior. [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md) [wiki: isca-rose22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22_interspeech/article.md)
7. <a id="ref-7"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Proc. Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Prior. [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
8. <a id="ref-8"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-End Audio-Visual Speech Recognition for Overlapping Speech.” *Proc. Interspeech*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Prior. [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
9. <a id="ref-9"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *arXiv preprint*, 2023. arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior; audio-visual diarization-then-recognition cascade. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
10. <a id="ref-10"></a>Gao, M., Wu, S., Chen, H., Du, J., Lee, C., Watanabe, S., et al. “The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition.” *Proc. Interspeech*, 2025, 1888-1892. doi:[10.21437/Interspeech.2025-2017](https://doi.org/10.21437/Interspeech.2025-2017). arXiv:[2505.13971](https://arxiv.org/abs/2505.13971). Prior. [wiki: isca-gao25g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao25g_interspeech/article.md) [wiki: arxiv-2505.13971](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13971/article.md)
11. <a id="ref-11"></a>Huh, J., Zisserman, A. “Character-Aware Audio-Visual Subtitling in Context.” *Proc. ACCV*, 2024, 365-383. doi:[10.1007/978-981-96-0908-6_21](https://doi.org/10.1007/978-981-96-0908-6_21). arXiv:[2410.11068](https://arxiv.org/abs/2410.11068). Prior; audio-only identity when the face is not visible.
12. <a id="ref-12"></a>Bai, D., Wei, X., Ma, Z. “HumanOmni-Speaker: Identifying Who said What and When.” *arXiv preprint*, 2026. arXiv:[2603.21664](https://arxiv.org/abs/2603.21664). Concurrent; omni-modal who-when-what records. [concurrent] [wiki: arxiv-2603.21664](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21664/article.md)
13. <a id="ref-13"></a>Nguyen, T., Pham, N., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Proc. Interspeech*, 2025, 1828-1832. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). Prior; silent visible faces. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cocktail-party-audio-visual-speech-recognition) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: isca-nguyen25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b_interspeech/article.md) [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md)
14. <a id="ref-14"></a>Xu, E. Z., Song, Z., Tsutsui, S., Feng, C., Ye, M., Shou, M. Z. “AVA-AVD: Audio-visual Speaker Diarization in the Wild.” *Proc. ACM Multimedia*, 2022, 3838-3847. doi:[10.1145/3503161.3548027](https://doi.org/10.1145/3503161.3548027). arXiv:[2111.14448](https://arxiv.org/abs/2111.14448). Prior; introduces AVR-Net; cited by the target as [16].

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
- [`components/M08/multi-talker-av-recognition-face-attributed-output.csv`](../../components/M08/multi-talker-av-recognition-face-attributed-output.csv): M08 topic "multi-talker-av-recognition-face-attributed-output", every candidate paper with its decision (3271 slot-filled, 101 pattern match, usual design in 6, 7 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
