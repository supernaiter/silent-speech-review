# Evaluator: a language model separate from the writer

Target: Nakajima, Kashioka, Shikano, Campbell, ICASSP 2003, doi:10.1109/ICASSP.2003.1200069 (wiki pid doi-10.1109-icassp.2003.1200069; source/sc_text.txt and manifest checked; the text is the published 4-page ICASSP paper, sha256 matches extra.json).
Checked against: the target text; the wiki texts of naist-4824, eurasip2007-heracleous-tissue-conductive, asru2003-heracleous-iterative-mllr-nam, isca-heracleous04_interspeech, naist-4544, isca-tatara02_icslp, isca-nakajima03_eurospeech, isca-graciarena04_interspeech, doi-10.1093-ietisy-e89-d.1.1; Crossref records for all DOIs; the published review reviews/non-audible-murmur-nam-recognition in silent-speech-review; the four audits, slots.json, verdict.json, extra.json, refs.json.

Severity counts: critical 0, major 6, minor 12.

## Duplication and dating (overall assessment, no separate finding)

- The target is the first report of the system; the IEICE journal version (Japanese 2004-09, English 2006) repeats Table 1 rows A–C to rounding (journal Table 1: A 93.3/6.67, B 90.0/10.0, C 89.2/10.8) and adds a row D and a larger described training set. The two are distinct publications of one experiment plus an extension, so a separate review of the 2003 paper is legitimate; what it adds is the earlier cutoff (2002-10 instead of 2004-03/2004-09), which changes the dated counts for M03, M05 and M12, and the check of the 2003 paper's own claims (§6 "did not affect", §7 parity). Verdicts (all standard) agree with the published review. Contradictions with it are findings 2, 3 and 6.
- Eurospeech 2003 (isca-nakajima03_eurospeech, 2003-09) reproduces the ICASSP text near-verbatim, including "did not affect the NAM recognition rates" and the 2,100-file training set; merging it as one study is correct. Graciarena et al. IEEE SPL (Crossref 2003-03) is correctly [concurrent]; Manabe 2003-09 [concurrent]; ASRU 2003 (Dec), EUSIPCO 2004, Interspeech 2004 correctly [later]; Tatara 2002 (Crossref 2002-09-16) and Itoh 2001 (ASRU, Dec 2001) correctly prior.

## Findings

### 1. Major: the zero-prior claim for conducted-sensor recognition (M05, M12, Verdict) is left standing beside an unresolved 1986 multisensor recognizer
- Location: Verdict sentence 2 ("Before 2002-10 the audit finds no conducted-sensor recognizer"); M05 Usual approach; M12 Usual approach ("no conducted-sensor noise test precedes 2002-10"); slots M05 field and M12 note; Appendix ("[[6]] by its bibliographic record only, outside the counted population").
- Evidence: the review itself cites Roucos, Viswanathan, Henry, Schwartz, "Word recognition using multisensor speech input in high ambient noise", ICASSP '86 (Crossref confirms DOI 10.1109/ICASSP.1986.1169208, pp. 737-740). extra.json verification_status admits it "is cited from its Crossref record for its title and date only", and the M05 audit says "sensor sites not described in the audited texts". The M05 inclusion rule explicitly includes accelerometers. The same BBN group has two more early papers on the line: Viswanathan, Henry, Schwartz, Roucos, "Evaluation of multisensor speech input for speech recognition in high ambient noise", ICASSP '86 (doi:10.1109/ICASSP.1986.1169116) and Viswanathan, Karnofsky, Stevens, Alakel, "Multisensor speech input for enhanced immunity to acoustic background noise", ICASSP '84 (doi:10.1109/ICASSP.1984.1172546). That multisensor configuration is generally described as pairing a skin-mounted accelerometer with a noise-cancelling microphone (evaluator background knowledge; abstracts are elided on Crossref and Semantic Scholar, and none of these papers is in the wiki). If so, there were prior conducted-sensor recognizers and a prior conducted-sensor noise test. Excluding a cited prior from the population because its sensors were not checked turns an unread paper into an absence.
- Fix: obtain the ICASSP '86 Roucos text (IEEE Xplore) and settle the sensors. If a contact sensor is used: M05 prior becomes 1 (2 with Viswanathan 1986 if it is a separate recognizer study), M12 prior noise test 1; reword the Verdict to "the conducted-sensor recognizers before 2002-10 are a 1986 multisensor cockpit-noise line [6] ...", and drop "opens a line". If it cannot be obtained: drop "none ... before 2002-10" in all four places in favour of "none of the 82 ledger studies (pattern match, Appendix)" and delete "outside the counted population". Characters: replacing the M05 clause costs about zero; deleting "skin-picked murmur opens a line rather than improving one" saves about 60.

