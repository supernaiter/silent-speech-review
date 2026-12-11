# LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale

Özdogan, Landau, Elvers, Jayalath, Somaiya, Mantegna, Woolrich, Parker Jones. NeurIPS 2025 Datasets and Benchmarks Track, 2025. [arXiv:2506.02098](https://arxiv.org/abs/2506.02098)

## Verdict

LibriBrain [[1]](#ref-1) gave decoders 51.57 training hours from one listener (Table 2), about 2.6 times<!--calc--> the 20 hours per participant of the deepest earlier perceived-language decoder, an fMRI one [[2]](#ref-2), and about 5 times the 10-hour MEG corpus behind an earlier MEG decoder [[3]](#ref-3); LibriBrain100 [[4]](#ref-4) [later] now gives the same listener 78.6 hours. The claim to the deepest non-invasive speech recordings in Section 1 fails against 175 hours of read-aloud EEG from one participant published 11 months earlier [[5]](#ref-5)<!--calc-->. Training data is ahead by design: 24 of 25 earlier EEG or MEG decoders of perceived language trained on under 10 hours per participant (Appendix). The scaling analysis is not new, since within-participant curves came earlier in fMRI [[6]](#ref-6) and read-aloud EEG [[5]](#ref-5), and for speech detection the gain is about 0.017 F1 (Fig. 3)<!--calc-->. The word result ranking LibriBrain above Armeni (0.3621 against 0.3261, Table 5) comes from a joint-window decoder that a [later] study matched with no brain signal on this listener and on Armeni [[7]](#ref-7), so the ranking says nothing yet about the recordings.

## Against the field, component by component

### M03 Training data: one deep listener

**Usual approach:** 24 of 25 earlier EEG or MEG decoders of perceived language trained on under 10 hours per participant; the deepest, Wang et al. [[3]](#ref-3), used the Armeni corpus at about 10 hours for each of 3 participants (Appendix). LibriBrain departs fivefold<!--calc-->.

**State of the art:** LibriBrain100 [[4]](#ref-4) (2026, [later]) extends the same listener to 78.6 training hours and reports 0.739 balanced top-10 accuracy over 50 words (chance 0.2).

The depth was a record for perceived speech across signals: no earlier perception decoder in the recall sample exceeds the 20 fMRI hours per participant of [[2]](#ref-2) (Appendix). The abstract's MEG-only wording holds; Sec. 1 and Sec. 6 ignore the uncited read-aloud EEG corpus [[5]](#ref-5), excluded from the count because articulation enters the signal.

The scaling claim is weaker than "substantial improvements" (Abstract). Per-participant curves came earlier: fMRI decoding plateaued after 7.5 hours and stayed flat to 16 hours [[6]](#ref-6); read-aloud EEG fell from 48% to 2.5% top-1 with about 10 hours [[5]](#ref-5); trial counts [[8]](#ref-8) [[9]](#ref-9) and subject counts [[10]](#ref-10) [[11]](#ref-11) were varied too. Within the 25 EEG or MEG perception decoders none had such a curve (Appendix), but LibriBrain's own curves are shallow: speech-detection F1 rises from about 0.877 to 0.894 and phoneme micro-F1 from about 0.091 to 0.118, three seeds each (Fig. 3).

Verdict: ahead by design, repeated across three tasks and three to ten seeds on one listener; the authors note the single-subject limit (Sec. 5.2).

### M12 Evaluation: ranking datasets without a timing control

**Usual approach:** 19 of 25 earlier perception decoders ran no brain-free input control; 5 fed noise, shuffled or language-model-only input, none preserving the window overlap of real inputs (Appendix). LibriBrain takes its word numbers from [[12]](#ref-12) [concurrent], whose control is noise with the statistics of real samples.

**State of the art:** An overlap-preserving brain-free control [[7]](#ref-7) (2026, [later]): with the same joint-window decoder on LibriBrain100's deep listener, a synthetic signal reaches 22.0% balanced top-1 over 50 words against 22.3% on MEG and 9.5% when words are decoded independently.

Table 5's decoder passes consecutive word-onset windows jointly through a transformer (Appendix F), the design that control targets, and the parity holds on Armeni too [[7]](#ref-7). Table 5 also compares different listeners, narrators, test sessions and vocabularies (each dataset's own 250 most frequent words), so word timing alone could produce the gap, and "trained on LibriBrain perform even better than the previous best-in-class dataset" (Sec. 4.3) is not evidence of recording quality. Verdict: standard, since none of the 25 earlier decoders ran an overlap-preserving control (Appendix), but its absence undoes the dataset ranking.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks | Listening or reading | – | standard |
| M02 Training-only supervision | Event labels from forced alignment | Dataset labels | – | standard |
| M03 Training and adaptation | 51.57 h of training data from one listener | Under 10 h per participant (24) | 78.6 h from the same listener in LibriBrain100 [[4]](#ref-4) [later] | ahead |
| M04 Use-time action | Passive listening | Perception | – | standard |
| M05 Sensors | 306-sensor MEG, 250 Hz | MEG or EEG | – | standard |
| M06 Processing and decoding | Small CNN; earlier joint-window word decoder | Convolutional or transformer decoders | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Speech or silence; 39 phonemes; 250 words | Closed-set classification | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Held-out sessions from a separate day | Dataset splits | – | standard |
| M12 Evaluation | Frequency-sampled random baseline; no brain-free control | No brain-free control (19) | Overlap-preserving brain-free control, 22.0% against 22.3% on MEG [[7]](#ref-7) [later] | standard |
| M13 Device and cost | Offline GPU training, under 12 h per run | Offline | – | standard |

## Where the claims outrun the evidence

- Phoneme micro-F1 is 0.1168 (Table 4) while the most frequent phoneme is about 10% of training samples (Fig. 6A), so a constant prediction would score near it<!--calc-->; balanced accuracy, 0.0399 against 0.0259, is the informative number. The authors themselves note that macro-F1 stays at chance because the model does not predict rare phonemes (Sec. 4.2).
- Sec. 4.2 reports "a balanced accuracy exceeding 60% with 100 repetitions", but Fig. 7 plots micro-F1, about 0.68 at 100.
- Averaging 100 windows of one phoneme (Appendix D.2) does not support "practical pathways toward useful non-invasive speech BCIs" (Sec. 5).

## What the field needs next

- M12: an overlap-preserving brain-free control on LibriBrain and Armeni with a shared vocabulary before ranking datasets.
- M03: a second deep listener, to separate depth from one participant's signal; LibriBrain100 added only shallow participants.
- M04: attempted or imagined speech in the deep participant, which the authors flag as untested (Sec. 5.2).

## Questions for the authors

- Which sessions did the pilot analyses that fixed the preprocessing (Appendix B.4) use, and were sessions 11 and 12 excluded?
- Is the metric of Fig. 7 balanced accuracy or micro-F1?
- What micro-F1 does a majority-class predictor reach on the test session?
- In Fig. 3c, was the Armeni model trained per participant or pooled, and on which test session was it scored?

## Appendix: literature search

- Shared population. Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening or reading), any decoder type; production tasks (including reading aloud), reviews, datasets without a decoder, neurophysiology without a language decoder, acoustic or envelope reconstruction, sub-word units and speech detection only, spellers and other signals excluded from the count; versions merged; works the target cites decided by the same rule. Prior = first public before 2024-12-02; [concurrent] 2024-12-02 to 2025-12-02; [later] after. 25 prior decoders; two without source text in the collection (DeWave, Ridge and Parker Jones 2024) are counted from their published descriptions. Named but excluded from the count: fMRI listening decoders [[2]](#ref-2) [[6]](#ref-6), the read-aloud EEG corpus [[5]](#ref-5), and training-amount analyses on vowels, envelopes and production [[8]](#ref-8) [[10]](#ref-10) [[9]](#ref-9).
- M03 noninvasive-language-decoder-training-data-scale. Inclusion rule: the shared population; designs compared are the deepest per-participant training data (deep = 10 hours or more) and whether decoding is analysed against training amount within a participant. Slot-filled 1,526 unique studies; keyword matches 131 unique studies. Among the 25 prior: deep corpus 1 (Armeni, about 10 hours), under 10 hours 24; within-participant training-amount analysis 0; number of training subjects varied 1. Recall sample: 12 keyword matches for 10 or more hours per participant in items up to 2024 across all signals; none is an EEG or MEG perception decoder above 10 hours, the deepest perception decoder is fMRI at 20 hours. Read at the matching passage: [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[11]](#ref-11), [[4]](#ref-4). Known-item recall 1.0 (6 of 6 prior perception decoders the target cites).
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the shared population; design compared is a brain-free input control and whether it preserves window overlap. Slot-filled 6,960 unique studies; keyword matches 503 unique studies. Among the 25 prior: brain-free control 5, overlap-preserving 0, none 19, unclassified 1. Read at the matching passage: [[7]](#ref-7), [[12]](#ref-12). Known-item recall 1.0 (the same 6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [libribrain-over-50-hours-of-within-subject-meg-to-improve-speech-decoding-methods-at-scale.bib](libribrain-over-50-hours-of-within-subject-meg-to-improve-speech-decoding-methods-at-scale.bib).

1. <a id="ref-1"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *Advances in Neural Information Processing Systems (NeurIPS), Datasets and Benchmarks Track*, 2025. doi:[10.48550/arXiv.2506.02098](https://doi.org/10.48550/arXiv.2506.02098). arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). Target; arXiv v1 (2025-06-02) read. [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
2. <a id="ref-2"></a>Antonello, R. J., Sarma, N., Tang, J., Song, J., Huth, A. G. “How Many Bytes Can You Take Out Of Brain-To-Text Decoding?.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2405.14055](https://doi.org/10.48550/arXiv.2405.14055). arXiv:[2405.14055](https://arxiv.org/abs/2405.14055). [wiki: arxiv-2405.14055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.14055/article.md)
3. <a id="ref-3"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2309.07701](https://doi.org/10.48550/arXiv.2309.07701). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
4. <a id="ref-4"></a>Mantegna, F., Jayalath, D., Elvers, G., Kim, T., Ballyk, B., Fung, A., et al. “LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.25204](https://doi.org/10.48550/arXiv.2608.25204). arXiv:[2608.25204](https://arxiv.org/abs/2608.25204). [later] [wiki: arxiv-2608-25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-25204-libribrain100/article.md) [wiki: arxiv-2608.25204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204/article.md) [wiki: arxiv-2608.25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204-libribrain100/article.md)
5. <a id="ref-5"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
6. <a id="ref-6"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
7. <a id="ref-7"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [later] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
8. <a id="ref-8"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7(6), e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). [wiki: pmc-5474698-vowelst](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-vowelst/article.md)
9. <a id="ref-9"></a>Dash, D., Ferrari, P., Malik, S., Montillo, A., Maldjian, J. A., Wang, J. “Determining the Optimal Number of MEG Trials: A Machine Learning and Speech Decoding Perspective.” *Brain Informatics (BI 2018), Lecture Notes in Computer Science*, 2018, 163-172. doi:[10.1007/978-3-030-05587-5_16](https://doi.org/10.1007/978-3-030-05587-5_16). [wiki: pmc-6876632-megtrials](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6876632-megtrials/article.md)
10. <a id="ref-10"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
11. <a id="ref-11"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
12. <a id="ref-12"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
