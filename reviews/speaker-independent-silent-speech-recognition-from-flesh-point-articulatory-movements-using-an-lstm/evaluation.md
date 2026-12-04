# Evaluator: a language model separate from the writer

Target: Kim, Cao, Mau, Wang, IEEE/ACM TASLP 25(12), 2017, doi:10.1109/TASLP.2017.2758999 (PMC6154510 author manuscript; the wiki file is the target article, not another version).
Files checked: review .md, .json, row.json, slots.json, verdict.json, plan.json, refs.json, extra.json, the four .audit.json files, notes.json, claims.md, compact.md; target text; the source texts of Wang & Hahm 2015, Kim et al. 2017 (deep CCA), Petridis et al. 2017, Stafylakis & Tzimiropoulos 2017, Cao et al. 2022, Meltzner et al. 2017, Maier-Hein et al. 2005, Wand & Schultz 2011, Wang et al. 2016 (ALS), Deng et al. 2014; Denby et al. 2011 (ICPhS PDF); Crossref for every DOI.

Severity counts: High 3, Medium 7, Low 10 (20 findings).

## Verified without change

- Dating. Crossref deposit 2017-11-23, print issue 2017-12; an IEEE early-access posting in 2017-10 would shift the window by one month but moves nothing: Petridis et al. (arXiv 2017-01, ICASSP 2017-03) and Stafylakis & Tzimiropoulos (arXiv 1703.04105, 2017-03) stay prior; Kim et al. deep CCA (Interspeech 2017-08) and Meltzner et al. (TASLP 25(12)) stay [concurrent]; no concurrent work is used as a prior.
- Wang & Hahm 2015: Procrustes + fMLLR with DNN-HMM best, 56.3% monophone and 47.5% triphone PER, five talkers, scaling dropped after preliminary tests (Sec. 2.1, Sec. 4). Correct.
- i-vector DNN: 51.7% (footnote 4, Procrustes+fMLLR, RBM pretraining) to 50.1% (Table III mean) = 1.6 points, 3.1% relative. Correct.
- Table II: scaling alone 89.5% vs baseline 73.2% (triphone SI-GMM). Correct.
- Table III: BLSTM < LSTM for all 12 speakers (54.3<58.9 ... 36.1<42.2); means 47.5 and 40.2. Correct.
- Table IV 23.6% bigram WER; Table V 55.2% bigram WER; Sec. IV-D 56.0% PER. Correct.
- Cao et al. 2022: 53.71% SI PER (CTM, Table 2) on 8 Haskins speakers; 84.76% SI PER for the TEP speaker (Fig. 2a), 20 test sentences, greedy CTC without LM. Values correct (see M3 for labelling).
- Kim et al. 2017: test perplexities 10.0 (bigram) and 3.2 (trigram) (Sec. 3.2). Values correct (see L2 for wording).
- Denby et al. 2011: one speaker with total laryngectomy (1998, TES), 60-phrase phrasebook, DTW against the speaker's own training pass, 50 of 60. Correct.
- M12 "35 read": each of the 35 has a participant-passage quote in read_fulltext (from the published table); the target itself is not in the 36. Verified, but see H2.
- No Japanese/Chinese, no model names, no "unscreened/inherited/redrawn/triaged/not read/hits checked/left unclassified/without a folder/reference-list residue/audited" in any file. The "outside the index/wiki" family is present (H1).

## Findings

### H1 (High) Banned process wording "outside the index / outside the wiki" in published text and JSON
- Location: review .md M12 Usual approach ("Outside the index, Denby et al. ran ..."); Appendix M03 ("Same group outside the index: Hahm and Wang 2015"), M06 ("Outside the index, cited by the target: [23] ..."), M12 ("Outside the index, cited by the target and read: [11] ..."); `<slug>.json` and extra.json `usual_approach_at_target_time.design` ("one earlier laryngectomy test outside the index") and `open_items` ("Denby et al. 2011 (ICPhS) lies outside the index; its laryngectomy test is described from the conference text"); audits: `outside_the_index` keys in M03, M06-articulatory and M12; M12 audit excluded entry "Cao et al. SLPAT 2016 ...: outside the wiki; ..."; M12 audit verdict "(0 of 36 in the index; ...)"; the same strings propagate to compact.md and claims.md and would be appended to the published M12/M03/M06 tables.
- Evidence: grep of the work dir; caller's banned list ("not in the wiki/outside the wiki/outside the index").
- Fix: describe the work, not the corpus. E.g. M12: "Denby et al. tested one laryngectomee with a speaker-dependent DTW phrasebook, 50 of 60 phrases [11]." Appendix: "Also cited by the target: [11] (read), [23], Hahm and Wang 2015." Rename the JSON key `outside_the_index` to e.g. `cited_by_target`, rewrite the design/open_items/verdict strings without "index/wiki", and drop "described from the conference text". Regenerate compact.md and claims.md.