### 2. Major: M12 state of the art contradicts the M12 audit and the published review
- Location: M12 "**State of the art:**" line; table row M12; slots.json M12 sota.
- Evidence: the M12 audit `state_of_the_art` (and `tally_doi-10.1109-icassp.2003.1200069.state_of_the_art`) is arxiv-2501.01636, 2025, "whispered-phrase WER with noise physically present (train-platform noise up to about 80 dB(A)), one speaker, no adaptation", value 10 "% (mostly below)"; the published review of the journal version uses this same entry as M12 state of the art. This review instead gives the 2007 drop 83.7% → 53.3% at 60 dBA, an older and weaker result. State of the art is "the best work now" and does not depend on the target date, so the two reviews of the same experiment should agree. (The audit also mislabels the 2025 entry `timing: "prior"`; it is [later].)
- Fix: M12 State of the art: "whispered-phrase WER mostly below 10% with noise calibrated to 80 dB(A) at the ear; 15 fixed phrases, off-the-shelf recognizers, one speaker, 2025 [later] [n]". Keep the 2007 murmur drop in the body only as like-for-like murmur evidence (see finding 18), or drop it to stay under 7,000. Table cell: "WER mostly <10% at 80 dB(A), 15 whispered phrases, 2025 [n]". Correct the audit timing label to later.

### 3. Major: the M03 retraining-versus-MLLR comparison is not like-for-like and runs against the published review
- Location: M03 body, "88.62% after MLLR with 350 utterances [[8]], within 2.2 points of this paper's 90.83% from a sixth of the data (inference)".
- Evidence: ASRU 2003 §3.2: 88.62% comes from "Phonetic Tied Mixture (PTM) models with 3000 states" after 6 iterations; §3.1, with monophone initial models (the model type of the target), iterative MLLR with 200 utterances gives "the recognition accuracy was significantly increased to 71.09%". Both are on "72 NAM utterances, recorded under several conditions (quite, background music, TV-news)", i.e. the same 3 × 24 design as the target's Table 1. The published review concludes "retraining wins only against the same model type"; this review implies MLLR nearly matches retraining with a sixth of the data, which is true only across model types.
- Fix (about the same length): "On the same 72 test utterances [[8]], monophone MLLR with 200 utterances reached 71.09% and 3,000-state PTM MLLR with 350 reached 88.62%, against 90.83% here from 2,100 files: retraining wins against the same model type only (inference)."

### 4. Major: the Verdict's 93.33% vs 93.9% comparison mixes microphone, models and adaptation; the same-protocol stethoscopic figure is 88.9%
- Location: Verdict last sentence; M05 State of the art.
- Evidence: naist-4824 §2: initial models "speaker-independent, gender-independent, 3000-state Phonetic Tied Mixture (PTM) HMMs", NAM HMMs "trained using a combination of supervised 128-classes regression tree MLLR and MAP", iterated; "using a stethoscope microphone we achieved an 88.9% word accuracy and using a silicon NAM microphone we achieved a 93.9% word accuracy". The target used a stethoscopic microphone, male-speech monophones re-estimated on 2,100 files, and 24 quiet-room sentences (§4.5, §6, Table 1). The review names only "a sixth of the NAM data and twice the test sentences"; it omits the different microphone build and initial models, and that under the later protocol the same stethoscopic microphone scored 88.9%, 4.4 points below this paper's quiet result (inference).
- Fix (shorter): "The 93.33% in quiet sits between the group's later 350-utterance MLLR+MAP results for the stethoscopic (88.9%) and silicone (93.9%) microphones [[4]] [later], which used other initial models and test sentences (inference)." Saves about 30 characters.

### 5. Major: table usual-approach counts use all-years mention counts instead of design counts at the target's time
- Location: table row M12 "Noise present (44 of 123 mentions)"; row M05 "None before 2002-10 (0 of 82)"; slots.json M12 `field`, M05 `field`.
- Evidence: rules: "Judge 'usual approach' at the target's time ... never with all-years counts"; brief: table counts must be design counts with the denominator at the target's time. The M12 dated count is prior 0; 44 and 15 of 123 are all-years full-text mention counts (audit `count_note`: "full-text mention counts (upper bounds)"). The M05 "0 of 82" sets a prior count against an all-years denominator. The body already labels these correctly; the table cells do not.
- Fix: M12 field "None before 2002-10 (Appendix)" (or the corrected value after finding 1); M05 field "None before 2002-10 (Appendix)"; keep 44/15 of 123 only in the M12 body sentence and Appendix. Saves about 20 characters.

