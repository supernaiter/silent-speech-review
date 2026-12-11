# Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses

Sungnyun Kim, Kangwook Jang, Sungwoo Cho, Joon Son Chung, Hoirin Kim, Se-Young Yun. Findings of ACL 2026 (arXiv preprint 2025). [doi:10.18653/v1/2026.findings-acl.26](https://doi.org/10.18653/v1/2026.findings-acl.26) · [arXiv:2510.13281](https://arxiv.org/abs/2510.13281)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (LRS2, LRS3, MuAViC) | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Transcripts; corruption masks label segment reliability | Transcripts |  | ● Standard (Reliability labels from the corruption generator.) |
| M03 Train / calibrate | Frozen Whisper and BRAVEn heads; LoRA-tuned LLM | Frozen recognisers, LoRA-tuned LLM |  | ● Standard (Baselines trained on SNR ≥ 0 dB only.) |
| M04 Use-time act | Voiced speech; synthetic corruption at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video plus single microphone | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Clean/Noisy/Mixed token per 0.4 s per stream, as prompt text | No time-resolved reliability estimate (217); 12 weight fusion by it | 217 of 237 | ● Standard (About 1 point WER; no effect on one stream alone.) |
| M07 Runtime aids | LLM composes separate ASR and VSR 5-best lists | No LLM second pass (234); LLM correction of one list in 3 | 234 of 237 | ▲ Ahead (24.6% to 14.2% against the audio-only corrector (trained on SNR ≥ 0 dB only).) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset transcripts | Dataset transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | WER per noise type, no run spread, no end-to-end AVSR baseline | WER on LRS2 or LRS3 with added noise |  | ● Standard (Main multilingual table shows 4 of 8 languages.) |
| M13 Hardware & limits | Two beam searches plus LLM; latency not measured | Often not reported |  | ✕ Not reported (Slower than one end-to-end model (authors).) |

</details>

## Verdict

On LRS2 with both streams corrupted, DualHyp with reliability prompts reached 13.2% WER at publication, a new best among LLM error correctors run under that protocol, against 23.3% for the strongest baseline the authors reimplemented (GER on Auto-AVSR hypotheses, Table 3a) [[1]](#ref-1); today the best on the same protocol is 7.9%, the same framework with a larger LLM on an end-to-end robust AVSR head in the first author's [concurrent] dissertation, where that head alone scores 13.6% and one-list correction on it 9.0% [[2]](#ref-2). The changed second pass (M07), an LLM composing separate ASR and VSR N-best lists, is ahead: the three earlier AVSR systems with LLM correction each correct one recogniser's list (Appendix) [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), and against the audio-only corrector with the same LLM (trained on SNR ≥ 0 dB audio only, Appendix B.3) WER falls from 24.6% to 14.2%. The reliability tokens (M06) are standard: reliability-guided fusion appears in 12 earlier AVSR systems (Appendix) [[6]](#ref-6), [[7]](#ref-7), and as prompt text it buys about one point. The main overreach is the baseline set: the headline 57.7% gain is against zero-shot Whisper, and no end-to-end AVSR model trained under the adopted protocol is compared, although one matches DualHyp on LRS2 (13.6% against 13.2%) and is 2.6 times better on LRS3 (4.0% against 10.5%) [[2]](#ref-2)<!--calc-->.

## Against the field, component by component

### M07 Use-time second pass: LLM composition of separate ASR and VSR hypotheses

**Usual approach:** three of 237 earlier AVSR studies correct recogniser output with an LLM, each from the N-best list of one recogniser, with lip or audio-visual features added in embedding space (LipGER, AVGER) or by token-level late fusion (UADF, whose AVSR experiment late-fuses a separate lip-reading model) [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) (Appendix); separate recognisers were combined below the text level, e.g. by a decision fusion net [[7]](#ref-7).

**State of the art:** 7.9% WER on LRS2 under the Table 3a protocol, DualHyp with reliability prompts and Llama-3.2-3B on an end-to-end CAV-MoHAVE head, 2025 [concurrent] [[2]](#ref-2), against 12.3% here with the same LLM (13.2% with TinyLlama); on LRS3, 3.4% against 10.5%.

With a zero-shot Whisper head the gain belongs to the second stream. With the same LLM, the audio-only corrector reaches 24.6% and DualHyp 14.2%, a 42% relative cut<!--calc-->, against 22.6% for ten hypotheses from one audio-visual recogniser (Table 8). ROVER over the same two lists gives 22.0% (Findings version), so the LLM removes about 35% of its errors [[1]](#ref-1)<!--calc-->. LISA composed candidates of several EMG recognisers of one modality with an LLM [[8]](#ref-8); among the 237 earlier AVSR studies the target is the earliest to feed separate audio and visual hypotheses to an LLM (Appendix), and it beats the reimplemented LipGER by 11.5 points<!--calc-->, repeated on LRS3 and under visual corruption (Tables 3b, 14). Verdict: ahead. As the authors note (Limitations), accuracy is bounded by the recognisers: on a robust end-to-end head, one-list LLM correction already cuts WER from 13.6% to 9.0% on LRS2, and composing the lists adds 9.0% to 7.9% (3.7% to 3.4% on LRS3) [[2]](#ref-2)<!--calc-->.

### M06 Stream reliability passed to the LLM

**Usual approach:** a use-time estimate of each stream's time-varying reliability that weights features or decisions inside the recogniser, in 12 of 237 earlier AVSR studies, such as AV-RelScore [[6]](#ref-6) and a reliability-driven decision fusion net [[7]](#ref-7); none of them passes it to an LLM as text (Appendix). RelPrompt sends one of three tokens (Clean, Noisy, Mixed) per 0.4 s segment for each stream, trained from synthetic corruption masks (Sec. 4.1). The audio-only precedent, RobustGER, conditions the LLM on one utterance-level noise embedding (24.5% in Table 3a) [[9]](#ref-9).

**State of the art:** the 2025 result of 7.9% on LRS2 above, which uses these tokens [[2]](#ref-2).

Gains are small: 14.2% to 13.2%, 11.9% to 11.3%, 12.9% to 12.3% with Llama-3.2, and 11.5% to 9.9% with noisy audio and clean video (Tables 3, 4, 5), with no repeated runs. On the audio stream alone the Findings version gives 24.5% against 24.6% [[1]](#ref-1), so the tokens matter only when a second list exists. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS2, LRS3, MuAViC) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; corruption masks label segment reliability | Transcripts | – | standard |
| M03 Training and adaptation | Frozen Whisper and BRAVEn heads; LoRA-tuned LLM | Frozen recognisers, LoRA-tuned LLM | – | standard |
| M04 Use-time action | Voiced speech; synthetic corruption at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus single microphone | Camera plus microphone | – | standard |
| M06 Processing and decoding | Clean/Noisy/Mixed token per 0.4 s per stream, as prompt text | No time-resolved reliability estimate (217); 12 weight fusion by it (217) | 7.9% WER, corrupted LRS2 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | LLM composes separate ASR and VSR 5-best lists | No LLM second pass (234); LLM correction of one list in 3 (234) | 7.9% WER, corrupted LRS2 [[2]](#ref-2) | ahead |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Dataset transcripts | Dataset transcripts | – | standard |
| M12 Evaluation | WER per noise type, no run spread, no end-to-end AVSR baseline | WER on LRS2 or LRS3 with added noise | – | standard |
| M13 Device and cost | Two beam searches plus LLM; latency not measured | Often not reported | – | not reported |

## Where the claims outrun the evidence

- No matched end-to-end robust AVSR baseline. The paper adopts the CAV2vec protocol (Sec. 5.1) [[10]](#ref-10) but compares only with Whisper and LLM correctors, not with CAV-MoHAVE trained on the same data [[2]](#ref-2). Against the audio-only corrector, the abstract's "up to 57.7%" (Table 3b) is 52.7%<!--calc-->.
- The correction baselines saw only SNR ≥ 0 dB audio in training (Appendix B.3); the authors report that same-data training made them worse by up to 5 points, so the 10-point gap survives.
- Sec. 5.4 reports wins in three of four MuAViC languages; Table 13 shows DualHyp worse than Whisper in five of eight. The authors attribute this to the ASR-VSR gap (Appendix D.3), which limits the multilingual claim of Sec. 1 to languages with a usable VSR model.

## What the field needs next

- M07: report repeated runs of the head-swap comparison, with and without the second list.
- M06: test reliability tokens on corruption outside the training generator.
- M13: report latency of two beam searches at beam 50 plus LLM decoding, which the authors concede is slower than one end-to-end model (Limitations).

## Questions for the authors

- For LRS2, was BRAVEn-large fine-tuned on LRS2?
- Why was CAV2vec, whose protocol the paper follows, not an end-to-end baseline?

## Appendix: literature search

- M07, topic "avsr-separate-recognizer-hypothesis-composition". Inclusion rule: AVSR and lip-reading decoders whose study record names audio-visual speech recognition (349 unique studies by pattern match on the study record, 119 slot-filled in M07 across the collection; target, 24 non-decoders and 3 duplicate records excluded; 321 included), each labelled by its use-time second pass (none or external language model; LLM correction of one recogniser N-best list; decision-level fusion of separate recognisers; LLM composition of separate audio and visual N-best lists). Dated against 2025-10: 237 prior, 38 [concurrent], 25 [later], 21 date unresolved. Design labels: LLM correction of one N-best list 3 of 237 prior (UADF [[3]](#ref-3), LipGER [[4]](#ref-4), AVGER [[5]](#ref-5), all read); LLM composition of separate audio and visual lists 0 of 237; the other 234 name no LLM correction (keyword absence)<!--calc-->. The absence rests on the 237 design labels; a phrase search over the whole collection matched 0 of 4 known LLM-over-hypotheses systems and is not used. Known-item recall 1.0 (3 of 3). Read: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[7]](#ref-7), [[10]](#ref-10), [[2]](#ref-2).
- M06, topic "avsr-time-resolved-modality-reliability". Inclusion rule: same population (349 unique studies by pattern match), labelled by whether the system estimates each stream's reliability over time at use time and uses it to guide fusion, and whether the estimate is passed to an LLM as text; fixed or oracle weights and related-work mentions do not count. All 21 prior keyword matches were read at the matching passage: 12 use-time reliability estimates, 7 mentions or fixed weights, 2 non-decoders (excluded before the 237); one further match on the LLM keyword was false, so the audit label for mentions, fixed weights and false matches holds 8; reliability passed to an LLM 0 of 237 prior. Known-item recall 1.0 (2 of 2). Read: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2).
- Target versions: arXiv v1 (15 Oct 2025) is the fixed version; v2, the Findings version, leaves the headline numbers unchanged and adds the ROVER and audio-only RelPrompt rows cited above.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, S., Jang, K., Cho, S., Chung, J. S., Kim, H., Yun, S. “Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses.” *Findings of the Association for Computational Linguistics: ACL 2026*, 2026, 544–564. doi:[10.18653/v1/2026.findings-acl.26](https://doi.org/10.18653/v1/2026.findings-acl.26). arXiv:[2510.13281](https://arxiv.org/abs/2510.13281). Values from arXiv v1 (15 Oct 2025); v2 is the Findings version. [wiki: arxiv-2510-13281-twoheads](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-13281-twoheads/article.md) [wiki: arxiv-2510.13281](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.13281/article.md)
2. <a id="ref-2"></a>Kim, S. “Scalable Frameworks for Real-World Audio-Visual Speech Recognition.” *PhD dissertation, KAIST (arXiv preprint)*, 2025. arXiv:[2512.14083](https://arxiv.org/abs/2512.14083). Dissertation of the target's first author; Tables 6.2 and 6.3. [concurrent] [wiki: arxiv-2512.14083](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083/article.md) [wiki: arxiv-2512.14083-scalableavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083-scalableavsr/article.md)
3. <a id="ref-3"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
4. <a id="ref-4"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024, 1920–1924. doi:[10.21437/interspeech.2024-1918](https://doi.org/10.21437/interspeech.2024-1918). Prior. [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
5. <a id="ref-5"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Prior. [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
6. <a id="ref-6"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783–18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Prior. [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md) [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md)
8. <a id="ref-8"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; outside the AVSR population (EMG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
9. <a id="ref-9"></a>Hu, Y., Chen, C., Yang, C. H., Li, R., Zhang, C., Chen, P., et al. “Large Language Models are Efficient Learners of Noise-Robust Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2401.10446](https://arxiv.org/abs/2401.10446). Prior; audio-only, outside the AVSR population.
10. <a id="ref-10"></a>Kim, S., Cho, S., Bae, S., Jang, K., Yun, S. “Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation.” *International Conference on Learning Representations (ICLR)*, 2025. arXiv:[2504.18539](https://arxiv.org/abs/2504.18539). Prior; the target adopts its corruption protocol. [wiki: arxiv-2504.18539](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.18539/article.md)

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
- [`components/M06/avsr-time-resolved-modality-reliability.csv`](../../components/M06/avsr-time-resolved-modality-reliability.csv): M06 topic "avsr-time-resolved-modality-reliability", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 217, 3 read in full)
- [`components/M07/avsr-separate-recognizer-hypothesis-composition.csv`](../../components/M07/avsr-separate-recognizer-hypothesis-composition.csv): M07 topic "avsr-separate-recognizer-hypothesis-composition", every candidate paper with its decision (119 slot-filled, 349 pattern match, usual design in 234, 7 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
