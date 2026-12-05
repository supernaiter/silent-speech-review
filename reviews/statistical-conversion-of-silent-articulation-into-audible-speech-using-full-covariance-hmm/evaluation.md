# Evaluator: a language model separate from the writer

Review: Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM (Hueber and Bailly, Computer Speech and Language 36, 2016). Evaluated 2026-12-05 against the target's author manuscript (revisions of 2014-11 and 2015-02), the named priors and later works, Crossref, and the three reused topic tables.

Checked and correct: the DOI 10.1016/j.csl.2015.03.005 (Crossref: Computer Speech & Language 36, 274–293, Hueber and Bailly; record created 2015-04-05, issue 2016-03), so first public 2015-04 and the prior cut-off before 2014-10 hold; the DOIs of all other nine references resolve to the cited titles. The Interspeech 2012 design is the same as HMM+dyn (context-dependent two-stream articulatory HMMs for phone decoding, forced alignment with context-independent full-covariance joint HMMs, MLPG generation; target Sec. 3–4.1.1 against 2012 Sec. 3), and the target's reference list does not contain it. Florescu et al. 2010 Table 2 gives 75.3%, 45.7% and 64.5% (portable system). Zheng et al. 2023 Table 1 gives 59.960% (TaLNet) and 43.114%. Tongue2Speech gives 15.93% (TaL1) and 31.64% (TaL80) with Whisper-Medium. 69% XAB preference for GMM+dyn, 60.4% against 54% WAcc, 61.5% against 44.5% consonants, 688 against 488/427 sentences, and the "8% higher" sentence are all in the target as quoted. Speaker A only for all listener tests is correct (Sec. 4.1.3; footnotes 10 and 11). The three reused topic tables are append-only on top of the published main branch: every published list is an unchanged prefix, every published key including tally and ledger_tally is unchanged, and new content sits only in read entries and keys suffixed with this review's slug.

Body is 6,957 of 7,000 characters; each fix below names what to cut.

## Findings

### 1. High: M06 "listener advantage did not carry over" compares different baselines and conditions
- Location: M06 section, last sentence ("Verdict: standard, the 2012 design, whose listener advantage did not carry over"); the same idea in the sentence on the 2012 paper's 80% XAB result.
- Evidence: the 2012 XAB test (Sec. 4 of that paper) compared HMM+dyn with the diagonal multistream HMM baseline, not with GMM+dyn; it used the STRAIGHT vocoder with the original pitch, aperiodicity and energy of X; decoding was constrained to a 3k-word dictionary; one English speaker; 15 sentences. The target's 69% XAB result compares HMM+dyn with GMM+dyn, MLSA with white-noise excitation, phonetic bigram, French speaker A, 30 sentences (Sec. 4.1.3). An advantage over a different baseline under oracle excitation cannot "fail to carry over" to a test against another baseline; this breaks the like-for-like rule.
- Fix: "Verdict: standard, the 2012 design; its 80% XAB preference was over the diagonal-HMM baseline with original excitation [2], whereas here it loses to GMM+dyn." Cut "6.3% and 12.6% lower (inference)" to pay for it.

### 2. Medium: M04 count is fixed by the inclusion rule, so "all 6 did the same" carries no information
- Location: Verdict ("all 6 earlier overt-to-silent studies did the same"); M04 Usual approach ("All 6 ... apply an overt-trained decoder"); table row M04 ("confirmed 6").
- Evidence: the published topic's inclusion rule admits only decoders trained on overt speech and applied to silent or covert data, so the share is 6 of 6 by construction; the denominator is not the set of silent-input systems before 2014-10. The one ultrasound prior itself also trained on silent data (64.5%, Florescu et al. Table 2), which is the alternative design the M04 comparison should weigh.
- Fix: state it as a lineage count, not a share: "6 prior studies tested overt-trained decoders on silent or covert data (Appendix); the ultrasound one also trained on silent data, 64.5% against 45.7% [3]." In the table, set M04 matched to null or give a denominator of silent-input systems. Net length roughly neutral.

### 3. Medium: M04 degradation comparison mixes metrics, methods and protocols
- Location: M04 section, last paragraph ("WAcc from about 60% to 31% ... relative losses of 25% and about half, against 39% in [3] (inference)"); M04 Usual approach (Florescu numbers without condition).
- Evidence: "about 60%" is the authors' rounded modal figure, closest to GMM+dyn (60.4%), while 31% is HMM+dyn on silent speech; per method the losses are 54% to 31% (HMM+dyn, about 43% relative) and 60.4% to 29.5% (GMM+dyn, about 51% relative) (Sec. 4.1.3, Sec. 4.2.2.1). The 39% from Florescu et al. is isolated-word DTW recognition over a 50-word list on the portable system (their fixed system: 81% to 33.8%, a 58% loss), set against phone accuracy on VCV in carrier sentences and listener WAcc. Marking it "(inference)" does not make these comparable.
- Fix: give per-method losses, drop the 39% comparison, and add the condition to the Florescu numbers ("50 isolated words, DTW, portable system"). Cut "The authors cite EMA and EMG evidence instead (Sec. 4.2.1)" if space is short.

