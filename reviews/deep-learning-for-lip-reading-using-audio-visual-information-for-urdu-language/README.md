# Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language

Muhammad Faisal, Sanaullah Manzoor. arXiv preprint, 2018. [arXiv:1802.05521](https://arxiv.org/abs/1802.05521)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Own Urdu corpus: 10 speakers, 10 words and 10 phrases, 10 repetitions | Own lab corpus of one language: about 10 speakers, about a dozen words, 10 repetitions, split and visual result stated | 1 of 1 | ● Standard (Recording design as in the earlier Marathi corpus [@borde2014marathi]; no split and no visual result.) |
| M02 Teacher signal | None | None |  | – Not applicable (Labels only.) |
| M03 Train / calibrate | English GRID weights applied zero-shot; Urdu visual training failed; audio nets on own words and an external digits set | Train or fine-tune on the target language |  | ● Standard (Regime reported in Secs. 1, 5 and 6; the Urdu training attempt failed (Sec. 6).) |
| M04 Use-time act | Voiced words and phrases, offline | Voiced speech, offline |  | ● Standard (Normal speech.) |
| M05 Sensing | Camera and microphone; 100x50 mouth crop | Frontal camera, mouth crop |  | ● Standard (Viola-Jones face then mouth detection.) |
| M06 Decoding | LipNet re-implemented, never trained; 256-cell LSTM on MFCC for audio | Spatiotemporal CNN with recurrent layers and CTC |  | ● Standard (LipNet lineage [@assael2016lipnet]; the visual network produced no trained model.) |
| M07 Runtime aids | None | None |  | – Not applicable (No language model.) |
| M08 Output | Word class (audio); character sequence planned (video) | Word class or character sequence |  | ● Standard (Audio posed as 10-class classification.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word and phrase list | Prompted script labels |  | ● Standard (Each item repeated ten times.) |
| M12 Evaluation | Audio accuracy only, split not stated; no lip-reading result | Visual accuracy with split stated |  | ✕ Not reported (No visual or audio-visual figure; Table 2 gives no split.) |
| M13 Hardware & limits | Not given | Not given |  | – Not applicable (No runtime figures.) |

</details>

## Verdict

There is no shared measure: the paper reports no lip-reading result on its Urdu corpus [[1]](#ref-1), so it has no visual figure to set against the 63.88% from video alone that the closest earlier corpus of the same shape reached on 12 Marathi words from 10 speakers [[2]](#ref-2); today the nearest result of that shape is 91.90% on five Kannada words from 10 subjects [[3]](#ref-3), and Urdu letter reading reports 81.97% on unseen data with an undefined split [[4]](#ref-4). The one changed component, the corpus (M01), is standard: 10 speakers, ten words and ten phrases, ten repetitions each, the same recording shape as the earlier Marathi corpus [[2]](#ref-2). Sec. 1 says LipNet was retrained on the Urdu data, but Sec. 6 states that "we could not train the model because of CTC loss"; the English GRID model run instead is biased toward six-word GRID sentences, as the authors themselves note in Sec. 6. The audio-visual lip reading promised in the title is therefore unsupported, a gap the authors concede in Sec. 7; the only figures are audio-only, 62% (LSTM) on 10 Urdu words with no stated split (Table 2), against 100% audio-only with a 70/30 split on the Marathi corpus [[2]](#ref-2).

## Against the field, component by component

### M01 Training-time action: Urdu corpus recording

**Usual approach:** an own laboratory corpus of one language of the subcontinent with about 10 speakers, about a dozen isolated words, ten repetitions and a stated split; that is the design of the one earlier study in this setting (1 of 1, Appendix), a Marathi corpus of 12 words from 10 speakers with 1200 utterances and a 70/30 split [[2]](#ref-2). This paper follows the same plan for Urdu, adds ten short phrases, and records audio with the video.

**State of the art:** the closest-shaped later result (2023) is 91.90% from video on five Kannada words, 247 samples from 10 subjects [[3]](#ref-3) [later]; for Urdu itself, a 40-letter corpus reports 81.97% on unseen clips with an undefined split [[4]](#ref-4) [later]. The present corpus has no visual figure (Table 2), so it has no distance to either result.

The corpus is the paper's lasting contribution: no earlier study in the Appendix population records Urdu lip video. But a corpus without a baseline is half a contribution: the Marathi study reported a visual accuracy and its split [[2]](#ref-2), this paper neither. The size is stated two ways: Sec. 4 gives 1000 word videos and 1000 phrase videos, 2000 clips in all<!--calc-->, while Sec. 7 says "in total we recorded and pre-processed the 1000 videos of dataset". Verdict: standard. The recording design matches the single prior; the missing split and visual result would make it behind if the setting had three earlier studies, but it has one (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own Urdu corpus: 10 speakers, 10 words and 10 phrases, 10 repetitions | Own lab corpus of one language: about 10 speakers, about a dozen words, 10 repetitions, split and visual result stated (1) | 91.90%, five Kannada words, 247 samples, 10 subjects [[3]](#ref-3) (later) | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | English GRID weights applied zero-shot; Urdu visual training failed; audio nets on own words and an external digits set | Train or fine-tune on the target language | – | standard |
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

- **Lip reading without a lip reader.** The title promises audio-visual lip reading, yet no visual or audio-visual accuracy appears anywhere (Secs. 4-7, Table 2). The abstract is more careful ("we have tried to train two different deep-learning models for lip-reading"), and the authors concede in Sec. 7 that the two networks were not merged.
- **Sec. 1 contradicts Sec. 6.** Sec. 1 says of LipNet "which was trained on GRID dataset we retrained it on our own dataset of Urdu"; Sec. 6 says the retraining failed because of the CTC loss. The introduction should report the attempt, not a result.
- **The zero-shot test is uninformative.** Running the GRID-trained LipNet on Urdu video (Sec. 6) is biased toward six-word output by its GRID-trained character 5-gram language model and the fixed grammar of 6 word categories behind GRID [[5]](#ref-5); the authors give the same explanation in Sec. 6. The outputs are expected behaviour of a closed-grammar model, not evidence about Urdu.
- **The audio figures carry no protocol.** Table 2 gives 62% and 56% on 10 Urdu words and 72% and 64% on an external Urdu digits set, with no train/test split, speaker split or digit-set size. An audio task on a corpus of the same shape reached 100% on 12 Marathi city names with a stated 70/30 split [[2]](#ref-2); without a split, the Sec. 7 statement that the audio model was "successfully trained" has no protocol to stand on.

## What the field needs next

- M01: a speaker-held-out visual baseline on this Urdu word and phrase set, with its split published, so that later Urdu work [[4]](#ref-4) has a comparable figure.
- M03: fine-tuning a pretrained visual front-end on the Urdu clips instead of decoding Urdu with an English grammar.
- M06: a 10-class word classifier with cross-entropy as a fallback, so that a CTC failure does not leave the corpus without a visual result.

## Questions for the authors

- Which clips, repetitions or speakers formed the test set behind each accuracy in Table 2, and how large is the CSALT digits set?
- What did the CTC failure look like: label sequences longer than the 75 input frames, an unmapped Urdu character set, or a numerical error?
- Why does LipNet's output change for the same input video (Sec. 6): was dropout left on at inference?
- Does the released corpus hold 1000 or 2000 clips?

## Appendix: literature search

- **M01, indian-language-lip-reading-corpora.** Inclusion rule: lip-reading decoders whose own experiments use a language of the Indian subcontinent, Urdu included, and report a lip-reading result, first public before 2017-08 ([concurrent] 2017-08 to 2018-08), plus every decoder the target cites; excluded: other languages, surveys, perception and neural studies, synthesis from lip video. Topic table: 3882 slot-filled studies and 15 pattern match studies (unique). Dated for this target: 1 prior study in the setting (Marathi, [[2]](#ref-2)), 0 [concurrent]; all other candidates are later (2019 onwards). The five decoders the target cites use English, Japanese or German sign-language data and are excluded. Usual design: own laboratory corpus of one language, about 10 speakers, about a dozen words, 1 of 1 (confirmed). Read: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4). Known-item recall: the target cites no decoder in this setting.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Faisal, M., Manzoor, S. “Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language.” *arXiv preprint*, 2018. doi:[10.48550/arXiv.1802.05521](https://doi.org/10.48550/arXiv.1802.05521). arXiv:[1802.05521](https://arxiv.org/abs/1802.05521). Target. [wiki: arxiv-1802.05521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.05521/article.md)
2. <a id="ref-2"></a>Borde, P., Varpe, A., Manza, R., Yannawar, P. “Recognition of isolated words using Zernike and MFCC features for audio visual speech recognition.” *International Journal of Speech Technology*, 2015, 18, 167-175. doi:[10.1007/s10772-014-9257-1](https://doi.org/10.1007/s10772-014-9257-1). arXiv:[1407.1165](https://arxiv.org/abs/1407.1165). Prior; Marathi isolated words, 10 speakers. [wiki: arxiv-1407.1165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1407.1165/article.md)
3. <a id="ref-3"></a>Rudregowda, S., Patil Kulkarni, S., H L, G., Ravi, V., Krichen, M. “Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network.” *Acoustics*, 2023, 5, 343-353. doi:[10.3390/acoustics5010020](https://doi.org/10.3390/acoustics5010020). Later; five Kannada words, 10 subjects. [later] [wiki: doi-10.3390-acoustics5010020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-acoustics5010020/article.md)
4. <a id="ref-4"></a>Baloch, A., Ali, M., Hussain, L., Daud, A., Dawood, H. “Lip reading systems for Urdu alphabets in diverse environments.” *Scientific Reports*, 2026, 16, 27134. doi:[10.1038/s41598-026-53299-5](https://doi.org/10.1038/s41598-026-53299-5). Later; Urdu letters. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-systems-for-urdu-alphabets-in-diverse-environments) [wiki: doi-10.1038-s41598-026-53299-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-53299-5/article.md) [wiki: pmc-13527132-ulra](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-ulra/article.md) [wiki: pmc-13527132-urdu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdu/article.md) [wiki: pmc-13527132-urdulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdulip/article.md) [wiki: pmc-13527132-urdulr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdulr/article.md) [wiki: w7164654225-urdu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7164654225-urdu/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. doi:[10.48550/arXiv.1611.01599](https://doi.org/10.48550/arXiv.1611.01599). arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; lineage of the visual network. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)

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
- [`components/M01/indian-language-lip-reading-corpora.csv`](../../components/M01/indian-language-lip-reading-corpora.csv): M01 topic "indian-language-lip-reading-corpora", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Audio-visual speech-processing system for Polish applicable to human-computer interaction](../audio-visual-speech-processing-system-for-polish-applicable-to-human-computer-interaction/) (2018). Level with the author's own uncited 2015 result on the same corpus: 79% of Polish phrases at 0 dB against 76%, but the audio-only baseline differs and the fusion ranking has no spread.
- [Building Large-vocabulary Speaker-independent Lipreading Systems](../building-large-vocabulary-speaker-independent-lipreading-systems/) (2018). Level with the best TCD-TIMIT lip reader of 2018 (53.83% word accuracy, unseen speakers); the 68% from longer language models likely reflects sentences shared across speakers.
- [Can DNNs Learn to Lipread Full Sentences?](../can-dnns-learn-to-lipread-full-sentences/) (2018). Highest reported speaker-dependent TCD-TIMIT viseme accuracy (66.27% vs 46.61%), on its own viseme map; a decoder given no video already scores 45.87%.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Lip Reading: a comparison of models and an online application](../deep-lip-reading-a-comparison-of-models-and-an-online-application/) (2018). Standard: first CTC and Transformer lip readers side by side on LRS2, but objective and architecture are confounded and runs single; online decoding lacks partial-hypothesis accuracy and ms delay.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
