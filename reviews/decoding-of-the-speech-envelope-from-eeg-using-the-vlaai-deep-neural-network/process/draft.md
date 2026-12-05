# Decoding of the speech envelope from EEG using the VLAAI deep neural network

Accou B, Vanthornhout J, Van hamme H, Francart T. Scientific Reports, 2023 (bioRxiv preprint 2022). [doi:10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2) · [bioRxiv:10.1101/2022.09.28.509945](https://doi.org/10.1101/2022.09.28.509945)

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06, a deep convolutional network with an output-context layer) and the training regime (M03, one decoder pooled over 80 subjects, then fine-tuned per subject); both are standard against 18 earlier EEG envelope decoders, and its broader evaluation (M12) is standard too (Appendix). The 52% gain over a linear decoder is measured against a weak baseline: one 500 ms decoder shared by all subjects, while the network spans up to 2.19 s of EEG, and no ablation step gives a linear model that span (§Ablation). The claimed new state of the art did not hold in a [later] retraining, where VLAAI scored below the CNN baseline it beat here [[2]](#ref-2). The fine-tuning curve is the useful result: about 5 minutes of a new listener's data improve a pooled envelope decoder, a design absent from the 18 earlier decoders (Appendix). The "no decline" on unseen subjects compares different people, not one model's loss on the same listeners.

## Against the field, component by component

### M06 Decoding: deep network with output context

**Usual approach:** Of 18 earlier envelope decoders from listening EEG, 14 are linear backward decoders or CCA, typically fitted per subject in the delta band (0.5 until 4 Hz in the same group [[3]](#ref-3)); 3 already use neural networks [[4]](#ref-4), [[5]](#ref-5) (Appendix). The paper goes deeper and wider: four stacked blocks on EEG high-passed at 0.5 Hz only (§Preprocessing).

**State of the art:** A [later] 2024 transformer reaches mean r = 0.167 on DTU trials unseen in training; in the same pipeline the retrained VLAAI reaches 0.107 and the CNN 0.151 [[2]](#ref-2). The paper's DTU median of 0.17 (Fig. 4) is not comparable with those means.

Neural-network reconstruction is prior work [[4]](#ref-4), [[5]](#ref-5), and the authors credit de Taillez et al. with first using previous predictions (Discussion). The ablation confounds depth with span: the block formula (§VLAAI) gives 35 samples (0.55 s) of EEG per block (inference), so the 10% gain from one to four blocks (§Ablation) also quadruples the window, while the linear baseline keeps 500 ms. The authors concede it is "trained subject-independently with negative Pearson r as a loss function". Verdict: standard.

### M03 Training: pooled model, per-subject fine-tuning

**Usual approach:** Fifteen of the 18 earlier decoders train one model per subject, as the same group did on a 15-min story [[3]](#ref-3); 3 pool subjects and test unseen ones, among them the same group's LSTM [[6]](#ref-6); none fine-tunes a pooled envelope decoder (pattern match, Appendix). Inter-subject fine-tuning of an EEG CNN for imagined speech was already reviewed in 2021 [[7]](#ref-7).

**State of the art:** A [later] same-group model raises median r from 0.1992 to 0.2270 by per-subject fine-tuning on held-out stories of seen subjects, without a data-amount sweep [[8]](#ref-8); the paper's 0.18 to 0.25 on 26 unseen subjects (Abstract) has no counterpart there or among the 18 earlier decoders (Appendix).

The sweep up to 120 minutes per subject (Fig. 7) is the practical answer clinical use needs. It stays standard: the step predates it in EEG decoding [[7]](#ref-7) and is shown on one corpus with no reported seeds.

### M12 Evaluation: unseen subjects and a second corpus

**Usual approach:** Fifteen of the 18 earlier decoders score held-out segments of the training subjects; 3 test unseen subjects [[6]](#ref-6), [[5]](#ref-5); none tests a second corpus (pattern match, Appendix).

**State of the art:** The same group's [later] model scores 0.1992 on seen and 0.1301 on unseen subjects of the challenge data [[8]](#ref-8), a 35% drop (inference), where this paper reports 0.19 to 0.18.

Testing 26 held-out subjects and Danish DTU listeners without retraining exceeds the field's default, but seen and unseen subjects are different people, so p = 0.23 (§Generalization) compares groups. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to stories | Listening | – | standard |
| M02 Training-only supervision | Gammatone envelope | Speech envelope | – | standard |
| M03 Training and adaptation | Pooled, then fine-tuned | Per subject (of 18) (pattern match 15) | 0.227 r, 2025 [[8]](#ref-8) | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | BioSemi scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | Deep CNN, output context | Linear decoder (of 18) (pattern match 14) | 0.167 r DTU, 2024 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Envelope | Envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus envelope | Stimulus envelope | – | standard |
| M12 Evaluation | Unseen subjects, DTU | Same subjects (of 18) (pattern match 15) | 0.1301 r unseen, 2025 [[8]](#ref-8) | standard |
| M13 Device and cost | Laboratory, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "New state-of-the-art" (Conclusion) rests on one corpus and a lone run per model with no seeds reported, and a [later] retraining reversed the VLAAI-CNN order [[2]](#ref-2).
- The subject-specific linear decoders use 250 ms on broadband EEG (§Linear decoder), not the delta band the same group chose in 2018 [[3]](#ref-3); the 55% fine-tuned gain (§Finetuning) is measured against them.
- Unfine-tuned VLAAI scores 0.18 against 0.16 in Results (Fig. 7) but 0.19 against 0.16 in the Discussion; the DTU gain is 61% in Results and 62% in the Fig. 5 legend.
- The 3200-subject extrapolation to r = 0.30 (Fig. 6) is a fitted curve the authors call "merely indicative".

## What the field needs next

- M06: linear and CNN decoders with the same 2.19 s span and band as VLAAI, to separate depth from context.
- M12: comparisons on the same listeners held out versus trained, with seeds and a shuffled-envelope null.
- M03: the fine-tuning sweep on a second corpus and on hearing-impaired listeners, the clinical target the authors name.
- M06: look-ahead as a constraint: 2.19 s of future EEG (§VLAAI) rules out low-latency attention decoding.

## Questions for the authors

- How many runs and seeds lie behind each model, and what is the spread of the median r?
- Which validation quantity drove early stopping, and was an epoch limit set?
- How do the linear decoders score in the delta band with a window as long as the network's span?
- Which subjects formed each subset of the subject-count experiment, and was it repeated with other draws?

## Appendix: literature search

- M06 eeg-speech-envelope-decoder-architecture. Inclusion rule: decoders that reconstruct the speech envelope (or relate continuous speech features to EEG) from scalp or ear EEG during listening: linear backward decoders and CCA, neural-network reconstruction, neural-network match/mismatch; attention decoding counts when it works through envelope reconstruction; forward-only neurophysiology, phase or coherence analyses, reviews, toolboxes, intracranial recordings, production tasks and isolated-phoneme classification excluded; versions merged. Prior = before 2022-03; [concurrent] 2022-03 to 2023-03; [later] after (target first public 2022-09, bioRxiv). Ledger: pattern match 165 unique studies (211 folders). Screen of every folder up to 2023-03: include 20, exclude 24, merged 6, target 2, later 164, unclassified 0; 18 prior and 2 [concurrent] included, 2 added from outside the pattern. Designs among the 18 prior (pattern match, screened): linear backward decoder or CCA 14, neural-network envelope reconstruction 3, neural-network match/mismatch 1. Same-group priors: [[3]](#ref-3), [[6]](#ref-6) and two further linear-decoder studies. Cited by the target and described through its citation: de Taillez et al. 2017 (prior), Thornton et al. 2022 ([concurrent]). Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2). Known-item recall 1.0 (6 of 6).
- M03 eeg-speech-envelope-decoder-subject-training. Inclusion rule: the M06 population. Among the 18 prior: one decoder per subject 15, pooled and tested on unseen subjects 3, pooled decoder fine-tuned per subject 0 (full-text pattern, snippets read). Whole-wiki full-text scan for fine-tuning to each, new or target subject up to 2022: 11 folders; EEG decoding hits are a 2017 CNN study suggesting it, a 2021 review describing inter-subject fine-tuning for imagined speech [[7]](#ref-7), a 2022 imagined-speech study and the target. Read in full: [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8). Known-item recall 1.0.
- M12 eeg-speech-envelope-decoder-evaluation. Inclusion rule: the M06 population. Among the 18 prior: held-out segments of training subjects 15, unseen subjects 3, second corpus not used in training 0 (full-text pattern; its one hit is the DTU dataset paper itself). Read in full: [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network.bib](decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network.bib).

1. <a id="ref-1"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Target. First public as bioRxiv preprint 10.1101/2022.09.28.509945 (2022-09-30); journal version 2023-01-16. [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
2. <a id="ref-2"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28, 23312165241282872. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). Later; retrains VLAAI and the baselines on SparrKULee and evaluates on DTU. [later] [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md) [wiki: pmc-11489951-adt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt/article.md) [wiki: pmc-11489951-adt-envelope](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt-envelope/article.md)
3. <a id="ref-3"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Same-group prior; cited by the target. [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
4. <a id="ref-4"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O’Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9(1), 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; cited by the target. [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
5. <a id="ref-5"></a>Zhang, Z., Zhang, G., Dang, J., Wu, S., Zhou, D., Wang, L. “EEG-Based Short-Time Auditory Attention Detection Using Multi-Task Deep Learning.” *Interspeech 2020*, 2020, 2517-2521. doi:[10.21437/Interspeech.2020-2013](https://doi.org/10.21437/Interspeech.2020-2013). Prior; not cited by the target. [wiki: isca-zhang20t_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang20t_interspeech/article.md)
6. <a id="ref-6"></a>Monesi, M. J., Accou, B., Francart, T., Van hamme, H. “Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model.” *Interspeech 2021*, 2021, 526-530. doi:[10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336). Same-group prior; cited by the target. [wiki: isca-monesi21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21_interspeech/article.md) [wiki: isca-monesi21-eeglstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21-eeglstm/article.md)
7. <a id="ref-7"></a>Panachakel, J. T., Ramakrishnan, A. G. “Decoding Covert Speech From EEG-A Comprehensive Review.” *Frontiers in Neuroscience*, 2021, 15, 642251. doi:[10.3389/fnins.2021.642251](https://doi.org/10.3389/fnins.2021.642251). Prior review; describes inter-subject fine-tuning of an EEG CNN for imagined speech (Cooney et al.). [wiki: pmc-8116487-coverteeg-review](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-coverteeg-review/article.md) [wiki: pmc-8116487-covertrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-covertrev/article.md)
8. <a id="ref-8"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Later; same group; preprint Research Square 10.21203/rs.3.rs-5013011/v1 (2024-10). [later] [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md)
