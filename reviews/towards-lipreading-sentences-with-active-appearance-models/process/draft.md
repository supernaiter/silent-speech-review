# Towards Lipreading Sentences with Active Appearance Models

George Sterpu, Naomi Harte. Proc. AVSP 2017 (Stockholm), 2017. [doi:10.21437/AVSP.2017-14](https://doi.org/10.21437/AVSP.2017-14); [arXiv:1805.11688](https://arxiv.org/abs/1805.11688)

## Verdict

At publication the paper's best system, DCT features in a monoviseme HMM, reached 31.59% 12-viseme accuracy on the 56-speaker speaker-dependent TCD-TIMIT protocol with no language model, 3 points below the 34.54% the corpus release reported for the same protocol [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3), and its AAM features scored 25.28% [[4]](#ref-4); today the same group's attention sequence-to-sequence model reaches 66.27% on that split with the shared SA sentences removed [[4]](#ref-4). The one changed component is the AAM front end: patch-based and SIFT-based AAMs trained from automatic landmarks, a design none of the 20 earlier AAM lip readers used (Appendix), and it is ahead by design because it repairs fitting, with both patch models converging on more than 95% of frames where the holistic pixel AAM converged on less than 60% (Sec. 4.1; Sec. 4.2). It is not a recognition gain: holistic SIFT matches the patch models at about 25%, and all four AAMs trail DCT by more than 6 points in the authors' own matched comparison (Abstract; Fig. 8). The abstract's conclusion that visual feature modelling needs a fundamental rethink does not follow: the authors' own bigram remark shrinks the gap to under 1 point (Sec. 5), and the same DCT features later reach 61.52% once the HMM is replaced [[4]](#ref-4). The finding that person-specific AAMs add nothing rests on two speakers with opposite outcomes (Table 2).

## Against the field, component by component

### M06 Processing: AAM formulation and training against DCT

**Usual approach:** All 20 earlier lip readers that build AAM features model the whole texture inside the landmark mesh (holistic appearance), fitted from hand-labelled frames or a dedicated tracker (Appendix) [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Four of them ran a matched AAM-against-DCT comparison: AAM won on GRID [[8]](#ref-8) and on a 12-speaker continuous corpus of about 1000 words [[9]](#ref-9), DCT won on IBM ViaVoice lattice rescoring, 58.14% against 64.00% WER [[10]](#ref-10). The paper instead fits patch-based and SIFT-based AAMs, trained from OpenFace landmarks on about 1100 frames, and compares them with DCT under identical monoviseme HMMs (Sec. 3.2; Sec. 3.4).

**State of the art:** On the same speaker-dependent 12-viseme protocol, 66.27% viseme accuracy with a 2D CNN and BiLSTM attention model, SA sentences removed (2018) [[4]](#ref-4) [later]; within the paper's window, 46.61% with context-dependent DNN-HMMs on Eigenlips [[3]](#ref-3) [concurrent]. The paper's AAM front end, at 25.28%, sits 9.26 points below the earlier DCT baseline of 34.54%<!--calc-->.

The authors' claim that every earlier AAM lip reader modelled the entire appearance (Sec. 3.2) holds: none of the 40 earlier decoders that name an AAM uses a patch-based or feature-based variant (Appendix). The part models are not new, and the authors credit the earlier mouth-specific fitting work for them (Sec. 3.2). Global AAMs trained from automatic landmarks remove the manual labelling that earlier AAM lip readers needed [[7]](#ref-7), which matters for any corpus of this size. Their result is matched in data, labels and recognizer, so the 6-point gap is a fair test of global, automatically trained AAMs; it is not a test of the per-speaker trackers behind the earlier AAM wins, a difference the authors point out themselves (Sec. 5) [[9]](#ref-9). Verdict: ahead, by design; repetition is 56 speakers on one fixed split.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read TIMIT sentences, voiced, 56 volunteers | Read speech | – | standard |
| M02 Training-only supervision | 12-viseme transcriptions supplied with the corpus | Class labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMMs, 67 sentences per speaker | Training on the test speakers | – | standard |
| M04 Use-time action | Offline sentence recognition | Offline recognition | – | standard |
| M05 Sensors | Frontal camera video | Frontal camera | – | standard |
| M06 Processing and decoding | Patch and SIFT AAMs from automatic landmarks against 44-coefficient DCT; monoviseme HMMs | Holistic appearance AAM, of 20 (20) | 66.27% viseme accuracy, same split, SA sentences removed, 2D CNN + BiLSTM [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | No language model; bigram mentioned in discussion | Language model in decoding | – | standard |
| M08 Output | 12 viseme classes | Viseme or phoneme units | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted transcripts | Prompted transcripts | – | standard |
| M12 Evaluation | Release speaker-dependent split, one run, accuracy and correctness | Fixed partition, one figure per system | – | standard |
| M13 Device and cost | AAM fitting about one day per speaker on a cluster | Cost rarely reported | – | standard |

## Where the claims outrun the evidence

- **The back end, not the feature, is the measured bottleneck.** With no language model, a bigram lifts AAM by up to 10 points and DCT by 3, leaving a gap under 1 point (Sec. 5); no table gives these numbers. The same DCT features reach 61.52% with an attention LSTM [[4]](#ref-4) [later]. The authors themselves question the HMM and propose exactly this test (Sec. 5), but the abstract states the opposite conclusion.
- **Person-specific models on two speakers.** For speaker 34M the person-specific face AAM beats DCT, 43.24% against 39.68%; for 03F it loses, 42.62% against 46.80% (Table 2). No significance test is reported, so the statement that no advantage was found is untested.
- **The DCT baseline is not the strongest on this protocol.** The release baseline used 4-state HMMs [[3]](#ref-3); the authors report 1-2 points more with 4-state HMMs and a doubled frame rate, and revert for a fair AAM comparison (Sec. 4.2). The comparison is matched; the standing is not.

## What the field needs next

- M06: the patch and SIFT AAM features under the sequence model of [[4]](#ref-4), with DCT on the same split, to separate feature quality from the HMM.
- M06: global against person-specific AAMs on all 56 speakers, with per-speaker accuracies and a paired test.
- M07: the bigram results in a table, with the text the language model was trained on.

## Questions for the authors

- On which data was the ROI size chosen from the five values tried (Sec. 2.1)?
- Are the two SA sentences shared by all speakers in the training and test sets?
- What were the per-feature accuracies with the bigram, and on which text was it trained?
- What is the per-speaker spread behind the 6-point DCT advantage?

## Appendix: literature search

**M06, aam-shape-versus-appearance-features.** Inclusion rule for this review: lip-reading decoders of one filtered population (record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; versions merged by record key and real title; non-decoders removed by a checked list and a recognizer-term filter; target excluded), first public before 2017-02, whose main text names an active appearance model, each read at the matching passages and labelled by use, AAM formulation (holistic, patch-based, feature-based) and matched AAM-against-DCT comparison; decoders the target cites with no source text are labelled from the target's description.

- Counts: 7,345 unique studies slot-filled for this component; 193 studies of the topic table's 866-study population name an AAM, ASM, lip-contour or shape-only term (keyword matches, unique studies, all years). This review's population, dated against 2017-08: 152 prior, 37 [concurrent], 661 [later], 20 date unresolved.
- Design labels (confirmed, unique studies): 40 prior decoders name an AAM; 18 use AAM features in their own recognizer and 22 only mention AAMs; with 2 cited decoders with no source text (Paleček and Chaloupka 2013; Berry, Kokaram and Harte 2011), 20 earlier AAM lip readers. Holistic appearance 20 of 20; patch-based or feature-based 0 of 20. Matched AAM against DCT 4 of 20: AAM ahead 2, DCT ahead 1, direction not given 1; large-vocabulary continuous 2. Keyword check for patch, part-based, SIFT or HOG AAM wording: 0 of 40 prior and 0 of 20 [concurrent] AAM-naming decoders.
- Known-item recall 1.0 (5 of 5 cited decoders present in the collection; 3 cited decoders have no source text).
- Read at the deciding passages: [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10) (prior); [[3]](#ref-3) ([concurrent]); [[4]](#ref-4) ([later]). Earlier entries of the topic table: [[5]](#ref-5), [[11]](#ref-11), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-lipreading-sentences-with-active-appearance-models.bib](towards-lipreading-sentences-with-active-appearance-models.bib).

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
