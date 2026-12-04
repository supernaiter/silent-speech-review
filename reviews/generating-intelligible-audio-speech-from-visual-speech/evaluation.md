# Evaluator: a language model separate from the writer

Review: "Generating Intelligible Audio Speech from Visual Speech" (Le Cornu and Milner, IEEE/ACM TASLP 25(9), 2017, doi:10.1109/TASLP.2017.2716178). Evaluation date 2026-12-04.

Severity scale: Major = changes a verdict, a stated count, a number or its attribution, or breaks a publishing rule; Minor = wording, labelling or completeness.

Totals: 9 Major, 13 Minor.

## Checked and confirmed

- Dating: Crossref records the target as created 2017-06-15 (issue 2017-09), so first public 2017-06 holds; prior before 2016-12 and [concurrent] 2016-12 to 2017-12 follow the six-month rule. Vid2speech (arXiv 2017-01, ICASSP 2017) is correctly [concurrent].
- All nine DOIs resolve on Crossref to the stated titles and authors (target, Diener 2015, Le Cornu 2015, Kaburagi 1998, Kefalas TASLP 32, Choi 2023, Michelsanti 2020, Ephrat and Peleg 2017).
- Target: 84.5 (CLA F), 77.3 (REG F), 33.0 (REG) in Table VIII; 7.2 and 51.5 point differences; 32 listeners, three sentences per configuration (Sec. VI-C); standard deviations without any significance test; GRID speakers 3 and 4 chosen as clear speakers (Sec. VI); letters 31.3, prepositions 83.3, colours 100.0 for CLA F (Table IX); latency "approximately half the visual window width ... close to 150ms" (Sec. VI-C.1) and "within the limit" (Sec. VII); F0 100 Hz and 207 Hz as training-data means (Sec. V-B); 8-cluster joint codebook chosen on MSE; REG described only as "the regression only approach" (Sec. VI-C); configurations "identified" by objective tests (Sec. VI-C).
- Le Cornu 2015: 216 Hz from "f0 analysis of the speaker used in testing" (Sec. 2.1); 20 listeners with unlimited replays (Sec. 5.2); training stopped on test-data R2 (Sec. 4.2); GMM UNV 40.0 and DNN UNV 26.9 (Table 5).
- Vid2speech 82.6% with listeners classifying each word among the GRID options (Table 2, Sec. 4.3).
- Kefalas et al. Table VII: 16.05% WER is the lowest WER on GRID 33 unseen speakers; the GRID ASR reaches 0.1% WER on real audio (Sec. V-E). Choi et al.: 200 k-means clusters at 50 Hz (Sec. 3.2.1). Michelsanti et al. Table 3: vid2voc-M 0.448 (four pooled speakers) and 0.214 (10 unseen speakers).
- Diener 2015: k-means codebook over units "based on the segments of audio and EMG features" (Sec. 1); F0 taken from the reference audio (Sec. 4.1).
- M08 and M12 verdicts (standard) follow the rule: the target's excitation is the most frequent class (9 of 23) and the target runs the usual listener test.
- No Japanese, Chinese or Korean characters in any review file, JSON or audit; no model names in published fields.

## Findings

