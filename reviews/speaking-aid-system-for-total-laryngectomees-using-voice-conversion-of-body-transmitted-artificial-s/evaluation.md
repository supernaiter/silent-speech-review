Evaluator: a language model separate from the writer

Evaluation of the review of Nakamura, Toda, Saruwatari, Shikano, "Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech", Interspeech 2006 (DOI 10.21437/Interspeech.2006-419), evaluated on 2026-12-12.

Sources checked: the target (papers/isca-nakamura06b_interspeech/source/text.txt; the printed DOI 10.21437/Interspeech.2006-419 is correct and the manifest DOI -525 is wrong, as the review states); the concurrent journal account (papers/ieice2007-nakamura-laryngectomee-vc/source/sc_text.txt, Sec. 3.1, Sec. 4.1 and the reference list); Heracleous et al. ASRU 2003 and Interspeech 2004 (papers/isca-heracleous04_interspeech); Espy-Wilson et al. 1996; Nakamura et al. 2007, 2008 and 2009; Nakagiri et al. 2006; the KAKEN record for grant 16659468 (Hosoi and Sakaguchi, Nara Medical University, 2004-2005); a web record of Hirahara et al., Speech Communication 2010; and Crossref for every DOI in the reference list.

Verified without issue: 64.7% and 2.4% (Table 1), 6.4% (Sec. 5), 6.7 to 5.0 dB (Table 1 and Sec. 5); 50 adaptation and 20 test sentences, 100 Hz pulse train, 20K trigram, 128 regression leaves and 32 mixtures (Sec. 4.1); 88.62% with 350 adaptation utterances (Heracleous 2003); 23.9 points and one-seventh as arithmetic; 62.1, 53.0 and 42.4 dB, a dummy head about 1 m away (journal Sec. 3.1); Espy-Wilson's 2 laryngectomees and 2 normal speakers and "only a marginal reduction" from shielding; the real laryngectomee in Nakamura 2008; converted normal speech preferred to converted whisper (Nakamura 2009). The 2.4% against 6.4% inconsistency is real, and the concurrent journal does not resolve it because it drops the recognition experiment. All nine DOIs match their titles and authors, Nakagiri et al. 2006 included (Crossref lists Kashioka, as the review does). The body is 6,935 characters, so any fix below has to replace text, not add to it.

## Findings

