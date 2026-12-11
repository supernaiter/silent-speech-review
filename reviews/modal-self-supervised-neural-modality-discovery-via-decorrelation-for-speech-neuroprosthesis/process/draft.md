# MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis

Chen, Chin. ICMI '26, 2026. [doi:10.1145/3776574.3832754](https://doi.org/10.1145/3776574.3832754) · [arXiv:2605.00025](https://arxiv.org/abs/2605.00025)

## Verdict

On the hidden Brain-to-Text '24 holdout, MoDAl-Full's 17.7% word error rate [[1]](#ref-1) was the best end-to-end result against prior work (Feng et al., 24.7% [[2]](#ref-2)), but BIT, a [concurrent] end-to-end decoder the paper cites, had already reported 15.67% with the same 1.5B audio-language-model decoder [[3]](#ref-3); the [later] MAS-BIT reaches 6.929% end to end [[4]](#ref-4) and the best cascade 5.01% [[5]](#ref-5) [concurrent]. The objective (M03) is ahead against prior work, but its largest step is the text-contrastive term that BIT introduced, and the decorrelation term that names the paper adds 0.4 points on the set used for model selection <!--calc-->. Feeding the area-44 arrays (M05) is a design no earlier decoder of these recordings used (Appendix), yet it stays standard: at equal encoder count the area-44 encoder beats a second area-6v encoder by 0.2 points, inside the seed intervals <!--calc-->. The claim that the area-44 gain "arises entirely from the decorrelation mechanism" is contradicted by the paper's own Table 2.

## Against the field, component by component

### M03 Training objective: text contrast plus decorrelation between encoders

**Usual approach:** 8 of 8 earlier T12 decoders train with phoneme CTC or sequence cross-entropy alone; none adds a neural-text contrastive or a decorrelation term (Appendix) [[2]](#ref-2) [[6]](#ref-6).

**State of the art:** 6.929% end-to-end on the '24 holdout (MAS-BIT, 2026) [[4]](#ref-4) [later]; MoDAl's 17.7% trails it and BIT's [concurrent] 15.67% [[3]](#ref-3).

Against prior work the objective is ahead on result: 17.7% against 24.7% on the same hidden holdout, a 7.0-point lead far beyond the 0.4-point seed interval <!--calc-->. The loss ablation puts the largest step on the contrastive term, 23.9% to 22.0% (Table 2); decorrelation alone is worse (26.1%) and helps, 22.0% to 21.6%, only inside the shared projection (Table 2). The contrastive aligner with the same Aero1-Audio decoder is BIT's design [[3]](#ref-3) [concurrent]; MoDAl's own addition is decorrelation. Among 22 studies matching decorrelation or redundancy-reduction terms, none applies one between neural encoders; the nearest is a token-level loss in an audio-visual LLM [[7]](#ref-7) [concurrent] (Appendix). The term is new; its measured share is 0.4 points on the selection set <!--calc-->.

### M05 Signals: adding the area-44 arrays

**Usual approach:** decoders of the T12 recordings use the area-6v arrays; 4 of 8 earlier decoders state this, 1 uses half the channels without naming the area, 3 do not state the arrays, and 0 of 8 feed area 44 (Appendix) [[8]](#ref-8) [[9]](#ref-9) [[10]](#ref-10).

**State of the art:** 6.929% end-to-end on the '24 holdout (MAS-BIT, 2026) [[4]](#ref-4) [later], 10.8 points below MoDAl-Full <!--calc-->.

Area 44 was dropped because an RNN on those arrays alone decoded at chance, about 100% word error rate [[8]](#ref-8); Fiedler et al. excluded it on that basis [[9]](#ref-9). MoDAl-Full beats MoDAl-1 by 0.8 points on test and 1.1 on the hidden holdout, with non-overlapping intervals over 5 seeds (Table 1). But MoDAl-Full has three encoders and MoDAl-1 one. The capacity control in Table 3 has two: a second area-6v encoder scores 22.5%, the area-44-only encoder 22.3% and the mixed encoder 22.2%, all ±0.3. No three-encoder area-6v model is reported. The design is new for these recordings (Appendix); a gain from area 44 itself is not separated from adding encoders, so the verdict is standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (T12) | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC pretraining of the area-6v encoder | Phoneme CTC pretraining | – | standard |
| M03 Training and adaptation | CE + text contrastive + inter-encoder decorrelation, shared space | CTC or cross-entropy only, 8 of 8 prior T12 decoders (8) | 6.929% end-to-end, '24 holdout [[4]](#ref-4) [later] | ahead |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | Areas 6v and 44 (three encoders) | Area 6v only, stated in 4 of 8 prior; area 44 in 0 of 8 (4) | 6.929% end-to-end, '24 holdout [[4]](#ref-4) [later] | standard |
| M06 Processing and decoding | BiGRU encoder, utterance-level side encoders, QLoRA LLM | GRU encoder; LLM decoder as in Feng et al. | – | standard |
| M07 Lexicon and LM | LLM decoder, no external n-gram LM | n-gram LM plus LLM rescoring | – | standard |
| M08 Output | Sentence text | Sentence text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark labels; parser-derived probe labels | Benchmark sentence labels | – | standard |
| M12 Evaluation | 5 seeds, 95% CI; selection on test WER | Seed spread reported | – | standard |
| M13 Device and cost | Offline; no latency or memory | Offline benchmark scoring | – | not reported |

## Where the claims outrun the evidence

- "Previous best end-to-end method" (Abstract; Table 1) is Feng et al. at 26.3% test and 24.7% holdout [[2]](#ref-2). BIT's 15.67% on the same holdout [[3]](#ref-3) is missing from Table 1; Sec. 2 cites BIT. MoDAl-Full is 2.03 points worse <!--calc-->.
- The area-44 gain "arising entirely from the decorrelation mechanism" (Abstract; Sec. 1): the three-encoder model without decorrelation scores 22.0% (Table 2, row 2) against 22.4% for MoDAl-1 (Table 1), so half of the 0.8 points arrives without it <!--calc-->.
- The authors state that models "are selected based on test-set WER" (Sec. 4.1); every ablation, the decorrelation step included, is measured on that selection set.
- "Approaching the performance of cascaded systems" (Sec. 1) rests on 15.4% for the cascade (Table 1). On that holdout the benchmark baseline cascade scored 9.76%, the organisers' single model 8.00% and the best 2024 entry 5.77% [[3]](#ref-3) [[11]](#ref-11). The authors note that Willett et al.'s online figures use other sentences (Table 1 note).
- The probes (Table 5; Sec. 4.4.3) read BE(1) as area-44 syntax, but BE(1) also receives area-6v spike power (Table 3). Sentence length is predicted better from BE(1) (R² 0.87) than from text (0.75), which points to utterance duration, not syntax <!--calc-->.

## What the field needs next

- M05: a three-encoder model with area-6v input only, beside MoDAl-Full, scored on the hidden holdout; without it the area-44 gain is not shown.
- M03: the decorrelation term added to BIT's pretrained encoder and decoder, scored on the hidden holdout with a validation split apart from the test set.
- M12: ablations reported on the hidden holdout or a held-out validation split, so that steps below half a point can be called.

## Questions for the authors

- Why is BIT's 15.67% end-to-end holdout result absent from Table 1?
- Where does the 15.4% holdout value for Willett et al.'s cascade come from?
- How does the "entirely from decorrelation" sentence account for the 0.4-point gap between MoDAl-1 and Table 2, row 2?
- How many seeds lie behind Table 4 and Fig. 2?

## Appendix: literature search

Population for both topics: text decoders trained and scored on the T12 attempted-speech recordings (Willett 2023 / Brain-to-Text '24), versions merged. Prior = first public before 2025-10; [concurrent] 2025-10 to 2026-10 (target arXiv v1, 2026-04); [later] after. 27 candidates judged: 22 included (8 prior, 12 concurrent, the target, 1 later), 5 excluded (participant T15 or other participants only, or handwriting). Prior studies: [[8]](#ref-8) [[12]](#ref-12) [[2]](#ref-2) [[6]](#ref-6) [[11]](#ref-11) [[9]](#ref-9) [[13]](#ref-13) [[10]](#ref-10). Fiedler et al. share an author (Chin) with the target.

- M05 t12-area-44-decoder-input. Inclusion rule: the population above; design compared: whether the area-44 arrays feed the decoder; boundary: other participants, handwriting, analysis-only papers and ECoG grids over inferior frontal cortex excluded. Slot-filled 7,329 unique studies (whole collection); pattern match "area 44" in main text, 38 unique studies, each judged: no sentence decoder other than the target uses the area-44 arrays as input. Usual design (confirmed, prior): area-6v only stated in 4 of 8; 256 of 512 channels without the area named 1 of 8; arrays not stated 3 of 8; area 44 as input 0 of 8. Papers read at the matching passages: [[8]](#ref-8) [[9]](#ref-9) [[10]](#ref-10) [[6]](#ref-6) [[2]](#ref-2) (prior), [[4]](#ref-4) (state of the art).
- M03 multi-encoder-decorrelation-and-text-contrastive-objective. Inclusion rule: the population above; design compared: CTC, cross-entropy through a language model, added neural-text contrastive term, added decorrelation term between encoders. Slot-filled 1,526 unique studies; pattern match (decorrelation loss or objective, Barlow Twins, redundancy reduction, cross-correlation loss or matrix, orthogonality loss or constraint, HSIC; main text) 22 unique studies, each judged: none trains a decorrelation term between neural encoders. Usual design (confirmed, prior): CTC or cross-entropy alone, 8 of 8; contrastive term 0 of 8 (first in the [concurrent] BIT [[3]](#ref-3)). Papers read at the matching passages: [[2]](#ref-2) [[8]](#ref-8) (prior), [[3]](#ref-3) [concurrent] and [[7]](#ref-7) [concurrent] (nearest designs), [[4]](#ref-4) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [modal-self-supervised-neural-modality-discovery-via-decorrelation-for-speech-neuroprosthesis.bib](modal-self-supervised-neural-modality-discovery-via-decorrelation-for-speech-neuroprosthesis.bib).

1. <a id="ref-1"></a>Chen, Y., Chin, P. “MoDAl: Self-supervised neural modality discovery via decorrelation for speech neuroprosthesis.” *Proceedings of the International Conference on Multimodal Interaction (ICMI '26)*, 2026. doi:[10.1145/3776574.3832754](https://doi.org/10.1145/3776574.3832754). arXiv:[2605.00025](https://arxiv.org/abs/2605.00025). arXiv v1 2026-04-22; v3 read [wiki: arxiv-2605.00025](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.00025/article.md)
2. <a id="ref-2"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
3. <a id="ref-3"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5 [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
4. <a id="ref-4"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). arXiv v1 [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
5. <a id="ref-5"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
6. <a id="ref-6"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
7. <a id="ref-7"></a>Anand, Cappellazzo, U., Petridis, S., Pantic, M. “Mitigating attention sinks and massive activations in audio-visual speech recognition with LLMs.” *arXiv preprint*, 2025. arXiv:[2510.22603](https://arxiv.org/abs/2510.22603). [concurrent] [wiki: arxiv-2510.22603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22603/article.md) [wiki: arxiv-2510-22603-atsink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22603-atsink/article.md) [wiki: arxiv-2510-22603-attsink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22603-attsink/article.md)
8. <a id="ref-8"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
9. <a id="ref-9"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
10. <a id="ref-10"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
11. <a id="ref-11"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
12. <a id="ref-12"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
13. <a id="ref-13"></a>Lamprou, Z., Moshfeghi, Y. “On creating a brain-to-text decoder.” *arXiv preprint*, 2025. arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
