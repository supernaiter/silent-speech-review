# The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding

Gilad D. Landau, Dulhan Jayalath, Oiwi Parker Jones. arXiv preprint, 2026. [arXiv:2609.10296](https://arxiv.org/abs/2609.10296)

## Verdict

On held-out LibriBrain sessions of one listener (172 test sentences) the semantic bottleneck reaches BERTScore 0.830, level with the authors' re-run of BrainECHO at 0.828 [[1]](#ref-1), [[2]](#ref-2), but its BLEU-1 of 0.100 trails their word-aligned decoder at 0.190 and the same group's 2025 LibriBrain system at 0.25 under a 250-word set [[3]](#ref-3); nothing later reports this split (Appendix). The changed component, one sentence embedding inverted to text, is absent from the 16 earlier non-invasive decoders of listened speech (Appendix) but not new: Neuro2Semantic used the same embedding space and corrector on intracranial recordings in 2025 [[4]](#ref-4), and MapGuide steered a generator toward fMRI-predicted text embeddings in 2024 [[5]](#ref-5); it is standard. The headline hypothesis, that semantics is a better target than acoustic or lexical features, is untested: its only contrast, BrainECHO, differs in encoder, objective and generator as well as target (Sec. 2, Table 3). "Improved sentence-level results" rests on a BERTScore lead of 0.002, within run spreads of 0.001 to 0.002; most of the BLEU-1 and ROUGE-1 lead survives with noise input, and the brain-driven BERTScore gain, 0.011, is under half the word-aligned decoder's 0.026 (Table 3)<!--calc-->.

## Against the field, component by component

### M02 Training-only supervision: one sentence embedding as the decoding target

**Usual approach:** of 16 earlier decoders of text from non-invasive recordings of listened speech, 8 feed neural features into a text generator such as a language-model prompt [[6]](#ref-6), 3 pass through a speech-model latent [[7]](#ref-7), [[2]](#ref-2), 3 score language-model candidates against brain-derived word features [[8]](#ref-8), [[9]](#ref-9), 1 steers a generator toward a regressed text embedding [[5]](#ref-5) and 1 rescores word classifications [[3]](#ref-3) (Appendix). The paper routes all text through one ADA embedding per sentence, chosen by round-trip, perturbation and length tests (Table 1).

**State of the art:** no other system reports the target's split (Appendix); on LibriBrain the best text results are word-aligned, BLEU-1 0.25 and BERTScore 0.80 to 0.81 with a 250-word set (2025) [[3]](#ref-3), against 0.100 and 0.830 here under a different protocol.

Two direct priors are not cited. Neuro2Semantic aligned intracranial responses to perceived speech with text-embedding-ada-002 vectors and inverted them with a Vec2Text corrector [[4]](#ref-4); MapGuide trained an fMRI mapper to text embeddings with mean-squared plus InfoNCE losses [[5]](#ref-5), the pairing of the invariance and contrastive terms here (Eqs. 1-2). New are the transfer to MEG and the selection tests: ADA has length bias 0.432 against 0.819 for SONAR (Table 1). Verdict: standard; the gain over the acoustic route is unmeasured because no run keeps the encoder and swaps only the target.

### M07 Lexicon and LM: a frozen embedding inverter as the generator

**Usual approach:** the 16 earlier decoders generate text with a language model or recognizer conditioned on brain features; none inverts a predicted sentence embedding (Appendix).

**State of the art:** the closest system, Neuro2Semantic (2025), fine-tunes the Vec2Text corrector on neural embeddings instead of using it frozen [[4]](#ref-4).

The authors call the inverters "black-box components" (Sec. 5) and note over-generation (Sec. 4.1): WER is 1.925 against 1.018 for BrainECHO (Table 3). Sec. 3.4 credits the corrector to "Language model inversion" (arXiv:2311.13647), which inverts next-token distributions; the method described is Vec2Text [[10]](#ref-10). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | SigLIP, VICReg and cosine losses to frozen embeddings | Contrastive or regression alignment to pretrained features | – | standard |
| M02 Training-only supervision | One ADA sentence embedding per sentence | Neural features fed to a text generator (of 16) (8) | – | standard |
| M03 Training and adaptation | One listener, 61.80 h training, seven seeds | Within-subject training | – | standard |
| M04 Use-time action | Passive listening to Sherlock Holmes audiobooks | Passive listening | – | standard |
| M05 Sensors | Whole-head MEG, sentence-length windows | Whole-head MEG or EEG, or fMRI | – | standard |
| M06 Processing and decoding | Spatial attention, dilated convolutions, attention pooling | Convolutional brain module | – | standard |
| M07 Lexicon and LM | Frozen embedding inverter (iterative corrector) | Language model or recognizer conditioned on brain features | – | standard |
| M08 Output | Free sentence text | Free text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Held-out sessions, 172 test sentences | Held-out stimuli or sessions | – | standard |
| M12 Evaluation | Noise controls for three systems; baselines re-run | Noise or random-input control | – | standard |
| M13 Device and cost | Offline study | Offline | – | not applicable |

## Where the claims outrun the evidence

- The baseline rows give no run count; only the target's seven seeds are stated (Table 3, Appendix C).
- On BLEU-1 the target leads BrainECHO by 0.039 and its own noise control already by 0.025; on ROUGE-1, 0.041 and 0.022 (Table 3)<!--calc-->. The lexical edge is mostly the inverter's text prior, which the authors' leakage caveat anticipates (Sec. 3.2).
- The "3.2-point" and "6.0 points" uplifts (Sec. 4.1) are relative percentages, 2.6 BERTScore and 4.7 ADA-cosine points in absolute terms<!--calc-->; ADA cosine is the target's own training space (Sec. 4.1).
- The same group's LibriBrain system gains 0.10 BLEU-1 over noise input [[3]](#ref-3); the target gains 0.014, and Table 3 omits that system<!--calc-->.
- Each VICReg term moves BERTScore by at most 0.0034, and without the cosine loss the model falls to 0.8103, below the noise control's 0.819 (Table 3, Table 4)<!--calc-->.

## What the field needs next

- M02: keep the brain module and losses and swap only the target (ADA, speech latent, word embeddings).
- M07: fine-tune the inverter on predicted embeddings, as [[4]](#ref-4) does, and report length-matched WER.
- M12: add the protocol of [[3]](#ref-3) and absolute noise uplifts.

## Questions for the authors

- How were BrainECHO and the word-level decoder re-implemented, over how many runs, and with which BERTScore model and rescaling?
- Which ADA version and inverter checkpoint were used, and was "Language model inversion" the intended citation?
- Does test-session text occur in the training text or the inverter's training data?

## Appendix: literature search

Window: prior = first public before 2026-03; [concurrent] 2026-03 to 2027-03 (target arXiv v1, 9 Sep 2026); [later] after 2027-03.

**M02, topic noninvasive-listened-sentence-text-decoding-target** (also used for M07). Inclusion rule: decoders that output text from scalp EEG, MEG, fMRI or fNIRS while participants listen to spoken language, scored as text; reading, typing, imagery and other production tasks, visual or video stimuli, intracranial recordings, per-item word or segment classification, datasets and competitions without a text decoder, re-evaluations, reviews and neurophysiology excluded; versions merged; works the target cites screened by the same rule. Counts: 116 unique studies by keyword matches (main text), 31 unique studies slot filled for M02, 39 further records by inversion keywords across the whole collection; 194 candidates screened, every one with a decision. Population: 16 prior studies, all classified, one (BrainECHO) from the target's description; 7 [concurrent] studies. Design: neural features fed to a text generator 8 of 16; speech-model latent then a recognizer 3 of 16; language-model candidates scored against brain-derived features 3 of 16; text embedding regressed and generator steered 1 of 16; word classification with rescoring 1 of 16; one sentence embedding inverted to text 0 of 16. Cross-signal design priors outside the population: Neuro2Semantic (intracranial, 2025) and Mind Captioning (fMRI, video, 2024). Recall sample: 30 inversion-keyword records outside the population, none with the design. Read: [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[9]](#ref-9), [[11]](#ref-11) (video captioning from fMRI, text optimized toward decoded features), [[8]](#ref-8); state of the art [[3]](#ref-3); [concurrent] same-group result on another protocol, 65.6% WER on a LibriBrain100 sentence subset [[12]](#ref-12). Known-item recall: 5 of 7 cited decoders found by the keyword rule, 0.71; the two missed were added and excluded by the rule.

## References

Numbered by first citation. BibTeX in the same order and keys: [the-semantic-bottleneck-leveraging-semantic-representations-for-non-invasive-speech-decoding.bib](the-semantic-bottleneck-leveraging-semantic-representations-for-non-invasive-speech-decoding.bib).

1. <a id="ref-1"></a>Landau, G. D., Jayalath, D., Parker Jones, O. “The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.10296](https://doi.org/10.48550/arXiv.2609.10296). arXiv:[2609.10296](https://arxiv.org/abs/2609.10296). Target. arXiv v1, 9 Sep 2026. [wiki: arxiv-2609.10296](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.10296/article.md)
2. <a id="ref-2"></a>Li, J., Song, Z., Wang, J., Zhang, M., Zhang, Z. “BrainECHO: Semantic Brain Signal Decoding through Vector-Quantized Spectrogram Reconstruction for Whisper-Enhanced Text Generation.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2410.14971](https://doi.org/10.48550/arXiv.2410.14971). arXiv:[2410.14971](https://arxiv.org/abs/2410.14971). Prior; acoustic-latent sentence decoder, re-run by the target (Table 3).
3. <a id="ref-3"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.13446](https://doi.org/10.48550/arXiv.2505.13446). arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; same group, LibriBrain brain-to-text with a 250-word set (Table 3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
4. <a id="ref-4"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG.” *Proc. Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). Prior; ada-002 embeddings inverted by a fine-tuned Vec2Text corrector, intracranial. [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md) [wiki: isca-shams25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25_interspeech/article.md)
5. <a id="ref-5"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.17516](https://doi.org/10.48550/arXiv.2403.17516). arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). Prior; fMRI mapped to text embeddings that guide generation. [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
6. <a id="ref-6"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “BrainLLM: Generative Language Decoding from Brain Recordings.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2311.09889](https://doi.org/10.48550/arXiv.2311.09889). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). Prior; fMRI features as a language-model prompt. [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
7. <a id="ref-7"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.01748](https://doi.org/10.48550/arXiv.2403.01748). arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior; MEG through a Whisper speech model. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
8. <a id="ref-8"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; language-model candidates scored by an fMRI encoding model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
9. <a id="ref-9"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2309.07701](https://doi.org/10.48550/arXiv.2309.07701). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior; MEG to word embeddings, then candidate scoring. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
10. <a id="ref-10"></a>Morris, J. X., Kuleshov, V., Shmatikov, V., Rush, A. M. “Text Embeddings Reveal (Almost) As Much As Text.” *Proc. EMNLP 2023*, 2023. doi:[10.18653/v1/2023.emnlp-main.765](https://doi.org/10.18653/v1/2023.emnlp-main.765). arXiv:[2310.06816](https://arxiv.org/abs/2310.06816). Prior; the Vec2Text iterative corrector.
11. <a id="ref-11"></a>Horikawa, T. “Mind Captioning: Evolving descriptive text of mental content from human brain activity.” *bioRxiv*, 2024. doi:[10.1101/2024.04.23.590673](https://doi.org/10.1101/2024.04.23.590673). Prior; caption-level features decoded from fMRI, text optimized toward them (video viewing). [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md)
12. <a id="ref-12"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.40359](https://doi.org/10.48550/arXiv.2609.40359). arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; same group, word-aligned sentence decoding on LibriBrain100. [concurrent] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md)
