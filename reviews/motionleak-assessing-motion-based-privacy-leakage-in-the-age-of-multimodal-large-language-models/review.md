# MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models
Haojie Wu and Tianshuo Cong · arXiv, 2026 · [arXiv:2612.35017](https://arxiv.org/abs/2612.35017)

## Verdict

At publication and today, Auto-AVSR offers no direct ranking for MotionLeak’s result of zero exact transcripts across three systems on twenty messages per silent view [[1]](#ref-1), [[2]](#ref-2). The strongest distinction from trained lipreading concerns what a general-purpose system can recover without examples or an answer list. Auto-AVSR reported 19.1% word error on LRS3 with visual input alone [[2]](#ref-2). MotionLeak tests a different question by giving the same messages to general-purpose systems at two camera distances [[1]](#ref-1). The paired views make the negative result more informative, but the experiment leaves open whether the small amount of text overlap comes from seeing articulation at all.

## Against the field, component by component

### M12 Evaluation

**Usual approach:** Five of seven earlier multilingual lipreading studies in a historical comparison reported neither variation across runs nor a confidence interval. That sample describes reporting in multilingual recognition. For this privacy test the consequential uncertainty concerns the messages themselves.
**State of the art:** The two studies lack a common test. In 2023 Auto-AVSR reached 14.6% visual-only word error on LRS2 after training and pretraining on 3,448 hours [[2]](#ref-2). Its error rate gives partial credit for getting individual words right. A single wrong word can erase an entire success under exact matching. Comparing those percentages directly would confuse a change in scoring with a change in ability.

The most useful comparison is within the system that produced any overlap. Its mean similarity reached 2.74% in the near view and 1.58% in the far view [[1]](#ref-1). The authors report that at each distance only four of the twenty messages had a nonzero score, with three messages in common [[1]](#ref-1). Moving closer left the count of messages with any overlap unchanged. All three systems fell below the paper’s 70% similarity threshold for partial disclosure on every trial in both views [[1]](#ref-1). The means alone are a poor basis for deciding whether distance protects a speaker.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | – | – | – | not applicable |
| M02 Training-only supervision | – | – | – | not applicable |
| M03 Training and adaptation | – | – | – | not applicable |
| M04 Use-time action | Two readings | – | – | standard |
| M05 Sensors | Silent video | – | – | standard |
| M06 Processing and decoding | General-purpose transcription | – | – | standard |
| M07 Lexicon and LM | – | – | – | not applicable |
| M08 Output | Message text | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Reference text | – | – | standard |
| M12 Evaluation | Paired views of the same messages | no run spread and no confidence interval reported (5) | No matched external ranking | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

A zero on exact recovery is persuasive evidence about these recordings. It gives much less guidance about other speakers. Five people divided the messages among themselves [[1]](#ref-1). Each message therefore carries the speaking habits of just one person. A difficult sentence and a difficult speaker can produce the same pattern of failures. Repeating the sentence at a different distance preserves that ambiguity.

The near view covers the lower face at about 20 cm. The far view covers the upper body at 2–3 m [[1]](#ref-1). Framing changes with distance. The recordings also come from separate readings [[1]](#ref-1). Even a reliable difference would leave changes in articulation and the size of the visible mouth as competing explanations.

The scoring unit changes with language. A Chinese character and an English word each count as one unit [[1]](#ref-1). In a collection that includes mixed-language messages, incidental overlap needs a baseline. A plausible phrase could earn credit by chance.

## What the field needs next

- M12. Pair each output with other messages of similar length in the same language. Compare the observed similarity against that distribution within each speaker. Where no suitable alternatives exist, collect additional matched readings. Test visual dependence separately by freezing the mouth region.
- M12. The authors propose broader sampling of participants and camera angles [[1]](#ref-1). Record both views simultaneously and have several speakers read each message. Report paired differences by speaker and message, including uncertainty for both sources of variation.

## Questions for the authors

Which units survived at both distances for the messages with repeat overlap? How often did those units appear in unrelated messages?

## Appendix: literature search

### multilingual-lipreading-run-spread-and-baselines

Inclusion rule: video-to-text lipreading in multiple languages or with transfer between languages. Of 6,960 slot-filled studies, nine were pattern matches. The historical classification covered seven prior studies. Five reported neither run spread nor a confidence interval. Full texts for this comparison: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, H., Cong, T. “MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models.” *arXiv*, 2026. arXiv:[2612.35017](https://arxiv.org/abs/2612.35017).
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *arXiv*, 2023. arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels)
