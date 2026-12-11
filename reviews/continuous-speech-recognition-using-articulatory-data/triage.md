# Triage: Continuous Speech Recognition Using Articulatory Data

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Duchnowski et al. 1994 (Sec. 4): "Error rate reduction varied from 30% for clean data to 37% for noisy speech" on continuous spelling with lip images; Dupont and Luettin 1998 is continuous AV recognition, cited by the target (Sec. 6.4). Neither uses internal articulators. | Verdict sentence 1 bounded to internal articulation; M05 sentence naming both; Appendix boundary lists lip-image recognizers as excluded; refs added; standing basis. |
| 2 | accept | Zlokarnik, Eurospeech 1993, Table 1 (page image): ACOU 89.4/83.3, ACOU+ART 96.9/91.1, speaker-dependent, 165 nonsense words; doi 10.21437/Eurospeech.1993-497 resolves to the title. | Population 3 prior; isolated words 3 of 3, continuous 0 of 3; slots M05 n=3, matched=3; Verdict "three earlier gains"; Appendix; standing prior_best. |
| 3 | accept | SPS5 abstract 03: articulatory PCA vector "relatively poor ... when compared with a standard acoustic feature vector". The PCA quote the evaluator gives is not in the abstract, so it is not used. | Included as [concurrent] same-group; M05 sentence; Appendix; reference added. |
| 4 | accept | Canevari 2015 Table 3 caption: msak0 values "previously obtained ... ([8])". | State of the art reworded "re-report their group's msak0 result"; "five folds" dropped for msak0; Badino et al. 2016 recorded as open item in verification_status. |
| 5 | accept | Uraga and Hain Table 3: Art42 36.2, Art57 29.9, MFCC39 30.0. | Verdict and M05 reworded as inference with the 36.2% EMA-only value. |
| 6 | accept | Frankel et al. 2000 is phone classification with segments given, same lab. | "replicated" replaced by "saw the same direction". |
| 7 | accept | The change is the sensor set; the decisive step is the continuous-speech demonstration. | M05 sentence reworded. |
| 8 | accept | Sec. 1 promises a speaker-independent state-of-the-art baseline; all experiments are speaker-dependent (Sec. 6, 7). | First bullet of "Where the claims outrun the evidence". |
| 9 | accept | Ref 3 note contradicted the Appendix; "(new topic)" and "every one decided" were process wording. | Reference notes for [Zlokarnik 1995] and [Soquet] rewritten; Appendix wording removed. |
| 10 | accept | Paper states two speakers, speaker-dependent, overt read TIMIT sentences, five-fold jackknife. | Row `en` fields filled (task, speaker, session, mode, vocabulary, key_result). |
| 11 | reject | check_review.py counts the body from the first heading to the Appendix as written, excluding the inserted table: 6,547 characters after triage, within 2,500-7,000. | none |