### 1. Major: M06 "standard" rests on the wrong reason, and the Appendix boundary "entry picked by a trained classifier 0" is not supported by the read priors
- Location: Verdict, sentence 2; M06 section (Usual approach line and closing paragraph); Appendix M06 entry; M06 slot note.
- Evidence: The Verdict says both changes are standard because "6 of 23 prior silent-speech-to-audio systems already output real-audio inventory entries". Under the verdict rule, standard means the design matches the usual approach or the difference is not supported well enough to call. The usual approach is continuous regression (17 of 23), which the target does not use, and the slot note itself calls the trained classifier "the new step". So the stated reason is neither clause of the rule. Separately, the Appendix counts 0 prior studies where a trained classifier picks the inventory entry, but two read or ledger priors do close to that. Kaburagi and Honda 1998 (read in full) run "Phoneme classification using feature subspace" on the EMA input and then restrict the database search to that category (Sec. 3, Fig. 2). Hueber et al. 2008 and 2010 use "An HMM-based decoder [that] predicts a sequence of phonetic targets from the given set of visual features", and "A unit selection algorithm, driven by this prediction" (Speech Communication 2010, Sec. 1). These are trained classifiers on the input signal that choose the inventory region, which is closer to the target's design than Diener's distance-matched EMG codebook, the review's "closest" prior. Hueber 2008, Hueber 2010 and Zahner 2014 have no full-text reading entry (read_fulltext), so an absence claim over the inventory group also lacks its deciding priors.
- Answer to the brief's question: `ahead` is not available. The narrow boundary (a classifier outputs the codebook entry directly rather than a phone class) is thin, and the deciding priors behind it are not all read. The listener gain is 7.2 points from one pooled test with no significance test. The objective gains do repeat across two speakers and two temporal methods (Tables II to IV), but that is not enough. `standard` is right, but only under the clause "difference not supported well enough to call".
- Fix: Rewrite Verdict sentence 2 and the M06 closing to say that classification into audio-codebook entries departs from the usual continuous regression (17 of 23). Then say that classifier-gated inventory selection already exists in Kaburagi 1998 (phoneme classification gating the database lookup) and Hueber 2007 to 2010 (visual HMM phone recognition driving unit selection), and that the extra step adds 7.2 points without a test. Rename the Appendix row to "inventory entry output directly by a trained classifier", state that boundary in the inclusion rule, and list Kaburagi 1998 and Hueber 2008/2010 as classifier-gated. Replace "closest the audio-and-EMG k-means codebook of Diener" with the classifier-gated priors, or say in which respect Diener is closest (k-means audio-side codebook).

### 2. Major: the Verdict attributes the gain to temporal context, which the review itself says cannot be done
- Location: Verdict sentence 3; verdict.short ("85% vs 33% is mostly temporal context"); M06 paragraph ("in listening, windows add 44.3 points to regression"); third bullet of "Where the claims outrun the evidence".
- Evidence: The third bullet states that REG is given only as "the regression only approach" (Sec. VI-C) and that "the 51.5-point gain mixes context, estimator and excitation (inference)". REG's features, estimator and excitation are not given, and the 2015 paper's tested systems used unvoiced excitation with different audio features (Le Cornu 2015, Table 4). So the 44.3-point step from REG to REG F cannot be credited to windows alone. The Verdict and verdict.short do exactly that.
- Fix: Keep only the controlled contrast: REG F against CLA F (77.3 against 84.5, same excitation, same listeners) as the estimator effect. Describe REG to REG F as a change of context, features and possibly excitation together (inference). Reword verdict.short, for example: "Codebook classification (M06) and training-mean excitation (M08) are standard; the controlled gain over windowed regression is 7.2 points, untested, on two speaker-dependent GRID speakers."

### 3. Major: M08 "leak in the 2015 system" is not what the 2015 paper says, and it contradicts the review's own classification
- Location: M08 section, last paragraph ("Training-data F0 removes a leak in the 2015 system, whose 216 Hz came from the test speaker").
- Evidence: The 2015 monotone F0 of 216 Hz was used only in preliminary tests. The listening tests used unvoiced and original excitation ("preliminary tests determined that the unvoiced excitation gave the most intelligible audio of the three methods", Sec. 5.2; Table 4). "The speaker used in testing" is the single speaker-dependent speaker 4, which is also the training speaker. The text does not say test utterances were used. The target's 207 Hz is likewise that same speaker's mean F0 from training data. The review itself says "the 2015 system was unvoiced" and counts it among the 9 "not from the test utterance" studies (Appendix), which conflicts with calling it a leak.
- Fix: Delete the leak sentence. If a point is wanted: "Both papers set F0 to the same speaker's mean (216 Hz in 2015, 207 Hz here); the target states it comes from training data, the 2015 paper does not (Sec. 2.1), and its tested systems were unvoiced."

