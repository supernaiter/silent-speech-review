# Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion

Neil Shah, Nirmesh J. Shah, Hemant A. Patil. Proc. Interspeech 2018, pp. 3157-3161. [doi:10.21437/Interspeech.2018-1565](https://doi.org/10.21437/Interspeech.2018-1565)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One female speaker (per later users of the corpus), 421 read sentences in murmur and whisper | Read sentences, one speaker per corpus |  | ● Standard (CSTR NAM TIMIT Plus; the paper itself does not state the speaker count.) |
| M02 Teacher signal | Adversarial loss with a mean-squared-error term on the mapping | Maximum-likelihood GMM mapping, 10 of 15 prior converters | 10 of 15 | ▲ Ahead (First adversarially trained murmur converter; one speaker, one run.) |
| M03 Train / calibrate | Speaker-dependent, 400 training sentences | Speaker-dependent parallel training |  | ● Standard (Epoch chosen on 50 held-out training sentences.) |
| M04 Use-time act | Deliberate murmur, offline | Deliberate murmur or whisper |  | ● Standard (No in-use test.) |
| M05 Sensing | NAM microphone with simultaneous whisper channel | NAM microphone behind the ear |  | ● Standard (As in [@nakagiri2006improving].) |
| M06 Decoding | Three-layer frame mapping of mel-cepstra, 9-frame context | Frame-wise spectral mapping |  | ● Standard (Context chosen from objective scores on an unstated set.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon or language model.) |
| M08 Output | Whisper, no F0 | Speech or whisper output |  | ● Standard (Whisper target as in [@nakagiri2006improving].) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Simultaneously recorded whisper | Parallel recording |  | ● Standard (No alignment needed.) |
| M12 Evaluation | Listener WER on eight randomly played utterances (allocation per system unstated), MOS with 95% intervals, MCD and PESQ in figures | Listener ratings or transcription |  | ● Standard (Only baseline is the authors' own DNN; no GMM converter.) |
| M13 Hardware & limits | Laboratory recording | Laboratory sensors |  | ● Standard (No user study.) |

</details>

## Verdict

At publication this was the first murmur converter trained adversarially and the first scored on the CSTR NAM TIMIT Plus corpus (Appendix), so it had no earlier figure to beat: listeners transcribed its whisper at 35.67% word error rate (WER) against 65.5% for the authors' own feed-forward network and 69.3% for raw murmur [[1]](#ref-1); the best later figure on that corpus, 42.57% WER [[2]](#ref-2), is a recognizer score on another split and on voiced output, so no matched comparison exists. The one changed component, the adversarial objective, is ahead as a first demonstration of the design: none of the 15 earlier murmur or whisper converters trained adversarially (Appendix), and the established route was a Gaussian mixture model (GMM) fitted by maximum likelihood [[3]](#ref-3) [[4]](#ref-4). The claim of a gain over the state of the art does not hold (Table 1): the only baseline is the authors' network, which removes 3.8 of the 69.3 WER points of raw murmur and whose MCD and PESQ worsen as training data grow (Fig. 3), and no GMM converter is run<!--calc-->. With one speaker, one training run per system and 21 test sentences, the size of the adversarial gain is unsettled.

## Against the field, component by component

### M02 Training objective: adversarial loss on the converter

**Usual approach:** 10 of the 15 murmur or whisper converters first public before 2018-03 fit a GMM or GMM-HMM mapping by maximum likelihood, from NAM-to-speech [[3]](#ref-3) through NAM-to-whisper [[4]](#ref-4) [[5]](#ref-5) to whisper-to-speech [[6]](#ref-6); one whisper converter uses a DNN regression mapping [[7]](#ref-7), 4 use signal processing, and none uses an adversarial term (Appendix). The paper adds a discriminator loss to a mean-squared-error term, taken from the group's [concurrent] enhancement GAN [[8]](#ref-8).

**State of the art:** on the same corpus the best later figure (2024) is 42.57% WER (48.83% without added simulated NAM data) from a sequence model with regression and CTC losses, trained toward simulated voiced speech and scored by the Whisper recognizer on a 13% random split [[2]](#ref-2); raw murmur scores 66.99% under that recognizer [[9]](#ref-9) against 69.3% for listeners here. A later same-lab study ran a DiscoGAN converter on this corpus but reported only MCD (6.65 dB, as listed in [[2]](#ref-2)) [[10]](#ref-10); no later work reports listener WER. Adversarial losses later spread to video-to-speech [[11]](#ref-11) [[12]](#ref-12) and articulatory synthesis (18.5% listener WER, one EMA speaker) [[13]](#ref-13).

Adversarial training already existed for conversion of voiced speech [[14]](#ref-14), but no converter of murmur, whisper or body-conducted speech used it (0 of 15, Appendix), and decoders from non-acoustic signals of the period used squared-error losses [[15]](#ref-15) [[16]](#ref-16) [[17]](#ref-17); the other adversarial whisper converters of the period are [concurrent]: [[18]](#ref-18) and the same group's MMSE DiscoGAN (MLSLP workshop 2018). The authors claim "the first attempt of its kind" (Sec. 1), and the population above confirms it against prior work: ahead as a first demonstration of the design. The gain repeats across all six context lengths (Fig. 2) and larger training sets (Fig. 3), with 31 listeners. The comparison is controlled: generator and baseline share architecture, data and features (Sec. 3.1), giving the 29.83-point WER drop and 54.2% relative MOS gain (Table 1, Fig. 4), but over a weak network, not the field's converter (Table 1 has no GMM row).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One female speaker (per later users of the corpus), 421 read sentences in murmur and whisper | Read sentences, one speaker per corpus | – | standard |
| M02 Training-only supervision | Adversarial loss with a mean-squared-error term on the mapping | Maximum-likelihood GMM mapping, 10 of 15 prior converters (10) | – | ahead |
| M03 Training and adaptation | Speaker-dependent, 400 training sentences | Speaker-dependent parallel training | – | standard |
| M04 Use-time action | Deliberate murmur, offline | Deliberate murmur or whisper | – | standard |
| M05 Sensors | NAM microphone with simultaneous whisper channel | NAM microphone behind the ear | – | standard |
| M06 Processing and decoding | Three-layer frame mapping of mel-cepstra, 9-frame context | Frame-wise spectral mapping | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Whisper, no F0 | Speech or whisper output | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Simultaneously recorded whisper | Parallel recording | – | standard |
| M12 Evaluation | Listener WER on eight randomly played utterances (allocation per system unstated), MOS with 95% intervals, MCD and PESQ in figures | Listener ratings or transcription | – | standard |
| M13 Device and cost | Laboratory recording | Laboratory sensors | – | standard |

## Where the claims outrun the evidence

- "State-of-the-art mapping techniques" (Abstract) and "state-of-the-art DNN-based systems" (Sec. 4) name the authors' own baseline. The field's established NAM-to-whisper converter is the maximum-likelihood GMM [[4]](#ref-4) [[5]](#ref-5), and a 2017 articulatory study ran GMM, DNN and RNN mappings side by side on one corpus (MCD 5.84, 5.74 and 5.56 dB) [[17]](#ref-17); whisper conversion also had a DNN mapping [[7]](#ref-7), as [concurrent] [[19]](#ref-19) notes. Without a GMM row the 29.83-point gain is measured against a network that barely beats raw murmur (65.5% vs 69.3%, Table 1).
- The baseline's MCD and PESQ deteriorate as training utterances increase (Sec. 3.2.2, Fig. 3); WER is measured only at 400 training utterances. The authors attribute this, with a "may", to the absence of adversarial training; a regression network that degrades with more parallel data, reusing the generator's hyper-parameters (Sec. 3.3), points to a training problem, which likely inflates the adversarial gain.
- The 9-frame context is chosen from Fig. 2 scores computed on an unstated set (Sec. 3.2.1), so selection on the 21 test sentences is not excluded.
- One speaker [[2]](#ref-2), one training run per system, no significance test on WER or the objective scores; only MOS carries 95% confidence intervals (Fig. 4), and MCD and PESQ appear only as plots. The authors say the message is recovered only "to a certain extent" (Sec. 3.3).

## What the field needs next

- M02: compare with a GMM converter and a tuned regression network, with several runs.
- M12: score the output with the recognizer and split of later work on the same corpus [[2]](#ref-2), next to listener WER.
- M01: test more than one murmuring speaker; the corpus holds one female speaker [[2]](#ref-2).

## Questions for the authors

- On which utterances are the Fig. 2 MCD and PESQ values computed?
- How many utterances per system did each listener transcribe?
- Was the regression network tuned separately from the generator, and why does it worsen with more data?
- Were several training runs made for each system?

## Appendix: literature search

M02, adversarial-loss-non-acoustic-to-speech (topic table extended for this review). Inclusion rule for this review: converters that turn non-audible murmur, whispered or other body-conducted unvoiced speech into audible speech or whisper audio, merged by real title, plus every converter the target cites; each classified by whether its mapping is trained with an adversarial loss. Excluded: electrolaryngeal and laryngectomee voiced-source input, recognizers, detection and speaker identification, corpora, analysis studies, overviews, text-to-speech, non-acoustic input; an adversarial term only inside an off-the-shelf vocoder does not count.

- Topic table counts (all signals): slot filled 31 unique studies; keyword matches 400 unique studies (tier: pattern match); usual design across that table, regression loss only, 129 of 400.
- Candidates for this review: 220 records from the five murmur and whisper conversion topic tables and a keyword search over the main text of every record; all 220 decided: 22 records of 12 prior unique studies, 4 records of 3 [concurrent] or date-unresolved studies, 2 records of the target, 24 records of later converters, 168 excluded.
- Prior population (first public before 2018-03): 15 unique studies, the 12 above plus 3 whisper converters with no record in the collection, labelled from their account in [[19]](#ref-19) (Ahmadi 2008, [[7]](#ref-7), McLoughlin 2015). Adversarial loss 0 of 15; GMM or GMM-HMM mapping fitted by maximum likelihood 10 of 15; DNN regression 1 of 15; signal processing 4 of 15 (confirmed; 11 main texts checked; the 2002 study with no source text predates GANs).
- [concurrent] (2018-03 to 2019-03): 4 studies, 2 adversarial ([[18]](#ref-18); MMSE DiscoGAN, MLSLP 2018, with no record in the collection).
- Non-acoustic decoders in the same table before 2018-02: 0 of 44 with an adversarial term at any stage (confirmed).
- Keyword matches over the main text of the whole collection for murmur, whisper or body-conducted conversion terms together with adversarial, GAN or discriminator: 35 records, none first public before 2018-03.
- Papers read in full for this topic: [[4]](#ref-4), [[3]](#ref-3), [[6]](#ref-6), [[19]](#ref-19) (priors), [[2]](#ref-2) (state of the art); earlier entries of the table: [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13).
- Converters scored on CSTR NAM TIMIT Plus: 0 before the target; 4 studies use the corpus besides its 2012 release (the target, [[10]](#ref-10) known from Table 1 of [[2]](#ref-2), [[2]](#ref-2) and [[9]](#ref-9)).
- Known-item recall (converters the target cites): 4 of 4, recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shah, N., Shah, N. J., Patil, H. A. “Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion.” *Proc. Interspeech 2018*, 2018, 3157-3161. doi:[10.21437/Interspeech.2018-1565](https://doi.org/10.21437/Interspeech.2018-1565). [wiki: isca-shah18b-gannam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah18b-gannam/article.md) [wiki: isca-shah18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah18b_interspeech/article.md)
2. <a id="ref-2"></a>Shah, N., Karande, S., Gandhi, V. “Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models.” *Proc. Interspeech 2024*, 2024, 2470-2474. doi:[10.21437/Interspeech.2024-672](https://doi.org/10.21437/Interspeech.2024-672). arXiv:[2407.18541](https://arxiv.org/abs/2407.18541). [later] [wiki: arxiv-2407.18541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.18541/article.md) [wiki: isca-shah24-namssl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah24-namssl/article.md)
3. <a id="ref-3"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
4. <a id="ref-4"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Proc. Interspeech 2006 - ICSLP*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion) [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
5. <a id="ref-5"></a>Toda, T., Nakamura, K., Sekimoto, H., Shikano, K. “Voice conversion for various types of body transmitted speech.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2009, 3601-3604. doi:[10.1109/ICASSP.2009.4960405](https://doi.org/10.1109/ICASSP.2009.4960405). [wiki: doi-10.1109-icassp.2009.4960405](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2009.4960405/article.md)
6. <a id="ref-6"></a>Tran, V., Bailly, G., Lœvenbruck, H., Toda, T. “Improvement to a NAM-captured whisper-to-speech system.” *Speech Communication*, 2010, 52(4), 314-326. doi:[10.1016/j.specom.2009.11.005](https://doi.org/10.1016/j.specom.2009.11.005). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improvement-to-a-nam-captured-whisper-to-speech-system) [wiki: doi-10.1016-j.specom.2009.11.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.005/article.md) [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md) [wiki: w-2246823171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w-2246823171/article.md)
7. <a id="ref-7"></a>Janke, M., Wand, M., Heistermann, T., Schultz, T., Prahallad, K. “Fundamental frequency generation for whisper-to-audible speech conversion.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2014, 2579-2583. doi:[10.1109/ICASSP.2014.6854066](https://doi.org/10.1109/ICASSP.2014.6854066).
8. <a id="ref-8"></a>Soni, M. H., Shah, N., Patil, H. A. “Time-Frequency Masking-Based Speech Enhancement Using Generative Adversarial Network.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 5039-5043. doi:[10.1109/ICASSP.2018.8462068](https://doi.org/10.1109/ICASSP.2018.8462068). [concurrent]
9. <a id="ref-9"></a>Shah, N., Karande, S., Gandhi, V. “Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890101](https://doi.org/10.1109/ICASSP49660.2025.10890101). arXiv:[2412.18839](https://arxiv.org/abs/2412.18839). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset) [wiki: arxiv-2412.18839](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.18839/article.md)
10. <a id="ref-10"></a>Malaviya, H., Shah, J., Patel, M., Munshi, J., Patil, H. A. “Mspec-Net: Multi-Domain Speech Conversion Network.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 7764-7768. doi:[10.1109/ICASSP40776.2020.9052966](https://doi.org/10.1109/ICASSP40776.2020.9052966). [later]
11. <a id="ref-11"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction Using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). arXiv:[1906.06301](https://arxiv.org/abs/1906.06301). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
12. <a id="ref-12"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks) [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
13. <a id="ref-13"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
14. <a id="ref-14"></a>Kaneko, T., Kameoka, H., Hiramatsu, K., Kashino, K. “Sequence-to-Sequence Voice Conversion with Similarity Metric Learned Using Generative Adversarial Networks.” *Proc. Interspeech 2017*, 2017, 1283-1287. doi:[10.21437/Interspeech.2017-970](https://doi.org/10.21437/Interspeech.2017-970).
15. <a id="ref-15"></a>Ephrat, A., Halperin, T., Peleg, S. “Improved Speech Reconstruction from Silent Video.” *Proc. IEEE International Conference on Computer Vision Workshops (ICCVW)*, 2017, 455-462. doi:[10.1109/ICCVW.2017.61](https://doi.org/10.1109/ICCVW.2017.61). arXiv:[1708.01204](https://arxiv.org/abs/1708.01204). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improved-speech-reconstruction-from-silent-video) [wiki: arxiv-1708.01204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01204/article.md)
16. <a id="ref-16"></a>Akbari, H., Arora, H., Cao, L., Mesgarani, N. “Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 2516-2520. doi:[10.1109/ICASSP.2018.8461856](https://doi.org/10.1109/ICASSP.2018.8461856). arXiv:[1710.09798](https://arxiv.org/abs/1710.09798). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video) [wiki: arxiv-1710.09798](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.09798/article.md)
17. <a id="ref-17"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Proc. Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17-magdeep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17-magdeep/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md)
18. <a id="ref-18"></a>Pascual, S., Bonafonte, A., Serrà, J., Gonzalez, J. A. “Whispered-to-voiced Alaryngeal Speech Conversion with Generative Adversarial Networks.” *Proc. IberSPEECH 2018*, 2018, 117-121. doi:[10.21437/IberSPEECH.2018-25](https://doi.org/10.21437/IberSPEECH.2018-25). arXiv:[1808.10687](https://arxiv.org/abs/1808.10687). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whispered-to-voiced-alaryngeal-speech-conversion-with-generative-adversarial-networks) [wiki: arxiv-1808.10687](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1808.10687/article.md)
19. <a id="ref-19"></a>Meenakshi, G. N., Ghosh, P. K. “Whispered Speech to Neutral Speech Conversion Using Bidirectional LSTMs.” *Proc. Interspeech 2018*, 2018, 491-495. doi:[10.21437/Interspeech.2018-1487](https://doi.org/10.21437/Interspeech.2018-1487). [concurrent] [wiki: isca-meenakshi18-whisper2neutral](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meenakshi18-whisper2neutral/article.md) [wiki: isca-meenakshi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meenakshi18_interspeech/article.md)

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
- [`components/M02/adversarial-loss-non-acoustic-to-speech.csv`](../../components/M02/adversarial-loss-non-acoustic-to-speech.csv): M02 topic "adversarial-loss-non-acoustic-to-speech", every candidate paper with its decision (31 slot-filled, 400 pattern match, usual design in 129, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [End-to-End Silent Speech Recognition with Acoustic Sensing](../end-to-end-silent-speech-recognition-with-acoustic-sensing/) (2021). Standard on sensing and decoding: phone-sonar phase features and an attention decoder work on 54 mouthed sentences of 29 words; the cross-user claim rests on tuning data that include the test users.
- [EarCommand: "Hearing" Your Silent Speech Commands In Ear](../earcommand-hearing-your-silent-speech-commands-in-ear/) (2022). Earphone SSI senses ear-canal deformation with inaudible in-ear echoes to recognize silently mouthed commands; abstract reports 10.02% WER on 32 word commands and 12.33% on 25 sentence commands.
- [Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces](../ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in/) (2022). Eight silicon strain channels and a 3D CNN are standard; two pooled speakers and no seeds put the test behind; a held-out set reaches 56% before adaptation.
- [EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing](../echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic/) (2023). Glasses-mounted inaudible FMCW sonar recognizes silent speech from facial skin echoes: 4.5% WER on 31 commands and 6.1% on connected digits in 12 users, with walking/noise tests and a 73.3 mW demo.
- [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/) (2023). WESPER cuts cloud-ASR WER on whisper from 44.7% to 26.7%, with no shared test against earlier converters; pair-free training was not new, and a recognizer fine-tuned on whisper gets 13.8%.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor and decoder: one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
