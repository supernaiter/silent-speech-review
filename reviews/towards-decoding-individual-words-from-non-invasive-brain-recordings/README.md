# Towards decoding individual words from non-invasive brain recordings

d'Ascoli S, Bel C, Rapin J, Banville H, Benchetrit Y, Pallier C, King J-R. Nature Communications, 2025 (arXiv preprint 2024). [doi:10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0) · [arXiv:2412.17829](https://arxiv.org/abs/2412.17829)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Reading or listening | Same |  | ● Standard (Task design.) |
| M02 Teacher signal | T5 word embeddings, D-SigLIP | Class labels (of 22) | 11 of 22 | ● Standard (Prior: Wang 2023.) |
| M03 Train / calibrate | Subject layers, per dataset | Same group 2023 |  | ● Standard (No new participants.) |
| M04 Use-time act | Perception only | Perception |  | ● Standard (Conceded.) |
| M05 Sensing | EEG and MEG | EEG or MEG |  | ● Standard (Conceded.) |
| M06 Decoding | CNN plus transformer | Classifier (of 22) | 11 of 22 | ● Standard (Timing shortcut.) |
| M07 Runtime aids | 250 words, no LM | Closed sets |  | ● Standard (Same as prior work.) |
| M08 Output | Ranked 250 words | Class labels (of 22) | 11 of 22 | ● Standard (Priority narrower than stated.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Transcripts, WhisperX | Transcripts |  | ● Standard (Same as prior work.) |
| M12 Evaluation | Nine datasets, top-10 | Class accuracy (of 22) | 11 of 22 | ● Standard (No overlap control.) |
| M13 Hardware & limits | Laboratory | Laboratory |  | – Not applicable (Offline.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06, a sentence transformer over per-word CNN outputs) and the target (M02, T5 word embeddings, deduplicated loss); these, the output (M08) and the evaluation (M12) are standard against 22 earlier perception decoders from scalp EEG or MEG (Appendix). Its contribution is breadth: nine datasets, 723 participants (at most four datasets earlier, Appendix). The transformer gain is not shown to come from the brain: a [later] test reaches 22.0% with a no-brain signal keeping only the 3-s window overlap, against 22.3% on real MEG [[2]](#ref-2). The word-level priority claim holds only for embedding targets: the same group retrieved untrained words from MEG in 2023 with audio candidates [[3]](#ref-3). Scaling rests on separate models per dataset, without new-participant tests, as the authors state.

## Against the field, component by component

### M06 Decoding: transformer over per-word windows

**Usual approach:** Of 22 earlier perception decoders, 11 classify closed classes, 7 generate text and 2 align to a pretrained representation [[3]](#ref-3), [[4]](#ref-4) (Appendix). The paper adds a 16-layer sentence transformer to the same group's BrainModule [[3]](#ref-3).

**State of the art:** Under this paper's protocol (balanced top-10 among the 250 most frequent words, chance 4%, participants seen in training), a [later] 2026 decoder reaches 47.19% on Armeni listening MEG, against 38.07% for the target pipeline as reimplemented [[5]](#ref-5).

Joint word-level modelling has 4 earlier EEG studies [[6]](#ref-6), one showing such decoders score as well on noise [[7]](#ref-7) (Appendix). The 50% gain over BrainModule (Fig. 2B) is confounded: 3-s windows start at each word onset (Methods, Splitting) and the mask covers only padding (code, pl_module.py:100). On LibriBrain MEG (balanced top-1 among 50 words), joint decoding gives 22.3%, independent windows 9.5% and a no-brain signal of the same overlap 22.0% (one participant; replicated on 32 more, Armeni and Le Petit Prince) [[2]](#ref-2). Reimplemented, the pipeline beats BrainModule in 7 of 9 conditions but not on Nieuwland reading EEG (15.31% vs 21.31%) [[5]](#ref-5). Verdict: standard.

### M02 Training target: word embeddings, deduplicated loss

**Usual approach:** Class labels train 11 of 22 earlier decoders, text tokens 7 (Appendix); two use pretrained contrastive targets: wav2vec 2.0 features [[3]](#ref-3) and GPT word embeddings on the same Armeni data [[4]](#ref-4), uncited.

**State of the art:** A [later] 2026 margin term added to the paper's loss raises top-10 among the 250 most frequent words from 48.0% to 48.9% on Armeni MEG; its SchoffelenRead baseline, 8.2% as for CLIP [[8]](#ref-8), is below the 24.67% of a matched reimplementation [[5]](#ref-5).

The deduplicated loss beats CLIP and SigLIP (p < 0.005, Supp. Fig. 4), and none of the 22 earlier studies deduplicates repeated words (Appendix). Verdict: standard; the deduplication gain rests on the authors' test.

### M08 Output: a ranking of frequent words

**Usual approach:** Of 22 earlier studies, 11 output class labels, 8 generated text and 1 ranked candidates; 9 can output untrained words (Appendix), including the same group's MEG decoder: word-level top-10 64.0% for untrained against 70.0% for trained words (Gwilliams), with audio candidates [[3]](#ref-3).

**State of the art:** A [later] 2026 recipe reaches 36.6% word error rate on 100 clinical sentences from one listening-MEG participant, five responses per word and a language-model prior [[2]](#ref-2); this is not comparable with top-k retrieval.

The Discussion states: "To the best of our knowledge, our model is the first to enable open-vocabulary decoding at the individual word level from non-invasive brain recordings" (Discussion; Appendix). It is set apart from the 2023 decoder by semantic targets and an audio-free retrieval set (Discussion). Scoring covers each dataset's 250 most frequent words, and other words "are discarded from the evaluation metrics" (Methods); the retrieval set grows to 1,600 words in Supp. Fig. 5, and zero-shot words stay above chance (Fig. 6A). Verdict: standard.

### M12 Evaluation: nine datasets, one protocol

**Usual approach:** Of 22 earlier studies, 11 score closed-class accuracy and 2 top-k retrieval; 1 uses three or more datasets (four [[3]](#ref-3)), 3 test participants absent from training and 1 runs a noise-input control [[7]](#ref-7) (Appendix).

**State of the art:** A [later] 2026 synthetic-signal control on the target decoder gives 22.0% against 22.3% on real MEG (balanced top-1 among 50 words, one participant) [[2]](#ref-2).

The Discussion sets 20% top-1 among 50 words against 39.5% for an implanted decoder [[9]](#ref-9); that article reports 47.1% at chance 2%, and the 39.5% repeats the same group's 2023 attribution [[3]](#ref-3). Verdict: standard; breadth is unmatched, but no overlap control is run.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Reading or listening | Same | – | standard |
| M02 Training-only supervision | T5 word embeddings, D-SigLIP | Class labels (of 22) (11) | 48.9% top-10, 2026 [[8]](#ref-8) | standard |
| M03 Training and adaptation | Subject layers, per dataset | Same group 2023 | – | standard |
| M04 Use-time action | Perception only | Perception | – | standard |
| M05 Sensors | EEG and MEG | EEG or MEG | – | standard |
| M06 Processing and decoding | CNN plus transformer | Classifier (of 22) (11) | 47.19% top-10, 2026 [[5]](#ref-5) | standard |
| M07 Lexicon and LM | 250 words, no LM | Closed sets | – | standard |
| M08 Output | Ranked 250 words | Class labels (of 22) (11) | 36.6% WER, 2026 [[2]](#ref-2) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Transcripts, WhisperX | Transcripts | – | standard |
| M12 Evaluation | Nine datasets, top-10 | Class accuracy (of 22) (11) | No-brain control, 2026 [[2]](#ref-2) | standard |
| M13 Device and cost | Laboratory | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- Participant count: 773 subjects in Results (Fig. 2C) against 723 in the Abstract and Table 1.
- Scaling: the gain with data is shown within datasets (Fig. 3A); across datasets accuracy "does not consistently vary with the datasets sizes" (Fig. 2F) and joint training gave no gain (Supp. Fig. 1), as the authors report.
- Released code sets one seed and batch size 128 (Supplementary Code 1, defaults.py) against 64 in Methods (Training); the seed count is not given (Fig. 2 legend).

## What the field needs next

- M06: non-overlapping windows and a no-brain control on the seven datasets not yet tested [[2]](#ref-2).
- M12 and M03: tests on new participants against minutes of calibration.
- M08: word error rate with and without a language-model prior.

## Questions for the authors

- Which dataset, averaging and balancing give 20% top-1 among 50 words, and where does 39.5% appear in Moses et al.?
- How many seeds stand behind each dataset?

## Appendix: literature search

- M06 noninvasive-perceived-word-decoder-architecture. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG during language perception (listening or reading); a study that also decodes imagined or spoken items counts when it decodes a perception condition; production-only tasks, reviews, datasets without a decoder, neurophysiology, acoustic reconstruction, sub-word units, spellers and other signals excluded (fMRI lacks the temporal resolution to separate single words in continuous speech; the novelty check in M08 scans all signals); versions merged. Prior = before 2024-06; [concurrent] 2024-06 to 2025-06; [later] after. Ledger: pattern match 503 unique studies (691 folders). Screen of every folder up to 2025-06: include 31, exclude 307, merged 5, target 3, unclassified 0; 22 prior and 9 [concurrent] included, 2 of them added from outside the pattern. Designs among the 22 prior (pattern match, screened): closed-set classifier 11, sequence decoder 7, match/mismatch 2, contrastive alignment to pretrained representations 2; per-word features modelled jointly across the sentence 4. Same-group prior: [[3]](#ref-3). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[5]](#ref-5). Known-item recall 1.0 (8 of 8).
- M02 noninvasive-perceived-word-training-target. Inclusion rule: the M06 population. Ledger: pattern match 503 unique studies. Targets among the 22 prior: class labels 11, text tokens 7, learned match features 2, pretrained representations 2 (both read); deduplication of repeated words 0 (pattern match, all years: the target, 1 [concurrent], 1 [later]). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8). Known-item recall 1.0.
- M08 noninvasive-perceived-word-output. Inclusion rule: the M06 population. Ledger: pattern match 503 unique studies. Outputs among the 22 prior: class labels 11, generated sequences 8, binary match 2, ranked candidates 1; able to output words absent from training 9. Whole-wiki full-text scan for zero-shot or unseen words: 22 folders outside the population; the only earlier non-invasive brain hit is [[3]](#ref-3). Read in full: [[3]](#ref-3), [[6]](#ref-6), [[2]](#ref-2). Known-item recall 1.0.
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the M06 population. Ledger: pattern match 503 unique studies. Among the 22 prior: closed-class accuracy 11, text metrics 7, match accuracy 2, top-k retrieval 2, three or more datasets 1, participant-disjoint test 3, no-brain control 1 (noise inputs, EEG-to-text), overlap control 0. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Target. arXiv v1 2024-12-11 under the title "Decoding individual words from non-invasive brain recordings across 723 participants"; journal version 2025-11-26. [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
2. <a id="ref-2"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Later; synthetic-signal control of the target decoder. [later] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md)
3. <a id="ref-3"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Same-group prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
4. <a id="ref-4"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 2190-2194. doi:[10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior (arXiv 2023-09); not cited by the target. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
5. <a id="ref-5"></a>Li, Y., Chen, S., Siok, W. T., Wang, N. “HDND: Hierarchical Dynamic Neural Decoding for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. arXiv:[2609.24095](https://arxiv.org/abs/2609.24095). Later; matched reimplementation of the target protocol. [later] [wiki: arxiv-2609.24095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24095/article.md) [wiki: arxiv-2609.24095-hdnd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24095-hdnd/article.md)
6. <a id="ref-6"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
7. <a id="ref-7"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior: first public as arXiv:2405.06459 (2024-05-10, "Are EEG-to-Text Models Working?"), cited by the target as ref. 73. [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
8. <a id="ref-8"></a>Wang, J., Hu, H., Zhang, S. “Margin-Regularized Structured Semantic Alignment for Brain-Language Correspondence.” *arXiv preprint*, 2026. arXiv:[2608.16975](https://arxiv.org/abs/2608.16975). Later. [later] [wiki: arxiv-2608.16975-mdsiglip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.16975-mdsiglip/article.md) [wiki: arxiv-2608.16975](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.16975/article.md)
9. <a id="ref-9"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; intracranial comparator cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)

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
- [`components/M02/noninvasive-perceived-word-training-target.csv`](../../components/M02/noninvasive-perceived-word-training-target.csv): M02 topic "noninvasive-perceived-word-training-target", every candidate paper with its decision (31 slot-filled, 503 pattern match, usual design in 11, 4 read in full)
- [`components/M06/noninvasive-perceived-word-decoder-architecture.csv`](../../components/M06/noninvasive-perceived-word-decoder-architecture.csv): M06 topic "noninvasive-perceived-word-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 503 pattern match, usual design in 11, 7 read in full)
- [`components/M08/noninvasive-perceived-word-output.csv`](../../components/M08/noninvasive-perceived-word-output.csv): M08 topic "noninvasive-perceived-word-output", every candidate paper with its decision (3268 slot-filled, 503 pattern match, usual design in 11, 4 read in full)
- [`components/M12/noninvasive-perceived-word-evaluation.csv`](../../components/M12/noninvasive-perceived-word-evaluation.csv): M12 topic "noninvasive-perceived-word-evaluation", every candidate paper with its decision (6960 slot-filled, 503 pattern match, usual design in 11, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
