# Towards Lipreading Sentences with Active Appearance Models

George Sterpu, Naomi Harte. Proc. AVSP 2017 (Stockholm), 2017. [doi:10.21437/AVSP.2017-14](https://doi.org/10.21437/AVSP.2017-14); [arXiv:1805.11688](https://arxiv.org/abs/1805.11688)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read TIMIT sentences, voiced, 56 volunteers | Read speech |  | ● Standard (Audio recorded but not used by the visual recognizer.) |
| M02 Teacher signal | 12-viseme transcriptions supplied with the corpus | Class labels |  | ● Standard (Phoneme-to-viseme mapping from earlier work of the group.) |
| M03 Train / calibrate | Speaker-dependent HMMs, 67 sentences per speaker | Training on the test speakers |  | ● Standard (Global AAMs trained on about 1100 frames from 5 sentences per speaker.) |
| M04 Use-time act | Offline sentence recognition | Offline recognition |  | ● Standard (No online decoding.) |
| M05 Sensing | Frontal camera video | Frontal camera |  | ● Standard (Corpus video.) |
| M06 Decoding | Patch and SIFT AAMs from automatic landmarks against 44-coefficient DCT; monoviseme HMMs | Holistic appearance AAM, of 20 | 20 of 20 | ▲ Ahead (First patch- and SIFT-based AAMs in a lip reader; converge more often against automatic landmarks; recognition about 25%, below DCT, with no language model.) |
| M07 Runtime aids | No language model; bigram mentioned in discussion | Language model in decoding |  | ● Standard (Bigram results given in prose only.) |
| M08 Output | 12 viseme classes | Viseme or phoneme units |  | ● Standard (Same units as the corpus baseline.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted transcripts | Prompted transcripts |  | ● Standard (Corpus transcriptions.) |
| M12 Evaluation | Release speaker-dependent split, one run, accuracy and correctness | Fixed partition, one figure per system |  | ● Standard (No per-speaker spread or significance test; person-specific test on two speakers.) |
| M13 Hardware & limits | AAM fitting about one day per speaker serially for four face models; run on a 160-core cluster | Cost rarely reported |  | ● Standard (No real-time figures.) |

</details>

## Verdict

At publication the paper's best system, DCT features in a monoviseme HMM, reached 31.59% 12-viseme accuracy on the 56-speaker speaker-dependent TCD-TIMIT protocol with no language model, 3 points below the 34.54% the corpus release reported for the same protocol, a gap the authors state themselves (Sec. 4.2) [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3), and its AAM features scored 25.28% [[4]](#ref-4); today the same group reaches 66.27% with an attention decoder, but on the split minus the shared SA sentences and with an implicit language model that alone gives 45.87% from zero input [[4]](#ref-4). The one changed component is the AAM front end: patch-based and SIFT-based AAMs trained from automatic landmarks, a design none of the 20 earlier AAM lip readers used (Appendix), and it is ahead by design on that novelty; both patch models converge on more than 95% of frames against automatic reference landmarks (Sec. 4.1), where the holistic pixel AAM converged on less than 60% (Sec. 4.2). It is not a recognition gain: holistic SIFT matches the patch models at about 25%, and all four AAMs trail DCT by more than 6 points in the authors' own matched comparison (Abstract; Fig. 8). The abstract's hedged call for a rethink of feature modelling rests on low absolute accuracy, and the paper does not separate feature from recognizer, as the authors state (Sec. 5); later work bears out both, with DCT rising to 61.52% under an attention decoder and CNN features adding about 5 points [[4]](#ref-4)<!--calc-->. The finding that person-specific AAMs add nothing rests on two speakers with opposite outcomes (Table 2).

## Against the field, component by component

### M06 Processing: AAM formulation and training against DCT

**Usual approach:** All 20 earlier lip readers that build AAM features model the whole texture inside the landmark mesh (holistic appearance), fitted from hand-labelled frames or a tracker (Appendix) [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Four of them ran a matched AAM-against-DCT comparison: AAM won on GRID [[8]](#ref-8) and on a 12-speaker continuous corpus of about 1000 words [[9]](#ref-9), DCT won on IBM ViaVoice lattice rescoring, 58.14% against 64.00% WER [[10]](#ref-10). The paper fits patch-based and SIFT-based AAMs, trained from OpenFace landmarks on about 1100 frames, against DCT under identical HMMs (Sec. 3.2; Sec. 3.4).

**State of the art:** On the speaker-dependent 12-viseme split minus the SA sentences, 66.27% viseme accuracy with a 2D CNN and BiLSTM attention decoder that carries an implicit language model (2018) [[4]](#ref-4) [later]; within the paper's window, 46.61% with context-dependent DNN-HMMs on Eigenlips [[3]](#ref-3) [concurrent]. The paper's AAM front end, at 25.28%, sits 9.26 points below the earlier DCT baseline of 34.54%<!--calc-->.

The authors' claim that every earlier AAM lip reader modelled the entire appearance (Sec. 3.2) holds: none of the 40 earlier decoders that name an AAM uses a patch-based or feature-based variant (Appendix). The part models are not new, as the authors acknowledge (Sec. 3.2). Their result is matched in data, labels and recognizer, so the 6-point gap is a fair test of global, automatically trained AAMs; it is not a test of the per-speaker trackers behind the earlier AAM wins, a difference the authors point out themselves (Sec. 5) [[9]](#ref-9). The patch models' fitting advantage comes from face alignment work the authors cite (Sec. 3.2). Verdict: ahead, by design, as the first patch and SIFT AAMs in a lip reader; no recognition gain; repetition is 56 speakers on one fixed split.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read TIMIT sentences, voiced, 56 volunteers | Read speech | – | standard |
| M02 Training-only supervision | 12-viseme transcriptions supplied with the corpus | Class labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMMs, 67 sentences per speaker | Training on the test speakers | – | standard |
| M04 Use-time action | Offline sentence recognition | Offline recognition | – | standard |
| M05 Sensors | Frontal camera video | Frontal camera | – | standard |
| M06 Processing and decoding | Patch and SIFT AAMs from automatic landmarks against 44-coefficient DCT; monoviseme HMMs | Holistic appearance AAM, of 20 (20) | 66.27% viseme accuracy, TCD-TIMIT speaker-dependent split minus SA sentences, attention decoder with implicit language model [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | No language model; bigram mentioned in discussion | Language model in decoding | – | standard |
| M08 Output | 12 viseme classes | Viseme or phoneme units | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted transcripts | Prompted transcripts | – | standard |
| M12 Evaluation | Release speaker-dependent split, one run, accuracy and correctness | Fixed partition, one figure per system | – | standard |
| M13 Device and cost | AAM fitting about one day per speaker serially for four face models; run on a 160-core cluster | Cost rarely reported | – | standard |

## Where the claims outrun the evidence

- **Feature and recognizer are not separated.** A bigram improves accuracy by up to 10% for the best AAM and 3% for DCT, in the paper's words, narrowing the gap to under 1 point (Sec. 5); no table gives these numbers, and the later paper puts DCT with a bigram at up to 35% [[4]](#ref-4). The 6-point deficit holds only without a language model. The authors propose an LSTM on the same features (Sec. 5); in that later test a zero-input decoder reaches 45.87%, owed largely to its implicit language model [[4]](#ref-4) [later].
- **Recognition gain of patch models.** The authors conclude that patch models, especially with SIFT, achieve much higher fitting "and implicitly recognition accuracy" than holistic ones (Sec. 5), yet holistic SIFT performs like both patch models, at about 25% (Sec. 4.2; Fig. 8).
- **Person-specific models on two speakers.** The person-specific face AAM scores 42.62% against 44.66% for the global one on speaker 03F, but 43.24% against 41.76% on 34M (Table 2). No significance test is reported.
- **A weaker DCT baseline.** The release used 4-state HMMs [[3]](#ref-3); the authors report 1-2 points more with 4-state HMMs and a doubled frame rate, and revert for a fair AAM comparison (Sec. 4.2).

## What the field needs next

- M06: the patch and SIFT AAM features under the sequence model of [[4]](#ref-4), with DCT on the same split, to separate feature quality from the HMM.
- M07: the bigram results in a table, with the text the language model was trained on.

## Questions for the authors

- On which data was the ROI size chosen from the five values tried (Sec. 2.1)?
- Are the two SA sentences shared by all speakers in the training and test sets?
- What is the per-speaker spread behind the 6-point DCT advantage?

## Appendix: literature search

**M06, aam-shape-versus-appearance-features.** Inclusion rule for this review: lip-reading decoders of one filtered population (record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; versions merged by record key and real title; non-decoders removed by a checked list and a recognizer-term filter; target excluded), first public before 2017-02, whose main text names an active appearance model, each read at the matching passages and labelled by use, AAM formulation (holistic, patch-based, feature-based) and matched AAM-against-DCT comparison; decoders the target cites with no source text are labelled from the target's description.

- Counts: 7,345 unique studies slot-filled for this component; 193 studies of the topic table's 866-study population name an AAM, ASM, lip-contour or shape-only term (keyword matches, unique studies, all years). This review's population, rebuilt with the same filters and dated against 2017-08, holds 870 decoders<!--calc-->: 152 prior, 37 [concurrent], 661 [later], 20 date unresolved; the topic table's 866-study population was built for an earlier target.
- Design labels (confirmed, unique studies): 40 prior decoders name an AAM; 18 use AAM features in their own recognizer and 22 only mention AAMs; with 2 cited decoders with no source text (Paleček and Chaloupka 2013; Berry, Kokaram and Harte 2011), 20 earlier AAM lip readers. Holistic appearance 20 of 20; patch-based or feature-based 0 of 20. Matched AAM against DCT 4 of 20: AAM ahead 2, DCT ahead 1, direction not given 1; large-vocabulary continuous 2. Keyword check for patch, part-based, SIFT or HOG AAM wording: 0 of 40 prior and 0 of 20 [concurrent] AAM-naming decoders.
- Known-item recall 1.0 (5 of 5 cited decoders present in the collection; 3 cited decoders have no source text).
- Read at the deciding passages: [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10) (prior); [[3]](#ref-3) ([concurrent]); [[4]](#ref-4) ([later]). Earlier entries of the topic table: [[5]](#ref-5), [[11]](#ref-11), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sterpu, G., Harte, N. “Towards Lipreading Sentences with Active Appearance Models.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017. doi:[10.21437/AVSP.2017-14](https://doi.org/10.21437/AVSP.2017-14). arXiv:[1805.11688](https://arxiv.org/abs/1805.11688). Target. [wiki: arxiv-1805.11688](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.11688/article.md) [wiki: isca-sterpu17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu17_avsp/article.md)
2. <a id="ref-2"></a>Harte, N., Gillen, E. “TCD-TIMIT: An Audio-Visual Corpus of Continuous Speech.” *IEEE Transactions on Multimedia*, 2015, 17(5), 603-615. doi:[10.1109/TMM.2015.2407694](https://doi.org/10.1109/TMM.2015.2407694). Prior; corpus and speaker-dependent 12-viseme DCT baseline, 34.54% as reported in Thangthai et al. 2017.
3. <a id="ref-3"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Concurrent; same TCD-TIMIT speaker-dependent split, context-dependent DNN-HMMs. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
4. <a id="ref-4"></a>Sterpu, G., Saam, C., Harte, N. “Can DNNs Learn to Lipread Full Sentences?.” *2018 25th IEEE International Conference on Image Processing (ICIP)*, 2018. doi:[10.1109/ICIP.2018.8451388](https://doi.org/10.1109/ICIP.2018.8451388). arXiv:[1805.11685](https://arxiv.org/abs/1805.11685). Later; same group and protocol, SA sentences removed, sequence-to-sequence models. [later] [wiki: arxiv-1805.11685](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.11685/article.md)
5. <a id="ref-5"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Auditory-Visual Speech Processing (AVSP 1998)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; holistic AAM against ASM on AVLetters; conference version of the target's ref. [12]. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
6. <a id="ref-6"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; whole-face visemic AAM with speaker adaptation, CUAVE digits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
7. <a id="ref-7"></a>Thangthai, K., Harvey, R., Cox, S., Theobald, B. “Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs.” *Proc. FAAVSP 2015*, 2015. <https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html> Prior; AAM built from 20-30 hand-labelled frames. [wiki: isca-thangthai15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai15b_avsp/article.md)
8. <a id="ref-8"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Prior; AAM against DCT on GRID, AAM ahead; the target's ref. [14]. [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
9. <a id="ref-9"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *Proc. AVSP 2010*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> Prior; AAM against DCT on a 12-speaker, 1000-word continuous corpus, AAM ahead; the target's ref. [21]. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
10. <a id="ref-10"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (JSALT 2000 summer workshop final report).” *IDIAP Research Report RR-00-35*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Prior; AAM against DCT on IBM ViaVoice lattice rescoring, DCT ahead. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
11. <a id="ref-11"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Fourth International Conference on Spoken Language Processing (ICSLP 96)*, 1996, 58-61. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; intensity against shape parameters on Tulips1. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)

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
- [`components/M06/aam-shape-versus-appearance-features.csv`](../../components/M06/aam-shape-versus-appearance-features.csv): M06 topic "aam-shape-versus-appearance-features", every candidate paper with its decision (7345 slot-filled, 193 pattern match, usual design in 2, 5 read in full)


## More reviews in Lip & face video

- [Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading](../automatic-viseme-vocabulary-construction-to-enhance-continuous-lip-reading/) (2017). No shared benchmark: 23% word recognition on its own Spanish split. Its automatic viseme vocabulary repeats a 2015 confusion-merging method, and the word scores have no stated lexicon.
- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM, which became the field default, and per-step training are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units and DNN-HMM are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [End-To-End Visual Speech Recognition With LSTMs](../end-to-end-visual-speech-recognition-with-lstms/) (2017). Top result on the standard CUAVE speaker split (78.6% vs 68.7%) and first on the OuluVS2 12-speaker split; the large gain from its difference-image stream rests on one run per setting.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
