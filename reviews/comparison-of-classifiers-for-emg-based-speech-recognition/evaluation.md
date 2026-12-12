Evaluator: a language model separate from the writer

# Evaluation: Comparison of Classifiers for EMG based Speech Recognition (doi:10.1088/1742-6596/1438/1/012032)

Sources checked: target PDF text layer (wiki source/sc_text.txt, sha256 2ee4b7bb...739d, incl. figure labels of Figs. 3-6 and reference list [1]-[25]); Maier-Hein et al. 2005 (wiki source, Secs. 3.3, 4, 4.3, Table 5); Dobrucki et al. 2016 (wiki source, Secs. 4-5, Table 3); Kurotaki et al. journal version (doi-10.1002-aisy.70440) and Research Square preprint (doi-10.21203-rs.3.rs-7777281-v1); PubMed abstract of the 2017 MBEC paper (PMID 29134413); Crossref records of all seven DOIs; audit/extra.json population.

Confirmed without finding:
- Text vs Fig. 4: Sec. 3 says NM silent "(31.52%)"; the Fig. 4 data label is 37.52. The review reports this correctly and puts it in the right place.
- The 2017 MBEC paper is not in the target's reference list ([1]-[25]). The PubMed abstract supports every number and protocol item the review takes from it: ten subjects, 11 Thai number words, audible and silent, five positions, 22 features, top nine per criterion, four classifiers, 10-fold CV, D_FLDA features + LBN best at 93.25 / 80.12%. "Online 2017-11-14" is correct (PubMed "Epub 2017 Nov 14"), so it is a prior.
- All figure values and differences check out: 2.19, 1.95, 0.20, 8.47, 3.24, 0.94, and 8.47/2.19 = 3.9, which is "nearly four times". The 20% tone chance is right for five balanced tones.
- M12 `not_reported` and M13 `not_reported` can be defended. Sec. 2.4 gives the 10-fold split, but nothing says which data the RES-index ranking (Sec. 2.3) used, and no spread is reported. Fig. 6 gives times with no hardware, no phase and no ANN or SVM settings. Both notes name the missing item.
- M06 `standard` holds. The design (classical classifiers on hand-crafted features) is the majority design before 2019-07 under any reasonable counting, and the group itself had already compared classifiers on this corpus.
- Every DOI matches its title, venue and year in Crossref (10.1088/1742-6596/1438/1/012032, 10.1109/ASRU.2005.1566521, 10.1007/s11517-017-1723-x via PubMed, 10.1002/aisy.70440, 10.21437/Interspeech.2010-382, 10.5772/60467, 10.1109/ECTICON.2013.6559639).
- Body is about 5,600 characters without the generated table, so it is within range. The Verdict has 5 sentences. No banned wording before the Appendix ("wiki" appears only in reference links).

## Findings

