# Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model

Jalilpour Monesi M, Accou B, Francart T, Van hamme H. Interspeech 2021 (arXiv preprint 2021). [doi:10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336) · [arXiv:2106.09622](https://arxiv.org/abs/2106.09622)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to stories | Listening |  | ● Standard (Task design.) |
| M02 Teacher signal | Labels from segment timing | Stimulus-derived labels |  | ● Standard (Same-group lineage.) |
| M03 Train / calibrate | One model pooled across listeners | Per listener |  | ● Standard (Seen listeners only.) |
| M04 Use-time act | Listening only | Listening |  | ● Standard (Perception.) |
| M05 Sensing | 64-channel scalp EEG | Scalp EEG |  | ● Standard (86 listeners.) |
| M06 Decoding | Mel, phonetic and word streams | Acoustic only, of 30 decoders | 25 of 30 | ▲ Ahead (Input stream, not labels.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon.) |
| M08 Output | Match or mismatch decision | Reconstruction or decision |  | ● Standard (Binary output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Stimulus segments | Stimulus segments |  | ● Standard (Mismatch 1 s later.) |
| M12 Evaluation | Median accuracy, Wilcoxon tests | Same listeners, held-out data |  | ● Standard (No repeated runs.) |
| M13 Hardware & limits | Laboratory, offline | Laboratory |  | – Not applicable (Offline study.) |

</details>

## Verdict

At publication the headline, 84% median match-mismatch accuracy with a mel spectrogram on 5 s windows across 86 listeners [[1]](#ref-1), had no shared yardstick: the group's earlier envelope network scored 74% at 5 s on a one-candidate task its authors call harder [[2]](#ref-2), a [concurrent] two-candidate network reports 90.6% at 10 s [[3]](#ref-3), [[4]](#ref-4), and the paper's own envelope run gives 82%, so the representation is worth 2 points<!--calc-->. Today the same mel recipe, adopted as a [later] baseline, scores 76.12% at 5 s on another corpus with unseen listeners, and on whole sentences with a random-sentence mismatch word-boundary pooling lifts that recipe from 65.23% to 93.97% [[5]](#ref-5); we found no later result on the original corpus at the two-candidate 5 s condition. The changed component, the speech representation fed to the network (M06), is ahead by design: of 9 earlier networks relating EEG to listened speech, 3 decode sentence or text labels from EEG [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), but none takes a phonetic or word-level speech stream as an input next to EEG (Appendix). The authors read the 75% of voice activity alone as silence tracking (§3.1); the feature marks the loudest quarter of frames (§2.1), so it measures energy timing, of which silence is one part. The feature ranking is weaker than its wording, because layers change with each feature (§2.3), no repeated training runs are reported, and the word-level null rests on one pre-trained embedding that scores below voice activity.

## Against the field, component by component

### M06 Processing: phonetic and word-level input streams in a match-mismatch network

**Usual approach:** Of 30 earlier decoders relating continuous speech to listening EEG (backward and CCA decoders and networks), 25 relate acoustic representations only (envelope, spectrogram or MFCC, f0 band); 2 linear decoders add phonetic or linguistic features, and 3 networks decode sentence or text labels from EEG (Appendix). The forward encoding studies cited in §1 had already modelled phonetic and linguistic features linearly. The 9 earlier networks: envelope networks [[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2), a spectrogram LSTM, an MFCC GRU and a semantic-incongruity detector listed in a [later] review (Table 2) [[3]](#ref-3), and two recognizers that output text from listening EEG [[6]](#ref-6), [[7]](#ref-7). The paper swaps the LSTM's speech input for voice activity, envelope, mel spectrogram, one-hot phonemes, three reduced phonetic codes and 300-dimensional word embeddings (§2.1).

**State of the art:** A [later] 2023 study takes the paper's mel LSTM as its baseline: 76.12% at 5 s on a 19-listener corpus with listeners unseen in training (Table 1); on sentence-level segments with a random-sentence mismatch, that baseline scores 65.23% and pooling over true word boundaries 93.97%, against 64% with random boundaries (Tables 2-3, §3.5) [[5]](#ref-5). A [later] 2023 network with phoneme and word onsets as controls finds contributions of word surprisal and word frequency beyond onsets [[10]](#ref-10).

The nesting is what the field gains. Each feature holds a subset of the information of the next: voice activity 75%, envelope 82%, mel spectrogram 84% (§4); collapsing phonemes into one class costs 5% unless onsets are kept (§4); broad phonetic classes beat a vowel/consonant code (z = −5.37) and equal the full phoneme code (§3.2); envelope plus broad classes matches the mel spectrogram (§4). Earlier networks decoded linguistic units from EEG; an input-side phonetic or word stream, and a ladder of them, is new among networks (Appendix). Verdict: ahead (design), repeated across 86 listeners of one corpus, with no repeated training runs reported.

Two limits bound what the ladder shows. The mel-over-envelope step is 2 points, while the group's two envelope results, 74% and 82%, differ by 8 points across changes in task definition, EEG front layer, listener set and mismatch placement (§2.3) [[2]](#ref-2): four times the representation step<!--calc-->. And the word embedding, at about 70% (§3.2), sits 5 points below voice activity<!--calc-->, through a max-pooled speech path (§2.3); the [later] gains come from word timing and word statistics, not from embeddings [[5]](#ref-5), [[10]](#ref-10).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to stories | Listening | – | standard |
| M02 Training-only supervision | Labels from segment timing | Stimulus-derived labels | – | standard |
| M03 Training and adaptation | One model pooled across listeners | Per listener | – | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | Mel, phonetic and word streams | Acoustic only, of 30 decoders (25) | – | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Match or mismatch decision | Reconstruction or decision | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus segments | Stimulus segments | – | standard |
| M12 Evaluation | Median accuracy, Wilcoxon tests | Same listeners, held-out data | – | standard |
| M13 Device and cost | Laboratory, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "The mel spectrogram … yields the highest accuracy (84%)" (Abstract). The lead over the envelope is 2 points<!--calc-->; the Wilcoxon test (z = −6.48, §3.1) runs across listeners of one trained model per feature, while the speech path gains or loses layers with each feature (§2.3). Information and capacity are not separated; no run spread is reported (§2, §3).
- "The model is unable to extract word level information from EEG" (§4). It rests on one pre-trained FastText embedding (§2.1) through a max-pooling speech path (§2.3). The authors allow that larger models and more data might succeed (§4); the [later] onset-controlled network finds word-level contributions [[10]](#ref-10).
- Test windows are the middle 10% of each recording; the pooled model trained on the other 80% of the same listeners (§2.2, §3). The 84% is a seen-listener figure; "generalizes well to unseen subjects" (§1) is not tested for the new features.

## What the field needs next

- M06: the feature ladder with one speech path for all features and several training seeds, so 2-point steps can be set against run spread.
- M06: word onsets alone against onsets plus surprisal or embeddings, on the same corpus and 5 s windows.
- M12: the ladder on held-out listeners and a second corpus, where the mel recipe scores 76.12% [[5]](#ref-5).

## Questions for the authors

- How many training runs lie behind each feature, and what is the spread of median accuracy across runs?
- Is the position of the matched candidate randomised in training and test?
- Why does the word embedding fall below voice activity, which marks only the loudest quarter of frames?

## Appendix: literature search

- M06 eeg-speech-envelope-decoder-architecture. Inclusion rule: the population of this topic (decoders relating continuous speech to scalp or ear EEG during listening: linear backward decoders and CCA, network reconstruction, networks taking EEG and speech, and networks decoding sentence or text labels from listening EEG), screened at the target's first public date (prior before 2020-12; [concurrent] 2020-12 to 2021-12), plus the decoders the target cites and the earlier networks listed in Table 2 of the 2023 review [[3]](#ref-3); each study labelled by the speech representation it relates to EEG (acoustic only, or including phonemes, phonetic classes, onsets, word embeddings, word-level or sentence-level labels), by whether that representation enters the network as an input stream or is decoded from EEG, and by whether it is a neural network. Forward-only encoding and evoked-response analyses (including the linear phonetic-feature studies the target cites), MEG, intracranial recordings and recognizers trained only on EEG recorded during speaking are excluded. Pattern match 165 unique studies over the collection; 21 prior studies in the searched set plus 9 outside it (Monesi 2020, de Taillez 2017, Etard 2019, Lesenfants 2019, Sakthi 2019, Krishna 2020 MFCC regression, Motomura 2020, Krishna 2019 [[6]](#ref-6), Krishna 2020 [[7]](#ref-7)), 30 in all; [concurrent] 9 in the searched set plus 5 outside it, including Sakthi 2021. Designs among the 30: acoustic representations only 25; a linguistic-level representation 5 (2 linear decoders with linguistic features, 3 networks decoding sentence or text labels); neural networks 9, none taking a phonetic or word-level speech stream as an input next to EEG. [Concurrent] networks 6: 1 decodes phoneme and sentence labels (Sakthi 2021), none takes a linguistic-level input stream; the [concurrent] same-group network [[4]](#ref-4) uses the same two-candidate task with the mismatch 1 s later. Main-text keyword scan (EEG, linguistic terms, network terms, listening terms; up to 2021 or year unresolved): 270 records, the 30 with most linguistic-term mentions decided, none with the design. Known-item recall 0.67 (2 of 3 decoders cited by the target and present in the collection; the missed one is a forward encoding study); the topic table's earlier known-item recall was 1.0. Read in full: the target; the deciding priors [[2]](#ref-2) at Sec. 2-3 and [[6]](#ref-6), [[7]](#ref-7) at Sec. 1; [[3]](#ref-3) at Table 2; [[4]](#ref-4) at Sec. II-III; [[5]](#ref-5); [[10]](#ref-10) at its abstract. Earlier reads in this topic table that fix the design labels: [[8]](#ref-8), [[9]](#ref-9), [[11]](#ref-11), [[12]](#ref-12), and the [later] [[13]](#ref-13), [[14]](#ref-14).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jalilpour Monesi, M., Accou, B., Francart, T., Van hamme, H. “Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model.” *Interspeech 2021*, 2021, 526-530. doi:[10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336). arXiv:[2106.09622](https://arxiv.org/abs/2106.09622). Target. First public as arXiv 2106.09622 v1 (2021-06-17); proceedings 2021-08. [wiki: isca-monesi21-eeglstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21-eeglstm/article.md) [wiki: isca-monesi21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21_interspeech/article.md)
2. <a id="ref-2"></a>Jalilpour Monesi, M., Accou, B., Montoya-Martinez, J., Francart, T., Van hamme, H. “An LSTM Based Architecture to Relate Speech Stimulus to EEG.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2020, 941-945. doi:[10.1109/ICASSP40776.2020.9054000](https://doi.org/10.1109/ICASSP40776.2020.9054000). arXiv:[2002.10988](https://arxiv.org/abs/2002.10988). Same-group prior; cited by the target (ref. 14); envelope-only match-mismatch LSTM.
3. <a id="ref-3"></a>Puffay, C., Accou, B., Bollens, L., Jalilpour Monesi, M., Vanthornhout, J., Van hamme, H., et al. “Relating EEG to continuous speech using deep neural networks: a review.” *Journal of Neural Engineering*, 2023, 20(4), 041003. doi:[10.1088/1741-2552/ace73f](https://doi.org/10.1088/1741-2552/ace73f). arXiv:[2302.01736](https://arxiv.org/abs/2302.01736). Later review by the same group. [later] [wiki: arxiv-2302.01736](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.01736/article.md) [wiki: doi-10.1088-1741-2552-ace73f](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ace73f/article.md)
4. <a id="ref-4"></a>Accou, B., Jalilpour Monesi, M., Van hamme, H., Francart, T. “Predicting speech intelligibility from EEG using a dilated convolutional network.” *arXiv preprint*, 2021. arXiv:[2105.06844](https://arxiv.org/abs/2105.06844). Concurrent, same group; two-candidate envelope match-mismatch with the mismatch 1 s later. [concurrent]
5. <a id="ref-5"></a>Soman, A., Sinha, V., Ganapathy, S. “Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries.” *Interspeech 2023*, 2023, 5177-5181. doi:[10.21437/Interspeech.2023-2378](https://doi.org/10.21437/Interspeech.2023-2378). Later; uses the target's mel-spectrogram LSTM as baseline. [later] [wiki: isca-soman23-matchmismatch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23-matchmismatch/article.md) [wiki: isca-soman23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23_interspeech/article.md)
6. <a id="ref-6"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; network recognition from EEG including the listen condition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg) [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
7. <a id="ref-7"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). Prior; recognition from EEG recorded during listening. [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
8. <a id="ref-8"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O’Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9(1), 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; cited by the target (ref. 13). [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
9. <a id="ref-9"></a>Zhang, Z., Zhang, G., Dang, J., Wu, S., Zhou, D., Wang, L. “EEG-Based Short-Time Auditory Attention Detection Using Multi-Task Deep Learning.” *Interspeech 2020*, 2020, 2517-2521. doi:[10.21437/Interspeech.2020-2013](https://doi.org/10.21437/Interspeech.2020-2013). Prior; not cited by the target. [wiki: isca-zhang20t_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang20t_interspeech/article.md)
10. <a id="ref-10"></a>Puffay, C., Vanthornhout, J., Gillis, M., Accou, B., Van hamme, H., Francart, T. “Robust neural tracking of linguistic speech representations using a convolutional neural network.” *Journal of Neural Engineering*, 2023, 20(4), 046040. doi:[10.1088/1741-2552/acf1ce](https://doi.org/10.1088/1741-2552/acf1ce). Later; bioRxiv 10.1101/2023.03.30.534911 (2023-03-31). [later]
11. <a id="ref-11"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Same-group prior; cited by the target (ref. 3). [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
12. <a id="ref-12"></a>Greenlaw, K. M., Puschmann, S., Coffey, E. B. J. “Decoding of envelope vs. fundamental frequency during complex auditory stream segregation.” *Neurobiology of Language*, 2020, 1(3), 268-287. doi:[10.1162/nol_a_00013](https://doi.org/10.1162/nol_a_00013). Prior; not cited by the target; linear reconstruction of envelope and frequency-following response, music streams. [wiki: pmc-10158587-envf0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10158587-envf0/article.md)
13. <a id="ref-13"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Same group; first public as bioRxiv preprint 10.1101/2022.09.28.509945 (2022-09-30). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
14. <a id="ref-14"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S., et al. “Toward fully-end-to-end listened speech decoding from EEG signals.” *arXiv preprint*, 2024. arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/toward-fully-end-to-end-listened-speech-decoding-from-eeg-signals) [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md)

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
- [`components/M06/eeg-speech-envelope-decoder-architecture.csv`](../../components/M06/eeg-speech-envelope-decoder-architecture.csv): M06 topic "eeg-speech-envelope-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 27, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
