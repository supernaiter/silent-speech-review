Evaluator: a language model separate from the writer

# Evaluation: evaluation-of-real-time-audio-visual-speech-recognition (isca-shen10_avsp, Shen et al., AVSP 2010)

Version check: the source text in the wiki folder is the AVSP 2010 paper itself (ISCA Archive footer "AVSP 2010 ... Hakone ... September 30-October 3, 2010"). All numbers below were checked against that text and against the comparators' text in the wiki folders.

What holds: every Table 4-7 value equals k/86 (72.09=62/86, 75.58=65/86, 22.09=19/86, 83.72=72/86, 56.98=49/86, 58.14=50/86, 79.07=68/86, 81.40=70/86, 38.37=33/86, 40.70=35/86); the gains 3, 0, 1, 2, 2 are right; "checked and corrected", the abstract quote, 454 utterances / 4 speakers, 11 male training speakers, 15 fps 160x120, the 1 m microphone and the four-thread design (Sec. 2.6) are all correct. Goetzee et al. 2025 Table II values (4.9 / 7.9 offline, 25.6 / 38.4 real-time, lab, n=140) and the post-session processing ("Post-experiment evaluation was necessary due to computational demands", Sec. V.A) are correct. All seven DOIs resolve to the stated titles, venues and pages (Connell ICME 2003 II-469; Iyengar & Neti RATFG 2001 101-105; Lee/Park/Kim Interspeech 2007 718-721; Marcheret et al. Interspeech 2004 2297-2300; Lee & Kim Eurospeech 2001 1019-1022; Tamura et al. Interspeech 2010 2694-2697; Goetzee et al. IROS 2025 20608-20615). The writer is right that the wiki's DOI for Tamura 2010 (10.21437/Interspeech.2010-108) belongs to a Luxembourgish acoustic-model paper; the review uses the correct 10.21437/Interspeech.2010-714. The five ISCA Archive URLs return 200.

## Findings

1. **major — a stronger later matched result was missed, and it reverses the "today" sentence.**
   Text: "Fifteen years later the same live-versus-offline comparison still goes against vision: a streaming audio-visual model on robot recordings reached 38.4% mean word error against 7.9% offline and 25.6% for streaming audio-only [5]." (Verdict; also `standing.today`, the M13 "State of the art" line and "Goetzee et al. show the gap is still large".)
   Evidence: Ma, Moritz, Petridis, Fuegen, Pantic, "Streaming Audio-Visual Speech Recognition with Alignment Regularization" (arXiv 2211.02133, Interspeech 2023; in the collection as arxiv-2211.02133 and isca-ma23_interspeech) measures exactly the streaming-versus-offline gap on a shared benchmark (LRS3): streaming audio-visual 2.6% WER against 2.0% non-streaming ("0.6 % higher than the non-streaming model"), and with added noise the streaming audio-visual model beats streaming audio-only at every SNR (Table 2: 14.9 vs 23.6 at 2.5 dB; 32.4 vs 64.9 at -2.5 dB; "an absolute improvement of 23.9 % WER" at -7.5 dB). So on a matched, noisy, shared benchmark the live/streaming comparison now goes *for* vision. The M13 keyword run had no "streaming"/"online" synonym, which is why it never surfaced (it is not among the 64 candidates).
   Fix: use Ma et al. 2023 [later] as the "today" anchor for the live-versus-offline gap (0.6 points on LRS3, streaming AV ahead of streaming audio-only in noise), keep Goetzee et al. only as a real-robot counterpoint with its conditions named, and rewrite the last Verdict sentence, `standing.today`, the M13 SOTA line and the M13 "needs next" bullet accordingly. Add "streaming" and "online" to the M13 keyword set and record the change in the Appendix.

