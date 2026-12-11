# Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation

Michael Wand, Tanja Schultz. Interspeech 2014, pp. 1189-1193, 2014. [doi:10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audible read sentences | Audible read sentences |  | ● Standard (Unchanged from the group recognizer.) |
| M02 Teacher signal | Audio-derived alignments | Audio-derived alignments |  | ● Standard (Bootstrapping only; recognition and adaptation on EMG.) |
| M03 Train / calibrate | Confidence-weighted unsupervised MLLR, 40 sentences | Within one recording, of 24 classified priors | 15 of 24 | ● Standard (Standard, not ahead: unlabelled re-attached-session adaptation in Maier-Hein et al. 2005; weighting not ablated.) |
| M04 Use-time act | Audible read speech | One speaking mode |  | ● Standard (Silent speech not covered (Sec. 3); no unscripted use.) |
| M05 Sensing | 5 of 6 EMG channels, 600 Hz | EMG-UKA electrode layout |  | ● Standard (Unchanged.) |
| M06 Decoding | TD features, LDA, BDPF HMM | Group recognizer |  | ● Standard (Unchanged.) |
| M07 Runtime aids | 108 or 2,102 words; Spec list for adaptation | Trigram LM over test words, of 12 classified | 10 of 12 | ● Standard (No word out of vocabulary in any list.) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompts | Read prompts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Mean WER, 48 sessions, 2 speakers | Offline WER on BASE |  | ● Standard (Same 10 test sentences in every session (Sec. 3); one speaker supplies 32 of 48.) |
| M13 Hardware & limits | Portable recorder, offline | Portable or wired recorder, offline |  | ● Standard (No latency or live use reported.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes session adaptation (M03), and the change is standard: the same group had adapted to re-attached, silently mouthed sessions without labels on ten digits [[2]](#ref-2) (Sec. 4.2 there); new here are decoded transcripts with lattice confidence weights (Sec. 5). The gain holds, 13.5% and 13.7% relative WER reduction over 48 target sessions with paired tests (Sec. 6), but the credit given to the confidence measure is untested, as no run drops the weights (Secs. 5-6). "Without using any transcribed data" (Sec. 6) still leans on the corpus text: the authors name the Spec-list constraint and rerun with the 2,102-word list, but that list holds every adaptation and test word (Secs. 4, 6; M07, standard). With the same 7-session, 280-utterance recipe on an enlarged 48-session set (Sec. 3) and 24 rather than 32 LDA dimensions, the WERs exceed the group's 2011 figures [[3]](#ref-3), a gap the paper does not discuss. Real-life use is not tested: read, audible sentences, scored offline (Secs. 3-4).

## Against the field, component by component

### M03 Training and adaptation: unlabelled session adaptation

**Usual approach:** Of 32 earlier sEMG speech decoders (24 classified; Appendix), 15 train and test within one recording, such as [[4]](#ref-4), [[5]](#ref-5); 3 test a held-out re-attached session and 2 of them adapt, with unsupervised and supervised feature-space transforms on ten silently mouthed digits [[2]](#ref-2) or supervised MLLR on sentences [[3]](#ref-3). The paper uses confidence-weighted hypotheses instead (Sec. 5).

**State of the art:** Domain-adversarial DNN training without target transcripts cuts WER 4.7% relative on 24 held-out EMG-UKA sessions (29.9% to 28.5%; 17.0% on 24 development sessions) from six sources [[6]](#ref-6) [later] (2018), against 13.5% relative here from seven; its lower absolute WER comes mostly from the DNN frontend (M06), and its authors report that the effect "varies drastically" across session combinations (Sec. 6 there).

The deciding prior adapted without labels on silently mouthed sessions, including a variant updated after each hypothesis, and found supervised and unsupervised adaptation equal (Sec. 4.2 there); here supervised MLLR wins clearly (21.3% against 30.2%, Sec. 6). The paper cites [[2]](#ref-2) only for session degradation and electrode layout (Secs. 1, 3). Unsupervised adaptation recovers 4.7 of the 13.6 points supervised MLLR gains at 7 sessions<!--calc-->. Verdict: standard, not ahead: 2 of 24 classified priors adapt to a re-attached session, one of them without labels [[2]](#ref-2) (Appendix), and the added confidence weighting is not ablated.

### M07 Lexicon: word lists for adaptation and test decoding

**Usual approach:** 10 of 12 earlier WER-scored sEMG recognizers (Appendix), all from this group, use a trigram Broadcast News LM over the 101 or 108 test-sentence words [[4]](#ref-4), [[5]](#ref-5); 1 of these 10 also decodes with the 2,102-word corpus list [[3]](#ref-3). The paper keeps both and decodes adaptation data with the 259-311 words of the adaptation sentences (Spec) or the 2,102-word list (Sec. 4).

**State of the art:** On the 2,102-word list, 7-session systems give 67.1% before and 61.1% after adaptation here, against 50.48% session-independent in 2011 [[3]](#ref-3); LLM rescoring reaches 3.7% WER on one speaker's audible EMG with an open vocabulary [[7]](#ref-7) [later] (2024), on a different corpus, so no gap is drawn.

With 2,102-word adaptation decoding, 7-session test WER moves from 30.2% to 31.0% and adaptation-data WER from 44.4% to 53.0% (Sec. 6). That list "covers the entire EMG-UKA corpus" (Sec. 4), so no word is out of vocabulary. Verdict: standard: the lineage default (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read sentences | Audible read sentences | – | standard |
| M02 Training-only supervision | Audio-derived alignments | Audio-derived alignments | – | standard |
| M03 Training and adaptation | Confidence-weighted unsupervised MLLR, 40 sentences | Within one recording, of 24 classified priors (confirmed 15) | [[6]](#ref-6) (2018): 4.7% relative, 28.5% WER, no target transcripts | standard |
| M04 Use-time action | Audible read speech | One speaking mode | – | standard |
| M05 Sensors | 5 of 6 EMG channels, 600 Hz | EMG-UKA electrode layout | – | standard |
| M06 Processing and decoding | TD features, LDA, BDPF HMM | Group recognizer | – | standard |
| M07 Lexicon and LM | 108 or 2,102 words; Spec list for adaptation | Trigram LM over test words, of 12 classified (confirmed 10) | [[7]](#ref-7) (2024): 3.7% WER, audible EMG, open vocabulary | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read prompts | Read prompts | – | standard |
| M12 Evaluation | Mean WER, 48 sessions, 2 speakers | Offline WER on BASE | – | standard |
| M13 Device and cost | Portable recorder, offline | Portable or wired recorder, offline | – | standard |

## Where the claims outrun the evidence

- "convincing evidence for the robustness of the confidence computation" (Sec. 6) rests on two weighted runs; no unweighted or thresholded unsupervised MLLR is reported (Secs. 5-6), while the authors themselves tie part of the gap to supervised MLLR to weighting using around 25% fewer frames (Sec. 6).
- At 23.3% the 15-session system "comes quite close" to the session-dependent 20.5% "without using any transcribed data from the target session at all" (Sec. 6), yet its adaptation list was taken from the adaptation sentences (Sec. 4); the authors name this constraint (Sec. 6).
- The paper presents itself as extending [[3]](#ref-3) without comparing WERs (Sec. 1); at the shared 7-session recipe its session-independent (34.9% against 21.93%) and supervised (21.3% against 15.66%) WERs are higher, on an enlarged session set (Sec. 3).
- Data "accruable during normal use" (Abstract) are 40 read audible sentences per session (Secs. 3, 6); the authors state that their corpus subset lacks silent recordings (Sec. 3) and that their sessions are too small to test more adaptation data (Sec. 6).
- As the authors state, the BASE set is identical across all sessions (Sec. 3); one speaker supplies 32 of 48 sessions.

## What the field needs next

- M03: unweighted, thresholded and lattice-weighted unsupervised MLLR on the same blocks, against domain-adversarial training [[6]](#ref-6).
- M07: adaptation decoding with a list excluding the session's words.
- M04: adaptation from unscripted silent speech.
- M12: per-speaker results, test sentences varying by session.

## Questions for the authors

- What are the pairing unit and sample count of the t-tests (Sec. 6)?
- What are the 15-session WERs with 2,102-word adaptation decoding (Fig. 5)?
- Which change, the added sessions, the LDA dimension or lattice rescoring (used in [[3]](#ref-3)), moves the 7-session WER from 21.93% to 34.9%?

## Appendix: literature search

- M03, topic emg-cross-session-recalibration (published table, appended). Table inclusion rule: surface-EMG speech or silent-speech decoders tested on a recording session or day not used for training (electrodes re-attached), classified by how the session shift is handled: no recalibration, supervised fine-tuning or retraining on new-session data, or unsupervised or feature-level adaptation; same-session random splits, cross-speaker transfer without a session test, non-EMG sensors and reviews excluded; versions once. Counts, all years: 1,526 slot-filled M03 (unique studies); 41 term search (unique studies), of which 11 mention unsupervised or feature-space adaptation (mention count, target included). Inclusion rule at the target's time (first public 2014-09; prior before 2014-03; [concurrent] 2014-03 to 2015-03): all surface-EMG speech decoders, classified by session handling; reviews and non-decoders excluded; versions merged; same-group papers counted as separate designs. 32 unique decoders, 24 classified and 8 unresolved (6 cited by the target, 2 cited by Maier-Hein et al. 2005, session design not given): within one recording 15, split not by session 4, pooled multi-session random split 2, held-out session with test-session tokens in training 1, held-out re-attached session with adaptation 2. Of the 3 that test on a held-out re-attached session, 2 adapt and 1 without labels. Concurrent (4): Wand, Janke and Schultz 2014 (EMG-UKA corpus, target ref. 19), Deng et al. 2014, Telaar et al. 2014, Freitas et al. 2014 (target ref. 15). Read for the verdict: [[2]](#ref-2), [[3]](#ref-3) (priors), [[6]](#ref-6) (state of the art). Known-item recall of the published table: 1.0.
- M07, topic emg-recognition-grammar-and-language-model (published table, appended). Inclusion rule: surface-EMG decoders scored with WER or CER, classified by the use-time linguistic constraint their text names (grammar, n-gram LM, neural or large LM, none); versions once; acoustic-only ASR excluded. Counts, all years: 119 slot-filled M07 (unique studies, sparse slot); 64 term search (unique studies), n-gram LM named in 21 (term search, mention count). Population at the target's time: the 12 classified WER-scored members of the M03 population, because a word list applies only to word-sequence recognizers; unresolved M03 members not counted; same cutoff and signal boundary as M03. Trigram BN LM over a word list 10, test-word list with no model named 1, isolated-word classification 1; 1 of the 10 also uses a list beyond the test words. Read: [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3) (priors), [[7]](#ref-7) (state of the art). Known-item recall of the published table: 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
4. <a id="ref-4"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006*, 2006, 573-576. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
5. <a id="ref-5"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). [wiki: isca-janke10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10_interspeech/article.md) [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md) [wiki: isca-janke10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10/article.md)
6. <a id="ref-6"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). [later] [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
7. <a id="ref-7"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)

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
- [`components/M03/emg-cross-session-recalibration.csv`](../../components/M03/emg-cross-session-recalibration.csv): M03 topic "emg-cross-session-recalibration", every candidate paper with its decision (1526 slot-filled, 41 pattern match, usual design in 11, 3 read in full)
- [`components/M07/emg-recognition-grammar-and-language-model.csv`](../../components/M07/emg-recognition-grammar-and-language-model.csv): M07 topic "emg-recognition-grammar-and-language-model", every candidate paper with its decision (119 slot-filled, 64 pattern match, usual design in 21, 2 read in full)


## More reviews in Surface EMG

- [Enhancing Multimodal Silent Speech Interfaces with Feature Selection](../enhancing-multimodal-silent-speech-interfaces-with-feature-selection/) (2014). Four-sensor digit recognition at 34.3% error, below earlier mouthed-word EMG recognizers; feature selection helps only the video stream, and no reported fusion beats the best single stream.
- [Towards a Practical Silent Speech Recognition System](../towards-a-practical-silent-speech-recognition-system/) (2014). Window and sensor-subset changes are standard; per-speaker window gain conflicts with Table 2; one session per speaker (evaluation, behind); no stated LM.
- [Deep Neural Network Frontend for Continuous EMG-based Speech Recognition](../deep-neural-network-frontend-for-continuous-emg-based-speech-recognition/) (2016). Level with the best earlier EMG-UKA recognizer on held-out sessions (23.8% vs about 23.3% WER). First neural acoustic model for EMG word recognition; baseline weaker than the group 2014 one.
- [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/) (2017). Only new mapping work is a BLSTM and a 4-way ranking, standard; direct route unchanged; no silent test or listener transcription, behind; identity/mood retention unmeasured.
- [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/) (2017). Tests seven laryngectomees where 0 of 35 earlier laryngectomy-motivated decoders did (evaluation, ahead); subset search standard; 10.3% WER rests on a test-sentence grammar (language model, behind).
- [AlterEgo: A Personalized Wearable Silent Speech Interface](../alterego-a-personalized-wearable-silent-speech-interface/) (2018). Wearable headset that recognizes silently articulated words from face and jaw neuromuscular signals and answers through bone-conduction audio; abstract reports 92% median word accuracy in user studies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