1. **Major: the standing comparison is not like-for-like, and the same-corpus comparator is presented more firmly than an abstract allows.**
   - Text at fault (Verdict sentence 1, standing.basis, Appendix): "98.1% audible and 96.8% silent on ten English digits over three speakers [2], and 93.25% and 80.12% on these same Thai recordings"; "the closest matched digit study"; "matched earlier anchor [2]"; ref. 2 note "matched digit anchor".
   - Evidence on Maier-Hein et al. 2005: their Table 5 uses a different language, vocabulary and corpus (ten English digits, not 11 Thai number words). It has three speakers who had practised non-audible speaking (Sec. 4.3 credits S2's experience), not ten. It records one audible and one non-audible session per speaker under the same electrode placement, with round-robin testing on 30 training exemplars per word, and uses seven channels and an HMM. No condition is shared beyond "isolated digits from surface EMG". It is a reasonable context figure, but calling it "matched" contradicts the rule against comparing results across protocols as if they were like-for-like.
   - Evidence on the 2017 paper: it is the only same-task, same-data comparator, and it was read only at its abstract. (a) "These same Thai recordings" is an inference: the abstract gives the same counts and protocol, not the identity of the data. The JSON verification_status says it is inferred, but the body states it as fact. (b) The 2017 best of 93.25 / 80.12 is the top of 14 criteria × 4 classifiers = 56 configurations<!--calc-->, while 2020 reports the top of 8 classifiers on one feature set. (c) The silent gap is 0.94 points with no spread on either side.
   - Fix:
     - (i) Call Maier-Hein "the highest earlier digit result, on a different corpus (English, three practised speakers, same-session test)", not "matched", and say the languages and vocabularies differ.
     - (ii) Word the corpus identity as an inference, for example "apparently the same recordings (same subject count, words, modes, sites, 22-feature pool and 10-fold protocol)".
     - (iii) Say that the 2017 figure is the best of 14 criteria × 4 classifiers.
     - (iv) Either state the silent mode as level within one point (0.94) and keep "below the best" on the audible 3.24-point gap, or obtain the 2017 full text before resting the standing on it.
   - Kurotaki can stay as the "today" figure, since its conditions are stated (30 words, three subjects), but see finding 6.

2. **Minor: an inference from the 2017 abstract is stated as fact.**
   - Text at fault (M06): "swaps the feature criterion, from one tied to the FLDA classifier [3] to the RES index (Sec. 2.3) ... It compares classifiers on the weaker of the group's two feature sets."
   - Evidence: the abstract lists 14 criteria and names only the winning one (D_FLDA). Whether the RES index was among the 14, and how it scored there, cannot be seen from the abstract. The 3.24 / 0.94 gaps mix the feature criterion and the classifier set, so they do not establish that the RES features are "weaker".
   - Fix: "and uses RES-index features rather than the D_FLDA-selected set that gave the 2017 best [3]; its best scores are 3.24 and 0.94 points lower<!--calc-->". Drop "weaker of the group's two feature sets", or attribute it to the 2017 full text once that has been read.

3. **Minor: Dobrucki et al. are misrepresented.**
   - Text at fault (M06): "What it does show agrees with Dobrucki et al. [6]: linear rules match a small network at a fraction of the computing time."
   - Evidence: Dobrucki et al. compare a Bayes network, naive Bayes and an MLP. None of these is a linear discriminant, and the paper reports no computing time. Its Table 3 has the MLP 12-17 points below the Bayes network on words (80.52 / 84.42 vs 97.40 / 96.10%). They also use one speaker, one session and eight Polish words. Only the authors' own wording ("considerably insignificant", Sec. 5) agrees.
   - Fix: "Dobrucki et al. likewise called the differences among their three classifiers insignificant [6]". Delete the linear-rule and computing-time attribution.

4. **Minor: the speaker-spread argument does not apply to a paired comparison.**
   - Text at fault (Where the claims outrun): "Speaker spread is larger: Maier-Hein et al.'s three speakers range from 93.5% to 99.8% silent (Table 5 of [2])."
   - Evidence: how much speakers differ from each other in one study says nothing about the variance of a within-speaker difference between two classifiers on the same folds. That difference could be consistent even when between-speaker spread is large. The valid point is the target's own omission: no per-speaker or per-fold values are given (Figs. 3-5 are means), so the 2-point leads cannot be tested.
   - Fix: replace the sentence with "With no per-speaker or per-fold accuracies (Figs. 3-5), the 2-point leads cannot be tested against their spread."

5. **Minor: the usual-approach tier is overstated, and some member locators are wrong.**
   - Text at fault (Appendix, slots.json M06): "23 of 40 (confirmed, unique studies)", `matched_tier: "confirmed (unique studies)"`.
   - Evidence: 13 of the 23 have no source text in the collection. These are Sugie 1985, Morse 1991, Chan 2001, Jorgensen 2003, Manabe 2004, Lee 2008, Zhou 2009, Srisuwan 2013, Kubo 2013, Topalović 2015, Srisuwan 2018 (abstract), Khan 2018 and Jong 2019. Three of them are classified "from the title". Only 10 of 23 come from read source text.
   - Several member ids carry locators the target does not have. The target has four sections, yet members cite "target Sec. 6.2" (zhou2009, khan2018), "target Sec. 2.3" (lyu2014) and "target Sec. 1" for works the target never cites (khan2018, jong2019, soon2017, kubo2013).
   - Fix: give the tier split, for example "23 of 40 (10 from source text, 13 labelled from abstracts or citations)". Correct the locators to "topic table" or to the target's reference number. The verdict is unaffected: 10 with source text against 3 deep networks.

6. **Minor: the state-of-the-art year does not match the value.**
   - Text at fault (M06 State of the art and the table cell): "97.2 ± 1.3% ... (2025) [4]".
   - Evidence: the 2025-11 Research Square preprint reports 94.3% on the same 30 words. The 97.2 ± 1.3% figure is only in the 2026-06-09 journal version (Abstract; Fig. 4c).
   - Fix: write "(2026)", or give 94.3% for 2025.

7. **Minor: M12 and M13 are listed as incidental but have no component section.**
   - Text at fault: plan.json / JSON "incidental": ["M12", "M13"]. The body has only `### M06`.
   - Evidence: the format requires one `###` per changed or incidental component.
   - Fix: reclassify M12 and M13 as inherited, keeping them as table cells with not_reported and the existing notes, or add short sections. The first option fits the M12 rule better, because the leakage question is already raised under the claims.

8. **Minor: the tone-uniqueness point over-reads the target.**
   - Text at fault (M06): "which undercuts the claim that tone-bearing word recognition is a challenge specific to this study (Sec. 1)".
   - Evidence: Sec. 1 itself cites the 2013 tone work [20] in the next paragraph. "Unique to this study in the context of EMG speech recognition" plainly refers to the group's Thai line of work, not to this paper against the group. Reference [7] has no source text in the collection.
   - Fix: "Thai tone classification from EMG with an ANN was already reported by the group in 2013 [7]; the tone task is not new to this paper."

Count: 8 findings (1 major, 7 minor).
