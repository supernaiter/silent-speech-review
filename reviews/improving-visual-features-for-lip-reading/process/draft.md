# Improving Visual Features for Lip-reading

Yuxuan Lan, Barry-John Theobald, Richard Harvey, Eng-Jon Ong, Richard Bowden. AVSP 2010, Hakone, 2010. [ISCA Archive](https://www.isca-archive.org/avsp_2010/lan10_avsp.html)

## Verdict

The headline result, 0.44 speaker-independent viseme accuracy for Hi-LDA AAM features against 0.78 for MFCCs on the authors' 12-speaker Resource Management corpus [[1]](#ref-1), had no earlier result on that corpus and metric to beat, and it has no matched successor: later work on the same corpus reports word accuracy instead, about 53% for a speaker-independent DNN system [[2]](#ref-2). The one changed component, the visual front end, is standard: mean normalisation followed by LDA and MLLT over stacked frames was IBM's speaker-independent front end, tested on 26 unseen subjects [[3]](#ref-3). The ranking of AAM above DCT repeats the group's GRID result [[4]](#ref-4) and ignores the earlier speaker-independent comparison in which DCT with the same stacked-frame LDA beat AAM, 58.14% against 64.00% WER [[5]](#ref-5). The strongest confound is that the AAM shape comes from a tracker trained for each individual speaker (Sec. 3.1) and the normalisation assumes the test speaker is known (Sec. 4.1). What lasts is the diagnosis: visual-only deletions of 31.78% against 10.33% for audio (Figs. 12 and 13) support the authors' call for a better visual back end more than any front-end ranking does.

## Against the field, component by component

### M06 Processing: speaker normalisation and stacked-frame LDA of hand-crafted lip features

**Usual approach:** Of 83 earlier lip-reading decoders (Appendix), 39 name DCT features, 10 AAMs, 31 LDA, 9 LDA over stacked frames, 12 speaker or feature-mean normalisation and 37 a speaker-independent test. The paper keeps hand-crafted features and HMMs and departs only by applying per-speaker z-scores before the stacked-frame projection on AAM features.

**State of the art:** At the time (2001), the IBM front end: DCT with feature mean normalisation, then LDA and MLLT over consecutive frames, trained on 239 subjects and tested on 26 others [[3]](#ref-3). Today (2017 listing), about 53% word accuracy on the same corpus from a speaker-independent DNN system [[2]](#ref-2); no later work reports viseme accuracy there, so the gap has no common unit.

What the paper calls Hi-LDA is the visual half of the IBM pipeline, LDA and MLLT on concatenated consecutive features [[3]](#ref-3), applied in 2000 to both AAM and DCT on a speaker-independent test subset [[5]](#ref-5). The paper's own step is the normalisation scope, z-scores per speaker instead of IBM's mean normalisation for lighting. The authors state that it needs enough data per speaker and a known test speaker (Sec. 4.1), and the paper does not say which utterances give the held-out speaker's statistics.

On the feature ranking the field is split. The group's GRID study put AAM appearance features ahead of DCT with 15 speakers held out in turn [[4]](#ref-4); the JSALT comparison found the reverse, DCT 58.14% WER against AAM 64.00% [[5]](#ref-5), with its authors' caveat that lattice rescoring is not visual-only recognition. Verdict: standard. The design existed in the earlier speaker-independent IBM work, and no matched earlier value is exceeded.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read Resource Management sentences, 12 speakers | Read speech | – | standard |
| M02 Training-only supervision | Viseme labels from audio forced alignment | Audio-aligned labels | – | standard |
| M03 Training and adaptation | Per-speaker z-scores; AAM rebuilt per fold | Pooled training, no adaptation | – | standard |
| M04 Use-time action | Offline continuous sentences | Offline recognition | – | standard |
| M05 Sensors | Frontal HD video, mouth region | Mouth RoI video | – | standard |
| M06 Processing and decoding | AAM or DCT, per-speaker z-score, stacked-frame LDA, HMMs | LDA over stacked frames, of 83 (9) | [[2]](#ref-2) (2017): same corpus, about 53% word accuracy, speaker-independent DNN | standard |
| M07 Lexicon and LM | Bigram word LM, penalty and scale grid | Word LM in HMM decoding | – | standard |
| M08 Output | 14 viseme classes via a fixed map | Viseme or word units | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Forced-aligned audio transcriptions | Prompt or aligned transcripts | – | standard |
| M12 Evaluation | 12-fold held-out speaker; 5-fold multi-speaker; viseme accuracy | Held-out-speaker folds | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **"AAM-based features significantly outperform the low-level features" (Sec. 6).** No significance test is reported and Fig. 11 gives no numeric values. The AAM is rebuilt without the test speaker in each fold (Sec. 5), but its shape vertices come from a tracker trained for each individual speaker (Sec. 3.1), an input the DCT features lack; the earlier speaker-independent comparison went the other way [[5]](#ref-5).
- **Selection on the test folds.** Each feature is reported at its highest accuracy (Fig. 11) over four mixture counts, three insertion penalties and four grammar scale factors (Sec. 5), 48 settings per feature<!--calc-->, with no validation set named. The ranking of feature types, the paper's main conclusion, is drawn from these maxima.
- **Separation is not recognition.** Hi-LDA AAM separation "almost as good as" MFCCs (Sec. 6) rests on Sammon projections of two viseme classes (Figs. 8 and 10); recognition gives 0.44 against 0.78 (Sec. 5.1), as the authors concede.
- **Multi-speaker against speaker-independent.** Multi-speaker runs use 5 folds and speaker-independent runs 12, so training sets differ in size; the authors name this as a possible cause (Sec. 5).
- **Internal inconsistency.** The conclusion says approximately half of the visemes are deleted (Sec. 6); the Fig. 12 total row gives 31.78%, and Sec. 5.1 says 32%.
- **Deletions blamed on units.** The claim that lip events span several phonemes rests on a preliminary subjective marking study with no segment count (Fig. 14).

## What the field needs next

- M06: a held-out-speaker test in which tracker, AAM and normalisation statistics are all built without the test speaker's data, against DCT with the same projection.
- M12: nested selection of mixture count and language-model weights on training speakers, with per-fold accuracies.
- M08: units derived from visual events rather than a fixed phoneme-to-viseme map, tested on the deletion rate this paper isolates.

## Questions for the authors

- Was the tracker for each held-out speaker trained on that speaker's hand-labelled frames?
- Which utterances supply the test speaker's z-score statistics?
- What context radius j and output dimension did the Hi-LDA projection use?
- What are the numeric means and standard errors behind Fig. 11, and which settings won?
- Does Fig. 12 pool all 12 folds, and how does "approximately half" deleted relate to its 31.78%?

## Appendix: literature search

**M06, speaker variability in hand-crafted lip features.** Inclusion rule: lip-reading, VSR or AVSR decoders of one filtered population (optical-camera input and a lip-reading, VSR or AVSR term in the study record, or a lip-reading term in the title; the group's 2009 GRID feature study added by name), classified by the visual front end and speaker handling their main text names: AAM, DCT, LDA, LDA over stacked consecutive frames, per-speaker or feature-mean normalisation, and a held-out-speaker test. A study counts under every design its main text names, related-work mentions included (upper bound); perception, synthesis, neuroimaging and survey items are excluded; versions count once.

- Counts: 7,345 unique studies with this component filled; 975 unique studies matching the lip-reading population pattern; after merging versions and removing non-decoders, 83 prior, 9 [concurrent], 773 [later] and 5 date-unresolved decoders, dated against 2010-09 (prior before 2010-03, [concurrent] 2010-03 to 2011-03).
- Prior designs, keyword matches in the main text (mention counts, upper bounds) of 83: DCT 39; speaker-independent test 37; LDA 31; speaker or feature-mean normalisation 12; AAM 10; LDA over stacked frames 9; AAM and DCT both 7; stacked-frame LDA with a speaker-independent test 2; stacked-frame LDA with normalisation 2. Usual design for the table: LDA over stacked frames, 9 of 83, pattern match (unique studies).
- [Concurrent] 9: AAM 2, normalisation 2, stacked-frame LDA 0. [Later] 773: AAM 115, DCT 133, stacked-frame LDA 16.
- The highest earlier viseme accuracy among the candidates, 91.6%, is one speaker on isolated words and is not a matched condition.
- Works the target cites that are not in the collection (Matthews et al. 2002; Luettin and Thacker 1997; Potamianos et al. 2004; Newman and Cox 2009; Ong et al. 2009; Eveno et al. 2004) are excluded from the count.
- Read in full at the deciding passages: [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3) (prior); [[2]](#ref-2) ([later], state of the art).
- Known-item recall of the topic pattern: 0.67 (2 of 3 seeds); the missed seed [[4]](#ref-4) was added by name.

## References

Numbered by first citation. BibTeX in the same order and keys: [improving-visual-features-for-lip-reading.bib](improving-visual-features-for-lip-reading.bib).

1. <a id="ref-1"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
2. <a id="ref-2"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Table 1 lists best word accuracies per lip-reading corpus, including the 12-speaker LiLiR corpus. [later] [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md)
3. <a id="ref-3"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Proc. Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). DCT features with feature mean normalisation and LDA plus MLLT over consecutive frames; 239 training and 26 unseen test subjects. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
4. <a id="ref-4"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Same group; AAM, sieve, eigenlip and DCT features on 15 GRID speakers, one speaker held out per fold. [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
5. <a id="ref-5"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Workshop 2000 Final Report).” *Center for Language and Speech Processing, Johns Hopkins University; IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> AAM and DCT visual front ends, each with LDA over 15 frames plus MLLT, compared on a speaker-independent test subset by lattice rescoring. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