### H2 (High) M12 "ahead" does not show the required repetition and does not credit the authors' own priority claim
- Location: Verdict ("M12 is ahead ... on two patients only"); M12 section; slots.json M12; verdict.json.
- Evidence: The patient result is a single pooled number per system (56.0% PER, Sec. IV-D; Table V 55.2% bigram WER); per-patient values are not printed (Fig. 8 values not given; footnote 6 speaks only of the patients' "average"); one session per patient (Sec. II-A). The rules require "ahead" to rest on repetition across seeds, subjects or datasets and to say how it is met; the review's own question 3 concedes the per-patient PERs are unknown. The authors themselves claim the novelty: "To our knowledge, this is the first project with phoneme/word-level SSR evaluation using laryngectomees." (Sec. IV-D), and concede "further analyses with more laryngectomy patients are needed to verify these findings" (Sec. IV-D) and that "the number of participants in this study was relatively small" (Sec. IV-E). Neither is quoted or credited.
- Fix: Either (a) downgrade M12 to standard ("difference not supported well enough to call": two patients pooled, no per-patient result, one session), or (b) keep ahead only with an explicit sentence on how repetition is met and why a pooled two-patient result suffices. In both cases quote the Sec. IV-D claim in full, state that the review's count agrees with it at phoneme/word level, and credit the authors' two caveats (Sec. IV-D, IV-E) instead of presenting "two patients only" as the reviewer's finding.

### H3 (High) M12 denominator excludes the one prior laryngectomee test, so "none of 36" misstates the field
- Location: Verdict ("none of 36 earlier laryngectomy-motivated decoders tested a speaker-independent recognizer on laryngectomees"); M12 Usual approach; table cell "of 36 prior ... (confirmed 35)"; slots.json M12 n=36, matched=35; Appendix M12.
- Evidence: Denby et al. 2011 is a prior laryngectomy-motivated non-acoustic decoder (ultrasound + lip camera, DTW phrase recognition) that tested one laryngectomee, read (notes d1-d3), and cited by the target as [11]. It meets the M12 inclusion rule; it is left out of the count only because of where its text is stored. Within the 36, none tested any laryngectomee, so "speaker-independent" is not what separates the target from them; the qualifier matters only against Denby 2011.
- Fix: Count 37 prior decoders: 1 with a laryngectomy participant (Denby et al. 2011, speaker-dependent, phrase-level DTW), 35 without (participants read), 1 unresolved (Fagan et al. 2008). State the novelty as "first speaker-independent, phoneme/word-level test on laryngectomees; 1 of 37 earlier decoders tested a laryngectomee, speaker-dependent" and update slots.json (n=37; the usual-approach count stays 35 with the denominator corrected) and the table cell.

### M1 (Medium) Authors' claims and caveats quoted partially or presented as the reviewer's findings
- Location: "Where the claims outrun the evidence", bullets 1-3; M06 section.
- Evidence: (a) The BLSTM claim is quoted as "The first to apply BLSTM for silent speech recognition" (§I); the sentence is "To our knowledge, this paper is the first to apply BLSTM for silent speech recognition." (b) Closed phrase set: the authors concede "our database has a relatively small number of phrases and a small vocabulary" and "The small phrases may not be enough in normal speech recognition setting" (Sec. IV-E); the review's point (test phrases = training phrases, LM on the same text) goes beyond that, but the authors' caveat must be credited. (c) Scaling: the authors themselves report "scaling was not appropriate for the silent speech recognition" (Sec. IV-A); the finding is the Abstract/results mismatch, which should say the body discloses it.
- Fix: quote the BLSTM claim in full with its hedge; add "(the authors concede a small phrase set and vocabulary, Sec. IV-E)" to bullet 1 and "(disclosed in Sec. IV-A)" to bullet 3.

### M2 (Medium) "Comparable or even better" bullet mischaracterizes the comparison
- Location: Claims bullet 4.
- Evidence: The sentence in Sec. IV-B covers all SI systems with normalization, not only deep models. Table II already gives SI-GMM with translation+rotation at 63.0% (triphone) against the SD GMM mean of 69.0% (Table III), so a speaker-independent GMM beats the SD GMM too (inference, assuming the SD GMM is triphone). The real weakness is the SD baseline: a GMM trained per speaker by 4-fold cross-validation on one session (Sec. IV-B), i.e. far less training data than the SI systems; the 2015 study gave the same SI-beats-SD result and explained the absence of an SD DNN by the small per-speaker data (Wang & Hahm 2015, Sec. 4).
- Fix: "‘Comparable or even better’ than speaker-dependent (§IV-B) rests on an SD GMM trained on one speaker's single session (69.0% mean PER, Table III); even the SI GMM with Procrustes reaches 63.0% (Table II), so the comparison measures training-set size, with no neural SD baseline (inference)."

### M3 (Medium) Cao et al. 2022 M12 state of the art mislabelled as "one laryngectomee"
- Location: M12 State of the art; table M12 SOTA cell; slots.json M12 sota; audit/extra state_of_the_art metric.
- Evidence: Cao et al. 2022 test two alaryngeal speakers (Sec. 2.1: one TEP, one electrolarynx user). SI PER: TEP 85.28 → 84.76; EL 92.46 → 91.44 (Fig. 2). The review reports only the better speaker as if the study had one. Their 20 test sentences are drawn from the same 132-sentence list as the target (Sec. 4) while the SI model is trained on Haskins sentences.
- Fix: "84.76% (TEP speaker) and 91.44% (electrolarynx speaker) SI PER, model from 8 healthy Haskins speakers, 20 test sentences from the same 132-phrase list, greedy CTC without LM [8]."

### M4 (Medium) BLSTM-lipreader priors: metric missing, "silent visual speech" wrong, SSR boundary not justified
- Location: M06 section ("Petridis et al. reach 84.5% with a BLSTM on 12 unseen test speakers"); verdict.json `position` and row.json `expert_take_long` ("bidirectional LSTM recognizers of silent visual speech").
- Evidence: Petridis et al.: 84.5% is classification accuracy over the 10 OuluVS2 phrases (chance 10%), 40 training/validation and 12 test subjects, per-stream LSTMs fused by a BLSTM (Sec. 5, Table 1). OuluVS2 and LRW (Stafylakis) are videos of audible speech, not silent speech. The review's position that lip video counts is defensible from the target's own definition ("Silent speech recognition (SSR) converts non-audio information such as articulatory movements into text", Abstract), but the review does not say so, and it does not concede that no earlier recurrent recognizer of silently articulated input appears in the table.
- Fix: "Petridis et al. reach 84.5% accuracy on 10 OuluVS2 phrases (chance 10%) for 12 unseen speakers, with streams fused by a BLSTM [3]." Replace "silent visual speech" with "lip video". Add one clause: under the paper's own definition of SSR (non-audio input, Abstract) lip video qualifies, so the claim fails as worded; restricted to silently articulated input it holds (0 of 9, Appendix).

### M5 (Medium) M03 prior population misses two session-adaptation recognizers in the corpus
- Location: M03 Usual approach ("All 4 earlier ..."); table "(confirmed 4)"; slots.json M03 n=4, matched=4; Appendix M03 ("4 prior studies ... known-item recall 1.0").
- Evidence: Maier-Hein et al. 2005, "Session Independent Non-Audible Speech Recognition Using Surface Electromyography" (ASRU; corpus folder doi-10.1109-asru.2005.1566521): session combination, per-session variance normalization and enrollment adaptation against "naive across-sessions testing ... without any normalizations and adaptations" (Sec. 4.2, Table 2). Wand & Schultz 2011, "Session-Independent EMG-Based Speech Recognition" (BIOSIGNALS; doi-10.5220-0003169702950300): session-independent systems improved "by means of MLLR adaptation". Both are prior non-acoustic recognizers with linear per-session transforms and an unadapted comparison, i.e. inside the stated inclusion rule; neither is in the 48 candidates.
- Fix: Read the two passages, add them: 6 prior, linear per-speaker or per-session transforms in 6 of 6, (f)MLLR/SAT 4 (Wand & Schultz 2011 added), per-session normalization 1 (Maier-Hein 2005), Procrustes 2, i-vector 0. The usual approach and the M03 verdict do not change; the known-item recall statement should not imply completeness.

### M6 (Medium) Broken DOI for Hueber & Bailly 2016
- Location: References [50] (.md, .bib, refs.json).
- Evidence: doi:10.1016/j.csl.2015.09.008 returns 404 at doi.org and "Resource not found" at Crossref. Crossref gives "Statistical conversion of silent articulation into audible speech using full-covariance HMM", Computer Speech & Language 36, 274-293, doi:10.1016/j.csl.2015.03.005.
- Fix: replace the DOI with 10.1016/j.csl.2015.03.005 in all three files (the wiki link may keep its folder name).

### M7 (Medium) Claims bullet 5 (40.3 vs 40.2; 14.4/20.0 vs 15.4/19.8) is a reporting inconsistency, not an overclaim
- Location: Claims bullet 5.
- Evidence: Arithmetic is right: (47.5−40.2)/47.5 = 15.4%, (50.1−40.2)/50.1 = 19.8%. But the paper's 40.3% with 14.4% and 20.0% imply LSTM ≈ 47.1% and DNN ≈ 50.4%, i.e. a consistent second set of averages (Fig. 5, values not printed), most likely pooled over utterances rather than averaged over speakers (inference). The discrepancy is ≤1 point and changes no conclusion; listing it under "claims outrun the evidence" overstates it and uses scarce body characters.
- Fix: either drop the bullet or reword: "Sec. IV-B (40.3%, 14.4%, 20.0%) and the Table III speaker means (40.2%, 15.4%, 19.8%) use different averages, unstated (inference)." Use the freed characters for H2/H3/M1.

### L1 (Low) Same-group i-vector precedent on articulatory data not mentioned
- Location: M03 Usual approach ("none feeds an i-vector"); Appendix M03 boundary.
- Evidence: Wang, Kothalkar, Cao & Heitzman, Interspeech 2016 (corpus folder isca-wang16d_als) use "Speaker normalization using i-Vectors" with Wave/AG500 articulatory and acoustic features (Sec. 3.3), for ALS detection, not speech decoding. "None feeds an i-vector" stays true for decoders, but the group had already used i-vector speaker normalization on articulatory data.
- Fix: add to the M03 Appendix boundary: "Same group: i-vector speaker normalization on acoustic and articulatory features for ALS detection, not a decoder (Wang et al. 2016)."

### L2 (Low) Perplexity attributed to "this material"
- Location: Claims bullet 1 ("on this material the [concurrent] same-group paper reports phone LM perplexity 10.0 ... and 3.2").
- Evidence: Kim et al. 2017 use 7 speakers, 1,847 utterances, leave-one-subject-out, their own LM split (Secs. 2.1, 3.2); only the 132-phrase list is shared with the target (12 speakers, leave-two-out).
- Fix: "on the same 132-phrase list (7 speakers) the [concurrent] same-group paper reports ...".

### L3 (Low) Target's reference list: priors not named
- Location: Appendix M06 and M03.
- Evidence: The target cites Hofe et al. 2013, "Small-vocabulary speech recognition using a silent speech interface based on magnetic sensing", Speech Communication 55:22-32 (target ref [47]), a prior PMA HMM recognizer; it is named nowhere, although Fagan 2008 and Hahm & Wang 2015 are. The target also cites Deng, Heaton & Meltzner 2014 (target ref [13], corpus folder isca-deng14b_interspeech; sEMG, MLLR inside speaker-dependent models), which is not listed as included or excluded in M03.
- Fix: add Hofe et al. 2013 to the M06 "also cited by the target" list (HMM; the HMM count may become 8 of 13 if included); record Deng et al. 2014 as excluded from M03 (no unadapted comparison) or include it.

### L4 (Low) Hahm and Wang 2015 named without a reference
- Location: Appendix M03 and M06.
- Evidence: "Hahm and Wang 2015" appears twice with no reference entry; it has no normalization, so it is irrelevant to M03.
- Fix: drop it from M03; in M06 give a reference entry (Hahm, S., Wang, J., "Silent speech recognition from articulatory movements using deep neural network", Proc. ICPhS 2015) or drop the name.

### L5 (Low) Online-adaptability claim not checked against the 2015 study
- Location: M03 section.
- Evidence: Conclusions claim "adaptability for online recognition, achieving utterance-based articulatory normalization". Wang & Hahm 2015 already argued that "both normalization approaches (Procrustes and fMLLR) can be easily integrated into online recognition" (Sec. 4; notes p8). What is new is per-utterance estimation, which the review notes but does not tie to this claim.
- Fix (optional, if characters allow): "Per-utterance estimation is the step towards the online use the 2015 paper already argued for [2]."

### L6 (Low) Concurrent and same-group context incomplete in the M12 Appendix
- Location: Appendix M12 "[concurrent]: [12]".
- Evidence: The published M12 table lists further concurrent laryngectomy-motivated decoders (Gonzalez et al. 2017 TASLP, doi-10.1109-taslp-2017-2757263; Kim et al. 2017 deep CCA [13]; doi-10.1109-taslp-2017-2738568; Csapó et al. 2017), none with a laryngectomy participant. Kim et al. 2017 also report 33.9% PER (DNN-HMM, trigram LM, 7 speakers, Table 2), a [concurrent] same-group result on the same phrase list that the review does not mention.
- Fix: list the concurrent ones by count ("[concurrent]: 5, one with laryngectomy participants [12]"); optionally note the 33.9% as [concurrent], not like-for-like.

### L7 (Low) Borderline member of the M12 population
- Location: Appendix M12, [45] Wang, Katz & Campbell 2014.
- Evidence: A consonant-production study with SVM classification that names laryngectomy only among implications ("optimizing silent speech interfaces for ... persons after laryngectomy"). It counts as a classifier but is closer to phonetics; no effect on the 0 count.
- Fix: keep with a note, or exclude and adjust the denominator.

### L8 (Low) verification_status inconsistent with the review
- Location: extra.json verification_status.
- Evidence: `target` says "Tables I-IV and figure legends" but the review uses Table V; `concurrent` omits Meltzner et al. (doi-10.1109-taslp.2017.2740000, cited as [12]); `later` omits Kaushal et al. 2026 ([54]).
- Fix: "Tables I-V"; add the two pids.

### L9 (Low) Spread wording in row.json
- Location: row.json `en.limitations` ("no run-to-run spread").
- Evidence: The paper gives no run count; "run-to-run" implies repeated runs. Table III does give across-speaker STD (e.g. 11.2 for BLSTM), so "no spread" in general is also inexact.
- Fix: "no spread reported for the normalization gains (Table III gives only across-speaker STD)".

### L10 (Low) Reference list proportion
- Location: References (54 entries; 41 cited only in the Appendix, 35 of them in the M12 list).
- Evidence: All 54 are cited, so the gate passes, but the list is dominated by the reused M12 table, and [54] (Kaushal 2026, [later], sEMG synthesis listener WER) supports nothing in the review.
- Fix: drop [54], or keep it only if the M12 SOTA line uses it. Optional: add missing DOIs where they exist (Florescu 2010, Freitas 2014, Diener 2015 are ISCA papers) and pages for Stafylakis & Tzimiropoulos (3652-3656).

## Character budget
Body is 6,997 of 7,000. H2, H3, M1 and M3 add text; drop claims bullet 5 (M7), shorten the M06 "Usual approach" citation list, and trim the M03 Usual approach to fit.
