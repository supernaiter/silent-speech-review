Evaluator: a language model separate from the writer

# Evaluation: Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing (doi-10.5220-0005824501080116)

Sources checked: target PDF and text (wiki papers/doi-10.5220-0005824501080116/source, first page: BIOSTEC 2016 Vol. 1 BIODEVICES, pp. 108-116), Fig. 6 and Fig. 7 rendered from the PDF; extended chapter (doi-10.1007-978-3-319-54717-6) text and Fig. 9 rendered; Gonzalez 2014, Hofe 2013 (Interspeech), Birkholz 2012, Stone 2016, SilentSpeller (wiki texts); Crossref for every DOI; web search for Bai et al. 2015 and earlier wireless intraoral speech devices; Google Patents for US9424842.

Points the caller asked about, summarised:
- M13 "ahead, first demonstration": holds. No earlier peer-reviewed report was found of recognition from a device whose sensors, processing, battery and radio all sit in the mouth. The three prior intraoral-sensor decoders (Wrench 2000, Uraga 2006, Birkholz 2012) are read through cables or external equipment: Birkholz 2012 §2 bends the circuit around the incisors and processes the data on a laptop. SilentSpeller (2022) uses a ribbon cable to a module outside the mouth (§8.1.1). Bai et al. 2015 is described by the target only as a space-budget and timing-design study (§3.1, §3.3), and the target calls itself the "preliminary evaluation". Nothing suggests Bai 2015 reported recognition. Wireless intraoral sensing before this paper was for non-speech uses only (Park 2012, Tang 2006, Lontis 2010). See findings 3 and 4 for wording fixes.
- "Below the best": the label is right, but the prior best named is not the best (finding 1).
- Bar-chart readings: ~90.5 (target Fig. 6), ~85.5 and ~92.5 (chapter Fig. 9) all match the rendered figures, and the review writes "about" every time. verdict.json `basis` says "read from the bar chart". This point is fine.
- EPG 2000/2006 and EOPG 2012 precedents: real and correctly described. Wrench & Richmond 2000 feed EPG principal components to the recogniser. Uraga & Hain 2006 use 62 binary EPG contacts with EMA and EGG. Birkholz 2012 reports 69.1% vowel recognition with combined contact and optical sensors (Table 1). The DOIs resolve to the right titles.
- Attribution of the ~15-point drop: mostly worded as the reviewer's position. One sentence needs to credit the authors' own four causes (finding 2).

## Findings

1. **Major. The standing names the wrong prior best.** Text at fault (Verdict, sentence 1; verdict.json `standing.prior_best`; `short`): "below the best comparable result, 75.7% word accuracy on connected digits for one speaker against about 90.5% for the group's own headset (Fig. 6)".
   Evidence: Gonzalez et al. 2014 [6], which the review lists as read in full, states (Sec. 1) that Hofe et al. 2013b (Speech Communication 55(1):22-32) reached "95.90 %" word accuracy with PMA on connected digits, against 96.30% for audio. That is the same group, the same task class, one speaker, speaker-dependent HMMs, word accuracy, published before 2015-08. It sits in the target's own reference list, and the Appendix names it ("Hofe 2013 (journal)"). It is about 5 points<!--calc--> above the Fig. 6 headset value and about 20 points<!--calc--> above the target's 75.7%. The headset bar is the closer match (same speaker and protocol as the paper presents it), but it is not the best prior result.
   Fix: keep "below the best". Name Hofe et al. 2013b, 95.9% word accuracy on connected digits (one speaker, earlier PMA prototype; reported in [6] Sec. 1), as the best prior. Give the Fig. 6 headset (~90.5%) as the matched internal comparison. Update `standing.prior_best`, `basis` and `short` to match, and add Hofe 2013b as a reference (Speech Communication 55(1):22-32, 2013, doi:10.1016/j.specom.2012.02.001; check the DOI before use).

2. **Minor. The authors' own causes for the drop are not credited.** Text at fault (M05): "so the 15% loss (§4.4) cannot be assigned to placement alone." Similar wording appears in the Verdict: "The headset comparison is confounded: ..."
   Evidence: §4.4 already lists four possible causes and says "Further work is required to understand the significance of each of these possible causes". The four are restricted tongue movement, the speaker's inexperience with the new device, non-articulatory movement artifacts, and non-linear near-field effects. The authors never attribute the drop to placement alone. What the review adds is the hardware differences from Table 2 (sensitivity 440 to 230 LSb/gauss, 100 to 80 Hz, no cancellation channels). As written, the sentence can read as correcting a claim the authors did not make.
   Fix: "The authors list four possible causes (§4.4). Table 2 adds three more that the paper does not discuss: halved sensitivity, 80 instead of 100 Hz, and no cancellation channels. The drop therefore cannot be assigned to the sensor position."

