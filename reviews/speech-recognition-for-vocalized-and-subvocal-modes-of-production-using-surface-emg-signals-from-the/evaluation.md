# Evaluator: a language model separate from the writer

Target: Meltzner et al., Interspeech 2008 (doi:10.21437/Interspeech.2008-661). Version check: wiki source text of isca-meltzner08-subvocal is the 4-page Interspeech paper (pp. 2667-2670, DOI on p. 1). It matches the target.

Severity counts: High 4, Medium 6, Low 8 (18 findings).

Body budget: 6,996 of 7,000 characters. Each fix below says what to cut. Net change across all fixes is about zero or negative.

---

## H1. M05 and M06: two "unresolved" priors are stated in the NTRS copies the review already uses

- **Location:** M05 usual approach ("6 of 9 priors with a stated count, range 3 to 7, 3 unresolved"); M06 usual approach ("7 of 10 priors"); Appendix M05 and M06 counts; slots.json M05 n=9 and M06 n=10; extra.json population counts; audits M05 and M06 (ntrs-20050242013 and ntrs-20030018896 marked "unresolved").
- **Evidence:**
  - Betts and Jorgensen 2005 (NASA TM, NTRS 20050242013) has this in its abstract: "A single channel of EMG data was used". The same abstract says "The signal processing core consisted of an activity detector, a feature extractor, and a neural network classifier."
  - The M12 audit takes that study's split ("random 70/30 split of four pooled sessions") from the same document. Its channel count and recognizer were therefore available to the writer.
  - Jorgensen et al. 2003 (NTRS 20030018896, Sec. B) recorded "two pairs of self-adhesive AG/AG-Cl electrodes". Recognition was evaluated on "signals from only one electrode pair". The recognizer was a neural network, which the review already records.
- **Fix:**
  - Resolve Betts to 1 channel and a neural network. Resolve Jorgensen 2003 to 2 channels recorded and 1 evaluated.
  - M05 becomes "6 of 11 with a stated count, range 1 to 7, 1 unresolved". M06 becomes "HMM 7 of 11; neural network 3".
  - Update slots.json (M05 n=11, M06 n=11), the extra.json counts and both audits.
  - Text change is about +0 characters: replace "6 of 9 priors with a stated count, range 3 to 7, 3 unresolved" with "6 of 11 with a stated count, range 1 to 7, 1 unresolved".
  - See H2 before you finalise these numbers.

## H2. One Karlsruhe recording is counted four times in M04, M05 and M12

- **Location:** M04 (vocalized only 6), M05 (6 channels 4), M12 (one speaker 5; within one recording 8). This affects the body, Appendix, slots.json and extra.json.
- **Evidence:**
  - Jou et al. ICASSP 2006, Jou et al. Interspeech 2006 and Jou et al. ICASSP 2007 each report data "collected from one male speaker in one recording session". In each, the speaker read 10 turns of the same 38 + 12 sentences with six channels.
  - Wand et al. 2007 (Sec. 2.1) says: "we report results collected with the same data set that we used in [3]".
  - The rules say to dedupe multiple reports of the same experiment. The four papers do differ in front end, so counting them separately is right for M06. M04 is the production mode, M05 is the sensor array and M12 is speakers and session. For those three slots, the four papers are one recording.
  - After deduping (together with H1): M05 has 1 ch 1, 2→1 ch 1, 3 ch 2, 5 ch 1, 6 ch 1, 7 ch 2. "Six or seven channels" becomes 3 of 8 resolved, which is not a majority. M12 becomes one speaker 2 and within-recording or pooled 5, out of 9 recordings. M04 becomes vocalized only 3.
- **Fix:**
  - For M04, M05 and M12, count recordings rather than papers. State this once in the Appendix setting line, for example: "M04, M05 and M12 count recordings; the four Karlsruhe single-speaker reports share one".
  - Reword the M05 usual approach to something like: "Three to seven channels, no count in a majority (3 of 8 recordings use six or seven; Appendix)".
  - Update slots.json "field", n and matched for M04, M05 and M12.
  - Verdicts stay standard. Pay for the new words by deleting "(vocalized 6, silent 4, mental rehearsal 1; Appendix)" in M04, which the Appendix already holds (about −55 characters).

