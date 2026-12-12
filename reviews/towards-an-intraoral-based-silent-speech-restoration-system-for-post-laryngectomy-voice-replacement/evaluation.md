Evaluator: a language model separate from the writer

# Evaluation: Towards an Intraoral-based Silent Speech Restoration System (Cheah et al., CCIS 690, 2017)

Version check: the source is the White Rose accepted version of the chapter, eprint 114028 (manifest sha256 9b0bc820...). It is the target text. The eprint cover prints the book DOI, and the review correctly cites the chapter DOI 10.1007/978-3-319-54717-6_2. The publisher's first-online date is 2017-03-04, so the prior cut-off of 2016-09 is right.

Figures were checked against renders of PDF pages 12-14. Fig. 7: Type I SensorD word accuracy about 76%, Type II about 87%. Fig. 9: headset SensorD about 92.5%, intraoral about 85.5%. Fig. 10: about 72.5% against about 66%. Fig. 11: at 80 Hz the headset is about 89% and the intraoral device about 88.5%; the headset at 100 Hz is about 93.5-94%. The review reads all of these correctly.

## Findings

1. **major. Fig. 11 is said to go unused, but the authors use it.** Text at fault (Verdict, and position in verdict.json): "Its own Fig. 11 goes unused: at a matched 80 Hz the devices are within about one point, making sampling rate, not placement, the leading suspect".
   - Evidence: §6.2 introduces Fig. 11 under cause 3, "possible drawbacks of operating at a lower sampling rate ... both external and intraoral version showed similar recognition trends (illustrated in Fig. 11)". The authors cite the figure and offer sampling rate as a cause; what they do not do is quantify it or rank it against the other three causes. The review presents the authors' own point as its finding, which the credit rules forbid.
   - There is also a second problem: "leading suspect" is an inference, but it is worded as a finding. It also rests on figures that disagree, since the intraoral device at 80 Hz reads about 88.5% in Fig. 11 but about 85.5% in Fig. 9.
   - Fix: "The authors cite Fig. 11 for similar trends across sampling rates (§6.2) but do not quantify it. Read at 80 Hz, it puts the two devices within about one point, and within Fig. 11 the 100-to-80 Hz drop (about 4.5 points) accounts for most of the gap between the devices at their native rates (about 5 points)<!--calc-->. This suggests that sampling rate may explain much of the gap, though Fig. 9 and Fig. 11 give different values for the same condition." In M05, keep "draw no conclusion".

