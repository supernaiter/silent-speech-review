# Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding

Mostafa El Gedawy, Omnia Nabil, Omar Mamdouh, Mahmoud Nady, Nour Alhuda Adel, Ahmed Fares. arXiv preprint, 2025. [arXiv:2502.17465](https://arxiv.org/abs/2502.17465)

## Verdict

At 42.34% BLEU-1 and 8.88% BLEU-4 on ZuCo (Table IV) [[1]](#ref-1), the paper stood below the best earlier results: Amrani et al., whose architecture it copies (42.75% and 9.56%, reprinted in Table V) [[2]](#ref-2), and EEG2TEXT (45.2% and 14.1%) [[3]](#ref-3); today such numbers rank nothing, since a BART decoder trained and tested on random input scores 41.6% and 8.4% with teacher forcing [[4]](#ref-4), while free-running ZuCo decoding reaches 21.93% BLEU-1 (DELTA [later]) [[5]](#ref-5). The one changed component, the decoder language model (T5 and ProphetNet in place of BART), is standard: Jo et al. had already compared backbones on the same ZuCo tasks, with spreads and random input [[4]](#ref-4). Evaluation is behind: no split, generation mode, seeds or input control is stated (Secs. III-V), while 3 of the 10 earlier open-vocabulary EEG or MEG text decoders ran a random-, noise- or shuffled-input control (Appendix). The abstract's claim of higher scores "when compared to current methods" is contradicted by Tables IV and V, where every BART score sits below the reprinted Amrani et al. values.

## Against the field, component by component

### M06 Processing: decoder language model

**Usual approach:** 7 of the 10 earlier open-vocabulary EEG or MEG text decoders decode with BART, as do Wang and Ji [[6]](#ref-6) and Amrani et al. [[2]](#ref-2), whose pipeline the paper adopts (Sec. IV); 2 of the 10 compare several pretrained backbones (Appendix). The paper retrains the same pipeline with T5 and ProphetNet.

**State of the art:** SemKey (2026) [later] decodes with a frozen Flan-T5-Large and reaches 50.4% 4-way retrieval of the generated sentence (chance 25%) on a sentence-disjoint ZuCo split without teacher forcing, over seven seeds, against 42.4% for GLIM [[7]](#ref-7).

Jo et al. ran BART, Pegasus and T5 on SR v1.0 + NR v1.0 + NR v2.0 (T5 46.0% against BART 41.2% BLEU-1 with teacher forcing, 16.8% against 11.6% without), and "T5 consistently achieved BLEU-1 scores approximately 3 higher than other models across both EEG and noise conditions" [[4]](#ref-4). Table IV repeats that ordering at BLEU-1 (T5 42.81% against BART 42.34%), yet Sec. IV reads Fig. 6 as "the BART model has best BLEU". The 0.47<!--calc--> point gap, one run per backbone, is below the ±1.1 spread Jo et al. report for BART. Because the T5 advantage survives random input, a backbone ranking on this protocol measures language-model priors, not EEG decoding. Standard.

### M12 Evaluation: generation mode and input controls

**Usual approach:** 5 of the 10 earlier decoders state free-running test output and 3 run a random-, noise- or shuffled-input control (Appendix): Jo et al. [[4]](#ref-4) Yin et al. (shuffled input: 51.12% against 50.02% BLEU-1) [[8]](#ref-8); and MAD. The paper reports no control, split, test-set size, seeds or training settings (Secs. III-V).

**State of the art:** SemKey (2026) [later] tests free-running on a sentence-disjoint split over seven seeds and recovers 2.71% of reference content words from EEG against 0.04% from Gaussian noise [[7]](#ref-7).

The headline BART row (42.34% BLEU-1, 8.88% BLEU-4, 32.66% ROUGE-1 F) lies within 0.8 points of Jo et al.'s teacher-forced BART trained and tested on random input (41.6%, 8.4%, 32.3%) and near four times the 11.6% that model family reaches free-running on EEG [[4]](#ref-4)<!--calc-->. Table VI outputs keep the reference's word positions with substituted words ("the wars election, the was his wife moved to Florida,Dade County, Florida."), the pattern of teacher-forced decoding<!--calc-->. Behind on the best comparable work: three earlier decoders ran an input control, Jo et al. on this decoder family and these ZuCo tasks. This undoes the abstract's comparative claim and the Sec. V backbone ranking: neither is distinguishable from a model that saw no EEG.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading of ZuCo sentences | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed sentence text | Stimulus text labels | – | standard |
| M03 Training and adaptation | Embedding alignment, then fine-tuning; subject vector | Supervised training on the task | – | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo EEG, 105 channels, fixation-locked words | Research EEG | – | standard |
| M06 Processing and decoding | BART, T5 or ProphetNet decoder | BART decoder (7) | SemKey (2026), frozen Flan-T5, 50.4% vs 42.4% 4-way | standard |
| M07 Lexicon and LM | GPT-4 rewriting of the decoded sentence | Pretrained LM, no external LM | – | standard |
| M08 Output | Sentence text; gTTS playback on a web page | Open-vocabulary tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentences | Stimulus text | – | standard |
| M12 Evaluation | BLEU, ROUGE, BERTScore; split, decoding mode, runs unstated | Free-running test output stated (5) | SemKey (2026), content recall 2.71% EEG vs 0.04% noise | behind |
| M13 Device and cost | Offline; web demo of uploaded files | Offline analysis | – | standard |

## Where the claims outrun the evidence

- The abstract (p. 1) claims higher BLEU, ROUGE and BERTScore than current methods, and Sec. VII (p. 17) repeats it; Tables IV and V (p. 14) put all ten BART scores below Amrani et al. The authors call the results "very close" and cite limited GPU and RAM (Sec. V, p. 12).
- Sec. VI (p. 16) lists "an ablation study that examines each module's contributions"; Tables IV-VI hold only the backbone swap and BART with or without GPT-4.
- The text reports ROUGE-2-F 9.60% and BLEU-4 8.89% (p. 12); Table IV (p. 14) has no ROUGE-2 column and gives 8.88%.
- GPT-4 rewriting is credited with the best BERTScore (p. 14), yet it adds 1.38 BERTScore F points and costs 1.62 BLEU-1<!--calc--> (Table IV), from one run each; the prompt is omitted (p. 11).
- The objectives promise user studies with people with communication impairments and real-time processing (p. 3); neither is reported. The web platform reads uploaded preprocessed files and voices output through gTTS (Appendix A): no live decoding. The authors concede 30 English-speaking subjects (p. 14).

## What the field needs next

- M12: rerun the pipeline free-running on a sentence-disjoint ZuCo split beside a random-input model, as in Jo et al., with spreads over seeds.
- M06: rank backbones only by the gap between EEG and random input under that protocol.
- M07: apply the GPT-4 rewrite to the random-input model's output too.

## Questions for the authors

- Were the Table IV sentences generated free-running, or with reference tokens fed to the decoder?
- Did any test sentence also occur in training?
- Where do the ROUGE-2-F 9.60% and the module ablation listed in Sec. VI come from?
- What prompt was given to GPT-4 in Sec. III-H?

## Appendix: literature search

Window: prior = first public before 2024-08; [concurrent] 2024-08 to 2025-08 (target first public 2025-02, arXiv v1); [later] after 2025-08. Both topics use one population: decoders of scalp EEG or MEG whose output is open-vocabulary multi-word text for sentences read, heard, typed or imagined; invasive, fMRI-only, isolated-unit, closed-set, retrieval-only and acoustic-output studies, datasets and reviews excluded; versions merged by title. Keyword match over the brain-signal language population: 863 records, 688 unique studies; every record decided (include 58, exclude 805); unclassified 0. Studies the target cites: Wang and Ji, DeWave, Feng et al. (C-SCL, arXiv:2301.09237) and Amrani et al. included (the last three without source text in the collection, labelled from their abstracts or the target's description); its ECoG, intracortical, fMRI, dataset, speller and isolated-unit citations excluded. Prior population: 10 unique studies (Wang and Ji, Feng et al., MEG semantic reconstruction, DeWave, Amrani et al., Yin et al., NeuSpeech, EEG2TEXT, Jo et al., MAD); [concurrent] 10. Same-group priors: 0. Read in full besides the target: [[4]](#ref-4) and [[8]](#ref-8) at the passages that decide each design, [[7]](#ref-7) for the state of the art; values of [[6]](#ref-6), [[3]](#ref-3) and [[5]](#ref-5) read at their result tables.

- M06, eeg-text-decoder-language-model-conditioning. Inclusion rule: the population above; design compared: which pretrained language model decodes the brain features and whether several backbones are compared. Slot-filled: 7,345 unique studies; keyword matches 688. Prior designs (of 10, confirmed per study): BART decoder 7; two or more backbones compared 2 (Jo et al., Feng et al.); other decoders (Whisper-type or language-model candidate search) 3. Known-item recall: the 4 decoders the target cites are all in the population; the topic table's earlier seed set gives 1.0.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: stated generation mode at test and random-, noise- or shuffled-input controls. Slot-filled: 6,960 unique studies; keyword matches 688. Prior (of 10, confirmed per study): free-running test output stated 5; random-, noise- or shuffled-input control 3 (Jo et al., Yin et al., MAD); teacher-forced or generation mode unstated 4 (Wang and Ji, DeWave, Amrani et al., EEG2TEXT); not determined 1 (Feng et al.). Known-item recall: the topic table's earlier seed set gives 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [bridging-brain-signals-and-language-a-deep-learning-approach-to-eeg-to-text-decoding.bib](bridging-brain-signals-and-language-a-deep-learning-approach-to-eeg-to-text-decoding.bib).

1. <a id="ref-1"></a>El Gedawy, M., Nabil, O., Mamdouh, O., Nady, M., Adel, N. A., Fares, A. “Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding.” *arXiv preprint*, 2025. arXiv:[2502.17465](https://arxiv.org/abs/2502.17465). Target. arXiv v1. [wiki: arxiv-2502.17465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17465/article.md)
2. <a id="ref-2"></a>Amrani, H., Micucci, D., Napoletano, P. “Deep Representation Learning for Open Vocabulary Electroencephalography-to-Text Decoding.” *IEEE Journal of Biomedical and Health Informatics*, 2026, 30, 3593-3600. doi:[10.1109/JBHI.2024.3416066](https://doi.org/10.1109/JBHI.2024.3416066). arXiv:[2312.09430](https://arxiv.org/abs/2312.09430). Prior; the architecture the target reproduces; its values are reprinted in the target's Table V.
3. <a id="ref-3"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824-1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior; arXiv preprint title: "EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
4. <a id="ref-4"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior. arXiv v1 10 May 2024 titled "Are EEG-to-Text Models Working?"; values from the published version. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluating-eeg-to-text-models-through-noise-based-performance-analysis) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
5. <a id="ref-5"></a>Jeon, M., Kim, H. “DELTA: Language Diffusion-based EEG-to-Text Architecture.” *NeurIPS 2025 Workshop: Foundation Models for the Brain and Body*, 2025. arXiv:[2511.21746](https://arxiv.org/abs/2511.21746). Later; free-running ZuCo decoding. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/delta-language-diffusion-based-eeg-to-text-architecture) [wiki: arxiv-2511.21746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21746/article.md)
6. <a id="ref-6"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *AAAI Conference on Artificial Intelligence*, 2022. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
7. <a id="ref-7"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; SemKey, frozen Flan-T5-Large decoder, noise-input test, seven seeds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/escaping-the-bleu-trap-a-signal-grounded-framework-with-decoupled-semantic-guidance-for-eeg-to-text-decoding) [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
8. <a id="ref-8"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025, main conference)*, 2025. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior; ZuCo reruns with and without teacher forcing; shuffled-input test. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