## H3. Priors in the target's own citation chain are missing and unnamed

- **Location:** Appendix "Setting and window" ("12 unique studies ... none unclassified"); all four topics.
- **Evidence:**
  - Betts and Jorgensen 2005 is target reference [2], and the review used its NTRS copy. Its related-work section describes:
    - Sugie et al. (three channels, 50 Japanese monosyllables, three subjects, vowel discrimination);
    - Morse and O'Brien (four channels, two subjects, ten digits, maximum likelihood);
    - Morse et al. 1991 (neural network);
    - Chan et al. 2002 (evidence-theory fusion of acoustic and EMG recognizers).
  - Scheme, Hudgins and Parker, "Myoelectric signal classification for phoneme-based speech recognition", IEEE TBME 54(4), 2007, is first public before 2008-03. Both later papers the review read cite it: Sridhar ref. [7] and Raugas ref. [4].
  - The published Maier-Hein review names "Sugie and Tsunoda 1985; Morse et al. 1991 ... and Kumar et al. 2004" as sEMG decoders outside the ledger. This review does not, so the two published reviews are inconsistent.
  - The target's ref. [1] is Chan et al., "Myo-electric signals to augment speech recognition", Med. Biol. Eng. Comput. 39(4):500-504, July 2001, doi:10.1007/BF02345373. That paper is the source of the 93%, five-channel, two-subject result the target cites. The review lists only the EMBS HMM paper as "Chan et al. 2001 [3]". The HMM paper itself compares against "a linear discriminant analysis classifier that was used in a pervious study". It does not say how the two papers relate.
- **Fix:**
  - Add one sentence to the Appendix setting line. Draft: "Outside the ledger and unresolved: Sugie et al. 1985, Morse and O'Brien 1986, Morse et al. 1991 and Chan et al. 2002 (as Betts and Jorgensen describe them), Kumar et al. 2004, and Scheme et al. 2007 (cited by [[4]](#ref-4), [[5]](#ref-5)); Chan et al. 2001 (MBEC, target ref. [1]) is merged with [[3]](#ref-3) as the same two-speaker data."
  - Only state the Chan merge if the MBEC paper is checked. Otherwise count it as its own design: 5 channels, LDA, 2 speakers, first public 2001-07.
  - Using Betts's descriptions resolves Sugie (3 ch) and Morse (4 ch) for M05, which further weakens "six or seven" (see H2).
  - About +330 characters. Cut the Appendix duplication in H2 and the "Known-item recall" clauses if the format allows. Otherwise cut M04's sentence "None of the 12 priors records three modes in the same speakers (Appendix)." because the usual-approach line already implies it (−79).

## H4. M12's usual-approach count of 7 joins two conditions that only 3 priors meet together

- **Location:** M12 usual approach. The Appendix says "Usual design: two or more speakers tested within their own recordings, 7 of 12". Also the table "(confirmed 7)", slots.json M12 field "Several speakers, within recordings" with matched=7, and the extra.json design string.
- **Evidence:**
  - Seven priors have two or more speakers: Chan, Jorgensen 2003, Manabe 2003, Manabe and Zhang, Jorgensen and Binsted, Maier-Hein and Walliczek.
  - Of those, Maier-Hein holds out a session. Session handling is unresolved for Manabe and Zhang, Jorgensen and Binsted, and Walliczek.
  - Only Chan 2001, Jorgensen 2003 and Manabe 2003 meet both conditions: several speakers and a within-recording or pooled split. That is 3 of 12.
- **Fix:**
  - Set the slot field to "Two or more speakers" with matched=7, n=12. Keep the session count as a separate clause, as the body already does.
  - Alternatively, keep the joined field and set matched=3.
  - Table cell: "Two or more speakers (confirmed 7)". This is about −6 characters.

---

## M1. "Fails for mouthed digits" overstates the claim check

- **Location:** Verdict ("The claim that 92.1% and 86.7% ... fails for mouthed digits"); claims bullet 1; verdict.json "position".
- **Evidence:**
  - The authors' claim is about the 65-word rates, "These recognition rates" (Sec. 5). No prior has a comparable mouthed vocabulary.
  - On digits, 96.7% against the cited 97% is a gap smaller than one of the 180 test digits (9 speakers × 20). The target has 6 errors; 97% would mean 5.4.
  - Maier-Hein's 97.3% comes from within-session tests with 30 training tokens per word and 1,600 test samples per speaker (Sec. 4, Table 1). The target trained on 4 tokens per word, so the protocols differ.
  - The digit figures do not refute the claim. They show it is unsupported.
