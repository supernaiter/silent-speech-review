# A high-performance language neuroprosthesis using precentral gyrus activity
Zachery M. Fogg, Nicholas S. Card, Jeremy D. Yeaton, Carrina Iacobacci, Tiffany Brailow, Beatrice Lowman, Leigh R. Hochberg, David M. Brandman and Sergey D. Stavisky · arXiv, 2026 · [arXiv](https://arxiv.org/abs/2612.46087)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attempted utterances | Attempted speech in Card et al. |  | ● Standard (Attempted utterances.) |
| M02 Teacher signal | Sentence labels | Transcripts in Card et al. |  | ● Standard (Sentence labels.) |
| M03 Train / calibrate | Adaptation in live test unclear | – |  | ✕ Not reported (Adaptation in live test unclear.) |
| M04 Use-time act | Attempt a reply | Attempted speech in Card et al. |  | ● Standard (Attempt a reply.) |
| M05 Sensing | Precentral microelectrodes | Intracortical arrays in Card et al. |  | ● Standard (Precentral microelectrodes.) |
| M06 Decoding | Neural sentence embeddings | Sentence embeddings in Landau et al. |  | ✕ Not reported (Neural sentence embeddings.) |
| M07 Runtime aids | Generative language decoding | Language model in Card et al. |  | ● Standard (Generative language decoding.) |
| M08 Output | Displayed text | Text in Card et al. |  | ● Standard (Displayed text.) |
| M09 Confirmation | Meaning rating | User feedback in Card et al. |  | – Not applicable (Meaning rating.) |
| M10 Correction | No editing test | – |  | – Not applicable (No editing test.) |
| M11 Eval reference | Participant judgment | User feedback in Card et al. |  | ● Standard (Participant judgment.) |
| M12 Evaluation | Closed-loop scenarios | Executed evaluation label | 28 of 171 | ✕ Not reported (Participant feedback on meaning in a scenario task.) |
| M13 Hardware & limits | Deployment cost unclear | – |  | ✕ Not reported (Deployment cost unclear.) |

</details>

## Verdict

The 87% meaning score has no established rank at release or today because the earlier 92% home rating measures sentence correctness [[1]](#ref-1), [[2]](#ref-2). Can a decoder give someone different words for what they wanted to say? One speaker with ALS judged that 39 of 45 replies conveyed all or most of his meaning, with 62% of all replies conveying it fully [[1]](#ref-1). The advance is a live test in which the speaker could accept a paraphrase. He had intact language, so the study leaves open whether this approach helps someone with aphasia [[1]](#ref-1).

## Against the field, component by component

### M12 Who decides whether the message survived?

**Usual approach:** The home study asked the user to judge sentence correctness [[2]](#ref-2). Card and colleagues converted brain activity into probabilities for speech sounds every 80 ms and used a language model to turn them into words [[2]](#ref-2). In the new experiment the speaker judged meaning even when the wording changed [[1]](#ref-1). Consider a request to close a window. A reply asking someone to shut it could succeed under that rule.
**State of the art:** The 2026 home study [concurrent] documented more than 3,800 hours with a system supporting speech and cursor control [[2]](#ref-2). The participant rated 92% of sentences at least mostly correct [[2]](#ref-2). The home study provides a comparison for independent use. Neither study establishes how common these rating methods are. The new score comes from responses to scenarios written by researchers [[1]](#ref-1).

The decoder comparisons also involve different tasks. Landau and colleagues reconstructed text from a representation of sentence meaning using magnetoencephalography in one listener [concurrent] [[3]](#ref-3). The listener heard the sentence. Fogg and colleagues let the participant choose his reply. They mapped activity from 256 electrodes in the left precentral gyrus to a numerical representation of the sentence, then generated text from it [[1]](#ref-1).

What evidence puts meaning within reach of that encoder? The team withheld a test word along with words sharing its root or a similar sound sequence. Across 54 words, neural representations supported 76% accuracy on six categories against 19% by chance [[1]](#ref-1). The representations also distinguished words that sound alike, with an isolated repetition test covering ten pairs in 158 trials [[1]](#ref-1). These controls make a simple lookup of familiar sound sequences less plausible. A category still gives a reader far less information than a request.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted utterances | Attempted speech in Card et al. | – | standard |
| M02 Training-only supervision | Sentence labels | Transcripts in Card et al. | – | standard |
| M03 Training and adaptation | Adaptation in live test unclear | – | – | not reported |
| M04 Use-time action | Attempt a reply | Attempted speech in Card et al. | – | standard |
| M05 Sensors | Precentral microelectrodes | Intracortical arrays in Card et al. | – | standard |
| M06 Processing and decoding | Neural sentence embeddings | Sentence embeddings in Landau et al. | – | not reported |
| M07 Lexicon and LM | Generative language decoding | Language model in Card et al. | – | standard |
| M08 Output | Displayed text | Text in Card et al. | – | standard |
| M09 Confirmation | Meaning rating | User feedback in Card et al. | – | not applicable |
| M10 Correction | No editing test | – | – | not applicable |
| M11 Reference construction | Participant judgment | User feedback in Card et al. | – | standard |
| M12 Evaluation | Closed-loop scenarios | Executed evaluation label (28) | Independent use in Card et al. | not reported |
| M13 Device and cost | Deployment cost unclear | – | – | not reported |

## Where the claims outrun the evidence

Figure 1B reports 88% retrieval by picking the closest sentence representation among 122,074 candidate sentences from independent use [[1]](#ref-1). In retrieval the answer is on the list. In the live test the decoder has to compose a reply and the speaker judges it before seeing the speech decoder’s transcript [[1]](#ref-1).

The authors also report a mean BERTScore F1 of 0.76 against a permutation baseline of 0.25 for 33 trials where the participant rated the speech decoder correct [[1]](#ref-1). That selection gives the comparison a usable reference. It also leaves out the very cases where a second route to communication could be most valuable.

## What the field needs next

1. **M12** Show both decoders’ replies in random order without identifying the source. Report full and partial success separately, including trials where speech decoding fails.
2. **M11** Let participants with aphasia select an intended outcome from pictures before attempting a reply. Ask a listener to act on the generated text and compare the action with that choice.
3. **M03** Reserve unfamiliar topics and repeat the test months later without retraining.

## Questions for the authors

- When a reply earned partial credit, which changes would have led a listener to take the wrong action?
- How often did the generated reply preserve the request when the speech transcript was wrong?

## Appendix: literature search

### M12 neural-semantic-decoding

Inclusion rule: screen neural language decoding and brain-to-text studies, including perception and speech production. Exclude surveys and analyses without decoding. Separate listener reconstruction from speaker judgments of meaning.

The search covered 8,995 folders representing 7,388 unique studies. The evaluation slot was filled for 6,960 studies. A broad pattern match returned 172 unique candidates. Of 171 with evaluation data in the tally, 28 carried an executed evaluation label. This label spans tasks and gives no count of intended meaning tests. The comparisons here use home communication [[2]](#ref-2) and heard speech [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fogg, Z. M., Card, N. S., Yeaton, J. D., Iacobacci, C., Brailow, T., Lowman, B., et al. “A high-performance language neuroprosthesis using precentral gyrus activity.” 2026. arXiv:[2612.46087](https://arxiv.org/abs/2612.46087).
2. <a id="ref-2"></a>Card, N. S., Singer-Clark, T., Peracha, H., Iacobacci, C., Hou, X., Wairagkar, M., et al. “Long-term independent use of an intracortical brain–computer interface for speech and cursor control.” *Nature Medicine*, 2026, 32, 2504–2510. doi:[10.1038/s41591-026-04414-6](https://doi.org/10.1038/s41591-026-04414-6). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/long-term-independent-use-of-an-intracortical-brain-computer-interface-for-speech-and-cursor-control)
3. <a id="ref-3"></a>Landau, G. D., Jayalath, D., Parker Jones, O. “The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding.” 2026. arXiv:[2609.10296](https://arxiv.org/abs/2609.10296). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/the-semantic-bottleneck-leveraging-semantic-representations-for-non-invasive-speech-decoding)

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
- [`components/M12/neural-semantic-decoding.csv`](../../components/M12/neural-semantic-decoding.csv): M12 topic "neural-semantic-decoding", every candidate paper with its decision (6960 slot-filled, 172 pattern match, usual design in 28, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [Adapting Pretrained ASR Models for Brain-to-Text Decoding](../adapting-pretrained-asr-models-for-brain-to-text-decoding/) (2026). Reusing the neural signal to rank sentences reduces word error even with an ensemble. A shuffled-trial control would show how much of that gain requires the correct recording.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