### 4. Major: the state-of-the-art lines for M06 and M12 credit Kefalas et al. with another group's result, and the M06 ESTOI comparison uses neither the best value nor the right speakers
- Location: M06 "State of the art"; M12 "State of the art"; 13-components table rows M06 and M12; M06 and M12 audit state_of_the_art.
- Evidence: Both 4.07% WER / ESTOI 0.468 (Table IV, GRID 4 speakers seen) and 16.05% WER (Table VII, 33 unseen) are on the row "End-to-end WGAN (2022) [20]", Mira et al.'s system re-scored by Kefalas et al. Kefalas et al.'s own best rows are 4.54% (seen) and 17.08% (unseen). Mira et al. is in the wiki (arXiv 2104.13332; IEEE Trans. Cybernetics 53(6), doi:10.1109/TCYB.2022.3162495) and already in published reference lists. In Table IV the best ESTOI is 0.535 (Lip2Wav), and 0.513 for V2A-WaveGAN-SP, not 0.468. Setting the target's 0.437 against 0.468 understates the ESTOI gap. The four-speaker GRID seen split is s1, s2, s4, s29 (Michelsanti et al., Sec. 2.1, the review's own M08 source). It contains speaker 4, the target's female speaker, whose best ESTOI is 0.434 (Table II). So "is on other speakers" is wrong for half the target's systems.
- Fix: Attribute the rows to Mira et al. (online 2022; IEEE Trans. Cybernetics 53(6), 2023, the year used in published reference lists) as re-scored in Kefalas et al. Table IV/VII with one GRID ASR (0.1% WER on real audio), and cite both. Report the best ESTOI separately (0.535, Lip2Wav, Table IV) or say the line is the lowest-WER row. Replace "is on other speakers" with "speaker 4 is in both test sets, under different splits and metrics, so the numbers are indicative only".

### 5. Major: Kefalas et al. year differs between text, table and References
- Location: M06 and M12 State of the art ("Kefalas et al. (2023)"), References entry 6 (2024, TASLP 32), BibTeX key; already listed as open in verification_status.
- Evidence: Crossref gives IEEE/ACM TASLP 32 (2024), pp. 2255-2268. arXiv 2306.15464 is 2023-06. One quantity, one value is a frequent-error rule, and published review bibliographies already disagree (some 2023, some 2024).
- Fix: Use one year everywhere. Either 2024 with pages 2255-2268, adding "(arXiv 2023)" to the [later] label, or cite the arXiv version as 2023 in References too. Clear the item from verification_status once fixed.

### 6. Major: the prior population cannot be checked: no per-study list of the 91 exclusions or the 8 [concurrent] studies
- Location: Appendix setting paragraph; this review's entries in the M06, M08 and M12 topic audits (dated_pattern_counts / dated_excitation_counts).
- Evidence: The audits list the 23 prior identifiers and per-class identifiers for M08, but the exclusions appear only as reason totals (45, 15, 9, 8, 7, 5, 2). The [concurrent] studies appear only as counts (M06 "continuous 7, inventory 1"; M12 "6, 3 and 6"), apart from two in the M08 entry. A sample of exclusions cannot be checked, the tie-break between "inversion or analysis" (excluded) and EMA-to-acoustic mapping such as Aryal 2016 (included) cannot be traced, and the [concurrent] counts in the M06 and M12 Appendix entries cannot be reproduced. Earlier published tables in the same audits keep an `excluded` map with a reason per identifier.
- Fix: Add `excluded` {identifier: reason} for all 91 and `concurrent_pids` (8) to this review's entry in each of the three audits, or to one of them with a pointer from the other two.

