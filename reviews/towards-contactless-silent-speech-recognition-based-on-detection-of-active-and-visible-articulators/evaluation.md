Evaluator: a language model separate from the writer

# Evaluation: Shin and Seo 2016, IR-UWB contactless silent speech (doi-10.3390-s16111812)

Work dir: /home/user/lw/towards-contactless-silent-speech-recognition-based-on-detection-of-active-and-visible-articulators/ (the mount was not used).
Sources checked: the target source text in the wiki (PMC JATS, CC-BY, sha256 recorded in the manifest; it is the Sensors article itself), Tables 3 and 4 recomputed; WiHear TMC 2016 authors' copy (guanhuawang.github.io/paper/WiHear_TMC.pdf); Holzrichter 2009 Interspeech (wiki isca-holzrichter09-radar); Lee et al. 2023 (wiki arxiv-2312.09572, Table 2 and Sec. V-D); Lee and Yu 2025 (wiki arxiv-2509.26409); Wagner et al. 2022 (wiki pmc-8913675-sfcw-radar); Ferreira et al. 2022 (wiki pmc-8781659-fmcw-radar); Amini Digehsara et al. 2022 (wiki isca-aminidigehsara22-radarheadset); Crossref for all 10 DOIs and the arXiv API for the 3 arXiv ids.

## What holds

- Standing label "first of its kind" (silent articulation): it holds. WiHear (MobiCom 2014 / TMC 2016) evaluates people "talking" and names no silent condition. Its only mention of silence is an application sentence: it "can help millions of disabled people to conduct simple commands to devices with only mouth motions". Holzrichter 2009 describes radar signals during silent speech but has no recognizer. Eid and Wallace 2009 tested vocalized digits and say only that the method "may allow" silent recognition. I found no earlier radar or Doppler RF recognizer of silent speech. Ultrasonic Doppler is acoustic and is correctly excluded. Prior, [concurrent] and [later] labels are correct (target first public 2016-10-29).
- Numbers check out: Table 3 diagonal mean 61.4 and Table 4 mean 84.5, so the 23.1-point gain is right and the relative gain 23.1/61.4 = 37.6% rounds to 38%. Precision values 0.785 vs 0.966 and 0.505 vs 0.894 match §3.2. So do 10–16 cm, the 25% template, 199/19 jackknife comparisons, one session per speaker, and Eid and Wallace "around 7%" mismatch, hence about 93%. Jellyman 77% / 4 speakers, Lee 2023 88.95%, Lee 2025 91.1% vs 74.0% (single participant, 20 sessions held out in turn), Ferreira 2022 81.80% speaker-independent, Wagner 99.17%/88.87%, Amini Digehsara 76.50% and Tang 95.25% also match their sources.
- Citations: all DOIs resolve to the stated titles, venues, volumes and pages (Eid and Wallace AWPL 8:1414–1417, 2009; WiHear TMC 15(11):2907–2920; Lee 2023 Access 11:144844–144859; Lee and Yu ICCE-Asia 2025). The arXiv ids 2312.09572, 2509.26409 and 2311.15683 match their titles.
- Format: English only. No pipeline words before the Appendix. Body length is within 2,500–7,000 by the gate's counting. `short` has no slot codes. There is no M12 section. State-of-the-art cells are "–" except M05 and M06.

## Findings

1. **Major — the M06 usual approach and its design count miss WiHear's mouth localization.**
   - Text at fault:
     - "All 3 earlier recognizers use features of the whole received response (filterbank cepstra, delta-response templates, wavelet profiles)"
     - Appendix: "whole-response features 3 of 3 (confirmed); located articulator echo 0 of 3"
     - Table: "Whole-response features with templates or a classifier (3)"
   - Evidence: WiHear §5.1 "Locating on Mouth" says "we exploit MIMO beamforming techniques to locate and focus on the mouth, thus both introducing less irrelevant multipath propagation and magnifying signal changes induced by mouth motions". §4 adds that it "sanitizes received signals by filtering out-band interference and partially eliminating multipath". So one of the three priors does isolate the articulator reflection before feature extraction. It does this spatially (beam sweeping) rather than in range. The "ahead by design" verdict therefore holds only for range-domain isolation of the nearest echo per scan, and the review never names WiHear as the closest prior for M06.
   - Fix:
     - Restate the M06 design as "time-of-flight isolation of the nearest articulator echo per scan (truncated-template CLEAN)".
     - Recount: articulator reflection isolated 1 of 3 (WiHear, spatial beam focusing), range-gated nearest echo 0 of 3.
     - In the M06 verdict, name WiHear's mouth localization as the closest prior and say why range gating is a different design.
     - Keep `ahead` only under the narrowed definition.

