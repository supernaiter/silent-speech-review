# On Creating A Brain-To-Text Decoder

Zenon Lamprou, Yashar Moshfeghi. arXiv preprint, 2025 (first public January 2025). arXiv: [2501.06326](https://arxiv.org/abs/2501.06326)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading (ZuCo); attempted speech (T12) | Reading or attempted speech |  | ● Standard (Paper calls T12 data reading.) |
| M02 Teacher signal | Stimulus sentence text | Stimulus text labels |  | ● Standard (As ZuCo and T12.) |
| M03 Train / calibrate | wav2vec 2.0, data2vec; BENDR, EEG-Conformer | Self-supervised encoder (raw ZuCo: 2 of 2) |  | ● Standard (Same encoders as DeWave baselines; runs failed.) |
| M04 Use-time act | Silent reading; attempted speech | Reading or attempted speech |  | ● Standard (Offline only.) |
| M05 Sensing | ZuCo scalp EEG; T12 intracortical arrays | Research EEG; intracortical arrays |  | ● Standard (Public data.) |
| M06 Decoding | Raw sentence EEG, Conformer + CTC | CTC from scratch |  | ● Standard (Negative CTC loss and divergence (Sec. 5).) |
| M07 Runtime aids | LLM swap after BART; no LM with CTC | Pretrained LM decoder or n-gram LM |  | ✕ Not reported (Results discarded (Sec. 5).) |
| M08 Output | 26 letters or phonemes | Characters or phonemes |  | ● Standard (As earlier CTC decoders.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Displayed or cued sentences | Stimulus text |  | ● Standard (As the data sets.) |
| M12 Evaluation | BLEU/ROUGE, order unstated; no split, no WER | WER on held-out T12 sentences (3 of 3) |  | ▼ Behind (No random-input reference.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (Offline; no device claim.) |

</details>

## Verdict

The paper's character CTC decoder scores 0.07 BLEU and 0.001 ROUGE on the T12 intracortical attempted-speech recordings, with no word error rate (Table 2) [[1]](#ref-1), where the best published prior decoder reached 8.9% word error rate on the competition holdout [[2]](#ref-2) (the leaderboard stood at 5.8% from June 2024, written up in the [concurrent] report [[3]](#ref-3)) and the best today, [later], 5.01% [[4]](#ref-4); on ZuCo reading EEG its best value, 0.13 BLEU of unstated order and scale, has no random-input run of its own. The changed components, raw sentence-level EEG into a Conformer CTC decoder with self-supervised or pre-trained encoders, are standard: DeWave had decoded raw ZuCo waves with Wave2Vec and BENDR encoders 16 months earlier [[5]](#ref-5)<!--calc-->, against the paper's claim to be "the first attempt to use the raw EEG signals for the purpose of identifying the exact words and generate sentences" (Sec. 1). Evaluation is behind: all 3 earlier decoders on the T12 recordings report word error rate on held-out sentences [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), while the paper gives no such measure, no split and no random-input reference. The language-model conclusion of Sec. 6 rests on results the authors discarded for teacher forcing (Sec. 5); the encoder conclusion rests on BENDR and EEG-Conformer runs whose losses diverged, on recordings where the source decoder reaches 23.8% word error rate [[6]](#ref-6).

## Against the field, component by component

### M06 Processing: raw sentence-level EEG into a Conformer CTC decoder

**Usual approach:** Of 13 earlier scalp-EEG text decoders (Appendix), 6 train CTC from scratch on continuous EEG, all from Krishna and colleagues on EEG recorded during speech or silent reading [[8]](#ref-8); all 5 ZuCo studies among them use a pretrained BART-class decoder, after Wang and Ji [[9]](#ref-9). The paper joins the CTC line, without a language model (Secs. 4.3-4.4).

**State of the art:** On ZuCo, the [later] SemKey (2026) is the decoder whose content recall drops from 2.71% on EEG to 0.04% on noise (sentence-disjoint, free-running); its 8.98 BLEU-1 trails the 11.90 of template-producing baselines [[10]](#ref-10).

Raw sentence-level EEG was not new. DeWave decoded raw ZuCo waves without eye-tracking markers at 20.5 BLEU-1, with Wave2Vec (18.15) and BENDR (18.48) baselines [[5]](#ref-5), encoder routes tried here too (Secs. 4.4-4.5); EEG2Text also uses "the sentence-level EEG signals as input" with masked pre-training [[11]](#ref-11). These values are teacher-forced (DeWave Table 1 caption), but the encoders do train. Here the Data2Vec and Wav2Vec2 runs ended with a negative CTC loss, which by the authors' own account means log-softmax outputs above zero (Sec. 5): a fault in the loss computation, not "the encoder failing to learn accurate representations". Standard (Appendix), and not shown working.

### M12 Evaluation: measures, splits and references

**Usual approach:** All 3 earlier T12 decoders report word error rate on held-out sentences: 23.8% online, 125,000-word vocabulary [[6]](#ref-6); 8.9% on the competition holdout [[2]](#ref-2); 26.3% end-to-end [[7]](#ref-7).

**State of the art:** 5.01% word error rate on the Brain-to-Text '24 holdout, mean of 10 seeds (2026) [[4]](#ref-4).

Table 2 gives no split, test size or repeated runs. What undoes the conclusion that "the current encoder architecture lacks the sophistication necessary" (Sec. 6) is a baseline weaker than its own source: on the same T12 recordings the source decoder reaches 9.1% and 23.8% word error rate (quoted in Sec. 4.1.2) [[6]](#ref-6); the paper's CTC decoder scores 0.07 BLEU (Table 2). On ZuCo, pretrained BART and T5 reach 14.2 to 15.5 BLEU-1 from random input through their language-model priors [[12]](#ref-12), a floor a character CTC decoder without a language model does not share: the paper needed its own random-input run. Behind against all 3 earlier T12 decoders (Appendix); best comparable work: Benster and colleagues.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading (ZuCo); attempted speech (T12) | Reading or attempted speech | – | standard |
| M02 Training-only supervision | Stimulus sentence text | Stimulus text labels | – | standard |
| M03 Training and adaptation | wav2vec 2.0, data2vec; BENDR, EEG-Conformer | Self-supervised encoder (raw ZuCo: 2 of 2) | – | standard |
| M04 Use-time action | Silent reading; attempted speech | Reading or attempted speech | – | standard |
| M05 Sensors | ZuCo scalp EEG; T12 intracortical arrays | Research EEG; intracortical arrays | – | standard |
| M06 Processing and decoding | Raw sentence EEG, Conformer + CTC | CTC from scratch (6 of 13); BART class on ZuCo (5 of 5) | SemKey, 2.71% vs 0.04% content recall EEG vs noise, sentence-disjoint ZuCo, 2026 [[10]](#ref-10) | standard |
| M07 Lexicon and LM | LLM swap after BART; no LM with CTC | Pretrained LM decoder or n-gram LM | – | not reported |
| M08 Output | 26 letters or phonemes | Characters or phonemes | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed or cued sentences | Stimulus text | – | standard |
| M12 Evaluation | BLEU/ROUGE, order unstated; no split, no WER | WER on held-out sentences (3 of 3) | LightBeam, 5.01% WER, B2T '24 T12 holdout, 2026 [[4]](#ref-4) | behind |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- The Abstract's Librispeech word error rates and its call for "an increase in microelectrodes and refinement of language models" are findings of wav2vec 2.0 and of Willett and colleagues (Secs. 2, 4.1.2) [[6]](#ref-6), not of this paper.
- Sec. 4.1.2 calls the T12 data "a single participant reading natural text"; the participant attempted to speak cued sentences [[6]](#ref-6).
- Table 2 lists Data2Vec and Wav2Vec2 values although Sec. 5 says no results could be generated for them; Fig. 1 captions an "enhancement" from discarded LLM runs.
- The finding that "a mere modification of the language models (LLMs) incorporated into the EEG-to-text pipeline does not substantially improve transcription accuracy" (Sec. 6) rests on results the authors discarded because "teacher forcing impacted our pipeline, invalidating our results" (Sec. 5).
- The authors concede the encoders "were inadequate for successful brain-to-text decoding" (Sec. 5).

## What the field needs next

- M06: reproduce the published T12 baseline with the same CTC code before changing encoders.
- M12: report word and character error rates on the T12 holdout and on a sentence-disjoint ZuCo split, with random-input controls [[12]](#ref-12) and repeated runs.

## Questions for the authors

- Which BLEU order and ROUGE variant does Table 2 use, on what scale and how many test sentences? How can BLEU be 0.13 while ROUGE is 0.0 on the same outputs?
- How were ZuCo and T12 split? Do the Data2Vec and Wav2Vec2 rows come from the runs with negative CTC loss, and what does the asterisk on one value mean?

## Appendix: literature search

Window (by month): prior = first public before 2024-07; [concurrent] 2024-07 to 2025-07 (target first public 2025-01-10, arXiv v1; v2 of 2025-02-02 changes only the related-work section); [later] after 2025-07.

**M06 / pretrained-language-model-brain-text-decoder.** Inclusion rule: scalp-EEG decoders (including combined M/EEG) whose output is multi-word text, from reading, listening, speaking, imagining or typing, first public before 2024-07, labelled by input representation and decoder class; isolated-unit classifiers, selection spellers, acoustic output, MEG-only, intracranial and fMRI decoders, reviews and datasets excluded. Candidates: the 107 collection records whose title or component text names EEG with a text-decoding term (open vocabulary, EEG-to-text, brain-to-text, sentence decoding, text generation, BLEU, ROUGE, BART, T5, GPT-2, LLaMA, language model, CTC, continuous speech recognition, ZuCo), records with no year included, each given an include or exclude decision, plus DeWave from arXiv; versions merged by real title. Prior population: 13 unique studies. The shared topic table has 7345 unique studies slot-filled and 688 unique studies by keyword match; this review uses the 13-study population. Decoder class (screen per study): CTC from scratch 6 of 13 (all Krishna and colleagues); pretrained BART-class decoder 5 of 13 (all 5 ZuCo studies in the searched collection); attention encoder-decoder from scratch 2 of 13. Input: continuous or sentence-level EEG without word segmentation 10 of 13; raw sentence-level ZuCo EEG with a self-supervised pre-trained encoder 2 of 13 (DeWave, EEG2Text). Read at the deciding passage: DeWave [[5]](#ref-5), EEG2Text [[11]](#ref-11), Krishna et al. [[8]](#ref-8); state of the art: SemKey [[10]](#ref-10). Known-item recall of this run: 1 of 1 EEG text decoder in the target's reference list (Wang and Ji) found by the collection search (1.0); the shared table's stored value, 0.89, refers to its own earlier population. Same group: one earlier EEG-to-text paper by the target's group (LOD 2024) falls in the [concurrent] window and is not counted as prior.

**M12 / brain-text-generation-test-controls.** Inclusion rule: (a) the 13 prior EEG text decoders above, labelled by input control (shuffled or random input); (b) text decoders on the T12 intracortical attempted-speech recordings first public before 2024-07, labelled by whether they report word error rate on held-out sentences. The shared topic table has 6960 unique studies slot-filled and 688 unique studies by keyword match. T12 prior: 3 unique studies (Willett et al. 2023, Benster et al. 2024, Feng et al. 2024), 3 of 3 report word error rate on held-out sentences, tier confirmed at the deciding passage of each; [concurrent]: DCoND (2024-11) and the Brain-to-Text '24 report [[3]](#ref-3); excluded: Plug-and-Play Stability (handwriting decoder, another participant). EEG input control: 2 of 13 (Yin et al., shuffled input; Jo et al., random input), 11 none. Behind rule: 3 earlier decoders on the same recordings meet the condition and all 3 were read; the best comparable work is Benster et al. State of the art: LightBeam [[4]](#ref-4). Known-item recall: the stored value 0.89 refers to the shared table's earlier population.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lamprou, Z., Moshfeghi, Y. “On Creating A Brain-To-Text Decoder.” *arXiv preprint*, 2025. arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). Target. v1 2025-01-10; v2 2025-02-02 adds related work only. [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
2. <a id="ref-2"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; LISA, 8.9% WER on the T12 competition holdout. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
3. <a id="ref-3"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). Concurrent; top T12 benchmark entry 5.77% WER. [concurrent] [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
4. <a id="ref-4"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *Interspeech*, 2026, 861-865. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). Later; 5.01% WER on the B2T '24 holdout, mean of 10 seeds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md)
5. <a id="ref-5"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; raw ZuCo waves to text, with Wave2Vec and BENDR baselines; teacher-forced evaluation.
6. <a id="ref-6"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior; source of the T12 recordings; 23.8% online WER, 125,000-word vocabulary. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
7. <a id="ref-7"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). Prior; end-to-end LLM decoder on T12 data, 26.3% WER. [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
8. <a id="ref-8"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2002.03851](https://doi.org/10.48550/arXiv.2002.03851). arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). Prior; CTC from continuous EEG features to text. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
9. <a id="ref-9"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; pretrained BART decoder on ZuCo word-level features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
10. <a id="ref-10"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; ZuCo without teacher forcing, sentence-disjoint split, noise-input test. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/escaping-the-bleu-trap-a-signal-grounded-framework-with-decoupled-semantic-guidance-for-eeg-to-text-decoding) [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
11. <a id="ref-11"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824-1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior; sentence-level raw EEG with masked pre-training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
12. <a id="ref-12"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; arXiv v1 2024-05 "Are EEG-to-Text Models Working?"; random-input controls on ZuCo without teacher forcing. [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)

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
