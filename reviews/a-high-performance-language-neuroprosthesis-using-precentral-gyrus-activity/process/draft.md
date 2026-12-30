# A high-performance language neuroprosthesis using precentral gyrus activity
Zachery M. Fogg, Nicholas S. Card, Jeremy D. Yeaton, Carrina Iacobacci, Tiffany Brailow, Beatrice Lowman, Leigh R. Hochberg, David M. Brandman and Sergey D. Stavisky · arXiv, 2026 · [arXiv](https://arxiv.org/abs/2612.46087)

## Verdict

At release and today, the 87% meaning score for generated replies and the earlier 92% sentence correctness rating at home do not rank the two decoders because the speaker judged different things [[1]](#ref-1), [[2]](#ref-2). Can a decoder give someone different words for what they wanted to say? One speaker with ALS judged that 39 of 45 replies conveyed all or most of his meaning, with 62% of all replies conveying it fully [[1]](#ref-1). The advance is a live test in which the speaker could accept a paraphrase. He had intact language, so the study leaves open whether this approach helps someone with aphasia [[1]](#ref-1).

## Against the field, component by component

### M12 Who decides whether the message survived?

**Usual approach:** Card and colleagues converted brain activity into probabilities for speech sounds every 80 ms and used a language model to turn them into words [[2]](#ref-2). In the new experiment the same speaker judged meaning even when the wording changed [[1]](#ref-1). Consider a request to close a window. A reply asking someone to shut it could succeed under that rule.
**State of the art:** The 2026 home study [concurrent] documented more than 3,800 hours with a system supporting speech and cursor control. In that concurrent study the participant rated 92% of sentences at least mostly correct [[2]](#ref-2). That experience makes the earlier system a useful comparison for independent use. The new score comes from responses to scenarios written by researchers [[1]](#ref-1).

A second comparison helps isolate the change. Landau and colleagues reconstructed text from a representation of sentence meaning using magnetoencephalography in one listener [concurrent] [[3]](#ref-3). The listener heard the sentence. Fogg and colleagues let the participant choose his reply. They mapped activity from 256 electrodes in the left precentral gyrus to a numerical representation of the sentence, then generated text from it [[1]](#ref-1).

What evidence puts meaning within reach of that encoder? The team withheld a test word along with words sharing its root or a similar sound sequence. Across 54 words, neural representations supported 76% accuracy on six categories against 19% by chance [[1]](#ref-1). The representations also distinguished words that sound alike, with an isolated repetition test covering ten pairs in 158 trials [[1]](#ref-1). These controls make a simple lookup of familiar sound sequences less plausible. A category still gives a reader far less information than a request.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted utterances | Attempted speech in Card et al. | – | standard |
| M02 Training-only supervision | Sentence labels | Transcripts in Card et al. | – | standard |
| M03 Training and adaptation | Adaptation in live test unclear | – | – | not reported |
| M04 Use-time action | Attempt a reply | Attempted speech in Card et al. | – | standard |
| M05 Sensors | Precentral microelectrodes | Intracortical arrays in Card et al. | – | standard |
| M06 Processing and decoding | Neural sentence embeddings | Sentence embeddings in Landau et al. | – | standard |
| M07 Lexicon and LM | Generative language decoding | Language model in Card et al. | – | standard |
| M08 Output | Displayed text | Text in Card et al. | – | standard |
| M09 Confirmation | Meaning rating | User feedback in Card et al. | – | not applicable |
| M10 Correction | No editing test | – | – | not applicable |
| M11 Reference construction | Participant judgment | User feedback in Card et al. | – | standard |
| M12 Evaluation | Closed-loop scenarios | Executed evaluation label (28) | Independent use in Card et al. | standard |
| M13 Device and cost | Deployment cost unclear | – | – | not reported |

## Where the claims outrun the evidence

Figure 1B reports 88% retrieval among 122,074 candidate sentences from independent use [[1]](#ref-1). In retrieval the answer is on the list. In the live test the decoder has to compose a reply and the speaker judges it before seeing the speech decoder’s transcript [[1]](#ref-1).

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

Numbered by first citation. BibTeX in the same order and keys: [a-high-performance-language-neuroprosthesis-using-precentral-gyrus-activity.bib](a-high-performance-language-neuroprosthesis-using-precentral-gyrus-activity.bib).

1. <a id="ref-1"></a>Fogg, Z. M., Card, N. S., Yeaton, J. D., Iacobacci, C., Brailow, T., Lowman, B., et al. “A high-performance language neuroprosthesis using precentral gyrus activity.” 2026. arXiv:[2612.46087](https://arxiv.org/abs/2612.46087).
2. <a id="ref-2"></a>Card, N. S., Singer-Clark, T., Peracha, H., Iacobacci, C., Hou, X., Wairagkar, M., et al. “Long-term independent use of an intracortical brain–computer interface for speech and cursor control.” *Nature Medicine*, 2026, 32, 2504–2510. doi:[10.1038/s41591-026-04414-6](https://doi.org/10.1038/s41591-026-04414-6). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/long-term-independent-use-of-an-intracortical-brain-computer-interface-for-speech-and-cursor-control)
3. <a id="ref-3"></a>Landau, G. D., Jayalath, D., Parker Jones, O. “The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding.” 2026. arXiv:[2609.10296](https://arxiv.org/abs/2609.10296). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/the-semantic-bottleneck-leveraging-semantic-representations-for-non-invasive-speech-decoding)
