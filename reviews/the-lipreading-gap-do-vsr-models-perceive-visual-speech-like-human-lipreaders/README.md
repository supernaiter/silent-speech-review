# The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?

Jain, R., Harte, N. · Interspeech 2026 · 2026 · [doi:10.21437/Interspeech.2026-2498](https://doi.org/10.21437/Interspeech.2026-2498) · [arXiv:2606.07435](https://arxiv.org/abs/2606.07435)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Released checkpoints | Voiced speech corpora |  | – Not applicable (Nothing trained in this study.) |
| M02 Teacher signal | Objectives as released | Text labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Released checkpoints, no adaptation | Supervised or self-supervised training |  | ● Standard (Labeled hours differ, 433 to 3,291.) |
| M04 Use-time act | Muted videos of voiced isolated words | Produced speech |  | ● Standard (Models trained on sentences, tested on single words.) |
| M05 Sensing | Face video, 96 x 96 at 25 fps | Camera |  | ● Standard (Unchanged.) |
| M06 Decoding | Four released checkpoints of three systems | Released decoders |  | ● Standard (Compared as released.) |
| M07 Runtime aids | Not stated per system; phoneme n-gram only as a control | Decoder LM |  | ✕ Not reported (No beam or LM settings; outputs not restricted to one word.) |
| M08 Output | WER, CER, phoneme and viseme scores (22-class map) | Word transcript |  | ● Standard (Viseme scoring of both sides existed [@hilder2009].) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline study.) |
| M11 Eval reference | 2,189 MaFI isolated words, two speakers, MaFI participants' guesses | Corpus test sets |  | ● Standard (Mostly LRS3 training words (Table 5).) |
| M12 Evaluation | Word-level human alignment against a split-half human reference; no intervals | Accuracy on the same items without agreement, 6 of 6 prior | 6 of 6 | ▲ Ahead (No earlier same-item comparison ranks items (Appendix).) |
| M13 Hardware & limits | Offline analysis | Offline study |  | – Not applicable (No device or runtime measures.) |

</details>

## Verdict

The authors' claim to the first quantitative human-machine alignment analysis in VSR (§1) holds against six earlier same-item comparisons (Appendix), so there is no earlier or later number to beat: on 2,189 MaFI words Auto-AVSR-Large has WER 0.65 against 0.83 for humans and a rank agreement with them of 0.37, while two halves of the human panel agree at 0.74 (Table 6) [[1]](#ref-1); the closest earlier test, on 60 words, put a machine below humans on words (3.75% against 18.42%) and above them on visemes [[2]](#ref-2). Only evaluation (M12) changes, and it is ahead by design, though the agreement score itself is borrowed (§6, reference 52 of the paper) and its 0.74 reference is not like-for-like. The causal claim, "VSR systems rely primarily on language cues" (Abstract), is not supported: it rests on a baseline handed the first ground-truth phonemes (§4.1) and on a frequency-against-MaFI contrast (0.35 against 0.22, §4.2) between related predictors [[3]](#ref-3), with no partial correlation or interval. The model-against-human MaFI gap (0.27-0.29 against 0.83-0.88, §6) is inflated, because MaFI and the human scores come from the same guesses [[3]](#ref-3).

## Against the field, component by component

### M12 Evaluation: humans and machines on the same items

