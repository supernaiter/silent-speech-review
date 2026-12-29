# Unlocking Non-Invasive Brain-to-Text

Jayalath D, Landau G, Parker Jones O. arXiv preprint, 2025. [arXiv:2505.13446](https://arxiv.org/abs/2505.13446)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | L i s t e n i n g   t o   a u d i o b o o k s   a n d   s t o r i e s | Listening or reading |  | ● Standard (Perception task, as in the field.) |
| M02 Teacher signal | C o n t r a s t i v e   a l i g n m e n t   o f   w o r d   w i n d o w s   t o   T 5   w o r d   e m b e d d i n g s | d'Ascoli lineage |  | ● Standard (From the d'Ascoli decoder [@dascoli2025].) |
| M03 Train / calibrate | S e l e c t i v e   p o o l i n g   o f   M E G   a n d   E E G   d a t a s e t s | One dataset per model (of 26) | 19 of 26 | ● Standard (2.1-2.3-fold top-10 from near chance; BLEU-1 unchanged on Gwilliams; pooling gain shown in 2024 [@ridge2024].) |
| M04 Use-time act | P e r c e p t i o n   o n l y | Perception |  | ● Standard (Inner or attempted speech untested (App. J).) |
| M05 Sensing | M E G   ( t h r e e   s c a n n e r s )   a n d   E E G | MEG or EEG |  | ● Standard (Laboratory MEG.) |
| M06 Decoding | J o i n t   t r a n s f o r m e r   o v e r   o v e r l a p p i n g   w o r d - o n s e t   w i n d o w s | d'Ascoli lineage |  | ● Standard (Carries the result; joint windows from the concurrent d'Ascoli line [@dascoli2025]; given word timing.) |
| M07 Runtime aids | L a n g u a g e - m o d e l   r e s c o r i n g   a n d   i n - f i l l i n g | No language model |  | ● Standard (Precedent in listening MEG [@wang2023megsemantic]; gains as large on noise input.) |
| M08 Output | W o r d   s e q u e n c e   o f   k n o w n   l e n g t h   a t   k n o w n   o n s e t s | Text or class label |  | ● Standard (Word onsets and count given; unaligned decoding at random on BLEU-1.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline study.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | S t i m u l u s   t r a n s c r i p t s   w i t h   w o r d   o n s e t s | Transcripts |  | ● Standard (Table 6 row and caption disagree on the Gwilliams test task.) |
| M12 Evaluation | F i v e   s e e d s ;   r a n d o m - s e l e c t i o n   a n d   n o i s e - i n p u t   c o n t r o l s | No no-brain control (of 26) | 20 of 26 | ● Standard (5 earlier precedents; noise form leaves timing open.) |
| M13 Hardware & limits | L a b o r a t o r y   M E G ,   o f f l i n e | Laboratory |  | – Not applicable (Not yet clinical, per the authors (App. J).) |

</details>

## Verdict

With word onsets and sentence length given, which NeuGPT does not receive, the paper [[1]](#ref-1) gains more over its own random baseline on the shared Gwilliams listening data than earlier systems over theirs: BLEU-1 +.14 against +.07 for NeuGPT, CER −.20 against −.10 for NeuSpeech [[2]](#ref-2)<!--calc-->; without alignment it is at random on BLEU-1 (.07–.08 against .07, Table 5). The carrier is the word-aligned joint decoder from the [concurrent] d'Ascoli line [[3]](#ref-3), and decoding with given word timing has a 2023 precedent [[4]](#ref-4): standard. Language-model rescoring and in-filling (M07) are standard and add .06 BLEU-1 on MEG but .08 on noise<!--calc-->, and [later] work finds joint decoding plus rescoring close to or worse than the language model alone [[5]](#ref-5). Selective pooling (M03) is standard: a 2.1–2.3-fold top-10 gain from a near-chance start, after a 2024 pooling gain [[6]](#ref-6), with Gwilliams BLEU-1 unchanged (.18, Table 2). On LibriBrain the headline +.18 BLEU-1 over random is .10 over noise<!--calc-->.

## Against the field, component by component

### M03 Training: selective pooling across datasets and scanners

**Usual approach:** 19 of 26 earlier perception decoders from scalp EEG or MEG train each model on one dataset; 2 pool corpora from one recording setup, 1 pools only for self-supervised pre-training, and 2 pool recordings from different scanners (Appendix). None of the 26 ranks pooling sources by a quality criterion (Appendix); the paper adds sources by standalone accuracy.

**State of the art:** Before the paper (2024), joint training on two MEG datasets cost NeuSpeech 5–7 BLEU-1 points [[7]](#ref-7), and harmonised pooling raised Gwilliams segment matching from 69.8% to 71.0% top-10 [[6]](#ref-6). [later] In 2026, pre-training on pooled MEG reaches 47–57% balanced top-10 among 50 words with 13% of the labels, against 20% random [[8]](#ref-8).

The 2.1–2.3-fold gain (Fig. 3) starts near chance: pooled Gwilliams reaches .122 top-10 (Table 4) against 4.0% chance at 250 words (Fig. 5)<!--calc-->. Source quality predicts the gain (r = .95, 4 datasets, Sec. 4.2). Pooling leaves sentence BLEU-1 at .18 and CER at .71 to .72 (Table 2), although the authors say it "also improves WER" (Sec. 4.2). Verdict: standard: the ranking rule is new but tested on two targets, and pooling gains were shown before [[6]](#ref-6).

### M07 Language model: rescoring and in-filling

**Usual approach:** Of 26 earlier perception decoders, 16 use no language model, 8 generate text with a pretrained language model as decoder, and 2 score brain evidence with a separate language model at inference, on listening EEG [[9]](#ref-9) and listening MEG [[4]](#ref-4) (Appendix).

**State of the art:** [later] In 2026, decoding words independently with positions known, the same group reaches 65.6% WER on 92 clinical words against 73.8% for the language model alone; for jointly decoded words, rescoring was "close to or worse than the LM-only baseline" [[5]](#ref-5).

The deciding prior, uncited by the paper, has listening MEG, word alignment, a language-model beam and a language-model-only null [[4]](#ref-4). From greedy to beam with fill, BLEU-1 rises from .19 to .25 on MEG and from .07 to .15 on noise (Table 3)<!--calc-->. Verdict: standard.

### M12 Evaluation: no-brain controls

**Usual approach:** 5 of 26 earlier perception decoders ran a no-brain control (Appendix), among them noise inputs [[7]](#ref-7), [[10]](#ref-10), [[11]](#ref-11).

**State of the art:** [later] In 2026, for the joint word-window decoder [[3]](#ref-3), a brain-free signal keeping the window overlap gives 22.0% balanced top-1 among 50 words against 22.3% for real MEG [[5]](#ref-5).

The paper gives no window length, and its noise of "the same mean and standard deviation as true samples" (Table 3) is not said to keep any overlap. Verdict: standard, with 5 earlier precedents.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks and stories | Listening or reading | – | standard |
| M02 Training-only supervision | Contrastive alignment of word windows to T5 word embeddings | d'Ascoli lineage | – | standard |
| M03 Training and adaptation | Selective pooling of MEG and EEG datasets | One dataset per model (of 26) (19) | 47-57% top-10 among 50 words with 13% of labels, 2026 [[8]](#ref-8) | standard |
| M04 Use-time action | Perception only | Perception | – | standard |
| M05 Sensors | MEG (three scanners) and EEG | MEG or EEG | – | standard |
| M06 Processing and decoding | Joint transformer over overlapping word-onset windows | d'Ascoli lineage | – | standard |
| M07 Lexicon and LM | Language-model rescoring and in-filling | No language model | 65.6% WER, one observation, 92 words, 2026 [[5]](#ref-5) | standard |
| M08 Output | Word sequence of known length at known onsets | Text or class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus transcripts with word onsets | Transcripts | – | standard |
| M12 Evaluation | Five seeds; random-selection and noise-input controls | No no-brain control (of 26) (20) | 22.0% vs 22.3% top-1 of 50, no-brain control, 2026 [[5]](#ref-5) | standard |
| M13 Device and cost | Laboratory MEG, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- The abstract's "first non-invasive B2T result that significantly exceeds these critical baselines" holds only for all metrics together: an earlier MEG decoder beat a language-model-only null on BERTScore [[4]](#ref-4).
- Sec. 2 says the MEG preprints' "current evaluations lack noise baselines"; NeuSpeech and MAD report noise inputs [[7]](#ref-7), [[10]](#ref-10).
- Pooling "for the first time" (Sec. 4.2): the cited harmonisation study raised segment matching from 69.8% to 71.0% (Appendix) [[6]](#ref-6).
- Table 6 gives Gwilliams test Task 1 in its row but test task 0 in its caption, for a comparison with NeuGPT results that are quoted, not re-run (Table 2), and share an author with the paper.
- Table 1 "Ours (best)" takes each metric from a different configuration (WER .88 from greedy, CER .68 from beam with fill) (Sec. 4.1).

## What the field needs next

- M12: an overlap-preserving synthetic control and independent-window decoding through the full pipeline [[5]](#ref-5).
- M07: language-model-only and noise-input rows in every sequence table.
- M03: sources ranked on validation data only, with the effect on sentence metrics and on the sources reported.

## Questions for the authors

- Which Gwilliams story was the test set in Table 2?
- What window length is cut at each word onset, and is the noise one continuous signal cut at those onsets?
- Which partition ranks datasets by standalone quality in Fig. 3?

## Appendix: literature search

- M03 noninvasive-cross-dataset-pooled-training. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG during language perception (listening or reading); production-only tasks, reviews, datasets without a decoder, neurophysiology, acoustic or envelope reconstruction, attention decoding, sub-word units or speech detection only, captioning, spellers and other signals excluded; versions merged; works the target cites that are absent from the collection added. Prior = first public before 2024-11; [concurrent] 2024-11 to 2025-11; [later] after. Design compared: training pool and source selection. Slot-filled 1,526 unique studies; keyword matches 20 unique studies; candidates 55 = these 20 plus the shared perception population and the target's cited decoders. Decisions: include 26, [concurrent] 8, target 1, excluded 15, [later] 5; excluded same-group works the target cites: Jayalath et al. 2024 (self-supervised pre-training, speech detection and voicing) and Gideoni et al. 2024 (source-space decoding of speech presence). Among the 26 prior: one dataset 19; two corpora from one recording setup 2; recordings from different scanners 2 (NeuSpeech, −5 to −7 BLEU-1 points; Ridge and Parker Jones, 69.8% to 71.0% top-10); self-supervised cross-dataset pre-training only 1; unclassified 2; sources ranked by a quality criterion 0. Read in full: [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8). Known-item recall 1.0 (2 of 2 cross-scanner pooling studies).
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the same population and window as M03. Keyword matches 503 unique studies. Decisions by study: include 26, [concurrent] 8, target 1, merged 11, excluded 540, [later] 111; each of the 46 references of the target decided (8 included, 1 [concurrent], 37 excluded). Among the 26 prior: no-brain control 5, none 20, unclassified 1. Language model at inference (M07): none 16, pretrained language model as text generator 8, separate language model scoring brain evidence 2. Read in full: [[4]](#ref-4), [[7]](#ref-7), [[10]](#ref-10), [[2]](#ref-2), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 1.0 (7 of 7 perception decoders the target cites).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Target; v1 (2025-05-19), the only version. [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
2. <a id="ref-2"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Prior; shares an author (Parker Jones) with the target; Gwilliams comparison quoted by the target. [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
3. <a id="ref-3"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Concurrent; joint-window word decoder the target builds on; arXiv v1 2024-12 as "Decoding individual words from non-invasive brain recordings across 723 participants". [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
4. <a id="ref-4"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior; language-model beam search over listening MEG with a language-model-only null; not cited by the target. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
5. <a id="ref-5"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Later; same group; timing-shortcut control and independent-window decoding. [later] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
6. <a id="ref-6"></a>Ridge, J., Parker Jones, O. “Resolving Domain Shift For Representations Of Speech In Non-Invasive Brain Recordings.” *arXiv preprint*, 2024. arXiv:[2410.19986](https://arxiv.org/abs/2410.19986). Prior; same group as the target; cited by the target as [17].
7. <a id="ref-7"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior; Gaussian-noise control and joint training across two MEG datasets. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
8. <a id="ref-8"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *arXiv preprint*, 2026. arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Later; same group; pre-training on pooled MEG for word decoding. [later] [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
9. <a id="ref-9"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). Prior; CTC recognition from listening EEG with an external language model. [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
10. <a id="ref-10"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; Gaussian-noise bounds. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
11. <a id="ref-11"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior (arXiv 2024-05; cited by the target as an IJCAI 2024 workshop paper); noise-input controls for EEG-to-text. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)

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
- [`components/M03/noninvasive-cross-dataset-pooled-training.csv`](../../components/M03/noninvasive-cross-dataset-pooled-training.csv): M03 topic "noninvasive-cross-dataset-pooled-training", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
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
