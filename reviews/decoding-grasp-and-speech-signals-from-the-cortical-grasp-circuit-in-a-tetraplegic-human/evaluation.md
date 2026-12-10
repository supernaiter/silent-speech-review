# Evaluator: a language model separate from the writer

Date: 2026-12-10. Review: decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human (Wandelt et al., Neuron 2022).
Inputs checked: the review .md, verdict.json, slots.json, plan.json, extra.json, row.json, refs.json, .bib, claims.md, notes.json, both audits (slug-suffixed keys), the target source text, and the source texts of the named works. Fig. 4C was inspected as an image of the journal figure. Crossref and the bioRxiv API were queried for the bibliographic data.

Totals: 2 high, 6 medium, 11 low.

## Confirmed correct (no action)

- DOI 10.1016/j.neuron.2022.03.009 resolves to this paper: Neuron 110(11):1777-1787.e3, seven authors as listed. bioRxiv 10.1101/2021.10.29.466528 v1 is dated 2021-11-01, is the only version, and links to the Neuron DOI. The first-public date of 2021-11 is correct.
- Labels: Moses 2021 (NEJM, online 2021-07-15) is [concurrent]. Willett 2023 is [later]. Wandelt 2024 is [later] (medRxiv 2022-11-05, outside the window that closes 2022-05). Proix (bioRxiv 2021-01-26) is prior. Wilson 2020 (online 2020-11-11) is prior. The window arithmetic (prior before 2021-05, concurrent 2021-05 to 2022-05) is right.
- Fig. 4C matches the bar heights: SMG Spoken Grasps is about 90%, Spoken Colors about 76%, Motor Imagery about 63%, each marked *** against the shuffle null. Calling these "about" is right for values read from a figure. The empirical shuffle line sits near 17%, so "chance 20%" is the analytic value, which is fine with its calc mark.
- Stavisky 2019: "Word decoding accuracies were 83.5% for T5 (11 classes, chance was 9.1%)" is quoted correctly. Willett 2023's "50 words with 94% accuracy" is correct. Wandelt 2024's "79% and 23%" online and chance 12.5% are correct.
- The Wandelt 2024 sentence "Recently, ref. 16 showed that electrode grids over SMG contributed to vocalized speech decoding" does refer to Makin et al. 2020: CR16 in the article XML is Makin, Moses, Chang, Nat. Neurosci. 2020. Makin's own text never names SMG, so attributing the point to the 2024 paper is the right choice.
- Every quoted target sentence was found verbatim: "speech decoding has not previously been demonstrated in SMG", "candidate implant site for BMI speech and grasping applications", "SMG and PMv achieved similar highly-significant decoding performances", and "modestly increased decoding accuracy" (Wilson). The target text contains no mention of audio, microphones, sound, hearing or auditory feedback, so that absence claim holds.
- Mechanical checks:
  - The standing comes first, with numbers.
  - `short` has no slot codes.
  - No pipeline vocabulary or internal tag names appear before the Appendix.
  - "single run" does not appear.
  - No Japanese and no model names appear in the md or in any JSON, including notes.json and the slug keys of the audits.
  - `matched` is null for every slot without an audit of its own.
  - The body is 6,911 characters with [n] citations, table included, which is inside the 2,500–7,000 limit.
- Counterexample hunt before 2021-05 found no decoder of speech content from single- or multi-unit microelectrodes in SMG or other posterior parietal cortex. Every pre-2021-05 intracortical speech decoder found is frontal or temporal (Guenther, Brumberg, Matthews, Ibayashi, Tankus, Stavisky, Wilson). The closest parietal work is an encoding study, not a decoder (see H1). The open risk comes from macro depth contacts (see H2).

## Findings

### H1 (high): a deciding same-group prior is missing from the target's own reference list
- **Location:** M05 section ("the nearest non-classical sites, dorsal premotor [10] and the hand knob [2], are frontal"); Appendix ("its other references (parietal motor imagery ...) decode no speech"; "Same-author prior: Kellis et al. 2010").
- **Evidence:** The target cites Zhang, Aflalo et al., "Partially Mixed Selectivity in Human Posterior Parietal Association Cortex", Neuron 95:697–708 (2017), doi:10.1016/j.neuron.2017.06.040 (PMC5572762). That paper recorded single neurons from Utah arrays in human AIP (posterior parietal cortex) while the participant spoke "left" or "right". It reports speech-tuned units, for example "Example E codes for when N.S. spoke 'left.'", and "A smaller proportion of neurons were tuned more weakly to speech acts". Its classifier (Fig. 8) covers only the eight movement conditions, so it decodes no speech. It shares the senior author (Andersen) with the target, and the target's Introduction ("found PPC activation during reading action words and during vocalized speech") most likely cites it. The paper is absent from the collection, and the Appendix files it under "parietal motor imagery".
- **Fix:**
  - Name Zhang et al. 2017 as a prior from the same group, through the target's citation.
  - Say that it shows parietal single neurons tuned to spoken words without classifying them. The `ahead` then rests on classifying words and on SMG rather than AIP.
  - Rewrite the "nearest non-classical sites ... are frontal" sentence, because at single-neuron level the nearest prior is parietal.
  - Add the paper to the Appendix list of same-group priors. `ahead` under rule (c) survives, bounded to "classification of spoken words".