### 4. Medium: "8% higher than English" misses a scoring difference and the authors' own explanation
- Location: Where the claims outrun the evidence, third bullet.
- Evidence: the target's phone accuracy does not count voicing confusions ({p-b}, {t-d}, {s-z}, {f-v}, {ʃ-ʒ}; Sec. 4.1.2), while the 2010 English figure merged only vowel pairs and {sh-zh} (Speech Communication 2010, phone recognition evaluation). The authors attribute the gap to "the more accurate acquisition system used in this study" (Sec. 4.1.2); that explanation should be reported before it is criticised.
- Fix: "'8% higher than in our previous work on English' (Sec. 4.1.2), which the authors credit to the acquisition system, also ignores voicing confusions that the English score counted." Length neutral.

### 5. Medium: the 6-study ultrasound population omits two early ultrasound-to-speech studies
- Location: Appendix, Population (M06, M12); M06 and M12 denominators.
- Evidence: the target's own reference list contains Denby, Oussar, Dreyfus and Stone 2006 (ICASSP, "Prospects for a silent speech interface using ultrasound imaging"), described in Sec. 1 as "our approach" together with the 2010 system; Denby and Stone 2004 (ICASSP, "Speech synthesis from real time ultrasound images of the tongue") is the first study of the lineage. Neither is in the population. The rules require naming priors found in the target's reference list, described through the target's citation and labelled. If either maps frame-wise to spectral parameters, the phone-first share becomes 5 of 7 or 5 of 8; the M06 verdict does not change. Recognition-only work of the period (Hueber 2007–2009 phone recognition, Florescu 2010, Cai 2011) is correctly excluded, and Csapó's work is later.
- Fix: one Appendix sentence naming both (the 2006 one "cited by the target, Sec. 1"), stating they are outside the counted population and what the share would be if they used frame-wise mapping. Pay for it with finding 8's deletion.

### 6. Medium: GMM+dyn novelty rests on an unjustified ultrasound-only boundary
- Location: M06 Usual approach ("GMM+dyn is new to the population (0 of 6, Appendix)"); M06 paragraph ("New is the GMM+dyn baseline").
- Evidence: GMM mapping with dynamic features is Toda et al. 2007/2008, which the authors themselves credit as the source (Abstract, Sec. 1, Sec. 5) and compare with on EMA (Sec. 4.1.2, "compatible with other studies based on EMA ... Toda et al., 2008"). The rules count precedents from any signal for novelty unless a narrower boundary is justified explicitly; the review only states that cross-signal work "is not counted". M04 is counted across signals, so the two slots use different setting definitions without a stated reason.
- Fix: "New on ultrasound is the GMM+dyn baseline, taken from EMA and voice conversion as the authors state (Sec. 1)." Delete "GMM+dyn is new to the population (0 of 6, Appendix)" from the Usual approach line.

### 7. Medium: the authors' own caveats are presented as the reviewer's findings
- Location: Verdict ("modal listeners preferred GMM+dyn in 69% of XAB trials"; "all listener tests use one speaker (Sec. 4.1.3)"); M12 ("All listener tests use speaker A").
- Evidence: the GMM+dyn preference is reported in the authors' Abstract and Sec. 5, with their explanation that HMM+dyn quality fluctuates because of "spurious errors that can be made during the intermediate phonetic decoding step" (Sec. 4.1.3), which also supports the reviewer's consonant confound. Speaker A was chosen explicitly as the "best case scenario" because MCD above 5 dB made systematic intelligibility unlikely (Sec. 4.1.3). Both are disclosed choices, not hidden ones.
- Fix: in the Verdict, "as the authors report (Abstract)" after the 69% clause, and "chosen by the authors as the best case (Sec. 4.1.3)" after the one-speaker clause; in the claims section, note that the authors trace the fluctuation to decoding errors. Pay for it by cutting the bigram sentence (finding 13).

### 8. Medium: process wording in the Appendix, JSON and appended table entries
- Location: Appendix population sentence (the 171-group candidate count with its process verb); the review JSON and extra.json population block (a key naming that count and the same verb); the appended slug-suffixed entries in the published M06 and M12 tables (population rule string and the same key).
- Evidence: this counts candidate groups considered during the literature search, a process note on the list of banned wording; it is not a design count and gives the reader nothing to check.
- Fix: delete the count and verb from the Appendix sentence ("Include decisions reused from the published ultrasound-to-speech tables: 35 unique studies; 6 first public before 2014-10 ..."), and remove or rename the key and phrase in all JSON files and both appended table entries (only the slug-suffixed entries, which this review added, so append-only holds). Saves about 30 characters.

