# Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings

Zhang M, Lévy J, Rommel C, Rapin J, Bel C, Bonnaire J, Nieto D, Bourdillon P, Pinet S, d'Ascoli S, Moreau T, King J-R. arXiv preprint, 2026. [arXiv:2608.18114](https://arxiv.org/abs/2608.18114)

## Verdict

At first public in August 2026, Brain2Qwerty v2 [[1]](#ref-1) gave the best typed-sentence decoding from non-invasive recordings, 0.39 word error rate (WER) and 0.31 character error rate (CER) over nine typists, against 32% CER and no WER for Brain2Qwerty v1 with 0.93 h of MEG per participant [[2]](#ref-2); no [concurrent] or [later] work in the Appendix decodes typed sentences. The gain is carried by the training recordings (M03, ahead): on the new corpus the v1 keystroke-locked encoder falls from 0.39 to 0.23 CER, and a v1-style n-gram pipeline reaches 0.26 CER and 0.43 WER (Fig. 3). The CTC encoder (M06) and the tuned language model reading MEG word tokens (M07) are standard among 26 earlier EEG or MEG sentence decoders (Appendix); the language model lowers WER from 0.43 to 0.39 but raises CER to 0.31, and it was tuned on in-domain sentences while the n-gram was trained on WikiText-103. The "real-time" wording overreaches: the model is non-causal, as the authors concede. With no no-brain baseline, the share of the 0.39 WER supplied by the tuned model's prior over generated sentences is unmeasured.

## Against the field, component by component

### M03 Training and adaptation: 10 hours of typing MEG per participant

**Usual approach:** 15 of 26 earlier EEG or MEG sentence decoders train on public listening or reading corpora; of 11 recording a production task, the only typing one, v1, has 0.93 h of MEG per participant [[2]](#ref-2) (Appendix). The paper records nine typists for 10 h each.

**State of the art:** The paper itself (2026); v1 had 32% CER [[2]](#ref-2); intracortical typing reaches 1.6% WER [[3]](#ref-3) [concurrent].

On the new corpus the v1 encoder improves from 0.39 to 0.23 CER (Sec. 2.1), but the move also changes language, cohort and sentences; cleaner evidence is internal: on a fixed test set CER falls by 0.39 per decade of hours (Fig. 1F), and at matched sentence count non-repeated sentences give 0.45 against 0.65 (Fig. 1G). The larger 175-h single-participant EEG corpus [[4]](#ref-4) classifies speech segments rather than decoding text (Appendix). Verdict: ahead by result, 0.26 against 32% CER for the same pipeline class over nine participants<!--calc-->. Part of the gain needs the person in training: for a held-out, fine-tuned participant the median WER is 58.6% against 47.8% jointly (Table 1).

### M06 Processing and decoding: CTC over the sentence segment

**Usual approach:** 18 of 26 earlier sentence decoders decode without supplied unit onsets, 8 with CTC, from scalp-EEG speech recognition on [[5]](#ref-5); 8 lock windows to words or keystrokes, v1 among them [[2]](#ref-2) (Appendix). The paper replaces keystroke windows with a CTC-trained Conformer.

**State of the art:** On the paper's data (2026) the keystroke-locked encoder still leads, 0.23 against 0.25 CER without a language model; on v1's data, 0.39 against 0.59 (Sec. 2.1).

CTC removes per-key timing but not sentence boundaries, which come from the first and last keystroke (Sec. 4.2). Verdict: standard; on matched data CTC is slightly worse than the design it replaces.

### M07 Lexicon and language model: tuned LLM conditioned on MEG word tokens

**Usual approach:** 13 of 26 earlier sentence decoders generate text with a pretrained language model conditioned on brain features, from BART-based EEG-to-text on [[6]](#ref-6); 6 use an n-gram or external model, as v1 did [[2]](#ref-2) (Appendix). The paper LoRA-tunes an LLM on prompts holding the CTC text and MEG word tokens.

**State of the art:** The paper's 0.39 WER (2026); the same encoder with a 6-gram character model gives 0.43 WER but a better CER, 0.26 against 0.31 (Fig. 3A–B).

The MEG tokens carry information: without them WER rises to 0.49 (Fig. S4). The 0.43 to 0.39 comparison is not label-matched: the LLM is trained on training sentences from the same generated pool as the test set (Sec. 4.1–4.2), the n-gram on WikiText-103 (Sec. 4.2), so the gain mixes model class with in-domain text. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Typing heard sentences | Same as use time | – | standard |
| M02 Training-only supervision | Target text | Paired labels | – | standard |
| M03 Training and adaptation | 9 x 10 h typing MEG | Public corpora (15) | v1 32% CER [[2]](#ref-2) | ahead |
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
- Brain versus prior. The ablation without MEG tokens still feeds brain-derived CTC text (Sec. 2.2), so no condition measures the tuned model on the sentence pool alone. A [concurrent] control found word-aligned listening decoders at 22.0% balanced accuracy on brain-free synthetic inputs against 22.3% on real recordings, while v1's keystroke windows gave 6.8% against 34.9% [[7]](#ref-7); v2 was not tested, and its segment length tracks typing time.
- Twofold gain. The "twofold improvement" rests on 52% WER for v1's best subject (Sec. 3); v1 reports CER only [[2]](#ref-2), in another language and cohort.
- Selection. The final configuration was "selected by the research team" (Sec. 2.4) on unstated data; the agents' own configurations reach 0.42 to 0.45 test WER.
- Users. Participants are healthy typists with at least 80% accuracy (Sec. 4.1); the authors concede patients will lack key presses (Sec. 3).

## What the field needs next

1. M07 and M12: a no-brain control keeping segment durations, and an n-gram trained on the LLM's training sentences.
2. M06: a causal decoder that finds sentence boundaries itself, with latency reported.
3. M04: attempted typing without movement, the users' condition.

## Questions for the authors

- Which data selected the final configuration, beam size and length penalty?
- What test WER does the tuned LLM reach with shuffled MEG tokens and empty CTC text?
- Where does the 52% best-subject WER attributed to v1 come from?

## Appendix: literature search

- Shared population. Sentence or word-sequence text decoders from scalp EEG or MEG, any task (perception, reading, speaking, imagined speech, typing); closed-set classifiers, speech synthesis scored only through ASR, intracranial recordings, reviews, datasets without a decoder and non-neural signals excluded; versions merged. Prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02; works dated 2026 without a month are date unresolved. Keyword matches: 111 unique studies (EEG or MEG with a text metric or sentence-decoding term). Decisions: 26 prior included; the target and its versions; the rest excluded with reasons. Known-item recall 1.0 (2 of 2 EEG or MEG sentence decoders the target cites).
- M03 noninvasive-sentence-decoder-training-recordings. Inclusion rule: the shared population; design compared is the source of training recordings and the hours per participant. Slot-filled 1,526 unique studies. Among the 26 prior: public listening or reading corpora 15; production-task recordings 11, of which typing 1 (0.93 h of MEG per participant). Read in full: [[2]](#ref-2) (prior), [[4]](#ref-4) (prior).
- M06 noninvasive-sentence-decoder-test-segmentation. Inclusion rule: the shared population; design compared is test-time segmentation (supplied unit onsets versus whole-trial decoding). Slot-filled 7,345 unique studies. Among the 26 prior: CTC 8; whole-window sequence-to-sequence 9; sliding windows 1; onset-locked windows 8. Read in full: [[2]](#ref-2), [[5]](#ref-5) (prior).
- M07 noninvasive-sentence-decoder-language-prior. Inclusion rule: the shared population; design compared is the use-time language prior. Slot-filled 119 unique studies. Among the 26 prior: pretrained language model conditioned on brain features 13; n-gram or external model 6; LLM rescoring 1; semantic-unit matching 1; none 5. Read in full: [[2]](#ref-2), [[6]](#ref-6) (prior); [[7]](#ref-7) ([concurrent]).

## References

Numbered by first citation. BibTeX in the same order and keys: [accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings.bib](accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings.bib).

1. <a id="ref-1"></a>Zhang, M., Lévy, J., Rommel, C., Rapin, J., Bel, C., Bonnaire, J., et al. “Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.18114](https://doi.org/10.48550/arXiv.2608.18114). arXiv:[2608.18114](https://arxiv.org/abs/2608.18114). [wiki: arxiv-2608-18114-natsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-18114-natsent/article.md) [wiki: arxiv-2608.18114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.18114/article.md) [wiki: arxiv-2608.18114-brain2qwerty2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.18114-brain2qwerty2/article.md)
2. <a id="ref-2"></a>Lévy, J., Zhang, M., Pinet, S., Rapin, J., Banville, H., d'Ascoli, S., et al. “Brain-to-Text Decoding: A Non-invasive Approach via Typing.” *arXiv preprint; Nature Neuroscience 2026 as "Noninvasive decoding of typed sentences from human brain activity"*, 2025. doi:[10.1038/s41593-026-02303-2](https://doi.org/10.1038/s41593-026-02303-2). arXiv:[2502.17480](https://arxiv.org/abs/2502.17480). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing) [wiki: arxiv-2502.17480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17480/article.md) [wiki: doi-10.1038-s41593-026-02303-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-026-02303-2/article.md) [wiki: pmc-13633113-b2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-b2qwerty/article.md) [wiki: pmc-13633113-brain2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-brain2qwerty/article.md)
3. <a id="ref-3"></a>Jude, J. J., Levi-Aharoni, H., Acosta, A. J., Allcroft, S. B., Nicolas, C., Lacayo, B. E., et al. “Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis.” *Nature Neuroscience*, 2026. doi:[10.1038/s41593-026-02218-y](https://doi.org/10.1038/s41593-026-02218-y). [concurrent] [wiki: doi-10.1038-s41593-026-02218-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-026-02218-y/article.md) [wiki: pmc-13633126-bimantype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bimantype/article.md) [wiki: pmc-13633126-bimanualtype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bimanualtype/article.md) [wiki: pmc-13633126-bitype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bitype/article.md) [wiki: pmc-13633126-bityping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bityping/article.md) [wiki: pmc-13633126-ibcityping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-ibcityping/article.md)
4. <a id="ref-4"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2407.07595](https://doi.org/10.48550/arXiv.2407.07595). arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
5. <a id="ref-5"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2002.03851](https://doi.org/10.48550/arXiv.2002.03851). arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
6. <a id="ref-6"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *AAAI Conference on Artificial Intelligence*, 2022. doi:[10.48550/arXiv.2112.02690](https://doi.org/10.48550/arXiv.2112.02690). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
7. <a id="ref-7"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.40359](https://doi.org/10.48550/arXiv.2609.40359). arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [concurrent] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