2. **major — the `standard` verdict on M13 rests on one paper that was not read, and the "3 of 8 whole chain live" count is inflated by two gates that are not audio-visual recognisers.**
   Text: "3 run the whole chain live, Connell et al.'s audio-visual prototype [2] and two visual gates on live recognisers [4], [6]" and Verdict "Connell et al. built a real-time small-vocabulary audio-visual prototype in 2003 [2], [3], and Lee et al. gated a live recogniser with a lip-movement check in 2007 [4]"; Appendix "Design labels (confirmed) ... Iyengar and Neti from its title and the M06 topic table".
   Evidence: Lee et al. 2007 (Secs. 4-5) run "the image processor and speech recognition processor ... independently", with the lip-movement value only switching speech activity detection of an audio-only recogniser; vision never enters recognition. Iyengar & Neti 2001 is a "vision-based microphone switch for speech intent detection" labelled from its title only; under the review's own exclusion rule ("speech activity detectors with no recogniser") it is borderline at best, and calling its label "confirmed" is wrong. The review's own Appendix gives "whole chain live with audio-visual feature fusion, 1 of 8" — Connell et al. 2003 — whose text was not read (its design is inferred from one sentence in Lucey et al. 2008 and one in Marcheret et al. 2004). The rules forbid resting a verdict on an unread paper. The verdict is probably still right (both secondary sources and the title describe a real-time AVASR demo system), but the text overstates the evidence. Iyengar [6] is cited only to fill the count.
   Fix: state the design count for the paper's actual design as 1 of 8 (Connell et al.), describe Lee et al. and Iyengar & Neti as live visual gates for audio-only recognisers (a different design, counted separately), drop "confirmed" for the title-only label, and either read Connell et al. or state in the M13 section that the precedent rests on Connell et al.'s title and two independent descriptions [3], [10]. Remove Lee et al. from the Verdict's "is standard" justification or say it is a gating precedent only. Consider also labelling Chan, Zhang and Huang 1998 ("Real-time lip tracking and bimodal continuous speech recognition", cited by Lee et al. 2007 [2]), which by title is another candidate for the same design.

3. **major — the paper's "live" accuracy was not obtained from a live camera and microphone; the review presents it as if it were.**
   Text: "running the whole audio-visual chain live from a web camera and a microphone (M13)"; "What it adds over Lee et al. ... is an accuracy for the live chain set beside an offline run on the same test data (Fig. 6)"; verdict.json `standing.task` "live audio-visual recognition from a web camera and microphone".
   Evidence: Sec. 3.2.2: "The proposed system is a online system which uses the real-time data that be read from video files and the real-time VAD is also used." Sec. 3.1: all noises "added to the original audio signals with ... SNR of 10dB". Every reported accuracy therefore comes from recorded files replayed through the online path with digitally added noise; no accuracy from live capture is reported. This is the one changed component, and it is also a claim-outruns-evidence point the review misses (the title and abstract speak of real-time recognition of "live speech signals").
   Fix: say the system was built to run live but was scored by replaying recorded video and audio files through the online path (Sec. 3.2.2), add this to "Where the claims outrun the evidence", and change `standing.task` to "online processing path fed from recorded files".

4. **minor — the Goetzee comparison is not "the same comparison".**
   Text: "the same live-versus-offline comparison still goes against vision".
   Evidence: the target's 6.68 figure is audio-visual live versus audio-visual offline; it says nothing about vision versus audio. In Goetzee et al. the audio-visual model is worse than audio-only offline as well (7.9 vs 4.9, Table II), on English Harvard sentences read to a Pepper robot without added noise, using pretrained models, run in chunks after the sessions. A different task, language and condition.
   Fix: if Goetzee et al. stays (see 1), write "on a different task (English read sentences to a robot, no added noise) a streaming audio-visual model lost 30.5 points against its offline version<!--calc--> and was worse than audio-only in both modes".

5. **minor — "6.68 points" converts the paper's "6.68% lower" without basis, and the noise-level complaint ignores Fig. 6.**
   Text: "scores 6.68 points higher (Sec. 3.2.2)"; "The 6.68-point live loss ... the noise level at which it is read is not stated"; `short` "6.68 points below".
   Evidence: Sec. 3.2.2 says "only 6.68% lower than the traditional method". 6.68 is not a multiple of 1/86 (6.68 x 0.86 = 5.74 items)<!--calc-->, so it is either a relative figure or an average over the four conditions plotted in Fig. 6 (0 dB, 5 dB, 10 dB, clean, white noise). The noise levels are shown; what is not stated is whether 6.68 is relative or absolute and which of the Fig. 6 conditions it summarises.
   Fix: "6.68% lower (Sec. 3.2.2; whether relative or absolute, and over which of the four Fig. 6 conditions, is not stated)"; adjust the bullet, the question and `short`.

