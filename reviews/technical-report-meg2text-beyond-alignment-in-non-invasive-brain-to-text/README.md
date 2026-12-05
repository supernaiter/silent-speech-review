# Technical Report on RUNE: Beyond Alignment in MEG-to-Text Decoding

Yang Y, Duan Y. arXiv preprint, 2026. [arXiv:2611.34686](https://arxiv.org/abs/2611.34686)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | L i s t e n i n g   t o   a u d i o b o o k s   a n d   s p e e c h   c o r p o r a | Listening or reading |  | ● Standard (Perception task, as in the benchmark.) |
| M02 Teacher signal | S i g L I P   a l i g n m e n t   t o   T 5 - l a r g e   w o r d   v e c t o r s | MEG-XL lineage |  | ● Standard (Unchanged from the baseline lineage.) |
| M03 Train / calibrate | M E G - X L   f i n e - t u n i n g ,   t w o   c o d e   r e p a i r s ,   o n e   s e e d | MEG-XL lineage |  | ● Standard (Repairs add 7.17 points under the authors configuration.) |
| M04 Use-time act | P e r c e p t i o n   o n l y | Perception |  | ● Standard (No production condition.) |
| M05 Sensing | 3 0 6 - c h a n n e l   M E G ,   5 0   H z | MEG or EEG |  | ● Standard (Unchanged.) |
| M06 Decoding | C l a s s - w e i g h t e d   l i n e a r   r e a d o u t   p l u s   T 5   b r a n c h | Fitted classifier (of 39) | 13 of 39 | ● Standard (Common design in the broad setting; new within its listening-MEG retrieval line; one seed, one subject.) |
| M07 Runtime aids | F i x e d   5 0   c a n d i d a t e s ,   n o   c o n t e x t   m o d e l | Closed candidate set |  | ● Standard (Benchmark candidate list.) |
| M08 Output | R a n k e d   5 0   w o r d s | Class label or ranking |  | ● Standard (No text is produced.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline study.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | B e n c h m a r k   w o r d   l a b e l s   a n d   o n s e t s | Transcripts |  | ● Standard (Known word onsets.) |
| M12 Evaluation | F o u r   c o r p o r a ,   o n e   s u b j e c t ,   n o   n o - b r a i n   c o n t r o l | Closed-set accuracy (of 39); no-brain control in 7 | 22 of 39 | ▼ Behind (7 of 39 earlier decoders ran a no-brain control, which this paper lacks.) |
| M13 Hardware & limits | L a b o r a t o r y   M E G | Laboratory |  | – Not applicable (Offline laboratory study.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, the word-scoring rule (M06): a class-weighted linear readout and a brain-conditioned T5 branch replace cosine similarity on frozen MEG-XL features. A fitted classifier is common among 39 earlier EEG/MEG perception decoders (13 of 22 scoring candidates, Appendix), though the four listening-MEG retrieval decoders of its line all use similarity; the readout is standard, with a clean identical-feature test (60.21% to 63.98%, Table 2). Of the 16.92-point headline gain, 3.91 points come from the decoding rule, 7.17 from two code repairs and 5.84 are unattributed (Sec. 5.1). The evaluation (M12) is behind: 7 of 39 earlier decoders ran a no-brain or noise-input control, three co-authored by both target authors [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), while this paper keeps overlapping windows that it concedes expose timing cues (Sec. 7) and that gave 22.0% top-1 with no brain signal in a [concurrent] test [[5]](#ref-5). The "language-model fusion" (Abstract) adds 0.14 points (Sec. 5.1).

## Against the field, component by component

### M06 Decoding: fitted readout on frozen aligned features

**Usual approach:** Of 39 earlier perception decoders, 15 generate text, 13 fit a classifier over closed classes, 9 rank candidates by similarity to fixed pretrained embeddings and 2 decide match/mismatch (pattern match, unique studies, Appendix). Most of the 13 classify small sets; the four retrieving words or segments from listening MEG use similarity, MEG-XL "by nearest-neighbor retrieval, maximising cosine similarity" [[6]](#ref-6). The paper fits a class-weighted multinomial logistic regression on the same features (Sec. 3).

**State of the art:** On LibriBrain100 Subject 0, the [concurrent] 2026 PNPL competition reports 73.23% balanced top-10 (25.60% top-1, chance 20%) for the supervised d'Ascoli decoder on its own 50-word test split [[7]](#ref-7), and LibriBrain100 gives 0.739 for that decoder [[8]](#ref-8). The paper compares only with published MEG-XL (47.20%, Table 1); its 64.12% mean, 70.78% on Sherlock and 16.32% top-1 sit below, though splits differ, and that decoder encodes overlapping windows jointly (see M12).

The identical-feature gain holds on every corpus (+3.77 points, Sec. 5.2; 6.3% relative (inference)) with one seed and "no computed paired interval" (Sec. 7); against checkpoint-B similarity the paired gain is +4.00 [+1.02, +5.72] with a Top-1 change of −0.21 [−2.17, +1.91], across checkpoints, as the authors note (Sec. 5.2, Sec. 7). Corrections keeping the text embeddings fall short: a training-prior log adjustment reaches 60.56% and leaves the six zero-hit words at 0.0%, cross-fitted offsets 56.43% (Table 4); only offsets fitted and scored on the same test events reach 64.31% (Appendix C). Classifier plus alignment has a precedent on read-aloud MEG [[9]](#ref-9). Verdict: standard: common design, new within its line, one seed, one subject.

### M12 Evaluation: one subject, no no-brain control

**Usual approach:** Of 39 earlier perception decoders, 22 report closed-set accuracy or top-k retrieval; 7 also run a no-brain, noise or shuffled-input control (pattern match, Appendix), among them three co-authored by both target authors [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4) and one on LibriBrain itself, with noise of the same mean and standard deviation as the MEG [[10]](#ref-10).

**State of the art:** A [concurrent] 2026 control with variants of the d'Ascoli decoder on LibriBrain100 subject 0 gives 22.0% balanced top-1 among the fifty most frequent words for a synthetic signal with the same window overlap, against 22.3% for real MEG decoded jointly, 9.5% for real MEG decoded in isolation and 5.8% once overlap is removed [[5]](#ref-5).

The paper groups "up to 50 consecutive, overlapping windows" (Sec. 3) and concedes they "expose timing cues" (Sec. 7), yet reports no synthetic, noise or shuffled-input score. Decoder and split differ from the control, but without one no share of 64.12% can be assigned to brain activity (inference). Verdict: behind. The rule is met by 7 earlier comparable decoders that ran a no-brain control the target lacks; the best comparable, on the same dataset, is read and named [[10]](#ref-10); yardstick: best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks and speech corpora | Listening or reading | – | standard |
| M02 Training-only supervision | SigLIP alignment to T5-large word vectors | MEG-XL lineage | – | standard |
| M03 Training and adaptation | MEG-XL fine-tuning, two code repairs, one seed | MEG-XL lineage | – | standard |
| M04 Use-time action | Perception only | Perception | – | standard |
| M05 Sensors | 306-channel MEG, 50 Hz | MEG or EEG | – | standard |
| M06 Processing and decoding | Class-weighted linear readout plus T5 branch | Fitted classifier (of 39) (pattern match 13) | 73.23% top-10 (competition split), 2026 [[7]](#ref-7) | standard |
| M07 Lexicon and LM | Fixed 50 candidates, no context model | Closed candidate set | – | standard |
| M08 Output | Ranked 50 words | Class label or ranking | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark word labels and onsets | Transcripts | – | standard |
| M12 Evaluation | Four corpora, one subject, no no-brain control | Closed-set accuracy (of 39); no-brain control in 7 (pattern match 22) | 22.0% no-brain control, 2026 [[5]](#ref-5) | behind |
| M13 Device and cost | Laboratory MEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- Headline attribution: the decoding rule accounts for 23% of the 16.92 points (inference); 5.84 stay "unattributed" (Sec. 7).
- "Evidence that similarity scoring leaves useful information untapped" (Sec. 1) holds for the corrections tested (Table 4), but training-fitted per-class offsets are not compared and the six-class diagnostic mixes checkpoints, as the authors note (Sec. 7).
- Selection: the authors state the system "was selected by test mean among 20 variants" (Sec. 7); the gated cross-layer variant beats the linear readout on validation (66.39% vs 64.03%) but not on test (63.87%), and the two T5 fusions tie on validation (64.23% vs 64.22%, Table 2; Appendix A).
- "MEG-to-Text": the output ranks 50 words at known onsets (Sec. 3), not text; Subject 0 is about 96% of training (Sec. 7).

## What the field needs next

- M12: synthetic-overlap and isolated-window controls on this pipeline, readout gain included [[5]](#ref-5).
- M06: training-fitted per-class offsets, selected on validation only, against the full readout over several seeds (an omission the authors list, Sec. 7).
- M12: test on Subjects 1–32, as the authors call for (Sec. 7).

## Questions for the authors

- What does the full system score on noise or synthetic inputs with the same window grouping?
- Were MOCHA-TIMIT test sentences present in pretraining or training data?

## Appendix: literature search

- M06 noninvasive-perceived-word-decoder-architecture. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG during language perception (listening or reading); a study that also decodes imagined or spoken items counts when it decodes a perception condition; production-only tasks (including reading aloud), reviews, datasets without a decoder, neurophysiology, acoustic reconstruction, sub-word units, visual-image captioning, spellers and other signals excluded; versions merged. Design compared: the word-scoring rule. Prior = first public before 2026-05; [concurrent] 2026-05 to 2027-05. Ledger: pattern match 503 unique studies (691 folders); candidate folders: include 39, exclude 538, merged 11, [concurrent] 63, date unresolved 42, unclassified 0. Designs among the 39 prior: text generation 15, fitted closed-set classifier 13, similarity to fixed pretrained embeddings 9, match/mismatch 2; closed candidate set scored by a classifier or by similarity 22; word or segment retrieval from naturalistic listening MEG 4, all by similarity. Read in full: [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9) (outside the population, production). Known-item recall 1.0.
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the same population and window as M06. Design compared: controls run. Ledger: pattern match 503 unique studies. Among the 39 prior: closed-set accuracy or top-k retrieval 22, text metrics 15; no-brain, noise or shuffled-input control 7, 3 of them co-authored by both target authors. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[10]](#ref-10), [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yang, Y., Duan, Y. “Technical Report on RUNE: Beyond Alignment in MEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2611.34686](https://arxiv.org/abs/2611.34686). Target; v2 (2026-11-29) read. v1 date 2026-11-25 and v1 title "Technical Report MEG2text: Beyond Alignment in Non-Invasive Brain-to-Text" from the arXiv listing.
2. <a id="ref-2"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; same group as the target. [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
3. <a id="ref-3"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior; same group as the target. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
4. <a id="ref-4"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; same group as the target. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
5. <a id="ref-5"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; synthetic-signal control on LibriBrain100. [concurrent] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
6. <a id="ref-6"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *arXiv preprint*, 2026. arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Prior; baseline lineage. [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
7. <a id="ref-7"></a>Mantegna, F., Elvers, G., Jayalath, D., Landau, G., Kim, T., Özdogan, M., et al. “The 2026 PNPL Competition: Word Classification and Efficient Cross-Subject Generalisation in LibriBrain100.” *arXiv preprint*, 2026. arXiv:[2609.03231](https://arxiv.org/abs/2609.03231). Concurrent; Deep-track reference scores on Subject 0. [concurrent] [wiki: arxiv-2609-03231-pnpl26](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-03231-pnpl26/article.md) [wiki: arxiv-2609.03231](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.03231/article.md)
8. <a id="ref-8"></a>Mantegna, F., Jayalath, D., Elvers, G., Kim, T., Ballyk, B., Fung, A., et al. “LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale.” *arXiv preprint*, 2026. arXiv:[2608.25204](https://arxiv.org/abs/2608.25204). Concurrent; published MEG-XL benchmark values. [concurrent] [wiki: arxiv-2608-25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-25204-libribrain100/article.md) [wiki: arxiv-2608.25204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204/article.md) [wiki: arxiv-2608.25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204-libribrain100/article.md)
9. <a id="ref-9"></a>Jia, Z., Wang, H., Shen, Y., Hu, F., An, J., Shu, K., et al. “Magnetoencephalography (MEG) based non-invasive Chinese speech decoding.” *Journal of Neural Engineering*, 2025, 22(6), 066014. doi:[10.1088/1741-2552/ae1ea2](https://doi.org/10.1088/1741-2552/ae1ea2). arXiv:[2506.12817](https://arxiv.org/abs/2506.12817). Prior; reading aloud (production), outside the perception population. [wiki: doi-10.1088-1741-2552-ae1ea2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae1ea2/article.md)
10. <a id="ref-10"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; noise-input control on LibriBrain. [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)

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
- [`components/M06/noninvasive-perceived-word-decoder-architecture.csv`](../../components/M06/noninvasive-perceived-word-decoder-architecture.csv): M06 topic "noninvasive-perceived-word-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 503 pattern match, usual design in 11, 7 read in full)
- [`components/M12/noninvasive-perceived-word-evaluation.csv`](../../components/M12/noninvasive-perceived-word-evaluation.csv): M12 topic "noninvasive-perceived-word-evaluation", every candidate paper with its decision (6960 slot-filled, 503 pattern match, usual design in 11, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Cascaded decoding with the pretrained encoder is a strong standard result; the end-to-end audio-LLM path beats the prior end-to-end entry but trails RNN cascades, and the cross-species gain is small.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features (M06) and phase vocoder (M08) standard, unablated; no listener test (M12, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark (M03) confirms earlier reports that LaBraM gains nothing on speech EEG; decoders (M06) sit far below same-corpus results; test-subject early stopping (M12).
- [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/) (2026). CNN-to-LIF decoder (M06) is standard: a 2024 SNN-CNN inner-speech decoder precedes it; 80.13% on the validation subset is not comparable with the 82.6% competition test score (M12); no SNN ablation.
- [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/) (2026). Behind: 26.61% WER is four times the 6.67% holdout baseline on the same recordings; the T15 best-result claim fails, the scoring split is unnamed and the gaze interface is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
