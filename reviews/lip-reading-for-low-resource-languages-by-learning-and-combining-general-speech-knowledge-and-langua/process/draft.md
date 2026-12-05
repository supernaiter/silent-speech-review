# Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge

Minsu Kim, Jeong Hun Yeo, Jeongsoo Choi, Yong Man Ro. ICCV 2023. [doi:10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409) · [arXiv:2308.09311](https://arxiv.org/abs/2308.09311)

## Verdict

The paper [[1]](#ref-1) changes what trains the decoder (M02, M06: target-language audio-text pairs stored as audio features in a memory read from video) and the transfer recipe (M03); both are standard. Memory recall of audio from video is the same group's prior design [[2]](#ref-2), [[3]](#ref-3), and an audio-text trained recogniser was already reused for lip reading [[4]](#ref-4) (Appendix). Over the paper's own audio-text pretrained decoder the memory decoder adds 0.64 to 3.24 WER points, Tables 3 to 6 (inference), on 0.3 to 0.7 h tests with no spread reported. The main confound is the setup without a language model: on the same mTEDx-IT test Ma et al. reached 58.7% WER with a per-language text language model [[5]](#ref-5), against 68.04% here, and Tables 3 to 6 replace the published values with a re-implementation. Evaluation (M12) is standard: no run spread, as in 5 of 6 prior multilingual lip-reading studies (Appendix).

## Against the field, component by component

### M02 and M06 Training-only supervision: audio-text memory decoder

**Usual approach:** Of 11 prior lip-reading and video-to-speech studies that transfer audio into a video-only model, 9 distil from an audio or ASR teacher and 2, both from this group, recall audio from a memory (pattern match, Appendix). The paper fills the memory from target-language audio-text pairs without video and queries it with visual speech units (Abstract; Sec. 4.4).

**State of the art:** Whisper labels for extra target-language video give 51.79% Italian and 45.71% Spanish WER without a language model (2023) [[6]](#ref-6) [concurrent], against 68.04% and 70.16% here (Tables 3, 5).

LipSound2 already pre-trained its recogniser on 1000 h of Mandarin AISHELL-2 audio-text pairs and reused it for lip reading through generated audio [[4]](#ref-4); what changes here is the route, a memory inside one end-to-end model (Appendix). The memory is ablated on Italian only (Table 8: 71.01% to 68.04%). In French, Spanish and Portuguese the full method beats ASR Pre-train, the same decoder pretraining without memory, by 0.93, 0.64 and 1.06 points, Tables 4 to 6 (inference). Verdict: standard.

### M03 Training and adaptation: English encoder, target-language decoder

**Usual approach:** Of 6 prior video lip-reading decoders using two or more languages, 3 pre-train in another language or on multilingual data and then transfer (confirmed, Appendix); Ma et al. initialise from English models and decode with a per-language text language model [[5]](#ref-5). The paper moves target-language knowledge from that decoding-time model into decoder pretraining on audio-text pairs.

**State of the art:** One multilingual model reaches 49.7% Italian, 42.7% Spanish and 55.2% French WER (2024) [[7]](#ref-7) [concurrent]; the only prior mTEDx values (Appendix) are Ma et al.'s ten-run means of 58.7% Italian, 56.9% Spanish, 62.4% Portuguese and 67.0% French [[5]](#ref-5).

The paper trails them by 6.93 to 13.26 points, Tables 3 to 6 (inference). In Italian both fine-tune on mTEDx-IT video only, and the 9.34-point gap (inference) exceeds every gain the paper attributes to its components. Verdict: standard; the recipe beats re-implementations, not the published level of its time.

### M12 Evaluation: run spread and comparators

**Usual approach:** 5 of 6 prior multilingual lip-reading studies report no run spread (pattern match, Appendix); so does the target.

**State of the art:** Ma et al. report ten-run means and standard deviations on the same mTEDx tests (2022) [[5]](#ref-5).

Their standard deviations of 0.3 to 0.5 points put the 0.64-point Spanish margin over ASR Pre-train within about two standard deviations (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Public corpora; no participant action | Speech corpora | – | not applicable |
| M02 Training-only supervision | Target-language audio-text pairs; English audio speech units (training only) | Audio or ASR teacher distillation; of 11 prior (pattern match 9) | [[6]](#ref-6) [concurrent] 51.79% mTEDx-IT WER | standard |
| M03 Training and adaptation | English speech-unit encoder; decoder pre-trained on target-language audio-text | Transfer from another or several languages; of 6 prior (confirmed 3) | [[7]](#ref-7) [concurrent] 49.7% mTEDx-IT WER | standard |
| M04 Use-time action | Voiced speech; video only at test | Voiced speech video | – | standard |
| M05 Sensors | 96x96 grayscale lip crops | Mouth crops | – | standard |
| M06 Processing and decoding | AV-HuBERT encoder; memory-augmented decoder | Transformer encoder-decoder | – | standard |
| M07 Lexicon and LM | No external language model; decoder output only | Per-language text LM in the prior mTEDx work | – | standard |
| M08 Output | SentencePiece subwords, 1,000 entries | Subword or character text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | mTEDx, LRS2, MLS transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | mTEDx and LRS2 WER; no spread | No run spread; of 6 prior (pattern match 5) | [[5]](#ref-5) 58.7±0.3% mTEDx-IT WER | standard |
| M13 Device and cost | Not addressed | Not addressed | – | not applicable |

## Where the claims outrun the evidence

- The Auxiliary Task row cites Ma et al. but is re-trained from AV-HuBERT without a language model (Sec. 4.4); its 71.99% Italian WER is 13.29 points above the published 58.7% (inference) [[5]](#ref-5).
- "LMDecoder can contribute to even high-resource language lip-reading" (Sec. 5.1) rests on 23.8% against VATLM's 24.3% on LRS2 (Table 2), a 0.5-point margin (inference) with no spread.
- Italian audio-text hours are 294 h (Tables 3, 7), 293 h (Table 8) and 297 h (Table 10).
- The authors concede that 12 h of audio-text data gives 86.7% WER, worse than the scratch decoder's 73.24% (Sec. 5.3), and that LMDecoder is a weaker ASR than ASR Pre-train in three languages (Table 11).

## What the field needs next

1. M03, M07: audio-text decoder pretraining against a text language model trained on the same transcripts, with Ma et al.'s recipe as baseline on the same tests.
2. M12: ten-run means and standard deviations for every margin under two points.
3. M02: the memory ablation in all four languages, and again after automatic labels enlarge the video set [[6]](#ref-6).
4. M03: a non-Romance low-resource target, so that the shared-phoneme rationale (Abstract), already the basis of bilingual lip reading [[8]](#ref-8), is tested.

## Questions for the authors

- Which mTEDx test utterances remain after filtering, and do they match Ma et al.'s test sets?
- How many runs stand behind each WER, and what selected the checkpoints?
- Which Italian audio-text amount (293 h, 294 h or 297 h) is correct?
- Which configuration gives the 59.74% Italian WER that the authors' follow-up lists for this method with a 3,448 h pre-training set [[6]](#ref-6)?

## Appendix: literature search

Target first public 2023-08 (arXiv); prior means first public before 2023-02, [concurrent] 2023-02 to 2024-02; month from the arXiv id or venue, else year.

- M02, audio-knowledge-transfer-to-video (published table, appended). Inclusion rule: lip-reading and video-to-speech studies that take only lip or face video at test and use paired audio or a speech model in training; dated against 2023-08 with the table's earlier exclusions; target versions excluded. Ledger counts: slot-filled 31; pattern match 54 unique studies; dated: 11 prior, 8 [concurrent], 20 [later], 3 date unresolved. Prior designs (pattern match, mentions included): knowledge distillation 9, memory recall 2 (MABM, MVM; same group), audio-feature regression 1 (LipSound2). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6). Known-item recall 1.0 (seed set of the published table).
- M03, cross-language-decoder-training (published table, appended). Inclusion rule: decoders whose own experiments use two or more languages or transfer across languages, narrowed here to video-input lip reading with text output; synthesis, language identification, cued speech, lip passwords, audio-visual recognition needing audio at test, non-video decoders and a project description without a decoder run excluded. Ledger counts: slot-filled 1,526; the published table holds 24 prior decoders (pretrain then transfer 12, confirmed); 6 prior video lip-reading decoders here. Designs among the 6 (confirmed): pretraining in another language or on multilingual data then transfer 3, joint bilingual training 2, multilingual self-supervised pretraining with an English test 1 [[9]](#ref-9); a target-language audio-text recogniser 1 (LipSound2); a target-language text language model at decoding 1 (Ma et al.); mTEDx results 1. Read in full: [[5]](#ref-5), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7). Known-item recall 1.0 (seed set of the published table).
- M12, multilingual-lipreading-run-spread-and-baselines (new). Inclusion rule: the M03 population of this review plus the target and the two [concurrent] mTEDx studies read, classified from the full text by run-to-run spread and unseen-speaker wording; a spread over test subsets is not a run spread. Ledger counts: slot-filled 6,960; pattern match 9 unique studies (6 prior). Usual design: no run spread, 5 of 6 prior; run spread 1 (Ma et al., ten runs); [concurrent] 0 of 2. Read in full: [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua.bib](lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua.bib).

1. <a id="ref-1"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md) [wiki: doi-10.1109-iccv51070.2023.01409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-iccv51070.2023.01409/article.md) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md)
2. <a id="ref-2"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021. doi:[10.1109/ICCV48922.2021.00036](https://doi.org/10.1109/ICCV48922.2021.00036). arXiv:[2204.01265](https://arxiv.org/abs/2204.01265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video) [wiki: cvf-kim21-mabm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim21-mabm/article.md) [wiki: arxiv-2204.01265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01265/article.md)
3. <a id="ref-3"></a>Kim, M., Yeo, J. H., Ro, Y. M. “Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022. doi:[10.1609/aaai.v36i1.20003](https://doi.org/10.1609/aaai.v36i1.20003). arXiv:[2204.01725](https://arxiv.org/abs/2204.01725). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading) [wiki: arxiv-2204.01725](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01725/article.md)
4. <a id="ref-4"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2022. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
5. <a id="ref-5"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
6. <a id="ref-6"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). [concurrent] [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
7. <a id="ref-7"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proceedings of the 32nd ACM International Conference on Multimedia*, 2024. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). [concurrent] [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)
8. <a id="ref-8"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
9. <a id="ref-9"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
