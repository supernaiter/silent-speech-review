Evaluator: a language model separate from the writer

# Evaluation: non-contact-optical-decoding-of-multiple-cortical-language-and-auditory-response-states-in-werni

Target checked against the wiki source (papers/doi-10.21203-rs.3.rs-10789510-v1/source/sc_text.txt, Research Square v1, posted 2026-09-08). Prior/concurrent window: prior before 2026-03-08, concurrent 2026-03-08 to 2027-03-08. Ref [4] (posted 2026-03-26) is correctly [concurrent]; ref [5] (preprint 2026-01-30) is correctly prior. check_review.py on the work dir: 0 FAIL, 0 WARN, body 6,927 characters. All seven DOIs and arXiv:2506.02098 match title, venue and year (Crossref/arXiv). Quotes checked against the target: "an additional cohort" (Results), "distinct cortical processing states" (Discussion), "classification of cortical responses" and "cross-regional transfer extends from binary to multi-class decoding" (Abstract), "minute surface tilts associated with cerebral hemodynamics" (Methods, backscattered speckle section). All are verbatim. Also verified: 96.65 / 93.10 / 96.05, the 9 autoencoders against the 10 excluded-subject IDs in Table 1, 13 of 14 four-class participants, Yoo 21.35% (within-subject SVM, pseudo-randomized), Staib quote, Alsaleh 71.65 → 62.94, forehead AUC 0.19 [3] and 0.26 [4].

## Findings

1. **Major: the standing and the M08 `ahead` miss earlier remote multi-class and remote heard-sound decoders that the target itself cites.**
   Text at fault (Verdict): "the only earlier remote decoder separated two languages at 89% [[3]]". Also M08: "No earlier remote system separated three or more heard states (Appendix), so M08 is ahead as a first demonstration", and verdict.json `standing.at_publication: "first of its kind"`.
   Evidence:
   - Kalyuzhner et al., "Visual cortex speckle imaging for shape recognition", Sci. Rep. 15, 42690, doi:10.1038/s41598-025-26723-5. It was first published 2025-11-28 (Europe PMC PMC12663232), so it is prior. It is target ref [20]. It decodes rectangle, triangle, circle, multi-shape, mixed and white/black blank screens from laser speckle over striate cortex in eight participants, with leave-one-subject-out testing. Remote multi-class brain-state decoding therefore already existed. The paper's framing ("remains underexplored beyond binary decoding paradigms", Abstract; "the experiments were limited to binary classification", Introduction) leaves out its own ref [20], and the review repeats that framing.
   - Kalyuzhner et al., "Remote photonic detection of human senses using secondary speckle patterns", Sci. Rep. 12, 519 (2022), doi:10.1038/s41598-021-04558-0. It is target ref [18]. It is an earlier remote heard-sound decoder: hearing was stimulated "with a continuous constant-frequency noise", classified sense against no sense at 95% accuracy, and validated against EEG. So [3] is not "the only earlier remote decoder", even among heard-sound decoders. The Broca study [5] is also an earlier remote decoder.
   - Neither paper is in the M08 candidate list. The "speckle" keyword search found only same-group inner-speech entries.
   Fix:
   - Name both papers as priors. Narrow the standing to "first remote decoder of three or more heard-sound categories; remote multi-class decoding of seen shapes [Kalyuzhner 2025] and remote detection of heard noise [Kalyuzhner 2022] came first".
   - Either argue explicitly why heard-sound categories are a separate setting in which the step to multi-class is new, or downgrade M08 to `standard`. The output is the combination of two shown elements: multi-class heard categories (fNIRS/MEG) and multi-class remote speckle (vision).
   - Add the omitted ref [20] to "Where the claims outrun the evidence" as an overreach in the paper's "beyond binary" framing.
   - Update `standing.prior_best`, `standing.basis`, the M08 `note` and the Appendix population, which should add the same-group remote work outside the collection.

2. **Major: the M12 "undoes" argument leaves out the strongest non-cortical pathway, sound-driven scalp vibration, and rests instead on an unsupported lighting inference.**
   Text at fault (M12): "such clip-level differences separate 160 ms segments of different clips as well as a brain state would<!--calc-->". The Verdict sentence "this undoes the conclusion that the classes reflect language-related cortical processing" depends on it.
   Evidence:
   - The sensing principle is the group's own remote vibration microphone: target ref [30], Zalevsky et al. 2009, "Simultaneous remote extraction of multiple speech sources and heartbeats from secondary speckle patterns".
   - At 1000 fps the camera samples scalp vibration up to 500 Hz<!--calc-->.
   - The target does not report how the stimuli were delivered (loudspeaker or earphones) or at what level. A grep for headphone, earphone, loudspeaker or volume finds nothing.
   - Silence against sound, and music against speech, are the very classes where acoustic drive on the head differs.
   - The concurrent preprint [4] itself names "sound-pressure" artifacts as the alternative that the forehead control was meant to exclude: "indicating that the decoded signal is unlikely to arise from sound-pressure or movement-related artifacts" (Introduction). For the five-class data that control was not analysed.
   - The lighting/camera-gain argument comes from a threshold remark in [3]. It is an inference about this dataset, not a measurement. The `<!--calc-->` marker is misused here, because no arithmetic is involved.
   - Alsaleh [9] shows that a block design inflated EEG accuracy by about 9 points, not that it creates 96% from nothing. On its own it cannot carry an "undoes" claim.
   Fix:
   - Keep M12 `behind`. The rule is met: 6 of 7 interleave, 4 were read, and the best one [2] was read.
   - Restate the reason: the acoustic pathway is a named alternative that the group itself raised and that nothing in this dataset excludes. Clip-level optical drift is a second possible cause, worded as an inference ("could separate").
   - Drop the `<!--calc-->` on that sentence.
   - Add a question on stimulus delivery and level, and in "What the field needs next" ask for sound-only controls: a phantom or non-head target exposed to the same audio, and a laser-off run.

