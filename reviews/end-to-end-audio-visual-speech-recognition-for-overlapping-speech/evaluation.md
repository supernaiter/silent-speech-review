Evaluator: a language model separate from the writer

# Evaluation: End-to-end audio-visual speech recognition for overlapping speech (isca-rose21-overlapav / isca-rose21_interspeech)

Version: the source text in both wiki folders is the Interspeech 2021 article itself (pp. 3016-3020, DOI 10.21437/Interspeech.2021-1621). No earlier preprint found; first public 2021-08 is right.

Checked and correct: every number in the body against the article (20.7, 21.6, 44.8, 14.8, 13.8, 16.4, 17.8, 16.2, 17.2, 17%, 6.7%, 18k h, 31k h, 3135, 3.2-13.6 s, 1-5 s overlap, 128x128, prWER within 1% of cpWER); the follow-up numbers against Rose & Siohan 2022 (Table 1: 14.1 VCAM, 14.5 A/V T-T, 17.8 audio T-T; Table 2: LSTM 21.4 audio, 17.4 A/V; Table 3: 12.2 / 13.0 / 13.4, 6.1% and 9.8%; 3601 test utterances; "not aware of any publicly available audio-visual overlapping speech corpora"); the calc-marked arithmetic (3.5/20.7 = 16.9%; 1.0/14.8 = 6.8%; 4.0/21.4 = 18.7%; 1.0/17.2 = 5.8%); quotes "ﬁlled with forward-backward repetitions" (Sec. 3.1) and "with the CTC loss function" (Sec. 2.1); Wu et al. 2021 "almost ∼50.0% word error rate (WER) reduction" (abstract, Table 1). All seven DOIs and three arXiv ids resolve to the stated titles, venues, years and pages. Concurrent window (2021-02 to 2022-02) and labels [concurrent] for Wu 2021 and [later] for Rose 2022 are right. No banned or process wording in the body or JSON; `short` has no slot codes.

## Findings

