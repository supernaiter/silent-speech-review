# Development and evaluation of a deep learning algorithm for German word recognition from lip movements

Dinh Nam Pham, Torsten Rahne. HNO 70(6):456–465, 2022 (German original, online January 2022); English translation arXiv:2504.15792, 2025. [doi:10.1007/s00106-021-01143-9](https://doi.org/10.1007/s00106-021-01143-9) · [arXiv:2504.15792](https://arxiv.org/abs/2504.15792)

## Verdict

No shared measure exists, then or now: on its unreleased set of 18 German words the network reached 87.3% on seen and 62.61% on four unseen speakers [[1]](#ref-1); earlier German lip reading was a five-viseme classifier [[2]](#ref-2) and keyword spotting on German TED video (13.3% top-1 retrieval, 24.9% mAP) [[3]](#ref-3), and the nearest later German closed-set result is 41.47% top-1 on 15 GLips words [[4]](#ref-4) [later]. The paper changes the task (M11), not the method: recognizer labels (M02), the mouth crop (M05) and a LipNet-type network (M06) are standard, and its claim to the first German automatic lip reading (Preface) does not hold against the two earlier German recognizers (Appendix). The 87.3% comes from a clip-level split within 22 speakers (Sec. 2.1), so the unseen-speaker 62.61% is the number that counts, and the comparison with English systems sets 18 classes against hundreds.

## Against the field, component by component

### M11 Reference: a German word set from YouTube

**Usual approach:** German lip reading before the target comprises 2 recognizers (Appendix): five visemes from lip images [[2]](#ref-2) and keyword spotting in 20 hours of German TED video (LRS3-De) [[3]](#ref-3). The paper builds 38,391 clips of 18 words from 32 YouTube speakers (Sec. 2.1).

**State of the art:** No later work reports on this set, which the paper does not say is available. The [concurrent] GLips corpus (2022) has 250,000 clips of 500 words [[5]](#ref-5); on 15 of them a later model by the first author reaches 41.47% top-1 from 397 training clips per class, against 83.87% on 15 LRW words [[4]](#ref-4) [later].

The Preface's "first ever peer-reviewed publication on automatic lip reading for the German language" is contradicted by both earlier German recognizers, peer-reviewed and prior (Appendix); neither classifies a closed set of German words, so the step is a task, not a language. The scale is small: 18 classes against 500 in LRW [[6]](#ref-6) and GLips [[5]](#ref-5). To its credit it holds out 4 speakers (Table 1), which GLips does not [[5]](#ref-5). Verdict: standard.

### M02 Supervision: word labels from a speech recognizer

**Usual approach:** Since LRW (2016), corpora built from broadcast or web video take word labels and timings from the audio track: subtitles aligned to the audio [[6]](#ref-6), YouTube transcripts force-aligned [[7]](#ref-7). The paper runs the Vosk recognizer on the audio and cuts clips at its word timestamps (Sec. 2.1).

**State of the art:** Automatic alignment remains the norm; the [concurrent] German GLips corpus (2022) aligns subtitles with WebMAUS [[5]](#ref-5).

Only validation and test clips were checked manually (Sec. 2.1), so training-label errors are unknown, as the authors concede (Sec. 4); LRW, the closest earlier design, is not cited. Verdict: standard.

### M05 Sensors: lip crop against face crop

**Usual approach:** A mouth crop: 133 of 172 lip-reading decoders before 2019-09 name one, and the 3 earlier region comparisons favoured the mouth or found no gain from a larger region (Appendix). Here a 90×90 face is set against a 150×100 mouth (Sec. 2.2).

**State of the art:** Zhang et al. (2020) compared regions with one network: face 83.46% against mouth 83.30% on LRW, and 41.71% against 38.64% on LRW-1000 [[8]](#ref-8).

The 33.82% face against 70.29% lip result (Sec. 3) confounds region with input size, about 8,100 against 15,000 pixels per frame<!--calc-->; the authors themselves name the face resolution and note that face crops can win (Sec. 4), and no test backs "significantly" (Abstract). The colour spaces span 69.23% to 73.47% (Sec. 3), one run each with the best epoch picked on the reported validation set (Sec. 2.3); the authors concede initialisation could explain this (Sec. 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced German speech, YouTube | Voiced speech video | – | standard |
| M02 Training-only supervision | Vosk recognizer labels; test hand-checked | Labels aligned from the audio track | – | standard |
| M03 Training and adaptation | From scratch; best validation epoch | Training on the target corpus | – | standard |
| M04 Use-time action | Pre-segmented word clips, 28 frames | Pre-segmented words | – | standard |
| M05 Sensors | Lip crop 150x100; 90x90 face compared | Mouth crop, of 172 prior decoders (133) | – | standard |
| M06 Processing and decoding | 3D convolutions plus two bidirectional GRUs | 3D convolutions with a recurrent back end | – | standard |
| M07 Lexicon and LM | None; 18-word closed set | None for word classification | – | standard |
| M08 Output | One of 18 words | Word class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | 38,391 clips, 18 words, 32 speakers; unreleased | German recognizers before 2022 on viseme or keyword tasks, of 2 (2) | – | standard |
| M12 Evaluation | Seen 87.3%, unseen 62.61%; one run | One value per system | – | standard |
| M13 Device and cost | Four V100 GPUs | Compute rarely reported | – | standard |

## Where the claims outrun the evidence

- "Comparable to English-language algorithms" (Abstract): the English word benchmark LRW has 500 classes [[6]](#ref-6), while with 18 classes chance is 5.6%<!--calc-->; the quoted English range (Sec. 1) mixes tasks and class counts.
- The 87.3% on seen speakers (Sec. 3) comes from an 8:1:1 split of clips within the 22 Dataset B speakers (Sec. 2.1; Table 1); nothing keeps clips of one source video out of both training and test, and the drop to unseen speakers is 24.7 points<!--calc-->.
- No majority-class baseline is given: the largest class, "beispiel", is 24% of the unseen-speaker set (Table 2), against 62.61% accuracy.
- "Dataset size impacts accuracy more than model choice" (Sec. 4): from Dataset A to B the speakers (6 to 22), validation set and class mix change at once (Tables 1–2), and models were compared on A only (Sec. 3).
- The "synergistic effects" of 3D convolutions plus GRUs (Sec. 4) restate the LipNet design [[9]](#ref-9).

## What the field needs next

- M11: release the 18-word set, or test on GLips with a speaker-disjoint split.
- M12: split seen-speaker data by source video; report a majority baseline and run spread.
- M05: compare face and mouth crops at matched input resolution.
- M02: measure label errors on a manually checked sample of training clips.

## Questions for the authors

- Were clips from one source video in both the training and the test split of Dataset B?
- How many validation and test clips were removed as mislabelled?
- How many runs or seeds stand behind each accuracy, and how large is their spread?
- Is the dataset, or its list of source videos and timestamps, available?

## Appendix: literature search

Dates: target first public 2022-01 (HNO online); prior before 2021-07, [concurrent] 2021-07 to 2022-07, [later] after 2022-07. Papers read in full: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8) (prior); [[5]](#ref-5) ([concurrent]); [[4]](#ref-4) ([later]).

- M11, german-language-lip-reading. Inclusion rule: machine lip-reading recognizers (visual-only or audio-visual; visemes, words, keywords or sentences) trained or tested on German speech video and reporting a recognition result, merged by real title; perception and neuroscience studies, clinical test material, synthesis and dubbing, surveys, visual language identification, and corpora of other languages that only name German in related work excluded; multilingual systems count when they report a German result; target versions excluded. Counts: 0 slot-filled; 76 keyword-matched records (main text names German at least twice, or title or component text names it), 54 unique studies, every one decided; included: 2 prior, 1 [concurrent], 8 [later]; usual design (pattern match): 2 of 2 prior German recognizers address visemes or keyword spotting, 0 a closed set of German words.
- M05, visual-speech-roi-selection (topic table, rule kept). Inclusion rule: visual or audio-visual speech recognition decoders classified by the facial region fed to the visual front end and by whether they compare regions; lip-to-speech synthesis excluded. Counts: 7,329 unique studies slot-filled for the sensor component; classification of 172 prior decoders before 2019-09: mouth or lip crop 133 (pattern match, mention count), whole face as decoder input 2, region-coverage comparisons 3; the interval 2019-09 to 2021-07 adds the matched face-against-mouth comparison [[8]](#ref-8). Known-item recall 1.0 (7 of 7 lip-reading decoders cited by the target).
- M02, word labels from a speech recognizer: compared with the corpora named in the text [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5); no count given.

## References

Numbered by first citation. BibTeX in the same order and keys: [development-and-evaluation-of-a-deep-learning-algorithm-for-german-word-recognition-from-lip-movements.bib](development-and-evaluation-of-a-deep-learning-algorithm-for-german-word-recognition-from-lip-movements.bib).

1. <a id="ref-1"></a>Pham, D. N., Rahne, T. “Development and evaluation of a deep learning algorithm for German word recognition from lip movements.” *HNO*, 2022, 70(6), 456-465. doi:[10.1007/s00106-021-01143-9](https://doi.org/10.1007/s00106-021-01143-9). arXiv:[2504.15792](https://arxiv.org/abs/2504.15792). Target. German original in HNO (online 2022-01-13); English translation on arXiv (2025-04). [wiki: arxiv-2504.15792](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.15792/article.md) [wiki: doi-10.1007-s00106-021-01143-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s00106-021-01143-9/article.md) [wiki: pmc-9160146-germandl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9160146-germandl/article.md) [wiki: pmc-9160146-germanlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9160146-germanlip/article.md)
2. <a id="ref-2"></a>Shdaifat, I., Grigat, R., Lütgert, S. “Viseme Recognition Using Multiple Feature Matching.” *Proc. Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-573](https://doi.org/10.21437/Eurospeech.2001-573). Prior; German viseme classification. [wiki: isca-shdaifat01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shdaifat01_eurospeech/article.md)
3. <a id="ref-3"></a>Momeni, L., Afouras, T., Stafylakis, T., Albanie, S., Zisserman, A. “Seeing wake words: Audio-visual Keyword Spotting.” *British Machine Vision Conference (BMVC) 2020*, 2020. arXiv:[2009.01225](https://arxiv.org/abs/2009.01225). Prior; visual keyword spotting on German TED video (LRS3-De). [wiki: arxiv-2009.01225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.01225/article.md)
4. <a id="ref-4"></a>Pham, D. N., Avramidis, E. “Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign Language.” *2025 19th International Conference on Automatic Face and Gesture Recognition (FG)*, 2025. arXiv:[2505.13784](https://arxiv.org/abs/2505.13784). Later; German closed-set word results on GLips subsets. [later] [wiki: arxiv-2505.13784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13784/article.md)
5. <a id="ref-5"></a>Schwiebert, G., Weber, C., Qu, L., Siqueira, H., Wermter, S. “A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning.” *Proc. Language Resources and Evaluation Conference (LREC) 2022*, 2022. arXiv:[2202.13403](https://arxiv.org/abs/2202.13403). Concurrent; GLips corpus. [concurrent] [wiki: arxiv-2202.13403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13403/article.md) [wiki: lrec22-glips](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-glips/article.md)
6. <a id="ref-6"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV) 2016, LNCS 10111*, 2017. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; subtitle-aligned word labels from broadcast video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
7. <a id="ref-7"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Proc. Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; YouTube clips with force-aligned transcripts. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md)
8. <a id="ref-8"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356-363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Prior; face against mouth input with one network. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
9. <a id="ref-9"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. doi:[10.48550/arXiv.1611.01599](https://doi.org/10.48550/arXiv.1611.01599). arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; three spatiotemporal convolutions plus two Bi-GRUs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
