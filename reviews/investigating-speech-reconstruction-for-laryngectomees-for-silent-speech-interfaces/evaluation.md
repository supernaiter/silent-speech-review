Evaluator: a language model separate from the writer

# Evaluation: Investigating Speech Reconstruction for Laryngectomees for Silent Speech Interfaces (Cao et al., Interspeech 2021)

Sources checked: target text and PDF (papers/isca-cao21_interspeech, ISCA Archive version, pp. 651-655; Fig. 2 bar order confirmed from PDF word coordinates: within each patient group the left bar is ATS and the right bar is RT-SSR+TTS); Wu et al. 2022 (arxiv-2209.06337); Vojtech et al. 2021 (PMC8740708); Gonzalez-Lopez et al. 2020 (arxiv-2012.15184); Kaushal et al. 2026 (doi-10.1002-lio2.70559); Dinh et al. 2020; Kim et al. 2017; Denby et al. 2011; Liu et al. 2016; both audit files; Crossref for all 42 DOIs and the arXiv API for both arXiv ids.

What holds: all target numbers (Fig. 2a/2b CMOS values, Table 2 MOS/MCD, Table 3 frame accuracies 69.06 / 45.84 / 28.47 / 18.23 / 13.43, 100/12/20 and 200/24/40 splits, 20 listeners, ages 57 and 71) match the paper. The 0.02-0.16 gap range is correct. The confound argument (patient-tuned recognizer against an unadapted direct model, Sec. 1 "directly tested with alaryngeal speech", Sec. 3.4) is correct and well placed. The Kaushal 2026 figures (20.2%, five listeners, reference speaker 14.9%) and the Dinh 2020 "two of four speakers" claim match their sources. The M06 counts (40 of 47; all 20 from 2017-2020) match the audit's classified population. Body is about 6,600 characters; English only; no pipeline words before the Appendix; `short` has no slot codes.

## Findings

1. **Major. The M06 state-of-the-art line and table cell are not like-for-like.**
   Text at fault: "direct EMA-to-speech reaches 18.5% listener WER on the same MNGU0 corpus in 2022 [[12]]" and the M06 cell "[[12]] (2022): 18.5% listener WER, MNGU0 EMA, direct mapping".
   Evidence: Wu et al. 2022 Sec. 4.1 use "12-dimensional features" (x and y of six points: jaw, lip and tongue), "concatenate them with estimated F0 sequences extracted using CREPE" from the reference audio, and "the original train-test split with 1,129 training utterances and 60 test ones". The target uses 4 points in 2D (24-dim with deltas), no F0 input, a 1,226/63/65 split, and reports MOS and MCD only, with no WER. Same corpus, but not the same input, split or metric. The rule allows a state-of-the-art cell only for the same task and condition.
   Fix: set the M06 cell to "–", or keep the line in the prose and name the differences: "18.5% listener WER from six EMA points plus F0 taken from the reference audio, a different split; the target reports no WER". See also finding 9.

2. **Major. The first Verdict sentence, `short` and `standing` call the paper "the first listener test" with no qualifier, but a study that did this appeared three months earlier.**
   Text at fault: "This paper [[1]] is the first listener test of speech synthesized from the articulation of people with a total laryngectomy"; `short`: "First listener test of speech synthesized from laryngectomees' tongue and lip movements"; `standing.at_publication`: "first of its kind".
   Evidence: Vojtech et al. 2021 (Crossref record created 2021-05-12; issue 18 June 2021; the target appeared 30 August 2021). In that study, four laryngectomy participants silently mouthed phrases, sEMG was recognized and turned into personalized synthetic speech, and 12 naive listeners rated it. In the paper's words, "Synthetic speech was significantly higher in acceptability and intelligibility than EL speech" (abstract). The [concurrent] label is correct and does not remove `ahead` against prior work. But an unqualified "the first", in the line readers see first, is wrong: the concurrent study used more patients, used silent articulation, and showed a clearer intelligibility gain.
   Fix: "is, among prior work, the first listener test …; concurrent work published three months earlier [[6]] did the same from sEMG in four electrolarynx users with silent mouthing". Apply the same qualifier in `short` and in `standing.basis`.

3. **Major. Reference [10] has a DOI that does not resolve and the wrong year.**
   Text at fault: "Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech & Language*, 2015, 36, 274-293. doi:10.1016/j.csl.2015.09.008".
   Evidence: doi.org returns "handle not found" (responseCode 100) for 10.1016/j.csl.2015.09.008. A Crossref title search gives 10.1016/j.csl.2015.03.005, CSL vol. 36, pp. 274-293, issued 2016-03. The audit note and extra.json already say "Hueber and Bailly 2016".
   Fix: set the DOI to 10.1016/j.csl.2015.03.005 and the year to 2016 in the .md, .bib and refs.json.

