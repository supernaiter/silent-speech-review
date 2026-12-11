# DELTA: Language Diffusion-based EEG-to-Text Architecture

MinGyu Jeon, HyoBin Kim. NeurIPS 2025 Workshop: Foundation Models for the Brain and Body, 2025 (first public November 2025). arXiv: [2511.21746](https://arxiv.org/abs/2511.21746)

## Verdict

DELTA's headline, 21.93 BLEU-1 and 17.24 ROUGE-1 F on ZuCo word-level EEG without teacher forcing (Table 1) [[1]](#ref-1), is level with, not above, the best earlier free-running result, 22.02 and 18.33 for a UniCoRN rerun on a split sharing sentences between training and test, which falls to 14.02 and 11.95 on unseen sentences [[2]](#ref-2); today the [concurrent] SemKey separates EEG from noise, 2.71% against 0.04% content recall [[3]](#ref-3), a test DELTA lacks. The lead of up to 5.37 points over autoregressive baselines (Abstract) does not stand: all 24 word-level baseline values equal, to rounding, those Jo and colleagues published for continuous-feature models on ZuCo 1.0 [[4]](#ref-4)<!--calc-->. The decoder, residual-quantized EEG tokens fed to a masked diffusion language model, is new among 18 earlier EEG text decoders (Appendix) but standard: no ablation credits a gain to it. Evaluation is behind: four earlier decoders test noise, null or shuffled input [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[4]](#ref-4), and DELTA reports no such control and no repeated runs (Sec. 3).

## Against the field, component by component

### M06 Processing: residual-quantized EEG tokens and a masked diffusion decoder

**Usual approach:** Of 18 earlier scalp-EEG decoders with multi-word text output (Appendix), the 7 that generate open-vocabulary sentences decode autoregressively with a pretrained language model, as Wang and Ji introduced on ZuCo [[7]](#ref-7); one, DeWave, first quantizes EEG [[8]](#ref-8). DELTA quantizes 840 band-channel inputs residually and fills a fully masked sentence with LLaDA-8B, pre-trained on masked EEG tokens (Secs. 2-3.2).

**State of the art:** The [concurrent] SemKey (2026), an autoregressive LLM steered by EEG-decoded attributes, gives 2.71% content recall against 0.04% from noise on a sentence-disjoint split [[3]](#ref-3); DELTA has no noise result to compare (Table 1).

The claim to be "the first EEG-to-Text framework that combines an RVQ tokenizer and a diffusion-based language model" (Sec. 1) holds: none of the 18 earlier EEG text decoders uses a diffusion or iterative masked text decoder (Appendix). Each half has a precedent, though: discrete EEG tokens in DeWave [[8]](#ref-8), and text restored from fMRI by repeated "masking, unmasking, and candidate selection" with a masked language model in Mind Captioning [[9]](#ref-9). No run uses LLaDA on continuous features, a single codebook, or no EEG-token pre-training, and codebook and step counts are not given (Secs. 2-3). An 8-billion-parameter decoder faces baselines of unstated size (Sec. 3.2), so scale is confounded with the decoding scheme. Standard.

### M12 Evaluation: baselines and input controls

**Usual approach:** Of the 18 earlier EEG text decoders, 2 test shuffled or random input, Yin et al. [[2]](#ref-2) and Jo et al. [[4]](#ref-4); 15 report none and 1 is unclassified (Appendix). DELTA runs none.

**State of the art:** SemKey [concurrent] (2026) reports 2.71% content recall from EEG against 0.04% from noise over seeds, while the free-running baseline family scores 2.04% with both [[3]](#ref-3).

Sec. 3.2 says the baselines were "also trained on our RVQ-tokenized EEG data". Yet BART's 13.69/2.97/0.82/0.32 BLEU-1 to 4 and 108.43 WER are the 13.7/3.0/0.8/0.3 and 108.4 that Jo and colleagues report for BART on continuous word-level EEG (their Table 1) [[4]](#ref-4); T5 (16.64 against 16.6) and Pegasus, down to its zero ROUGE beside 8.47 BLEU-1, match too<!--calc-->. Their rows come from ZuCo 1.0 alone and 1,407 test samples<!--calc-->, DELTA's from 2,562 test sentences (Sec. 3.1). The 5.37-point lead thus compares different inputs, data and test sets<!--calc-->.

The missing reference point: T5 trained and tested on random numbers scores 15.5 BLEU-1 and BART 14.2, with "no significant differences between EEG and Random conditions across all metrics and models" [[4]](#ref-4). DELTA's onset-free condition reaches 14.82 (Table 1), inside that range<!--calc-->.

The split is a "sentence-based segmentation to avoid the same sentence appearing twice" (Sec. 3.1); an exact 80/10/10 division of 25,616 pairs suggests another subject's reading of a test sentence can sit in training<!--calc-->. On such splits Yin and colleagues found 20.41-22.02 BLEU-1 falling to 13.52-14.02 on unseen sentences [[2]](#ref-2), more than DELTA's 5.29-point margin over T5<!--calc-->.

Behind on the best comparable work, Jo et al. [[4]](#ref-4); Makin et al. [[5]](#ref-5), Tang et al. [[6]](#ref-6) and Yin et al. [[2]](#ref-2) also test brain-free or shuffled input. This undoes the claim of "significant performance improvements over existing SOTA models" (Sec. 1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed sentence text | Stimulus text labels | – | standard |
| M03 Training and adaptation | EEG-token pre-training of decoder | Encoder pre-training or none | – | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo 105-channel EEG | Research EEG | – | standard |
| M06 Processing and decoding | RVQ tokens + LLaDA-8B | Pretrained autoregressive LM (7 of 18) | SemKey 2.71% vs 0.04% noise, 2026 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | LLaDA-8B, no external LM | Pretrained LM decoder | – | standard |
| M08 Output | Sub-word tokens | Open-vocabulary tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentences | Stimulus text | – | standard |
| M12 Evaluation | Reprinted baselines; no input control | No input control (15 of 18; 1 unclassified) | SemKey 2.71% vs 0.04% noise, 2026 [[3]](#ref-3) | behind |
| M13 Device and cost | Offline, one GPU | Offline | – | standard |

## Where the claims outrun the evidence

- "Conditions identical to real-world inference" (Sec. 1): word-level segments need reading onsets that ZuCo takes from eye tracking [[4]](#ref-4); without them DELTA gives 14.82 BLEU-1 (Table 1).
- "Reliable text generation" (Abstract): one run per model, no spread or significance test (Table 1).
- Learned "syntax" (Sec. 3.4): a language prior yields such templates [[3]](#ref-3).
- The authors concede a BLEU-4 deficit and high sentence-level WER (Sec. 3.3); word-level WER also trails BART and Pegasus (110.03 against 108.43 and 99.69; Table 1).

## What the field needs next

- M12: rerun DELTA and the baselines on the same tokens, on random and shuffled input, over seeds, on a sentence-disjoint split [[2]](#ref-2); report EEG minus noise.
- M06: with tokens fixed, compare LLaDA-8B with an autoregressive LLM of similar size, and RVQ with continuous features.
- M05: make the onset-free sentence-level condition primary.

## Questions for the authors

- Were the Table 1 baselines retrained on your tokens and split? Why do they equal Jo et al.'s Table 1?
- Can a test sentence appear in training as read by another subject?
- What are the codebook count and size, denoising steps, baseline sizes and run count?

## Appendix: literature search

Window: prior = first public before 2025-05; [concurrent] 2025-05 to 2026-05 (target first public 2025-11, arXiv v1); [later] after 2026-05.

Population (both topics): scalp-EEG decoders, including combined M/EEG, whose output is multi-word text (sentence, word or character sequence), from reading, listening, speaking, imagining or typing. Candidates: collection records with EEG and text-decoding keywords (open vocabulary, EEG-to-text, brain-to-text, sentence decoding, BLEU, ROUGE, BART, T5, GPT-2, LLaMA, language model), including records with no year, plus every EEG text decoder in the target's reference list; versions merged by real title. Prior population: 18 unique studies (16 with source text; DeWave and Thought2Text from the target's reference list). Excluded: isolated-unit classifiers, retrieval without generation, ECoG and fMRI decoders, reviews and datasets. [Concurrent]: 12 records, among them SemKey [[3]](#ref-3).

**M06 / pretrained-language-model-brain-text-decoder.** Inclusion rule: the population above, labelled by text decoder class. The shared topic table (brain-signal language decoders of all signals) has 7,345 unique studies slot-filled and 688 unique studies by pattern match; this review uses the 18-study EEG population. Known-item recall stored with the shared table: 0.89 (its earlier population). Decoder class at the target's time (screen, unique studies): pretrained autoregressive language model 7 of 18 (Wang and Ji, DeWave, Yin et al., EEG2TEXT, Jo et al., Thought2Text from its title, El Gedawy et al.); CTC decoder trained from scratch 8; attention encoder-decoder trained from scratch 2; per-keystroke character classifier 1. Vector-quantized EEG codes before the text decoder: 1 of 18 (DeWave, read). Diffusion or iterative masked text decoder: 0 of 18; keyword search of the whole collection (LLaDA, masked diffusion language, discrete diffusion, diffusion language model, text diffusion, D3PM, Diffusion-LM) returned 25 records, none an earlier EEG text decoder; the closest design is Mind Captioning (fMRI, read) [[9]](#ref-9), and a diffusion LLM for visual speech recognition is [concurrent]. Read: DeWave [[8]](#ref-8), Mind Captioning [[9]](#ref-9), Jo et al. [[4]](#ref-4); state of the art: SemKey [[3]](#ref-3).

**M12 / brain-text-generation-test-controls.** Inclusion rule: the same 18-study population, labelled by input control (model trained and tested on shuffled, random or noise input, or scored against a brain-free null). The shared topic table has 6,960 unique studies slot-filled and 688 unique studies by pattern match. Input control at the target's time: 2 of 18 (Yin et al., shuffled EEG; Jo et al., random input), 15 without, 1 unclassified (Thought2Text, no source text); tier: keyword screen of the 16 source texts (random input, shuffled input, Gaussian noise, noise input, chance level, permutation test, null model) plus the deciding passages read. Behind rule: 4 earlier brain-signal text decoders with such a control, all read at the deciding passage (Makin et al. [[5]](#ref-5), Tang et al. [[6]](#ref-6), Yin et al. [[2]](#ref-2), Jo et al. [[4]](#ref-4)); the best comparable work is Jo et al., with the target's three baselines on ZuCo. State of the art: SemKey [[3]](#ref-3).

Known-item recall: 0.89 for the shared topic tables (their earlier populations); for this review's population, 2 of the 4 EEG text decoders in the target's reference list (Wang and Ji, Jo et al.) were found by the collection search (0.5), and the other 2 were added from the reference list.

## References

Numbered by first citation. BibTeX in the same order and keys: [delta-language-diffusion-based-eeg-to-text-architecture.bib](delta-language-diffusion-based-eeg-to-text-architecture.bib).

1. <a id="ref-1"></a>Jeon, M., Kim, H. “DELTA: Language Diffusion-based EEG-to-Text Architecture.” *NeurIPS 2025 Workshop: Foundation Models for the Brain and Body*, 2025. arXiv:[2511.21746](https://arxiv.org/abs/2511.21746). Target. [wiki: arxiv-2511.21746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21746/article.md)
2. <a id="ref-2"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior; ZuCo reruns with and without teacher forcing under leaky and leak-free splits; shuffled-input test. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
3. <a id="ref-3"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Concurrent; ZuCo without teacher forcing, sentence-disjoint split, noise-input test, several seeds. [concurrent] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
4. <a id="ref-4"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior (arXiv 2405.06459, 2024-05); BART, Pegasus and T5 on ZuCo with and without teacher forcing and with random input. [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
5. <a id="ref-5"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior; free-running encoder-decoder with a noise-input control. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
6. <a id="ref-6"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior (bioRxiv 2022-09); language-model null sequences without brain data as a floor. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
7. <a id="ref-7"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; pretrained BART decoder on ZuCo. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
8. <a id="ref-8"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; vector-quantized EEG codex before BART; teacher-forced evaluation.
9. <a id="ref-9"></a>Horikawa, T. “Mind captioning: Evolving descriptive text of mental content from human brain activity.” *Science Advances*, 2025, 11(45), eadw1464. doi:[10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464). Prior (bioRxiv 10.1101/2024.04.23.590673, 2024-04); fMRI text generation by iterative masking and unmasking with a masked language model. [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md) [wiki: doi-10.1126-sciadv.adw1464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adw1464/article.md)
