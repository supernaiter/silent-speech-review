# Low-Rank Recurrent Spiking Encoder for Implantable Speech Brain-Computer Interfaces
Eunyeong Ko, Ha-Na Jo and Seung-Han Kim · arXiv, 2026 · [arXiv:2612.21597](https://arxiv.org/abs/2612.21597)

## Verdict

At publication the large benchmark gated recurrent unit (GRU) led the proposed encoder on T15 validation word error, 7.13% to 10.11% at full precision [[1]](#ref-1). With three-bit weights the spiking encoder beats the compact GRU on phoneme error, 18.78% versus 19.35%, after trailing 17.70% to 15.24% at full precision [[1]](#ref-1). Today the external three-bit accuracy ranking remains open, and the 32-bit energy model gives no implant ranking [[1]](#ref-1). The useful design question is where to spend scarce bits. Holding the input rank fixed and quantizing different parts of the network locates most of the loss downstream of the projection [[1]](#ref-1). Testing individual recurrent operations at higher precision would narrow the cause.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** The benchmark feeds neural patches to stacked GRU layers [[1]](#ref-1). The three visual or audiovisual spiking studies exemplified by Liu and colleagues address a different input [[2]](#ref-2). In intracortical speech, BrainWhisperer uses low-rank corrections to handle day-to-day change [[3]](#ref-3). Ko and colleagues compress the input patch itself [[1]](#ref-1).
**State of the art:** The concurrent 2026 delayed spiking encoder reports a T15 phoneme error rate of 0.1235 across rotating within-session folds [[4]](#ref-4). A direct comparison requires the same split and quantization settings. Ko and colleagues use a fixed validation partition [[1]](#ref-1).

Factoring a matrix and carrying state across frames are established techniques. What changes the design decision here is their performance under quantization. The revealing comparison is between the compact GRU and the spiking model that share a rank-128 projection [[1]](#ref-1). Quantizing the layers after that projection accounts for 3.8 of the GRU's 4.1 points of extra phoneme error and 0.8 of the spiking model's 1.1 points [[1]](#ref-1). The shared compression step is a poor explanation for the difference.

All three seeds favor the spiking model at three bits on phoneme error [[1]](#ref-1). The order survives language-model rescoring, with word error of 11.23% versus 12.31% [[1]](#ref-1). The initial reversal precedes language-model rescoring.

### M13 Device and cost

**Usual approach:** The target estimates energy from arithmetic operations [[1]](#ref-1). In a broader cost comparison, 22 of 64 studies reported memory or operation counts. Liu and colleagues explicitly put memory access outside their audiovisual energy estimate [[2]](#ref-2). The same boundary matters here [[1]](#ref-1).
**State of the art:** In 2024 Card and colleagues achieved 2.5% word error in online decoding using external computers [[5]](#ref-5). That clinical result sets a system-level reference. The 2026 encoder comparison measures accuracy offline and leaves energy per delivered word open [[1]](#ref-1).

The standard arithmetic estimate changes meaning with the reference. At full precision the large GRU costs an estimated 149.5 microjoules per frame and yields 7.13% word error [[1]](#ref-1). Against the compact GRU the proposed encoder costs more, 6.5 versus 5.6 microjoules, and makes more word errors, 10.11% versus 9.19% [[1]](#ref-1). At three bits, spikes lose less accuracy from a worse starting point. Without measured energy at that precision, the reversal supports robustness alone.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech | – | – | standard |
| M02 Training-only supervision | Phoneme targets | – | – | standard |
| M03 Training and adaptation | Day-specific input map | – | – | standard |
| M04 Use-time action | Offline replay | – | – | standard |
| M05 Sensors | Intracortical arrays | – | – | standard |
| M06 Processing and decoding | Factored input and recurrent spikes | Benchmark stacked GRU. Related visual spiking studies (3) | Large GRU, 7.13% full-precision word error [[1]](#ref-1) | standard |
| M07 Lexicon and LM | Trigram and rescoring | – | – | standard |
| M08 Output | Phonemes and words | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Benchmark transcripts | – | – | standard |
| M12 Evaluation | Validation partition | – | – | standard |
| M13 Device and cost | Operation counts per frame | Studies reporting memory or operation counts (22) | No matched on-device ranking | standard |

## Where the claims outrun the evidence

The authors explicitly separate the cost estimate from quantized accuracy and exclude data movement and leakage in Section III-D [[1]](#ref-1). Pairing the three-bit accuracy with the full-precision energy estimate would give a fictitious operating point. States retain eight bits, and the day-specific layer remains at full precision [[1]](#ref-1).

The authors also report using validation data to choose rank and recurrence [[1]](#ref-1). Agreement across seeds addresses training variability on those sentences. It leaves open whether the ordering survives a new recording session.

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

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ko, E., Jo, H., Kim, S. “Low-Rank Recurrent Spiking Encoder for Implantable Speech Brain-Computer Interfaces.” *arXiv*, 2026. arXiv:[2612.21597](https://arxiv.org/abs/2612.21597).
2. <a id="ref-2"></a>Liu, Q., Wang, J., Wang, Y., Yang, X., Pan, G., Li, H. “Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition.” *arXiv*, 2024. arXiv:[2408.16564](https://arxiv.org/abs/2408.16564). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/human-inspired-computing-for-robust-and-efficient-audio-visual-speech-recognition)
3. <a id="ref-3"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding.” *arXiv*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding)
4. <a id="ref-4"></a>Wisniewska, A., Kim, J., Lee, S., Lee, S. “Temporal Processing with Delays in Spiking Neural Networks for Intracortical Phoneme Decoding.” *arXiv*, 2026. arXiv:[2612.23091](https://arxiv.org/abs/2612.23091). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/temporal-processing-with-delays-in-spiking-neural-networks-for-intracortical-phoneme-decoding)
5. <a id="ref-5"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609–618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis)
