# Improving Visual Features for Lip-reading

Yuxuan Lan, Barry-John Theobald, Richard Harvey, Eng-Jon Ong, Richard Bowden. AVSP 2010, Hakone, 2010. [ISCA Archive](https://www.isca-archive.org/avsp_2010/lan10_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read Resource Management sentences, 12 speakers | Read speech |  | ● Standard (Ordinary voiced reading, one sitting per speaker.) |
| M02 Teacher signal | Viseme labels from audio forced alignment | Audio-aligned labels |  | ● Standard (Audio alignment supplies the LDA class labels (Sec. 4.2).) |
| M03 Train / calibrate | Per-speaker z-scores; AAM rebuilt per fold | Pooled training, no adaptation |  | ● Standard (Assumes the test speaker is known (Sec. 4.1); statistics source not stated.) |
| M04 Use-time act | Offline continuous sentences | Offline recognition |  | ● Standard (No online use.) |
| M05 Sensing | Frontal HD video, mouth region | Mouth RoI video |  | ● Standard (Tri-chip HD camera, constant illumination (Sec. 2).) |
| M06 Decoding | AAM or DCT, per-speaker z-score, stacked-frame LDA, HMMs | DCT features, of 83 | 39 of 83 | ● Standard (Stacked-frame LDA with mean normalisation existed in speaker-independent IBM work; no earlier test settles AAM against DCT.) |
| M07 Runtime aids | Bigram word LM, penalty and scale grid | Word LM in HMM decoding |  | ● Standard (Settings picked as best over a grid (Fig. 11).) |
| M08 Output | 14 viseme classes via a fixed map | Viseme or word units |  | ● Standard (Authors question the phoneme-to-viseme map (Sec. 5.1).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Forced-aligned audio transcriptions | Prompt or aligned transcripts |  | ● Standard (Fig. 14 rests on subjective event marking.) |
| M12 Evaluation | 12-fold held-out speaker; 5-fold multi-speaker; viseme accuracy | Held-out-speaker folds |  | ● Standard (Best of 48 settings per feature on test folds; fold counts differ between protocols.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No latency or compute figures.) |

</details>

## Verdict

The headline result, 0.44 speaker-independent viseme accuracy for Hi-LDA AAM features against 0.78 for MFCCs on the authors' 12-speaker Resource Management corpus [[1]](#ref-1), had no earlier result on that corpus and metric to beat. Today it is superseded only in another unit: on the same corpus and 12 held-out-speaker folds, a 2016 system with phoneme units and adaptation to the test speaker reaches about 53% word accuracy [[2]](#ref-2), [[3]](#ref-3). The one changed component, the visual front end, is standard, and the authors credit both steps to earlier work (Secs. 4.1 and 4.2): LDA over stacked frames, with mean normalisation before it, was already IBM's speaker-independent front end, tested on 26 unseen subjects [[4]](#ref-4). The ranking of AAM above DCT repeats the group's GRID result, where DCT came from static boxes supplied with GRID [[5]](#ref-5); the only earlier speaker-independent AAM-against-DCT test with stacked-frame LDA tells us nothing, because its AAM scored worse than random features [[6]](#ref-6). The strongest confound is that the AAM shape comes from a tracker trained for each individual speaker (Sec. 3.1); in addition, as the authors note, the normalisation assumes the test speaker is known (Sec. 4.1). What lasts is the diagnosis: visual deletions of 31.78% against 10.33% for audio (Figs. 12 and 13) back the authors' call for a better visual back end.

## Against the field, component by component

### M06 Processing: speaker normalisation and stacked-frame LDA of hand-crafted lip features

**Usual approach:** Of 83 earlier lip-reading decoders (Appendix), 39 mention DCT features, 10 AAMs, 31 LDA, 9 LDA over stacked frames, 12 speaker or feature-mean normalisation and 37 a speaker-independent test (upper bounds). The paper departs only by applying per-speaker z-scores before stacked-frame LDA on AAM features.

**State of the art:** Before the paper, the closest speaker-independent design was IBM's (2001): DCT with feature mean normalisation, then LDA and MLLT over consecutive frames, 239 training and 26 test subjects [[4]](#ref-4); another corpus and metric. Today (2016), on the same corpus and 12 held-out-speaker folds, about 53% word accuracy with phoneme units, speaker-adaptive training and fMLLR on the test speaker [[2]](#ref-2), [[3]](#ref-3). It also quotes 46% viseme accuracy for an earlier system on these data, test condition unstated [[2]](#ref-2); no matched gap can be stated.

The authors take Hi-LDA from Potamianos et al. and per-speaker z-scores from Newman and Cox (Secs. 4.1 and 4.2). The target applies the LDA step on stacked frames without the MLLT rotation that IBM added [[4]](#ref-4); IBM had applied that projection to DCT and AAM on a speaker-independent test subset in 2000 [[6]](#ref-6). The authors state that the normalisation needs enough data per speaker and a known test speaker (Sec. 4.1); the paper does not say which utterances give the held-out speaker's statistics.

The feature ranking is not established by earlier work. The group's GRID study put AAM ahead of DCT with 15 held-out speakers, but its DCT came from static boxes [[5]](#ref-5). The JSALT test is uninformative: its AAM gave 64.00% WER against 61.37% for random noise features and 58.14% for DCT, and its authors say rescoring results are not visual-only recognition [[6]](#ref-6). Verdict: standard; the design existed in IBM's speaker-independent work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read Resource Management sentences, 12 speakers | Read speech | – | standard |
| M02 Training-only supervision | Viseme labels from audio forced alignment | Audio-aligned labels | – | standard |
| M03 Training and adaptation | Per-speaker z-scores; AAM rebuilt per fold | Pooled training, no adaptation | – | standard |
| M04 Use-time action | Offline continuous sentences | Offline recognition | – | standard |
| M05 Sensors | Frontal HD video, mouth region | Mouth RoI video | – | standard |
| M06 Processing and decoding | AAM or DCT, per-speaker z-score, stacked-frame LDA, HMMs | DCT features, of 83 (39) | – | standard |
| M07 Lexicon and LM | Bigram word LM, penalty and scale grid | Word LM in HMM decoding | – | standard |
| M08 Output | 14 viseme classes via a fixed map | Viseme or word units | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Forced-aligned audio transcriptions | Prompt or aligned transcripts | – | standard |
| M12 Evaluation | 12-fold held-out speaker; 5-fold multi-speaker; viseme accuracy | Held-out-speaker folds | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **"AAM-based features significantly outperform the low-level features" (Sec. 6).** No significance test is reported; Fig. 11 shows only ±1 standard-error bars and no numeric values. The AAM is rebuilt without the test speaker in each fold (Sec. 5), but its shape comes directly from a tracker trained for each individual speaker (Sec. 3.1), while the DCT features at most use a tracker to place the region (the paper does not say).
- **Selection on the test folds.** Each feature is reported at its highest accuracy (Fig. 11) over four mixture counts, three insertion penalties and four grammar scale factors (Sec. 5), 48 settings per feature<!--calc-->, with no validation set named. The ranking of feature types, the paper's main conclusion, is drawn from these maxima.
- **Separation is not recognition.** The claim that Hi-LDA AAM separation is almost as good as for MFCCs (Sec. 6) rests on Sammon projections of two viseme classes (Figs. 8 and 10); recognition gives 0.44 against 0.78 (Sec. 5.1), as the authors concede.
- **Internal inconsistency.** The conclusion says approximately half of the visemes are deleted (Sec. 6); the Fig. 12 total row gives 31.78%, and Sec. 5.1 says 32%.
- **Deletions blamed on units.** The claim that lip events span several phonemes rests on a preliminary subjective marking study with no count of viewers or videos (Fig. 14).

## What the field needs next

- M06: a held-out-speaker test in which tracker, AAM and normalisation statistics are all built without the test speaker's data, against DCT with the same projection.
- M12: nested selection of mixture count and language-model weights on training speakers.
- M08: units derived from visual events rather than a fixed phoneme-to-viseme map, tested on the deletion rate this paper isolates.

## Questions for the authors

- Was the tracker for each held-out speaker trained on that speaker's hand-labelled frames?
- Which utterances supply the test speaker's z-score statistics?
- What context radius j and output dimension did the Hi-LDA projection use?
- What are the numeric values behind Fig. 11, and which settings won?
- Does Fig. 12 pool all 12 folds, and how does "approximately half" deleted relate to its 31.78%?

## Appendix: literature search

**M06, speaker variability in hand-crafted lip features.** Inclusion rule: lip-reading, VSR or AVSR decoders of one filtered population (optical-camera input and a lip-reading, VSR or AVSR term in the study record, or a lip-reading term in the title; the group's 2009 GRID feature study added by name), classified by the visual front end and speaker handling their main text names: AAM, DCT, LDA, LDA over stacked consecutive frames, per-speaker or feature-mean normalisation, and a held-out-speaker test. A study counts under every design its main text names, related-work mentions included (upper bound); perception, synthesis, neuroimaging and survey items are excluded; versions count once.

- Counts: 7,345 unique studies with this component filled; 975 unique studies matching the lip-reading population pattern; after merging versions and removing non-decoders, 83 prior, 9 [concurrent], 773 [later] and 5 date-unresolved decoders, dated against 2010-09 (prior before 2010-03, [concurrent] 2010-03 to 2011-03).
- Prior designs, keyword matches in the main text (mention counts, upper bounds) of 83: DCT 39; speaker-independent test 37; LDA 31; speaker or feature-mean normalisation 12; AAM 10; LDA over stacked frames 9; AAM and DCT both 7; stacked-frame LDA with a speaker-independent test 2; stacked-frame LDA with normalisation 2.
- [Concurrent] 9: AAM 2, normalisation 2, stacked-frame LDA 0. [Later] 773: AAM 115, DCT 133, stacked-frame LDA 16.
- The JSALT 2000 report also lists 30-dimensional random noise features at 61.37% WER on the same subset.
- The highest earlier viseme accuracy among the candidates, 91.6%, is one speaker on isolated words and is not a matched condition.
- Works the target cites that are not in the collection (Matthews et al. 2002; Luettin and Thacker 1997; Potamianos et al. 2004; Newman and Cox 2009; Ong et al. 2009; Eveno et al. 2004) are excluded from the count.
- Read in full at the deciding passages: [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4) (prior); [[2]](#ref-2) and the listing [[3]](#ref-3) ([later], state of the art).
- Usual design for the table: DCT features, 39 of 83, pattern match (unique studies), an upper bound.
- Known-item recall of the topic pattern: 0.67 (2 of 3 seeds); the missed seed [[5]](#ref-5) was added by name.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
2. <a id="ref-2"></a>Almajai, I., Cox, S., Harvey, R., Lan, Y. “Improved speaker independent lip reading using speaker adaptive training and deep neural networks.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2016)*, 2016, 2722-2726. doi:[10.1109/ICASSP.2016.7472172](https://doi.org/10.1109/ICASSP.2016.7472172). Same 12-speaker corpus, 12 held-out-speaker folds; Kaldi with LDA, MLLT, SAT and fMLLR on the test speaker; word accuracy reported in Fig. 4. [later]
3. <a id="ref-3"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Table 1 lists best word accuracies per lip-reading corpus, including the 12-speaker LiLiR corpus. [later] [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Proc. Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). DCT features with feature mean normalisation and LDA plus MLLT over consecutive frames; 239 training and 26 unseen test subjects. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
5. <a id="ref-5"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Same group; AAM, sieve, eigenlip and DCT features on 15 GRID speakers, one speaker held out per fold. [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
6. <a id="ref-6"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Workshop 2000 Final Report).” *Center for Language and Speech Processing, Johns Hopkins University; IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> AAM and DCT visual front ends, each with LDA over 15 frames plus MLLT, compared on a speaker-independent test subset by lattice rescoring. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/speaker-variability-in-hand-crafted-lip-features.csv`](../../components/M06/speaker-variability-in-hand-crafted-lip-features.csv): M06 topic "speaker-variability-in-hand-crafted-lip-features", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 39, 4 read in full)


## More reviews in Lip & face video

- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.
- [An Investigation Into Features For Multi-View Lipreading](../an-investigation-into-features-for-multi-view-lipreading/) (2010). No shared measure: on two speakers a new DCT mask cut frontal-trained profile WER from 45.56% to 22.78%; first error curve over ten head angles. The mask was chosen using the profile test data.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.
- [Real-time audio-visual voice activity detection for speech recognition in noisy environments](../real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments/) (2010). No shared measure: a live lip-motion gate for speech recognition that matched its audio-only detector in mall noise and lost 8 points in office noise; the detector itself is never scored.
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
