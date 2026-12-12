Evaluator: a language model separate from the writer

# Evaluation: Remodeling of the Sensor for Non-Audible Murmur (NAM), Interspeech 2005 (doi:10.21437/Interspeech.2005-215)

Sources checked: target text and PDF (Fig. 7 rendered at 400 dpi and read bar by bar), Heracleous 2004 Interspeech (text with figure values), Heracleous 2005 Interspeech (Secs. 1-2.2), Takenae 2005 master's thesis (Secs. 2.3, 3.5, 4.2, Table 2, references), Heracleous ASRU 2003 (abstract, Sec. 3), EUSIPCO 2004 (abstract, Sec. 2), Nakajima 2005 doctoral thesis (publication list), the M05 topic audit, and Crossref for all five DOIs.

Gate run by the evaluator: check_review.py 0 FAIL, 0 WARN, body 6,861 characters by the gate's count.

## Points the caller asked about

- Standing "level with the best": the label holds. The target's best soft-silicone build is about 92.5% at pass 10 (OCWSS) and about 93% at its peak (OCWSS, passes 4, 6 and 8; Fig. 7). The best prior figure is 93.5% (Heracleous 2004). Conditions are not matched: different adaptation recipe, more murmur data, possibly different test text. The review says so in `standing.basis`. The description of the prior best still needs fixing (finding 1).
- M05 `standard`: supported. Takenae's thesis (dated 3 February 2005, more than six months before September 2005) describes a condenser electrode in contact with soft silicone (Sec. 2.3.1, Fig. 2). It reports 90.5% in a quiet room with the same recipe: 10 passes, 128 classes, means and variances, the same normal-speech PTM model, 24 test sentences, 20k newspaper LM, and 100 adaptation sentences (Table 2; Sec. 4.2.3). "5 of 10" is a design count with a denominator, and it matches the audit rows. Finding 6 covers the dating basis.
- "Never runs recognition in noise": correct. Section 3 shows only waveforms with repeated TSP sounds (Fig. 6). Section 4 reports recognition with no noise condition, and Section 5 is a listening test. Findings 4 and 5 cover wording only.
- Heracleous 2004 DOI: correct. Crossref resolves 10.21437/Interspeech.2004-559 to "Non-audible murmur (NAM) speech recognition using a stethoscopic NAM microphone", Interspeech 2004, pp. 1469-1472. The same DOI is printed on the PDF. The other DOIs also match their titles and pages: 2005-215 (pp. 389-392), 2005-149 (pp. 3041-3044) and 10.1109/ASRU.2003.1318406 (pp. 73-76). Outside the review, the wiki registration for `isca-heracleous04_interspeech` carries 10.21437/Interspeech.2004-427. That DOI belongs to "Audio-visual speaker localization for car navigation systems". The review does not use it.

## Findings

1. **minor**: The prior-best conditions are described incompletely, and the target and prior are read at different points.
   - Text at fault (Verdict): "93.5% from the same group's stethoscopic microphone with a stronger adaptation recipe and 710 adaptation utterances". Also (M05): "about one point below the 93.5% that adaptation from murmur-trained models already reached".
   - Evidence: Heracleous 2004's MAP 93.5% (Fig. 10) starts from initial models retrained with 1,800 NAM utterances (Sec. 2.1, Table 1), on top of the 710 adaptation utterances. The same 93.5% also appears with MLLR+MAP from the normal-speech JNAS models at iteration 4 (Fig. 11: 81.2, 89.7, 91.4, 93.5, 92.2, 92.7). So murmur-trained initial models are not what reached 93.5%. Both prior values are peaks over iterations. For the target, however, the review reads the pass-10 value (92.5%), while the target's own peak is about 93% (OCWSS, passes 4, 6 and 8).
   - Fix (Verdict): "...level with the best prior result, 93.5% from the same group's stethoscopic microphone with MAP or MLLR+MAP adaptation and 710 adaptation utterances (MAP also with 1,800 further murmur utterances for its initial models) [2]". Use one reading rule for both sides: "about 92.5% after ten passes (peak about 93%)".
   - Fix (M05): "about one point below the 93.5% that MAP-based adaptation already reached [2]".

2. **minor**: The year in `short` is wrong.
   - Text at fault (`short`, row summary): "Level with the best murmur dictation result of 2005 (about 92.5% against 93.5%, one speaker)".
   - Evidence: 93.5% is from 2004 [2]. The best 2005 figure is the concurrent 93.9% [3].
   - Fix: "Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); ...".

3. **minor**: "Reproduces" overstates independence.
   - Text at fault (Verdict): "which the concurrent 88.9% against 93.9% comparison [3] reproduces."
   - Evidence: [3] comes from the same laboratory and uses one male speaker. Its recipe differs (MLLR+MAP, 350 adaptation and 48 test utterances; Sec. 2, 2.1), and it does not say which silicon build it used. Nothing shows it is an independent replication.
   - Fix: "which the concurrent same-laboratory comparison, 88.9% against 93.9% with a different recipe [3], agrees with."