3. **Minor: the comparison with Yoo 2021 is called "not like-for-like" only on class order. The bigger differences are the unit of decision and the class sets, and the "75-point gap" is rhetorical.**
   Text: "The lead is itself a warning: a 75-point gap over hemodynamic decoding of similar categories".
   Evidence:
   - Yoo classifies one 10 s hemodynamic trial per decision, from 30 training and 6 test trials per fold. Its authors call the result "a little higher than the chance level".
   - The target scores overlapping 160 ms windows (stride 40 ms, Methods) taken from roughly 45 test clips per participant, about 9 per class (11,247 windows / 247 windows per 10 s clip<!--calc-->).
   - Only English, non-English and music are shared. Yoo has no silence class, and silence is likely the easiest class here.
   - Yoo's own predecessor, Hong & Santosa 2016, "Decoding four different sound-categories in the auditory cortex using functional near-infrared spectroscopy", Hearing Research 333:157-166, doi:10.1016/j.heares.2016.01.009, is a prior four-class fNIRS heard-sound decoder. It is missing from the population, so "3 of the 7 separate three or more categories" should be 4 of 8.
   Fix:
   - Name the decision unit and the effective number of independent test clips in the Verdict's like-for-like sentence.
   - Drop the gap phrasing, or state that the anchor result is near chance by its authors' own account.
   - Add Hong & Santosa 2016 to the population and update the counts.

4. **Minor: the class-order count is per decoder, not per experiment.**
   Text: "classes interleaved or randomized within each run in 6 of 7 earlier heard-sound decoders".
   Evidence: three of the seven priors (arXiv:2506.02098, arXiv:2602.18253 and the MEBM preprint) are speech-against-silence decoders on the same LibriBrain recordings. The Appendix admits this ("2 on the same audiobook recordings").
   Fix: report "4 of 5 distinct experiments (6 of 7 decoders)". The `behind` verdict is unaffected.

5. **Minor: the M08 repetition counts the four-class set as independent.**
   Text: "repeated over 13 participants (Table 1) and in a four-class set of 14 (96.05%, Fig. 7)". The same review says "13 of its 14 participants are the five-class participants (Table 3)".
   Fix: "repeated over 13 participants; the four-class set adds one participant (Subject 14)".

6. **Minor: the forehead wording is overstated, and one percentage is attributed to both AUCs.**
   Text: "The forehead control is cited, not measured: ... with AUC 0.19 [[3]] and 0.26 [[4]], which orders 81% of pairs correctly once labels are swapped".
   Evidence:
   - Methods says "Recordings were also acquired over the forehead (Fpz) as a control site". The site was recorded but not analysed for these classes.
   - 1 − 0.19 = 0.81, but 1 − 0.26 = 0.74<!--calc-->.
   Fix: "The forehead was recorded but analysed only for the earlier English-Swedish data ...; AUC 0.19 [3] and 0.26 [4] order 81% and 74% of pairs correctly once labels are swapped".

7. **Minor: an authors' caveat is presented as the review's finding.**
   Text: "The physiological origin was not measured, yet the Abstract reports 'classification of cortical responses'".
   Evidence: Discussion says "the physiological origins of the decoded signal were not directly measured".
   Fix: "The authors state that the physiological origin 'was not directly measured' (Discussion), yet the Abstract reports ...".

8. **Minor: the state-of-the-art lines and cells are not like-for-like.**
   - M03 line: "95.69% with 20 s per class [[4]]; here 96.65% and 93.10%". This sets binary, 40 ms, 20 s per class against five-class, 160 ms, 4 s or 2 s per class without naming the conditions.
   - M12 table cell: it gives Yoo's accuracy (a different sensor, class set and decision unit) for an evaluation-protocol slot.
   Fix: name the conditions in the M03 line, or drop the juxtaposition. Set the M12 cell to "–", or to a protocol description without an accuracy.

9. **Minor: the attribution to the Broca study is ambiguous.**
   Text: "As in the group's Broca's-area study [[5]], the paper shows that recordings of different classes differ, not that the difference is cortical."
   Evidence: this conclusion comes from the published review of [5], not from [5] itself, which claims a cortical origin.
   Consistency check: the published Broca review uses the same pattern. That review rates the inner-speech sensor `ahead` as a first demonstration, the encoder `standard` (filed there under M06, here under M03), and M12 `behind` on reversed forehead AUCs. The present review is consistent with it.
   Fix: "As with the group's Broca's-area study [5], where forehead recordings also ranked classes in reverse, the evidence shows ...".

10. **Minor: the "usual approach" population for heard-sound category decoding has no EEG study.**
    Text: "6 of 7 earlier decoders of heard-sound categories use MEG or fMRI and 1 uses fNIRS".
    Evidence: the counts reflect the collection's coverage. EEG classifiers of speech, music and silence, or of native against foreign language, are common outside it.
    Fix: word the sentence as "in this collection", or add an EEG search. Without one, the sensor-share sentence should not be presented as the field's default. The remote-sensing absence claim is unaffected, because EEG is a contact sensor.

Count: 10 findings (2 major, 8 minor).