3. **Minor. The SilentSpeller contrast misses its in-mouth prototype.** Text at fault (Verdict): "a first demonstration that the cabled SilentSpeller palate still did not match in 2022". In M13 the review says SilentSpeller's authors "name a fully enclosed system as future work (§8.1.1)".
   Evidence: SilentSpeller §8.1.1 says "Our latest prototype (Figure 15) suggests it is possible to enclose the entire system ... While our current in-mouth prototype uses Bluetooth Low Energy". An in-mouth prototype existed, but no recognition results are reported with it. The contrast still holds, but "did not match" overstates it.
   Fix: "... that SilentSpeller (2022) reported only with a cabled palate; its sealed in-mouth prototype has no recognition results (§8.1.1) [3]."

4. **Minor. The basis for M13 novelty is left as "unclassified".** Text at fault (Appendix): "Bai et al. 2015 (the intraoral design study cited in §3.1 and §3.3) is not in the collection and unclassified".
   Evidence: this same-group paper on the same device is the most direct threat to "first demonstration". The target describes it only as the source of the palatal space estimate (§3.1) and the operational and timing diagrams (§3.3), and presents its own recognition test as the "preliminary evaluation". A search found no recognition result attributed to Bai 2015. Separately, a design concept for a palate-mounted wireless tongue sensor that feeds a speech recogniser appears in Liu & Chen, US 2016/0027441 A1 (Taiwan priority 2014-07, published 2016-01, concurrent). It reports no results, so the target keeps the first demonstration, but not first design.
   Fix: classify Bai 2015 in the M13 topic ("design study; no recognition reported, per target §3.1, §3.3"). Optionally add one clause in M13: "a concurrent patent describes the concept without results". Keep "ahead, as a first demonstration".

5. **Minor. The review says the headset data have no stated origin, but verdict.json assigns one.** Text at fault (verdict.json `standing.prior_best`): "about 90.5% word accuracy with the group's external headset on the same task (target Fig. 6; headset of [@cheah2015user])". The review body says: "The headset data of Fig. 6 and Fig. 7 have no stated sessions or date".
   Evidence: §4.4 does not say whether the Fig. 6 headset bars come from Cheah 2015 or from new recordings (notes.json question 1). The chapter's Fig. 9 also shows the "previous external version" at about 92.5%, not about 90.5%, with no new headset hardware described. This supports the review's point, and the review could use it.
   Fix: drop "headset of [@cheah2015user]" from `prior_best`. In "Where the claims outrun the evidence", add: "the same external headset appears at about 90.5% here and about 92.5% in the extended version [2], without an explanation".

6. **Minor. The stability caveat is not credited to the authors.** Text at fault: "The stability and signal-to-noise claims (§5, §4.5) are untested".
   Evidence: the abstract says the design "is expected to improve the stability and robustness". §5 says "It is considered to be more stable", and its future-work list item 4 asks for "a background cancellation mechanism for movement-induced interference". The authors frame stability as an expectation. The untested signal-to-noise claim (§4.5 "a higher signal-to-noise ratio (SNR) was obtained") is a fair finding.
   Fix: "Stability is offered as an expectation (abstract; §5) and has no test. The higher signal-to-noise ratio is stated as obtained (§4.5) but given no value."

7. **Minor. The JSON row says "Not stated" for facts the paper states.** Text at fault (row.json `en`): "speaker": "Not stated", "session": "Not stated", "mode": "Not stated", with empty "task", "vocabulary" and "key_result".
   Evidence: §4.1 and §4.2 give one male native English speaker, two sessions of 308 utterances each, overt read speech, an 11-word TIDigits vocabulary, and 75.7% word accuracy (abstract).
   Fix: fill these fields from §4.1, §4.2 and the abstract.

8. **Minor. The body length is at the cap.** The body from Verdict to Appendix is 6,959 characters with citation links collapsed (7,150 raw). That is within 7,000 but at the cap, which review-format rule 11 warns against. The fixes above add text.
   Fix: cut to make room. Candidates: the M05 "Usual approach" breakdown (13/4 is repeated in the Appendix) and the M13 "Usual approach" list, which repeats M05's precedent paragraph.

Other checks passed:
- Every target number matches the paper: 75.7%, 99% audio, 15%/17% degradation, 40 mAh, about one hour active, 16.5 h estimated, 16-25× smaller magnets, 440/230 LSb/gauss, 100/80 Hz, 29.5 vs 30.5 mA, 59.7 and 36.7 mm3 vs 70×55×25 mm3.
- The venue is right; the wiki manifest's "BIOSIGNALS" is wrong.
- Prior/concurrent/later windows are right (BIOSTEC 2016, February; chapter 2017 [later]; SilentSpeller 2022 [later]; Stone 2016, September [later]).
- `<!--calc-->` markers are present on the 15→7 point figures.
- No pipeline vocabulary before the Appendix; "wiki" appears only in reference link labels.
- The 13-component table uses "–" for state-of-the-art cells outside the same task.
- All nine DOIs match their titles, venues and years on Crossref.

Count: 8 findings (1 major, 7 minor).