### 7. Major: deduplication differs from the published tables reused in the same audit, and the M08 usual approach depends on it
- Location: Appendix (23 prior studies; M06 inventory 6; M08 9 against 8); M08 audit.
- Evidence: The published EMG-to-speech table in the M08 audit merges "Bocquelet 2015 with Bocquelet 2016" as one study. Here the Interspeech 2015 pilot and the PLOS Comput. Biol. 2016 paper are two studies, both in "not from the test utterance". Merging them gives 8 against 8, a tie, so "9 of 23" stops being the usual approach. The published Development-of-a-SSI table treats Ouisper (ICPhS 2007) and the Interspeech 2008 segmental vocoder as versions of Hueber et al. 2010. Here they are three studies, three of the six inventory systems. The rules merge only true versions. Either decision can be defended, but the two tables now disagree, and the counts move by one or two in each case.
- Fix: Decide per pair, and record in the inclusion rule why the 2015/2016 Bocquelet papers and the 2007/2008/2010 Hueber papers are or are not versions. If Bocquelet is merged, write the M08 usual approach as a split ("not from the test utterance 8, copied from the test recording 8, of 22"). M08 stays standard, because the target matches one of the two modal designs. Adjust the denominators in all three topics together.

### 8. Major: banned word "audited" in the published slots file
- Location: slots.json, matched_tier of M01, M02, M03, M04, M05, M07, M09, M10, M11, M13 (10 occurrences): "slot-filled (not audited)".
- Fix: Use a tier label without the word, for example "slot-filled (no topic table)" or "slot-filled", with matched null as now.

### 9. Major: banned words in audit keys copied from older published tables (fix at source)
- Location and evidence (topic audit, JSON key path, word):
  - M06 audit: inclusion_rule_lip-to-speech-synthesis-with-visual-context-attentional-gan, "redrawn".
  - M06 audit: prior_time_tally_lip-to-speech-synthesis-with-visual-context-attentional-gan / population, "outside the wiki".
  - M06 audit: prior_time_tally_lip-to-speech-synthesis-with-visual-context-attentional-gan / same_group / concurrent[1], "outside the wiki".
  - M06 audit: added_pattern_counts[3] / note, "index" ("the index year").
  - M06 audit: counts_learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis / fulltext_step / pattern, "index" ("index year").
  - M12 audit: deciding_priors_note_large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis, "single runs".
  - M12 audit: usual_approach_learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis / design, "one run" ("one run per system, no run spread").
  - M12 audit: inclusion_rule_lip-to-speech-synthesis-with-visual-context-attentional-gan, "redrawn".
  - M12 audit: prior_time_tally_lip-to-speech-synthesis-with-visual-context-attentional-gan / population, "outside the wiki".
  - M12 audit: prior_time_tally_lip-to-speech-synthesis-with-visual-context-attentional-gan / same_group / concurrent[1], "outside the wiki".
  - M12 audit: added_pattern_counts[0] / note, "index".
  - M12 audit: population_lip-to-speech-synthesis-in-the-wild-with-multi-task-learning, "index" ("titles from the index").
  - M08 audit: dated_counts_development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l / population, "index".
  - M08 audit: dated_counts_emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals / population, "index"; / direct_note, "indexed"; / with_cited, "indexed" (twice); / cited_not_indexed_direct (the key name itself, and the six values "not indexed" for Lam 2006, Tsuji 2008, Toda 2004/2008, Janke 2012, Diener 2015 IJCNN, Diener 2016 EMBC).
  - Near-miss: the two prior_time_tally ... population values also say "is named through the target citation", close to the banned "named only through".
- Fix: Correct these in the published topic tables (components M06, M08, M12) and their source reviews' work folders, then re-append. Suggested replacements: "redrawn" to "re-dated at the target date"; "outside the wiki" to "not in the ledger, cited by the target as [n]"; "index year" to "ledger year"; "single runs" / "one run" to "no repeated training"; "not indexed" to "absent from the ledger"; rename cited_not_indexed_direct to cited_absent_from_ledger_direct.