- **Fix:**
  - Verdict draft (about −10 characters): "The claim that 92.1% and 86.7% "exceed those reported in the previous literature" (Sec. 5) is unsupported: no prior tests a mouthed vocabulary of this size, and mouthed digits, 96.7%, match the 97% the authors cite for Maier-Hein and colleagues (Sec. 1)."
  - Change verdict.json to match.

## M2. Raugas et al. state the split identity, so it is not inference

- **Location:** M12 body ("so the means are session-mixed (inference)"); M06 state of the art; extra.json open_items[1] ("The identity of the corpus in Raugas et al. 2010 with the target corpus rests on matching ...").
- **Evidence:** Raugas et al. 2010, Sec. 4: "The results reported in this work are significantly better than those reported in [5] (we use identical training and test sets)." In that paper, [5] is the target. Sec. 1 defines those sets as "instances 1 and 3 from each of two recording sessions" for training and "instance 2 for each word across both sessions" for testing.
- **Fix:**
  - In M12, replace "Sridhar et al., citing the target for the data, train on instances 1 and 3 of two sessions and test on instance 2 of each [[4]](#ref-4), so the means are session-mixed (inference)." with "Raugas et al. use the target's own training and test sets: instances 1 and 3 of both sessions train, instance 2 of each tests [[5]](#ref-5)." That is about −40 characters.
  - Delete open_items[1], or rewrite it as resolved, and add the quote to claims.md.

## M3. Raugas describes the held-out-session setup in two conflicting ways

- **Location:** Verdict ("a held-out session there drops mouthed accuracy from 80.77% to 38.85%"); M12 state of the art and body.
- **Evidence:**
  - Raugas Sec. 1: "For session independent experiments, the training set comprised all three utterances from the first session, and instances 1 and 3 from the second session." Under that description, the second session is not held out.
  - Raugas Sec. 4: "training using word instances for one session and testing them on a different session".
  - The 38.85% also comes from Raugas's MFCC SVM (Table 2), not from the target's HMM.
- **Fix:** Add a short qualifier where 38.85% first appears, for example "(MFCC SVM; held-out session as described in its Sec. 4)", about +50 characters. Pay for it with the M2 cut.

## M4. M12's state of the art differs between the table and slots.json on one side and the body and extra.json on the other

- **Location:** In the 13-component table, M12 shows "[[5]](#ref-5) (2010): 38.85%, held-out session". slots.json M12 "sota" shows the same. The M12 body and extra.json M12 state_of_the_art give Inoue 95.3%.
- **Evidence:**
  - 38.85% is a weak result on the target's corpus, not a state of the art.
  - The M12 state-of-the-art line also leaves out the deciding conditions: 64 words, eight speakers, EEG plus EMG, and pooled multi-subject pretraining. The rules require these. M04 gives them, but M12 does not.
- **Fix:**
  - Table and slots.json: "[[6]](#ref-6) (2025): 95.3%, held-out sessions".
  - M12 state of the art: "95.3% on 64 silent words, eight speakers, held-out sessions, EEG plus EMG [[6]](#ref-6) [later] (2025); on this corpus ...". About +45 characters.

## M5. Two Jorgensen studies with the same method are put in different production modes

- **Location:** M04 usual approach ("mental rehearsal 1"); Appendix M04 counts. The audit labels Jorgensen and Binsted 2005 "mental rehearsal, as the target describes it" and Jorgensen 2003 "sub-auditory (silent)".
- **Evidence:**
  - Jorgensen et al. 2003 (NTRS copy, Sec. I) describe subauditory speech as "speech like when a person silently reads or talks to themselves", while "the tongue and throat muscles still respond slightly".
  - Jorgensen and Binsted 2005 is the same group with the same paradigm. It is "mental rehearsal" only in the target's account, and the review has not read it.
  - The published review does not show the qualifier.