2. **major. The headline anchor of 95.90% is neither matched nor read.** Text at fault: "against 95.90% for the group's earlier magnet prototype [[2]](#ref-2), as reported in [[3]](#ref-3)". The same anchor appears as the M05 state-of-the-art cell "...magnets sensed outside the mouth, one speaker" and in the short "about 85.5% vs 95.90%".
   - Evidence: the number comes second-hand from Gonzalez 2014 §1, which gives only "connected digits ... 95.90 %". Hofe 2013 itself is not in the collection, and verification_status admits this.
   - Several conditions are therefore unverified: the speaker, the vocabulary (Gonzalez's footnote describes the 57-word isolated-word list, not the digit task), the split, and the hardware. The group's earlier frame prototype sampled at 500 Hz (Hofe 2010 §3.3), against 80 Hz here, and the chapter's own Fig. 11 shows that rate alone moves accuracy by several points. So this is not a matched comparison of task, condition or speaker.
   - The rules forbid resting a standing on a paper that has not been read. The label "below the best" still holds, because the headset bar in Fig. 9 (about 92.5%) comes from the same chapter and speaker and is the true matched anchor; the basis field already concedes it is "the closer match".
   - Fix: lead the Verdict, the short and standing.prior_best with the Fig. 9 headset value (about 92.5%, same speaker and protocol). Keep 95.90% only as context, stating that it was reported by Gonzalez et al. 2014 for an earlier prototype whose speaker and sampling rate are not stated there. Remove "one speaker" from the M05 state-of-the-art cell, or verify it from Hofe 2013.

3. **minor. "Best one today" lacks the magnet qualifier in the body.** Text at fault: "it lifts the intraoral figure from 75.7% ... and remains the best one today", and M05 "the best intraoral figure is this chapter's about 85.5%".
   - Evidence: M13 itself names SilentSpeller (intraoral electropalatography, 93%) as "the best later intraoral recogniser". The two statements read as contradictory, even though the tasks differ.
   - The underlying claim, restricted to magnetometers in the mouth, is true as far as I can check. The M05 audit records 0 later decoders. A whole-collection scan for intraoral plus magnet terms (26 files) found only reviews, headset or external systems, and the group's own papers. A web search found no later in-mouth magnetometer recogniser.
   - Fix: write "the best figure with magnetometers in the mouth", as verdict.json "today" already does.

4. **minor. The conference version already built a clasped retainer.** Text at fault: M13 "The chapter adds a clasped Type II retainer (§4.5)", and Appendix "since it reports the soft retainer only".
   - Evidence: the conference paper (§3.5, "Construction of the Dental Retainer") built a hard Hawley retainer in acrylic with ball clasps, alongside the soft one. It states "only soft retainer was used in the preliminary experiments", and its abstract already says the retainer "firmly clasps onto the upper teeth".
   - What the chapter adds is a semi-rigid Essix C+ clasped retainer that is actually tested, with the front sensor moved aside. The verdict is unaffected.
   - Fix: "adds a tested semi-rigid (Essix C+) clasped retainer; the conference version built a clasped Hawley retainer but tested only the soft one". In the Appendix: "reports results for the soft retainer only".

5. **minor. Type I value given with mixed precision.** Text at fault (M05): "about 75.7% for Type I (Fig. 7)".
   - Evidence: Fig. 7 is a bar chart, and 75.7% is the exact value printed in the conference version. "About" combined with a decimal mixes the two sources.
   - Fix: "about 76% (Fig. 7; 75.7% in [[4]](#ref-4))".

6. **minor. Body length.** From "## Verdict" to "## Appendix", including the tables, the body is 7,005 characters, just over the 7,000 limit (depending on how the gate counts).
   - Fix: trim one clause, for example the duplicated "(Appendix)" tags.

7. **minor. Retainer stability is stated as "considered" by the authors.** Text at fault: "The stability that motivates the retainer (§3) returns as a conclusion (§7)".
   - Evidence: §7 says "It is also considered to be more stable and robust", which is hedged.
   - Fix: "returns in §7 as 'considered to be more stable' without a test under head movement".

## Agreement with the published review of the BIODEVICES 2016 paper

The two reviews agree, and the counts reconcile:

- **M05 counts:** prior 25 = 17 earlier priors + 7 earlier concurrent + 1 conference version. The split matches as well: EMA 13+5 = 18, magnetometers outside the mouth 4+2 = 6, inside the mouth 1.
- **M13 counts:** prior 4 = 3 + the conference version. The 1 concurrent and 2 later studies here, plus the target itself, match the 4 later studies counted in the earlier review.
- **Verdicts:** the earlier review gave the sealed unit "ahead" as a first demonstration. This review correctly credits that to the conference version and gives the chapter's addition "standard". Both reviews give M05 "standard".
- **Today:** both name the chapter's about 85.5% as the best intraoral figure.
- **What the chapter adds:** the review confines its new analysis to the Type II retainer and Fig. 11; the rest repeats points that the chapter itself repeats.
- **Not carried over:** the earlier review flagged that the headset reads about 90.5% in the conference version and about 92.5% here. This review only asks about it in its questions.

## Checked and correct

- Quotes: "comparable to the external PMA version" (abstract), "close comparable" and "this degradation" (§6.2), "a major step towards creating a viable SSI" (§7).
- Paper values: 40 mAh (§4.2), about one hour (§4.4), 80 Hz (§4.3), 230 against 440 LSb/gauss and 80 against 100 Hz (Table 3), 29.5 against 30.5 mA (Table 1 against Table 3), the materials and fits of §4.5, the head-movement instruction in §5.1, and the fatigue and detaching magnets in §6.1.
- Arithmetic: a word error of about 14.5% against about 7.5% is about twice; a drop of about 4.5 points over a 7-point gap is about two thirds; 87 minus 75.7 is about 11 points.
- Citations: all six DOIs match their titles, venues, years and pages (Specom 55(1) 22-32; Interspeech 2014 1018-1022; BIODEVICES 108-116; Interspeech 2012 703-706; CHI '22; CCIS 690 22-38).
- Format: there is no M12 section, and the state-of-the-art cells are "–" except M05. The only listed words that appear are "wiki" (in the reference links) and "Read in full" (Appendix), and both follow the published format of the earlier review.

Count: 7 findings (2 major, 5 minor).