### 6. Major: banned wording in published JSON and process wording in the Verdict
- Location: extra.json and <slug>.json (topics.M05 usual_approach_published.note), M05 audit `usual_approach.note`: "2 described through citations (Graciarena 2003 IEEE SPL, Strand 2003 ASRU), not in the wiki." Verdict: "the audit finds"; "best audited murmur dictation result". M03 usual approach: "the one classified prior study"; Appendix M03: "[[2]] unclassified".
- Evidence: "not in the wiki" is on the banned list ("anywhere including JSON fields, audit notes"); the M05 audit is published to components/. "the audit finds", "audited", "classified/unclassified" narrate process in the review text.
- Fix: in all three JSON places replace ", not in the wiki." with "." (the clause "described through citations" already carries the meaning). Verdict: "Before 2002-10 the Appendix lists no conducted-sensor recognizer ..."; "below the best 20K murmur dictation result" (or the finding-4 rewrite). M03: "the only prior study with a stated method"; Appendix: "[[2]]: method not stated in the citing text". Net about -10 characters.

### 7. Minor: "3 rooms" is wrong
- Location: table row M12 "3 rooms, no level, no air baseline"; slots.json M12 choice.
- Evidence: target §6: "Test NO.l was in a quiet room. NO.2 was in a room with background music ... Test No. 3 was with the sound of TV news." The journal version §3.6 states condition C is "The same room as in A but with NHK television news turned on" (notes c2). The published review's "4 rooms" carries the same error.
- Fix: "3 conditions, no level, no air baseline".

