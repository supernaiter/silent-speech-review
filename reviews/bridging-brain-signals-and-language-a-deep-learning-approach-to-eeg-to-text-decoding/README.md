# Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding

Mostafa El Gedawy, Omnia Nabil, Omar Mamdouh, Mahmoud Nady, Nour Alhuda Adel, Ahmed Fares. arXiv preprint, 2025. [arXiv:2502.17465](https://arxiv.org/abs/2502.17465)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading of ZuCo sentences | Reading or listening |  | ● Standard (ZuCo 1.0 and 2.0, 30 readers.) |
| M02 Teacher signal | Displayed sentence text | Stimulus text labels |  | ● Standard (As in Wang and Ji.) |
| M03 Train / calibrate | Embedding alignment, then fine-tuning; subject vector | Supervised training on the task |  | ● Standard (Amrani et al. lineage.) |
| M04 Use-time act | Silent reading | Reading or listening |  | ● Standard (Same task at test.) |
| M05 Sensing | ZuCo EEG, 105 channels, fixation-locked words | Research EEG |  | ● Standard (Public preprocessed files.) |
| M06 Decoding | BART, T5 or ProphetNet decoder | BART decoder | 8 of 13 | ● Standard (Backbones compared earlier by Jo et al.) |
| M07 Runtime aids | GPT-4 rewriting of the decoded sentence | Pretrained LM, no external LM |  | ● Standard (Amrani et al. lineage; prompt not given.) |
| M08 Output | Sentence text; gTTS playback on a web page | Open-vocabulary tokens |  | ● Standard (Speech output not evaluated.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Displayed sentences | Stimulus text |  | ● Standard (Single reference per sentence.) |
| M12 Evaluation | BLEU, ROUGE, BERTScore; split, decoding mode, runs unstated | Free-running test output stated | 4 of 13 | ▼ Behind (4 of 13 earlier decoders state free-running output; 2 add an input control.) |
| M13 Hardware & limits | Offline; web demo of uploaded files | Offline analysis |  | ● Standard (No latency or user study.) |

</details>

## Verdict

At 42.34% BLEU-1 and 8.88% BLEU-4 on ZuCo SR v1.0, NR v1.0 and NR v2.0 (Table IV) [[1]](#ref-1), the paper matched but did not exceed Amrani et al., whose architecture it copies (42.75% and 9.56%, reprinted in Table V) [[2]](#ref-2): all ten scores are slightly lower, a 0.41-point BLEU-1 gap from one run<!--calc-->. Today that protocol ranks nothing: Jo et al.'s BART decoder trained and tested on random input scores 41.6% and 8.4% with teacher forcing [[3]](#ref-3), and free-running ZuCo decoding reaches 26.32% BLEU-1 (GLIM [concurrent], as reprinted in [[4]](#ref-4)) [[5]](#ref-5). The one changed component, the decoder language model (T5 and ProphetNet in place of BART), is standard: Jo et al. had already compared BART, Pegasus and T5 on the same ZuCo tasks with and without teacher forcing and with random input [[3]](#ref-3). Evaluation is behind the best comparable work: no split, generation mode, seeds or input control is stated (Secs. III-V), while 4 of the 13 earlier open-vocabulary EEG or MEG text decoders state free-running output and 2 run a random- or noise-input control (Appendix).

## Against the field, component by component

### M06 Processing: decoder language model

**Usual approach:** 8 of the 13 earlier open-vocabulary EEG or MEG text decoders decode with BART, as do Wang and Ji [[6]](#ref-6) and Amrani et al. [[2]](#ref-2), whose pipeline the paper adopts (Sec. IV); 2 of the 13 compare several pretrained backbones (Appendix). The paper retrains the same pipeline with T5 and ProphetNet.

**State of the art:** SemKey (2026) [later] decodes with a frozen Flan-T5-Large and reaches 50.4% 4-way retrieval of the generated sentence (chance 25%) free-running on a sentence-disjoint ZuCo split, against 42.4% for GLIM [[4]](#ref-4).

On the same tasks Jo et al. found T5 ahead of BART (46.0% against 41.2% BLEU-1 with teacher forcing, 16.8% against 11.6% without) and read the T5 advantage, which survives random input, as "specific linguistic knowledge from T5’s pretraining rather than superior neural decoding" [[3]](#ref-3). In Table IV T5 leads at BLEU-1 (42.81% against 42.34%) and BART at BLEU-2 to BLEU-4 (8.88% against 8.1% BLEU-4); the 0.47<!--calc--> point BLEU-1 gap, one run each, is below the ±1.1 spread in Jo et al.'s journal version, so "the BART model has best BLEU" (Sec. IV) rests on no difference beyond run spread. Standard.

### M12 Evaluation: generation mode and input controls

**Usual approach:** 4 of the 13 earlier decoders state free-running test output and 2 of them run a random- or noise-input control (Appendix): Jo et al. [[3]](#ref-3) and MAD; 5 are teacher-forced or leave the mode unstated, as this paper does, which also gives no split, seeds or training settings (Secs. III-V).

**State of the art:** SemKey (2026) [later] tests free-running on a sentence-disjoint split over seven seeds and recovers 2.71% of reference content words from EEG against 0.04% from Gaussian noise [[4]](#ref-4).

If the paper decoded with teacher forcing, its BART row (42.34% BLEU-1, 8.88% BLEU-4, 32.66% ROUGE-1 F) lies within 0.8 points of Jo et al.'s teacher-forced BART trained and tested on random input (41.6%, 8.4%, 32.3%), near four times the 11.6% that model family reaches free-running on EEG [[3]](#ref-3)<!--calc-->. Jo et al. used the Wang and Ji encoder, not this one, so the transfer is an inference. Table VI outputs keep the reference's word positions ("the wars election, the was his wife moved to Florida,Dade County, Florida."), which matches the position-locked output of teacher-forced decoding. Behind on the best comparable work: four earlier decoders state free-running output, and Jo et al. ran it with a random-input control on this decoder family and these tasks. Without either, two claims are unsupported: the abstract's "The research proves how this framework functions as an effective approach to generate meaningful and correct texts", and Sec. IV's "The model effectively decodes named entities, particularly those present in the training set".

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading of ZuCo sentences | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed sentence text | Stimulus text labels | – | standard |
| M03 Training and adaptation | Embedding alignment, then fine-tuning; subject vector | Supervised training on the task | – | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo EEG, 105 channels, fixation-locked words | Research EEG | – | standard |
| M06 Processing and decoding | BART, T5 or ProphetNet decoder | BART decoder (8) | SemKey (2026), frozen Flan-T5, 50.4% vs 42.4% 4-way | standard |
| M07 Lexicon and LM | GPT-4 rewriting of the decoded sentence | Pretrained LM, no external LM | – | standard |
| M08 Output | Sentence text; gTTS playback on a web page | Open-vocabulary tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentences | Stimulus text | – | standard |
| M12 Evaluation | BLEU, ROUGE, BERTScore; split, decoding mode, runs unstated | Free-running test output stated (4) | SemKey (2026), content recall 2.71% EEG vs 0.04% noise | behind |
| M13 Device and cost | Offline; web demo of uploaded files | Offline analysis | – | standard |

## Where the claims outrun the evidence

- The abstract (p. 1) claims higher BLEU, ROUGE and BERTScore than current methods, and Sec. VII (p. 17) repeats it; Tables IV and V (p. 14) put all ten BART scores below Amrani et al. The authors call them "very close", citing limited GPU and RAM (p. 12).
- Sec. VI (p. 16) lists "an ablation study that examines each module's contributions"; Tables IV-VI hold only the backbone swap and BART with or without GPT-4.
- The text reports ROUGE-2-F 9.60% and BLEU-4 8.89% (p. 12); Table IV (p. 14) has no ROUGE-2 column and gives 8.88%.
- GPT-4 rewriting is credited with the best BERTScore (p. 14), yet it adds 1.38 BERTScore F points and costs 1.62 BLEU-1<!--calc--> (Table IV), from one run each; the prompt is omitted (p. 11).
- The objectives promise user studies with people with communication impairments and real-time processing (p. 3); neither is reported. The web platform voices uploaded preprocessed files through gTTS (Appendix A): no live decoding. The authors concede 30 subjects reading English (pp. 14-16).

## What the field needs next

- M12: rerun free-running on a sentence-disjoint ZuCo split beside a random-input model, as in Jo et al., over several seeds.
- M06: rank backbones by the EEG-minus-random-input gap.
- M07: apply the GPT-4 rewrite to the random-input model's output too.

## Questions for the authors

- Were the Table IV sentences generated free-running, or with reference tokens fed to the decoder?
- Where do the ROUGE-2-F 9.60% and the module ablation listed in Sec. VI come from?
- What prompt was given to GPT-4 in Sec. III-H?

## Appendix: literature search

Window: prior = first public before 2024-08; [concurrent] 2024-08 to 2025-08 (target first public 2025-02, arXiv v1); [later] after 2025-08. Both topics use one population: decoders of scalp EEG or MEG whose output is open-vocabulary multi-word text for sentences read, heard, typed or imagined; invasive, fMRI-only, isolated-unit, closed-set, retrieval-only and acoustic-output studies, datasets and reviews excluded; versions merged by title, each dated and labelled by its first public version. Keyword match over the brain-signal language population: 863 records, 688 unique studies; every record decided (include 58, exclude 805); unclassified 0. Studies the target cites: Wang and Ji, DeWave, Feng et al. (C-SCL, arXiv:2301.09237) and Amrani et al. included (the last three without source text in the collection, labelled from their abstracts or the target's description); its ECoG, intracortical, fMRI, dataset, speller and isolated-unit citations excluded. Added without source text, labelled from their abstracts: UniCoRN (arXiv:2307.05355), BELT (arXiv:2309.12056), E2T-PTR (arXiv:2402.17433). Prior population: 13 unique studies (Wang and Ji, UniCoRN, Feng et al., MEG semantic reconstruction, BELT, DeWave, Amrani et al., Yin et al. v1, E2T-PTR, NeuSpeech, EEG2TEXT, Jo et al., MAD); [concurrent] 10. Same-group priors: 0. Read at the passages that decide each design: [[3]](#ref-3) and [[7]](#ref-7); read for the state of the art: [[4]](#ref-4); values of [[6]](#ref-6) read at its result table. Known-item recall for this review: 7 known items (the 4 decoders the target cites, plus UniCoRN, BELT and E2T-PTR), 1 of 7 (0.14) in the collection and 7 of 7 in the population.

- M06, eeg-text-decoder-language-model-conditioning. Inclusion rule: the population above; design compared: which pretrained language model decodes the brain features and whether several backbones are compared. Slot-filled: 7,345 unique studies; keyword matches 688. Prior designs (of 13, confirmed per study or from abstracts): BART decoder 8; pretrained decoder with the backbone not named in the abstract 2 (UniCoRN, BELT); two or more backbones compared 2 (Jo et al., Feng et al.); other decoders (Whisper-type or language-model candidate search) 3. The topic table's earlier seed set gives 1.0.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: stated generation mode at test and random-, noise- or shuffled-input controls. Slot-filled: 6,960 unique studies; keyword matches 688. Prior (of 13, confirmed per study or from abstracts): free-running test output stated 4 (MEG semantic reconstruction, NeuSpeech, Jo et al., MAD); random- or noise-input control 2 (Jo et al., MAD); teacher-forced or generation mode unstated 5 (Wang and Ji, DeWave, Amrani et al., Yin et al. v1, EEG2TEXT); not determined 4 (Feng et al., UniCoRN, BELT, E2T-PTR). Yin et al.'s shuffled-input test and teacher-forcing reruns first appear in v4 (2025-08) and count as [later]. The topic table's earlier seed set gives 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>El Gedawy, M., Nabil, O., Mamdouh, O., Nady, M., Adel, N. A., Fares, A. “Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding.” *arXiv preprint*, 2025. arXiv:[2502.17465](https://arxiv.org/abs/2502.17465). Target. arXiv v1. [wiki: arxiv-2502.17465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17465/article.md)
2. <a id="ref-2"></a>Amrani, H., Micucci, D., Napoletano, P. “Deep Representation Learning for Open Vocabulary Electroencephalography-to-Text Decoding.” *IEEE Journal of Biomedical and Health Informatics*, 2026, 30, 3593-3600. doi:[10.1109/JBHI.2024.3416066](https://doi.org/10.1109/JBHI.2024.3416066). arXiv:[2312.09430](https://arxiv.org/abs/2312.09430). Prior; the architecture the target reproduces; its values are reprinted in the target's Table V.
3. <a id="ref-3"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior. arXiv v1 10 May 2024 titled "Are EEG-to-Text Models Working?" has the backbone, teacher-forcing and random-input results; run spreads come from the journal version (2025). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluating-eeg-to-text-models-through-noise-based-performance-analysis) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
4. <a id="ref-4"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; SemKey, frozen Flan-T5-Large decoder, noise-input test, seven seeds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/escaping-the-bleu-trap-a-signal-grounded-framework-with-decoupled-semantic-guidance-for-eeg-to-text-decoding) [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
5. <a id="ref-5"></a>Liu, X., Shen, D., Liu, X. “Learning Interpretable Representations Leads to Semantically Faithful EEG-to-Text Generation.” *arXiv preprint*, 2025. arXiv:[2505.17099](https://arxiv.org/abs/2505.17099). Concurrent; free-running ZuCo decoder (GLIM), values as reprinted in SemKey Table 1. [concurrent]
6. <a id="ref-6"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *AAAI Conference on Artificial Intelligence*, 2022. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
7. <a id="ref-7"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025, main conference)*, 2025. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). arXiv v1 2023-12; the shuffled-input test and the reruns with and without teacher forcing first appear in v4 (2025-08), later than the target. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)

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
- [`components/M06/eeg-text-decoder-language-model-conditioning.csv`](../../components/M06/eeg-text-decoder-language-model-conditioning.csv): M06 topic "eeg-text-decoder-language-model-conditioning", every candidate paper with its decision (7345 slot-filled, 688 pattern match, usual design in 11, 3 read in full)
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
