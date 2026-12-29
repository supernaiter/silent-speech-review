# DELTA: Language Diffusion-based EEG-to-Text Architecture

MinGyu Jeon, HyoBin Kim. NeurIPS 2025 Workshop: Foundation Models for the Brain and Body, 2025 (first public November 2025). arXiv: [2511.21746](https://arxiv.org/abs/2511.21746)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading | Reading or listening |  | ● Standard (As ZuCo.) |
| M02 Teacher signal | Displayed sentence text | Stimulus text labels |  | ● Standard (As ZuCo.) |
| M03 Train / calibrate | EEG-token pre-training of decoder | Encoder pre-training or none |  | ● Standard (Not ablated; see M06.) |
| M04 Use-time act | Silent reading | Reading or listening |  | ● Standard (Perception only.) |
| M05 Sensing | ZuCo 105-channel EEG | Research EEG |  | ● Standard (Word fixations needed.) |
| M06 Decoding | RVQ tokens + LLaDA-8B | Pretrained autoregressive LM |  | ● Standard (New for EEG; parts not ablated.) |
| M07 Runtime aids | LLaDA-8B, no external LM | Pretrained LM decoder |  | ● Standard (Size confounds the comparison.) |
| M08 Output | Sub-word tokens | Open-vocabulary tokens |  | ● Standard (As Wang and Ji.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Displayed sentences | Stimulus text |  | ● Standard (As ZuCo.) |
| M12 Evaluation | Reprinted baselines; no input control | No input control |  | ▼ Behind (Baselines equal Jo et al. arXiv Table 2.) |
| M13 Hardware & limits | Offline, one GPU | Offline |  | ● Standard (8B model with QLoRA.) |

</details>

## Verdict

DELTA's headline, 21.93 BLEU-1 and 17.24 ROUGE-1 F on ZuCo word-level EEG without teacher forcing (Table 1) [[1]](#ref-1), is level with the best earlier free-running result on a split sharing sentences between training and test, 22.02 and 18.33 for a UniCoRN rerun, and 7.91 BLEU-1 points above its 14.02 on unseen sentences [[2]](#ref-2)<!--calc-->; today the [concurrent] SemKey reaches 8.98 BLEU-1 on a sentence-disjoint split and separates EEG from noise, 2.71% against 0.04% content recall [[3]](#ref-3), a test DELTA lacks. The lead of up to 5.37 points over autoregressive baselines (Abstract) does not stand: all 24 word-level baseline values are identical, to two decimals, to Table 2 of Jo and colleagues' 2024 arXiv version, for models on continuous ZuCo 1.0 features [[4]](#ref-4)<!--calc-->. The decoder, residual-quantized EEG tokens fed to a masked diffusion language model, is new among 20 earlier EEG text decoders (Appendix) but standard: no ablation credits a gain to it. Evaluation is behind: three earlier EEG decoders test noise or shuffled input [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), and DELTA reports no such control and no repeated runs (Sec. 3).

## Against the field, component by component

### M06 Processing: residual-quantized EEG tokens and a masked diffusion decoder

**Usual approach:** Of 20 earlier scalp-EEG decoders with multi-word text output (Appendix), 9 decode autoregressively with a pretrained language model, as Wang and Ji introduced on ZuCo [[6]](#ref-6); 3 use a codebook, DeWave over EEG features [[7]](#ref-7). DELTA quantizes 840 band-channel inputs residually and decodes with LLaDA-8B, pre-trained on masked EEG tokens (Secs. 2-3.2).

**State of the art:** The best free-running decoder on a sentence-disjoint split is the [concurrent] SemKey (2026), a Flan-T5 model (about 799M parameters) steered by EEG-decoded attributes, at 8.98 BLEU-1 on standard references [[3]](#ref-3); DELTA reports no such split (Sec. 3.1).

The claim to be "the first EEG-to-Text framework that combines an RVQ tokenizer and a diffusion-based language model" (Sec. 1) holds: none of the 20 earlier EEG text decoders uses a diffusion or iterative masked text decoder (Appendix). Each half has a precedent: discrete EEG codes in DeWave [[7]](#ref-7), and text restored from fMRI by repeated "masking, unmasking, and candidate selection" with a masked language model in Mind Captioning [[8]](#ref-8). No run uses LLaDA on continuous features, a single codebook or no EEG-token pre-training (Secs. 2-3). An 8-billion-parameter decoder faces baselines of unstated size (Sec. 3.2), confounding scale with decoding scheme. Standard.

### M12 Evaluation: baselines and input controls

**Usual approach:** Of the 20 earlier EEG text decoders, 3 test noise or shuffled input, Yin et al. [[2]](#ref-2), Jo et al. [[4]](#ref-4) and BrainECHO [[5]](#ref-5); 16 report none and 1 is unclassified (Appendix). The [concurrent] GLIM tests noise in every run [[9]](#ref-9).

**State of the art:** SemKey [concurrent] (2026) reports 2.71% content recall from EEG against 0.04% from noise over seeds, while the free-running baseline family scores 2.04% with both [[3]](#ref-3).

Sec. 3.2 says the baselines were "also trained on our RVQ-tokenized EEG data", yet BART's 13.69/2.97/0.82/0.32 BLEU-1 to 4 and 108.43 WER, T5's 16.64 and 111.13, and Pegasus's 8.47 beside zero ROUGE are Jo and colleagues' models on continuous word-level EEG (Table 2 of the arXiv version; Table 1 of the journal version) [[4]](#ref-4)<!--calc-->. Their rows come from ZuCo 1.0 alone and 1,407 test samples<!--calc-->, DELTA's from 2,562 test sentences (Sec. 3.1). The 5.37-point lead thus compares different inputs, data and test sets<!--calc-->.

The missing reference: T5 trained and tested on random numbers scores 15.5 BLEU-1 and BART 14.2, with "no significant differences between EEG and Random conditions across all metrics and models" [[4]](#ref-4). DELTA's condition without word fixations (sentence-level features) reaches 14.82 (Table 1), inside that range<!--calc-->.

The split is a "sentence-based segmentation to avoid the same sentence appearing twice" (Sec. 3.1); an exact 80/10/10 division of 25,616 pairs suggests another subject's reading of a test sentence can sit in training<!--calc-->. Yin and colleagues found 19.47-22.02 BLEU-1 on splits sharing sentences, 13.52-14.02 without [[2]](#ref-2); on sentence-disjoint splits GLIM [concurrent] scores 7.84 and SemKey 8.98 [[3]](#ref-3). DELTA's 21.93 sits in the leaky range<!--calc-->.

Behind on the best comparable work, Jo et al., who trained these same three baselines on random input [[4]](#ref-4); Yin et al. [[2]](#ref-2) and BrainECHO [[5]](#ref-5) also test shuffled or noise input. This undoes the claim of "significant performance improvements over existing SOTA models" (Sec. 1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed sentence text | Stimulus text labels | – | standard |
| M03 Training and adaptation | EEG-token pre-training of decoder | Encoder pre-training or none | – | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo 105-channel EEG | Research EEG | – | standard |
| M06 Processing and decoding | RVQ tokens + LLaDA-8B | Pretrained autoregressive LM (9 of 20) | SemKey, 8.98 BLEU-1 sentence-disjoint, 2026 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | LLaDA-8B, no external LM | Pretrained LM decoder | – | standard |
| M08 Output | Sub-word tokens | Open-vocabulary tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentences | Stimulus text | – | standard |
| M12 Evaluation | Reprinted baselines; no input control | No input control (16 of 20; 1 unclassified) | SemKey 2.71% vs 0.04% noise, 2026 [[3]](#ref-3) | behind |
| M13 Device and cost | Offline, one GPU | Offline | – | standard |

## Where the claims outrun the evidence

- "Conditions identical to real-world inference" (Sec. 1): word-level segments need fixations that ZuCo takes from eye tracking [[4]](#ref-4); with sentence-level features DELTA gives 14.82 BLEU-1 (Table 1).
- "Reliable text generation" (Abstract): one run per model, no spread (Table 1).
- The authors concede a BLEU-4 deficit and high sentence-level WER (Sec. 3.3); word-level WER trails BART and Pegasus too (110.03 vs 108.43, 99.69; Table 1).

## What the field needs next

- M12: rerun DELTA and the baselines on the same tokens, on random and shuffled input, over seeds, on a sentence-disjoint split [[2]](#ref-2); report EEG minus noise.
- M06: with tokens fixed, compare LLaDA-8B with a similar-size autoregressive LLM, and RVQ with continuous features.
- M05: make the sentence-level condition, without word fixations, primary.

## Questions for the authors

- Were the Table 1 baselines retrained on your tokens and split? Why do they equal Jo et al.'s arXiv Table 2?
- Can a test sentence appear in training as read by another subject?
- What are the codebook and step counts, baseline sizes and run count?

## Appendix: literature search

Window (by month): prior = first public before 2025-05; [concurrent] 2025-05 to 2026-05 (target first public 2025-11-22, arXiv v1); [later] after 2026-05. GLIM (2025-05-21) falls in the boundary month and is counted as [concurrent].

Population (both topics): scalp-EEG decoders, including combined M/EEG, whose output is multi-word text (sentence, word or character sequence), from reading, listening, speaking, imagining or typing. Candidates: collection records with EEG and text-decoding keywords (open vocabulary, EEG-to-text, brain-to-text, sentence decoding, BLEU, ROUGE, BART, T5, GPT-2, LLaMA, language model), including records with no year, plus every EEG text decoder in the target's reference list, plus three arXiv decoders outside the collection (SEE, 2024-09; BrainECHO, 2024-10; GLIM, 2025-05-21, [concurrent]); versions merged by real title. Prior population: 20 unique studies (16 with source text in the collection; DeWave and Thought2Text from the target's reference list; SEE and BrainECHO from arXiv). Excluded: isolated-unit classifiers, retrieval without generation, ECoG and fMRI decoders, reviews and datasets. [Concurrent]: 13 records, among them GLIM [[9]](#ref-9) and SemKey [[3]](#ref-3).

**M06 / pretrained-language-model-brain-text-decoder.** Inclusion rule: the population above, labelled by text decoder class. The shared topic table (brain-signal language decoders of all signals) has 7,345 unique studies slot-filled and 688 unique studies by keyword match; this review uses the 20-study EEG population. Decoder class at the target's time (screen, unique studies): pretrained autoregressive language model 9 of 20 (Wang and Ji, DeWave, Yin et al., EEG2TEXT, Jo et al., SEE, BrainECHO with Whisper, Thought2Text from its title, El Gedawy et al.); CTC decoder trained from scratch 8; attention encoder-decoder trained from scratch 2; per-keystroke character classifier 1. Codebook-based discrete representation: 3 of 20 (DeWave over EEG features, read; SEE, cross-modal codebook; BrainECHO, codebook over a Mel-spectrogram space). Diffusion or iterative masked text decoder: 0 of 20; keyword search of the whole collection (LLaDA, masked diffusion language, discrete diffusion, diffusion language model, text diffusion, D3PM, Diffusion-LM) returned 25 records, none an earlier EEG text decoder; the closest design is Mind Captioning (fMRI, read) [[8]](#ref-8), and a diffusion LLM for visual speech recognition is [concurrent]. Read: DeWave [[7]](#ref-7), Mind Captioning [[8]](#ref-8), Jo et al. [[4]](#ref-4); state of the art: SemKey [[3]](#ref-3). The shared table's stored known-item recall, 0.89, refers to its own earlier population, not this one.

**M12 / brain-text-generation-test-controls.** Inclusion rule: the same 20-study population, labelled by input control (model tested on shuffled, random or noise input). The shared topic table has 6,960 unique studies slot-filled and 688 unique studies by keyword match. Input control at the target's time: 3 of 20 (Yin et al., shuffled EEG; Jo et al., random input; BrainECHO, Gaussian noise), 16 without, 1 unclassified (Thought2Text, no source text); [concurrent] GLIM, Gaussian noise at test; tier: keyword screen of the 17 source texts (random input, shuffled input, Gaussian noise, noise input, chance level, permutation test, null model) plus the deciding passages read. Behind rule: 3 earlier EEG text decoders in the population with such a control (Yin et al. [[2]](#ref-2), Jo et al. [[4]](#ref-4), BrainECHO [[5]](#ref-5)), all read at the deciding passage; the best comparable work is Jo et al., with the target's three baselines on ZuCo. State of the art: SemKey [[3]](#ref-3). The shared table's stored known-item recall (0.89) likewise refers to its earlier population.

Known-item recall of this review's run: 2 of the 4 EEG text decoders in the target's reference list (Wang and Ji, Jo et al.) were found by the collection search (0.5); the other 2 were added from the reference list.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jeon, M., Kim, H. “DELTA: Language Diffusion-based EEG-to-Text Architecture.” *NeurIPS 2025 Workshop: Foundation Models for the Brain and Body*, 2025. arXiv:[2511.21746](https://arxiv.org/abs/2511.21746). Target. [wiki: arxiv-2511.21746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21746/article.md)
2. <a id="ref-2"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025, main conference)*, 2025. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior (arXiv 2312.10987, 2023-12); ZuCo reruns with and without teacher forcing under leaky and leak-free splits; shuffled-input test. Values from arXiv v4. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
3. <a id="ref-3"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Concurrent; ZuCo without teacher forcing, sentence-disjoint split, noise-input test, several seeds. [concurrent] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
4. <a id="ref-4"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; arXiv version "Are EEG-to-Text Models Working?" (2405.06459, 2024-05; its Table 2 holds the baseline rows), journal version 2025-12. BART, Pegasus and T5 on ZuCo with and without teacher forcing and with random input. [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
5. <a id="ref-5"></a>Li, J., Song, Z., Wang, J., Zhang, M., Liu, H., Zhang, M., et al. “BrainECHO: Semantic Brain Signal Decoding through Vector-Quantized Spectrogram Reconstruction for Whisper-Enhanced Text Generation.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025, 2762-2778. arXiv:[2410.14971](https://arxiv.org/abs/2410.14971). Prior; EEG/MEG to text through a vector-quantized Mel-spectrogram space and Whisper; Gaussian noise tests.
6. <a id="ref-6"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; pretrained BART decoder on ZuCo. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
7. <a id="ref-7"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; vector-quantized EEG codex before BART; teacher-forced evaluation.
8. <a id="ref-8"></a>Horikawa, T. “Mind captioning: Evolving descriptive text of mental content from human brain activity.” *Science Advances*, 2025, 11(45), eadw1464. doi:[10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464). Prior (bioRxiv 10.1101/2024.04.23.590673, 2024-04); fMRI text generation by iterative masking and unmasking with a masked language model. [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md) [wiki: doi-10.1126-sciadv.adw1464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adw1464/article.md)
9. <a id="ref-9"></a>Liu, X., Shen, D., Liu, X. “Learning Interpretable Representations Leads to Semantically Faithful EEG-to-Text Generation.” *arXiv preprint*, 2025. arXiv:[2505.17099](https://arxiv.org/abs/2505.17099). Concurrent (boundary month); GLIM, ZuCo without teacher forcing, split on unique texts, noise input test. [concurrent]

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
- [`components/M06/pretrained-language-model-brain-text-decoder.csv`](../../components/M06/pretrained-language-model-brain-text-decoder.csv): M06 topic "pretrained-language-model-brain-text-decoder", every candidate paper with its decision (7345 slot-filled, 688 pattern match, usual design in 16, 8 read in full)
- [`components/M12/brain-text-generation-test-controls.csv`](../../components/M12/brain-text-generation-test-controls.csv): M12 topic "brain-text-generation-test-controls", every candidate paper with its decision (6960 slot-filled, 688 pattern match, usual design in 23, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