### 8. Minor: missing DOIs and page data in references
- Location: References [[8]], [[9]], [[1]], [[3]], [[14]]; refs.json; .bib.
- Evidence (Crossref): ASRU 2003 Heracleous et al. has doi:10.1109/ASRU.2003.1318406 (pp. 73-76); Interspeech 2004 Heracleous et al. has doi:10.21437/Interspeech.2004-559 (pp. 1469-1472). The manifest DOI 10.21437/Interspeech.2004-427 does resolve to a different paper (Zhang, Takeda, Hansen, Maeno, "Audio-visual speaker localization for car navigation systems"), so dropping it was right, but the correct DOI exists. Graciarena 2004 doi:10.21437/Interspeech.2004-302 is correct (the wiki manifest's -319 is Delcroix et al., dereverberation). Roucos doi:10.1109/ICASSP.1986.1169208 and Itoh doi:10.1109/ASRU.2001.1034676 are correct. ICASSP 2003 pages are vol. V, pp. 708-711 (Crossref "V-708-11"); Tatara pp. 653-656 and Manabe pp. 2717-2720 are not given.
- Fix: add the two DOIs (keep the repository URLs as extra links if wanted); add "vol. V" and the missing pages in refs.json.

### 9. Minor: EURASIP 2007 first-public date
- Location: refs.json heracleous2007unvoiced first_public "2007-01"; body "2007".
- Evidence: Crossref issued date 2006-09-27 for doi:10.1155/2007/94068. Label [later] is unchanged.
- Fix: first_public "2006-09"; body years may stay 2007 (volume year) or read 2006.

### 10. Minor: the state-of-the-art method is MLLR+MAP, not MLLR
- Location: M03 State of the art "iterative MLLR with 350 utterances"; table M03 "93.9%, MLLR, 350 utterances, 2005".
- Evidence: naist-4824 §2: "The non-audible murmur HMMs were trained using a combination of supervised 128-classes regression tree MLLR and MAP adaptation methods", multi-iteration, from speaker-independent 3000-state PTM models.
- Fix: "iterative MLLR+MAP from 3,000-state PTM models, 350 utterances, 93.9%". About +25 characters; offset by finding 13.

### 11. Minor: the 88.9% stethoscopic figure is first reported in 2005, not 2007
- Location: M05 State of the art "[later] [[7]]".
- Evidence: naist-4824 (sOc-EUSAI 2005) §2.1 already states "using a stethoscope microphone we achieved an 88.9% word accuracy".
- Fix: cite [[4]] for 88.9% as well; drop [[7]] there (saves a few characters).

### 12. Minor: M04 whisper comparison mixes metrics and speaker conditions
- Location: M04 Usual approach ("74% recognition rate") and body ("The 19-point lead over whisper (inference)").
- Evidence: Tatara 2002 defines recognition performance as "word correct rate (% correct)" (Sec. 4); the target's 93.33 is word accuracy (its word correct is 93.61, Table 1). Tatara's whisper model is trained on "4,000 sentences ... from 80 speakers" and tested on 4 speakers, i.e. speaker-independent. The review notes the speaker difference but not the metric. The published review calls it "an undefined rate".
- Fix: "74% word correct, speaker-independent, 4 test speakers"; drop the "19-point lead" number (the sentence's point survives without it; saves about 25 characters).

### 13. Minor: M12 air-microphone comparison gives absolute change only and omits the more telling row
- Location: M12 body, "lost 2.7 points under TV news, 94.4% to 91.7% [later] [[11]], less than the 4.2 here (inference)".
- Evidence: naist-4544 Table 2 (columns Quiet, TV-news, Music): close-talking 94.4/91.7/91.9; NAM microphone with audible speech 93.8/93.2/92.9. In relative terms word error rises 48% (5.6 → 8.3) for close-talking versus 62% (6.67 → 10.83) here (inference), closer than the absolute gap suggests. The same table shows the NAM microphone losing only 0.6 points under TV news with audible speech, which is the evidence that the sensor rejects TV noise while murmur does not; the published review makes exactly this point.
- Fix: "The group's NAM microphone lost 0.6 points under TV news with audible speech and a close-talking microphone 2.7 (error +48% relative) [[11]] [later]; murmur here lost 4.2 (+62%) (inference)." Similar length.

### 14. Minor: Itoh 2001 counted as a whisper recognizer from its title
- Location: Verdict ("two air-microphone whisper recognizers [[2]], [[3]]"); M04 "2 of 2"; Appendix.
- Evidence: Tatara 2002 cites [5] only as the source of "the close-talking microphone whispered speech corpus described above[5]"; that Itoh 2001 is a recognizer rests on its title "Acoustic Analysis and Recognition of Whispered Speech". The M04 audit notes "task scale not stated there". With Itoh unclassified for M03, the M03 "usual approach" is one study.
- Fix: Appendix M04: "[[2]] recognizer by its title; task and method not stated in the citing text". M03 Usual approach: "the only prior study with a stated method" (see finding 6).

### 15. Minor: one "Where the claims outrun the evidence" bullet is not about this paper
- Location: last bullet, "The [later] journal version gives 10.8% TV-news error [[12]], matching 10.83% here: no new evidence."
- Evidence: the bullet reports on a later paper, not a claim of the target; "no new evidence" is unclear. The duplication issue (rows A–C repeated with a larger described training set) belongs to the published journal review.
- Fix: delete the bullet (saves about 110 characters) and keep [[12]] in the Appendix sentence on versions ("The target, its Eurospeech 2003 report [[13]] and the journal version [[12]] report one experiment; the journal adds row D.").

### 16. Minor: two questions are answered by the authors' own text or later version
- Location: Questions 2 and 4; M11 choice "test sentences unnamed"; "Where the claims outrun" bullet 4.
- Evidence: the journal version §3.6: "For evaluation, the 24 article sentences from Mainichi Newspaper were separately recorded" (notes c3). For the parotid position the target itself says "Consonant speech sounds were hardly recognized at all" (§4.3), and the journal states other sites gave no numerically evaluable rate (published review, §3.3).
- Fix: Question 2: "Are the 24 test sentences (Mainichi newspaper sentences in the journal version) absent from the training text?"; Question 4: "What word accuracy did the parotid position give, beyond 'hardly recognized'?" Or drop Question 4 (saves about 45 characters).

### 17. Minor: credit the paper's own description of the noise level
- Location: M12 body "Levels are not stated (§6)"; Question 1.
- Evidence: §6: "background music at the volume which we usually enjoy (a Bach Concert for Violin and Orchestra)". No dB value is given, but a qualitative level is.
- Fix: "Levels are given only as 'the volume which we usually enjoy' (§6)." About +35 characters; offset by finding 15.

### 18. Minor: conditions missing from the 83.7% → 53.3% line (if it is kept)
- Location: M12 State of the art (or body after finding 2).
- Evidence: EURASIP §3.2: silicone NAM microphone, "For adaptation 100 clean utterances were used", one female speaker, 24 utterances per noise and level, 53.3% and 66.9% are averages over four noise types ("on average"). The target: stethoscopic microphone, one male speaker, 2,100 files, no level.
- Fix: add "silicone microphone, 100 adaptation utterances, average of four noise types" or drop the line.

## Process checks (no finding)
- Quotes: "did not affect" and "Did not affect the NAM recognition rates" match §6 exactly; Table 1 values 93.33/90.00/89.17, Err 6.67/10.00/10.83, S.Err 50.00, Sum 90.83 match; relative error rises 50% and 62% are correct.
- ASRU "-0.81%" is word recognition accuracy ("using the initial clean PTM models is -0.81 %"), so a negative value is valid; 88.62% after 350 utterances confirmed.
- Interspeech 2004 90.3% / 89.7% confirmed (710 adaptation utterances, 24 test utterances; conditions not stated in the review, acceptable).
- Tatara 74%, 27%, 4,000 sentences, 80 speakers, 20,000 words, 4 test speakers confirmed.
- "neither cited" is correct: the target's four references are Matsuda et al. 2000 (whispered-vowel formants), the HTK Book, Suzuki 1999 (microphones) and Kawahara et al. 2000 (JDTK); none is a recognizer prior.
- No Japanese characters in the review, JSON, bib or slots; one full-width comma in a quote already in the published M12 table (nasovoce entry), not introduced here.
- Net character effect of the fixes above is about -150, so the body stays under 7,000.