**Usual approach:** all six earlier studies that test machines and human lipreaders on the same items compare accuracy without an agreement statistic (Appendix): letters and words [[2]](#ref-2), nonsense consonants [[4]](#ref-4), and sentences [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); the VLRF study plots human and system rates per speaker (Fig. 6) at phoneme rates of 52.20% and 51.25%, the system's computed per frame [[8]](#ref-8). The paper instead correlates human and model accuracy word by word against a split-half human ceiling.

**State of the art:** the paper's own value, 0.37 (2026), is the reference, since no earlier or later study in the Appendix reports item-level agreement; the largest earlier comparison, from 2018, set professional lipreaders at 86.4% or 92.9% WER against 40.9% for the model [[7]](#ref-7). The same group had related MaFI to AVSR errors on 593 LRS2 words [[9]](#ref-9).

An aggregate gap cannot show whether a model fails where people fail; the agreement score can, and all four checkpoints lie between 0.17 and 0.37 (Table 6). Multi-level scoring is older (§1): a machine with no word list scored 80.27% on phonemes and 91.6% on visemes against 31.6% and 35.4% for humans [[2]](#ref-2).

Verdict: ahead by design, for lipreading: none of the six prior same-item comparisons computes item-level agreement (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Released checkpoints | Voiced speech corpora | – | not applicable |
| M02 Training-only supervision | Objectives as released | Text labels | – | standard |
| M03 Training and adaptation | Released checkpoints, no adaptation | Supervised or self-supervised training | – | standard |
| M04 Use-time action | Muted videos of voiced isolated words | Produced speech | – | standard |
| M05 Sensors | Face video, 96 x 96 at 25 fps | Camera | – | standard |
| M06 Processing and decoding | Four released checkpoints of three systems | Released decoders | – | standard |
| M07 Lexicon and LM | Not stated per system; phoneme n-gram only as a control | Decoder LM | – | not reported |
| M08 Output | WER, CER, phoneme and viseme scores (22-class map) | Word transcript | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | 2,189 MaFI isolated words, two speakers, MaFI participants' guesses | Corpus test sets | – | standard |
| M12 Evaluation | Word-level human alignment against a split-half human reference; no intervals | Accuracy on the same items without agreement, 6 of 6 prior (6) | – | ahead |
| M13 Device and cost | Offline analysis | Offline study | – | not applicable |

## Where the claims outrun the evidence

- "About half" of human consistency (§6) is the authors' reading of unlike quantities: HHAS is a Spearman-Brown-corrected correlation between two half-panel means, HAS correlates one binary outcome per word with the full-panel mean, uncorrected (§6). The like-for-like reference is one participant's binary correctness against the rest of the panel.
- The "text-only" baseline receives the first K ground-truth phonemes and picks among LRS3 words with that prefix (§4.1), so its 41% at K=3 against 17% for humans (Table 5) measures how fast English words are identified from three correct phonemes, a condition no figure shows humans reaching (human phoneme score 0.71, Table 3); it says nothing about what VSR models use.
- "MaFI (out-of-domain vocabulary)" (§4.1): the 2-gram, which outputs only LRS3 training words, is right on 94% of MaFI words given all phonemes (Table 5), so at least 94% are in LRS3 training text<!--calc-->; the shift is in speakers, two actresses [[3]](#ref-3).
- Frequency against MaFI (§4.2): mean |ρ| 0.35 against 0.22 is called a 59% relative difference, with no test between dependent correlations, although MaFI is itself predicted by frequency [[3]](#ref-3); the authors concede the magnitudes are moderate (§4.2). §5.3 then explains the viseme gains by this result (cited as §4.1), but word-error correlations say nothing about viseme accuracy, and a machine with no lexicon already outscored humans on visemes [[2]](#ref-2).
- Circularity (§6): the authors raise it and answer that MaFI measures visual properties. But MaFI is the mean phonological distance of the same guesses [[3]](#ref-3) that give the human PS and VS (§3), so ρ 0.83-0.88 largely restates one quantity.
- "VSR models trained on larger datasets show greater divergence" (§7) rests on the clarity-split patterns of Fig. 3 alone: in Table 6 the only pair differing in data alone (1,759 against 3,291 hours, §2.3) has higher HAS with more data (0.30 to 0.37) and equal MaFI correlations.
- The authors note multi-word outputs for single words (VSP-LLM WER 1.98, §3); no system was constrained to one word (M07).

## What the field needs next

- M12: a leave-one-participant-out human baseline for HAS, MaFI correlations on a held-out half of the panel, bootstrap intervals for HAS and the frequency contrast, and partial correlations controlling frequency, word length and vocabulary membership.
- M07: one-word decoding from the MaFI list, with and without the language model.
- M11: item-level agreement on sentence clips read by lipreaders, as in [[7]](#ref-7).

## Questions for the authors

- How many MaFI words are absent from the LRS3 training text, and how do the results change without them?
- Which beam size and language model did each system use?
- Were the human-MaFI correlations computed on the responses that define MaFI?
- What HAS does a single participant reach against the rest of the panel?

## Appendix: literature search

- M12, topic human-lipreader-baseline. Inclusion rule: studies that report machine lipreading and human lipreaders on the same test items with the same measure; listening tests of reconstructed speech, human-only studies, literature human values and audio-visual listening in noise excluded; versions merged. Counts (topic table): slot-filled 6,960 unique studies; pattern match 64 unique studies; 222 candidates decided, 7 included. Usual panel design: hearing-impaired or deaf participants, 40 of 62 (pattern match).
- This review, dated against 2026-06 (prior before 2025-12, [concurrent] 2025-12 to 2026-12): 6 prior same-item comparisons (isca-hilder09_avsp, isca-ma09_avcon, arxiv-1611.01599, arxiv-1611.05358, arxiv-1704.08028, arxiv-1807.05162), 0 [concurrent] besides the four versions of the target, 0 [later]. Design counts among the 6 prior (confirmed): accuracy without an agreement statistic 6 (one plots both sides per speaker); phoneme or viseme rates for both sides 2; isolated or nonsense words 2; item-level human-machine correlation 0; human split-half ceiling 0.
- Works the target cites: Benoit et al. 1996 (reference 19) and Lan et al. 2012 (reference 21) are not in the collection and are excluded from the count; 33 lip-reading or AVSR works in the collection; 3 included (arxiv-1611.05358, arxiv-1704.08028, isca-hilder09_avsp); isca-potamianos01_eurospeech excluded (audio-visual listening in noise); 29 excluded with no human panel on the same items (0 keyword matches each in the main text).
- Keyword matches, main text, whole collection: 267 files mention human, professional or hearing-impaired lipreading; 6 also pair a correlation with humans and a machine: 4 versions of the target and 2 versions of one lipreading study without a machine. Alignment terms (split-half, error consistency, human alignment, Spearman-Brown) with a lipreading term: 15 files, 4 of them versions of the target; of the other 11, one VSR decoder cites error consistency as background and none compares a machine with human lipreaders item by item.
- Known-item recall: 0.8 for the topic table's search (4 of 5 seeds); 3 of 3 for the same-item comparisons the target cites.
- Papers read in full: [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4), [[3]](#ref-3), [[9]](#ref-9); at the matching passage: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jain, R., Harte, N. “The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2498](https://doi.org/10.21437/Interspeech.2026-2498). arXiv:[2606.07435](https://arxiv.org/abs/2606.07435). Target. [wiki: arxiv-2606-07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-07435-lipgap/article.md) [wiki: arxiv-2606.07435](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435/article.md) [wiki: arxiv-2606.07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435-lipgap/article.md) [wiki: isca-jain26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jain26_interspeech/article.md)
2. <a id="ref-2"></a>Hilder, S., Harvey, R., Theobald, B. “Comparison of human and machine-based lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 86-89. <https://www.isca-archive.org/avsp_2009/hilder09_avsp.html> Prior, cited by the target; HMM lipreader and 19 human viewers on the same monosyllabic words at word, phoneme and viseme level (M12). [wiki: isca-hilder09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hilder09_avsp/article.md)
3. <a id="ref-3"></a>Krason, A., Zhang, Y., Man, H., Vigliocco, G. “Mouth and Facial Informativeness Norms for 2276 English Words.” *Behavior Research Methods*, 2024, 56(5), 4786-4801. doi:[10.3758/s13428-023-02216-z](https://doi.org/10.3758/s13428-023-02216-z). Prior, cited by the target; the MaFI norms and videos (M11, M12). [wiki: doi-10.3758-s13428-023-02216-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3758-s13428-023-02216-z/article.md) [wiki: pmc-11289175-maf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-maf/article.md) [wiki: pmc-11289175-mafi-norms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-mafi-norms/article.md) [wiki: pmc-11289175-mouthnorms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-mouthnorms/article.md)
4. <a id="ref-4"></a>Ma, Z., Leijon, A. “Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models.” *Interspeech 2009*, 2009, 812-815. doi:[10.21437/Interspeech.2009-60](https://doi.org/10.21437/Interspeech.2009-60). Prior; visual-only HMMs against 10 listeners on the same VCV consonants (M12). [wiki: isca-ma09_avcon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma09_avcon/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; three hearing-impaired lipreaders against the model on GRID, aggregate WER (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior, cited by the target; a professional lipreader on 200 test videos, aggregate CER, WER and BLEU (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
7. <a id="ref-7"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2019, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; professional lipreaders against the model on the same held-out sentences (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md)
8. <a id="ref-8"></a>Fernandez-Lopez, A., Martinez, O., Sukno, F. M. “Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database.” *12th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2017)*, 2017, 208-215. doi:[10.1109/FG.2017.34](https://doi.org/10.1109/FG.2017.34). arXiv:[1704.08028](https://arxiv.org/abs/1704.08028). Prior, cited by the target; 24 human lipreaders against a visual-only system on the same sentences, word and phoneme rates (M12). [wiki: arxiv-1704.08028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08028/article.md)
9. <a id="ref-9"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423). arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). Prior, same group, cited by the target; MaFI scores against AVSR word errors on LRS2 (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/uncovering-the-visual-contribution-in-audio-visual-speech-recognition) [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)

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
- [`components/M12/human-lipreader-baseline.csv`](../../components/M12/human-lipreader-baseline.csv): M12 topic "human-lipreader-baseline", every candidate paper with its decision (6960 slot-filled, 64 pattern match, usual design in 40, 116 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
