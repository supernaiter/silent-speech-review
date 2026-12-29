# Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG

Shams S, Antonello R, Mischler G, Bickel S, Mehta A, Mesgarani N. Proc. Interspeech 2025, 2025. [doi:10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010) · [arXiv:2506.00381](https://arxiv.org/abs/2506.00381)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening to six conversations, about 30 minutes | Passive listening to narrative or conversational speech |  | ● Standard (Three epilepsy patients.) |
| M02 Teacher signal | One ada-002 sentence embedding per sentence, contrastive plus triplet loss | Training toward tokens, phones, word features or speech latents | 13 of 15 | ● Standard (MapGuide and BP-GPT (2024) trained toward text-derived representations.) |
| M03 Train / calibrate | Adapter trained from scratch; pretrained corrector fine-tuned | Within-subject training |  | ✕ Not reported (Per-subject or pooled training not stated.) |
| M04 Use-time act | Perceived speech | Passive listening |  | ● Standard (Listening only.) |
| M05 Sensing | Stereotactic EEG, 864 responsive electrodes across three patients | Clinical intracranial electrodes |  | ● Standard (Five runs per electrode subset.) |
| M06 Decoding | High-gamma envelope at 100 Hz into an LSTM adapter | High-gamma features |  | ● Standard (Sentence-length segments.) |
| M07 Runtime aids | Vec2Text corrector fine-tuned on brain-derived embeddings, one refinement step | Neural features into a text generator or recognizer | 7 of 15 | ● Standard (BP-GPT (2024) decoded a predicted text representation with a generator trained to invert it.) |
| M08 Output | Free sentence text | Text |  | ● Standard (Open output.) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus transcripts split into sentences | Verbatim transcripts |  | ● Standard (Sentence segments of the conversations.) |
| M12 Evaluation | BERTScore and BLEU; re-run of Tang et al.; random control | Held-out test with a baseline |  | ● Standard (No brain-free or shuffled-input run.) |
| M13 Hardware & limits | Inpatient epilepsy monitoring, offline | Laboratory or clinical recording |  | ● Standard (Clinical implants.) |

</details>

## Verdict

The headline shares no measure with earlier work: on about 30 minutes of listening data from three stereotactic-EEG patients it reaches BERTScore 0.195 against 0.032 for its own re-run of the Tang et al. fMRI decoder on the same recordings (Table 1) [[1]](#ref-1), [[2]](#ref-2), the 2 intracranial decoders among 15 earlier listened-speech text decoders recognize phones only (Appendix), and no later system reports on these recordings; on ZuCo reading EEG, another task, it trails BrainMosaic, BERT-F1 0.4296 against 0.4640 (SR subset) [[3]](#ref-3). The generator (M07), a Vec2Text corrector fine-tuned on brain-derived embeddings, and the training target (M02) are standard: BP-GPT already aligned fMRI of listened stories contrastively to a text representation decoded by a generator trained to invert it [[4]](#ref-4), after MapGuide [[5]](#ref-5); new are only the off-the-shelf embedding and inverter. The strongest confound: the corrector is fine-tuned on earlier sentences of the test conversation, and no shuffled-input or brain-free run is reported.

## Against the field, component by component

### M07 Lexicon and LM: a sentence-embedding inverter fine-tuned on brain embeddings

**Usual approach:** of 15 earlier decoders that generate text from brain recordings during listening, 7 feed neural features into a text generator or recognizer (including two intracranial phone recognizers, one from the senior author [[6]](#ref-6), [[7]](#ref-7)), 3 score language-model candidates [[2]](#ref-2), 3 pass through a speech-model latent, 1 steers a generator toward a regressed text embedding [[5]](#ref-5) and 1 decodes a predicted text representation with a generator trained to invert it [[4]](#ref-4) (Appendix).

**State of the art:** none on these recordings (Appendix); on ZuCo reading EEG BrainMosaic (2026) [[3]](#ref-3) [later] beats a re-run of this decoder on all three subsets (SR: BERT-F1 0.4296 against 0.4640); the Semantic Bottleneck (2026) uses the same embedding space on MEG [[8]](#ref-8) [later].

BP-GPT trains GPT-2 to rebuild sentences from a BERT-derived prompt, aligns fMRI to that prompt with a contrastive loss and leaves fine-tuning GPT-2 as an option (its Sec. 3) [[4]](#ref-4). Mind Captioning optimizes text toward fMRI-decoded features with a frozen masked language model [[9]](#ref-9); Feng and Nie run Vec2Text unchanged on fMRI-decoded ada-002 embeddings [[10]](#ref-10) [concurrent]. On the in-domain folds the full model scores BERTScore 0.195 against 0.056 for the adapter-only row, presumably the pretrained corrector (Table 1); the held-out-story test (Sec. 3.3) has no ablation. Verdict: standard; a component swap within BP-GPT's route.

### M02 Training-only supervision: one pretrained sentence embedding as the target

**Usual approach:** among the 15 earlier listened-speech text decoders, 2 train toward a text-derived representation: MapGuide by regression with a masked-fMRI contrastive term (its Sec. 3) [[5]](#ref-5) and BP-GPT by contrastive alignment [[4]](#ref-4); the rest train toward tokens, phones, word features or speech latents (Appendix). Défossez et al. aligned M/EEG to frozen wav2vec 2.0 latents contrastively, without text output [[11]](#ref-11). The paper adds a triplet margin (Eq. 1).

**State of the art:** the Semantic Bottleneck (2026) keeps the ada-002 target with a SigLIP-style loss [[8]](#ref-8) [later]. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to six conversations, about 30 minutes | Passive listening to narrative or conversational speech | – | standard |
| M02 Training-only supervision | One ada-002 sentence embedding per sentence, contrastive plus triplet loss | Tokens, phones, word features or speech latents, of 15 earlier decoders (13) | – | standard |
| M03 Training and adaptation | Adapter trained from scratch; pretrained corrector fine-tuned | Within-subject training | – | not reported |
| M04 Use-time action | Perceived speech | Passive listening | – | standard |
| M05 Sensors | Stereotactic EEG, 864 responsive electrodes across three patients | Clinical intracranial electrodes | – | standard |
| M06 Processing and decoding | High-gamma envelope at 100 Hz into an LSTM adapter | High-gamma features | – | standard |
| M07 Lexicon and LM | Vec2Text corrector fine-tuned on brain-derived embeddings, one refinement step | Neural features into a text generator, of 15 earlier decoders (7) | – | standard |
| M08 Output | Free sentence text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Stimulus transcripts split into sentences | Verbatim transcripts | – | standard |
| M12 Evaluation | BERTScore and BLEU; re-run of Tang et al.; random control | Held-out test with a baseline | – | standard |
| M13 Device and cost | Inpatient epilepsy monitoring, offline | Laboratory or clinical recording | – | standard |

## Where the claims outrun the evidence

- "Significantly outperforms the baseline, particularly in BERTScore" (Sec. 3.2): no test against the baseline is reported; the Table 1 stars compare each model with random, and Fig. 2A does not name its pairs. The BLEU lead, 0.079 against 0.064, is small beside per-sentence SDs of 0.062 and 0.053.
- "A fraction of the 16+ hours typically needed by existing approaches" (Sec. 4): the baseline was run on the same 30 minutes, far below the 7.5 h at which its source plateaus [[2]](#ref-2). The authors frame it as "low-data settings" (Abstract).
- The authors hold that "the initial alignment phase is crucial for" performance rather than language-model capability (Sec. 4). Alignment adds to the corrector-only row (BERTScore 0.100 to 0.195, Table 1), but training includes "past sentences within the same conversation" (Sec. 3.1), the corrector-only input is not stated, and no shuffled-input run exists, so decoded meaning is not separated from learned conversation topics. The baseline's source scored 200 brain-free null sequences [[2]](#ref-2); that null is dropped here.
- The test unit is described twice: the last trial of each story (Sec. 3.1) and each story as a test set per fold (Sec. 3.2).

## What the field needs next

- M07: brain-free and shuffled-input runs of the fine-tuned corrector on held-out stories.
- M03: per-subject models and a held-out subject; the paper does not say whether the 864 electrodes of three patients feed one model (Sec. 2.2).

## Questions for the authors

- Is one model trained on the 864 electrodes of all three subjects, or one per subject? What are the per-subject results?
- What is the input of the corrector-only model, and does the adapter-only row decode with the pretrained corrector (Table 1)?
- Which BERTScore rescaling gives negative values, and what is the random control?
- Which data selected the epoch and the coordinate-descent hyperparameters (Sec. 3.1)?
- What are the out-of-domain values and tests (Fig. 2B), which are only plotted?

## Appendix: literature search

Window: prior = first public before 2024-11; [concurrent] 2024-11 to 2025-11; [later] after 2025-11 (target arXiv v1, 31 May 2025).

**M07, topic listened-speech-brain-text-generation-route** (also used for M02). Inclusion rule: decoders that generate a word, character or phone sequence (open output, not a choice among fixed sentences or segments) from scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG or intracortical recordings while participants listen to spoken language; reading, typing, attempted, overt and imagined speech, visual or video stimuli, acoustic reconstruction, closed-set sentence or segment identification, encoding-only and mapping studies, datasets without a decoder, reviews and surveys excluded; versions merged. Counts: 232 unique studies by keyword matches (main text; non-invasive brain-to-text keywords, or intracranial recording with perception and language keywords), 119 unique studies slot filled for M07, 38 further records by inversion keywords across the whole collection; 350 candidates screened, every one with a decision (15 include, 3 [concurrent], 13 [later], 6 merged, 1 target, 312 exclude). Non-invasive candidates keep their design labels from the topic table noninvasive-listened-sentence-text-decoding-target, re-windowed; intracranial candidates screened under the same rule. Population: 15 prior studies, all classified; 2 intracranial (phone recognition of heard speech, one co-authored by the target's senior author [[6]](#ref-6), [[7]](#ref-7)). Generation route: neural features into a text generator or recognizer 7 of 15; language-model candidates scored against the recording 3 of 15; speech-model latent then a recognizer 3 of 15; generator steered toward a regressed text embedding 1 of 15 [[5]](#ref-5); predicted text representation decoded by a generator trained to reconstruct text from it 1 of 15 [[4]](#ref-4); off-the-shelf sentence embedding inverted by a pretrained inverter 0 of 15. Training target (M02, same population; contrastive alignment to frozen speech latents without text output is cited outside it [[11]](#ref-11)): text-derived representation 2 of 15 (one regression, one contrastive); tokens, phones, word features or speech latents 13 of 15. Design priors outside the population: Mind Captioning (fMRI, video viewing, bioRxiv 2024-04) [[9]](#ref-9); Feng and Nie (fMRI, image viewing, 2025-03) [[10]](#ref-10) [concurrent]. Same-group earlier work: the 2016 phone recognizer (included) and a 2019 acoustic reconstruction of heard speech (excluded, no text output). Recall sample: 30 inversion-keyword records outside the population (articulatory inversion and imaging studies, one survey listing the [concurrent] Feng and Nie decoder), none with the design. Read: [[4]](#ref-4), [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2); state of the art (other signal and task) [[3]](#ref-3). Known-item recall: 2 of 3 listened-speech decoders cited by the target found by the keyword rule, 0.67; the missed one (speech-segment retrieval) was added and excluded by the rule.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG.” *Proc. Interspeech 2025*, 2025, 2920-2924. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). arXiv:[2506.00381](https://arxiv.org/abs/2506.00381). Target. arXiv v1, 31 May 2025. [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md) [wiki: isca-shams25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25_interspeech/article.md)
2. <a id="ref-2"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; bioRxiv 2022 (doi:10.1101/2022.09.29.509744); the baseline the target re-runs on its recordings. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
3. <a id="ref-3"></a>Li, J., Chen, J., Shen, F., Yang, J., Li, J., Yuan, Z., et al. “Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding.” *arXiv preprint*, 2026. arXiv:[2601.20447](https://arxiv.org/abs/2601.20447). BrainMosaic; re-runs the target decoder on ZuCo reading EEG (Table 3). [later] [wiki: arxiv-2601.20447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20447/article.md)
4. <a id="ref-4"></a>Chen, X., Du, C., Che, L., Wang, Y., He, H. “Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM.” *arXiv preprint*, 2024. arXiv:[2405.07840](https://arxiv.org/abs/2405.07840). Prior; BP-GPT, ACM MM 2024; fMRI prompt aligned contrastively to a text prompt and decoded by GPT-2; not cited by the target. [wiki: arxiv-2405.07840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.07840/article.md)
5. <a id="ref-5"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *Proc. NAACL 2024 (Long Papers)*, 2024, 3822-3832. doi:[10.18653/v1/2024.naacl-long.211](https://doi.org/10.18653/v1/2024.naacl-long.211). arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). Prior; fMRI regressed onto text embeddings that guide a pretrained generator; not cited by the target. [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
6. <a id="ref-6"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Prior; same senior author; phoneme sequences of heard speech from ECoG; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md) [wiki: pmc-5031534-phoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-phoneme/article.md) [wiki: doi-10.1088-1741-2560-13-5-056004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-13-5-056004/article.md)
7. <a id="ref-7"></a>Abdelaziz, A. H., Chang, S., Morgan, N., Edwards, E., Kolossa, D., Ellis, D., et al. “On Neural Phone Recognition of Mixed-Source ECoG Signals.” *arXiv preprint*, 2019. arXiv:[1912.05869](https://arxiv.org/abs/1912.05869). Prior; phone recognition of heard utterances from ECoG; not cited by the target. [wiki: arxiv-1912.05869](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1912.05869/article.md)
8. <a id="ref-8"></a>Landau, G. D., Jayalath, D., Parker Jones, O. “The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding.” *arXiv preprint*, 2026. arXiv:[2609.10296](https://arxiv.org/abs/2609.10296). Frozen ada-002 embedding and corrector on MEG of listened speech. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/the-semantic-bottleneck-leveraging-semantic-representations-for-non-invasive-speech-decoding) [wiki: arxiv-2609.10296](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.10296/article.md)
9. <a id="ref-9"></a>Horikawa, T. “Mind captioning: Evolving descriptive text of mental content from human brain activity.” *Science Advances*, 2025, 11(45). doi:[10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464). Prior; bioRxiv 2024 (doi:10.1101/2024.04.23.590673); text optimized toward fMRI-decoded caption features (video viewing); not cited by the target. [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md) [wiki: doi-10.1126-sciadv.adw1464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adw1464/article.md) [wiki: pmc-12588295-mindcap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588295-mindcap/article.md)
10. <a id="ref-10"></a>Feng, F., Nie, J. “Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing.” *arXiv preprint*, 2025. arXiv:[2503.22697](https://arxiv.org/abs/2503.22697). fMRI (image viewing) to ada-002 embeddings inverted by Vec2Text in its default setting. [concurrent] [wiki: arxiv-2503.22697](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.22697/article.md)
11. <a id="ref-11"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; cited by the target; contrastive alignment to wav2vec 2.0 latents, segment retrieval. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)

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
- [`components/M07/listened-speech-brain-text-generation-route.csv`](../../components/M07/listened-speech-brain-text-generation-route.csv): M07 topic "listened-speech-brain-text-generation-route", every candidate paper with its decision (119 slot-filled, 232 pattern match, usual design in 7, 9 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