### H2 (high): the absence claim says "penetrating electrodes", which is not established for the depth-electrode priors
- **Location:** Verdict sentence 2; M05 Usual approach; Appendix design counts (sEEG 1; type not stated 2; surface grids 29).
- **Evidence:**
  - sEEG shafts are penetrating electrodes. The one sEEG prior, Angrick 2021, says only "Electrodes were predominantly implanted in the left frontal and lateral areas, except for the purple and red electrode shafts in the temporal region (Fig. 5b–d)", and the review never checks or names its shaft sites.
  - Proix 2022 (prior) says "Recordings included grid, depth and strip electrode arrays", yet it is counted as surface grids.
  - The two priors of unstated type (most likely Angrick 2020 and Sheth 2019, both Interspeech) are counted against the claim without any check of their sites.
  - The Verdict says "single neurons" while the absence claim says "penetrating electrodes", so the two use different boundaries.
- **Fix:** Restate the claim on the boundary the evidence supports: "none of the 7 earlier decoders that read microelectrodes (single or multi-unit activity) records from SMG or other posterior parietal cortex (Appendix)". In the Appendix, list the sEEG and depth contacts (Angrick 2021, Proix 2022) and the 2 of unstated type separately, as macro contacts that were not checked for site. Alternatively, check Angrick 2021 Fig. 5 and the depth sites in Proix and state the result.

### M1 (medium): the M12 counts do not add up and include one misclassified prior and unclassified priors
- **Location:** M12 Usual approach ("27 ... neither; 2 test contamination [9], [11] and 11 decode ..."); slots.json M12; Appendix M12.
- **Evidence:**
  - The text implies 27 + 2 + 11 = 40 of 39. Proix is in both groups (audit: "either control 12"), but the text never says so.
  - P19 Martin 2017 EPFL thesis No. 7740 is titled "Understanding and Decoding Imagined Speech using Electrocorticographic Recordings in Humans" and mentions "imagined" 334 times. The audit nonetheless counts it under "neither", although it decodes imagined speech. Either it is the same experiments as Martin 2014/2016 and should be merged (population 38), or it belongs under "condition without vocal output" (26 / 13).
  - The audit basis is "keyword matches ... over the 31 prior texts". The 6 priors without source text that are not otherwise classified (Tankus 2012, Bouchard 2014, Conant 2018, Mugler 2018, Salari 2018, Salari 2019) therefore fall into "neither" by default, and no unclassified count is given.
- **Fix:**
  - Write "12 of 39 have either control (2 test contamination, 11 decode a condition without voice; Proix does both)".
  - Reclassify or merge the Martin thesis and update 27/12 everywhere: text, slots note, extra.json and the audit slug key.
  - In the Appendix, state "6 of the 27 classified without source text".

