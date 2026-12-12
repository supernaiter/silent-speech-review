# Analysis of Visual Features for Continuous Lipreading in Spanish

David Gimeno-Gómez, Carlos-D. Martínez-Hinarejos. Proc. IberSPEECH 2021, pp. 220-224. [doi:10.21437/IberSPEECH.2021-47](https://doi.org/10.21437/IberSPEECH.2021-47) · [arXiv:2311.12468](https://arxiv.org/abs/2311.12468)

## Verdict

The headline 23.7 ± 6.4% WER [[1]](#ref-1) had no shared measure at publication and has none today: it was decoded with a language model estimated from the 120 test sentences (Sec. 5), whereas earlier Spanish visual-only systems recognised 23% of words on AV@CAR with the same speakers in training and test [[2]](#ref-2) and 20% on VLRF with no word-level constraints [[3]](#ref-3). Today the best result from the same broadcast source is 58.4 ± 1.0% speaker-independent WER, and 21.8 ± 3.0% on VLRF [[4]](#ref-4). With an open language model the pipeline exceeded 90% WER (Sec. 5), close to the authors' later eigenlip baseline on the 13-hour corpus release, 95.9 ± 0.2% [[5]](#ref-5). The changed component, a comparison of geometric, eigenlip and autoencoder features with z-score normalisation in one GMM-HMM, is standard: Lan et al. had run the same kind of comparison with per-speaker z-scores and held-out speakers on read sentences, scored in visemes [[6]](#ref-6). The test-text language model is behind: of 20 earlier visual-only sentence recognisers, 5 name training-set or external language-model text, 5 use no external word model, and none states text that includes the test sentences (Appendix). The conclusion that eigenlips plus deep features is best (Sec. 6) does not survive the paper's own intervals: three other configurations lie within 3.1 points, all selected on the test partition<!--calc-->.

## Against the field, component by component

### M06 Processing: visual feature family and normalisation

**Usual approach:** hand-crafted shape or appearance features, speaker-normalised, decoded by HMMs and compared on the same recordings: Lan et al. tested seven feature sets, AAM against DCT, with per-speaker z-scores and 12 held-out-speaker folds on read sentences, reporting viseme accuracy [[6]](#ref-6). The target repeats that design and takes its normalisation from that paper (Sec. 5).

**State of the art:** learned front ends pre-trained on English and fine-tuned on Spanish, 58.4 ± 1.0% WER on the LIP-RTVE speaker-independent test (2024) [[4]](#ref-4).

Every cell of Table 2 shares data, labels and language model, but the ranking is not resolved: the combination's gain over deep features alone, 23.7 ± 6.4 against 31.7 ± 7.3, is not significant by the authors' own statement (Sec. 5). The per-utterance collapse of deep features (46.6 to 72.4 raw) is offered as a possible lighting effect (Sec. 5), untested. Verdict: standard.

### M07 Language model: text the decoder may use

**Usual approach:** of 20 earlier visual-only recognisers of open sentence text with a word-level result, 10 use a word language model without stating its text, 5 name training-set or external text, 5 use no external or word-level model, and none states text that includes the test sentences (Appendix). The target estimates its model "only from the text included in the test partition" (Sec. 5).

**State of the art:** the best Spanish visual-only result on the same broadcast source uses the released character language model of Ma et al. (2024) [[4]](#ref-4); the LIP-RTVE baseline used about 80k sentences of other RTVE news programmes [[5]](#ref-5).

Only one prior states that the test sentences are kept out, a trigram from 5000 RM sentences held out from the recorded set [[7]](#ref-7); others name training-set text [[8]](#ref-8), training-set video subtitles [[9]](#ref-9) or LibriSpeech and LRS2 pre-train text [[10]](#ref-10) without stating test overlap. The authors state the restriction openly as a way to compare features when open decoding fails (Sec. 5), but the drop from above 90% to 23.7% WER then measures how much the 120-sentence model narrows the search, not lip reading<!--calc-->. Verdict: behind, against the best comparable work [[8]](#ref-8).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Spanish newscast speech | Voiced read or broadcast speech | – | standard |
| M02 Training-only supervision | Phoneme units and word transcripts | Text transcripts | – | standard |
| M03 Training and adaptation | Monophone GMM-HMM; PCA and autoencoder on mouth crops | Recogniser trained on the target corpus only | – | standard |
| M04 Use-time action | Offline, video only, voiced speech | Voiced speech, video only | – | standard |
| M05 Sensors | Broadcast video, 32x16 mouth crop | Camera, mouth region | – | standard |
| M06 Processing and decoding | Geometric, eigenlip and autoencoder features; z-scores; delta-delta; 2-state HMM | Hand-crafted features, speaker-normalised, in an HMM | – | standard |
| M07 Lexicon and LM | Word LM from the 120 test sentences | Word LM, text source mostly unstated (10) | External character LM, 58.4% SI WER [[4]](#ref-4) | behind |
| M08 Output | Spanish word sequence | Word sequence | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | RTVE database transcriptions | Corpus transcriptions | – | standard |
| M12 Evaluation | Held-out speakers, 120 test utterances, bootstrap intervals, no development set | Held-out speakers, WER | – | standard |
| M13 Device and cost | None (offline study) | – | – | not applicable |

## Where the claims outrun the evidence

- **Best representation.** Sec. 6 concludes that eigenlips plus deep features "provide the best approach to interpret speech visually". Table 2 scores 56 configurations on one 120-utterance test partition with no development set<!--calc-->; the winner's interval, 17.3 to 30.1, overlaps geometric plus eigenlips (26.1 ± 6.2, 26.6 ± 6.0) and the per-utterance combination (26.8 ± 7.2)<!--calc-->. The authors concede non-significance only against deep features alone (Sec. 5).
- **Closed-set transfer.** Every feature verdict assumes the test-sentence language model; the open-model figure is only "greater than 90%" for unnamed features (Sec. 5).
- **Test-speaker statistics.** Per-speaker z-scores use "all the utterances of a speaker" (Sec. 5), so test utterances are normalised with the test speaker's own test data, which assumes the speaker is known at test, as in Lan et al. [[6]](#ref-6).

## What the field needs next

- M07: rerun the feature comparison with a language model from external newscast text, as the later corpus release provides [[5]](#ref-5).
- M12: choose configurations on a development partition and compare them with paired bootstrap tests.
- M06: retest learned features with normalisation statistics that exclude the decoded utterance.

## Questions for the authors

- Was the autoencoder trained with test speakers' frames (Sec. 4.3)?
- How were the language-model weight and insertion penalty chosen, and on which partition?
- Is the lexicon restricted to the test words?
- Why does Table 1 list 57 speakers while the partitions hold 43 and 13?

## Appendix: literature search

**M07, continuous-lipreading-language-model-text-source.** Inclusion rule: visual-only machine lip-reading recognisers that decode open sentence text (read, broadcast or in-the-wild sentences; not digit strings, letters, GRID command sentences or phrase classification) and report a word-level result, from the candidates whose record names a camera modality, a lip-reading or visual speech recognition term, an HMM, GMM or Kaldi recogniser and continuous, sentence, connected or large-vocabulary speech, plus the decoders the target cites and a whole-collection main-text keyword scan for language models tied to test data; versions merged by real title; dated against 2021-03 (prior before 2020-09, [concurrent] 2020-09 to 2021-09, [later] after). Audio-lattice rescoring is not visual-only decoding; viseme- or phone-level results do not count.

- Counts: 119 unique studies slot-filled for this component; 124 unique candidates matching the HMM population pattern (keyword matches), a further sentence-corpus pattern scan (LRS, LRS2, LRS3, LSVSR, TCD-TIMIT) and 33 further records from the main-text keyword scan, every one decided; decoders cited by the target added. Included: 20 prior, 3 [concurrent], 5 [later].
- Design labels over the 20 prior recognisers (confirmed, unique studies): word language model, text source not stated 10; training-set or external text 5 (test sentences stated as kept out only in [[7]](#ref-7); also [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10)); no external or word-level language model 5; text that includes the test sentences 0. [[6]](#ref-6) reports viseme accuracy only and is excluded.
- Main-text keyword scan for a language model or n-gram tied to test sentences: 30 sampled matches read at the matching passage; no earlier camera lip-reading recogniser estimates its language model from test sentences. Known-item recall 1.0 (5 of 5 cited decoders present in the collection).
- Read at the deciding passages: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3), [[2]](#ref-2) (prior); [[5]](#ref-5), [[4]](#ref-4) ([later]).

**M06, visual feature family and normalisation.** No count is given for this component; the verdict rests on the prior read in full, [[6]](#ref-6), which the target cites for its normalisation (Sec. 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Analysis of Visual Features for Continuous Lipreading in Spanish.” *Proc. IberSPEECH 2021*, 2021, 220-224. doi:[10.21437/IberSPEECH.2021-47](https://doi.org/10.21437/IberSPEECH.2021-47). arXiv:[2311.12468](https://arxiv.org/abs/2311.12468). Target. [wiki: doi-10.21437-iberspeech.2021-47](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-iberspeech.2021-47/article.md) [wiki: arxiv-2311.12468](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12468/article.md)
2. <a id="ref-2"></a>Fernandez-Lopez, A., Sukno, F. M. “Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading.” *Proc. 12th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications (VISIGRAPP 2017)*, 2017, 52-63. doi:[10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063). arXiv:[1704.08035](https://arxiv.org/abs/1704.08035). Prior; continuous Spanish lip reading on AV@CAR, 19 speakers; the target cites its extended chapter version. [wiki: arxiv-1704.08035](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08035/article.md)
3. <a id="ref-3"></a>Fernandez-Lopez, A., Martinez, O., Sukno, F. M. “Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database.” *12th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2017)*, 2017, 208-215. doi:[10.1109/FG.2017.34](https://doi.org/10.1109/FG.2017.34). arXiv:[1704.08028](https://arxiv.org/abs/1704.08028). Prior; VLRF Spanish corpus with a visual-only recogniser, cited by the target. [wiki: arxiv-1704.08028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08028/article.md)
4. <a id="ref-4"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Later; same authors; best LIP-RTVE speaker-independent video-only result. [later] [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
5. <a id="ref-5"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild.” *Proceedings of the Thirteenth Language Resources and Evaluation Conference (LREC 2022)*, 2022, 2750-2758. arXiv:[2311.12457](https://arxiv.org/abs/2311.12457). Later; same authors; the extended 13-hour release of the same broadcast source, with GMM-HMM baselines. [later] [wiki: lrec22-liprtve](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-liprtve/article.md) [wiki: arxiv-2311.12457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12457/article.md)
6. <a id="ref-6"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010, paper S7-3. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> Prior; cited by the target as the source of its z-score normalisation; reports viseme accuracy only. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
7. <a id="ref-7"></a>Thangthai, K., Harvey, R., Cox, S., Theobald, B. “Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs.” *Proc. Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015, 127-131. <https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html> Prior; cited by the target; language model trained on sentences held out from the recorded set. [wiki: isca-thangthai15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai15b_avsp/article.md)
8. <a id="ref-8"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Proc. Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Prior; not cited by the target. [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
9. <a id="ref-9"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; language model from the subtitles of the training-set source videos. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
10. <a id="ref-10"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture.” *2018 IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; language model from LibriSpeech and LRS2 pre-train transcriptions. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)
