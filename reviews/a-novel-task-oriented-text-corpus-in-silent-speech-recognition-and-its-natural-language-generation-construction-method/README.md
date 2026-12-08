# A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method

Cao, D., Zhang, D., Chen, H. · NLPIR 2019 (ACM), pp. 30–33 · 2019 · [doi:10.1145/3342827.3342838](https://doi.org/10.1145/3342827.3342838) · [arXiv:1905.01974](https://arxiv.org/abs/1905.01974)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | No recording | – |  | – Not applicable (Text-corpus study.) |
| M02 Teacher signal | No training labels used | – |  | – Not applicable (The corpus is meant to supply future labels.) |
| M03 Train / calibrate | No SSR model trained | – |  | – Not applicable (Generator training is a corpus tool.) |
| M04 Use-time act | No use-time task (no recording) | – |  | – Not applicable (No user task is run.) |
| M05 Sensing | EEG named, nothing recorded | – |  | – Not applicable (EEG cited to non-EEG references (§1).) |
| M06 Decoding | BERT plus BiLSTM text generator | – |  | – Not applicable (Corpus tool, not a signal decoder.) |
| M07 Runtime aids | None | – |  | – Not applicable (No decoding.) |
| M08 Output | Generated text corpus | – |  | – Not applicable (No recognizer output.) |
| M09 Confirmation | None | – |  | – Not applicable (No interface.) |
| M10 Correction | None | – |  | – Not applicable (No interface.) |
| M11 Eval reference | Life-support sentences: slot lexicon, templates, neural expansion | Standard read corpus | 160 of 292 | ▼ Behind (Behind the best comparable work, Meltzner et al. 2017: needs-oriented, phoneme-balanced corpora with stated size and recognition predate it; neural expansion unmeasured.) |
| M12 Evaluation | Superiority asserted, no number | Recognition with speakers and runs |  | ✕ Not reported (No test set, participants, metric or value (§4).) |
| M13 Hardware & limits | Life-support use case | – |  | – Not applicable (No device or deployment.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, the prompt text a silent speech recognizer would be trained and tested on (M11): life-support sentences from a frequency-ranked slot lexicon and templates, expanded by a neural generator. M11 is behind the best comparable work: designed silent-speech corpora for practical and patient communication already existed, with stated vocabulary, phoneme balancing and recognition per subset [[2]](#ref-2), [[3]](#ref-3), contrary to the premise of a "lack of SSR text corpus" (Abstract). The neural expansion has no precedent among the 634 prior decoder studies (pattern match, Appendix), but with no corpus size, sample or release it earns no credit. The claim that the hybrid method outperforms template-only and neural-only generation in an SSR experiment (Abstract, §4) has no test set, participant, metric or value behind it, and no EEG is recorded (M12: not reported).

## Against the field, component by component

### M11 Reference construction: task-oriented prompt text

**Usual approach:** Of 634 prior non-acoustic speech decoder studies (first public before 2018-10; pattern match, Appendix), 292 name how prompt text was chosen: 160 a standard read corpus (phonetically balanced lists, TIMIT and similar), 128 a closed word or command set, 53 GRID-type grammar sentences, 9 a set for users' needs or AAC and 7 everyday greeting phrases (OuluVS). The paper departs from the read-corpus default toward needs-oriented sentences, a minority design with read precedents (Appendix).

**State of the art:** Moses et al. (2021) [later]: 50 words "relevant to caregiving and words requested by the participant", 50 sentences, one participant with anarthria, ECoG, 48 sessions; real-time median WER 25.6% with a language model, 60.5% without, chance 92.1% [[4]](#ref-4). The paper has no number on this scale.

Deng et al. designed a silent-speech corpus of about 2000 common words with balanced phoneme combinations, including 100 common phrases, frequent text messages and military commands, recorded six speakers and report WER per subset (subject 1, KALDI: 8.1% common phrases, 4.2% text messages) [[2]](#ref-2). Meltzner et al. built a 2,500-word corpus from 280 key sentences of an ALS message bank plus TIMIT, phoneme-balanced, and reached 10.3% mean WER, speaker-dependent, in 8 laryngectomy patients [[3]](#ref-3). Wang et al. recognised 60 phrases "frequently used in daily life by healthy people and AAC" users online from three talkers at 96.67–100% (chance 1.7% (inference)) [[5]](#ref-5); Mohanchandra and Saha used five basic-needs EEG words, three subjects, 60–92% (chance 20% (inference)) [[6]](#ref-6). Each states its set and scores recognition on it; the paper does neither, so the behind rule is met against the best comparable work, Meltzner et al. The paper's own reference 7 adds the coverage criterion it lacks: phonetically balanced text with diphone coverage, because phone recognition and diphone synthesis need it, hence CMU-Arctic, 1132 sentences [[7]](#ref-7). Here selection rests on word frequency (§3.3 step 2) and manual judgement (§3.2 step 4). A [concurrent] thesis measures what the paper proposes: a 20-word basic-needs vocabulary, 200 generated sentences sharing few bigrams, 50 held out, 14.8% WER without and 10.7% with a language model [[8]](#ref-8). Neural expansion is absent from the 634 prior and 59 [concurrent] studies (pattern match, Appendix), but an unmeasured step cannot offset the gap. Verdict: behind.

### M12 Evaluation: the claimed SSR experiment

**Usual approach:** The read needs-oriented priors report recognition with speakers and condition: per-subset WER [[2]](#ref-2); 8 patients, speaker-dependent [[3]](#ref-3); three talkers [[5]](#ref-5). The paper reports none of this (§4).

**State of the art:** As a reporting standard, not a prompt-set comparison, Moses et al. (2021) [later]: median WER 25.6% (95% CI 17.1–37.1) against 92.1% chance [[4]](#ref-4).

§4 states the result in one sentence: "analysis results show" the hybrid model "outperforms the pure method", with no table. Test set, participants, signal, metric and chance are absent; §3.1 puts EEG collection in the future. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | No recording | – | – | not applicable |
| M02 Training-only supervision | No training labels used | – | – | not applicable |
| M03 Training and adaptation | No SSR model trained | – | – | not applicable |
| M04 Use-time action | No use-time task (no recording) | – | – | not applicable |
| M05 Sensors | EEG named, nothing recorded | – | – | not applicable |
| M06 Processing and decoding | BERT plus BiLSTM text generator | – | – | not applicable |
| M07 Lexicon and LM | None | – | – | not applicable |
| M08 Output | Generated text corpus | – | – | not applicable |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Life-support sentences: slot lexicon, templates, neural expansion | Standard read corpus, of 292 classified prior (634 included) (pattern match 160) | [[4]](#ref-4) (2021): 50-word caregiving set, 1 participant, ECoG, with LM: median WER 25.6% (chance 92.1%) | behind |
| M12 Evaluation | Superiority asserted, no number | Recognition with speakers and runs | [[4]](#ref-4) (2021), reporting standard: 50 words, 1 participant, ECoG, with LM: WER 25.6% (95% CI 17.1–37.1) | not reported |
| M13 Device and cost | Life-support use case | – | – | not applicable |

## Where the claims outrun the evidence

- "Linguistic quality and high diversity" (Abstract, §4) are asserted, not measured; the authors concede the generated corpus "may not necessarily meet the requirements in some cases" (§3.2 step 7).
- The corpus has no size, no sample beyond seven example sentences (§3.3), no release and no stated language; Fig. 1 shows Chinese items with English glosses.
- EEG is called "the most promising" SSR input (§1), citing references 7–11: ultrasound and optical imaging, magnetic sensing, an EMG review, an oral interface and auditory-cortex recordings; EEG work appears only at references 12–13.
- The premise of no SSR text corpus (Abstract, §1) ignores the designed corpora of [[2]](#ref-2) and [[3]](#ref-3).

## What the field needs next

- M11: release needs-oriented prompt sets with lexicon size, sentence count, phonetic coverage and generation rule, as in [[3]](#ref-3) and [[8]](#ref-8).
- M11 and M12: record the same users on template-only, neural-only and hybrid sentence sets and compare recognition on held-out sentences, with chance and confidence intervals as in [[4]](#ref-4).

## Questions for the authors

- Which SSR experiment underlies §4: signal, participants, sessions, test sentences, metric?
- How many sentences do the seed and generated corpora hold, in which language, and will they be released?
- Who judged seed-corpus quality (§3.2 step 4), and how?
- How is diversity measured, and what ends step 7?

## Appendix: literature search

- M11, silent-speech-prompt-text-selection (new). Inclusion rule: non-acoustic speech recognition or decoding studies with any signal whose body text names silent, imagined, inner or lip-read speech, an automatic recognizer or decoder and a recognition or decoding metric, classified by how the prompted text was chosen (closed word or command set; standard read corpus; grammar or template sentences; a set for users' needs or AAC; everyday greeting phrases; automatic text generation; the last three with own use confirmed from the text); reviews, perception and clinical studies without an automatic recognizer, and studies without a metric excluded; a study counts under every design its body text names; versions count once; prior means first public before 2018-10, [concurrent] 2018-10 to 2019-10. Ledger: 234 unique studies slot-filled for M11; 1,689 unique studies pattern match on the ledger, plus 26 full-text-only folders. Included: 634 prior, 59 [concurrent], 92 date unresolved (unique studies); 292 prior studies have a design detected, 342 are unclassified. Prior designs (pattern match): standard read corpus 160, closed word or command set 128, grammar or template sentences 53, users' needs or AAC set 9 (including [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3)), everyday greeting phrases 7 (including [[9]](#ref-9)), automatic text generation 0; [concurrent]: needs or AAC set 2, greeting phrases 4, automatic text generation 0. The 26 full-text-only hits for generated prompt text are later work, reference-list entries or surveys. Behind check: four read priors state a needs- or application-oriented prompt set and score recognition on it; best comparable work [[3]](#ref-3). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9), [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4). Known-item recall 0.83 (6 seeds; the miss is the [later] seed [[4]](#ref-4)).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cao, D., Zhang, D., Chen, H. “A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method.” *Proceedings of the 2019 3rd International Conference on Natural Language Processing and Information Retrieval (NLPIR 2019)*, 2019, 30-33. doi:[10.1145/3342827.3342838](https://doi.org/10.1145/3342827.3342838). arXiv:[1905.01974](https://arxiv.org/abs/1905.01974). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method) [wiki: arxiv-1905.01974](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.01974/article.md)
2. <a id="ref-2"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). Prior; deciding prior for M11 (designed silent-speech corpus with common phrases and text messages, per-subset WER). [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
3. <a id="ref-3"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). Prior; best comparable work for M11 (2,500-word phoneme-balanced corpus from ALS message-bank sentences, 8 laryngectomy patients). [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
4. <a id="ref-4"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). State of the art for M11; reporting standard for M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
5. <a id="ref-5"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proceedings of the 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Prior; deciding prior for M11 (sixty daily-life and AAC phrases). [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
6. <a id="ref-6"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1(1). doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). Prior; deciding prior for M11 (five basic-needs words, EEG). [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; cited by the target as [7]; phonetically balanced prompt text. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
8. <a id="ref-8"></a>Wadkins, E. J. “A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface.” *Master of Engineering thesis, Massachusetts Institute of Technology*, 2019. <https://dspace.mit.edu/handle/1721.1/123121> Basic-needs vocabulary with generated sentences and held-out sentence test. [concurrent] [wiki: oa-W2992647453](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2992647453/article.md)
9. <a id="ref-9"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Prior; everyday greeting phrases (OuluVS2) in silent mode. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)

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
- [`components/M11/silent-speech-prompt-text-selection.csv`](../../components/M11/silent-speech-prompt-text-selection.csv): M11 topic "silent-speech-prompt-text-selection", every candidate paper with its decision (234 slot-filled, 1689 pattern match, usual design in 160, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote (M06) is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation (M12) is behind: no chance, spread or separate selection data.
- [Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts](../deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts/) (2019). Decoder (M06) standard: covariance input and CNN-LSTM-autoencoder hierarchy are the group's AAAI-19 design. Evaluation (M12) behind: no chance reference for the LOSO results.
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.
- [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/) (2019). M06 standard: deep CNN+LSTM hierarchy absent from 14 priors but unablated, on the baseline's covariance input. M12 behind: one validation split vs copied 10-fold baselines, no spread or chance.
- [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/) (2019). Dorsal hand-knob arrays (M05) are ahead: no prior speech decoder read them, two participants; the SVM (M06) and trial-level split (M12) are standard; overt-speech confounds untested.
- [Online classification of imagined speech using functional near-infrared spectroscopy signals](../online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals/) (2019). Ahead on M04: one online decoder separates covert yes, no and rest, unlike five earlier imagined-speech BCIs, at a binary-level information rate; feedback and evaluation standard.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