### M2 (medium): the standing JSON contradicts itself, and the Verdict's "first" is not tied to the Appendix
- **Location:** verdict.json `standing`; Verdict sentence 1.
- **Evidence:** `task` is "offline closed-set classification of spoken words from intracortical arrays", but Stavisky 2019 already did that task (83.5% over 11 classes), so `at_publication: "first of its kind"` does not fit the stated task. A chance-corrected comparison is possible: (0.90 − 0.20)/0.80 ≈ 0.875 against (0.835 − 0.091)/0.909 ≈ 0.818 (evaluator's arithmetic). Sentence 1 also says "was the first to classify ..." without "(Appendix)", which SKILL.md requires in the same sentence.
- **Fix:** Either narrow `task` to "... from SMG or other posterior parietal single neurons" and keep "first of its kind", or keep the task and use "level with the best" with the chance-corrected comparison marked `<!--calc-->`. Add "(Appendix)" to sentence 1.

### M3 (medium): the M12 section does not name the conclusion it undoes, and the 2024 follow-up is framed wrongly
- **Location:** M12 section; Verdict sentence 3; Verdict sentence 1 ("SMG arrays decode internal speech at 79% online").
- **Evidence:**
  - The M12 section never names a conclusion of the paper; only the Verdict does.
  - The auditory-feedback alternative ("decoding may reflect hearing the word") does not undo the paper's Results claim "corroborate SMG's involvement during language processing", because hearing one's own word is also language processing. What it undoes is reading the result as a production or intention signal usable when there is no voice.
  - "Unsupported for users who cannot speak until the later internal-speech study [4]" misstates [4]. Its participants are tetraplegic and can speak. It shows decoding without vocal output; it does not show decoding in people who cannot speak.
  - The Verdict gives only 79% and drops participant 2's 23%.
- **Fix:**
  - In the M12 section, name the conclusion undone: the Conclusion's implant-site proposal for speech BMIs, insofar as it needs an intended-speech signal without sound.
  - Rephrase as "unsupported for decoding without vocal output until [4] (internal speech in participants who can speak, 79% and 23% online, chance 12.5%)".
  - Give both numbers in the Verdict.

### M4 (medium): "the site, not the array type, carries the result" ignores unit count, and "no better than shuffled" overstates the paper
- **Location:** M05 section; M12 section ("the null PMv and S1 arrays argue against a pickup common to all arrays").
- **Evidence:**
  - Units per session were "55 +/− 17 for SMG, 12 +/− 9 for PMv, and 119 +/− 48 for S1" (STAR Methods; notes t8).
  - The authors themselves flag PMv's limited neuron count (§Results; t31).
  - Only S1 is a control matched or exceeding SMG in unit count. PMv's null is confounded by having about a fifth of SMG's units.
  - In Fig. 4C, PMv Spoken Grasps is about 26% against a shuffle line of about 17%. The paper says "not able to significantly decode", which is weaker than "no better than shuffled labels".
- **Fix:** Rest the site argument on S1 (119 ± 48 units, null) and give PMv's unit count as a caveat the authors state themselves. Replace "no better than shuffled labels" with "not significantly above the shuffle null (Fig. 4C)".

### M5 (medium): M05 `ahead` is legitimate only as a narrow first demonstration, and the narrower boundary is not justified
- **Location:** M05 verdict line ("ahead, by design and as a first demonstration"); Appendix M05 inclusion rule ("a surface grid over SMG counts as surface ECoG").
- **Evidence:**
  - rules.txt: "published reviews count precedents from any signal when deciding novelty — follow that, or justify a narrower boundary explicitly". Across signals, SMG had already contributed to speech decoding (Makin 2020 via [4]).
  - By design, the novelty is therefore SMG or parietal decoding at single-unit resolution, not the site. That is legitimate as rule (c), a capability first shown at single-neuron level, but the Appendix states the boundary without justifying it.
  - Repetition (five session days per task, Table 1; two disjoint five-word sets) satisfies the single-participant rule. Each session holds only 8 trials per class with leave-one-out, so the repetition is modest. It is worth one clause, not a change of verdict.
- **Fix:** Add one sentence in the Appendix justifying the resolution boundary: single units are the claim the authors make, and surface grids average across gyri. Drop "by design", or say what the design is: microelectrode arrays in SMG.

### M6 (medium): the published row's `en` fields are wrong
- **Location:** `<slug>.row.json` / `<slug>.json` `en`: "speaker": "Not stated", "session": "Not stated", "mode": "Not stated"; "task", "vocabulary" and "key_result" are empty.
- **Evidence:** The paper states one participant (t3), five sessions per speech task (Table 1; t9), and overt vocalization once per trial (t13). The vocabularies are five grasp names and five colours (t66).
- **Fix:** Fill them, for example speaker "one participant (tetraplegic, can speak)"; session "within-session leave-one-out, 5 sessions per speech task"; mode "overt (vocalized)"; vocabulary "5 grasp names; 5 colours"; key_result "SMG about 90% / 76% (Fig. 4C), PMv and S1 not significant".

### L1 (low): claim-table rows that do not support their claims
- **Location:** claims.md rows 2, 5, 7, 13 and 18, plus missing rows.
- **Evidence:**
  - Row 18: the quote "PMv had a limited number of neurons ..." does not contain 90% or 65%. The source sentence does: "higher for the neuron dropping curve (90%) than for individual session days (65%, Figure 2A)".
  - Row 7: Leuthardt [10] is a surface microgrid, yet it is mapped as context inside a sentence about penetrating electrodes.
  - Row 2: the absence part of the claim is mapped to Table 1 and Fig. 4C instead of the M05 audit.
  - Row 5: quote c2 lacks "one participant with ALS" and "offline".
  - Row 13: the same quote appears twice.
  - Missing rows: there is none for the "five sorted units" versus "three-unit" claim in "Where the claims outrun the evidence" and in the Questions.
- **Fix:**
  - Use the full t31 sentence.
  - Map row 2 to the M05 audit (prior_tally, design counts).
  - Add a row for the unit-threshold claim (t56).
  - Extend c2, or drop "ALS / offline" from the text.

### L2 (low): the absence search misses parietal synonyms
- **Location:** Appendix M05, keyword search ("supramarginal, posterior parietal or inferior parietal").
- **Evidence:** The search omits "SMG", "PPC", "intraparietal", "AIP", "angular gyrus" and "Brodmann area 40". An AIP study such as H1 would not match.
- **Fix:** Rerun with the synonyms, or bound the sentence to the terms that were searched.

### L3 (low): the known-item recall is circular
- **Location:** Appendix M05 ("Known-item recall 1.0 (4 of 4 decoders the target cites)").
- **Evidence:** The candidate set is keyword matches "plus the target's references". The seeds are the target's references, so recall is 1.0 by construction.
- **Fix:** Compute recall on the keyword-match candidates alone, or say that the seeds were added directly.

### L4 (low): the standing uses journal-version numbers (unverified)
- **Location:** Verdict sentence 1; verdict.json; extra.json verification_status.
- **Evidence:** writer_lessons requires the numbers of the first public version. The values come from the journal Fig. 4C. The bioRxiv v1 abstract gives no values, and the evaluator could not open the v1 full text because bioRxiv blocked access.
- **Fix:** Confirm Fig. 4C in v1, or write "(journal Fig. 4C)".

### L5 (low): Tankus 2012 is listed both as lacking source text and as read
- **Location:** The audit population marks P06 Tankus 2012 `source_text: false`. The Appendix counts it among the 8 without text ("31 with source text") and also lists [8] under "Read".
- **Fix:** Make the two consistent. The collection holds the PDF and an alternative text.

### L6 (low): the M12 state of the art in the section and the table disagree, and the control boundary omits listening controls
- **Location:** M12 section (state of the art = Wandelt 2024); table M12 state of the art "–"; M12 inclusion rule.
- **Evidence:**
  - The section and the table name different states of the art.
  - Stavisky 2019 [2], a prior, compares speaking with hearing the auditory prompt: "4.03 times higher after the go cue compared to after the audio prompt". That is the auditory control the review asks the authors about, but the topic boundary leaves it out.
- **Fix:** Align the table and the section. Either widen the design to include listening controls, or say that the boundary excludes them and name Stavisky's comparison.

### L7 (low): banned wording in audit JSON values
- **Location:** The M05 audit slug keys contain "folders" (`inclusion_rule_<slug>`: "904 folders"; key `decision_counts_folders`).
- **Fix:** Use "records".

### L8 (low): plan.json uses a non-standard class key
- **Location:** `<slug>.plan.json` uses "unchanged" where SKILL.md step 2 uses the class "inherited".
- **Fix:** Rename the key, naming the lineage.

### L9 (low): the Stavisky comparison hides the silence class
- **Location:** Verdict; M05 section ("83.5% over 11 classes").
- **Evidence:** The 11 classes are 10 words plus silence (Stavisky 2019 methods).
- **Fix:** Write "10 words and silence (11 classes, chance 9.1%)".

### L10 (low): the keyword-search date bound does not match the prior window
- **Location:** Appendix M05 ("140 dated before 2022").
- **Evidence:** Prior means first public before 2021-05.
- **Fix:** Report the hits before 2021-05, or explain why the cut is 2022.

### L11 (low): rendering and wording details
- **Location and fix:**
  - The table's "Usual approach (count)" cells render as "Surface ECoG grids (of 39) (29)" and "Overt speech without control (of 39) (27)". Put the denominator in the note or field so the cell reads "(29 of 39)".
  - "each above 1,000 label shuffles": write "each above the 99.9th percentile of a 1,000-shuffle null".
  - `short` gives "about 90% over five spoken words", which is the grasp-name set only. Write "about 90% and 76% over two five-word sets".

## Top findings
1. H1: the same-group prior Zhang et al. 2017 (human AIP single neurons tuned to spoken words, cited by the target) is missing. The "nearest sites are frontal" sentence is wrong, and the `ahead` must be bounded to classifying words.
2. H2: the Verdict's absence claim uses "penetrating electrodes", but sEEG (Angrick 2021) and depth contacts (Proix 2022) were never checked for site. Restate on microelectrodes and single units (7 priors, none parietal).
3. M1: the M12 counts are 27 + 2 + 11 = 40 of 39 with an overlap left unstated. The Martin 2017 imagined-speech thesis is misclassified as "neither", and 6 priors without source text default to "neither".
4. M3: the M12 section does not name the conclusion it undoes, and it misframes Wandelt 2024 as evidence for users who cannot speak.
5. M2: the standing JSON's task contradicts "first of its kind", because Stavisky 2019 already did intracortical word classification.
