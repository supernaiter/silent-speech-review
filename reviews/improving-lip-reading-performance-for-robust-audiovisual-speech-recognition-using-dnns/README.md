# Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs

Kwanchiva Thangthai, Richard Harvey, Stephen Cox, Barry-John Theobald. FAAVSP 2015, Vienna, 2015, pp. 127-131. [ISCA Archive](https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read RM sentences, one speaker | Voiced read speech |  | ● Standard (–) |
| M02 Teacher signal | CD-GMM state alignments | Forced alignment |  | ● Standard (–) |
| M03 Train / calibrate | Kaldi tanh recipe; clean or SNR-matched audio | Recipe training |  | ● Standard (–) |
| M04 Use-time act | Offline | Offline |  | ● Standard (–) |
| M05 Sensing | Frontal video, 23-dim AAM; audio with babble | Mouth features plus microphone |  | ● Standard (–) |
| M06 Decoding | Four-layer DNN on CD-HMM states, 40-dim LDA-MLLT; concatenation fusion | Recognizer without a network | 27 of 46 | ▲ Ahead (Network scorers earlier only on 30 words or fewer (Appendix); 84.67% vs 49.19% on the same folds (Table 1).) |
| M07 Runtime aids | Word trigram, perplexity 13.73 | Lexicon with n-gram |  | ● Standard (–) |
| M08 Output | Words | Words |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | RM-3000 transcripts | Corpus transcripts |  | ● Standard (–) |
| M12 Evaluation | Ten folds with standard errors; nine SNRs; HTK baseline 47.48% | Gaussian-mixture HMM baseline |  | ● Standard (–) |
| M13 Hardware & limits | Not reported | Offline |  | – Not applicable (–) |

</details>

## Verdict

On visual-only RM-3000 (one speaker, about 1000 words, ten folds), the paper's 84.67% word accuracy [[1]](#ref-1) was a new best over the 76.14% of the corpus author's 2015 thesis [[2]](#ref-2), though the margin mixes language-model order, folds and features; it is still the best RM-3000 figure in the same group's 2017 table [[3]](#ref-3), with no later word-recognition result on the corpus (Appendix). The changed component, a DNN scoring context-dependent HMM states (M06), is ahead by design: of 46 earlier lip-reading decoders whose text names a network, 9 used one as scorer for continuous speech, all on letters, numbers or digits and six from one group (Appendix), so this is the first such scorer on a 1000-word task (Appendix). The abstract's 37.19-point gain is measured against an HTK baseline at 47.48%, 28.10 points below the thesis's triphone HMM [[2]](#ref-2), which suggests the abstract overstates the network's contribution several-fold<!--calc-->. The audio-visual half is weaker: plain concatenation falls to audio-only behaviour below 5 dB (Abstract), which weighted hybrid fusion had avoided on 30 numbers in 2001 [[4]](#ref-4).

## Against the field, component by component

### M06 Processing: network scorer for continuous lip reading, and fusion

**Usual approach:** Of 46 earlier lip-reading or audio-visual decoders whose text names a neural network, 27 use no network inside the recognizer; 9 score continuous speech with one, all on letters, numbers or digits, six of them from one group on one 30-number corpus [[5]](#ref-5), [[4]](#ref-4) (Appendix).
**State of the art:** In 2017 the same group still lists this paper's 84.67% as the RM-3000 best [[3]](#ref-3) (Table 1); no later word-recognition result on the corpus exists (Appendix).

The closest earlier designs are small: an MS-TDNN on spelled letters, 45-55% visual alone [[5]](#ref-5) (Abstract), and a hybrid ANN/HMM on 30 numbers, 22.1% video-only WER [[4]](#ref-4) (Table 2), each from one male speaker. None of the 46 earlier decoders uses a network scorer on more than 30 words (Appendix), so the verdict is ahead by design. The result supports it only in part: the DNN beats the paper's own Gaussian-mixture rerun by 35.48 points<!--calc--> (Table 1), of which 28.30 come from the network on raw AAM features (77.49%) and 7.18 from a 40-dimensional LDA-MLLT projection the Gaussian-mixture system is not given<!--calc-->. Its 8.53-point lead<!--calc--> over the thesis's 76.14% [[2]](#ref-2) (Table 7.7) is not matched: the thesis drew its folds at random (Ch. 6) and tuned a bigram's scale and insertion penalty for the best decoding (Sec. 7.3.1), and on TCD-TIMIT the same group's DNN-HMM gains 13.86 points<!--calc--> from bigram (53.83%) to trigram (67.69%) alone [[6]](#ref-6) (Table 3). Verdict: ahead.

Fusion trails. The paper concatenates MFCC and AAM vectors (Sec. 3.1); in 10,400-word recognition concatenation gave a 4 dB effective SNR gain against 6 dB for HiLDA fusion and raised WER at 19.5 dB SNR to 13.3% from 12.4% [[7]](#ref-7) (Sec. 3). Weighted fusion stayed below video-only error at -6 dB babble, 21.4% against 22.1% [[4]](#ref-4) (Table 2); here the clean-trained audio-visual system follows the audio-only curve below 5 dB (Sec. 5.3).

### M12 Evaluation: baseline strength

**Usual approach:** A Gaussian-mixture HMM baseline; on this corpus the corpus author's triphone HMM with a word bigram reaches 75.58% [[2]](#ref-2) (Table 7.4), a thesis the paper cites for the corpus (Sec. 4.1) without comparing results.
**State of the art:** That 75.58% (2015) remains the strongest HMM figure on RM-3000 (Appendix); this paper's own HTK baseline is 47.48% (Table 1).

The HTK baselines follow a WSJ recipe (Sec. 4.5) on 23-dimensional AAM vectors with no deltas or normalisation described (Sec. 4.4). That undoes the abstract's "gain of 37.19%" and the conclusion's "huge improvement on the baseline HMM performance of 33%" (Sec. 6): against the thesis's HMM the gain is 9.09 points<!--calc-->, and that still mixes language-model order and features. The ten-fold protocol with standard errors (Table 1) is sound, and with one corpus the three-work condition for behind cannot be met; verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read RM sentences, one speaker | Voiced read speech | – | standard |
| M02 Training-only supervision | CD-GMM state alignments | Forced alignment | – | standard |
| M03 Training and adaptation | Kaldi tanh recipe; clean or SNR-matched audio | Recipe training | – | standard |
| M04 Use-time action | Offline | Offline | – | standard |
| M05 Sensors | Frontal video, 23-dim AAM; audio with babble | Mouth features plus microphone | – | standard |
| M06 Processing and decoding | Four-layer DNN on CD-HMM states, 40-dim LDA-MLLT; concatenation fusion | Recognizer without a network (27) | 84.67% on RM-3000, still the best listed [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Word trigram, perplexity 13.73 | Lexicon with n-gram | – | standard |
| M08 Output | Words | Words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | RM-3000 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Ten folds with standard errors; nine SNRs; HTK baseline 47.48% | Gaussian-mixture HMM baseline | 75.58% triphone HMM on RM-3000 [[2]](#ref-2) | standard |
| M13 Device and cost | Not reported | Offline | – | not applicable |

## Where the claims outrun the evidence

- The "highest accuracy reported to date" for large-vocabulary continuous lip reading (Sec. 5.1) holds for RM-3000 only: one speaker and a trigram of perplexity 13.73 (Sec. 4.3), far from the 10,400-word speaker-independent task of [[7]](#ref-7) (Sec. 3).
- The language-model scale is searched over 9-20 (Sec. 3.2); each fold has a 300-utterance development set (Sec. 4.2), but the paper does not say the scale was chosen on it.
- "HiLDA" names two different transforms (Secs. 2.2, 3.1.1), neither the audio-visual HiLDA fusion of [[7]](#ref-7) (Sec. 3).
- The 10 and 12 dB effective gains (Abstract) compare DNN with Gaussian-mixture systems (Sec. 5.3), not audio-visual with audio-only, and are read from figures with no stated rule (Figs. 3-4).
- Matched-condition audio-visual results end "close to the visual-only performance" (Sec. 5.4, Fig. 6), with no reported gain over lip reading alone, unlike [[4]](#ref-4) (Table 2).

## What the field needs next

- M06: a Gaussian-mixture system on the same LDA-MLLT features and folds, to separate the network's gain from the front end's.
- M06: weighted fusion of DNN posteriors at the nine SNRs, reported against video-only.
- M07: word accuracy with the scale fixed on development data and with a bigram or no language model.
- M12: a speaker-independent multi-speaker test, as the authors plan (Sec. 6).

## Questions for the authors

- Which data selected the language-model scale within 9-20?
- Are the standard errors in Table 1 computed over the ten folds?
- Did the HTK baselines get delta features or normalised AAM vectors?

## Appendix: literature search

- M06, neural-scorer-continuous-lipreading. Inclusion rule: earlier lip-reading, visual speech recognition and audio-visual speech recognition decoders (first public before 2015-03) of the lip-reading population whose main text names a neural network, each labelled for what the network does in the recognizer; perception, neuroimaging, synthesis, tracking-only studies and overviews excluded; versions counted once; decoders the target cites added; target excluded. Dated against 2015-09: prior before 2015-03, [concurrent] 2015-03 to 2016-03, [later] after. Counts: keyword population 975 unique studies of all years (keyword matches), 7,345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision. Prior decoders naming a network: 46 (confirmed, per-study labels), including Heckmann et al. 2003, added from the keyword check, Noda et al. 2015 (online 2014-12), and two works known only from the target's citations (Huang and Kingsbury 2013, Srivastava and Salakhutdinov 2014); 182 earlier lip-reading studies naming no network and 16 non-decoders or overviews excluded. Network role among the 46: state or word scorer for continuous speech 9 (spelled letters, numbers or digits; at most 30 words; 6 from the Heckmann and Berthommier group, 2 from the Waibel group, 1 known only from the target's description), features for a Gaussian-mixture HMM 2, classifier of isolated units or frames 8, segmentation or stream weights only 6, named only 21. Keyword check for hybrid network-HMM or MS-TDNN wording with lip-reading wording over 1,697 earlier main texts: 17 matches, 7 decoders with their own hybrid scorer, 6 of them in the population before the check; none on a vocabulary above 30 words. Deciding priors read: [[5]](#ref-5), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7); read at the matching passage: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6). Known-item recall 1.0 (1 of 1 cited decoder in the collection).
- RM-3000 results used for the standing and the M12 baseline: the corpus author's thesis, May 2015, 75.58% triphone HMM and 76.14% with confusion transducers [[2]](#ref-2) (Tables 7.4, 7.7), repeated in the [later] journal version [[9]](#ref-9) (Table 5). All main texts in the collection naming RM-3000: 19 records, about 11 studies<!--calc-->: this paper, the journal version, the same group's 2017 table listing 84.67% as the corpus best [[3]](#ref-3) (Table 1), Websdale and Milner 2017 (mask estimation for speech enhancement, not word recognition), surveys and tables of 2020 and 2021, and later corpus and Spanish lip-reading papers that only describe the corpus. No later word-recognition result on RM-3000.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Thangthai, K., Harvey, R., Cox, S., Theobald, B. “Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs.” *FAAVSP 2015, the 1st Joint Conference on Facial Analysis, Animation, and Auditory-Visual Speech Processing, Vienna*, 2015, 127-131. <https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html> Target. [wiki: isca-thangthai15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai15b_avsp/article.md)
2. <a id="ref-2"></a>Howell, D. L. “Confusion Modelling for Lip-Reading.” *PhD thesis, School of Computing Sciences, University of East Anglia*, 2015. <https://ueaeprints.uea.ac.uk/id/eprint/53395/> Corpus author's thesis, May 2015, four months before the target and cited by it (ref. 18); first report of the RM-3000 HMM results. [concurrent]
3. <a id="ref-3"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Same group; RM-3000 best value tabulated in 2017. [later] [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md)
4. <a id="ref-4"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A Hybrid ANN/HMM Audio-Visual Speech Recognition System.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Deciding prior: hybrid network-HMM on 30 numbers with weighted fusion. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94), Yokohama*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Deciding prior: MS-TDNN on continuously spelled letters. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Thangthai, K., Harvey, R. “Building Large-vocabulary Speaker-independent Lipreading Systems.” *Interspeech 2018*, 2018, 2648-2652. doi:[10.21437/Interspeech.2018-2112](https://doi.org/10.21437/Interspeech.2018-2112). Same group; effect of language-model order on DNN-HMM lip reading. [later] [wiki: isca-thangthai18_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18_lipread/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Deciding prior: matched and mismatched training, concatenative against HiLDA fusion. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
8. <a id="ref-8"></a>Mroueh, Y., Marcheret, E., Goel, V. “Deep Multimodal Learning for Audio-Visual Speech Recognition.” *2015 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2015, 2130-2134. doi:[10.1109/ICASSP.2015.7178347](https://doi.org/10.1109/ICASSP.2015.7178347). arXiv:[1501.05396](https://arxiv.org/abs/1501.05396). Deciding prior: DNNs on a large-vocabulary corpus, frame-level phone classification only. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-multimodal-learning-for-audio-visual-speech-recognition) [wiki: arxiv-1501.05396](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1501.05396/article.md)
9. <a id="ref-9"></a>Howell, D., Cox, S., Theobald, B. “Visual Units and Confusion Modelling for Automatic Lip-reading.” *Image and Vision Computing*, 2016, 51, 1-12. doi:[10.1016/j.imavis.2016.03.003](https://doi.org/10.1016/j.imavis.2016.03.003). Journal version of the thesis results, printed after the target. [later] [wiki: doi-10.1016-j.imavis.2016.03.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imavis.2016.03.003/article.md) [wiki: imavis-58310-visunits](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/imavis-58310-visunits/article.md)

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
- [`components/M06/neural-scorer-continuous-lipreading.csv`](../../components/M06/neural-scorer-continuous-lipreading.csv): M06 topic "neural-scorer-continuous-lipreading", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 27, 5 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (decoding standard); no decoding, unlike earlier IBM work (evaluation behind).
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (evaluation behind).
- [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/) (2015). Level with the authors' earlier 67.8% on AusTalk digits (69.1%, no fold spread, comparison protocol unstated); audio-trained visual features date from 2011, and no video-only control is given.
- [Reconstructing intelligible audio speech from visual speech features](../reconstructing-intelligible-audio-speech-from-visual-speech-features/) (2015). Visual-feature regression and noise excitation are standard; listener scores lack the spread 4 earlier tests report (evaluation, behind); audio-only peaks at 40.0% without oracle excitation.
- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