- **Fix:** Either put both in the same class, or write "mental rehearsal 1, as the target describes it". Pay for the added words with the cut proposed in H2.

## M6. Process notes and banned wording in published JSON and the Appendix

- **Location and evidence:**
  - extra.json and <slug>.json, verification_status.quotes: "108 notes quotes found in their source texts; 10 entries without a checkable quote (unstated items)". This is a process note.
  - verification_status.gates: "check_review, verify_quotes and audit_tally at 0 FAIL". This names tools.
  - open_items[0]: "are classified from the target introduction only". This is the banned "classified only from" phrasing.
  - Review Appendix: "Manabe and Zhang 2004 and Jorgensen and Binsted 2005 are classified from the target's own statements (Sec. 1)" and "(IJCNN, NTRS copy)". These are process notes.
  - refs.json "meta_source": "crossref", if refs.json is published.
- **Fix:**
  - verification_status.quotes: "All quotes match their sources".
  - Drop the "gates" key, or give it a neutral value.
  - open_items[0]: "Manabe and Zhang 2004 and Jorgensen and Binsted 2005 are known only through the target's description; session handling unresolved".
  - Appendix (saves about 60 characters): "Jorgensen et al. 2003 (IJCNN)" and "Manabe and Zhang 2004 and Jorgensen and Binsted 2005 as the target describes them (Sec. 1)".

---

## L1. "The word HMM is that of [3]" overstates how close the target's HMM is to Chan's

- **Location:** Verdict; verdict.json "the word HMM with single Gaussians is that of Chan et al."
- **Evidence:** The target (Sec. 2.3) uses "Left-to-right word models [11] with eight emitting states" in HTK 3.4. Chan (Sec. II) used "a six state, left-right HMM, with single mixture observation Gaussian densities".
- **Fix:** "follows [[3]](#ref-3)" (−1 character).

## L2. The rehearsal null result is said to rest on training tokens, not on the authors' evidence

- **Location:** Verdict ("The mental-rehearsal null result rests on half the training tokens and no stated chance level"); verdict.json.
- **Evidence:** The authors base the null on flat sEMG signals (Sec. 3.2, Fig. 3) and on a respiration check (Sec. 4). The 2-against-4 training tokens and the missing chance level are real weaknesses, but the result does not rest on them.
- **Fix:** "is reported with half the training tokens and no stated chance level" (+3 characters).

## L3. Sridhar's 79.7% and 80.6% need their conditions

- **Location:** M05 body; M06 body.
- **Evidence:**
  - Both figures are for the mouthed condition only (Table 2: "The results are shown only for mouthed condition").
  - The five-sensor subsets are chosen per subject, with sensors 1 and 2 fixed.
  - The abstract gives 79.6% for all 11 sensors; Sec. 6 gives 79.7%.
  - Sridhar's HMM is a 10-state Byblos model with Gaussian mixtures, segmented by user triggers.
- **Fix:** Add "mouthed" in M05: "five sensors per speaker chosen by mutual information gave 80.6% mouthed against 79.7% for all 11" (+15 characters).

## L4. The same-group search is incomplete

- **Location:** Appendix "Same-group priors".
- **Evidence:**
  - The search names six of the eight authors and leaves out Sroka and Chen.
  - Heaton co-authored an sEMG-controlled electrolarynx (Goldstein, Heaton, Kobler, Stanley, Hillman, IEEE TBME 51(2), 2004). It uses neck-strap EMG for voice on/off. It is a same-group sEMG speech-production design but not a recognizer, so it should be named and excluded with that reason.
- **Fix:** "no sEMG speech recognizer by any author ...; Heaton's EMG-controlled electrolarynx (2004) is not a recognizer" (about +60 characters). Pay for it from the M6 cut.

## L5. Absence claims in M05, M06 and M12 have no full-text step

- **Location:** The M05, M06 and M12 audits (fulltext_pattern null, no recall sample); verdict.json M05 ("the 11-site array is the largest of its time").
- **Evidence:**
  - The rules require the full-text step for absence claims.
  - The M04 full-text pattern does not cover "mouthed", "mentally rehearsed" or "imagined" wording, so "three modes 0" is checked only within the population.
- **Fix:**
  - Run full-text patterns for channel counts, rehearsal or imagined modes, and held-out sessions.
  - Alternatively, scope the claim: in verdict.json, write "the largest among the 12 priors".

