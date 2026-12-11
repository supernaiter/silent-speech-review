# Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language

Muhammad Faisal, Sanaullah Manzoor. arXiv preprint, 2018. [arXiv:1802.05521](https://arxiv.org/abs/1802.05521)

## Verdict

There is no shared measure: the paper reports no lip-reading result on its Urdu corpus, only audio-only word accuracy of 62% (LSTM) on 10 Urdu words (Table 2) [[1]](#ref-1), whereas the closest earlier small-corpus lip reader for a language of the subcontinent reached 63.88% from video alone on 12 Marathi words from 10 speakers [[2]](#ref-2), and today LipNet, the network this paper re-implemented, reaches 84.6% on 500 Bengali words [[3]](#ref-3) while Urdu letter reading reports 81.97% on unseen data [[4]](#ref-4). The one changed component, the corpus (M01), is standard: 10 speakers, ten words and ten phrases, ten repetitions each, the same shape as the earlier Marathi corpus [[2]](#ref-2). In Sec. 6 the authors state that "we could not train the model because of CTC loss", and the English GRID model they ran instead can only emit GRID-grammar sentences [[5]](#ref-5). The audio-visual claim in the title and abstract is therefore unsupported, a gap the authors themselves concede in Sec. 7. What remains is a small recorded Urdu corpus with no baseline on its video.

## Against the field, component by component

### M01 Data: Urdu lip-reading corpus

**Usual approach:** an own laboratory corpus of one language of the subcontinent with about 10 speakers, about a dozen isolated words, ten repetitions and a stated split; that is the design of the one earlier study in this setting (1 of 1, Appendix), a Marathi corpus of 12 words from 10 speakers with 1200 utterances and a 70/30 split [[2]](#ref-2). This paper follows the same plan for Urdu, adds ten short phrases, and records audio with the video.

**State of the art:** the best result in this setting today (2024) is 84.6% word accuracy from LipNet on 500 Bengali words recorded from 150 speakers [[3]](#ref-3) [later]; for Urdu itself, a 40-letter corpus reports 81.97% on unseen clips with an undefined split [[4]](#ref-4) [later]. The present corpus has no visual figure (Table 2), so it has no distance to either result.

The corpus is the paper's lasting contribution: no earlier study in the Appendix population records Urdu lip video. But a corpus without a baseline is half a contribution. The Marathi study, with the same speaker count and a word vocabulary of similar size, already reported a visual accuracy, an audio accuracy of 100% and the split behind both [[2]](#ref-2); this paper reports neither a visual figure nor the split behind its audio figure. The size is also stated twice in two ways: Sec. 4 gives 1000 word videos and 1000 phrase videos, 2000 clips in all<!--calc-->, while Sec. 7 says "in total we recorded and pre-processed the 1000 videos of dataset". Verdict: standard; the design matches the single prior (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own Urdu corpus: 10 speakers, 10 words and 10 phrases, 10 repetitions | Own lab corpus of one language, about 10 speakers, about a dozen words (1) | 84.6% word accuracy, LipNet, 500 Bengali words, 150 speakers [[3]](#ref-3) (later) | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | English GRID weights used unchanged on Urdu video; audio nets on own words and an external digits set | Train or fine-tune on the target language | – | not reported |
| M04 Use-time action | Voiced words and phrases, offline | Voiced speech, offline | – | standard |
| M05 Sensors | Camera and microphone; 100x50 mouth crop | Frontal camera, mouth crop | – | standard |
| M06 Processing and decoding | LipNet re-implemented, never trained; 256-cell LSTM on MFCC for audio | Spatiotemporal CNN with recurrent layers and CTC | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Word class (audio); character sequence planned (video) | Word class or character sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word and phrase list | Prompted script labels | – | standard |
| M12 Evaluation | Audio accuracy only, split not stated; no lip-reading result | Visual accuracy with split stated | – | not reported |
| M13 Device and cost | Not given | Not given | – | not applicable |

## Where the claims outrun the evidence

- **Lip reading without a lip reader.** The abstract states "it is possible to translate lip sequences into meaningful words" and the title promises audio-visual lip reading, yet no visual or audio-visual accuracy appears anywhere (Secs. 4-7, Table 2). The authors concede in Sec. 7 that the two networks were not merged; the framing should follow that concession.
- **The zero-shot test is uninformative.** Running the GRID-trained LipNet on Urdu video (Sec. 6) can only return sentences of six words, because GRID sentences are drawn from a fixed grammar of 6 word categories [[5]](#ref-5). The six-word outputs the authors report are the expected behaviour of a closed-grammar model, not evidence about Urdu.
- **The audio figures carry no protocol.** Table 2 gives 62% and 56% on 10 Urdu words and 72% and 64% on an external Urdu digits set, with no train/test split, speaker split or digit-set size. An audio task on a corpus of the same shape reached 100% on 12 Marathi city names with a stated 70/30 split [[2]](#ref-2); without a split, the Sec. 7 statement that the audio model was "successfully trained" has no protocol to stand on.
- **The LipNet reference point is misquoted.** Sec. 2.1 credits LipNet with "96 % accuracy on the GRID dataset"; the source reports 95.2% sentence-level accuracy [[5]](#ref-5).

## What the field needs next

- M01: a speaker-held-out visual baseline on this Urdu word and phrase set, with its split published, so that later Urdu work [[4]](#ref-4) has a comparable figure.
- M03: fine-tuning a pretrained visual front-end on the Urdu clips instead of decoding Urdu with a closed English grammar.
- M06: a 10-class word classifier with cross-entropy as a fallback, so that a CTC failure does not leave the corpus without a visual result.

## Questions for the authors

- Which clips, repetitions or speakers formed the test set behind each accuracy in Table 2, and how large is the CSALT digits set?
- What did the CTC failure look like: label sequences longer than the 75 input frames, an unmapped Urdu character set, or a numerical error?
- Why does LipNet's output change for the same input video (Sec. 6): was dropout left on at inference?
- Does the released corpus hold 1000 or 2000 clips?

## Appendix: literature search

- **M01, indian-language-lip-reading-corpora.** Inclusion rule: lip-reading decoders whose own experiments use a language of the Indian subcontinent, Urdu included, and report a lip-reading result, first public before 2017-08 ([concurrent] 2017-08 to 2018-08), plus every decoder the target cites; excluded: other languages, surveys, perception and neural studies, synthesis from lip video. Topic table: 3882 slot-filled studies and 15 pattern match studies (unique). Dated for this target: 1 prior study in the setting (Marathi, [[2]](#ref-2)), 0 [concurrent]; all other candidates are later (2019 onwards). The five decoders the target cites use English, Japanese or German sign-language data and are excluded. Usual design: own laboratory corpus of one language, about 10 speakers, about a dozen words, 1 of 1 (confirmed). Read: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4). Known-item recall: the target cites no decoder in this setting.

## References

Numbered by first citation. BibTeX in the same order and keys: [deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language.bib](deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language.bib).

1. <a id="ref-1"></a>Faisal, M., Manzoor, S. “Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language.” *arXiv preprint*, 2018. doi:[10.48550/arXiv.1802.05521](https://doi.org/10.48550/arXiv.1802.05521). arXiv:[1802.05521](https://arxiv.org/abs/1802.05521). Target. [wiki: arxiv-1802.05521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.05521/article.md)
2. <a id="ref-2"></a>Borde, P., Varpe, A., Manza, R., Yannawar, P. “Recognition of isolated words using Zernike and MFCC features for audio visual speech recognition.” *International Journal of Speech Technology*, 2015, 18, 167-175. doi:[10.1007/s10772-014-9257-1](https://doi.org/10.1007/s10772-014-9257-1). arXiv:[1407.1165](https://arxiv.org/abs/1407.1165). Prior; Marathi isolated words, 10 speakers. [wiki: arxiv-1407.1165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1407.1165/article.md)
3. <a id="ref-3"></a>Sahed, M. T. R., Aronno, M. T. I., Nyeem, H., Wahed, M. A., Ahsan, T., Islam, R. R., et al. “LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures.” *Data in Brief*, 2025, 58, 111254. doi:[10.1016/j.dib.2024.111254](https://doi.org/10.1016/j.dib.2024.111254). Later; LipNet on 500 Bengali words. [later] [wiki: pmc-11750490-lipbengal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11750490-lipbengal/article.md) [wiki: doi-10.1016-j.dib.2024.111254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.dib.2024.111254/article.md)
4. <a id="ref-4"></a>Baloch, A., Ali, M., Hussain, L., Daud, A., Dawood, H. “Lip reading systems for Urdu alphabets in diverse environments.” *Scientific Reports*, 2026, 16, 27134. doi:[10.1038/s41598-026-53299-5](https://doi.org/10.1038/s41598-026-53299-5). Later; Urdu letters. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-systems-for-urdu-alphabets-in-diverse-environments) [wiki: doi-10.1038-s41598-026-53299-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-53299-5/article.md) [wiki: pmc-13527132-ulra](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-ulra/article.md) [wiki: pmc-13527132-urdu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdu/article.md) [wiki: pmc-13527132-urdulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdulip/article.md) [wiki: pmc-13527132-urdulr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdulr/article.md) [wiki: w7164654225-urdu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7164654225-urdu/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. doi:[10.48550/arXiv.1611.01599](https://doi.org/10.48550/arXiv.1611.01599). arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; lineage of the visual network. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
