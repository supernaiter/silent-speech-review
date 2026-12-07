# Evaluator: a language model separate from the writer

Review evaluated: "Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network" (Petrosyan et al.; bioRxiv 10.1101/2022.06.07.495084, v1 posted 2022-06-09; J. Neural Eng. 19(6) 066016, 10.1088/1741-2552/aca1e1, online 2022-11-24). Date: 2026-12-07.

Checked against the bioRxiv v1 text and figures, the journal abstract, the named priors and state-of-the-art papers, the four reused topic tables and the published intracranial reviews. Counts: 4 major, 8 moderate, 4 minor (16 findings).

Confirmed as written: the prior window (before 2021-12; [concurrent] 2021-12 to 2022-12); the M05 count (10 of 24 prior subset decoders use a data-driven filter; the five design counts sum to 24); the M02 split (2 joint auxiliary losses, Makin 2020 and Brain2Char; 1 staged, Krishna 2019); the dating of Wilson 2020, Proix (bioRxiv 2021-01) and Kohler (arXiv 2021-11) as prior; BrainStratify 66.44 ± 3.65% (Table 3) and 11.33 channels (Table 2) with six seeds and 12 subjects; the Du-IN quotes on about 10 channels, 80% from one electrode, selected on the training set; the Maghsoudi quotes on held-out patching and a permutation null; Peterson's "similar or better" consonant accuracy; the target's 10,000 permutations with Benjamini-Hochberg control at 0.05 (Sec. 4.1), so the target did run a contamination test, and the review credits it; 58% with 3.7% chance (Sec. 4.3); the first 70% (about 40 min) for training and the last 20 min for testing (Sec. 3.4); the staged-versus-concurrent claim in the Conclusion with no value anywhere; "significantly better" for Fig. 12d and "significantly worse" for ResNet-18 (Sec. 4.4); Sec. 4.2 pointing to ref. 4 (Angrick et al. 2019, ECoG) for a multi-shaft sEEG comparison, where ref. 5 (Angrick et al. 2021) is the sEEG study; the undefined "acceptable" in "the first attempt" sentence (Sec. 1); every DOI in the reference list. The four reused topic tables keep every published key, candidate and earlier read entry unchanged and only add entries.

---

## 1. Major: headline numbers are from bioRxiv v1, but the header leads with the journal version

- **Location:** the title line (journal first), Verdict, the M05 state-of-the-art sentence (58%, "16 times"), the row's key result and summary.
- **Evidence:** the v1 abstract and Sec. 4.3 give 58% for Patient 1 (six sEEG channels) and 72% for Patient 2 (eight ECoG channels). The journal abstract says "We achieved on average 55% accuracy using only six channels of data recorded with a single minimally invasive sEEG electrode in the first patient and 70% accuracy using only eight channels of data recorded for a single ECoG strip in the second patient". The journal abstract also changes "Comparison to other architectures" to "Compared to other architectures". The review never says which version its numbers come from. The verification status covers section numbers only.
- **Fix:** label the version wherever a number appears, e.g. "58% (bioRxiv v1; 55% in the journal version)", in the Verdict, the M05 paragraph, the row's key result and the summary. If the 58% figure stays, recompute the chance multiple for both values (about 16 and 15 times; inference). Add one line to the JSON noting that the journal version reports 55% and 70%.

## 2. Major: "no spread" is contradicted by the paper's own figure

- **Location:** Verdict ("one test block and no spread"), verdict short and row summary ("with no spread"), M12 paragraph ("no seeds or spread"), the "Significantly" bullet ("no test or run count"), M12 table cell.
- **Evidence:** every bar in Fig. 12a–d has an error bar, and the abstract in both versions says "on average 58%" (journal: 55%). The paper never says what the error bars or the average summarise: runs, seeds, folds, words or bootstrap. No statistical test is named for "significantly" (Sec. 4.4). So spread is shown, but its source is not defined. The review's "no spread" overstates the gap.
- **Fix:** replace "no spread" with "error bars and an 'on average' value whose source (runs, seeds or resamples) is not stated, and no named test". Add a question for the authors: "What do the Fig. 12 error bars and the abstract's 'on average' summarise, and over how many runs?" Keep the point that there is one chronological test block per patient.

## 3. Major: the M12 usual approach uses a second cutoff, and "3 of 4" is conditioned on mentioning the confound