4. **minor**: The location cited for the noise claim is imprecise.
   - Text at fault (Verdict): "the paper never recognizes speech in noise (Section 3) and shows only waveforms, in Figure 6."
   - Evidence: the absence covers Secs. 3-5, not Section 3 alone. Section 4 states no recording environment at all.
   - Fix: "the paper reports no recognition result in noise (Secs. 3-5); its only noise evidence is the waveform in Fig. 6."

5. **minor**: The noise conditions of the lab's other work are misdescribed.
   - Text at fault ("Where the claims outrun the evidence"): "had already tested recognition in live noise at 60 and 70 dBA [4]". Also ref. [3] note: "murmur recognition in played-back noise".
   - Evidence: Takenae tested four noise types (office, car, poster, crowd) at 50, 60 and 70 dBA, played through a loudspeaker and recorded simultaneously (Sec. 4.2.1, Table 2). Heracleous 2005 played office noise back and recorded it through the NAM microphones. It then superimposed that noise on clean test murmur (Sec. 2.2), so its noise is simulated.
   - Fix: "had already tested recognition with noise played in the room at 50, 60 and 70 dBA [4], and the concurrent report with recorded noise added to clean murmur at 50, 60 and 70 dBA [3]". Change the ref. [3] note to match.
   - Missed overreach: the same conclusion sentence says the authors "present speech signal-processing algorithms". The paper presents none, so this could be added to the noise bullet.

6. **minor**: The basis for dating the precedent is not stated, and an earlier public source may exist.
   - Text at fault (Verdict): "described in a February 2005 thesis from the same laboratory [4]".
   - Evidence: the thesis is dated 3 February 2005 (title page). Its soft-silicone description (Sec. 2.3.1) cites no source. Takenae is a co-author of the target first author's July 2004 IPSJ report "NAM Interface Communication" (IPSJ SIG report vol. 2004 no. 74, pp. 33-40). Nakajima's 2005 doctoral thesis also shows a NAM microphone at CEATEC 2004 (Fig. 1.2). Either may be an earlier public appearance of the silicone build. Neither is in the population.
   - Fix: state in the Appendix that the thesis is dated by its submission date. Add a question for the authors asking whether the July 2004 IPSJ report already described the soft-silicone build. The verdict `standard` stands either way.

7. **minor**: The spread claim is unquantified, and better evidence exists in the paper.
   - Text at fault (M05): "Neither margin exceeds the spread expected from 24 sentences".
   - Evidence: the number of test words is not given, and the review itself asks for it. The paper does contain a direct measure of between-paper offset. Its stethoscopic build reaches about 87% at pass 10 (Fig. 7). With the same 128-class iterative MLLR from a normal-speech model, the same microphone gave 90.3% in [2]. That is a shift of about 3 points for an unchanged sensor and recipe. The cross-paper margins of 1 to 2.2 points are smaller than this shift.
   - Fix: "Neither margin exceeds the 3-point gap between this paper's stethoscopic result (about 87%) and the same microphone under the same recipe in [2] (90.3%) <!--calc-->".

8. **minor**: An M13 detail is not in the paper.
   - Text at fault (table, M13): "Sensor taped behind the ear".
   - Evidence: the paper says only that the microphone is "attached to the top of neck skin low behind the earlobe" (Sec. 1). The word "tape" appears neither in the paper nor in notes.json.
   - Fix: "Sensor attached to the skin below and behind the earlobe".

9. **minor**: The row JSON contradicts the paper.
   - Text at fault (`.row.json` "en"): "speaker": "Not stated", "mode": "Not stated", "task": "", "vocabulary": "".
   - Evidence: Sec. 4 states one male speaker, murmur and BTOS, 20k-word dictation, and a 20K dictionary.
   - Fix: speaker "one male speaker"; mode "non-audible murmur; body-transmitted normal speech"; task "20k-word Japanese dictation"; vocabulary "20k". Session "Not stated" is correct.

10. **minor**: One claims bullet attacks a claim the paper does not make.
    - Text at fault: "Build ranking. The order of OCMSS, OCWSS and TMSS changes from pass to pass (Fig. 7), so the data do not support choosing one build over another."
    - Evidence: the paper never picks one build as best. Its recognition claim is that all three exceed the stethoscopic type (Sec. 4), and the review accepts that claim.
    - Fix: drop the bullet, or reword it as a gap: "The paper gives no basis for choosing among the three builds; their order changes from pass to pass (Fig. 7)."

Checked and correct:
- Fig. 7 readings: pass 1 is about 69% for the stethoscopic build against 74-85.5% for the silicone builds; pass 10 is about 87% against 90-92.5%. The gain of 3 to 5.5 points is correct.
- Other numbers and conditions: 5.98 dB and 10.18 dB (Sec. 3); 400 adaptation and 24 test sentences (Sec. 4); the OCWSS saturation caveat (Sec. 4) and the "hardly caught" quote (Sec. 5), both credited to the authors; no significance test named (Sec. 5).
- Prior values: 88.62% with 350 utterances (ASRU 2003) and 90.3% after 6 MLLR passes (Heracleous 2004, Sec. 2.2).
- Labels and tables: prior, concurrent and later labels; state-of-the-art cells only on M05; no M12 section.
- Wording: no banned words before the Appendix and no Japanese.

Count: 10 findings (0 major, 10 minor).
