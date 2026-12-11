# Development of Communication Support System using Lip Reading

Saitoh, T. · AVSP 2011 · 2011 · [ISCA Archive](https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html)

## Verdict

The headline 81.6% of [[1]](#ref-1) (live, speaker-dependent recognition of 50 fixed Japanese phrases by three unimpaired speakers, sitting) has no matched predecessor: it sits below the same group's offline 94.6% on 25 words with ten speakers [[2]](#ref-2), and today the nearest live fixed-phrase system tested with real users returns the right phrase on the first attempt in 43% of 652 uses by 16 laryngectomy patients [[3]](#ref-3). Of the two components the paper changes, the confirmation gate (M09), where the user must hold an open mouth before the phrase is spoken, is ahead: none of the 109 earlier lip-reading decoders available for examination has a user confirmation step (Appendix), and the design reappears a decade later [[4]](#ref-4). The live system itself (M13) is standard: live lip-reading recognizers already existed, including the group's 2009 transducer and [[5]](#ref-5). The claim that the system works "in various situations" outruns the evidence: the supine and handheld results come from the author alone, with templates re-registered for each posture, so no posture change between enrollment and use was tested.

## Against the field, component by component

### M09 Confirmation: user-gated voice output

**Usual approach:** a recognized word was scored or emitted directly; 109 of 109 earlier lip-reading decoders available for examination have no confirmation step, including the live audio-visual systems [[6]](#ref-6) and [[7]](#ref-7) (Appendix). Here the phrase is spoken only if the user holds an open mouth for 0.4 s within 3.0 s (Sec. 3.5, Table 1).

**State of the art:** the closest [later] design (2021), a mobile lip-to-speech app, lets the user pick the sentence from a ranked list before speech output; over 88 Hungarian sentences that list raises accuracy from 53% top-1 to 74% top-5, on one speaker who is the first author [[4]](#ref-4). No study measures the gate itself.

Ahead by design: both live priors output without user approval, and the group's 2010 work is offline [[2]](#ref-2). A check of all 987 papers dated 2011 or earlier across signal types finds no user confirmation of a decoded result (Appendix). What the gate buys is untested: with roughly one sitting result in five wrong <!--calc-->, accept-or-timeout forces a full repeat after each error, where a ranked list recovers part of the gap. The paper reports no rejection count, no misread-gesture count, and does not say whether the 2.15 s output time includes the hold (Sec. 4.2).

### M13 Deployment: live laptop system

**Usual approach:** 94 of 114 earlier studies evaluate on recorded corpora with no live operation; 7 ran a live recognizer, 4 of them visual-only, all four known only through this paper's citations: two mouth-shape text-entry systems, the group's 2009 lip-motion-to-voice transducer and [[5]](#ref-5) (Appendix). The paper runs the whole chain on a laptop at 15.4 fps on 160x120 images (Sec. 3.6).

**State of the art:** a fixed-phrase lip-reading app (2026) used by 16 total-laryngectomy inpatients returned the right phrase on the first attempt in 43% of 652 transactions, 67% in total [[3]](#ref-3). The 2011 paper has no such user measure.

Standard: running live is not new, and the latency report (0.161 s to display, 2.15 s to end of voice output, Table 3) adds detail rather than a capability. The live result also falls short of the group's offline lineage, which kept 90% or more at 15 fps or more [[2]](#ref-2). With no offline run on its own 50-phrase recordings (Sec. 4), the paper leaves the cost of automatic segmentation and tracking confounded with the larger vocabulary, the AAM features and the smaller enrollment.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 fixed Japanese phrases, three unimpaired speakers | Closed-vocabulary, speaker dependent | – | standard |
| M02 Training-only supervision | Phrase label typed at registration | Prompted labels | – | standard |
| M03 Training and adaptation | Ten registered samples per phrase per condition | Per-speaker templates or trained models | – | standard |
| M04 Use-time action | Lip-height utterance detection, 0.4 s pause | Manually segmented words | – | standard |
| M05 Sensors | One USB camera, 160x120, exposure control | Single frontal camera | – | standard |
| M06 Processing and decoding | AAM c-parameters, DP matching | Shape or appearance features, DTW or HMM | – | standard |
| M07 Lexicon and LM | Closed set, no language model | Closed set, no language model | – | standard |
| M08 Output | Display, then text-to-speech | Text or score output | – | standard |
| M09 Confirmation | Open-mouth hold of 0.4 s within 3 s before speech | No user confirmation, of 114 (109) | [[4]](#ref-4) (2021): user picks from top 5, 74% vs 53% top-1, one speaker | ahead |
| M10 Correction | Cleared after 3 s, no correction | No correction | – | standard |
| M11 Reference construction | Recognition rate | Recognition rate | – | not reported |
| M12 Evaluation | Five test utterances per phrase; supine and handheld on the author only | Recorded-corpus test, speakers named | – | not reported |
| M13 Device and cost | Laptop, 15.4 fps, 2.15 s to end of speech | Recorded-corpus evaluation, of 114 (94) | [[3]](#ref-3) (2026): 16 laryngectomy patients, 43% first attempt | standard |

## Where the claims outrun the evidence

- "Our system was able to be used in various situations" (Abstract) rests on 78.7% supine and 71.5% handheld for speaker A only, an author (Sec. 4.1, 4.3, 4.4), each condition re-registered with ten samples per phrase.
- The supine rate is called "almost the same" as sitting (Sec. 4.3) against a three-speaker mean; speaker A's own sitting value is 80.4% (Table 3).
- Fig. 6 sets the hold at more than five frames; Table 1 sets 0.4 s, about six frames at 15.4 fps <!--calc-->.
- The authors state the right caveats themselves: yawning triggers utterance detection (Sec. 3.2), handheld loss comes from AAM failures (Sec. 4.4), and tests with speech-impaired users are future work (Sec. 5).

## What the field needs next

- M12/M13: test intended users, enrolled in one posture and tested in another, and report first-attempt accuracy as [[3]](#ref-3) does.
- M09: measure rejections, false confirmations and time per delivered phrase, against n-best selection as in [[4]](#ref-4).
- M04: count false utterance detections during real conversation.

## Questions for the authors

- Were the five test utterances per phrase separate from the ten registered samples, and recorded in the same session?
- How were face-detection and AAM failures counted in the recognition rate?
- Does the 2.15 s output time include the confirmation hold, and how many results were cleared by the 3.0 s timeout?
- Is the hold five frames (Fig. 6) or 0.4 s (Table 1)?

## Appendix: literature search

Population (one for both topics): lip-reading, VSR or AVSR decoders with camera input whose recorded component text or title names the task, plus decoders found by a check of the papers dated 2009 or earlier; versions merged by ledger key and real title; non-decoders removed by a checked list (perception, neuroimaging, education, speaker identification, synthesis, tracking, voice activity detection, corpora, enhancement, surveys) and by a recognizer-term filter; target excluded. Dated against 2011-09: prior before 2011-03, [concurrent] 2011-03 to 2012-03. Result: 109 prior studies available, 1 [concurrent], 7 date unresolved, 780 [later]. The target's own references add 5 prior works known only from the reference list (refs. 1, 2, 3, 4, 7: [[5]](#ref-5) among them), labelled from the target's citation; ref. 5 is a voice activity detector and is excluded; ref. 6 is [[6]](#ref-6) and ref. 8 is [[2]](#ref-2). Each prior study received a design label per topic; counts below are design counts.

**M13, live-lip-reading-communication-system**. Inclusion rule: the population labelled by operation: live recognition system on camera input; real-time component or decoder speed only, recognition scored on recorded data; recorded-corpus evaluation only. Counts: slot-filled M13 6075 unique studies; pattern match 169 unique studies. Prior (114): live recognition system 7 (available: [[6]](#ref-6), [[7]](#ref-7); cited only: refs. 1, 2, 3, 4, 7), of which visual-only 4; real-time component or speed only 13; recorded-corpus evaluation 94. Usual design: recorded-corpus evaluation, 94 of 114 (confirmed labels). Read: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7); state of the art [[3]](#ref-3).

**M09, user-confirmed-output-gating**. Inclusion rule: the population labelled by whether the recognized result passes through a user confirmation or selection step before output; automatic gates count as no confirmation. Counts: slot-filled M09 82 unique studies; pattern match 8 unique studies. Prior (109 available): no user confirmation step 109; the 5 cited-only works are not labelled. Whole-collection check of 987 papers dated 2011 or earlier for confirmation terms: 21 matches, 0 user confirmations of a decoded result (closest: an automatic lip-image gate on acoustic recognition, isca-lee07b_lipvad). Usual design: no confirmation step, 109 of 109 (confirmed labels). Read: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7); state of the art [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [development-of-communication-support-system-using-lip-reading.bib](development-of-communication-support-system-using-lip-reading.bib).

1. <a id="ref-1"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
2. <a id="ref-2"></a>Saitoh, T., Konishi, R. “A Study of Influence of Word Lip Reading by Change of Frame Rate.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/saitoh10_avsp.html> Same group; the target's ref. 8, source of its extraction and recognition processes. [wiki: isca-saitoh10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh10_avsp/article.md)
3. <a id="ref-3"></a>Fassler, C. A., Krishnapura, S. G., Sharbel, D., Rosenthal, E., Netterville, J., Mannion, K., et al. “Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy.” *Otolaryngology-Head and Neck Surgery*, 2026, 174(2), 582-586. doi:[10.1002/ohn.70098](https://doi.org/10.1002/ohn.70098). Fixed-phrase lip-reading app used by 16 total-laryngectomy inpatients. [later] [wiki: doi-10.1002-ohn.70098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-ohn.70098/article.md)
4. <a id="ref-4"></a>Arthur, F. V., Csapó, T. G. “Towards a practical lip-to-speech conversion system using deep neural networks and mobile application frontend.” *arXiv*, 2021. doi:[10.48550/arXiv.2104.14467](https://doi.org/10.48550/arXiv.2104.14467). arXiv:[2104.14467](https://arxiv.org/abs/2104.14467). Mobile phrase lip reading; the user picks from the ranked list before speech output. [later] [wiki: arxiv-2104.14467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.14467/article.md)
5. <a id="ref-5"></a>Shin, J., Lee, J., Kim, D. “Real-time lip reading system for isolated Korean word recognition.” *Pattern Recognition*, 2011, 44(3), 559-571. doi:[10.1016/j.patcog.2010.09.011](https://doi.org/10.1016/j.patcog.2010.09.011). The target's ref. 7.
6. <a id="ref-6"></a>Shen, P., Tamura, S., Hayamizu, S. “Evaluation of Real-time Audio-Visual Speech Recognition.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/shen10_avsp.html> The target's ref. 6; live audio-visual continuous recognizer. [wiki: isca-shen10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shen10_avsp/article.md)
7. <a id="ref-7"></a>Chaloupka, J. “Automatic Lips Reading for Audio-Visual Speech Processing and Recognition.” *Proc. Interspeech 2004 (ICSLP)*, 2004. doi:[10.21437/Interspeech.2004-53](https://doi.org/10.21437/Interspeech.2004-53). Audio-visual recognizer claimed to run in real time. [wiki: isca-chaloupka04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chaloupka04-interspeech/article.md)