1. **Major. Prior population is incomplete; the "all 3 earlier" count is wrong.**
   Text at fault: "all 3 earlier audio-visual recognizers of overlapped speech condition one recognizer on one target face" (Verdict, M06), "3 of 3 (pattern match, all matches classified)" (Appendix), slots M06 `n: 3, matched: 3`.
   Evidence: the collection holds at least three earlier audio-visual recognizers evaluated on overlapped two-talker speech that never entered the 118 candidates: Shao & Barker 2006, "Audio-Visual Speech Recognition in the Presence of a Competing Speaker" (isca-shao06_interspeech; multistream AV recognizer on the simultaneous-speaker GRID task); Barker & Shao 2007, "Audio-Visual Speech Fragment Decoding" (isca-barker07_avsp / isca-barker07-avsfd; evaluated on "an audio-visual version of Pascal Speech Separation Challenge"); Afouras, Chung & Zisserman 2018, "The Conversation" (isca-afouras18-conversation; lip-conditioned enhancement scored by recognizer WER on 2-5 talker mixtures, e.g. 93.1% mixed to 9.4% for two talkers). Chao 2016, which is included, has the same design as Shao 2006 (target talker's lips, competing talker as interference), so the boundary "single-talker recognition with background speech" cannot exclude these without excluding Chao too; Afouras 2018 is a lip-conditioned extraction front end plus recognizer, the same structure as the included Yu 2020 (LRS2). The search pattern has no "competing speaker", "simultaneous speaker/speech", "speech separation challenge" or "enhancement" title terms, and the known-item seeds were only the target's two citations, so recall 1.0 does not test synonyms. Outside the collection, Yu et al., "Audio-visual multi-channel integration and recognition of overlapped speech" (arXiv 2011.07755, Nov 2020; IEEE/ACM TASLP 2021) is a further earlier target-speaker system. Wu 2019 "Time domain audio visual speech separation" and Ephrat 2018 are separation work and stay excluded. None of these trains one model with a transcript per talker, so "first of its kind" and "ahead by design" survive; the denominator does not.
   Fix: add the three in-collection studies (and name Yu et al. 2020/2021 TASLP from its arXiv record, labelled, or justify excluding it), re-count as target-speaker k of k (6 of 6 with the three added), widen the title terms with "competing speaker", "simultaneous", "speech separation challenge", "enhancement", add a recall sample beyond the target's citations, and update Verdict, M06, Appendix and slots `n`/`matched`.

2. **Minor. The authors' own priority claim is not credited, and its broader Sec. 1 form is not checked.**
   Text at fault: "At publication this was the first audio-visual system to transcribe both talkers of an overlapped mixture with one jointly trained model (Appendix)".
   Evidence: Sec. 5: "The work in this paper represents the ﬁrst attempt at integrating the visual modality in end-to-end multi-talker ASR on overlapping speech utterances." Sec. 1 claims more: "the paper is the ﬁrst to present techniques for exploiting both audio and visual features for decoding overlapping utterances from multiple speakers", which the authors' own citations [14] and [15] (target-speaker AV recognition of overlapped speech) and finding 1's priors contradict.
   Fix: "the authors call it the first end-to-end multi-talker audio-visual recognizer (Sec. 5), which holds (Appendix); their wider Sec. 1 claim does not, since earlier target-speaker systems already decoded overlapped speech with lips".

3. **Minor. The repeated-frame cue is stated as fact rather than inference, and overstated.**
   Text at fault: "so asynchrony alone tells each channel when its talker is active" (claims section) and "so the face stream also signals who is talking when" (Verdict, `standing`/position).
   Evidence: the filler frames are forward-backward repetitions of the same talker's speaking frames (Sec. 3.1: "provides video features from the same speaker, but that are not synchronized with the audio"), so a moving mouth is present throughout; the cue exists only for a model that detects audio-video asynchrony or repetition. That is plausible (the attention weight is an audio-video inner product, Sec. 2.2), but untested. That the test mixtures carry the same filler is inferred from Sec. 4 ("the process of forming overlapped utterances ... is the same as described above"), not stated.
   Fix: "the filler frames may let the model locate each talker's speech through asynchrony (an inference; Sec. 3.1, and Sec. 4 says test mixtures are formed the same way)".

4. **Minor. The follow-up repetition is described as a new test set only and is used as independent support.**
   Text at fault: "The video gain was repeated by the group on a new test set (21.4% to 17.4%)" and "The gain holds outside this paper".
   Evidence: Rose & Siohan 2022 also changed the training set (20k h, half overlapped and half "TwoFace" single-talker utterances, Sec. 3.1) and kept the same forward-backward filler frames, so the repetition carries the cue of finding 3 unchanged.
   Fix: "repeated by the group with a new training and test set built the same way, filler frames included (21.4% to 17.4%)"; keep the M06 state-of-the-art cell but add "different training set".

5. **Minor. Authors' own caveats in the follow-up are presented as the review's findings.**
   Text at fault: "a case absent from its training" (OneFace) and "Attribution is not scored ... the attention variant decodes by channel index without naming the face".
   Evidence: Rose & Siohan 2022 Sec. 4 states the OneFace increase is "at least partly due to the fact that there were no OneFace single speaker utterances in the training set"; its abstract states that most multi-talker models "can decode multiple label strings but cannot assign the label strings to the correct speakers", which is the attribution gap in this paper.
   Fix: credit both to [2] with locations ("as the group notes a year later [2], Abstract; Sec. 4").

6. **Minor. Body length at the limit.**
   Text at fault: the body from "## Verdict" to the Appendix is 6,912 characters; with the title and author block it is 7,174.
   Evidence: limit 7,000. Adding finding 1's changes will push it over.
   Fix: trim, e.g. drop the single-talker 6.1%/9.8% sentence from the cue bullet (it bears on single-talker robustness, not on the cue) or shorten the M06 "Usual approach" paragraph.

Count: 6 findings (1 major, 5 minor).