2. **Major — the later evidence on M06 is selective, and the M06 state-of-the-art line is not like-for-like.**
   - Text at fault:
     - "The result repeats: the same group's [later] reimplementation reached 88% on the same 10-word task, before replacing the two features with envelope features [4]…"
     - M06 State of the art: "91.1% … against 74.0% for hand-crafted features … one participant".
   - Evidence: the same reimplementation, on Lee et al. 2023's corpus with 4 participants and the upper radar (Table 2), gives this paper's method 51.59% on 8 vowels, 42.68% on 11 consonants, 43.15% on 25 words and 61.46% on 12 phrases. FERASEC + DNN–HMM gives 86.47 / 81.59 / 88.95 / 96.88 on the same data. Sec. V-D says that with the same vowel corpus "the method proposed in [28] achieved an accuracy of only 51.59%". This is the only same-data, same-protocol comparison of this paper's two-feature front end with a later one. It shows the nearest-echo features do not scale past 10 digits, a 45.8-point gap on 25 words <!--calc-->. Lee and Yu 2025's 74.0% baseline is FERASEC + DNN–HMM, not this paper's features. It is also one participant.
   - Fix:
     - Add the Table 2 figures to the M06 section: the 88% replication holds on 10 digits; on 25 words the same method falls to 43.15% against 88.95%.
     - Use that pair as the M06 state of the art, and keep 91.1% only as the best single-participant figure.
     - Add one clause to the Verdict: the M06 gain held on the original 10-digit task only.

3. **Minor — the "today" figure in the standing is not like-for-like and needs its conditions.**
   - Text at fault: "today the same group's contactless IR-UWB system reaches 88.95% on 25 silent words from 4 speakers [4]".
   - Evidence: 88.95% is the best later multi-speaker, within-speaker silent RF word result I can find. It beats Ferreira 2022, which reports 88.00% on 13 words with 4 speakers, speaker-dependent. So the choice of anchor is right. But it is on 25 words against this paper's 10 digits, with leave-one-out over 20 sessions rather than a single sitting. On the matched 10-digit task the only later value is 88%, the reimplementation of this same method (Lee 2023 Sec. IV).
   - Fix: in the Verdict and `standing.today`, state the vocabulary and protocol difference. Add "on the original 10-digit task the method reproduces at 88% [4]".

4. **Minor — the M05 state of the art mixes in vocalized results.**
   - Text at fault: "[later] worn antennas reach 99.17% multi-session and 88.87% inter-session [6]"; also "a headset at 76.50% across sessions [8]".
   - Evidence: Wagner et al. 2022 say "every word in Table was recorded (vocalized)", and their Table 3 marks their own row "Vocalized" (50 words). Amini Digehsara 2022 uses the same lab's protocol; its speaking mode is not given at the passage. This section is titled "radar on silent articulation".
   - Fix: write "on 50 vocalized words" for [6]. Either state the speaking mode for [8] or drop it from the silent comparison.

5. **Minor — bound the "first" more precisely and name the closest silent-radar prior.**
   - Text at fault:
     - "the first radio-frequency result on silent speech"
     - "none of the 3 earlier recognizers (Appendix) recognized silent speech"
   - Evidence: Holzrichter 2009 (Interspeech, "Characterizing Silent and Pseudo-Silent Speech using Radar-like Sensors") reports radar signatures of articulator motion under silent speech conditions, from the 1990s work, but no recognizer. WiHear senses mouth motion, not sound, so its voiced/silent difference is a condition rather than a sensing capability. WiHear itself proposes mouth-motion-only command use.
   - Fix: add one clause to M05, for example "radar signals of silent articulation had been characterized without recognition (Holzrichter 2009), and WiHear read mouth motion during voiced speech; this is the first recognizer tested on silent articulation". Cite Holzrichter.

6. **Minor — unclear wording for the in-paper ablation in the M06 verdict.**
   - Text at fault: "Verdict: ahead by design, with a label-matched result behind it".
   - Evidence: "label-matched" is undefined. The 61.4% baseline is the authors' own configuration (§3.2), not prior work, and `ahead` by result is judged against prior work only.
   - Fix: "ahead by design; the authors' own comparison on the same recordings gives 84.5% against 61.4% for conventional CLEAN, 23.1 points <!--calc-->."

7. **Minor — the "comparable" overreach is shown against only one of the paper's four comparators.**
   - Text at fault: "About 85% on 10 digits is called 'comparable' to ultrasound and video at about 75% on 2500 words".
   - Evidence: §4 also cites EMA at 80–97% on 25 words, EMG at about 90% on 100 words and NAM at 93.5% on 24 utterances. Each of these has a larger vocabulary and an equal or higher accuracy, so the point is stronger than the review makes it.
   - Fix: add "and below EMA (80–97%, 25 words) and NAM (93.5%, 24 utterances) on larger vocabularies".

Count: 7 findings (2 major, 5 minor).
