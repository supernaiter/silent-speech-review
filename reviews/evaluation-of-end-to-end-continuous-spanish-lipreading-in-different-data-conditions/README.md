# Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions

David Gimeno-Gómez and Carlos-D. Martínez-Hinarejos. Language Resources and Evaluation 59, 2365-2386 (2025). [DOI](https://doi.org/10.1007/s10579-025-09809-4) · [arXiv:2502.00464](https://arxiv.org/abs/2502.00464)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Spanish: read lab sentences, TV newscasts | Voiced speech |  | ● Standard (As released.) |
| M02 Teacher signal | Character transcripts | Text transcripts |  | ● Standard (No auxiliary audio targets.) |
| M03 Train / calibrate | Ma et al. model fine-tuned per corpus, 5 epochs, batch 1 | Fine-tuned pre-trained visual speech model | 6 of 15 | ● Standard (Authors did the same on LIP-RTVE in 2022-2024.) |
| M04 Use-time act | Voiced speech, video only | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Frontal video, 96x96 mouth crop | Camera, mouth region |  | ● Standard (Unchanged.) |
| M06 Decoding | ResNet-18, Conformer, CTC/Attention | Hybrid CTC/Attention |  | ● Standard (Branch ablation only at fine-tuning.) |
| M07 Runtime aids | Character LM, fine-tuned in-domain | External LM in beam search |  | ● Standard (Effect 1.4 to 4.2 points.) |
| M08 Output | Spanish words via characters | Word sequence |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | – |  | – Not applicable (Offline study.) |
| M10 Correction | None | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | WER, 95% bootstrap intervals | WER on the corpus test split |  | ● Standard (Two benchmark rows copied from Ma et al.) |
| M13 Hardware & limits | Offline, one 8 GB GPU | Offline GPU training and inference |  | ● Standard (Forced batch size 1.) |

</details>

## Verdict

At publication the headline video-only results were numerically behind the best earlier results on the same test sets, both from the same authors: 24.8 ± 3.4% WER on VLRF against 21.8 ± 3.0%, and 59.5 ± 1.2% on the LIP-RTVE speaker-independent partition against 58.4 ± 1.0% [[1]](#ref-1), [[2]](#ref-2), by margins the reported intervals cannot separate<!--calc-->; no later matched result beats those two numbers (Appendix). The changed component, training by fine-tuning the released English-then-Spanish model of Ma et al. on each small corpus [[3]](#ref-3), is standard: it is the joint most common design among 15 earlier Spanish lip-reading systems, and the authors had fine-tuned pre-trained models on LIP-RTVE in four earlier papers (Appendix) [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2). The abstract's "state-of-the-art results that significantly improve the best performance obtained to date for both databases" is measured against hidden-Markov-model baselines (59.7% on VLRF, about 80% and 95% on LIP-RTVE) and an older 72% end-to-end system (Sec. 2 and 6), and omits those end-to-end results, so it overstates the advance. The finding that "CTC stands as one of the fundamental factors of our VSR system" (Sec. 6) holds only for its five-epoch, batch-size-1 fine-tuning regime. Its contribution is an interval-reported effect size for language-model fine-tuning.

## Against the field, component by component

### M03 Training: transfer to small Spanish corpora

**Usual approach:** of 15 earlier continuous Spanish lip-reading systems, 6 fine-tune a supervised pre-trained visual speech model, 6 train on Spanish data only and 3 fine-tune after self-supervised or automatically labelled multilingual pretraining (Appendix).

**State of the art:** the authors' Branchformer system (2024), posted seven months before this paper<!--calc-->, holds 21.8 ± 3.0% on VLRF and 58.4 ± 1.0% on LIP-RTVE speaker-independent [[2]](#ref-2); a later system reports 68% video-only WER on LIP-RTVE (partition unstated, with synthetic training video) [[7]](#ref-7).

The target is 3.0 points (about 14% relative) behind on VLRF and 1.1 points behind on LIP-RTVE speaker-independent; an unpaired comparison of the reported intervals does not separate either gap<!--calc-->. On LIP-RTVE the regime is the one published in 2022, where the same initialisation fine-tuned on the speaker-dependent training set gave 36.4 ± 1.3% averaged over 20 speakers and about 60% speaker-independent [[4]](#ref-4); the target's 34.5% is below that 36.4%, but the 2022 figure averages 20 speakers' test subsets, so the two are not on the same test set. Verdict: standard.

### M07 Language model: in-domain fine-tuning

**Usual approach:** shallow fusion of the released Ma et al. character language model; the authors' 2024 decoder study had already fine-tuned it on the 80k LIP-RTVE newscast phrases [[6]](#ref-6).

**State of the art:** the best Spanish video-only results (2024) fuse the released model with weight 0.4, as here [[2]](#ref-2).

Table 2 gives the effect size: without fine-tuning WER rises by 1.4, 4.2 and 2.4 points (VLRF, LIP-RTVE speaker-dependent, speaker-independent), without any language model by 11.1, 6.9 and 5.3. Verdict: standard; a measurement, not a new design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Spanish: read lab sentences, TV newscasts | Voiced speech | – | standard |
| M02 Training-only supervision | Character transcripts | Text transcripts | – | standard |
| M03 Training and adaptation | Ma et al. model fine-tuned per corpus, 5 epochs, batch 1 | Fine-tuned pre-trained visual speech model (6) | VLRF 21.8%, LIP-RTVE SI 58.4% [[2]](#ref-2) | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech | – | standard |
| M05 Sensors | Frontal video, 96x96 mouth crop | Camera, mouth region | – | standard |
| M06 Processing and decoding | ResNet-18, Conformer, CTC/Attention | Hybrid CTC/Attention | – | standard |
| M07 Lexicon and LM | Character LM, fine-tuned in-domain | External LM in beam search | – | standard |
| M08 Output | Spanish words via characters | Word sequence | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | WER, 95% bootstrap intervals | WER on the corpus test split | – | standard |
| M13 Device and cost | Offline, one 8 GB GPU | Offline GPU training and inference | – | standard |

## Where the claims outrun the evidence

- **The state-of-the-art claim omits the authors' own results.** The paper cites the HMM systems (59.7% VLRF [[8]](#ref-8); about 80% and 95% LIP-RTVE [[9]](#ref-9)) but not the four earlier end-to-end papers on LIP-RTVE or VLRF (Appendix) [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2). The Branchformer paper likewise omits these, listing only the HMM systems and Fernández-López's 72.9% (Table II) [[2]](#ref-2); the two manuscripts were probably prepared in parallel.
- **The benchmark mixes systems.** The CMU-MOSEAS and MuAViC rows of Table 5 are Ma et al.'s numbers, so the table does not show one architecture "adapting to various data conditions" (Sec. 6); the MuAViC figure is 56.6% in Sec. 2 and 56.3 ± 0.3% in Tables 4-5.
- **Zipf coverage as a "most determinant factor"** (Sec. 6) rests on five corpus points from two systems, confounded with training size, speaker dependence and frame rate; the authors concede other factors in the next paragraph.
- **The CTC finding is scoped to one regime.** Removing CTC raises WER to 51.3, 70.1 and 75.4%, removing attention to 41.7, 53.1 and 68.6% (Table 2), but each branch is dropped only while fine-tuning a checkpoint trained with both, for 5 epochs at batch size 1 (Sec. 5.1-5.2); the authors concede larger batches "might have led to a more stable estimation and faster convergence" (Sec. 5.2). The attention-only result on 1 to 9 hours therefore more likely reflects incomplete convergence than the value of CTC.
- **The headline keeps a configuration the authors found worse.** They state augmentation "slightly hinders" learning (Sec. 6), and without it WER is lower on all three tasks (23.9, 32.3, 58.7%; Table 2), yet the headline reports the augmented model.

## What the field needs next

- M03: one fine-tuning recipe compared across the released Spanish model, the Branchformer encoder and a self-supervised multilingual encoder on all Spanish test sets, with repeated runs.
- M06: the CTC ablation repeated with batch sizes and epochs large enough for attention-only decoding to converge.
- M12: a Spanish benchmark that re-runs every system on every corpus and reports VLRF by speaker.

## Questions for the authors

- How were the VLRF learning rate and checkpoint chosen without a validation set?
- Why are the 2022, 2023 and 2024 end-to-end results on LIP-RTVE and VLRF absent from the comparison?
- Which MuAViC value of Ma et al. is correct, 56.6% or 56.3%?

## Appendix: literature search

**M03, topic continuous-spanish-lipreading-training-regime.** Inclusion rule: continuous visual speech recognition systems reporting a video-only word error or word recognition rate on any Spanish corpus (VLRF, LIP-RTVE, AV@CAR, CMU-MOSEAS Spanish, Multilingual TEDx or MuAViC Spanish), any year, each labelled by how its Spanish visual model is trained; audio-only or audio-visual Spanish rows without a video-only row, word-level classification, synthesis, translation, corpora without a decoder, surveys, human lipreading and related-work mentions are excluded; versions count once. Search: 17 unique studies by keyword matches on the study records plus 81 further records by keyword matches in the main text (pattern match); slot-filled training records 1,526 unique studies. 104 candidates (one added because the target cites it), each with an include or exclude decision. Included: 15 prior unique studies (before 2024-08; 14 with records plus Fernandez-Lopez and Sukno 2022, cited by the target), no [concurrent] study, 1 [later] study, and the target. Prior design counts (denominator 15): fine-tuned supervised pre-trained visual speech model 6, Spanish data only 6, self-supervised or automatically labelled multilingual pretraining then fine-tuning 3 (pre-trained then fine-tuned in either form 9). Prior systems tested on VLRF or LIP-RTVE: 9, of which 4 fine-tune a pre-trained model and 7 come from the target's authors. Usual design: fine-tuned supervised pre-trained visual speech model, 6 of 15 (confirmed), tied with Spanish-only training. State of the art: [[2]](#ref-2), VLRF 21.8% and LIP-RTVE speaker-independent 58.4% video-only WER. Papers read at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions.” *Language Resources and Evaluation*, 2025, 59, 2365-2386. doi:[10.1007/s10579-025-09809-4](https://doi.org/10.1007/s10579-025-09809-4). arXiv:[2502.00464](https://arxiv.org/abs/2502.00464). Target. Values from arXiv v2 (17 Feb 2025), the accepted manuscript. [wiki: arxiv-2502.00464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.00464/article.md)
2. <a id="ref-2"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Prior (arXiv v1 9 Jul 2024, same VLRF and LIP-RTVE video-only values as the journal version), same authors, not cited by the target. [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; source of the pre-trained Spanish model and LM used by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
4. <a id="ref-4"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish.” *IberSPEECH 2022*, 2022, 41-45. doi:[10.21437/IberSPEECH.2022-9](https://doi.org/10.21437/IberSPEECH.2022-9). arXiv:[2311.12480](https://arxiv.org/abs/2311.12480). Prior, same authors, not cited by the target; Ma et al. model fine-tuned on LIP-RTVE. [wiki: ib22-vsr-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ib22-vsr-sat/article.md) [wiki: arxiv-2311.12480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12480/article.md)
5. <a id="ref-5"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish.” *Applied Sciences*, 2023, 13(11), 6521. doi:[10.3390/app13116521](https://doi.org/10.3390/app13116521). Prior, same authors, not cited by the target. [wiki: doi-10.3390-app13116521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app13116521/article.md) [wiki: mdpi-app13116521_sa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-app13116521_sa/article.md)
6. <a id="ref-6"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition.” *Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)*, 2024. arXiv:[2402.13004](https://arxiv.org/abs/2402.13004). Prior, same authors, not cited by the target. [wiki: arxiv-2402.13004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.13004/article.md)
7. <a id="ref-7"></a>Buitrago, P., Gálvez, P., Hernando, J. “Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation.” *arXiv preprint*, 2026. arXiv:[2609.31961](https://arxiv.org/abs/2609.31961). Later; video-only LIP-RTVE 68% WER. [later] [wiki: arxiv-2609.31961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31961/article.md)
8. <a id="ref-8"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Continuous lipreading based on acoustic temporal alignments.” *EURASIP Journal on Audio, Speech, and Music Processing*, 2024, 2024, 25. doi:[10.1186/s13636-024-00345-7](https://doi.org/10.1186/s13636-024-00345-7). Prior; VLRF 59.7% WER, cited by the target. [wiki: eurasip-2024-25-vitaal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip-2024-25-vitaal/article.md) [wiki: doi-10.1186-s13636-024-00345-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1186-s13636-024-00345-7/article.md)
9. <a id="ref-9"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild.” *Proceedings of the Thirteenth Language Resources and Evaluation Conference (LREC 2022)*, 2022. arXiv:[2311.12457](https://arxiv.org/abs/2311.12457). Prior; corpus and GMM-HMM baselines, cited by the target. [wiki: lrec22-liprtve](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-liprtve/article.md) [wiki: arxiv-2311.12457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12457/article.md)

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
- [`components/M03/continuous-spanish-lipreading-training-regime.csv`](../../components/M03/continuous-spanish-lipreading-training-regime.csv): M03 topic "continuous-spanish-lipreading-training-regime", every candidate paper with its decision (1526 slot-filled, 17 pattern match, usual design in 6, 6 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
