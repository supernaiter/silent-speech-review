# Deep Neural Network Frontend for Continuous EMG-based Speech Recognition

Michael Wand, Jürgen Schmidhuber. Interspeech 2016, pp. 3032-3036, 2016. [doi:10.21437/Interspeech.2016-340](https://doi.org/10.21437/Interspeech.2016-340)

## Verdict

At publication the best system [[1]](#ref-1) was level with the best earlier results on the same EMG-UKA small sessions: 19.5% WER on the 12 trial sessions against 20.88% for the group's own GMM recognizer [[2]](#ref-2), and about 23.0% over all 61 sessions against 22.82% [[3]](#ref-3)<!--calc-->; no later work reports a session-dependent result on these sessions (Appendix), and today's best EMG word recognition, 3.7% WER, comes from another corpus [[4]](#ref-4). The one changed component, neural-network posteriors in place of Gaussian mixtures in the HMM recognizer (M06), is ahead as a first demonstration for EMG: none of the 16 earlier EMG word recognizers used a neural emission model (Appendix), although the same hybrid had already been applied to silent articulography [[5]](#ref-5). The paper's own comparison holds on 49 evaluation sessions with paired tests (Sec. 6.3), but it is a comparison against a weak baseline: its GMM recognizer with bundled phonetic features scores 22.5% on the trial sessions where the group had published 20.88%, so most of the 13% relative gain is recovered ground. The abstract overstates the phone-model gain: "more than 32% relative" is the development-set figure (Sec. 6.1), while the evaluation set gives 21% (Table 2)<!--calc-->. Everything is audible speech (Sec. 3), so the closing claim about silent speech recognizers (Sec. 7) is untested.

## Against the field, component by component

### M06 Decoder: neural emission model in an EMG word recognizer

**Usual approach:** 13 of 16 earlier EMG recognizers that decode word sequences use continuous-density Gaussian-mixture HMMs, most with bundled phonetic feature streams [[6]](#ref-6), and the other group active then moved to subspace GMMs [[7]](#ref-7); none uses neural-network posteriors (Appendix). The paper keeps features, LDA, alignments, trees and decoder, and swaps only the emission model for a four-layer, 200-unit tanh network trained on 40 sentences per session (Sec. 5).

**State of the art:** in 2016 the best results on these sessions were 20.88% WER on the 12 trial sessions [[2]](#ref-2) and 22.82% on the 61 small sessions [[3]](#ref-3), both GMM systems; the paper reaches 19.5% and 23.8% on its two subsets (Table 2) and no later work reports these sessions. The group's [later] session-independent hybrid reports 18.8% against 30.6% for GMMs [[8]](#ref-8); on another corpus, end-to-end recognition reaches 3.7% WER on audible EMG [[4]](#ref-4).

The verdict is ahead under the first-demonstration rule. The group's 2014 network study stayed at frame-level classification (Sec. 2), and among recognizers on other articulatory signals the hybrid was already in use: silent EMA recognition decoded DNN posteriors [[9]](#ref-9), and speaker-dependent EMA recognition fell from 42.0% and 40.9% to 38.2% and 36.5% phone error with a DNN [[5]](#ref-5). The paper's 12.5% relative BDPF gain on the evaluation set is of that size<!--calc-->. New for EMG is that an unregularized network without pretraining (Sec. 5) trains from the 40 sentences of one session without losing to the GMM.

The gain is matched in labels and data, as both frontends share trees, alignments and training sentences (Sec. 5), while each gets its own LDA cutoff tuned on development data (Sec. 6.1). The phone-model result is the stronger finding: a context-independent DNN at 26.5% beats the GMM with bundled features at 27.2% on the evaluation set (Table 2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read sentences | Audible read sentences | – | standard |
| M02 Training-only supervision | Audio-derived phone alignments | Audio-derived alignments | – | standard |
| M03 Training and adaptation | Session-dependent, 40 sentences | Session-dependent (group default) | – | standard |
| M04 Use-time action | Audible speech only | One speaking mode | – | standard |
| M05 Sensors | 5 of 6 EMG channels, 600 Hz | EMG-UKA electrode layout | – | standard |
| M06 Processing and decoding | DNN posteriors (4 x 200 tanh) in the HMM | Gaussian-mixture HMM, of 16 prior EMG word recognizers (13) | No later result on these sessions; best prior [[2]](#ref-2) (2014): 20.88% WER, 12 trial sessions | ahead |
| M07 Lexicon and LM | Trigram LM, 108 test words | Trigram LM over test words (group default) | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read prompts | Read prompts | – | standard |
| M12 Evaluation | Mean WER, 49 eval sessions, paired t-test | Offline mean WER per session | – | standard |
| M13 Device and cost | Wired, offline | Wired, offline | – | not applicable |

## Where the claims outrun the evidence

- Baseline strength. The GMM baseline with bundled features scores 22.5% on the 12 trial sessions (Table 2) where the group's 2014 decoder scored 20.88% [[2]](#ref-2); measured from that published number the DNN gain shrinks from 13% to about 7% relative, and over all 61 small sessions it disappears (about 23.0% against 22.82% [[3]](#ref-3))<!--calc-->. The recipes differ (42 against 45 phones, about 100 against 120 tree leaves; footnote 2, Sec. 5), and the paper does not compare them.
- Abstract against Table 2. "Evaluation set Word Error Rate improvements of more than 32% relative" (Abstract) is the development-set gain of Sec. 6.1; on the evaluation set the phone gain is 33.6% to 26.5%, 21% relative (Table 2)<!--calc-->.
- "Hardly any loss of accuracy" (Sec. 7) for phones instead of bundled features: on the evaluation set the DNN phone system is 2.7 points, 11% relative, worse than the DNN BDPF system<!--calc--> (Table 2), and that pair is never tested for significance (Sec. 6.3).
- "It is proven" (Sec. 6.2) rests on one development-set sweep over 12 sessions (Fig. 4), with the authors noting variability between DNN trainings (Sec. 6.1) and no repeated runs.
- Silent speech. Only audible EMG is used, as the authors state (Sec. 3); on multi-mode sessions the group's GMM recognizer had 48.29% WER on silent against 26.90% on audible speech [[3]](#ref-3), so the claim for other silent speech recognizers (Sec. 7) needs a silent-mode test.

## What the field needs next

- M06: a DNN against the best published GMM recipe on the same 61 sessions, with repeated trainings per session, to give the frontend gain with its spread.
- M04: the same comparison on silent EMG-UKA sessions, where frame targets are noisier.
- M06: phone DNN against BDPF DNN with a paired test on the evaluation sessions before dropping bundled features.

## Questions for the authors

- Why does the GMM system with bundled features reach 22.5% on the trial sessions where the 2014 decoder reached 20.88%, and which recipe change causes it?
- How many DNN trainings were run per session, and how large is the spread of session WER across them?
- What is the evaluation-set significance of phone DNN against BDPF DNN?

## Appendix: literature search

- M06, topic emg-word-recognizer-emission-model. Inclusion rule: surface-EMG speech recognizers that decode word sequences scored with WER, first public before 2016-03 (target first public 2016-09; [concurrent] 2016-03 to 2017-03; [later] after 2017-03), classified by the frame-level emission model feeding the decoder; isolated-word or frame classifiers without a word decoder, EMG-to-speech synthesis, reviews and non-EMG signals excluded from the count; versions merged; same-group papers counted as separate designs; non-EMG articulatory recognizers checked for novelty only.
- Counts: 7,345 slot-filled M06 (unique studies); 23 keyword matches (unique studies), every one given an include or exclude decision (3 prior members, the rest reviews, later synthesis or non-recognition work). Known-item recall of the keyword query over 10 known EMG word recognizers: 0.3, so the population was completed from the target's reference list, the EMG-UKA corpus papers and the surface-EMG studies of 2005-2016 in the collection.
- Filtered population: 16 prior EMG word recognizers (15 from one group). Emission model: Gaussian-mixture HMM named 13 (confirmed, unique studies), bundled phonetic feature streams with the density not named 1, HMM with the density not named 2, neural-network posteriors 0. Excluded from the count: isolated-word or isolated-unit classifiers (10), a system demonstration without WER, an articulatory-feature classifier, and three works the target cites without source text in the collection (its refs. 2, 5 and 12; ref. 5 is frame-level only). No [concurrent] EMG word recognizer.
- Counterexample check over the main text of the whole collection (EMG terms, word error rate and neural-network terms together): 133 keyword matches (unique studies); the 7 dated 2016 or earlier were each classified, and none is an EMG word recognizer with neural emissions before the target.
- Cross-signal check: neural-network posteriors decoded by an HMM in silent EMA recognition [[9]](#ref-9) and speaker-dependent EMA recognition [[5]](#ref-5), both 2015-09, prior.
- Matched-condition results on the EMG-UKA small sessions: [[2]](#ref-2) (12 trial sessions) and [[3]](#ref-3) (61 sessions); among the later studies that name the corpus, only [[8]](#ref-8) reports word error rates on its sessions, under session-independent training.
- Read for the verdict: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[9]](#ref-9), [[5]](#ref-5) (priors); [[4]](#ref-4) (state of the art, different corpus); [[8]](#ref-8) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [deep-neural-network-frontend-for-continuous-emg-based-speech-recognition.bib](deep-neural-network-frontend-for-continuous-emg-based-speech-recognition.bib).

1. <a id="ref-1"></a>Wand, M., Schmidhuber, J. “Deep Neural Network Frontend for Continuous EMG-based Speech Recognition.” *Proc. Interspeech 2016*, 2016, 3032-3036. doi:[10.21437/Interspeech.2016-340](https://doi.org/10.21437/Interspeech.2016-340). [wiki: isca-wand16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand16_interspeech/article.md)
2. <a id="ref-2"></a>Telaar, D., Wand, M., Gehrig, D., Putze, F., Amma, C., Heger, D., et al. “BioKIT - Real-time Decoder for Biosignal Processing.” *Proc. Interspeech 2014*, 2014, 2650-2654. doi:[10.21437/Interspeech.2014-567](https://doi.org/10.21437/Interspeech.2014-567). [wiki: isca-telaar14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-telaar14_interspeech/article.md)
3. <a id="ref-3"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Wang, J., Hahm, S., Mau, T. “Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition.” *Proc. 6th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT 2015)*, 2015, 79-85. doi:[10.18653/v1/W15-5114](https://doi.org/10.18653/v1/W15-5114). [wiki: doi-10.18653-v1-w15-5114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w15-5114/article.md)
6. <a id="ref-6"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341-353. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
7. <a id="ref-7"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
8. <a id="ref-8"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). [later] [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
9. <a id="ref-9"></a>Wang, J., Hahm, S. “Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training.” *Proc. Interspeech 2015*, 2015, 2415-2419. doi:[10.21437/Interspeech.2015-522](https://doi.org/10.21437/Interspeech.2015-522). [wiki: isca-wang15g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g_interspeech/article.md)