## L6. The two session drops are given on different scales

- **Location:** M12 body ("fell from 97.3% to 76.2% ... the drop is 51.9% relative (inference)").
- **Evidence:** Maier-Hein's drop is 21.1 points (21.7% relative). The corpus drop is 41.9 points (51.9% relative). The protocols also differ: 30 training tokens within one non-audible session against an SVM on two sessions.
- **Fix:** Give both drops on one scale: "21.1 points [[2]](#ref-2); on this corpus 41.9 points". This saves characters.

## L7. M05 state of the art: "level with" suggests the numbers are like for like

- **Location:** M05 state of the art ("level with 96.7% on mouthed digits here").
- **Evidence:** Tang et al. pool four subjects and split samples randomly 80/20 (Sec. III). The target tests each speaker separately on held-back repetitions.
- **Fix:** Delete ", level with 96.7% on mouthed digits here" (−42 characters). This pays for other fixes.

## L8. Comparisons on the same corpus do not mention that segmentation differs

- **Location:** M06 body ("7.0 points and unexplained (inference)"); M06 state of the art (95.13%).
- **Evidence:** Sridhar segments with "user generated triggers as the markers" (Sec. 2). Raugas derives segment marks from "user clicks" and adds energy-based activity detection (Sec. 2). The target segments with its own EMG detector (Sec. 2.2.2).
- **Fix:** Replace "unexplained (inference)" with "confounded by segmentation (inference)" (+5 characters).

---

## Checked and found correct

- **Quotes:** every quote in claims.md is in its source text after whitespace and hyphenation normalization. This includes the Maier-Hein, Chan, Sridhar, Raugas, Walliczek, Jou, Inoue and Tang quotes.
- **DOIs:** all 15 resolve. Crossref metadata (title, authors, pages) matches refs 1, 2, 3 (and the MEMB 2002 version), 5, 6, 8, 9, 10, 11, 12, 13, 14 and 15. Refs 4 (Sridhar) and 7 (HICSS) resolve through doi.org to the right pages.
- **Lee 2008:** first public in March 2008 (TBME 55(3); PubMed entry 2008-03-13). The [concurrent] label is correct at the window edge.
- **M04:**
  - Maier-Hein recorded audible and non-audible digits from the same three speakers. Each audible session was paired with a non-audible one, with electrodes unmoved.
  - Audible models on non-audible data averaged 73.8%.
  - Mental rehearsal had 3 tokens, split 2 for training and 1 for test, against 4 for training in the other modes.
  - Chance is 1/65 = 1.54%.
- **M05:** Maier-Hein's Table 1 shows that 5, 6 and 7 electrodes do not differ significantly. Sridhar reports 80.6% with 5 sensors against 79.7% with 11. Tang reports 96%, 10 words, 4 textile channels, 4 subjects, random 80/20 split.
- **M06:** Chan used six-state single-Gaussian HMMs. Raugas reports 95.13% fused and 80.77% MFCC SVM on the same split.
- **M12:**
  - Raugas Table 2 gives 80.77% against 38.85%. 51.9% relative is correct.
  - Maier-Hein gives 97.3% against 76.2%.
  - Inoue reports 95.3%, 64 words, eight healthy speakers, sessions 19-20 as test, EEG plus EMG.
- **Claims arithmetic:**
  - Vocalized digits: three subjects at 95.0% is 3 errors out of 20 each, and the 98.3% mean equals 3/180 errors. The paper's "two errors" is wrong.
  - Subject 9: 90.8 − 70.8 = 20.0. The summed per-subject loss is 48.5, net of Subject 8's −6.2, and 20/48.5 = 41%.
  - Mean loss is 5.4 points. Word error rises from 7.9% to 13.3%.
- **108 words, 68%:** this matches Jou et al., Interspeech 2006 ("word error rate improves from 86.8% to 32.0%", 108-word decoding vocabulary). Jou et al., ICASSP 2006 contains neither number. Note that 68% is 100 minus WER, not a word accuracy.
- **Body text:** no Japanese, model names, "ledger", "full text", "checksum" or "Crossref" outside the reference link labels. The "[wiki: ...]" labels follow the published format.