- **Location:** M12 usual approach, the M12 table row ("No test (of 20 prior to 2020)", matched 20 of n 20), Verdict ("as 3 of 4 recent priors did"), M12 slot note, Appendix M12 entry.
- **Evidence:** the review defines prior as before 2021-12 (Appendix opening), but the M12 table count stops at 2020-01. For 2020-01 to 2021-11, the denominator is only the 4 decoders that mention contamination (Wilson, Proix, Kohler, and Angrick 2021, which only mentions it). Intracranial overt-speech decoders from that window that do not mention the confound are left uncounted, including two the review cites itself: Makin et al. 2020 [2] and Brain2Char [3]. Across the stated prior window, the field had at least 24 decoders, and 3 of them tested contamination. So the usual approach at the target's time was no test. The target departs from it in the better direction. The table pairs "No test" with "standard" for a paper that ran the test and gives no reason. The Verdict's "3 of 4 recent priors" leaves out "naming it" and reads as field practice.
- **Fix:** use one window. For example: "Usual approach: no test; 3 of at least 24 prior intracranial overt-speech decoders tested contamination (pattern match), all from 2020-07 on." Then state the verdict reason: standard, because three priors (Wilson, Proix, Kohler) already ran such a test, so the ahead rule (none of the N) fails. In the Verdict write "as 3 recent priors did". Keep "3 of 4" only with "of those that mention the confound". Also correct the slots field and the appended M12 entry. "Standard" is defensible on these terms. "Ahead" is not, because the deciding priors had the design.

## 4. Major: the M06 count misses a cited prior that used input attribution on an intracranial speech decoder

- **Location:** M06 usual approach ("All 3 prior speech decoders whose trained model is interpreted use input attribution"), M06 table cell (3 of 3), Appendix M06 ("neural recordings 0"), the appended M06 target-time entry ("None of the 3 uses neural recordings").
- **Evidence:** Makin et al. 2020 [2] (first public 2020-03, ECoG), in its section "Anatomical contributions": "To determine what areas of the cortex contribute to decoding in the trained models, we compute the derivative of the encoder–decoder's loss function with respect to the electrode activities". This is input attribution on a trained neural speech decoder. It falls inside the M06 inclusion rule and inside the window.
- **Fix:** make the population at least 4: input attribution 4, neural recordings at least 1, citing [2]. Then say that gradient attribution on an ECoG speech decoder came before the target's weight-to-pattern transform. The verdict stays standard, and the reason gets stronger. Correct the table cell, the Appendix and the appended table entry. Published keys stay unchanged.

## 5. Moderate: the M02 state of the art is not a result on M02's own step, and its conditions are incomplete

- **Location:** M02 state of the art and the M02 table cell (Metzger et al. 2023, 25.5% WER).
- **Evidence:** the rules say a state-of-the-art line cites a result on the slot's own step and states the deciding conditions. Metzger's text decoder has no acoustic target, as the review itself says, so it is not a training-only acoustic-supervision result. Its 25.5% median WER is sentence decoding with an n-gram language model and beam search, from silently attempted speech by one participant with anarthria, in real time, with a 1,024-word vocabulary. The review leaves out the language model, the attempted-silent condition and the real-time condition, and puts the number in the table's state-of-the-art column as if it were the M02 yardstick. It is not like-for-like with a 27-class word classifier, and the table gives it no such caveat.
- **Fix:** either name the best later decoder that keeps a training-only acoustic target (from the reused M02 table, conditions stated), or set the M02 table's state of the art to "–" and keep Metzger in the prose as context: "the best later intracranial text decoder dropped acoustic targets: 25.5% median WER, one participant, attempted silent speech, n-gram LM, real time, 1,024 words".

## 6. Moderate: the Fig. 12b description is wrong, and the figure does not support the log-mel choice

- **Location:** M02 paragraph ("Fig. 12b compares log-mel only with LPC-type targets, not with direct classification").
- **Evidence:** Fig. 12b compares RC, PC, LAR, LSF, MFCC and LMSC. MFCC is a cepstral target, not an LPC type. On the plotted bars (approximate readings), Patient 2's reflection coefficients score about 0.82 against about 0.70 for LMSC. For Patient 1, LMSC, MFCC and RC lie within each other's error bars, and Sec. 4.4 says LMSC is highest only "for the first patient". The authors also say the differences in word accuracy across representations are "significantly less articulated" than in representation decoding (Sec. 4.4). Credit that caveat. The review's point about no direct-classification baseline stands.
- **Fix:** "Fig. 12b compares six acoustic targets (LPC-family, MFCC, log-mel), not direct classification; log-mel is not the best target for Patient 2 on the plotted values (inference)". Credit the authors' Sec. 4.4 remark.