### 9. Medium: M12 "usual approach" is a minority practice and the verdict reason is missing
- Location: table row M12 ("Listener test on image-driven synthesis, of 6 prior (confirmed 2)"); M12 verdict ("standard; broader than any prior, on one speaker"); Verdict ("the broadest of its time, but standard").
- Evidence: in the appended M12 design counts, spectral distance (2), phone accuracy only (2) and listener test (2) tie; a 2-of-6 design is not the usual approach. "Broadest of its time" is a comparative claim without the Appendix in the same sentence, and the reason it is not ahead (no repetition across speakers, listener tests on speaker A only) is left implicit.
- Fix: table cell "No single usual design; listener test 2 of 6"; Verdict: "The listener evaluation (M12) adds segment identification and silent input, in 0 of 6 prior studies (Appendix), but on one speaker, so standard." Replace the existing sentence; length neutral.

### 10. Low: the "very first perceptual evaluation" quote is cut before its qualifier
- Location: M12 paragraph.
- Evidence: the source reads "we propose the very first perceptual evaluation of the entire conversion process: from the articulatory gestures captured by ultrasound and video imaging, to audible speech, and without any limitation on the vocabulary" (Sec. 4.1.3). The vocabulary clause is what excludes the 2012 XAB test (3k-word dictionary). The 2011 test did cover open-vocabulary GMM mapping, as the review says, but reported no score; the review's "called preliminary" credits this partly.
- Fix: quote with lower-case "the" and the vocabulary clause, then "overlooks the unscored 2011 transcription test of open-vocabulary GMM mapping [7]". Cut "from ultrasound and video".

### 11. Low: weaker evidence chosen for the uncited 2012 paper
- Location: M06 paragraph ("the target calls HMM+dyn 'in line with our previous work' (Sec. 1) without citing it").
- Evidence: in Sec. 1 and Sec. 2.2 "our previous work" refers to the 2010 phonetic-decoding system (cited there as Hueber et al. 2010b). The stronger evidence is Sec. 2.3, "Relation to previous work on HMM-based mapping", which discusses Chen 2001, Hiroya and Honda 2004 and Ling et al. 2009/2010 but not the 2012 paper, while the target does cite the group's 2012 cross-speaker inversion paper built on the same phone-based trajectory HMM.
- Fix: "Sec. 2.3, on related HMM-based mapping, omits it." Shorter than the current clause.

### 12. Low: significance level attached to one speaker only
- Location: M06 paragraph ("6.57 to 5.74 dB (speaker B, p<0.005, Table 2)").
- Evidence: the source gives p<0.005 after both comparisons ("5.21dB vs. 5.56dB for speaker A, and 5.74dB vs. 6.57dB for speaker B, p<0.005", Sec. 4.1.2).
- Fix: move "p<0.005" after both pairs.

### 13. Low: result restated from the paper
- Location: M06 paragraph, bigram sentence ("The phonetic bigram moved phone accuracy only from 77.6% to 77.9%").
- Evidence: the authors state the bigram has no significant effect and explain why (Sec. 4.1.2); the sentence adds nothing beyond the paper and supports no comparison with the field.
- Fix: delete (about 110 characters), which pays for findings 5 and 7.

### 14. Low: state-of-the-art lines omit deciding conditions
- Location: M06 and M04 State of the art lines; table rows M04, M06, M12.
- Evidence: Tongue2Speech's 15.93% is on vocalized speech from ultrasound alone, speaker-dependent (TaL1), scored by Whisper-Medium; Zheng et al.'s 43.114% is speaker-independent over TaL80 silent utterances and scored by ASR. The M06 line says only "one English speaker"; the M04 line omits speaker independence.
- Fix: add "vocalized, ultrasound only" to the M06 line and "speaker-independent" to the M04 line (about 40 characters).

### 15. Low: possible double counting in the unit-selection lineage
- Location: Appendix, M06 ("phone-HMM decoding then unit selection 3").
- Evidence: Ouisper (ICPhS 2007), the segmental vocoder (Interspeech 2008) and Speech Communication 2010 are successive reports of one recognition-plus-unit-selection system. The rules require deduplicating reports of the same experiment; if two share data and protocol, the share becomes 3 of 4 or 4 of 5. The verdict is unaffected.
- Fix: one clause in the Appendix stating that the three are distinct experiments (different corpora or protocols), or merge them and restate the share.

### 16. Low: appended M04 tally entry carries an unconfirmed state of the art
- Location: the slug-suffixed tally entry appended to the published M04 overt-to-silent table.
- Evidence: its state_of_the_art is a ledger candidate (a 2019 ECoG 25-word transcription result) marked as not confirmed, while the review and the slug-suffixed state-of-the-art key give Zheng et al. 2023 (43.114%), confirmed in text. The published table would show two different answers for this review.
- Fix: align the appended tally entry's state of the art with the confirmed Zheng et al. value, or drop that field from the appended entry.

## Counts
High 1, Medium 8, Low 7; 16 findings in total.
