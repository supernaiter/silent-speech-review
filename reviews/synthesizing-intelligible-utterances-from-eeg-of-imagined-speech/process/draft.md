# Synthesizing intelligible utterances from EEG of imagined speech

Xiong W, Ma L, Li H. Frontiers in Neuroscience 19:1565848, 2025. [doi:10.3389/fnins.2025.1565848](https://doi.org/10.3389/fnins.2025.1565848)

## Verdict

At first public (April 2025) its 91.23% listener identification of four imagined Chinese words (13 participants, four-option choice) [[1]](#ref-1) shares no measure with the best earlier imagined-speech synthesis, ASR CER 68.26% from six participants' EEG [[2]](#ref-2) and a covert ECoG dictation error of 42.2% against 50.0% chance [[3]](#ref-3), nor with today's [later] EEG CER 0.2710 on ten trained classes [[4]](#ref-4). The reference construction (M11) is ahead by design: imagined EEG is warped onto the same trial's overt EEG, where 4 of 6 earlier non-overt synthesizers warp the output to the overt recording (Appendix); the X-shaped regression decoder (M06) is standard. The evaluation (M12) is behind and undoes the headline: synthesis is aligned by DTW against reference speech inside the inference loop (Fig. 8), the reference is a training recording of the same word (§3), and no shuffled-EEG or noise-input baseline is given, although the best comparable prior found covert decoding no better than Gaussian-noise input [[3]](#ref-3). The claim that no non-invasive imagined-speech synthesis existed (§1) is wrong: NeuroTalk did it two years earlier [[2]](#ref-2).

## Against the field, component by component

### M11 Reference construction: imagined EEG warped onto overt EEG

**Usual approach:** The overt recording of the same item with the output time-warped to it, 4 of 6 earlier synthesizers from imagined, covert or mimed speech (Appendix): covert ECoG [[5]](#ref-5), mimed ECoG [[6]](#ref-6), imagined sEEG [[7]](#ref-7) and imagined EEG [[2]](#ref-2); one takes timing from karaoke-like highlighting [[3]](#ref-3). Here DTW warps the imagined EEG onto the denoised overt EEG, whose audio becomes the target (Fig. 3).

**State of the art:** Park et al. (2025) [later] drop DTW and fix timing by protocol [[4]](#ref-4); no study compares alignment methods on matched data.

None of the 6 earlier synthesizers aligns in the neural input (Appendix); the nearest are NeuroTalk, warping its output to the spoken voice [[2]](#ref-2), and an analysis warping covert to overt ECoG power, without a decoder [[8]](#ref-8). Verdict: ahead, by design. It is not validated: the XI decoders are trained to output the imagined EEG (§2.4), and Table 1 scores the denoised overt EEG by correlation with that same imagined EEG (0.53 against 0.44 for ICA on "nao dian"), which measures fit to the training target, not artifact removal; no run drops the alignment.

### M06 Decoder: X-shaped autoencoder regressing waveform frames

**Usual approach:** Regression from neural features to acoustic features, 5 of 6 earlier non-overt synthesizers (Appendix); one adversarial generator [[2]](#ref-2). Here fully connected autoencoders regress 400 ms waveform frames without a vocoder (§2.4).

**State of the art:** A Transformer to log-mel with a pretrained vocoder, DTW correlation 0.85 to 0.95 from covert ECoG (2024, prior) [[3]](#ref-3).

At test it receives its own reference-aligned output as input (Fig. 8), so its share of the result is inseparable from that loop. Verdict: standard.

### M12 Evaluation: a four-word choice without a null

**Usual approach:** A decoder-level null, 4 of 6 earlier non-overt synthesizers (Appendix): a control condition through the same DTW [[5]](#ref-5), DTW to a random sentence [[6]](#ref-6), chance correlation 0.17 against 0.32 [[7]](#ref-7), Gaussian-noise input [[3]](#ref-3). Here 24 listeners pick each item from the four words (§3).

**State of the art:** Komeiji et al. (2024, prior), covert ECoG: best dictation error 42.2% against 50.0% chance, but across participants not significantly below Gaussian-noise input [[3]](#ref-3).

A closed-set decoder can emit a fluent class template from any input, as the NeuroTalk authors concede [[2]](#ref-2). Here word identity can reach the output by three routes besides the EEG: DTW against reference speech inside the inference loop (Fig. 8), references drawn from the same word's training recordings (§3), and parameters chosen by synthesis SNR on unnamed data (§2.4). Verdict: behind the best comparable work [[3]](#ref-3); four earlier studies meet the condition (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued overt and imagined trials | Cued trials | – | standard |
| M02 Training-only supervision | Overt-trial audio as imagined target | Paired audio | – | standard |
| M03 Training and adaptation | Per participant | Within participant | – | standard |
| M04 Use-time action | Imagined speech, four Chinese words | Imagined words | – | standard |
| M05 Sensors | 45 of 64 EEG channels | Scalp EEG | – | standard |
| M06 Processing and decoding | X-shaped autoencoders to waveform | Regression to acoustics, of 6 (5) | [[3]](#ref-3) (2024): DTW r 0.85-0.95 | standard |
| M07 Lexicon and LM | None | Lexicon | – | not applicable |
| M08 Output | Waveform, feedback loop | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Imagined EEG warped onto overt EEG | Output warped to overt recording, of 6 (4) | [[4]](#ref-4) (2025): no DTW | ahead |
| M12 Evaluation | Four-word listener choice; no null | Decoder-level null, of 6 (4) | [[3]](#ref-3) (2024): TER 42.2%, noise-input null | behind |
| M13 Device and cost | Latency not reported | Latency | – | not reported |

## Where the claims outrun the evidence

- "First time" (§4) and "no synthesis of imagined speech through non-invasive" interfaces (§1): NeuroTalk voiced imagined-speech EEG in 2023 [[2]](#ref-2); neither it nor the covert ECoG work [[3]](#ref-3) is cited.
- Implied decoding: 91.23% correct choices among four words is far above the 48.41% of an earlier four-word imagined-speech EEG classifier [[9]](#ref-9); without a classification baseline on these trials, reference leakage is the simpler explanation<!--calc-->.
- Synthesized speech is closer to the reference than recorded speech for 8 of 13 participants (Table 2), which the authors attribute to DTW frame correction against the reference (§3): the metric rewards alignment.
- MFCC similarity exceeds 0.97 for synthesized and recorded speech alike (Table 3); comparing with 0.69 for overt ECoG synthesis of English monosyllables (§3) mixes signal, task and language.

## What the field needs next

- M12: pass shuffled and resting EEG through the full loop with a random word's reference, and report a four-way classifier on the same trials.
- M11: compare EEG-domain alignment with output-space DTW [[2]](#ref-2) and protocol timing [[4]](#ref-4) on the same recordings.
- M04 and M12: hold out words, as NeuroTalk did [[2]](#ref-2), and score open transcription.

## Questions for the authors

- Which reference speech enters the test-time DTW step (Fig. 8): the true word's?
- How many trials per word were held out for the listener samples?
- On which data were the 20 SNR evaluations run that selected the final parameters (§2.4), and why the lowest SNR?
- What does the system output for resting EEG, and what does a classifier reach on the same trials?

## Appendix: literature search

Dating: target first public 2025-04 (published 2025-04-17, no preprint); prior before 2024-10, [concurrent] 2024-10 to 2025-10, [later] after 2025-10. One population serves all three topics: acoustic synthesis from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) during imagined, covert or mimed speech. Overt-only synthesizers, attempted speech by paralysed participants (including Guenther 2009, cited by the target), perception-only reconstruction, text or class decoders, analysis studies without a decoder [[8]](#ref-8), overviews and data sets are excluded; versions count once. Population: 6 prior studies, each design checked in its text: [[5]](#ref-5), [[6]](#ref-6), [[10]](#ref-10), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3); [concurrent] candidates (a data set, an EEG-to-text model, a perception study) excluded; [later] [[4]](#ref-4) and an overt, whispered and imagined EEG study (2025-10). Known-item recall: 1.0 (2 of 2 decoders cited by the target that fall in the population).

**M11, imagined-speech-acoustic-reference.** Inclusion rule: the population above; design compared: overt recording of the same item with the output time-warped, protocol timing, or alignment in the neural input. Counts: 234 slot-filled (unique studies); keyword matches 179 unique studies (main text). Usual design: output time-warped to the overt recording, 4 of 6; protocol timing 1 of 6; reference not stated 1 of 6; neural-input alignment 0 of 6. Keyword search of the whole collection (main text) for DTW with non-overt, overt and neural terms in one sentence: 10 records, 4 unique studies (the target, [[2]](#ref-2), [[8]](#ref-8), and one paper describing [[5]](#ref-5)); none besides the target aligns in the neural input to build training pairs. Read: [[2]](#ref-2) Method, [[8]](#ref-8) Methods, [[6]](#ref-6) Results, [[3]](#ref-3) Sec. 1, [[5]](#ref-5) and [[7]](#ref-7) (prior); [[4]](#ref-4) Abstract (state of the art).

**M06, neural-speech-synthesis-decoder.** Inclusion rule: the population above; design compared: the mapping to acoustics. Counts: 7,345 slot-filled (unique studies); keyword matches 179 unique studies (main text). Usual design: regression to acoustic features, 5 of 6; adversarial generator 1 of 6. Read: [[10]](#ref-10) Sec. 5.3 (prior); [[3]](#ref-3) Abstract (state of the art). Known-item recall: 1.0.

**M12, neural-speech-synthesis-null-reference.** Inclusion rule: the population above; design compared: a decoder-level null (control condition, random alignment, chance from non-speech data, noise input); a chance level for a listener test alone, or for an unseen item only, does not count. Counts: 6,960 slot-filled (unique studies); keyword matches 179 unique studies (main text). Usual design: decoder-level null, 4 of 6; no null 2 of 6; listener test 2 of 6. Read: [[3]](#ref-3) Sec. 3 and Abstract, [[6]](#ref-6) Results, [[9]](#ref-9) Abstract (prior); [[3]](#ref-3) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [synthesizing-intelligible-utterances-from-eeg-of-imagined-speech.bib](synthesizing-intelligible-utterances-from-eeg-of-imagined-speech.bib).

1. <a id="ref-1"></a>Xiong, W., Ma, L., Li, H. “Synthesizing intelligible utterances from EEG of imagined speech.” *Frontiers in Neuroscience*, 2025, 19, 1565848. doi:[10.3389/fnins.2025.1565848](https://doi.org/10.3389/fnins.2025.1565848). Target. Published 2025-04-17 (received 2025-01-23, accepted 2025-04-02). [wiki: doi-10.3389-fnins.2025.1565848](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2025.1565848/article.md) [wiki: pmc-12043648-eegsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-eegsynth/article.md) [wiki: pmc-12043648-ets](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-ets/article.md) [wiki: pmc-12043648-synthutt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-synthutt/article.md) [wiki: pmc-12043648-eeg-utterance-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-eeg-utterance-synth/article.md)
2. <a id="ref-2"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior (NeuroTalk); not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
3. <a id="ref-3"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Speech Synthesis from Electrocorticogram During Imagined Speech Using a Transformer-Based Decoder and Pretrained Vocoder.” *bioRxiv*, 2024. doi:[10.1101/2024.08.21.608927](https://doi.org/10.1101/2024.08.21.608927). Prior (bioRxiv v1 2024-08-22); not cited by the target. [wiki: doi-10.1101-2024.08.21.608927](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.21.608927/article.md)
4. <a id="ref-4"></a>Park, H., Cho, Y., Kim, H. “EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG.” *arXiv preprint*, 2025. arXiv:[2512.22146](https://arxiv.org/abs/2512.22146). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg) [wiki: arxiv-2512.22146](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.22146/article.md) [wiki: arxiv-2512-22146-eegvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-22146-eegvoice/article.md) [wiki: arxiv-2512-22146-eeg2voice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-22146-eeg2voice/article.md) [wiki: arxiv-2512.22146-e2voice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.22146-e2voice/article.md)
5. <a id="ref-5"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md)
6. <a id="ref-6"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior (bioRxiv 2018-11); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
7. <a id="ref-7"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior (bioRxiv 2020-12); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
8. <a id="ref-8"></a>Brumberg, J. S., Krusienski, D. J., Chakrabarti, S., Gunduz, A., Brunner, P., Ritaccio, A. L., et al. “Spatio-Temporal Progression of Cortical Activity Related to Continuous Overt and Covert Speech Production in a Reading Task.” *PLoS ONE*, 2016, 11(11), e0166872. doi:[10.1371/journal.pone.0166872](https://doi.org/10.1371/journal.pone.0166872). Prior; analysis study. [wiki: doi-10.1371-journal.pone.0166872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0166872/article.md) [wiki: pmc-5119784-cortprog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5119784-cortprog/article.md) [wiki: pmc-5119784-spatio](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5119784-spatio/article.md)
9. <a id="ref-9"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior. [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
10. <a id="ref-10"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset.” *Interspeech 2020*, 2020. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Prior. [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