## 7. Moderate: wrong group attribution, inconsistent with published reviews

- **Location:** M05 paragraph ("The group's predecessor selected from 119 contacts on 11 shafts").
- **Evidence:** Angrick et al. 2021 [9] comes from the Maastricht/Bremen group (Herff, Krusienski, Schultz), not from the target's group (Ossadtchi, Moscow). The published sEEG shaft-CNN review and the depth-electrode encoder-decoder review both call this line of work that group's own. The target names it only as earlier work it differs from (Sec. 1, ref. 5). Also, [9] selected features (contact-by-frequency features) by high-gamma correlation, not contacts. The published real-time review lists its sensors as "sEEG, 119 contacts".
- **Fix:** "Angrick et al. [9], the sEEG decoder the target contrasts itself with (Sec. 1), selected features from 119 contacts on 11 shafts by high-gamma correlation".

## 8. Moderate: M05 novelty wording with no Appendix support

- **Location:** M05 usual approach ("the departure is keeping one implant's contiguous contacts") and M05 paragraph ("what is new is the drill-hole constraint").
- **Evidence:** the Appendix gives no count of priors confined to one implant. Kellis et al. [10] kept five electrodes inside one micro-ECoG grid over face motor cortex. sEEG shafts, including those in [9], are always implanted through drill holes, so a drill hole alone is not new. Novelty wording must cite an Appendix count in the same sentence.
- **Fix:** drop "what is new". Write instead: "the target restricts decoding to one implant's contacts, as Kellis et al. did within one micro-ECoG grid [10]". Or add an Appendix count of priors decoding from a single shaft or strip.

## 9. Moderate: "carry no numbers" / "without values" for the compact network is inaccurate

- **Location:** Verdict ("the compact network (Abstract) carry no numbers"), M06 paragraph ("without values").
- **Evidence:** Fig. 12a plots ED-Net + LSTM against ResNet + LSTM and ResNet only, for both patients, with error bars. Approximate readings: Patient 1 about 0.58, 0.47 and 0.22; Patient 2 about 0.68, 0.42 and 0.27. What is missing is any architecture "recently featured in neural speech decoding literature" (Abstract) run on these data, and any named test for "significantly worse" (Sec. 4.4). The staged-training claim (Conclusion) does have no value anywhere, so that half of the sentence is correct.
- **Fix:** "the claim of matching published architectures (Abstract) rests on internal ResNet-18 variants plotted in Fig. 12a, with no published decoder run on these data and no named test".

## 10. Moderate: Fig. 12 contradicts the headline and the montage, and the review misses it

- **Location:** "Where the claims outrun the evidence"; Questions.
- **Evidence (figure readings, approximate):** the channel-group labels in Fig. 12d are 01-08 to 37-42 for Patient 1 (six groups covering 42 channels, in blocks of 8 then 6) and 01-06 to 25-30 for Patient 2 (five groups of 6, 30 channels). Sec. 2 gives Patient 1 five shafts of 6 contacts (30) and Patient 2 nine strips of 8 contacts (72). The labels look swapped and still do not match. The best Fig. 12d group reaches about 0.69 for Patient 1 (an 8-channel block), above the 58% headline from 6 channels, and about 0.59 for Patient 2, below the 72% headline. The causal bar for Patient 2 in Fig. 12a and 12c is about 0.68, also below 72%.
- **Fix:** add one bullet: "Fig. 12d's channel groups do not match the montage in Sec. 2, and its best-group accuracies (about 0.69 and 0.59, read from the figure) do not reproduce 58% and 72% (inference)". Add a question: "Which configuration and which run produced 58% and 72%?"

## 11. Moderate: the recording durations do not add up

- **Location:** Questions; the M12 paragraph on the test block.
- **Evidence:** the abstract says "one hour of data (from two sessions) in two patients", while Sec. 3.4 gives a training block of the first 70%, "approximately 40 minutes", and a 20-minute test segment, about 60 minutes in total. Patient 2 repeated the six sentences 65 times against 30 for Patient 1 (Sec. 2), so equal durations per patient are unlikely. One hour in total cannot hold 40 + 20 minutes per patient.
- **Fix:** add a question: "Was one hour recorded per patient or in total, and how long were each patient's training and test blocks given 30 versus 65 repetitions?"

## 12. Moderate: an overclaim on transfer to patients is missed, and the authors' own caveats are not credited

