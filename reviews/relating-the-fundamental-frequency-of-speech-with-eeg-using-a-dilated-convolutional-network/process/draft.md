# Relating the fundamental frequency of speech with EEG using a dilated convolutional network

Puffay C, Van Canneyt J, Vanthornhout J, Van hamme H, Francart T. Interspeech 2022 (arXiv preprint 2022). [doi:10.21437/Interspeech.2022-315](https://doi.org/10.21437/Interspeech.2022-315) · [arXiv:2207.01963](https://arxiv.org/abs/2207.01963)

## Verdict

At publication the paper [[1]](#ref-1) was the first to feed an f0-band stream to a neural network in an EEG match-mismatch task (Appendix), and its two-stream model raised median accuracy on 2 s segments from about 0.64 with the group's envelope-only dilated design [[2]](#ref-2) to about 0.71 on both male-narrated stories (Fig. 5); no later study reports a number under the same corpus, segment length and mismatch rule (Appendix). The changed component is the stream related to EEG (M06), ahead by design because none of 38 earlier listening decoders gives that band to a network (Appendix); training one model across listeners (M03) is standard. The f0 evidence rests on two male stories with no artifact control and no linear f0 decoder on the same task, so the network measures f0 tracking but is not shown to beat the linear method [[3]](#ref-3); the two-stream gain also adds a second EEG stream, and "subject-specific training data is not required" rests on a non-significant test across 20 listeners (Fig. 6).

## Against the field, component by component

### M06 Processing: an f0-band stream beside the envelope

**Usual approach:** Of 38 earlier decoders relating continuous speech to scalp or ear EEG during listening, 35 use low-frequency features only (envelope, spectrogram, phonetic or word features); 9 are neural networks, all on such features, envelope regressors [[4]](#ref-4), [[5]](#ref-5) and the group's match-mismatch networks [[2]](#ref-2), [[6]](#ref-6) (Appendix). The 3 with an f0-band feature are not networks: a ridge decoder of the frequency-following response to music [[7]](#ref-7), attention decoding from the brainstem response [[8]](#ref-8) and linear f0 tracking of stories [[3]](#ref-3). The paper adds the stimulus band-passed at 75-175 Hz, with EEG at 1024 Hz and a 36 ms receptive field, as a second network stream (§2.2, §2.4).

**State of the art:** No later study reports f0-stream accuracy on 2 s segments with one mismatched segment 1 s later (Appendix); the group's [later] 2024 work lists f0 among features used to improve deep decoders [[9]](#ref-9), and [later] 2024 EEG networks regress whole speech through a vocoder [[10]](#ref-10) without an f0-band comparison.

The closest earlier designs differ on exactly this step: Greenlaw et al. reconstruct the 80-300 Hz band linearly [[7]](#ref-7), and Monesi et al. already combined the envelope with phonetic features in one match-mismatch LSTM and gained accuracy [[6]](#ref-6). New is that a high-rate, largely subcortical band survives in a network trained on 60 listeners and adds to the envelope: about 0.71 against 0.64 (Fig. 5; p < 0.001, §3.2), an absolute gain of about 0.07 and a relative gain of about 11%<!--calc-->, with the same listeners, split and labels on both sides. Verdict: ahead (design). Separately, the f0 model failed on all eight female-narrated stories (§3.1), which the authors attribute to skull low-pass filtering or f0 variability (§4), as in the linear study [[3]](#ref-3); no repeated training runs are reported.

### M03 Training: one f0 model across listeners

**Usual approach:** 26 of 31 earlier decoders train one model per listener [[11]](#ref-11); 5 pool listeners, among them the group's LSTM, which "generalizes well to unseen subjects" [[6]](#ref-6) (Appendix). The paper trains the f0 model both ways and tests both on the same 20 listeners (§2.5).

**State of the art:** Subject-independent decoding from the brainstem response to speech was reported in 2019 with accuracy similar to subject-specific models [[8]](#ref-8); the [concurrent] VLAAI envelope network is trained subject-independently [[12]](#ref-12).

Medians are about 0.68 (subject-dependent) against 0.62 (subject-independent) on story M1, 0.57 against 0.59 on M2 and 0.60 against 0.65 on both (Fig. 6), non-significant in both directions. The pooled model sees 40 other listeners, each per-listener model 80% of one recording (§2.5), so the test mixes the source of the data with its amount. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to stories | Listening | – | standard |
| M02 Training-only supervision | Labels from stimulus timing | Stimulus-derived labels | – | standard |
| M03 Training and adaptation | Per listener vs pooled | Per listener (of 31) (26) | – | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | f0-band stream beside envelope | Low-frequency only (of 38) (35) | – | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Match or mismatch decision | Reconstruction or decision | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus segments | Stimulus segments | – | standard |
| M12 Evaluation | Accuracy, Wilcoxon tests | Same listeners, held-out data | – | standard |
| M13 Device and cost | Laboratory, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "Evidence of neural tracking of the f0" (Abstract) has no stimulus-artifact control in the 75-175 Hz band. Shielded insert phones (§2.1) and the failure on female voices argue against a pure artifact, but no decoupled-phone recording is reported.
- Nonlinearity is the motivation ("the modeling ability of linear models is limited", Abstract), yet no linear f0 decoder is scored on the same split, although a linear match-mismatch method [[13]](#ref-13) and the group's linear f0 tracking [[3]](#ref-3) existed.
- The authors read the gain as "additional information carried by f0 is not present in the speech envelope" (§4), but the two-feature model also adds a 75-175 Hz EEG stream and a second 16x32 similarity matrix (§2.4.2); a time-shifted f0 stream would separate information from capacity.
- "Subject-specific training data is not required in practical applications" (§5) generalises from 20 listeners of male voices; no hearing-impaired listener backs the abstract's link to hearing diagnosis.

## What the field needs next

- M06: env+f0 against env plus a time-shifted f0 stream, and against a linear f0 decoder, on the same 2 s split with several training runs.
- M12: recordings with the transducers decoupled from the ears to bound stimulus artifact.
- M06: an f0 stream for female voices, for example from higher harmonics, which strengthened linear f0 responses [[3]](#ref-3).
- M03: per-listener against pooled training at equal minutes of data, in hearing-impaired listeners.

## Questions for the authors

- Are the models of Fig. 4 and Fig. 5 subject-dependent or subject-independent, and how many listeners enter Fig. 5?
- How many training runs lie behind each condition, and what is the spread of the median accuracy?
- Was any recording made with the insert phones decoupled from the ears?

## Appendix: literature search

- M06 eeg-speech-envelope-decoder-architecture. Inclusion rule: the population of this topic table (decoders relating continuous speech to scalp or ear EEG during listening: linear backward decoders and CCA, network reconstruction, and networks taking EEG and speech), screened at the target's first public date (prior before 2022-01; [concurrent] 2022-01 to 2023-01), plus the decoders the target cites; each study labelled by the speech feature it relates to EEG (low-frequency features only, or an f0-band feature around 75-300 Hz) and by whether it is a neural network. Classifiers of evoked responses to repeated syllables, forward-only encoding, MEG and intracranial work excluded. Pattern match 165 unique studies over the collection; 31 prior studies in the searched set plus 7 cited by the target outside it (Accou 2020, Monesi 2020, Accou 2021, Etard 2019, Van Canneyt 2021, de Cheveigne 2021, Lesenfants 2019), 38 in all. Designs among the 38: low-frequency features only 35; f0-band feature 3, none a network; neural networks 9, none with an f0-band stream; several features combined in one network 1. Main-text keyword scan (EEG, f0 terms, network terms, listening terms) up to 2022: 75 records, 30 sampled and decided, none besides the target a network with an f0-band stream. Read in full: [[7]](#ref-7), [[6]](#ref-6); read at the matching passage: [[9]](#ref-9); [[8]](#ref-8) and [[3]](#ref-3) at their abstracts. Also read for this topic table: [[4]](#ref-4), [[5]](#ref-5), [[11]](#ref-11), [[12]](#ref-12), [[10]](#ref-10). Known-item recall 1.0 (2 of 2).
- M03 eeg-speech-envelope-decoder-subject-training. Inclusion rule: the 31 prior studies of the M06 population in the searched set, labelled by training regime. Pattern match 165 unique studies; one decoder per subject 26, pooled across subjects 5. Read in full: [[6]](#ref-6). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [relating-the-fundamental-frequency-of-speech-with-eeg-using-a-dilated-convolutional-network.bib](relating-the-fundamental-frequency-of-speech-with-eeg-using-a-dilated-convolutional-network.bib).

1. <a id="ref-1"></a>Puffay, C., Van Canneyt, J., Vanthornhout, J., Van hamme, H., Francart, T. “Relating the fundamental frequency of speech with EEG using a dilated convolutional network.” *Interspeech 2022*, 2022, 4038-4042. doi:[10.21437/Interspeech.2022-315](https://doi.org/10.21437/Interspeech.2022-315). arXiv:[2207.01963](https://arxiv.org/abs/2207.01963). Target. First public as arXiv 2207.01963 (2022-07-05); proceedings version 2022-09. [wiki: isca-puffay22-f0eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-puffay22-f0eeg/article.md) [wiki: isca-puffay22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-puffay22_interspeech/article.md)
2. <a id="ref-2"></a>Accou, B., Jalilpour Monesi, M., Montoya-Martínez, J., Van hamme, H., Francart, T. “Modeling the relationship between acoustic stimulus and EEG with a dilated convolutional neural network.” *28th European Signal Processing Conference (EUSIPCO 2020)*, 2021, 1175-1179. doi:[10.23919/Eusipco47968.2020.9287417](https://doi.org/10.23919/Eusipco47968.2020.9287417). Same-group prior; cited by the target (ref. 9); envelope-only dilated match-mismatch network.
3. <a id="ref-3"></a>Van Canneyt, J., Wouters, J., Francart, T. “Neural tracking of the fundamental frequency of the voice: The effect of voice characteristics.” *European Journal of Neuroscience*, 2021, 53(11), 3640-3653. doi:[10.1111/ejn.15229](https://doi.org/10.1111/ejn.15229). Same-group prior; cited by the target (ref. 6); linear f0 tracking of stories.
4. <a id="ref-4"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O’Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9(1), 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; not cited by the target. [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
5. <a id="ref-5"></a>Zhang, Z., Zhang, G., Dang, J., Wu, S., Zhou, D., Wang, L. “EEG-Based Short-Time Auditory Attention Detection Using Multi-Task Deep Learning.” *Interspeech 2020*, 2020, 2517-2521. doi:[10.21437/Interspeech.2020-2013](https://doi.org/10.21437/Interspeech.2020-2013). Prior; not cited by the target. [wiki: isca-zhang20t_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang20t_interspeech/article.md)
6. <a id="ref-6"></a>Monesi, M. J., Accou, B., Francart, T., Van hamme, H. “Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model.” *Interspeech 2021*, 2021, 526-530. doi:[10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336). Same-group prior; not cited by the target. [wiki: isca-monesi21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21_interspeech/article.md) [wiki: isca-monesi21-eeglstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21-eeglstm/article.md)
7. <a id="ref-7"></a>Greenlaw, K. M., Puschmann, S., Coffey, E. B. J. “Decoding of envelope vs. fundamental frequency during complex auditory stream segregation.” *Neurobiology of Language*, 2020, 1(3), 268-287. doi:[10.1162/nol_a_00013](https://doi.org/10.1162/nol_a_00013). Prior; not cited by the target; linear reconstruction of envelope and frequency-following response, music streams. [wiki: pmc-10158587-envf0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10158587-envf0/article.md)
8. <a id="ref-8"></a>Etard, O., Kegler, M., Braiman, C., Forte, A. E., Reichenbach, T. “Decoding of selective attention to continuous speech from the human auditory brainstem response.” *NeuroImage*, 2019, 200, 1-11. doi:[10.1016/j.neuroimage.2019.06.029](https://doi.org/10.1016/j.neuroimage.2019.06.029). Prior; cited by the target (ref. 15).
9. <a id="ref-9"></a>Puffay, C., Vanthornhout, J., Gillis, M., De Clercq, P., Accou, B., Van hamme, H., et al. “Classifying coherent versus nonsense speech perception from EEG using linguistic speech features.” *Scientific Reports*, 2024, 14, 18922. doi:[10.1038/s41598-024-69568-0](https://doi.org/10.1038/s41598-024-69568-0). Later; same group. [later] [wiki: pmc-11324895-coherent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11324895-coherent/article.md)
10. <a id="ref-10"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S., et al. “Toward fully-end-to-end listened speech decoding from EEG signals.” *arXiv preprint*, 2024. arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/toward-fully-end-to-end-listened-speech-decoding-from-eeg-signals) [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md)
11. <a id="ref-11"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Same-group prior; cited by the target (ref. 3). [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
12. <a id="ref-12"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Concurrent; same group; first public as bioRxiv preprint 10.1101/2022.09.28.509945 (2022-09-30). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
13. <a id="ref-13"></a>de Cheveigné, A., Slaney, M., Fuglsang, S. A., Hjortkjær, J. “Auditory stimulus-response modeling with a match-mismatch task.” *Journal of Neural Engineering*, 2021, 18(4), 046040. doi:[10.1088/1741-2552/abf771](https://doi.org/10.1088/1741-2552/abf771). Prior; cited by the target (ref. 7).
