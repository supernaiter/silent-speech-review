# CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition

Chang Sun, Dongliang Xie, Wanpeng Xie, Bo Qin, Hong Yang. arXiv preprint, 2026. [arXiv:2611.32697](https://arxiv.org/abs/2611.32697)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Broadcast news video | Voiced speech corpora |  | – Not applicable (No participant action at training time.) |
| M02 Teacher signal | Transcripts; auxiliary CTC in Stage 3 | Text labels |  | ● Standard (No audio in training.) |
| M03 Train / calibrate | Qwen3-ASR-1.7B decoder, rank-16 LoRA, three stages | LoRA on a pretrained decoder; of 72 prior | 33 of 72 | ● Standard (Speech-recognition weight reuse predates it [@djilali2023lip2vec]; same-group JEP-KD [@sun2024jepkd].) |
| M04 Use-time act | Voiced speech; video only at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Grayscale 88x88 mouth crops | Mouth crops |  | ● Standard (Unchanged.) |
| M06 Decoding | CIF outputs as queries; 2 cross-attention layers; linear adapter | Projector or adapter; of 72 prior | 36 of 72 | ● Standard (Rate-set queries in [@yeo2025mmsllama]; depth interval includes zero.) |
| M07 Runtime aids | Beam 8, no external LM | Neural LM or none |  | ● Standard (Decoder prior only.) |
| M08 Output | Mandarin characters | Characters |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | Official CMLR transcripts, normalized | Corpus transcripts |  | ● Standard (References normalized, hypotheses not (Sec. 3.1).) |
| M12 Evaluation | Official split, 11 shared speakers; one seed; bootstrap intervals | Seen-speaker split only; of 14 prior CMLR | 8 of 14 | ▼ Behind (Unseen speakers tested in 3 read priors [@xue2023lipformer]; bootstrap intervals, one seed.) |
| M13 Hardware & limits | No parameter count, GPU time or latency | Mixed |  | ✕ Not reported (Called lightweight without figures.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the link from a CMLR-trained visual encoder to a pretrained speech-recognition decoder (M06) and the regime adapting that decoder (M03); both are standard. Reusing speech-recognition weights for video-only recognition predates it [[2]](#ref-2), [[3]](#ref-3), and MMS-LLaMA sets an input-dependent query count [[4]](#ref-4), as Sec. 1 concedes. No pattern match among 72 prior pretrained-decoder studies uses CIF outputs as decoder queries (Appendix); the same group's VALLR-Pin joined a Paraformer-based lip reader to a LoRA-tuned LLM through N-best text, reaching 7.89% CMLR CER against 7.97%, and is absent from Table 1 [[5]](#ref-5). The two bridge layers account for 0.11 of the 3.81-point gain over native Paraformer (<!--calc-->Table 2); no run separates the decoder from the CIF-query interface, as the authors concede (Sec. 3.2, Sec. 4). Evaluation (M12) is behind: the 11 test speakers are all training speakers, while three prior CMLR studies test unseen speakers.

## Against the field, component by component

### M06 Processing: visual-to-decoder interface

**Usual approach:** a projector or adapter into the pretrained decoder, the most frequently named interface (36 of 72 prior VSR/AVSR studies naming a pretrained LLM or ASR decoder; mentions, upper bound; Appendix); learnable queries or a Q-Former in 9, among them MMS-LLaMA with a speech-rate predictor setting the query count [[4]](#ref-4). CIF entered lip reading in 2020 as a length predictor [[6]](#ref-6).

**State of the art:** the lowest CMLR CER is 7.89% (2025), VALLR-Pin: dual decoding plus pinyin-guided N-best refinement by a LoRA-tuned Qwen3-4B, added to Ma et al.'s 9.10% CMLR model (CMLR-only training inferred from the matching value) [[5]](#ref-5). With audio-visual pretraining, 8.00% is Ma et al.'s best of ten runs, mean 8.1±0.05 [[7]](#ref-7). The paper is 0.08 points behind VALLR-Pin<!--calc-->; neither headline value carries a seed spread or interval.

Zero bridge layers give 8.08% test CER and two give 7.97%, 0.11 points or 1.4% relative<!--calc-->, paired bootstrap 95% interval [−0.223, +0.005] (Sec. 3.3). The authors credit the gain "primarily" to the decoder (Sec. 4). Verdict: standard; shown once.

### M03 Training: transferring a pretrained speech-recognition decoder

**Usual approach:** LoRA on the pretrained decoder (33 of the 72 prior pretrained-decoder studies, Appendix). Lip2Vec decodes mapped visual latents with a frozen off-the-shelf ASR model [[2]](#ref-2); Kim et al. test an ASR-pretrained decoder as a baseline [[8]](#ref-8); UASR-LLM adapts frozen speech foundation models to VSR [[3]](#ref-3); the same group's JEP-KD distils a pretrained ASR model into a VSR encoder [[9]](#ref-9). None of the first three is cited [[1]](#ref-1). The paper keeps the ASR model's own projector and prompt, with rank-16 LoRA.

**State of the art:** 7.89% (2025) [[5]](#ref-5), also with a LoRA-tuned pretrained language model; the data behind its refinement prompts is not stated.

Projector pretraining (8.2196% to 7.9923%) and Stage-3 CTC (−0.0852 points, [−0.154, −0.014]) are the two ablated factors whose intervals exclude zero, both with the residual adapter (Sec. 3.3). The decoder comes from Omni pretraining (3 trillion tokens; the 40-million-hour AuT stage trains the unused audio encoder), overlap with CMLR unknown (Sec. 3.2). Verdict: standard.

### M12 Evaluation: speaker split and run variability

**Usual approach:** the official random 7:1:2 CMLR split [[10]](#ref-10), whose 11 test speakers are all training speakers [[11]](#ref-11); 8 of 14 prior CMLR studies name no unseen-speaker test and 10 no variability term (Appendix).

**State of the art:** unseen-speaker CMLR CER 32.16% (2025; 20.55% seen) on LipFormer's split [[12]](#ref-12); 38.23% with s2 and s6 held out, a different split [[13]](#ref-13).

The paper uses seed 42 for every variant, with utterance-bootstrap intervals that, as the authors note, exclude seed variability (Sec. 3.3); these exceed the 10 of 14 with no variability term, short of Ma et al.'s ten-run spread [[7]](#ref-7), whose best runs Table 1 quotes. Verdict: behind on speaker split, against the best comparable work: three prior CMLR studies, read, test unseen speakers [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), best 32.16%.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Broadcast news video | Voiced speech corpora | – | not applicable |
| M02 Training-only supervision | Transcripts; auxiliary CTC in Stage 3 | Text labels | – | standard |
| M03 Training and adaptation | Qwen3-ASR-1.7B decoder, rank-16 LoRA, three stages | LoRA on a pretrained decoder; of 72 prior (33) | [[5]](#ref-5) 7.89% CMLR CER, dual decoder plus LoRA-tuned Qwen3-4B refinement | standard |
| M04 Use-time action | Voiced speech; video only at test | Voiced speech | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crops | Mouth crops | – | standard |
| M06 Processing and decoding | CIF outputs as queries; 2 cross-attention layers; linear adapter | Projector or adapter; of 72 prior (36) | [[5]](#ref-5) 7.89% CMLR CER, dual decoder plus LoRA-tuned Qwen3-4B refinement | standard |
| M07 Lexicon and LM | Beam 8, no external LM | Neural LM or none | – | standard |
| M08 Output | Mandarin characters | Characters | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Official CMLR transcripts, normalized | Corpus transcripts | – | standard |
| M12 Evaluation | Official split, 11 shared speakers; one seed; bootstrap intervals | Seen-speaker split only; of 14 prior CMLR (8) | [[12]](#ref-12) 32.16% CER, unseen speakers (LipFormer split), CMLR | behind |
| M13 Device and cost | No parameter count, GPU time or latency | Mixed | – | not reported |

## Where the claims outrun the evidence

- Table 1 includes the authors' JEP-KD but not VALLR-Pin's 7.89% [[5]](#ref-5), although Sec. 1 cites VALLR-Pin; Sec. 3.2 itself disclaims a data-matched superiority claim.
- The Abstract and Conclusion compare 7.97% with 11.78% "under the same (test) split and scoring protocol", leaving out the beam 1 versus beam 8 difference that Sec. 3.2 and Sec. 4 state.
- The Conclusion's "consistent bridge-depth trend" (Sec. 5) contradicts the authors' caveat that its interval includes zero (Sec. 3.3, Sec. 4).
- "Lightweight" (Abstract) comes with dimensions (Sec. 2.2) but no parameter count or latency (M13).

## What the field needs next

- M06: CIF queries against pooled queries, a rate-predicted Q-Former [[4]](#ref-4) and a no-memory control, as Sec. 4 asks.
- M03: one encoder feeding the ASR decoder, a size-matched text LLM and VALLR-Pin's refinement [[5]](#ref-5).
- M12: an unseen-speaker CMLR split [[13]](#ref-13), three seeds, a second corpus.

## Questions for the authors

- What CER does native Paraformer reach at beam eight?
- Why is VALLR-Pin's 7.89% absent from Table 1?
- Are Table 1's prior CERs rescored with your asymmetric normalization (Sec. 3.1)?

## Appendix: literature search

Target first public 2026-11; prior means first public before 2026-05, [concurrent] 2026-05 to 2027-05; month from the arXiv id, else year.

- M06, generative-text-decoder-vsr (published table, appended). Inclusion rule: VSR/AVSR studies with text output and their decoders; the studies whose full text names a pretrained LLM or speech-recognition decoder are classified by the named interface (projector or adapter, learnable queries or Q-Former, speech-unit deduplication, rate compression, CIF; spiking integrate-and-fire neurons excluded). Ledger counts: slot-filled 7,345; pattern match 740 unique studies (599 prior, 34 [concurrent], 107 date unresolved). Usual design: hybrid CTC/attention, 92 of 599 prior; pretrained LLM or ASR decoder named in 72; within those 72, projector or adapter 36, rate compression 14, learnable queries or Q-Former 9, speech-unit deduplication 5, CIF 0. CIF in all 599: 3 pattern matches (FastLR, a Paraformer AVSR back end, a citation); none uses CIF outputs as queries into a separate pretrained decoder; VALLR-Pin, in the 72, links a Paraformer-based lip reader to an LLM through N-best text. Read in full: [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5). Known-item recall 1.0 (seed set of the published table).
- M03, frozen-encoder-parameter-efficient-training-vsr (published table, appended). Inclusion rule: the same VSR/AVSR population classified by the training regime its text names, plus reuse of pretrained speech-recognition weights for video-only recognition. Ledger counts: slot-filled 1,526; pattern match 740 unique studies (599 prior). Usual design within the 72 prior pretrained-decoder studies: LoRA 33, frozen decoder 14, staged training 5; reuse of speech-recognition weights 15 prior pattern matches, 3 designs read. Same-group prior: JEP-KD (ASR-teacher distillation). Read in full: [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 1.0 (seed set of the published table).
- M12, mandarin-lipreading-speaker-split-and-variability (published table, appended). Inclusion rule: Mandarin lip-reading decoders classified by unseen-speaker evaluation and run-to-run variability, narrowed to studies naming CMLR. Ledger counts: slot-filled 6,960; pattern match 62 ledger keys (56 prior, 2 [concurrent], 4 date unresolved); 14 prior unique CMLR studies. Usual design: no unseen-speaker test named in 8 of 14, no variability term in 10 of 14; unseen-speaker tests confirmed in 3 read (LipFormer, SIFLip, Cascade-free), ten-run spread in 1. Read in full: [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[7]](#ref-7), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2611.32697](https://arxiv.org/abs/2611.32697).
2. <a id="ref-2"></a>Djilali, Y. A. D., Narayan, S., Boussaid, H., Almazrouei, E., Debbah, M. “Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. arXiv:[2308.06112](https://arxiv.org/abs/2308.06112). [wiki: arxiv-2308.06112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.06112/article.md) [wiki: cvf23-djilali_lip2vec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-djilali_lip2vec/article.md)
3. <a id="ref-3"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md) [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md)
5. <a id="ref-5"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md) [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md)
6. <a id="ref-6"></a>Liu, J., Ren, Y., Zhao, Z., Zhang, C., Huai, B., Yuan, N. J. “FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire.” *Proceedings of the 28th ACM International Conference on Multimedia*, 2020, 4328-4336. doi:[10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740). arXiv:[2008.02516](https://arxiv.org/abs/2008.02516). [wiki: arxiv-2008.02516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.02516/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
8. <a id="ref-8"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md)
9. <a id="ref-9"></a>Sun, C., Yang, H., Qin, B. “JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition.” *IEEE Open Journal of Signal Processing*, 2024. arXiv:[2403.18843](https://arxiv.org/abs/2403.18843). [wiki: arxiv-2403.18843](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.18843/article.md)
10. <a id="ref-10"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proceedings of the ACM Multimedia Asia*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
11. <a id="ref-11"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33, 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
12. <a id="ref-12"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
13. <a id="ref-13"></a>Yang, L., He, Y., Wu, F., Wang, S. “Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment.” *arXiv preprint*, 2026. arXiv:[2603.21808](https://arxiv.org/abs/2603.21808). [wiki: arxiv-2603.21808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21808/article.md) [wiki: arxiv-2603-21808-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-21808-mandarin/article.md)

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
- [`components/M03/frozen-encoder-parameter-efficient-training-vsr.csv`](../../components/M03/frozen-encoder-parameter-efficient-training-vsr.csv): M03 topic "frozen-encoder-parameter-efficient-training-vsr", every candidate paper with its decision (1526 slot-filled, 740 pattern match, usual design in 193, 3 read in full)
- [`components/M06/generative-text-decoder-vsr.csv`](../../components/M06/generative-text-decoder-vsr.csv): M06 topic "generative-text-decoder-vsr", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 131, 2 read in full)
- [`components/M12/mandarin-lipreading-speaker-split-and-variability.csv`](../../components/M12/mandarin-lipreading-speaker-split-and-variability.csv): M12 topic "mandarin-lipreading-speaker-split-and-variability", every candidate paper with its decision (6960 slot-filled, 62 pattern match, usual design in 2, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
