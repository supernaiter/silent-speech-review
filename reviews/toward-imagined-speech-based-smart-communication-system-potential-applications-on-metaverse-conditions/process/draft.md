# Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions

Seo-Hyun Lee, Young-Eun Lee, Seong-Whan Lee. 2022 10th International Winter Conference on Brain-Computer Interface (BCI), 2022. [doi:10.1109/BCI53720.2022.9734827](https://doi.org/10.1109/BCI53720.2022.9734827) [arXiv:2112.08569](https://arxiv.org/abs/2112.08569)

## Verdict

At first public (December 2021) the paper's [[1]](#ref-1) 46.54% thirteen-class result (chance 7.7%) had no shared measure: the only earlier figure on these twelve words plus rest is the group's own offline 20.4% with CSP and a random forest [[2]](#ref-2), and the binary 75.56% for "help me" against rest only matches the 75.9% that a 2018 no-against-rest BCI reached online with twelve participants in the loop [[3]](#ref-3); today the same word set reaches 60.63% offline [[4]](#ref-4) [later]. The one changed component, operation (M13), is standard: 30 of 34 earlier imagined-speech EEG decoders classify cue-locked epochs offline, and both steps beyond that, replaying recorded EEG into an application and windowing a continuous recording, came earlier [[5]](#ref-5) [[6]](#ref-6). The "pseudo-online" windows sit inside each cued 2-s trial, so onset, idle state and latency are not tested (§III.B). The paper's own CSP and SVM pipeline scores 46.27% on the same protocol when run offline by the group later [[4]](#ref-4), so on the evidence given the windowed voting shows no gain<!--calc-->. The metaverse and smart-home claims rest on a demonstration whose drive (live or replayed EEG) is not described.

## Against the field, component by component

### M13 Device and operation: pseudo-online windowed decoding and a virtual assistant

**Usual approach:** Of 34 imagined-speech EEG decoders first public before June 2021, 30 classify cue-locked epochs offline, 2 run online with the participant receiving feedback [[3]](#ref-3) [[7]](#ref-7), and 2 simulate operation on recorded EEG [[5]](#ref-5) [[6]](#ref-6) (Appendix). The paper slides 1000-ms windows in 100-ms steps and plays the most frequent label of each 2000-ms epoch as sound (Fig. 2).

**State of the art:** At the time, the best online result was 75.9% for imagined "no" against rest in 12 participants with 10-s trials, and 69.3% for "yes" against "no" (2018) [[3]](#ref-3). Offline, Diff-E reaches 60.63% on 22 participants of the same protocol (2023) [[4]](#ref-4) [later].

The binary result, 75.56%, ties the 2018 online figure but under easier conditions: decisions come from cue-locked trials, no participant sees feedback, and the test set holds 20 trials per class from one random 80/20 split (Sec. II.C). Singh and Gumaste had already driven a computer interface by replaying recorded test trials, reporting 21 bits per minute [[5]](#ref-5); Hernandez-del-Toro et al. had detected imagined-word segments in continuous EEG, the step the paper leaves for later (Sec. III.B) [[6]](#ref-6). The virtual smart home is not new either: the same department built one with 36 objects driven by ERP selection combined with speech imagery, at 88.1% [[8]](#ref-8), uncited. The authors themselves call the analysis pseudo-online (Sec. III.C) and the demonstration "very basic and preliminary" (Sec. II.A). Verdict: standard. With only two online priors, the condition for behind (three) is not met, but the gap to them is the whole closed loop.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words and phrases | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class-label supervision | – | standard |
| M03 Training and adaptation | Per-subject classifier on 80 trials per class | Per-subject training | – | standard |
| M04 Use-time action | Cued imagined speech, 12 words plus rest, 9 subjects | Cued imagined speech, closed set | – | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | High-gamma (30-120 Hz) CSP features, SVM | Hand-crafted features with a shallow classifier | 60.63%, same 13 classes, offline [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | Closed set, no language model | No lexicon | – | not applicable |
| M08 Output | Class label played as a sound | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue as reference | – | standard |
| M12 Evaluation | One random 80/20 split per subject, 20 test trials per class | Offline split on recorded trials | – | standard |
| M13 Device and cost | Pseudo-online: 1-s windows inside each cued 2-s trial, majority vote; virtual-assistant demo | Of 34 prior: offline cue-locked epochs (30) | 75.9%, no vs rest, online, 12 participants [[3]](#ref-3) | standard |

## Where the claims outrun the evidence

- "Brain-to-speech" (Sec. I, Sec. IV) is a class label played as audio (Fig. 2). Mohanchandra and Saha proposed exactly this, classified subvocalized words driving a synthesizer, in 2016 [[9]](#ref-9); the label does not imply speech synthesis.
- The windowed voting has no control. Table I gives no whole-epoch accuracy on the same split, while the group's later offline run of the same CSP and SVM on this protocol gives 46.27% [[4]](#ref-4) [later], level with 46.54%<!--calc-->.
- The decoder uses 30-120 Hz scalp EEG (Sec. II.C) with no stated EOG or EMG removal; the 2018 online study removed EMG and motor channels and kept 74.38% [[3]](#ref-3), and Diff-E removes both artifacts on the same protocol [[4]](#ref-4).
- "Thirteen words/phrases" (§II.B) lists twelve; the thirteenth class is rest, which also makes the binary pair imagery against rest rather than word against word (§II.C).
- The onset claim rests on one epoch of one subject with no test (Fig. 3, Sec. III.B). With 40 binary test trials, 26 correct is the one-sided 5% threshold, which Subject 7 meets exactly at 65%<!--calc-->.

## What the field needs next

- M13: run the thirteen-class decoder online with free-running onset, reporting latency, false activations during rest and accuracy against the 2018 online binary baseline.
- M06: report whole-epoch and windowed accuracy on identical splits, with and without EMG removal, so that any gain from windows is separable from muscle activity.
- M12: repeat the 80/20 split or use session-wise hold-out, and give per-class confusion for the twelve words.

## Questions for the authors

- Was the virtual-assistant demonstration driven by live EEG, by replayed decoder outputs, or scripted?
- Do the 1000-ms windows ever cross trial boundaries, and how is rest handled in continuous playback?
- Which artifact handling was applied to the 30-120 Hz band?
- Are the nine subjects a subset of the 22 recorded under the same ethics approval, and how were they chosen?
- What is the whole-epoch accuracy of the same classifier on the same split?

## Appendix: literature search

M13 online-imagined-speech-eeg. Inclusion rule: scalp-EEG decoders of imagined, inner, covert or subvocalized speech (words, phrases, syllables, vowels, tones, or imagery against rest), merged by title into studies; reviews, data descriptors, neural analyses without a decoder, subject identification, simulations, intracranial, MEG, fNIRS-only and non-EEG sensors excluded. Prior = first public before 2021-06-16; [concurrent] to 2022-06-16. Design compared: online with the participant in the loop; simulated on recorded EEG; offline classification of cue-locked epochs. Counts: the topic table's keyword matches (pattern match) cover 167 unique studies (main text); this screen took 487 records (the table's candidates, every record naming imagined, inner, covert or silent speech with EEG, and the target's cited decoders), each given an include or exclude decision. Prior population 34 studies, all classified: offline epochs 30, online 2, simulated 2; 15 [concurrent] studies included, not classified. The target's reference numbers 5, 13 and 15 (same group) are outside the collection, unclassified and excluded from the count. Known-item recall: 1 of 1 cited decoders in the collection found (the topic table's earlier run: 0.5). Read in full: [[3]](#ref-3), [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [toward-imagined-speech-based-smart-communication-system-potential-applications-on-metaverse-conditions.bib](toward-imagined-speech-based-smart-communication-system-potential-applications-on-metaverse-conditions.bib).

1. <a id="ref-1"></a>Lee, S., Lee, Y., Lee, S. “Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022. doi:[10.1109/BCI53720.2022.9734827](https://doi.org/10.1109/BCI53720.2022.9734827). arXiv:[2112.08569](https://arxiv.org/abs/2112.08569). Target. arXiv v3, 7 February 2022; v1 16 December 2021 has the same headline numbers. [wiki: arxiv-2112.08569](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.08569/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *arXiv*, 2020. arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-imagined-speech-using-siamese-neural-network) [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)
3. <a id="ref-3"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *University of Toronto (PhD thesis)*, 2018. <http://hdl.handle.net/1807/97898> [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
4. <a id="ref-4"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Interspeech 2023*, 2023. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
5. <a id="ref-5"></a>Singh, A., Gumaste, A. “Decoding Imagined Speech and Computer Control using Brain Waves.” *Journal of Neuroscience Methods*, 2021, 358, 109196. doi:[10.1016/j.jneumeth.2021.109196](https://doi.org/10.1016/j.jneumeth.2021.109196). arXiv:[1911.04255](https://arxiv.org/abs/1911.04255). [wiki: arxiv-1911.04255](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04255/article.md)
6. <a id="ref-6"></a>Hernández-Del-Toro, T., Reyes-García, C. A., Villaseñor-Pineda, L. “Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals.” *Biomedical Signal Processing and Control*, 2021, 65, 102351. doi:[10.1016/j.bspc.2020.102351](https://doi.org/10.1016/j.bspc.2020.102351). arXiv:[2105.04294](https://arxiv.org/abs/2105.04294). [wiki: arxiv-2105.04294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.04294/article.md)
7. <a id="ref-7"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI.” *PLOS ONE*, 2019, 14(3), e0212620. doi:[10.1371/journal.pone.0212620](https://doi.org/10.1371/journal.pone.0212620). [wiki: doi-10.1371-journal.pone.0212620](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0212620/article.md)
8. <a id="ref-8"></a>Kim, H., Lee, M., Lee, M. “A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task.” *arXiv*, 2020. arXiv:[2002.01116](https://arxiv.org/abs/2002.01116). [wiki: arxiv-2002.01116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.01116/article.md)
9. <a id="ref-9"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1(1), 3. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech) [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
