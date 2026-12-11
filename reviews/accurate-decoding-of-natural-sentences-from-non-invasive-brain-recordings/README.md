# Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings

Zhang M, Lévy J, Rommel C, Rapin J, Bel C, Bonnaire J, Nieto D, Bourdillon P, Pinet S, d'Ascoli S, Moreau T, King J-R. arXiv preprint, 2026. [arXiv:2608.18114](https://arxiv.org/abs/2608.18114)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | T y p i n g   h e a r d   s e n t e n c e s | Same as use time |  | ● Standard (Healthy typists.) |
| M02 Teacher signal | T a r g e t   t e x t | Paired labels |  | ● Standard (CTC and contrastive.) |
| M03 Train / calibrate | 9   x   1 0   h   t y p i n g   M E G | Public corpora | 15 of 26 | ▲ Ahead (First typed-sentence WER; CER not better.) |
| M04 Use-time act | E x e c u t e d   t y p i n g | Executed typing (v1) |  | ● Standard (Patients untested.) |
| M05 Sensing | 3 0 6 - c h a n n e l   M E G | MEG or EEG |  | ● Standard (Subsets in Table 2.) |
| M06 Decoding | C T C   o v e r   s e n t e n c e | No unit onsets | 18 of 26 | ● Standard (0.25-0.28 vs 0.23 locked.) |
| M07 Runtime aids | T u n e d   L L M   +   M E G   t o k e n s | Pretrained LM | 13 of 26 | ● Standard (LM not domain-matched.) |
| M08 Output | S e n t e n c e   t e x t | Text |  | ● Standard (Lower-case letters.) |
| M09 Confirmation | N o n e   ( o f f l i n e ) | None |  | – Not applicable (Offline.) |
| M10 Correction | N o n e ;   n o   b a c k s p a c e | None |  | – Not applicable (Offline.) |
| M11 Eval reference | T e x t - l e v e l   s p l i t | Held-out text |  | ● Standard (Generated sentences.) |
| M12 Evaluation | W E R ,   C E R ,   S e m E R ;   n = 9 | Error rates |  | ● Standard (No no-brain control.) |
| M13 Hardware & limits | L a b   M E G ,   n o n - c a u s a l | Laboratory |  | ● Standard (Whole sentence.) |

</details>

## Verdict

