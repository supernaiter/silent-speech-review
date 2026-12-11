# Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing

Zehua Liu, Xiaolou Li, Li Guo, Lantian Li, Dong Wang. APSIPA ASC, 2025 (first public as an arXiv preprint, May 2025). [doi:10.1109/APSIPAASC65261.2025.11249408](https://doi.org/10.1109/APSIPAASC65261.2025.11249408) [arXiv:2506.02012](https://arxiv.org/abs/2506.02012)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced broadcast speech video, one speaker | Voiced speech corpora |  | ● Standard (No training-time action.) |
| M02 Teacher signal | Character transcripts | Text labels |  | ● Standard (Text targets only.) |
| M03 Train / calibrate | QLoRA on the LLM; challenge baseline encoder | Supervised fine-tuning |  | ● Standard (Encoder freezing not stated.) |
| M04 Use-time act | Voiced speech; video plus preceding transcript | Voiced speech, video only at test |  | ● Standard (Context comes from the audio track.) |
| M05 Sensing | 96x96 lip crops | Mouth crops |  | ● Standard (Unchanged.) |
| M06 Decoding | Qwen2.5 7B-32B decoder | CTC/attention; 5 of 5 earlier systems on this set | 5 of 5 | ● Standard (Follows VSP-LLM; sizes compared in Llama-AVSR.) |
| M07 Runtime aids | Preceding 30-s ASR transcript; 4-pass refinement | No text beyond the current clip |  | ▲ Ahead (No earlier lip-only recognizer takes one (Appendix).) |
| M08 Output | Chinese characters | Characters |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | 2,881 clips, the official Eval count | Official challenge partitions |  | ● Standard (Hours misreported (10 h vs 8.41 h).) |
| M12 Evaluation | One CER per configuration | One number per system |  | ● Standard (Baseline weaker than its source.) |
| M13 Hardware & limits | No cost of 32B or four passes | Mostly not reported |  | ✕ Not reported (Four passes multiply cost.) |

</details>

## Verdict

On the 2,881-clip test set, which matches the official CNVSRC-Single evaluation set in clip count, the best result, 38.18% CER with a 32B LLM decoder, preceding transcripts and iterative decoding [[1]](#ref-1), was 7.71 points behind the 30.47% NPU-ASLP had reported nine months earlier on challenge data without an LLM or context, and 3.91 points behind their best single system (34.27%) [[2]](#ref-2)<!--calc-->; the challenge report gives 30.06% in the open track [[3]](#ref-3), and no later study in the Appendix reports this set. The LLM decoder (M06) is standard: it follows VSP-LLM [[4]](#ref-4), and Llama-AVSR had compared LLM sizes for lip reading [[5]](#ref-5). Feeding the decoder a transcript of the preceding discourse (M07) is ahead by design, since none of 440 earlier visual or audio-visual recognition studies gives a lip-only recognizer such a transcript (Appendix), and lowers test CER by 2.00 and 2.92 points<!--calc-->. That transcript is ASR output from the raw broadcast's audio, which a silent user cannot supply and which lies outside the released challenge data, whose evaluation audio was withheld [[3]](#ref-3); the authors state that the context is "presumed to be available" (Sec. 2.4). The weakest point is the baseline: no context-free LLM row (best 41.86%) beats the 39.66% of the system whose encoder the paper uses [[3]](#ref-3).

## Against the field, component by component

### M06 Processing and decoding: LLM decoder and its size

**Usual approach:** A decoder trained with the recognizer, typically joint CTC/attention; all five earlier published systems on this evaluation set use one [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8) [[9]](#ref-9) [[2]](#ref-2), and only 4 of 440 earlier visual or audio-visual recognition studies decode with a pretrained LLM (Appendix).

**State of the art:** On this set, 30.47% CER (2024) from a vote over eight CTC/attention systems and 34.27% for one, both without an LLM [[2]](#ref-2); the paper's best context-free LLM decoder reaches 41.86%, behind even GUA-Speech's 38.09% from 2023 [[7]](#ref-7). On size, the [concurrent] Omni-AVSR (2025) finds that performance improves with LLM size up to 32B, with larger gains for VSR, but favours 1-3B models for cost [[10]](#ref-10), and the [concurrent] Jain and Harte (2025) find limited gains from scaling [[11]](#ref-11).

Llama-AVSR had compared TinyLlama with Llama3.1-8B for lip reading (28.3% against 25.3% WER on LRS3) and found for ASR that 8B beat Llama2-13B [[5]](#ref-5). The target's Table 1 gives 45.20, 42.94 and 42.50% for 7B, 14B and 32B: 2.26 points for the first doubling, 0.44 for the next step<!--calc-->, and the 32B-Instruct row changes tuning, not size. That is diminishing returns from three sizes with one run each, not a scaling law. Verdict: standard.

### M07 Lexicon and LM: preceding transcript and self-refinement

**Usual approach:** Each clip is decoded from its video alone, with at most a language model over the current utterance; the two earlier designs among 440 visual or audio-visual recognition studies that add text at use time take it from on-screen slides for audio-led recognition [[12]](#ref-12) [[13]](#ref-13), and none gives a lip-only recognizer a transcript of preceding discourse (Appendix). The paper puts the ASR transcript of the preceding 30 seconds (182 characters on average) into the prompt.

**State of the art:** No other study in the Appendix reports a context result on this set; the paper's own is 38.94% (2025). On LRS3, the [concurrent] Yuan et al. (2025) give a lip reader the topic or a description of the speech and report 22.03% WER [[14]](#ref-14).

The deciding priors lack the design: VSP-LLM's "context" lies between positions of one lip sequence [[4]](#ref-4), and Llama-AVSR conditions on the clip alone [[5]](#ref-5). The authors credit the idea to LLM-based ASR (Sec. 2.2). The gain repeats across decoders and partitions: on test, 2.00 points (4.4% relative) with 7B and 2.92 points (7.0%) with 32B-Instruct<!--calc-->. Verdict: ahead by design. Its value for silent speech is limited by its source, real broadcast audio (Sec. 3.1). The authors report that "various types of contexts" made "not much difference" if they hold topic words (Sec. 2.4, footnote 1) but give neither types nor numbers, and no table uses the reader's own outputs.

Iterative polishing adds 0.45 and 0.51 points, about 1% relative, and 0.33 and 0.76 on top of context<!--calc-->; the authors call the gains "relatively limited" (Sec. 4.3). The best earlier system here already rescored before a vote [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced broadcast speech video, one speaker | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Character transcripts | Text labels | – | standard |
| M03 Training and adaptation | QLoRA on the LLM; challenge baseline encoder | Supervised fine-tuning | – | standard |
| M04 Use-time action | Voiced speech; video plus preceding transcript | Voiced speech, video only at test | – | standard |
| M05 Sensors | 96x96 lip crops | Mouth crops | – | standard |
| M06 Processing and decoding | Qwen2.5 7B-32B decoder | CTC/attention; 5 of 5 earlier systems on this set (5) | [[2]](#ref-2) 30.47% CER, same set, no LLM | standard |
| M07 Lexicon and LM | Preceding 30-s ASR transcript; 4-pass refinement | No text beyond the current clip | – | ahead |
| M08 Output | Chinese characters | Characters | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | 2,881 clips, the official Eval count | Official challenge partitions | – | standard |
| M12 Evaluation | One CER per configuration | One number per system | – | standard |
| M13 Device and cost | No cost of 32B or four passes | Mostly not reported | – | not reported |

## Where the claims outrun the evidence

- The Transformer baseline (49.32%, Table 1) is 9.66 points worse than the 39.66% of the CNVSRC 2024 baseline whose encoder the paper takes over, on the same set [[3]](#ref-3)<!--calc-->. Every context-free LLM row (45.20 to 41.86%) is also worse than 39.66%, so "LLMs significantly outperform the Transformer decoder baseline" (Sec. 4.1) holds only against a baseline weaker than its source.
- The homophone benefit (Sec. 4.2) rests on "careful post-analysis" with no counts.
- The test set is given as 10 hours; the official set with the same clips has 8.41 [[3]](#ref-3).

## What the field needs next

- M07: context from the reader's own earlier outputs on the multi-speaker set, against no context.
- M06: a size study with matched tuning and repeated runs, against the challenge baseline decoder.
- M13: decoding time and memory for 32B and four passes.

## Questions for the authors

- Is the 2,881-clip test set the official evaluation set, and how were the 23,064 training and 2,882 validation clips cut from the development data?
- Was the encoder frozen, and why does the Transformer decoder reach 49.32% when the encoder's source system reports 39.66%?
- What is the CER after each polishing iteration?

## Appendix: literature search

Population for all topics: 739 unique visual or audio-visual speech recognition studies with a WER, CER or accuracy result (target excluded), dated against the target's first public month (2025-05): 440 prior (before 2024-11), 58 [concurrent], 95 [later], 146 date unresolved. Every study in the population has source text; each candidate has an include or exclude decision. Keyword counts cover the main text with related-work mentions included (upper bounds); a hit counts as a design only after its passage was read. Known-item recall: 12 of 12 lip-reading decoders cited by the target are in the population.

**M06, generative-text-decoder-vsr** (topic table extended). Inclusion rule: the population above, classified by text decoder (hybrid CTC/attention, pretrained LLM decoder) and by whether more than one LLM size is compared for lip reading. Slot-filled 7,345 unique studies; population 740 unique by keyword match. Prior: hybrid CTC/attention named in 67 of 440 (keyword matches); LLM decoder 6 hits, 4 systems after reading (VSP-LLM, SynesLM, a personalised lip reader, Llama-AVSR; one audio-only ASR corrector and one citation excluded); LLM size compared for lip reading in 1 (Llama-AVSR, up to 8B). [Concurrent]: LLM decoder 16 hits; size comparisons read in Omni-AVSR and Jain and Harte. Earlier published systems on the same evaluation set, all read, all CTC/attention (5 of 5): CNVSRC 2023 baseline, GUA-Speech 2023 (38.09% CER), NPU-ASLP-LiAuto 2023 (34.76%), AlignVSR, NPU-ASLP 2024 (state of the art, 30.47%, fixed track); CNVSRC 2024 leaderboard open-track best 30.06% [concurrent]. Read: [[2]](#ref-2) [[7]](#ref-7) [[8]](#ref-8) [[6]](#ref-6) [[9]](#ref-9) [[5]](#ref-5) [[3]](#ref-3) [[10]](#ref-10) [[11]](#ref-11). Known-item recall 1.0 (12 of 12).

**M07, discourse-context-input-lip-reading** (new). Inclusion rule: the population above, classified by use-time text beyond the current clip (preceding or discourse transcript, topic or keyword prompt, language model over the current utterance only). Slot-filled 119 unique studies; population 740 unique by keyword match; 404 further keyword matches outside the population. Prior: language model named in 178 of 440; preceding or discourse text 1 hit and topic or keyword prompt 3 hits, giving 2 use-time text designs after reading, both slide text for audio-led recognition (LCB-NET, SlideAVSR) and 0 preceding-discourse transcripts for a lip-only recognizer. [Concurrent]: 1 design (Yuan et al., topic or description prompts). Recall sample: 30 keyword matches outside the population, 0 with the same design. Read: [[12]](#ref-12) [[13]](#ref-13) [[4]](#ref-4) [[5]](#ref-5) [[14]](#ref-14) [[3]](#ref-3). Known-item recall 1.0 (12 of 12).

**M07, second-pass-refinement-lip-reading** (new). Inclusion rule: the population above, classified by use-time second pass (N-best, lattice or attention rescoring; LLM error correction; re-decoding with the recognizer's own previous transcript). Prior: N-best, lattice or rescoring named in 48 of 440 (keyword matches), so one-pass decoding in 392; previous-hypothesis feedback 4 hits, 0 designs after reading (autoregressive or bidirectional decoding); LLM error correction: 1 prior audio-visual design (LipGER, lip-conditioned correction of an audio recognizer, Interspeech 2024; its index year was empty and was resolved), 0 for lip-only recognizers. [Concurrent]: LLM error correction for audio-visual recognition in 2 studies. Date-unresolved hits in both M07 topics were dated from their venues. State of the art read: [[2]](#ref-2). Known-item recall 1.0 (12 of 12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, Z., Li, X., Guo, L., Li, L., Wang, D. “Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing.” *Asia Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC)*, 2025, 1904-1909. doi:[10.1109/APSIPAASC65261.2025.11249408](https://doi.org/10.1109/APSIPAASC65261.2025.11249408). arXiv:[2506.02012](https://arxiv.org/abs/2506.02012). [wiki: arxiv-2506.02012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02012/article.md)
2. <a id="ref-2"></a>Wang, H., Xie, L. “The NPU-ASLP System Description for Visual Speech Recognition in CNVSRC 2024.” *arXiv preprint*, 2024. arXiv:[2408.02369](https://arxiv.org/abs/2408.02369). [wiki: arxiv-2408.02369](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.02369/article.md)
3. <a id="ref-3"></a>Liu, Z., Li, X., Chen, C., Li, L., Wang, D. “CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-812](https://doi.org/10.21437/Interspeech.2025-812). arXiv:[2506.02010](https://arxiv.org/abs/2506.02010). [concurrent] [wiki: arxiv-2506.02010](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02010/article.md) [wiki: isca-liu25g-cnvsrc2024](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu25g-cnvsrc2024/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
5. <a id="ref-5"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
6. <a id="ref-6"></a>Chen, C., Liu, Z., Li, X., Li, L., Wang, D. “CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-2509](https://doi.org/10.21437/Interspeech.2024-2509). arXiv:[2406.10313](https://arxiv.org/abs/2406.10313). [wiki: arxiv-2406.10313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10313/article.md) [wiki: in24-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-cnvsrc/article.md) [wiki: isca-chen24y-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y-cnvsrc/article.md) [wiki: isca-chen24y_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y_interspeech/article.md)
7. <a id="ref-7"></a>Li, S., Lei, C., Ma, B., Zhang, B., Pan, F. “The GUA-Speech System Description for CNVSRC Challenge 2023.” *arXiv preprint*, 2023. arXiv:[2312.07254](https://arxiv.org/abs/2312.07254). [wiki: arxiv-2312.07254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.07254/article.md)
8. <a id="ref-8"></a>Wang, H., Guo, P., Chen, W., Zhou, P., Xie, L. “The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023.” *arXiv preprint*, 2024. arXiv:[2401.06788](https://arxiv.org/abs/2401.06788). [wiki: arxiv-2401.06788](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.06788/article.md)
9. <a id="ref-9"></a>Liu, Z., Li, X., Chen, C., Guo, L., Li, L., Wang, D. “AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition.” *Proceedings of the 2025 11th International Conference on Communication and Information Processing*, 2025. doi:[10.1145/3784833.3784842](https://doi.org/10.1145/3784833.3784842). arXiv:[2410.16438](https://arxiv.org/abs/2410.16438). [wiki: arxiv-2410.16438](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.16438/article.md) [wiki: arxiv-2410-16438-alignvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410-16438-alignvsr/article.md)
10. <a id="ref-10"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. doi:[10.1109/ICASSP55912.2026.11461431](https://doi.org/10.1109/ICASSP55912.2026.11461431). arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/omni-avsr-towards-unified-multimodal-speech-recognition-with-large-language-models) [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md) [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md)
11. <a id="ref-11"></a>Jain, R., Harte, N. “From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 18717-18721. doi:[10.1109/ICASSP55912.2026.11464703](https://doi.org/10.1109/ICASSP55912.2026.11464703). arXiv:[2509.14880](https://arxiv.org/abs/2509.14880). [concurrent] [wiki: arxiv-2509.14880](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.14880/article.md)
12. <a id="ref-12"></a>Yu, F., Wang, H., Shi, X., Zhang, S. “LCB-Net: Long-Context Biasing for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10621-10625. doi:[10.1109/ICASSP48485.2024.10448106](https://doi.org/10.1109/ICASSP48485.2024.10448106). arXiv:[2401.06390](https://arxiv.org/abs/2401.06390). [wiki: arxiv-2401.06390](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.06390/article.md)
13. <a id="ref-13"></a>Wang, H., Kurita, S., Shimizu, S., Kawahara, D. “SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition.” *Proceedings of the 3rd Workshop on Advances in Language and Vision Research (ALVR)*, 2024, 129-137. doi:[10.18653/v1/2024.alvr-1.11](https://doi.org/10.18653/v1/2024.alvr-1.11). arXiv:[2401.09759](https://arxiv.org/abs/2401.09759). [wiki: arxiv-2401.09759](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09759/article.md)
14. <a id="ref-14"></a>Yuan, Z., Yang, S., Shan, S., Chen, X. “Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/ICCV51701.2025.00296](https://doi.org/10.1109/ICCV51701.2025.00296). [concurrent] [wiki: cvf-yuan25-notonlyvision](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yuan25-notonlyvision/article.md) [wiki: iccv25-yuan-notonlyvision](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yuan-notonlyvision/article.md) [wiki: iccv25-yuan_nov](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yuan_nov/article.md)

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
- [`components/M06/generative-text-decoder-vsr.csv`](../../components/M06/generative-text-decoder-vsr.csv): M06 topic "generative-text-decoder-vsr", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 131, 2 read in full)
- [`components/M07/discourse-context-input-lip-reading.csv`](../../components/M07/discourse-context-input-lip-reading.csv): M07 topic "discourse-context-input-lip-reading", every candidate paper with its decision (119 slot-filled, 740 pattern match, usual design in 178, 4 read in full)
- [`components/M07/second-pass-refinement-lip-reading.csv`](../../components/M07/second-pass-refinement-lip-reading.csv): M07 topic "second-pass-refinement-lip-reading", every candidate paper with its decision (119 slot-filled, 740 pattern match, usual design in 392, 1 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
