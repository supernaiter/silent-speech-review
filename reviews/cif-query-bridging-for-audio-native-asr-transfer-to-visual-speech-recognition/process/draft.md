# CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition

Chang Sun, Dongliang Xie, Wanpeng Xie, Bo Qin, Hong Yang. arXiv preprint, 2026. [arXiv:2611.32697](https://arxiv.org/abs/2611.32697)

## Verdict

The paper [[1]](#ref-1) changes the interface between a CMLR-trained visual encoder and a pretrained speech-recognition decoder (M06) and the regime that adapts that decoder to video (M03); both are standard. Reusing speech-recognition weights for video-only recognition predates it [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), and MMS-LLaMA already sets an input-dependent query count [[5]](#ref-5), as the authors concede (Sec. 1); CIF as the query source is new among 72 prior pretrained-decoder studies (Appendix) but is shown on one dataset and one seed. The 7.97% CER does not lead CMLR: the same authors reported 7.89% with VALLR-Pin [[6]](#ref-6), cited in Sec. 1 and absent from Table 1. Table 2 places almost all of the 3.81-point gain over native Paraformer before the bridge, and that baseline decodes with beam 1 against beam 8. Evaluation (M12) is behind: all 11 speakers are in the test set and there is one seed, while three prior CMLR studies test unseen speakers and Ma et al. report a ten-run spread [[7]](#ref-7).

## Against the field, component by component

### M06 Processing: visual-to-decoder interface

**Usual approach:** a projector or adapter into the pretrained decoder, the most frequently named interface (36 of 72 prior VSR/AVSR studies naming a pretrained LLM or ASR decoder, pattern match, Appendix); learnable queries or a Q-Former in 9, among them MMS-LLaMA with a speech-rate predictor setting the query count [[5]](#ref-5); CIF in none of the 72 (Appendix), though CIF entered lip reading in 2020 as a length predictor [[8]](#ref-8). The paper takes query content and count from its lip reader's CIF, with two cross-attention layers over all frames.

**State of the art:** the lowest CMLR CER is 7.89% (2025), VALLR-Pin: a CMLR-trained visual model at 9.10% plus pinyin-guided N-best refinement by a LoRA-tuned Qwen3-4B [[6]](#ref-6); with 1,459 h of audio-visual pretraining, 8.00% (Table 1). The paper's 7.97% is 0.08 points behind VALLR-Pin, 1.0% relative (inference); neither reports a spread.

Zero bridge layers give 8.08% test CER and two give 7.97%, a 0.11-point difference, 1.4% relative (inference), with test interval [−0.223, +0.005] (Sec. 3.3). The authors attribute the complete-system gain "primarily" to the Qwen3-ASR decoder and ask for pooled-query and no-memory controls (Sec. 4). Verdict: standard; new in the Appendix population, shown once.

### M03 Training: transferring a pretrained speech-recognition decoder

**Usual approach:** LoRA on the pretrained decoder (33 of the 72 prior pretrained-decoder studies, pattern match, Appendix). Lip2Vec decodes mapped visual latents with a frozen off-the-shelf ASR model, 26% WER on LRS3 [[2]](#ref-2); Kim et al. initialize a lip-reading decoder from an ASR-pretrained one [[3]](#ref-3); UASR-LLM adapts frozen speech foundation models to VSR [[4]](#ref-4). None of the three is cited [[1]](#ref-1); its departure is keeping the ASR model's own projector, prompt and tokenizer, with rank-16 LoRA in three stages.

**State of the art:** 7.89% (2025) [[6]](#ref-6), also with a LoRA-tuned pretrained language model and a visual model trained on CMLR alone; the data behind its refinement prompts is not stated.

Projector pretraining is the one transfer component whose interval excludes zero, 8.2196% to 7.9923% test CER, measured with the residual adapter, not the linear main system (Table 2). Qwen3-ASR reports 40 million hours of pretraining, with overlap with CMLR unknown (Sec. 3.2). Verdict: standard.

### M12 Evaluation: speaker split and run variability

**Usual approach:** the official random 7:1:2 CMLR split [[9]](#ref-9), whose test set holds all 11 speakers [[10]](#ref-10); of 14 prior CMLR studies, 10 name no variability term and 6 name an unseen-speaker test (pattern match, Appendix).

**State of the art:** unseen-speaker CMLR CER 32.16% (2025; 20.55% seen) [[11]](#ref-11); 38.23% with s2 and s6 held out [[12]](#ref-12); 9.1±0.05% over ten runs [[7]](#ref-7).

The paper uses seed 42 for every variant and utterance-bootstrap intervals that, as the authors note, exclude seed variability (Sec. 3.3), and concedes historical test feedback (Sec. 4). Verdict: behind, against the best comparable work: three prior CMLR studies, read, test unseen speakers [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12) and one reports a ten-run spread; the paper does neither.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Broadcast news video | Voiced speech corpora | – | not applicable |
| M02 Training-only supervision | Transcripts; auxiliary CTC in Stage 3 | Text labels | – | standard |
| M03 Training and adaptation | Qwen3-ASR-1.7B decoder, rank-16 LoRA, three stages | LoRA on a pretrained decoder; of 72 prior (pattern match 33) | [[6]](#ref-6) 7.89% CMLR CER, CMLR-trained visual model, LoRA-tuned Qwen3-4B | standard |
| M04 Use-time action | Voiced speech; video only at test | Voiced speech | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crops | Mouth crops | – | standard |
| M06 Processing and decoding | CIF outputs as queries; 2 cross-attention layers; linear adapter | Projector or adapter; of 72 prior (pattern match 36) | [[6]](#ref-6) 7.89% CMLR CER, CMLR-trained visual model, LoRA-tuned Qwen3-4B | standard |
| M07 Lexicon and LM | Beam 8, no external LM | Neural LM or none | – | standard |
| M08 Output | Mandarin characters | Characters | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Official CMLR transcripts, normalized | Corpus transcripts | – | standard |
| M12 Evaluation | Official split, 11 shared speakers; one seed; bootstrap intervals | No run spread; of 14 prior CMLR (pattern match 10) | [[11]](#ref-11) 32.16% CER, unseen speakers, CMLR | behind |
| M13 Device and cost | No parameters, compute or latency | Mixed | – | not reported |

## Where the claims outrun the evidence

- Table 1 includes the authors' JEP-KD but not VALLR-Pin's 7.89% on the same test set [[6]](#ref-6), although Sec. 1 cites VALLR-Pin.
- The abstract compares 7.97% with 11.78% "under the same test split and scoring protocol" without the beam mismatch (Abstract; Sec. 3.2).
- The conclusion's "consistent bridge-depth trend" rests on 0.11 test points from one seed, interval including zero (Sec. 3.3).
- "Lightweight" (Abstract, Sec. 1) comes with no parameter count, compute or latency (M13).

## What the field needs next

- M06: CIF queries against pooled queries, a rate-predicted Q-Former [[5]](#ref-5) and a no-memory control, same decoder, several seeds.
- M03: one visual encoder feeding an audio-native ASR decoder, a size-matched text LLM and VALLR-Pin's refinement [[6]](#ref-6).
- M12: the unseen-speaker CMLR split [[12]](#ref-12), three seeds, a second Mandarin corpus.

## Questions for the authors

- What CER does native Paraformer reach at beam eight?
- Why is VALLR-Pin's 7.89% absent from Table 1?
- What parameters and latency do the bridge and adapter add?
- How often was the test set scored during development?
- How far do CIF lengths drift in Stage 3?

## Appendix: literature search

Target first public 2026-11; prior means first public before 2026-05, [concurrent] 2026-05 to 2027-05; month from the arXiv id, else year.

- M06, generative-text-decoder-vsr (published table, appended). Inclusion rule: VSR/AVSR studies with text output and their decoders; the studies whose full text names a pretrained LLM or speech-recognition decoder are classified by the named interface (projector or adapter, learnable queries or Q-Former, speech-unit deduplication, rate compression, CIF; spiking integrate-and-fire neurons excluded). Ledger counts: slot-filled 7,345; pattern match 740 unique studies (599 prior, 34 [concurrent], 107 date unresolved). Usual design: hybrid CTC/attention, 92 of 599 prior; pretrained LLM or ASR decoder named in 72; within those 72, projector or adapter 36, rate compression 14, learnable queries or Q-Former 9, speech-unit deduplication 5, CIF 0. CIF in all 599: 3 pattern matches (FastLR, a Paraformer AVSR back end, a citation). Read in full: [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6). Known-item recall 1.0.
- M03, frozen-encoder-parameter-efficient-training-vsr (published table, appended). Inclusion rule: the same VSR/AVSR population classified by the training regime its text names, plus reuse of pretrained speech-recognition weights for video-only recognition. Ledger counts: slot-filled 1,526; pattern match 740 unique studies (599 prior). Usual design within the 72 prior pretrained-decoder studies: LoRA 33, frozen decoder 14, staged training 5; reuse of speech-recognition weights 15 prior pattern matches, 3 designs read. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6). Known-item recall 1.0.
- M12, mandarin-lipreading-speaker-split-and-variability (published table, appended). Inclusion rule: Mandarin lip-reading decoders classified by unseen-speaker evaluation and run-to-run variability, narrowed to studies naming CMLR. Ledger counts: slot-filled 6,960; pattern match 62 ledger keys (56 prior, 2 [concurrent], 4 date unresolved); 14 prior unique CMLR studies. Usual design: no variability term in 10 of 14; unseen-speaker test named in 6 of 14 (the pattern misses Cascade-free's "unseen scenario"); unseen-speaker tests confirmed in 3 read, ten-run spread in 1. Read in full: [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[7]](#ref-7), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [cif-query-bridging-for-audio-native-asr-transfer-to-visual-speech-recognition.bib](cif-query-bridging-for-audio-native-asr-transfer-to-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2611.32697](https://arxiv.org/abs/2611.32697).
2. <a id="ref-2"></a>Djilali, Y. A. D., Narayan, S., Boussaid, H., Almazrouei, E., Debbah, M. “Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. arXiv:[2308.06112](https://arxiv.org/abs/2308.06112). [wiki: arxiv-2308.06112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.06112/article.md) [wiki: cvf23-djilali_lip2vec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-djilali_lip2vec/article.md)
3. <a id="ref-3"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md)
4. <a id="ref-4"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md) [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md)
6. <a id="ref-6"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md) [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
8. <a id="ref-8"></a>Liu, J., Ren, Y., Zhao, Z., Zhang, C., Huai, B., Yuan, N. J. “FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire.” *Proceedings of the 28th ACM International Conference on Multimedia*, 2020, 4328-4336. doi:[10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740). arXiv:[2008.02516](https://arxiv.org/abs/2008.02516). [wiki: arxiv-2008.02516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.02516/article.md)
9. <a id="ref-9"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proceedings of the ACM Multimedia Asia*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
10. <a id="ref-10"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33, 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
11. <a id="ref-11"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
12. <a id="ref-12"></a>Yang, L., He, Y., Wu, F., Wang, S. “Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment.” *arXiv preprint*, 2026. arXiv:[2603.21808](https://arxiv.org/abs/2603.21808). [wiki: arxiv-2603.21808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21808/article.md) [wiki: arxiv-2603-21808-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-21808-mandarin/article.md)
