# Brain2voice 2.0: High-performance voice synthesis brain-computer interface

Wairagkar, Srinivasan, Card, Singer-Clark, Hou, Iacobacci, Miller, Hochberg, Brandman, Stavisky. bioRxiv preprint, 2026. [doi:10.64898/2026.06.30.735633](https://doi.org/10.64898/2026.06.30.735633)

## Verdict

At first posting the paper [[1]](#ref-1) set a new best for voice synthesized from intracortical signals: naive listeners transcribed one ALS participant's benchmark sentences at 5.24% mean word error rate (median 0%), against a 43.75% median for the same group's closed-loop system on the same participant and dataset [[2]](#ref-2), and no later study in the Appendix population reports a lower error on this benchmark. The direction is beyond doubt; the eightfold factor is not, since it sets an offline, crowd-transcribed mean over 128 trials against an online, in-person median over 90 trials. The gain is carried by the causal decoder and its training recipe (ahead): the paper's continuous-only model with the old targets reaches 10.94% (Table A3). The multi-head design that names the paper does not move the number: the token head doubles the error, the phoneme head only partly repairs it, and later steps sit inside overlapping intervals (standard, Table A3)<!--calc-->. The clinical-threshold claim names no threshold, and the closed-loop test is, by the authors' account, still to come.

## Against the field, component by component

### M06 Processing: causal multi-head decoder

**Usual approach:** Each of the 3 earlier studies that synthesize sentences from intracranial recordings and score them by transcription word error rate (Appendix) decodes one output representation with no auxiliary heads: articulatory then acoustic features [[3]](#ref-3), discrete speech units [[4]](#ref-4), or continuous vocoder features predicted causally every 10 ms [[2]](#ref-2). The paper keeps the causal Transformer of the last and adds three heads and a discriminator.

**State of the art:** This paper, 5.24% mean listener WER (2026). The best earlier value on the same participant and dataset is 43.75% median WER in closed loop [[2]](#ref-2); ECoG systems report 54.4% [[4]](#ref-4) and 58.8% [[5]](#ref-5) on other participants. The [concurrent] Brain2Speech-Net reports a Whisper WER of 0.472 on another participant's data [[6]](#ref-6), not a matched comparison.

In the ablation (Table A3), the continuous head alone with the targets of [[2]](#ref-2) gives 10.94% WER, about a quarter of the earlier median<!--calc-->. Adding the token head raises it to 23.17%; the phoneme head brings it to 13.68%, still above the continuous-only model. The full recipe with improved targets reaches 8.07%, whose interval [5.06, 11.57] overlaps the continuous-only one [7.5, 14.8]. The authors fairly attribute the token-head regression to tuning on the full model (App. A.3), but no condition shows the extra heads beating a tuned single-head model, and token output is no better than continuous (5.65% against 5.24%, Table 1). Verdict: ahead on the matched participant and dataset, far beyond the reported intervals; the credit goes to the recipe, not the heads.

### M02 Training targets: phoneme loss and own-voice targets

**Usual approach:** The 3 earlier sentence-synthesis studies (Appendix) train on one acoustic or speech-unit target with no auxiliary phoneme loss; two derive it from reference or synthetic speech [[4]](#ref-4), [[2]](#ref-2). The paper adds a CTC phoneme loss and token targets, and switches to own-voice TTS targets stretched in feature space.

**State of the art:** As for M06: 5.24% (2026) against 43.75% for the best earlier system [[2]](#ref-2).

Cloned own-voice targets were used before in this line [[2]](#ref-2). Making them the main target is the largest ablation step after the recipe, 8.07% to 5.24%, but the intervals overlap ([5.06, 11.57] and [2.89, 7.94], Table A3). The phoneme head's causal raw phoneme error rate of 7.03% (Sec. 4.2) is called comparable to brain-to-text systems without a matched comparison. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued sentences | – | standard |
| M02 Training-only supervision | Phoneme CTC, tokens, own voice | One target, no phoneme loss: 3 of 3 prior | 5.24% (this paper); prior 43.75% [[2]](#ref-2) | standard |
| M03 Training and adaptation | All but 158 trials; manual tuning | Past sessions only | – | not reported |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | 256 electrodes, 4 arrays | Intracortical arrays | – | standard |
| M06 Processing and decoding | Causal Transformer, 4 heads | One output, no extra heads: 3 of 3 prior | 5.24% (this paper); prior 43.75% [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | No language model | None in direct synthesis | – | standard |
| M08 Output | LPCNet vocoder | Neural vocoder | – | standard |
| M09 Confirmation | None | Confirmation | – | not applicable |
| M10 Correction | None | Correction | – | not applicable |
| M11 Reference construction | Cued text; synthetic targets | Prompt text | – | standard |
| M12 Evaluation | Crowd listeners, mean | Listener transcription | – | standard |
| M13 Device and cost | Offline; 1.47 ms per frame | Closed-loop latency | – | not reported |

## Where the claims outrun the evidence

- The eightfold factor (Abstract, Sec. 4.1) compares a mean of per-trial medians over 128 offline trials with crowdsourced listeners (Sec. 3.4.5) with a median over 90 closed-loop trials transcribed in person after a familiarization video [[2]](#ref-2). On medians it is 43.75% against 0%; a like-for-like ratio is not reported.
- Training data differ: the earlier decoders used data up to one week before each session, about 4,100–8,300 trials [[2]](#ref-2); the new model uses all but 158 of 8,489 trials (Secs. 3.1, 3.4.3), and the paper does not say whether these include sessions after the benchmark trials<!--calc-->. Part of the drop to 10.94% may come from data, not design.
- Acoustic similarity (r 0.93 against 0.83, MCD 0.94 against 2.89 dB, Sec. 4.1) is measured against each system's own, changed target voice (Table 2, Sec. 3.4.1): not the same distance.
- No threshold backs the claim of clinical viability (Abstract); the authors themselves note that offline decoding omits feedback-driven adaptation and that spontaneous speech is untested (Sec. 5).
- Tuning was manual at each stage (Sec. 3.4.3) and the ablation is scored on the benchmark (App. A.3); if tuning saw that set, its small steps are not separable from selection.

## What the field needs next

- M06 and M12: score the 2025 decoder and this one on the same 128 trials, listener pool and statistic, each trained only on earlier sessions.
- M06: a tuned single-head model with the full recipe, to measure what the token and phoneme heads add.
- M09 and M10: closed-loop use with a second participant, as the authors propose (Sec. 5).

## Questions for the authors

- Do the 128 benchmark trials include the 90 transcribed earlier, and do training sessions postdate them?
- Which data guided the manual tuning: the 30 validation trials or the benchmark set?
- What word error rate does the 2025 decoder reach under the crowdsourced protocol?

## Appendix: literature search

Collection at commit 730b0b4: 7,388 unique studies.

**M06, sentence-level-neural-voice-synthesis-decoder.** Inclusion rule: decoders that synthesize speech acoustics (vocoder features, spectrograms, speech units or waveforms) from intracranial recordings (ECoG, sEEG, intracortical arrays) made while the person produces sentences (overt, mimed or attempted speech), and score the synthesized audio by word error rate from transcription (naive listeners or ASR). Boundary: heard-speech reconstruction, isolated words or sounds, text decoding read out by TTS, correlation- or MCD-only evaluations, reviews and tools are excluded; versions are merged by real title; prior = first public before 2026-01, [concurrent] = 2026-01 to 2027-01. Ledger counts: M06 slot filled in 7,345 unique studies; 189 candidate entries (136 unique studies by title) from keyword matches on intracranial synthesis terms, each given an include or exclude decision. Included: 3 prior studies [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), the target, and 2 [concurrent] studies, [[6]](#ref-6) and a diffusion-latent decoder evaluated teacher-forced on another intracortical dataset. Excluded (unique studies): 20 reviews, 3 heard-speech studies, 3 others (an intelligibility tool, an encoding study, text decoding read out by TTS), and 104 without a word error rate for synthesized audio. Cited by the target but outside the collection: [[5]](#ref-5) (58.8% WER as given by the target). Usual design (confirmed): one output representation without auxiliary heads, 3 of 3 prior studies; causal frame-wise synthesis 1 of 3. Read in full: [[2]](#ref-2) (best earlier result, deciding prior), [[4]](#ref-4), [[3]](#ref-3) (prior); [[6]](#ref-6) at the matching passage.

**M02, sentence-level-neural-voice-synthesis-supervision.** Inclusion rule and population as for M06. Ledger counts: M02 slot filled in 31 unique studies (sparse); same 136 unique candidates. Usual design (confirmed): a single acoustic or speech-unit target with no auxiliary phoneme loss, 3 of 3 prior studies; target speech recorded from the participant 1 of 3, reference or synthetic speech 2 of 3. Read in full: as for M06.

## References

Numbered by first citation. BibTeX in the same order and keys: [brain2voice-2-0-high-performance-voice-synthesis-brain-computer-interface.bib](brain2voice-2-0-high-performance-voice-synthesis-brain-computer-interface.bib).

1. <a id="ref-1"></a>Wairagkar, M., Srinivasan, A., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., et al. “Brain2voice 2.0: High-performance voice synthesis brain-computer interface.” *bioRxiv*, 2026. doi:[10.64898/2026.06.30.735633](https://doi.org/10.64898/2026.06.30.735633). bioRxiv preprint v1 [wiki: doi-10.64898-2026.06.30.735633](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.06.30.735633/article.md)
2. <a id="ref-2"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md)
3. <a id="ref-3"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md)
4. <a id="ref-4"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037–1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
5. <a id="ref-5"></a>Littlejohn, K. T., Cho, C. J., Liu, J. R., Silva, A. B., Yu, B., Anderson, V. R., et al. “A streaming brain-to-voice neuroprosthesis to restore naturalistic communication.” *Nature Neuroscience*, 2025, 28(4), 902–912. doi:[10.1038/s41593-025-01905-6](https://doi.org/10.1038/s41593-025-01905-6).
6. <a id="ref-6"></a>Chandra, S. S., Cai, Z., Tsao, Y., King, S., Sisman, B. “Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding.” *arXiv preprint*, 2026. arXiv:[2609.04455](https://arxiv.org/abs/2609.04455). arXiv v2 [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding) [wiki: arxiv-2609.04455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.04455/article.md) [wiki: arxiv-2609-04455-b2snet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-04455-b2snet/article.md) [wiki: arxiv-2609.04455-brain2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.04455-brain2speech/article.md)