- **Location:** "Where the claims outrun the evidence"; the real-time bullet.
- **Evidence:** the Conclusion states that causal decoding "ensures that the observed accuracy will transfer to real patients with speech function deficits given the appropriate training tools for patients are developed". The data come from two presurgical epilepsy patients producing overt speech. The same Conclusion concedes that transfer "greatly depends on the specific medical case" and that clinical use "needs to be augmented with patient training procedures and a methodology to non-invasively determine implantation sites". Neither caveat is credited. Separately, the real-time bullet cites the best non-causal score (Fig. 12c) as if it were a weakness, but the authors report causal values as headlines and explain the non-causal advantage as expected (Sec. 4.4).
- **Fix:** add a bullet: "'ensures ... transfer to real patients with speech function deficits' (Conclusion) rests on overt speech from two epilepsy patients; the authors themselves say transfer depends on the medical case and needs patient training and non-invasive site selection (Conclusion)". In the real-time bullet, drop the Fig. 12c clause or credit the authors' explanation.

## 13. Minor: BrainStratify's channels are not chosen entirely without labels

- **Location:** M05 state of the art ("about 11 channels chosen without labels"), the slots state-of-the-art cell, the appended M05 state-of-the-art metric.
- **Evidence:** BrainStratify's coarse stage clusters channels without labels, but Sec. 4.3 adds: "After clustering channels, we select and combine these groups based on their performance in down-stream decoding tasks". The 11.33-channel average comes from Table 2, where this selection scores 57.79 ± 4.16% with a non-pretrained backbone. The 66.44% comes from Table 3 with the full model.
- **Fix:** "about 11 channels, grouped without labels and then chosen by downstream decoding performance".

## 14. Minor: the chance-multiple comparison is not like-for-like

- **Location:** M05 state of the art ("about 41 times 61-class chance against 16 times").
- **Evidence:** the two sides differ in class count (61 against 27), language, number of subjects (12 against 1), split (80/10/10 against one chronological block) and seeds. A ratio to chance does not remove these differences, and "(inference)" does not make the comparison sound. Under finding 1 the target's value is also version-dependent.
- **Fix:** remove the sentence. This also frees characters for the fixes above, since the body is at 6,924 of 7,000. Or state both protocols beside the ratio.

## 15. Minor: quote capitalisation and scope

- **Location:** first bullet of "Where the claims outrun the evidence".
- **Evidence:** the source reads "Overall our study is the first attempt to achieve acceptable individual words decoding accuracy from cortical activity sampled with the compact non-intracortical probes ..." (Sec. 1). The review starts the quote with a capital "The", and the cut drops the scope ("compact non-intracortical probes"), which is the authors' own limit on the claim.
- **Fix:** lower-case or bracket the initial letter, and include the scope words so the claim is quoted in full.

## 16. Minor: process wording in appended table entries and JSON

- **Location:** the appended M02 target-time note (how the 16 candidates were decided, naming titles), the appended M05 target-time note (studies added after a reading step), the appended M12 target-time note (a description of the search procedure), and the second open item in the verification status (how ref. 40's method is known).
- **Evidence:** these entries go public with the topic tables and the review JSON. Each describes the reviewer's process rather than the data, and two are close to banned wording.
- **Fix:** state outcomes as data, e.g. "16 candidates: 3 prior decoders meet the rule; 4 acoustic-articulatory inversion, 1 not a text or unit decoder, 9 first public after 2021-11 excluded". For ref. 40, write "Petrosyan et al. 2021 (target ref. 40) is the method source the target names (Sec. 4.3.1)".

---

## Verdicts per slot

- **M05 standard:** defensible. The mutual-information filter is the usual design (10 of 24). Fix the novelty wording (finding 8) and the group attribution (finding 7).
- **M02 standard:** defensible. The target uses the minority staged design, which already has a prior (Krishna 2019), and gives no evidence that staging helps. Fix the state of the art (finding 5) and the Fig. 12b description (finding 6).
- **M06 standard:** defensible, and stronger once Makin 2020 is counted (finding 4).
- **M12 standard:** defensible only with the reason stated. The usual approach at the target's time was no test, three priors had already run one, so "ahead" fails (finding 3). The single chronological test block is a real weakness, but this review has no M12 audit of split or repetition design, so "behind" cannot be stated without one.
- **No slot qualifies for ahead.** The study has one sEEG patient and one ECoG patient, each with a different montage, so the effect is not repeated across subjects in one setting.