### 10. Minor: authors' own caveats presented as reviewer findings
- Location: Verdict sentence 5 (letters 31.3%); last bullet of "Where the claims outrun the evidence"; 150 ms bullet.
- Evidence: The authors themselves write "for prepositions it is lower at 83% and for letters the accuracy is much lower at 31%" and suggest category size and word duration as causes (Sec. VI-C.2). They describe the latency as "approximately half the visual window width" (Sec. VI-C.1). They also concede that the cited VSR systems are speaker-independent and would "likely increase their accuracy" if speaker-dependent (Sec. VI-C.1), which supports the review's speaker-dependence point and is not credited.
- Fix: Open each with "As the authors report (Sec. VI-C.2)" or "(Sec. VI-C.1)". Keep only the reviewer's addition: the conclusion's "within the limit" (Sec. VII) drops the "approximately half the window" qualifier. Move the letters line out of "Where the claims outrun the evidence", since it is a disclosed result, not an overreach, or reword it as a point on the abstract's 85% headline. Credit the VSR concession in M12.

### 11. Minor: static ESTOI range omits the lowest value
- Location: M06 paragraph ("static ESTOI 0.200-0.263 against 0.384-0.437 (Tables II-III)").
- Evidence: Sec. VI-B.1 gives static ESTOI 0.263 and 0.169 (male regression, classification) and 0.201 and 0.200 (female). The range is 0.169-0.263, and the static values come from Sec. VI-B.1, not Tables II-III.
- Fix: "static ESTOI 0.169-0.263 (Sec. VI-B.1) against 0.384-0.437 with feature-level windows (Tables II-III)".

### 12. Minor: "the three prior inventory systems" conflicts with the count of six, and the authors' own statement on prior work is not quoted
- Location: M06 paragraph ("The authors credit enhancement codebooks (Section I), not the three prior inventory systems").
- Evidence: The Usual approach line and the Appendix give 6 inventory systems. The target's reference list cites none of them. The authors write "Previous work on converting visual speech into audio has been limited, with our own earlier regression-based method as one example [17]" (Sec. I). The target's reference [4] (Gonzalez et al., UK Speech 2015, non-parametric articulatory-to-acoustic conversion for silent speech, PMA) is a prior direct-synthesis system that is neither in the 23 nor named. The reference-list check requires naming it.
- Fix: "The authors credit enhancement codebooks [19], [20] (Sec. I) and describe earlier visual-to-audio work as 'limited, with our own earlier regression-based method as one example'; none of the six inventory systems is cited." In the Appendix, add Gonzalez et al. 2015 as a prior cited by the target as [4], absent from the ledger, and say how it is counted.

### 13. Minor: M08 state of the art is not the best row of its own table
- Location: M08 "State of the art"; M08 slot sota; M08 audit state_of_the_art.
- Evidence: Michelsanti et al. Table 3: vid2voc-M-VSR reaches ESTOI 0.455 (speaker-dependent) and 0.227 (speaker-independent), above vid2voc-M (0.448 and 0.214). The VSR variant adds text supervision in training, which is a legitimate reason to exclude it, but the review does not say so. Kefalas et al. Table IV re-scores Vid2Voc at ESTOI 0.455 and WER 9.29% on the same four speakers.
- Fix: Add "without text supervision (vid2voc-M); 0.455 / 0.227 with an auxiliary VSR loss (Table 3)".

### 14. Minor: "oracle F0 worth 7.5 points" needs its condition
- Location: M08 Usual approach line.
- Evidence: 7.5 is the 2015 text figure (Sec. 5.3). In 2015 Table 5 the audio-only gains are 8.6 (GMM, 48.6 against 40.0) and 10.6 (DNN, 37.5 against 26.9). 7.5 matches the GMM audiovisual pair (59.4 against 51.9).
- Fix: "oracle F0 and voicing worth 7.5 points in the authors' summary (Sec. 5.3; 8.6 and 10.6 audio-only in Table 5)".

