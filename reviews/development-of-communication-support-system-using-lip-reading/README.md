# Development of Communication Support System using Lip Reading

Saitoh, T. · AVSP 2011 · 2011 · [ISCA Archive](https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 50 fixed Japanese phrases, three unimpaired speakers | Closed-vocabulary, speaker dependent |  | ● Standard (Target users not tested (Sec. 5).) |
| M02 Teacher signal | Phrase label typed at registration | Prompted labels |  | ● Standard (Prompted labels (Sec. 3.4).) |
| M03 Train / calibrate | Ten registered samples per phrase per condition | Per-speaker templates or trained models |  | ● Standard (Re-registered for each posture.) |
| M04 Use-time act | Lip-height utterance detection, 0.4 s pause | Manually segmented words |  | ● Standard (Fires on yawning (Sec. 3.2).) |
| M05 Sensing | One USB camera, 160x120, exposure control | Single frontal camera |  | ● Standard (Same capture as [@shen2010evaluation].) |
| M06 Decoding | AAM c-parameters, DP matching | Shape or appearance features, DTW or HMM |  | ● Standard (From [@saitoh2010study]; DP details not given.) |
| M07 Runtime aids | Closed set, no language model | Closed set, no language model |  | ● Standard (Phrase templates.) |
| M08 Output | Display, then text-to-speech | Text or score output |  | ● Standard (As in [@saitoh2009novel].) |
| M09 Confirmation | Open-mouth hold of 0.4 s within 3 s before speech | No user confirmation, of 110 | 110 of 110 | ● Standard (New to lip reading; BCI spelling already verified letters [@brumberg2010development]. Use and misfires not reported.) |
| M10 Correction | Cleared after 3 s, no correction | No correction |  | ● Standard (User repeats the phrase.) |
| M11 Eval reference | Recognition rate | Recognition rate |  | ✕ Not reported (Treatment of tracking failures undefined (Sec. 4.2).) |
| M12 Evaluation | Five test utterances per phrase; supine and handheld on the author only | Recorded-corpus test, speakers named |  | ✕ Not reported (Test and registration disjointness not stated.) |
| M13 Hardware & limits | Laptop, 15.4 fps, 2.15 s to end of speech | Recorded-corpus evaluation, of 110 | 94 of 110 | ● Standard (Live chain already in [@saitoh2009novel]; postures re-enrolled, author only.) |

</details>

## Verdict

The headline 81.6% of [[1]](#ref-1) (live, speaker-dependent recognition of 50 fixed Japanese phrases by three unimpaired speakers, sitting) is level with the same group's 2009 live transducer, which reached 82.6% on 47 words with three unimpaired speakers and fifteen samples per word against ten here [[2]](#ref-2); today the nearest [later] live fixed-phrase system tested with real users returns the right phrase on the first attempt in 43% of 652 uses by 16 laryngectomy patients [[3]](#ref-3). The two components the paper changes are standard. The confirmation gate (M09), an open-mouth hold before the phrase is spoken, is new to lip reading (Appendix) but not to assistive communication: BCI spelling already asked users to verify each letter [[4]](#ref-4), and the gate's effect is never measured. The live system (M13) repeats the 2009 chain with a full-face model meant to let the user move. The claim that the system works "in various situations" outruns the evidence: the supine and handheld results come from the author alone, with templates re-registered for each posture, so no posture change between enrollment and use was tested.

## Against the field, component by component

### M09 Confirmation: user-gated voice output

**Usual approach:** a recognized word was scored or emitted directly: 110 of 110 earlier lip-reading decoders have no confirmation step, including all three earlier live recognizers, the group's own 2009 transducer among them, which speaks the recognized word at once [[2]](#ref-2) (Appendix). Here the phrase is spoken only if the user holds an open mouth for 0.4 s within 3.0 s (Sec. 3.5, Table 1).

**State of the art:** a related [later] step (2021) lets the user pick the sentence from a ranked list before speech output; over 88 Hungarian sentences the list raises accuracy from 53% top-1 to 74% top-5, on one speaker who is the first author [[5]](#ref-5). No study measures an accept-or-timeout gate.

Standard: confirm-before-commit predates the paper in communication BCIs, where the Graz Virtual Keyboard required verification and error-correction selections for every letter [[4]](#ref-4). What is new is that the confirming gesture comes from the articulators being decoded, shown once and unmeasured. With roughly one sitting result in five wrong <!--calc-->, accept-or-timeout forces a full repeat after each error, where a ranked list recovers part of the gap. The paper reports no rejection count and no misread-gesture count. Its output time tv spans the hold by definition, but the paper does not split the user's reaction from the speech and glosses tv two ways (Sec. 4.2).

### M13 Deployment: live laptop system

**Usual approach:** 94 of 110 earlier studies evaluate on recorded corpora; 3 ran a live recognizer, and the only visual-only one is the group's 2009 transducer, which already ran a 160x120 USB camera, word recognition and synthesized speech on a PC [[2]](#ref-2) (Appendix). The paper cites a further real-time lip-reading system [[6]](#ref-6). It runs the chain on a laptop at 15.4 fps (Sec. 3.6) with automatic utterance detection added.

**State of the art:** a fixed-phrase lip-reading app (2026) used by 16 total-laryngectomy inpatients returned the right phrase on the first attempt in 43% of 652 transactions, 67% in total [[3]](#ref-3).

Standard: the gain over 2009 is meant to be tolerance of face movement, yet the paper gives no matched test of it; sitting accuracy is level with the 2009 result and the movement-heavy handheld condition falls to 71.5% for one speaker (Sec. 4.4).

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
| M09 Confirmation | Open-mouth hold of 0.4 s within 3 s before speech | No user confirmation, of 110 (110) | [[5]](#ref-5) (2021): user picks from top 5, 74% vs 53% top-1, one speaker | standard |
| M10 Correction | Cleared after 3 s, no correction | No correction | – | standard |
| M11 Reference construction | Recognition rate | Recognition rate | – | not reported |
| M12 Evaluation | Five test utterances per phrase; supine and handheld on the author only | Recorded-corpus test, speakers named | – | not reported |
| M13 Device and cost | Laptop, 15.4 fps, 2.15 s to end of speech | Recorded-corpus evaluation, of 110 (94) | [[3]](#ref-3) (2026): 16 laryngectomy patients, 43% first attempt | standard |

## Where the claims outrun the evidence

- "Our system was able to be used in various situations" (Abstract) rests on 78.7% supine and 71.5% handheld for speaker A only, an author (Sec. 4.1, 4.3, 4.4), each condition re-registered with ten samples per phrase.
- The supine rate is called "almost the same" as sitting (Sec. 4.3) against a three-speaker mean; speaker A's own sitting value is 80.4% (Table 3).
- The symbol tr names both the 3.0 s confirmation window (Sec. 3.5, Table 1) and the 0.161 s recognition time (Sec. 4.2, Table 3).
- The authors state the right caveats themselves: yawning triggers utterance detection (Sec. 3.2), handheld loss comes from AAM failures (Sec. 4.4), and tests with speech-impaired users are future work (Sec. 5).

## What the field needs next

- M12/M13: test intended users, enrolled in one posture and tested in another, and report first-attempt accuracy as [[3]](#ref-3) does.
- M09: measure rejections, false confirmations and time per delivered phrase, against n-best selection as in [[5]](#ref-5).
- M04: count false utterance detections during real conversation.

## Questions for the authors

- Were the five test utterances per phrase separate from the ten registered samples, and recorded in the same session?
- How were face-detection and AAM failures counted in the recognition rate?
- How much of the 2.15 s is the user's confirmation and how much synthesized speech, and how many results were cleared by the 3.0 s timeout?
- Does the full-face model beat the 2009 lower-face model on the same phrases when the user moves?

## Appendix: literature search


Population (one for both topics): lip-reading, VSR or AVSR decoders with camera input and text whose recorded component text or title names the task, plus decoders found by a check of the papers dated 2009 or earlier; versions merged by key and real title; non-decoders removed by a checked list (perception, neuroimaging, education, speaker identification, synthesis, tracking, voice activity detection, corpora, enhancement, surveys) and by a recognizer-term filter; target excluded. Dated against 2011-09: prior before 2011-03, [concurrent] 2011-03 to 2012-03. Result: 110 prior studies (109 in the collection plus [[2]](#ref-2)), 1 [concurrent], 7 date unresolved, 780 [later]. The target's refs. 1, 2, 4 and 7 ([[6]](#ref-6)) have no text and are outside the population; ref. 5 is a voice activity detector; ref. 6 is [[7]](#ref-7) and ref. 8 is [[8]](#ref-8). Each prior study received a design label per topic; counts below are design counts.

**M13, live-lip-reading-communication-system**. Inclusion rule: the population labelled by operation: live recognition system on camera input; real-time component or decoder speed only, recognition scored on recorded data; recorded-corpus evaluation only. Counts: slot-filled M13 6075 unique studies; pattern match 169 unique studies. Prior (110): live recognition system 3 ([[7]](#ref-7), [[9]](#ref-9), [[2]](#ref-2)), of which visual-only 1; real-time component or speed only 13; recorded-corpus evaluation 94. Usual design: recorded-corpus evaluation, 94 of 110 (design labels, confirmed tier). Read: [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9); state of the art [[3]](#ref-3).

**M09, user-confirmed-output-gating**. Inclusion rule: the population labelled by whether the recognized result passes through a user confirmation or selection step before output; automatic gates count as no confirmation. Counts: slot-filled M09 82 unique studies; pattern match 8 unique studies. Prior (110): no user confirmation step 110. Other signals, 987 collection texts dated 2011 or earlier: confirmation terms match 21 texts, none a user confirmation of a decoded result; the review [[4]](#ref-4) describes verification selections in BCI spelling. Usual design: no confirmation step, 110 of 110 (design labels, confirmed tier). Read: [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9), [[4]](#ref-4); state of the art [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
2. <a id="ref-2"></a>Saitoh, T., Kato, T., Konishi, R. “A Novel Transducer: From Lip Motion to Voice Message.” *Proc. IAPR Conference on Machine Vision Applications (MVA 2009)*, 2009, 410-413. <https://www.mva-org.jp/Proceedings/2009CD/papers/13-07.pdf> Same group; the target's ref. 3. Live speaker-dependent word lip reading with voice output.
3. <a id="ref-3"></a>Fassler, C. A., Krishnapura, S. G., Sharbel, D., Rosenthal, E., Netterville, J., Mannion, K., et al. “Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy.” *Otolaryngology-Head and Neck Surgery*, 2026, 174(2), 582-586. doi:[10.1002/ohn.70098](https://doi.org/10.1002/ohn.70098). Fixed-phrase lip-reading app used by 16 total-laryngectomy inpatients. [later] [wiki: doi-10.1002-ohn.70098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-ohn.70098/article.md)
4. <a id="ref-4"></a>Brumberg, J. S., Guenther, F. H. “Development of speech prostheses: current status and recent advances.” *Expert Review of Medical Devices*, 2010, 7(5), 667-679. doi:[10.1586/erd.10.34](https://doi.org/10.1586/erd.10.34). Review; describes the Graz-BCI Virtual Keyboard with verification selections. [wiki: doi-10.1586-erd.10.34](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1586-erd.10.34/article.md)
5. <a id="ref-5"></a>Arthur, F. V., Csapó, T. G. “Towards a practical lip-to-speech conversion system using deep neural networks and mobile application frontend.” *arXiv*, 2021. doi:[10.48550/arXiv.2104.14467](https://doi.org/10.48550/arXiv.2104.14467). arXiv:[2104.14467](https://arxiv.org/abs/2104.14467). Mobile phrase lip reading; the user picks the sentence from a ranked list before speech output. [later] [wiki: arxiv-2104.14467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.14467/article.md)
6. <a id="ref-6"></a>Shin, J., Lee, J., Kim, D. “Real-time lip reading system for isolated Korean word recognition.” *Pattern Recognition*, 2011, 44(3), 559-571. doi:[10.1016/j.patcog.2010.09.011](https://doi.org/10.1016/j.patcog.2010.09.011). The target's ref. 7.
7. <a id="ref-7"></a>Shen, P., Tamura, S., Hayamizu, S. “Evaluation of Real-time Audio-Visual Speech Recognition.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/shen10_avsp.html> The target's ref. 6; live audio-visual continuous recognizer. [wiki: isca-shen10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shen10_avsp/article.md)
8. <a id="ref-8"></a>Saitoh, T., Konishi, R. “A Study of Influence of Word Lip Reading by Change of Frame Rate.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/saitoh10_avsp.html> Same group; the target's ref. 8, source of its extraction and recognition processes. [wiki: isca-saitoh10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh10_avsp/article.md)
9. <a id="ref-9"></a>Chaloupka, J. “Automatic Lips Reading for Audio-Visual Speech Processing and Recognition.” *Proc. Interspeech 2004 (ICSLP)*, 2004. doi:[10.21437/Interspeech.2004-428](https://doi.org/10.21437/Interspeech.2004-428). Audio-visual recognizer claimed to run in real time. [wiki: isca-chaloupka04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chaloupka04-interspeech/article.md)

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
- [`components/M09/user-confirmed-output-gating.csv`](../../components/M09/user-confirmed-output-gating.csv): M09 topic "user-confirmed-output-gating", every candidate paper with its decision (82 slot-filled, 8 pattern match, usual design in 110, 7 read in full)
- [`components/M13/live-lip-reading-communication-system.csv`](../../components/M13/live-lip-reading-communication-system.csv): M13 topic "live-lip-reading-communication-system", every candidate paper with its decision (6075 slot-filled, 169 pattern match, usual design in 94, 6 read in full)


## More reviews in Lip & face video

- [Phoneme-to-Viseme Mapping for Visual Speech Recognition](../phoneme-to-viseme-mapping-for-visual-speech-recognition/) (2012). Five viseme maps as HMM units: standard; one corpus, one split, no spread, repeating the authors' 2011 four-map ranking. Jeffers leads on class count, as the authors note.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.
- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
