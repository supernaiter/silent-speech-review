# Adapting Pretrained ASR Models for Brain-to-Text Decoding
Joseph T. Costello, Prateeksunder C. Pinchi and Matthew S. Willsey · arXiv, 2026 · [arXiv:2612.37829](https://arxiv.org/abs/2612.37829)

## Verdict

At publication and today, the clearest advantage is internal: on T15, using the neural recording again to score candidate sentences cuts word error from 7.1% to 5.4% [[1]](#ref-1). The 3.606% test result from MAS-BIT belongs to a different evaluation and cannot rank that gain [[2]](#ref-2). Earlier systems already generated text directly from cortical activity [[3]](#ref-3), [[4]](#ref-4). The more useful question is whether a decoder can recover information that a cascade loses when it reduces a recording to a list of possible sentences. The result makes a case for retaining the signal through the final decision, though it leaves the contribution of trial-specific evidence unresolved.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** Seven of ten earlier benchmark studies trained an encoder from scratch on neural data and used phoneme CTC with an external language model. Costello and colleagues instead adapt a speech recognizer to neural inputs [[1]](#ref-1).
**State of the art:** BrainWhisperer already combined a pretrained speech recognizer with direct generation in 2026 [[3]](#ref-3). BIT took another route through pretrained neural representations [[4]](#ref-4). The relevant distinction is what the new training signals buy on the same test.

With 90% of the training split, direct decoding yields 6.7% word error for T15 and 13.5% for T12 against 7.1% and 17.6% for the cascade [[1]](#ref-1). The larger separation occurs for T12, where both systems make more errors. The models were trained separately for each participant [[1]](#ref-1). This comparison shows that the direction of the difference survives a change of speaker and training set. It says little about how much calibration a new user could avoid.

### M07 Lexicon and language model

**Usual approach:** In a historical sample of eleven benchmark studies, five merged outputs from multiple decoders with a generative language model. Here a scorer can consult the recording while evaluating individual hypotheses [[1]](#ref-1).
**State of the art:** In 2026 MAS-BIT reported 3.606% word error on the 2025 benchmark test without external language-model rescoring [[2]](#ref-2). That result makes a separate scorer optional for competitive performance. It does not answer how much a fixed cascade gains by adding one.

The decisive control changes the strength of the initial list. Even with five decoders supplying candidates, neural rescoring brings word error from 5.2% to 4.2%. Combining scores brings it to 3.8% [[1]](#ref-1). A candidate that better fits the recording can displace one that reads more naturally. That explanation predicts a cost when the scorer receives a different trial from the same person.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech | – | – | standard |
| M02 Training-only supervision | Synthetic speech word embeddings and phoneme labels at training | – | – | standard |
| M03 Training and adaptation | Participant-specific fine-tuning of pretrained ASR | – | – | standard |
| M04 Use-time action | Attempted speech from intracortical features | – | – | standard |
| M05 Sensors | Intracortical arrays | – | – | standard |
| M06 Processing and decoding | Linear patch embedding, pretrained encoder and text decoder | Neural encoder from scratch with phoneme CTC and external language model (7) | MAS-BIT on separate test [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Beam search with optional CTC and neural-conditioned rescoring | Generative merging of decoder outputs (5) | MAS-BIT on separate test [[2]](#ref-2) | standard |
| M08 Output | Text tokens and candidate sentences | – | – | standard |
| M09 Confirmation | No user confirmation evaluated | – | – | not applicable |
| M10 Correction | No interactive correction evaluated | – | – | not applicable |
| M11 Reference construction | Prompted sentence transcripts; held-out trials | – | – | standard |
| M12 Evaluation | WER, sentence accuracy and word perplexity; one example scaling split | – | – | standard |
| M13 Device and cost | Intracortical arrays; compute and deployment not established | – | – | standard |

## Where the claims outrun the evidence

The tuned result of 5.08% on validation and 5.67% on test for T15 comes from a different training regime [[1]](#ref-1). The training fraction rises from 90% to 100% and the input window changes from fourteen bins to four [[1]](#ref-1). Reading the tuned result as a window ablation would credit the shorter window with a gain that access to more trials could also explain.

The candidate list puts a ceiling on what selection can fix. With up to 100 alternatives per trial, the difference between the best available transcript and the selected transcript matters as much as list size [[1]](#ref-1). When every candidate misses the same word, better ranking cannot restore it.

## What the field needs next

- M06. Cross the two input windows with both training fractions. Keep the evaluation trials and search budget fixed and report paired errors for each speaker.
- M07. Freeze the candidate lists and compare text alone, the correct recording and a length-matched recording from another trial. Report the lowest attainable word error on each list alongside the selected score.

## Questions for the authors

How often does neural rescoring rescue an uncommon word when the text scorer prefers a more frequent one? How often does it reverse a correct choice?

## Appendix: literature search

### pretrained-speech-model-in-brain-to-text-benchmark-decoder

Inclusion rule: intracortical attempted-speech sentence decoding on T12 or T15. Among 7,345 slot-filled studies, 19 were pattern matches. Seven of ten historical comparisons used neural training from scratch with phoneme CTC and an external language model. Historical known-item recall was 0.36. Full texts: [[1]](#ref-1), [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2).

### brain-to-text-n-best-rescoring-model

Inclusion rule: sentence text output on the same benchmark, excluding synthesis and cursor control. Of 119 slot-filled studies, 19 were pattern matches. Five of eleven historical studies merged decoder outputs. Historical known-item recall was 0.88. Full texts: [[1]](#ref-1), [[4]](#ref-4), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [adapting-pretrained-asr-models-for-brain-to-text-decoding.bib](adapting-pretrained-asr-models-for-brain-to-text-decoding.bib).

1. <a id="ref-1"></a>Costello, J. T., Pinchi, P. C., Willsey, M. S. “Adapting Pretrained ASR Models for Brain-to-Text Decoding.” *arXiv*, 2026. arXiv:[2612.37829](https://arxiv.org/abs/2612.37829).
2. <a id="ref-2"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A Multi-Agent System for End-to-End BraIn-to-Text Decoding.” *arXiv*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
3. <a id="ref-3"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding.” *arXiv*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding)
4. <a id="ref-4"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *ICLR*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding)