### 15. Minor: "no selection set named" should credit the selection data the paper does give
- Location: Verdict sentence 4; second bullet of "Where the claims outrun the evidence"; M12 slot note.
- Evidence: RNN hyperparameters were searched by "4-fold cross-validation of the training data" (Sec. IV-B), and DNN training stops on a validation error (Sec. III-A). What lacks named selection data is the choice of window widths, sequence length and codebook size taken to the listening test (Sec. VI-A, VI-B, VI-C). The abstract itself discloses that "The various systems are optimised through objective tests".
- Fix: "window, sequence and codebook sizes were chosen on objective scores computed on data the paper does not name (Sec. VI-C); network hyperparameters used cross-validation on training data (Sec. IV-B)".

### 16. Minor: "96 sentences" overstates the item count
- Location: M12 paragraph ("Each configuration rests on 96 sentences (inference)").
- Evidence: 32 listeners × 3 sentences gives 96 presentations. Item identities, overlap across listeners and the split between the two speakers are not stated (Sec. VI-C).
- Fix: "96 sentence presentations per configuration, pooled over both speakers, with item identities unstated (inference)".

### 17. Minor: quote not exact
- Location: first bullet of "Where the claims outrun the evidence".
- Evidence: The source reads "This work has shown that intelligible audio speech can be generated solely from visual speech information." (Sec. VII); the review capitalizes "Intelligible".
- Fix: Quote with lower-case "intelligible", or quote the full sentence.

### 18. Minor: process notes in the published References
- Location: References entry 1 ("Read as the accepted manuscript; volume, issue, pages and early-access date from the publisher record.") and entry 6 ("Read as arXiv v1 (2023); table numbers from that version.").
- Evidence: Notes on what was read are process notes, the same kind as the banned "accepted version read".
- Fix: Drop both notes. Keep the version information in component_review.fixed_version. For Kefalas, cite the arXiv version explicitly if its table numbering is meant.

### 19. Minor: unsupported field in the published row
- Location: row en.session ("Single recording session per speaker").
- Evidence: The target does not report sessions (notes t74: the split is by sentences within speaker; session separation is not reported).
- Fix: "Sessions not reported; random 800/200 sentence split within each speaker".

### 20. Minor: incomplete bibliographic data
- Location: References 2, 3, 6.
- Evidence: Crossref pages: Diener et al. 2015, 2420-2424; Le Cornu and Milner 2015, 3355-3359; Kefalas et al., TASLP 32, 2255-2268.
- Fix: Add the pages.

### 21. Minor: count labelling in the Appendix and verification_status
- Location: Appendix M06 and M08 entries; verification_status open item 1.
- Evidence: verification_status says the continuous-mapping counts "include mentions (upper bounds)". But continuous 17 plus inventory 6 equals the 23 studies, a one-class-per-study partition, so these are classified design counts, not mention counts. The upper-bound label applies only to the M12 spread and speaker-independent counts and to the field-wide 50 of 165. The M08 entry also reports "Known-item recall 0.17", which belongs to the reused 144-study table, not to the 23-study population.
- Fix: Label 17/6 and 9/8/3/3 as classified design counts (unique studies). Keep "pattern match, mentions included" for the M12 counts and the 50 of 165. Label the 0.17 recall as the reused table's value or drop it.

### 22. Minor: typo
- Location: M08 paragraph ("(Section 2.1 of [3]); The aperiodicity codebook").
- Fix: Lower-case "the", or start a new sentence.

## Summary
The numbers taken from the target, the 2015 prior, Vid2speech, Choi et al. and Michelsanti et al. are right, and the dates and DOIs are right. The weak points are four. (1) The M06 verdict reasoning and its absence boundary: Kaburagi 1998 and Hueber 2007 to 2010 already select inventory entries through a trained classifier on the input; `standard` stands, but for the reason the rule gives. (2) The Verdict's "mostly temporal context" contradicts the review's own statement that REG is unspecified. (3) The M08 "leak" claim misreads the 2015 paper. (4) The state-of-the-art rows credit Kefalas et al. with Mira et al.'s re-scored system and set an ESTOI that is not the best against the wrong speakers. The population also needs its exclusion and [concurrent] lists, and a deduplication decision consistent with the reused tables. The banned-word hits in slots.json and in the audit keys copied from older tables must be fixed at source.
