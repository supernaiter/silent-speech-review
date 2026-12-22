# Low-Rank Recurrent Spiking Encoder for Implantable Speech Brain-Computer Interfaces
Eunyeong Ko, Ha-Na Jo and Seung-Han Kim · arXiv, 2026 · [arXiv:2612.21597](https://arxiv.org/abs/2612.21597)

## Verdict

At publication and today, the strongest matched result is an internal reversal on T15 validation data. With three-bit weights the spiking encoder beats the compact gated recurrent unit (GRU) on phoneme error, 18.78% versus 19.35%, after trailing 17.70% to 15.24% at full precision [[1]](#ref-1). An external implant ranking remains open because the energy model uses 32-bit operations [[1]](#ref-1). The useful design question is where to spend scarce bits. Holding the input rank fixed and quantizing different parts of the network points to the recurrent layers as the place to test higher precision first [[1]](#ref-1).

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** Three studies in the broader spiking comparison used visual or audiovisual speech, including Liu and colleagues [[2]](#ref-2). In intracortical speech, BrainWhisperer uses low-rank corrections to handle day-to-day change [[3]](#ref-3). Ko and colleagues compress the input patch itself [[1]](#ref-1).
**State of the art:** The concurrent 2026 delayed spiking encoder reports a T15 phoneme error rate of 0.1235 across rotating within-session folds [[4]](#ref-4). That protocol cannot rank a decoder on the fixed validation partition used here [[1]](#ref-1).

The ingredients are standard. The revealing comparison is between the compact GRU and the spiking model that share a rank-128 projection [[1]](#ref-1). Quantizing the layers after that projection accounts for 3.8 of the GRU's 4.1 points of extra phoneme error and 0.8 of the spiking model's 1.1 points [[1]](#ref-1). The shared compression step is a poor explanation for the difference.

All three seeds favor the spiking model at three bits on phoneme error [[1]](#ref-1). The order survives language-model rescoring, with word error of 11.23% versus 12.31% [[1]](#ref-1). The initial reversal precedes language-model rescoring.

### M13 Device and cost

**Usual approach:** Of 64 studies screened for inference or adaptation cost, 22 reported memory or operation counts. Liu and colleagues explicitly put memory access outside their audiovisual energy estimate [[2]](#ref-2). The same boundary matters here [[1]](#ref-1).
**State of the art:** In 2024 Card and colleagues demonstrated online intracortical speech decoding [[5]](#ref-5). The present comparison still lacks a measured energy cost for producing a word on an implant [[1]](#ref-1).

The standard arithmetic estimate changes meaning with the reference. At full precision the large GRU costs an estimated 149.5 microjoules per frame and yields 7.13% word error [[1]](#ref-1). Against the compact GRU the proposed encoder costs more, 6.5 versus 5.6 microjoules, and makes more word errors, 10.11% versus 9.19% [[1]](#ref-1). The case for choosing spikes appears at the precision where those energy figures cease to describe the computation.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech | – | – | standard |
| M02 Training-only supervision | Phoneme targets | – | – | standard |
| M03 Training and adaptation | Day-specific input map | – | – | standard |
| M04 Use-time action | Offline replay | – | – | standard |
| M05 Sensors | Intracortical arrays | – | – | standard |
| M06 Processing and decoding | Factored input and recurrent spikes | Visual or audiovisual spiking systems (3) | Compact GRU wins at full precision [[1]](#ref-1) | standard |
| M07 Lexicon and LM | Trigram and rescoring | – | – | standard |
| M08 Output | Phonemes and words | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Benchmark transcripts | – | – | standard |
| M12 Evaluation | Validation partition | – | – | standard |
| M13 Device and cost | Operation counts per frame | Memory or operation counts (22) | No matched on-device ranking | standard |

## Where the claims outrun the evidence

Section III-D separates the cost estimate from quantized accuracy and excludes data movement and leakage [[1]](#ref-1). Pairing the three-bit accuracy with the full-precision energy estimate would give a fictitious operating point. States retain eight bits, and the day-specific layer remains at full precision [[1]](#ref-1).

The validation partition also guided the choice of rank and recurrence [[1]](#ref-1). Agreement across seeds addresses training variability on those sentences. It leaves open whether the ordering survives a new recording session.

## What the field needs next

- M06. Keep the projection at three bits and restore precision selectively to the GRU gates and recurrent state updates. Test the frozen designs on later sessions.
- M13. Run both compact encoders on the same hardware at matched output cadence. Record memory traffic, leakage and end-to-end energy per correctly decoded word alongside error rates.

## Questions for the authors

At what recurrent weight precision does the compact GRU regain its lead? How much energy does the shared input layer consume once memory transfers are included?

## Appendix: literature search

### spiking-neural-network-decoder

Inclusion rule: spiking encoders or classifiers for speech, language or neural signals, excluding sensing alone and Siamese networks. Of 7,345 slot-filled studies, 29 were pattern matches. Three prior studies addressed visual or audiovisual speech. Full-text comparisons: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[1]](#ref-1).

### use-time-adaptation-cost

Inclusion rule: inference or online adaptation costs in speech or neural decoding. Of 6,075 slot-filled studies, 64 were pattern matches and 22 reported memory or operation counts. Full texts for the cost boundary and online comparison: [[2]](#ref-2), [[5]](#ref-5), [[1]](#ref-1).

## References

Numbered by first citation. BibTeX in the same order and keys: [low-rank-recurrent-spiking-encoder-for-implantable-speech-brain-computer-interfaces.bib](low-rank-recurrent-spiking-encoder-for-implantable-speech-brain-computer-interfaces.bib).

1. <a id="ref-1"></a>Ko, E., Jo, H., Kim, S. “Low-Rank Recurrent Spiking Encoder for Implantable Speech Brain-Computer Interfaces.” *arXiv*, 2026. arXiv:[2612.21597](https://arxiv.org/abs/2612.21597).
2. <a id="ref-2"></a>Liu, Q., Wang, J., Wang, Y., Yang, X., Pan, G., Li, H. “Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition.” *arXiv*, 2024. arXiv:[2408.16564](https://arxiv.org/abs/2408.16564). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/human-inspired-computing-for-robust-and-efficient-audio-visual-speech-recognition)
3. <a id="ref-3"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding.” *arXiv*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding)
4. <a id="ref-4"></a>Wisniewska, A., Kim, J., Lee, S., Lee, S. “Temporal Processing with Delays in Spiking Neural Networks for Intracortical Phoneme Decoding.” *arXiv*, 2026. arXiv:[2612.23091](https://arxiv.org/abs/2612.23091). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/temporal-processing-with-delays-in-spiking-neural-networks-for-intracortical-phoneme-decoding)
5. <a id="ref-5"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609–618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis)