1. **Major. M05 "ahead by design" is undone by an earlier weak-vibration-source design that the group's own concurrent journal cites.**
   Text at fault: "The changed component, an inaudible 100 Hz pulse source picked up through the neck tissue, is ahead by design: the 3 earlier artificial-source designs all left an audible source radiating (Appendix)". Also "Verdict: ahead by design", the Appendix line "inaudible source with body-conducted pickup 0 of 3 (confirmed)", and the slots.json M05 note "No earlier inaudible-source design."
   Evidence: reference [5] of the concurrent journal [10] is T. Sakaguchi and Y. Hosoi, "呼気を要しないサイレント音声入力装置 — 実用化に向けての基礎的検討" (a silent speech input device that needs no exhaled air: a basic study toward practical use), IEICE Technical Report SSP2003-106, October 2003. The journal cites it where it introduces the Rion bone-conduction receiver (BR-41) as the replacement for the electrolarynx (Sec. 3.1; the OCR shows "[、" at line 213). This is a prior work, about three years before 2006-09. The KAKEN record of the same team's grant (16659468, 2004-2005, "a silent speech input device for laryngectomees") describes a weak vibration source (微弱振動音源) placed on the neck in place of vocal-fold vibration. Speech was recorded with an air microphone in front of the speaker and with a contact microphone on the neck, and the weak-vibration speech was about as intelligible as electrolarynx speech. The target's SCOPE-S funding acknowledgement and the 2008 SCOPE reports place both groups in the same programme. The core design of M05, a sub-audible external source with body-surface pickup, therefore existed before the target. The Interspeech paper does not cite it, and the review's population missed it. The concurrent journal also cites two more audible prior designs: Uemi et al. 1995 (pitch-controlled electrolarynx, IEICE Trans. J78-D-II) and Hashiba et al. 2001 (J84-D-II).
   Fix: name Sakaguchi and Hosoi 2003 as the deciding prior (through [10]'s citation, labelled) and change M05 from "ahead by design" to standard, or keep it ahead only under rule (c) with the capability stated narrowly. The KAKEN account reports listener intelligibility only, so the first machine recognition and first statistical conversion of speech made over such a source can stand as a first demonstration, with Sakaguchi and Hosoi as the closest prior. Update the Appendix prior population, which is at least 6 with Uemi 1995 and Hashiba 2001, to show the design in 1 of N. Update the slots.json M05 choice, note and matched values, the verdict.json position and basis, and the Verdict's second sentence.

2. **Major. The later-work statement "The design stayed within the group ... all from this group ... 0 from other groups" is wrong.**
   Text at fault: "**State of the art:** The design stayed within the group. Of 15 [later] artificial-source studies, 3 use an inaudible source with tissue pickup, all from this group, the last in 2010" and the Appendix line "all from the target group ... 0 from other groups".
   Evidence: the Hosoi and Sakaguchi team at Nara Medical University went on with weak-vibration-source speech. Their Acoustical Society of Japan Spring 2006 paper, "微弱振動音源を用いた声帯振動を要しない発声に関する基礎的検討" (pp. 353-354), is [concurrent]. Their 2008 SCOPE report describes conversion of weak vocal-tract resonance sounds. Hirahara, Otani, Shimizu, Toda, Nakamura and Nakajima, "Silent-speech enhancement using body-conducted vocal-tract resonance signals", Speech Communication 2010, is a [later] study led from Toyama Prefectural University that uses a small vibration source with body-conducted pickup. It is a cross-group design, not this group's own line.
   Fix: drop "The design stayed within the group". Count Hirahara et al. 2010 as a [later] design from a different lead group, with NAIST co-authors, and mention the Nara Medical University line. Re-state the later count with its denominator.

3. **Minor. The standing and the `short` call the source "inaudible" or "too quiet to be heard", which contradicts the review's own M05 conclusion.**
   Text at fault: Verdict "the first system to recognize or convert speech excited by a source too quiet to be heard". `short`: "First system to decode speech made with an inaudible artificial voice source". M05: "A 10.6 dB reduction is substantial but is not inaudibility in a quiet room".
   Evidence: the review itself argues that inaudibility is asserted, not measured. After finding 1, "first" also has to be bounded to machine recognition and conversion.
   Fix: write "a very weak external source" in the standing and the `short`, and bound "first" to dictation and statistical conversion of such speech, with Sakaguchi and Hosoi 2003 named as the earlier source design.

4. **Minor. The murmur yardstick is not the strongest prior murmur dictation result with the same recipe.**
   Text at fault: "the nearest yardstick, murmur dictation with the same iterative adaptation, had reached 88.62% with 350 adaptation utterances against 50 here [2]".
   Evidence: Heracleous et al., Interspeech 2004 (DOI 10.21437/Interspeech.2004-427, in the collection) reach 90.3% word accuracy on 20k-vocabulary dictation. They use 6 iterations of MLLR with a 128-class regression tree from normal-speech initial models and 710 adaptation utterances, which is the target's recipe. They reach 93.5% with MAP plus MLLR. The 88.62% figure is a defensible choice because its adaptation-data amount is closer, but the review does not say why it chose it.
   Fix: add "(90.3% with 710 utterances in [Heracleous 2004])" or state that 88.62% is chosen as the closest data amount, not the best murmur result.

5. **Minor. The 10.6 dB comparison omits the measurement conditions and the authors' own argument.**
   Text at fault: "measured speech made with the same kind of source, a bone-conduction receiver, at 42.4 dB against 53.0 dB ... A 10.6 dB reduction is substantial but is not inaudibility in a quiet room".
   Evidence: the journal gives "waveform power" from the dummy head's built-in microphone with the recorder gain fixed, recorded in a sound-proof room (Sec. 3.1). These are uncalibrated relative levels, not sound-pressure levels. The authors argue that the residual source and the radiated speech would be masked by the converted output played at normal-speech power. The review should credit this argument before criticising it. The device is also the same one (Rion BR-41), not just "the same kind".
   Fix: write "relative recorded power in a sound-proof room (uncalibrated)", credit the authors' masking argument, and then make the point that masking was not tested.

6. **Minor. Listener tests: the concurrent journal states that it ran them, so the review's call for them needs a [concurrent] qualifier.**
   Text at fault: "M12: listener intelligibility and naturalness tests on laryngectomees" and "no listener judged naturalness or intelligibility".
   Evidence: the journal says "客観評価及び主観評価の結果から, 統計的声質変換によって肉伝導人工音声をより自然かつ明りょうな音声に変換できることを示す" (from objective and subjective evaluation results, statistical voice conversion is shown to convert the body-transmitted artificial speech into more natural and intelligible speech; Introduction). The overreach stands for this paper, but the next-step item should ask only for what is still missing: listeners on real laryngectomees, and the bystander audibility test.
   Fix: add "the [concurrent] journal account adds listener tests on the same simulated speaker [10]" and narrow the next-step item.

7. **Minor. One question for the authors is answered by the paper.**
   Text at fault: "Does the 5.0 dB distortion include the power coefficient, and over speech frames or all frames?"
   Evidence: Sec. 4.1 says that "the 0th through 24th mel-cepstral coefficients being used as spectral features", so the 0th coefficient is included.
   Fix: keep only "over speech frames or all frames?", or replace it with a question about whether the 0th coefficient should be excluded from the distortion.

8. **Minor. The prior denominator of 3 is presented as the field.**
   Text at fault: "**Usual approach:** All 3 earlier artificial-source designs keep an audible transcutaneous source and an air recording (3 of 3; Appendix)".
   Evidence: decades of electrolarynx devices and enhancement studies exist outside the collection, including Uemi 1995, Hashiba 2001 and Norton and Bernstein, all cited by [10] or [5]. A count of 3 describes the searched collection, not the field. Kikuchi and Kasuya [6] were read at title and abstract only and describe a device with no pickup or processing, which makes it a weak member of a "system" population.
   Fix: name the population ("in the searched collection, plus one design described in [5]"), and add the designs cited by [10] after finding 1.

9. **Minor. The audit's role labels conflict with the review's chronology.**
   Text at fault: the audit read_fulltext entry `ieice2007-nakamura-laryngectomee-vc` with role "prior", while the review and the Appendix label it [concurrent]. Nakamura 2009 (`isca-nakamura09_interspeech`), a [later] work, also carries role "prior".
   Fix: set both roles to "concurrent" and "later" (or "sota").

10. **Minor. Reference entries are missing pages that Crossref gives.**
   Text at fault: reference 6 (Kikuchi and Kasuya, Speech Prosody 2004) and reference 9 (Nakamura et al., Interspeech 2009) have no pages.
   Evidence: Crossref gives 761-764 and 1431-1434.
   Fix: add the pages. Reference 10's venue should read "IEICE Transactions on Information and Systems D (Japanese Edition), J90-D(3)". It also has no DOI, and the institutional URL is acceptable.

11. **Minor. The Appendix carries a meaningless whole-collection count.**
   Text at fault: "Counts: slot-filled 7,329 unique studies".
   Evidence: this is the number of studies with any sensor entry in the collection, not a count for this topic. The writer brief bars such totals as counts.
   Fix: drop it, or label it as the collection-wide M05 fill, which has no bearing on the topic.

No citation appears to be present only to satisfy a gate. [6] is the weakest because it was read at abstract level, but it does carry the pitch-control alternative. [4] and [9] each carry a real later-work point.

Count: 11 findings (2 major, 9 minor).
