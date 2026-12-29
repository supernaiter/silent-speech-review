# A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS

Alex Steiner. PsyArXiv preprint, 2025. [doi:10.31234/osf.io/g34v7_v1](https://doi.org/10.31234/osf.io/g34v7_v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Chisco: sentence read, then imagined | Cued imagined speech |  | ● Standard (Existing public dataset; no new recording.) |
| M02 Teacher signal | Sentence text | Labels or text |  | ● Standard (No auxiliary training target.) |
| M03 Train / calibrate | LoRA tuning, causal-LM loss plus diversity term | Supervised training |  | ● Standard (Whether participants were pooled is not stated.) |
| M04 Use-time act | Imagined sentences, offline | Cued imagined speech, offline |  | ● Standard (Segment onset relative to the reading phase not given.) |
| M05 Sensing | 48 of 125 channels ranked by BLEU-1 | Full montage or data-driven subset |  | ● Standard (Overlap of the ranking data with the test set not stated; no full-montage result.) |
| M06 Decoding | Lobe encoders, prefix into Qwen2.5-1.5B | One encoder; LM decoder for reading EEG |  | ● Standard (Region encoders existed for covert-speech EEG (2025) and reading EEG (2024); no ablation of the grouping or the regulariser.) |
| M07 Runtime aids | Language model decoder, beam search | None |  | ● Standard (The language model prior is not separated from the EEG contribution.) |
| M08 Output | Generated Chinese sentences | Class labels | 56 of 60 | ● Standard (Free-text generation from imagined speech existed for fMRI and fNIRS; unseen-sentence decoding not shown.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Displayed sentence | Cue as ground truth |  | ● Standard (In the Chisco descriptor every participant imagines the same 6,681 sentences.) |
| M12 Evaluation | BLEU-1, ROUGE-L, three seeds; no split | Held-out sentences, input control |  | ✕ Not reported (Split, tokenization and control scores missing; intervals exclude their means.) |
| M13 Hardware & limits | Offline gel cap | Laboratory EEG |  | ✕ Not reported (No latency, hardware or patient data for the real-time and ALS claims.) |

</details>

## Verdict

At first public (November 2025) the paper's BLEU-1 of 0.512 on Chisco imagined-speech EEG [[1]](#ref-1) had no comparable earlier result, and it has none today (Appendix): the one other Chisco BLEU-1, 0.0947 from a [concurrent] study [[2]](#ref-2), counts characters on sentences held out within each subject, while the paper states neither its BLEU unit nor its split <!--calc-->. Both changed components are standard: language-model generation from imagined speech existed for fMRI [[3]](#ref-3) and fNIRS [[4]](#ref-4), and per-region EEG encoders for covert speech [[5]](#ref-5) and reading [[6]](#ref-6). The claim of the first open-vocabulary inner-speech EEG-to-text system is not shown: no split is stated, and in the Chisco descriptor every participant imagines the same 6,681 sentences [[7]](#ref-7), so a split pooled over participants that is not sentence-disjoint tests sentences seen in training. The controls invoked against the noise critique of [[8]](#ref-8) carry no numbers, and neither 95% interval in Table V contains its mean.

## Against the field, component by component

### M08 Output: sentences generated from imagined-speech EEG

**Usual approach:** 56 of 60 earlier scalp-EEG decoders of recorded imagined or covert speech output class labels; 3 synthesize audio and 1 outputs sentence text from 30 sentences repeated in training [[9]](#ref-9) (Appendix). The paper generates sentences with an EEG-conditioned language model.

**State of the art:** No matched result exists (Appendix). On Chisco, a [concurrent] study (2026) reports character BLEU-1 0.0947 against 0.0453 for a sequence-decoding baseline, with sentences held out within each subject [[2]](#ref-2).

None of the 60 earlier EEG decoders generated free text (Appendix), but Tang et al. had decoded imagined stories from fMRI [[3]](#ref-3), and MindSpeech (fNIRS) prompt-tuned Llama2 on brain input to continue sentences from their opening words more than a year earlier [[4]](#ref-4) <!--calc-->. [Concurrent] EEG studies generate Spanish imagined sentences [[10]](#ref-10) and speech for unseen sentences [[11]](#ref-11). The Abstract's open-vocabulary priority holds only for EEG (Appendix); the §III claim of the first sequence framework for non-invasive imagined speech does not hold even for EEG [[9]](#ref-9). Verdict: standard.

### M06 Decoder: region encoders and a prefix-tuned language model

**Usual approach:** Reading-EEG text decoders feed EEG into a pretrained language model; EEG2TEXT, which the paper cites, splits channels into ten groups "under the guidance of functional brain regions" with one encoder each [[6]](#ref-6). The paper uses four lobes, an anti-collapse regulariser and prefix tokens for Qwen2.5-1.5B with LoRA (Table IV).

**State of the art:** No study compares region-partitioned with whole-montage encoders on Chisco (Appendix); FAST (2025, its §IV-A) gave each functional area its own encoder for covert-speech EEG [[5]](#ref-5).

Its charge that earlier partitions are not "functionally meaningful" (§IV-A) contradicts its own source. Table III drops within-region attention (−0.114 BLEU-1) and cross-regional attention (−0.058), but no row removes the grouping, the regulariser the Abstract credits, or the EEG. Verdict: standard.

### M12 Evaluation: split and input controls

**Usual approach:** Open-vocabulary brain-to-text claims rest on held-out sentences and an input control: cross-subject splits were shown to leak test sentences into training [[12]](#ref-12), many EEG-to-text models score as well on noise [[8]](#ref-8), and the [concurrent] Chisco study runs random and text-prior baselines (Table 8) [[2]](#ref-2). The paper reports neither.

**State of the art:** In MindSpeech (2024), given the opening words as text, permuted brain input kept 0.224 of participant 1's 0.265 BLEU-1 (participants 2 and 3: 0.253 of 0.308, 0.189 of 0.191) [[4]](#ref-4).

This undoes both headline claims. Open vocabulary: a per-subject split of Chisco would hold sentences out, a pooled one would not, and the paper does not say which, although it credits its regularisation with "generalization across subjects" (§II-C). Superiority: the Table II baselines, labelled "illustrative", are English ZuCo reading results (best 0.452), and the authors themselves call BLEU "very tokenization-sensitive on Chinese" (§III) without stating their unit. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Chisco: sentence read, then imagined | Cued imagined speech | – | standard |
| M02 Training-only supervision | Sentence text | Labels or text | – | standard |
| M03 Training and adaptation | LoRA tuning, causal-LM loss plus diversity term | Supervised training | – | standard |
| M04 Use-time action | Imagined sentences, offline | Cued imagined speech, offline | – | standard |
| M05 Sensors | 48 of 125 channels ranked by BLEU-1 | Full montage or data-driven subset | – | standard |
| M06 Processing and decoding | Lobe encoders, prefix into Qwen2.5-1.5B | One encoder; LM decoder for reading EEG | – | standard |
| M07 Lexicon and LM | Language model decoder, beam search | None | – | standard |
| M08 Output | Generated Chinese sentences | Class labels (56) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentence | Cue as ground truth | – | standard |
| M12 Evaluation | BLEU-1, ROUGE-L, three seeds; no split | Held-out sentences, input control | – | not reported |
| M13 Device and cost | Offline gel cap | Laboratory EEG | – | not reported |

## Where the claims outrun the evidence

- **Controls.** Phase-scrambled input, random prefixes and teacher forcing are said to lower scores (§IV-B), with no numbers; the t-tests use a "Transformer" with no scores. The intervals [0.482, 0.510] and [0.354, 0.380] exclude 0.512 and 0.396 (Table V); a t-interval over three seeds gives 0.482 to 0.542 for BLEU-1, matching only the lower bound <!--calc-->.
- **What is decoded.** Each Chisco trial shows the sentence for 5,000 ms before 3,300 ms of imagery [[7]](#ref-7); the two-second segments "around" the imagery (§II-B) have no stated onset.
- **Data.** §I describes "a 48-channel dry electrode headset"; Chisco is a gel cap with 125 EEG channels [[7]](#ref-7).
- **Channels.** The 48 electrodes are "optimized" (Abstract) and "arbitrarily chosen" (Table I), ranked on a random 30% of the data not stated to exclude the test set (§II-B).

## What the field needs next

- **M12:** sentence- and participant-disjoint Chisco tests with language-model-only, shuffled-EEG and noise rows.
- **M08:** character-level BLEU with a stated tokenizer and an unseen-sentence test like that of [[11]](#ref-11), beside the [concurrent] 0.0947 [[2]](#ref-2).
- **M06:** lobes against random channel groups, and the regulariser removed.

## Questions for the authors

- How were trials split, were participants pooled, and does any test sentence occur in training?
- What are the control scores and the BLEU tokenization?
- How were the Table V intervals computed?

## Appendix: literature search

- **M08 imagined-speech-eeg-generated-text-output.** Inclusion rule: scalp-EEG decoders of recorded imagined, inner, covert or silent speech (any output; EEG alone or fused with EMG or fMRI), merged by title into studies; reviews, data descriptors without a decoder, neural analyses without a decoder, speaker identification, intracranial recordings and simulations on synthetic EEG excluded; design compared: use-time output (class labels from a closed set, audio, sentence text from a closed sentence set, or free text generated by a language model); a sentence decoder tested only on sentences repeated in training counts as closed-set. Window: prior before 2025-05-11, [concurrent] to 2026-05-11; year-only 2025 records dated from their journals (one prior, three [concurrent], one unresolved). Counts: slot-filled 7,345 unique studies; keyword matches in study summaries 179 unique studies; 325 records (324 from the topic table plus one target-cited study without source text), 195 included, merging into 110 studies: 60 prior, 26 [concurrent], 5 [later], 18 dated without a month (none can be prior except one 2025 record), and the target. Design labels per prior study (confirmed tier): class labels 56 of 60; audio 3; closed-set sentence text 1 ([[9]](#ref-9), read); free text generated by a language model 0. Target reference list: one cited EEG covert-speech classifier (2017) not in the collection, counted with class labels; one cited Korean four-word study matches no publication and is excluded. Outside the population, read: [[3]](#ref-3) (fMRI), [[4]](#ref-4) (fNIRS), [[7]](#ref-7) (data descriptor baseline). Read for the state of the art: [[2]](#ref-2). Known-item recall: 1.0 (3 of 3).
- **M06 eeg-imagined-speech-region-partitioned-experts.** Inclusion rule: same population; design compared: channels partitioned by region with one encoder per region before fusion, against one encoder over all channels. Counts: slot-filled 7,345 unique studies; keyword matches 179 unique studies; 59 prior studies in the collection, of which 58 have no region-partition keyword in the main text (keyword matches in the main text, reference lists removed) and 1 has region-partitioned encoders ([[5]](#ref-5), read at the architecture passage). Outside the population: [[6]](#ref-6) (read, same design for reading EEG). Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Steiner, A. “A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS.” *PsyArXiv preprint*, 2025. doi:[10.31234/osf.io/g34v7_v1](https://doi.org/10.31234/osf.io/g34v7_v1). Target. Version 1 posted 2025-11-11; version 2 (2026-01-02, doi 10.31234/osf.io/g34v7_v2) changes typesetting only. [wiki: doi-10.31234-osf.io-g34v7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31234-osf.io-g34v7/article.md) [wiki: doi-10.31234-osf.io-g34v7_v2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31234-osf.io-g34v7_v2/article.md) [wiki: osf-g34v7-istals](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/osf-g34v7-istals/article.md)
2. <a id="ref-2"></a>Li, J., Chen, J., Shen, F., Yang, J., Li, J., Yuan, Z., et al. “Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2601.20447](https://doi.org/10.48550/arXiv.2601.20447). arXiv:[2601.20447](https://arxiv.org/abs/2601.20447). Concurrent; sentence metrics on Chisco. [concurrent] [wiki: arxiv-2601.20447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20447/article.md)
3. <a id="ref-3"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; fMRI, includes imagined stories. Preprint bioRxiv doi:10.1101/2022.09.29.509744. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
4. <a id="ref-4"></a>Zhang, S., Alam, E., Baber, J., Bianco, F., Turner, E., Chamanzar, M., et al. “MindSpeech: Continuous imagined speech decoding using high-density fNIRS and prompt tuning for advanced human-AI interaction.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2408.05362](https://doi.org/10.48550/arXiv.2408.05362). arXiv:[2408.05362](https://arxiv.org/abs/2408.05362). Prior; fNIRS imagined sentences, Llama2 prompt tuning, permutation control. [wiki: arxiv-2408.05362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.05362/article.md)
5. <a id="ref-5"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Prior; region-partitioned encoders for covert-speech EEG; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer) [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
6. <a id="ref-6"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2405.02165](https://doi.org/10.48550/arXiv.2405.02165). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior; region-grouped encoders with a global transformer for reading EEG; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
7. <a id="ref-7"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; the dataset the target uses; its baseline decodes 39 semantic categories. [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md) [wiki: doi-10.1038-s41597-024-04114-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-04114-1/article.md)
8. <a id="ref-8"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; first public as arXiv:2405.06459v1, "Are EEG-to-Text Models Working?"; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluating-eeg-to-text-models-through-noise-based-performance-analysis) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
9. <a id="ref-9"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2002.03851](https://doi.org/10.48550/arXiv.2002.03851). arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). Prior; CTC sentence decoding on 30 repeated sentences. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
10. <a id="ref-10"></a>Rastogi, S., Dadwal, H., Modi, K., Bedi, J., Singh, J. “Towards Sentence Level Imagined Speech Generation from EEG signals.” *Proc. Interspeech 2025*, 2025, 5558-5562. doi:[10.21437/Interspeech.2025-2752](https://doi.org/10.21437/Interspeech.2025-2752). Concurrent; sentence generation from imagined-speech EEG. [concurrent] [wiki: isca-rastogi25-imagsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25-imagsent/article.md) [wiki: isca-rastogi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25_interspeech/article.md)
11. <a id="ref-11"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.27247](https://doi.org/10.48550/arXiv.2510.27247). arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Concurrent; speech synthesis for unseen sentences from EEG, imagined speech among the modes. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
12. <a id="ref-12"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2312.10987](https://doi.org/10.48550/arXiv.2312.10987). arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior; leakage in cross-subject brain-to-text splits. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)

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
- [`components/M06/eeg-imagined-speech-region-partitioned-experts.csv`](../../components/M06/eeg-imagined-speech-region-partitioned-experts.csv): M06 topic "eeg-imagined-speech-region-partitioned-experts", every candidate paper with its decision (7345 slot-filled, 179 pattern match, usual design in 61, 3 read in full)
- [`components/M08/imagined-speech-eeg-generated-text-output.csv`](../../components/M08/imagined-speech-eeg-generated-text-output.csv): M08 topic "imagined-speech-eeg-generated-text-output", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