At first public in August 2026, Brain2Qwerty v2 [[1]](#ref-1) gave the first word error rate (WER) for typed sentences decoded from non-invasive recordings, 0.39 over nine typists, but its character error rate (CER), 0.31, is not better than the 29% (18% for the best participants) that the published Brain2Qwerty v1 reports [[2]](#ref-2); only its n-gram variant is lower, 0.26, across language and cohort, and no other work in the Appendix decodes typed sentences. The advance is carried by the training recordings (M03, ahead as a first demonstration): on the new corpus the v1 keystroke-locked encoder falls from 0.39 to 0.23 CER, and CER falls steadily with hours on a fixed test set (Fig. 1F). The CTC encoder (M06) and the tuned language model reading MEG word tokens (M07) are standard among 26 earlier EEG or MEG sentence decoders (Appendix); the language model lowers WER from 0.43 to 0.39 but was tuned on sentences of the test set's style, the n-gram on WikiText-103. With no no-brain baseline, the share of the 0.39 WER supplied by the tuned model's prior over generated sentences is unmeasured.

## Against the field, component by component

### M03 Training and adaptation: 10 hours of typing MEG per participant

**Usual approach:** 15 of 26 earlier EEG or MEG sentence decoders train on public listening or reading corpora; of 11 production-task ones, the only typing one, v1, has 0.93 h of MEG per participant [[2]](#ref-2) (Appendix), against 10 h here.

**State of the art:** The paper itself (2026) on WER; on CER the published v1 reports 29% [[2]](#ref-2); intracortical typing reaches 1.6% WER [[3]](#ref-3) [concurrent].

The v1 encoder's gain on the new corpus (Sec. 2.1) and the diversity contrast of Fig. 1G both change language and cohort; the internal evidence is Fig. 1F, where CER falls by 0.39 per decade of hours on a fixed test set. Depth itself is not new: a listening decoder trained on 50 h from one MEG subject and on 10 h from each of 3 subjects [[4]](#ref-4), and 175 h of EEG from one speaker used for segment classification [[5]](#ref-5). Verdict: ahead as a first demonstration, open-vocabulary word-level decoding of typed sentences from about 10 h per participant, repeated over nine participants.

### M06 Processing and decoding: CTC over the sentence segment

**Usual approach:** 18 of 26 earlier sentence decoders decode without supplied unit onsets, 8 with CTC, from scalp-EEG speech recognition on [[6]](#ref-6); 8 lock windows to words or keystrokes, v1 among them [[2]](#ref-2) (Appendix). 

**State of the art:** On the paper's data (2026) the keystroke-locked encoder still leads, 0.23 against 0.25 CER without a language model (0.28 in Fig. 3A); on v1's data, 0.39 against 0.59 (Sec. 2.1).

CTC removes per-key timing, not sentence boundaries (Sec. 4.2). Verdict: standard; on matched data CTC is slightly worse than the design it replaces.

### M07 Lexicon and language model: tuned LLM conditioned on MEG word tokens

**Usual approach:** 13 of 26 earlier sentence decoders generate text with a pretrained language model conditioned on brain features, from BART-based EEG-to-text on [[7]](#ref-7); 6 use an n-gram or external model, as v1 did [[2]](#ref-2) (Appendix). The paper LoRA-tunes an LLM on the CTC text and MEG word tokens.

**State of the art:** The paper's 0.39 WER (2026); the same encoder with a 6-gram character model gives 0.43 WER but a better CER, 0.26 against 0.31 (Fig. 3A–B).

The MEG tokens carry information: without them WER rises to 0.49 (Fig. S4). The 0.43 to 0.39 comparison is not label-matched: the LLM is trained on disjoint sentences of the same generator and style as the test set (Sec. 4.1–4.2), the n-gram on WikiText-103 (Sec. 4.2), so the gain mixes model class with in-domain text. The authors' claim of the first joint character, word and sentence training (Sec. 3) holds for the combination, whose parts exist in BART on word-level EEG features [[7]](#ref-7) and CTC feeding pretrained language models [[8]](#ref-8); its gain lacks a label-matched baseline. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Typing heard sentences | Same as use time | – | standard |
| M02 Training-only supervision | Target text | Paired labels | – | standard |
| M03 Training and adaptation | 9 x 10 h typing MEG | Public corpora (15) | Itself (WER); v1 29% CER [[2]](#ref-2) | ahead |
| M04 Use-time action | Executed typing | Executed typing (v1) | – | standard |
| M05 Sensors | 306-channel MEG | MEG or EEG | – | standard |
| M06 Processing and decoding | CTC over sentence | No unit onsets (18) | Locked 0.23 CER | standard |
| M07 Lexicon and LM | Tuned LLM + MEG tokens | Pretrained LM (13) | n-gram 0.26 CER | standard |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None; no backspace | None | – | not applicable |
| M11 Reference construction | Text-level split | Held-out text | – | standard |
| M12 Evaluation | WER, CER, SemER; n=9 | Error rates | – | standard |
| M13 Device and cost | Lab MEG, non-causal | Laboratory | – | standard |

## Where the claims outrun the evidence

- Real time. The abstract claims decoding "solely from real-time" MEG; the Discussion concedes the model is not causal (Sec. 3), and segment boundaries come from keystrokes (Sec. 4.2).
- Brain versus prior. The ablation without MEG tokens still feeds brain-derived CTC text (Sec. 2.2), so no condition measures the tuned model on the sentence pool alone. A [concurrent] control found word-aligned listening decoders at 22.0% balanced accuracy on brain-free synthetic inputs against 22.3% on real recordings, while v1's keystroke windows gave 6.8% against 34.9% [[9]](#ref-9), who note that v2 "does not assume aligned windows" and did not test it; segment length, set by the first and last keystroke (Sec. 4.2), would still let a brain-free input carry sentence length<!--calc-->.
- Twofold gain. The "twofold improvement" rests on 52% WER for v1's best subject (Sec. 3); v1 reports CER only [[2]](#ref-2), in another language and cohort.
- Inconsistency. Encoder-alone CER is 0.25 in Sec. 2.1 and 0.28 in Fig. 3A.
- Selection. The final configuration was "selected by the research team" (Sec. 2.4) on unstated data.
- Users. Healthy typists (Sec. 4.1); the authors concede patients will lack key presses (Sec. 3).

## What the field needs next

1. M07 and M12: a no-brain control keeping segment durations, and an in-domain n-gram.
2. M06: a causal decoder that finds sentence boundaries itself, with latency reported.
3. M04: attempted typing without movement, the users' condition.

## Questions for the authors

- Which data selected the final configuration and beam settings?
- Where does the 52% best-subject WER attributed to v1 come from?

## Appendix: literature search

- Shared population. Sentence or word-sequence text decoders from scalp EEG or MEG, any task (perception, reading, speaking, imagined speech, typing); closed-set classifiers, speech synthesis scored only through ASR, intracranial recordings, reviews, datasets without a decoder and non-neural signals excluded; versions merged. Prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02; works dated 2026 without a month are date unresolved. Keyword matches: 111 unique studies (EEG or MEG with a text metric or sentence-decoding term). Decisions: 26 prior included; the target and its versions; the rest excluded with reasons. Known-item recall 1.0 (2 of 2 EEG or MEG sentence decoders the target cites).
- M03 noninvasive-sentence-decoder-training-recordings. Inclusion rule: the shared population; design compared is the source of training recordings and the hours per participant. Slot-filled 1,526 unique studies. Among the 26 prior: public listening or reading corpora 15 (one with 50 h from one subject [[4]](#ref-4)); production-task recordings 11, of which typing 1 (0.93 h of MEG per participant). Read in full: [[2]](#ref-2) (prior), [[5]](#ref-5) (prior), [[4]](#ref-4) (prior).
- M06 noninvasive-sentence-decoder-test-segmentation. Inclusion rule: the shared population; design compared is test-time segmentation (supplied unit onsets versus whole-trial decoding). Slot-filled 7,345 unique studies. Among the 26 prior: CTC 8; whole-window sequence-to-sequence 9; sliding windows 1; onset-locked windows 8. Read in full: [[2]](#ref-2), [[6]](#ref-6) (prior).
- M07 noninvasive-sentence-decoder-language-prior. Inclusion rule: the shared population; design compared is the use-time language prior. Slot-filled 119 unique studies. Among the 26 prior: pretrained language model conditioned on brain features 13; n-gram or external model 6; LLM rescoring 1; semantic-unit matching 1; none 5. Read in full: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8) (prior); [[9]](#ref-9) ([concurrent]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, M., Lévy, J., Rommel, C., Rapin, J., Bel, C., Bonnaire, J., et al. “Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.18114](https://doi.org/10.48550/arXiv.2608.18114). arXiv:[2608.18114](https://arxiv.org/abs/2608.18114). [wiki: arxiv-2608-18114-natsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-18114-natsent/article.md) [wiki: arxiv-2608.18114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.18114/article.md) [wiki: arxiv-2608.18114-brain2qwerty2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.18114-brain2qwerty2/article.md)
2. <a id="ref-2"></a>Lévy, J., Zhang, M., Pinet, S., Rapin, J., Banville, H., d'Ascoli, S., et al. “Noninvasive decoding of typed sentences from human brain activity.” *Nature Neuroscience*, 2026, 29(10), 2438–2444. doi:[10.1038/s41593-026-02303-2](https://doi.org/10.1038/s41593-026-02303-2). arXiv:[2502.17480](https://arxiv.org/abs/2502.17480). Preprint arXiv:2502.17480 (2025), "Brain-to-Text Decoding: A Non-invasive Approach via Typing". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing) [wiki: arxiv-2502.17480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17480/article.md) [wiki: doi-10.1038-s41593-026-02303-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-026-02303-2/article.md) [wiki: pmc-13633113-b2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-b2qwerty/article.md) [wiki: pmc-13633113-brain2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-brain2qwerty/article.md)
3. <a id="ref-3"></a>Jude, J. J., Levi-Aharoni, H., Acosta, A. J., Allcroft, S. B., Nicolas, C., Lacayo, B. E., et al. “Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis.” *Nature Neuroscience*, 2026. doi:[10.1038/s41593-026-02218-y](https://doi.org/10.1038/s41593-026-02218-y). [concurrent] [wiki: doi-10.1038-s41593-026-02218-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-026-02218-y/article.md) [wiki: pmc-13633126-bimantype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bimantype/article.md) [wiki: pmc-13633126-bimanualtype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bimanualtype/article.md) [wiki: pmc-13633126-bitype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bitype/article.md) [wiki: pmc-13633126-bityping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bityping/article.md) [wiki: pmc-13633126-ibcityping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-ibcityping/article.md)
4. <a id="ref-4"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.13446](https://doi.org/10.48550/arXiv.2505.13446). arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
5. <a id="ref-5"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2407.07595](https://doi.org/10.48550/arXiv.2407.07595). arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
6. <a id="ref-6"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2002.03851](https://doi.org/10.48550/arXiv.2002.03851). arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
7. <a id="ref-7"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *AAAI Conference on Artificial Intelligence*, 2022. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
8. <a id="ref-8"></a>Lamprou, Z., Moshfeghi, Y. “On Creating A Brain-To-Text Decoder.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.06326](https://doi.org/10.48550/arXiv.2501.06326). arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
9. <a id="ref-9"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.40359](https://doi.org/10.48550/arXiv.2609.40359). arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [concurrent] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)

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
- [`components/M03/noninvasive-sentence-decoder-training-recordings.csv`](../../components/M03/noninvasive-sentence-decoder-training-recordings.csv): M03 topic "noninvasive-sentence-decoder-training-recordings", every candidate paper with its decision (1526 slot-filled, 111 pattern match, usual design in 15, 5 read in full)
- [`components/M06/noninvasive-sentence-decoder-test-segmentation.csv`](../../components/M06/noninvasive-sentence-decoder-test-segmentation.csv): M06 topic "noninvasive-sentence-decoder-test-segmentation", every candidate paper with its decision (7345 slot-filled, 111 pattern match, usual design in 18, 3 read in full)
- [`components/M07/noninvasive-sentence-decoder-language-prior.csv`](../../components/M07/noninvasive-sentence-decoder-language-prior.csv): M07 topic "noninvasive-sentence-decoder-language-prior", every candidate paper with its decision (119 slot-filled, 111 pattern match, usual design in 13, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding](../brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding/) (2026). No earlier end-to-end result on Brain-to-Text '25 exists; its 8.7% is the lowest one-model score only against concurrent work. The decoder design has precedents and the cross-dataset gain adds data.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
