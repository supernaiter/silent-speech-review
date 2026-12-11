# HDND: Hierarchical Dynamic Neural Decoding for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings

Li Y, Chen S, Siok W T, Wang N. arXiv preprint, 2026. [arXiv:2609.24095](https://arxiv.org/abs/2609.24095) · [doi:10.48550/arXiv.2609.24095](https://doi.org/10.48550/arXiv.2609.24095)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening, reading, reading aloud | Listening or reading |  | ● Standard (Public datasets.) |
| M02 Teacher signal | Character n-gram form loss, reading only | Text tokens, 14 of 37 |  | ● Standard (Effect not isolated.) |
| M03 Train / calibrate | Frozen backbone, refit head | Per-dataset models |  | ● Standard (Rare-word weighting.) |
| M04 Use-time act | Perception; one reading-aloud set | Perception |  | ● Standard (Offline.) |
| M05 Sensing | EEG and MEG, seven datasets | EEG or MEG |  | ● Standard (63 to 298 sensors.) |
| M06 Decoding | Pyramid residual on joint decoder | Text generation, 14 of 37 |  | ▲ Ahead (Gain mostly recalibration.) |
| M07 Runtime aids | 250 units, no LM | Closed sets |  | ● Standard (Known word onsets.) |
| M08 Output | Ranked lexical units | Ranked candidates |  | ● Standard (Not free text.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Transcripts, segmentation | Transcripts |  | ● Standard (Onsets given.) |
| M12 Evaluation | Balanced top-10, nine conditions | Accuracy or text-overlap scores |  | ● Standard (No between-model test.) |
| M13 Hardware & limits | Laboratory | Laboratory |  | – Not applicable (Offline study.) |

</details>

## Verdict

On participant-averaged balanced top-10 retrieval among the 250 most frequent words, the paper's 47.19% on Armeni listening MEG [[1]](#ref-1) was a new best when it appeared, 9.12 points above its matched rerun of the strongest earlier pipeline (38.07%; that pipeline's own paper reports up to 37% [[2]](#ref-2)), and it is still the highest balanced value on this protocol; a [concurrent] 48.9% on Armeni is not stated as balanced [[3]](#ref-3). The changed decoder stage is ahead on that matched result, but most of the gain is not from the hierarchy in the title: refitting the frozen output alone gives 2.80 of the 4.09-point mean gain (Table A6)<!--calc-->. The character-form training term is standard: an orthography-only auxiliary target is new for perception decoders (Appendix), but the paper never isolates what it adds. The strongest confound is word timing: a [concurrent] study finds that the same joint backbone scores 17.6% balanced top-1 among 50 words from synthetic signals with no brain data on Armeni, against 16.3% from MEG [[4]](#ref-4), and no control here removes that cue.

## Against the field, component by component

### M06 Decoding: residual refinement of a frozen joint decoder

**Usual approach:** Of 37 earlier decoders of perceived language from scalp EEG or MEG, 14 generate text, 13 classify closed sets, 8 rank candidates by similarity to fixed pretrained embeddings [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7) and 2 decide match or mismatch; none refines a trained neural prediction with features from intermediate encoder depths or several time resolutions (Appendix). The paper adds pooled features from two depths of the frozen backbone [[2]](#ref-2) as a bounded residual (Sec. 3).

**State of the art:** The best balanced value on this protocol is the paper's own 47.19% (2026); an earlier long-context pretraining study (2026) reports at most 26.8% (MEG-XL 25.4%) on Armeni under its own split [[7]](#ref-7).

With shared backbone, partitions, candidates and scoring (Sec. 4.3), HDND leads in all nine conditions, by 0.23 (LPPHK) to 9.12 points (Armeni), about ten times the participant standard error there (Table A1)<!--calc-->. Multi-scale fusion has an EEG speech precedent [[8]](#ref-8); joint modelling of word windows predates the backbone [[9]](#ref-9), where noise inputs later scored like real EEG [[10]](#ref-10). Refitting the frozen output without intermediate features (base-output-only) recovers 6.29 of the 9.12 points on Armeni; the pyramid adds 0.62 to 2.83 points on top of it (Table A6)<!--calc-->. Shuffled features score below base-output-only everywhere (Table A6), so that control overstates the paired-feature gain<!--calc-->.

Verdict: ahead; the matched lead is well beyond participant spread on Armeni, both Schoffelen conditions and ChineseEEG2.0-L, and has the same sign in all nine, though most of it is output recalibration.

### M02 Training targets: character n-gram form loss in reading conditions

**Usual approach:** Of the same 37 earlier decoders, 14 train on text tokens, 13 on class labels, 8 on pretrained representations and 2 on match labels; none adds a written-form target (Appendix). For reading conditions the paper adds a cosine loss toward a fixed projection of character n-grams (Sec. 3.5).

**State of the art:** The best reading result is the paper's 30.19% on Schoffelen reading MEG (2026), against 24.67% for the matched rerun (Table A1).

The closest earlier design, MASD, aligned production MEG (48 Mandarin words read aloud) with subword-enriched fastText word vectors as its main target [[11]](#ref-11); an orthography-only auxiliary target is new among perception decoders (Appendix). Here its "inclusion is determined on validation data" (Sec. 3.5); no with-and-without comparison is given. The mean gain over the rerun is 4.31 points in reading and 3.98 in listening, which never uses the term (Table A1)<!--calc-->. Verdict: standard, as the term's contribution is not shown (Table A6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening, reading, reading aloud | Listening or reading | – | standard |
| M02 Training-only supervision | Character n-gram form loss, reading only | Text tokens, 14 of 37 | 30.19% balanced top-10, Schoffelen reading, 2026 [[1]](#ref-1) | standard |
| M03 Training and adaptation | Frozen backbone, refit head | Per-dataset models | – | standard |
| M04 Use-time action | Perception; one reading-aloud set | Perception | – | standard |
| M05 Sensors | EEG and MEG, seven datasets | EEG or MEG | – | standard |
| M06 Processing and decoding | Pyramid residual on joint decoder | Text generation, 14 of 37 | 47.19% balanced top-10, Armeni, 2026 [[1]](#ref-1) | ahead |
| M07 Lexicon and LM | 250 units, no LM | Closed sets | – | standard |
| M08 Output | Ranked lexical units | Ranked candidates | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Transcripts, segmentation | Transcripts | – | standard |
| M12 Evaluation | Balanced top-10, nine conditions | Accuracy or text-overlap scores | – | standard |
| M13 Device and cost | Laboratory | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- Sec. 6.4 says the results "establish" gains from intermediate evidence, form constraints and calibration; Table A6 supports calibration, intermediate features add 1.29 points on average, and the form term is untested<!--calc-->.
- Sec. 6.2 calls Gwilliams and LPPHK the recalibration regime, yet there base-output-only gains least over the rerun (0.26 and −0.39 points, Table A6)<!--calc-->.
- A [concurrent] rerun of the backbone loss reaches 48.0% top-10 on Armeni, balancing not stated [[3]](#ref-3); the 38.07% rerun (Table A1) may understate the baseline.
- On Armeni the balanced score (47.19%, Table A1) is over twice the pooled word-macro score of the same model (21.40%, Table 2), whose gain is 2.90 points, not 9.12; on Gwilliams the two agree (18.01% and 18.09%). The paper does not explain the gap.
- Windows start at each word onset and last 3 s (Sec. 4.2), and the pyramid keeps "coarse temporal order" (Sec. 3.4), which would let it register when the following words begin<!--calc-->. The authors list known onsets as a deployment limit (Sec. 6.4), not as a confound [[4]](#ref-4).
- The abstract's "eight of nine" does not name the exception: the earlier contrastive decoder leads on Nieuwland reading EEG (21.31% against 20.18%; Fig. 2, Table A1).

## What the field needs next

- M06: rerun backbone and refinement with isolated word windows or a synthetic-signal control [[4]](#ref-4).
- M06 and M03: base-output-only with and without the rare-word weighting of Appendix A.7, over three or more runs.
- M02: each reading condition with and without the form term.

## Questions for the authors

- Was the form term selected in the three reading conditions, and what are their results without it?
- Why is balanced top-10 about twice the pooled word-macro value on Armeni, Broderick and Schoffelen but not on Gwilliams, ChineseEEG2.0 and LPPHK?

## Appendix: literature search

- M06 noninvasive-perceived-word-decoder-architecture. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG during language perception (listening or reading), any decoder type; a study that also decodes imagined or spoken items counts when it decodes a perception condition; production-only tasks, acoustic reconstruction, sub-word units, spellers, reviews and other signals excluded; versions merged. Design question: refinement of a trained neural prediction with intermediate-depth or multi-resolution features. Prior = first public before 2026-03; [concurrent] 2026-03 to 2027-03; [later] after. Topic counts: slot-filled 7,345 unique studies; keyword matches 503 unique studies (691 entries). Every candidate decided: include 37, [concurrent] 98, exclude 545, merged 11, target 2; 42 entries dated only to 2026 were dated from their publisher records (35 from 2026-03 or later, 7 earlier and excluded). Designs among the 37 prior (keyword matches, screened): text generation 14, closed-set classifier 13, retrieval by similarity to fixed pretrained embeddings 8, match or mismatch 2; refinement with intermediate-depth or multi-resolution features 0 (main-text keyword matches for pyramid, multi-scale, multi-resolution, intermediate layer, residual refinement and frozen backbone, each match checked at the passage). Across all signals, 86 entries describe pyramid, multi-scale or intermediate-layer designs; EEG or MEG speech decoders with dynamic multi-scale fusion before 2026-03 include [[8]](#ref-8). Target reference list: Wang et al. 2026, hierarchical decoding of perceived speech (IEEE TNSRE, first online 2026-04, [concurrent]), is [concurrent] and excluded from the count; the typed-sentence decoder it cites is production and excluded. Read at the deciding passage: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4), [[3]](#ref-3); also read: [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[10]](#ref-10). Known-item recall 1.0 (3 of 3 cited perception decoders in the collection).
- M02 noninvasive-perceived-word-training-target. Inclusion rule: the M06 population above. Design question: an auxiliary target for the written form (characters, letters, character n-grams, spelling). Topic counts: slot-filled 31 unique studies; keyword matches 503 unique studies. Targets among the 37 prior: text tokens 14, class labels 13, pretrained representations 8, match labels 2; written-form auxiliary target 0 (main-text keyword matches for character or letter n-grams, character-level or orthographic targets and losses, fastText; fastText matches are semantic-distance measures, not targets). Across EEG, MEG, intracranial, fNIRS and fMRI, 76 entries match these terms; none uses an orthography-only auxiliary target; the closest decoder is [[11]](#ref-11) (production), trained against subword-enriched fastText word vectors as its main target. Read at the deciding passage: [[11]](#ref-11). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, Y., Chen, S., Siok, W. T., Wang, N. “HDND: Hierarchical Dynamic Neural Decoding for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.24095](https://doi.org/10.48550/arXiv.2609.24095). arXiv:[2609.24095](https://arxiv.org/abs/2609.24095). Target. arXiv v1 2026-09-21; v2 2026-09-30. [wiki: arxiv-2609.24095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24095/article.md) [wiki: arxiv-2609.24095-hdnd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24095-hdnd/article.md)
2. <a id="ref-2"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; source of the backbone. arXiv v1 2024-12-11. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
3. <a id="ref-3"></a>Wang, J., Hu, H., Zhang, S. “Margin-Regularized Structured Semantic Alignment for Brain-Language Correspondence.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.16975](https://doi.org/10.48550/arXiv.2608.16975). arXiv:[2608.16975](https://arxiv.org/abs/2608.16975). Concurrent (arXiv v1 2026-08-17). [concurrent] [wiki: arxiv-2608.16975](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.16975/article.md) [wiki: arxiv-2608.16975-mdsiglip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.16975-mdsiglip/article.md)
4. <a id="ref-4"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.40359](https://doi.org/10.48550/arXiv.2609.40359). arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent (arXiv v1 2026-09-30). [concurrent] [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
5. <a id="ref-5"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
6. <a id="ref-6"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 2190-2194. doi:[10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
7. <a id="ref-7"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.02494](https://doi.org/10.48550/arXiv.2602.02494). arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Prior. [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
8. <a id="ref-8"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, G., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM '25)*, 2025. doi:[10.48550/arXiv.2507.07526](https://doi.org/10.48550/arXiv.2507.07526). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). Prior; EEG mel reconstruction, outside the word population. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dmf2mel-a-dynamic-multiscale-fusion-network-for-eeg-driven-mel-spectrogram-reconstruction) [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
9. <a id="ref-9"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
10. <a id="ref-10"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior: first public as arXiv:2405.06459 (2024-05). [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
11. <a id="ref-11"></a>Jia, Z., Wang, H., Shen, Y., Hu, F., An, J., Shu, K., et al. “Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding.” *Journal of Neural Engineering*, 2025, 22(6), 066014. doi:[10.1088/1741-2552/ae1ea2](https://doi.org/10.1088/1741-2552/ae1ea2). arXiv:[2506.12817](https://arxiv.org/abs/2506.12817). Prior (arXiv v1 2025-06-15); MEG while reading words aloud, outside the perception population. [wiki: arxiv-2506.12817](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.12817/article.md) [wiki: doi-10.1088-1741-2552-ae1ea2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae1ea2/article.md)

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


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