4. **Minor. The M12 prior population misses a patient-tested recognizer.**
   Text at fault: "of 52 earlier laryngectomy-motivated decoders, only two tested patients" (Verdict) and "49 of 52 …" (M12 section, Appendix).
   Evidence: Rameau, "Pilot study for a novel and personalized voice restoration device for patients with laryngectomy", Head & Neck 2020, doi:10.1002/hed.26057, epub 2019-12-26 (PubMed 31876090). It describes sEMG silent speech recognition in one total laryngectomee, so it is prior work and recognition only. It is not in the collection but is cited by the review's own state-of-the-art paper [4], by Cao et al. 2022 and by the IEEE Access review. Per the lessons, a decoder cited by the papers in use is counted even without source text. It does not overturn the synthesis-first claim.
   Fix: count it, giving "53 earlier … three tested patients, all with recognition only" <!--calc-->, and list it as having no source text in the collection.

5. **Minor. "Tested nobody" contradicts [5].**
   Text at fault: "49 of 52 earlier decoders naming laryngectomy as the use case tested nobody with one".
   Evidence: Gonzalez-Lopez et al. 2020, Sec. 4.1: "We also attempted to align PMA signals recorded from a female laryngectomy patient with a set of speech recordings made by her before losing the voice." A patient was recorded, but no result was reported for her. The Appendix handles this correctly; the M12 opening line does not.
   Fix: "49 of 52 … reported no result from a laryngectomy participant".

6. **Minor. "So the decoupling is new" is too broad.**
   Text at fault: "the three frame-synchronous predecessors synthesize with the same speaker's audio (Appendix), so the decoupling is new".
   Evidence: the same group's Wang et al. 2014 [11] recognized text from EMA and synthesized it with a generic TTS voice, needing no audio from the user. The review itself says so in the Appendix ("[[11]], phrase-level, generic voice"). Hueber et al. 2010 [8] also recognized first and then synthesized. Only the frame-synchronous version of the decoupling is new.
   Fix: "so frame-synchronous decoupling from the user's voice is new; text-level decoupling with a generic voice existed [[11]]".

7. **Minor. The M06 denominator leaves out studies the target cites.**
   Text at fault: "40 of 47 earlier articulatory-to-speech systems map directly" (section and table). The Appendix says "Four further direct-mapping studies cited by the target have no source text in the collection".
   Evidence: these are the target's refs. [21] Kello and Plaut 2004, [22] Cao et al. 2018, [25] Diener et al. 2018 and [30] Cao et al. 2019; two are same-group priors. The lessons require counting known studies that have no source text, not dropping them.
   Fix: "44 of 51" <!--calc--> (direct 44), with the four labelled as having no source text. Otherwise justify the narrower base in the Appendix.

8. **Minor. "While voicing" is stated as fact but is the reviewer's inference.**
   Text at fault: "Patients articulated while voicing with their alaryngeal mode (Sec. 2.1)"; M04 cell "Articulation while voicing with TEP or EL".
   Evidence: Sec. 2.1 says only that EMA "was recorded simultaneously with the audio data". Voicing follows from that and from the listener comparison against "the original alaryngeal speech" (Sec. 3.5), but the paper never says it outright.
   Fix: "EMA was recorded together with each patient's alaryngeal audio (Sec. 2.1, 3.5), so no condition is silent".

9. **Minor. A prior MNGU0 result on a shared metric is not used.**
   Text at fault: the M06 state-of-the-art paragraph, which compares only through WER, a metric the target lacks.
   Evidence: Liu et al. 2016 [42], Table 1: MCD 3.09 dB (DNN) on the MNGU0 test set from six EMA points. The target's ATS gives 5.21 dB and RT-SSR+TTS 5.82 dB (Table 2) from four points. MCD is the one metric the two share. Sensor count and MCD convention differ, so this is a bounded comparison, but it shows the healthy-data baseline was weak for its corpus.
   Fix: add one sentence giving both values and conditions, worded as not strictly matched.

10. **Minor. extra.json has a process-word key.**
   Text at fault: `"reused_published_table": true` in extra.json (M12 topic).
   Evidence: writer_lessons bans "published table" and "reused" in JSON.
   Fix: rename it to something like `"topic_table_extended": true`, or drop it.

Count: 10 findings (3 major, 7 minor).