6. **minor — inference stated as fact.**
   Text: "every accuracy in Tables 4-7 is a whole number out of 86, so the audio-visual gains are 0 to 3 scored items".
   Evidence: the values equal k/86, which is consistent with 86 scored items but also with a multiple of 86 (e.g. 172 with even counts); the paper gives no count.
   Fix: "every accuracy in Tables 4-7 equals a whole number divided by 86, consistent with about 86 scored items, which would make the audio-visual gains 0 to 3 items<!--calc-->".

7. **minor — `standing.prior_best` compares an unlike metric.**
   Text: `"prior_best": "... the closest earlier live system with visual input reports a 99.3% interworking rate [@lee2007preventing]"`.
   Evidence: Lee et al.'s 99.3% is the rate at which the gate and recogniser interworked (Sec. 5.2), not a recognition accuracy; the field is for a comparable value.
   Fix: set `prior_best` to null; `at_publication` "no shared measure" already covers it.

8. **minor — a concurrent shared benchmark from the same group is not mentioned.**
   Text: "comes from the authors' own four-speaker recordings, which no earlier or later study reports on".
   Evidence: Tamura et al., "CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition", AVSP 2010 (isca-tamura10_avsp) — same group, same conference — released Japanese connected-digit audio-visual data (42 training / 51 test speakers) with a multi-stream HMM baseline including optical-flow features and noisy test sets. A shared measure for exactly this task existed at publication; the paper did not use it.
   Fix: add one clause to the standing sentence ("although the group's concurrent CENSREC-1-AV benchmark [concurrent] offered one") and a "needs next" item: score the live chain on CENSREC-1-AV.

9. **minor — first-public date.**
   Text: Appendix "first public 2010-09, AVSP 2010"; ASJ report listed as "concurrent".
   Evidence: target ref. [5] is the same system reported at the ASJ meeting in 2010-03; under the earliest-version rule the system's first public date is 2010-03, not a concurrent work. No prior changes status (all priors are 2007 or earlier; Ishi 2010, Kolossa 2010 and Tamura 2010 remain within ±6 months).
   Fix: set first public to 2010-03 (window prior before 2009-09, concurrent to 2010-09) or say why the ASJ report is a separate work.

10. **minor — table cells.**
    Text: M12 row "Accuracy per condition; scored set not stated ... not reported"; M13 row "Of 8 prior: whole chain live or live visual front end only (3)".
    Evidence: the checklist bars `not_reported` beside a filled cell; the M13 cell's tied "or" count is unreadable and, per finding 2, the design count for the paper's design is 1 of 8.
    Fix: M12 verdict `standard` (accuracy per condition on a fixed test set is the usual practice) with the unstated scored set as the note; M13 cell "whole chain live with audio-visual fusion (1 of 8)".

11. **minor — overreach on Marcheret et al.**
    Text: "whose cost motivated faster multi-stream decoding [10]".
    Evidence: Marcheret et al. 2004 Sec. 1 only says "Effectively managing the computational load is essential to the development of real-time audio-visual ASR systems [6]", citing Connell et al.
    Fix: "which Marcheret et al. cite as the real-time audio-visual system their faster likelihood computation serves [10]".

12. **minor — process note in JSON; length at the cap.**
    Text: extra.json `verification_status.open_items` "The source record of isca-tamura10c_interspeech gives DOI 10.21437/Interspeech.2010-108, which belongs to another paper; 10.21437/Interspeech.2010-714 is used." and "the M06 topic table". Body from "## Verdict" to the Appendix is 6,999 characters.
    Evidence: notes about source records and DOI corrections are process notes; the cap is not a target and the fixes above add text.
    Fix: drop the DOI sentence from `open_items` (the correct DOI is already in refs); trim the M13 section and the claims list when applying findings 1-5 so the body stays well under 7,000.

12 findings: 3 major (1, 2, 3), 9 minor.
