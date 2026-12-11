Evaluator: a language model separate from the writer

# Evaluation: Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling (Sharon & Murthy, Interspeech 2025)

Sources checked: target text and PDF (wiki `isca-sharon25_interspeech/source/sc_text.txt`, `sc.pdf`; same paper as `isca-sharon25-syllabic`), Sharon & Murthy SMM 2020 (`arxiv-2011.02195`), Sharon & Murthy Interspeech 2020 (`isca-sharon20_interspeech`), Lee et al. (`arxiv-2501.04844` and the arXiv API record), and Crossref records for every DOI in the review. I measured the Fig. 3 bars from a 400-dpi render of p. 2913: gridlines at 10/20/30/40, bar tops located by pixel, with an estimated error of about ±0.15 points.

Fig. 3 readings (without NA → with NA, %):
- Baseline: DS1 30.2 → 30.9; DS2 18.7 → 19.7
- BEST-ALL: DS1 32.2 → 33.5; DS2 22.0 → 23.2
- BEST-I: DS1 30.7 → 32.6; DS2 20.7 → 21.6

The per-pair gains are 0.7–2.0 points. The mean gain is about 1.3 for DS1 and about 1.06 for DS2.

The review's "about 33%" and "about 22%" BEST-I with-NA values are acceptable roundings of 32.6 and 21.6. Its "about 0.6 to 1.9 points per bar pair" is within reading error. These figures are correct.

Confirmed as correct:
- The Abstract/Conclusion give 1.8 (continuous) and 1.15 (isolated). Sec. 4.2 gives 2.13 (SD 0.7) for DS1 and 1.47 (SD 0.25) for DS2. The Introduction says the gain is largest "especially in continuous speech". The contradiction is real.
- SMM 2020 Sec. 4.5 places a non-activity label before and after the activity region on KARA ONE and reports 35.82% leave-one-subject-out on the 11 prompts.
- Interspeech 2020 Table 1 (EGI, intra-session) gives 43.8 / 45.6 / 49.4.
- The M06 tally is internally consistent: 9 + 1 + 2 = 12 classified, plus 5 unclassified, for 17 in total.
- Reference [18] does mismatch arXiv:2501.04844.

## Findings

1. **Major: the standing hides that the headline is below the authors' own earlier figure, and calls the unit set different without evidence.**
   - Text at fault: verdict.json `prior_best` says "...35.82% on the 11 KARA ONE prompts... different unit set". The Verdict says the headline "shares no measure with other work".
   - Evidence: DS1 is KARA ONE with 11 prompts, all monosyllabic (4 words and 7 syllables, Sec. 2.1). The paper's "syllabic units" on DS1 may well be those same 11 classes. Nothing in the paper says otherwise. The DS1 BEST-I bars, about 30.7 without NA and about 32.6 with NA, are about 3 points below the 35.82% that SMM 2020 reports for the same data, the same imagined-only decoding and the same non-activity labels <!--calc-->.
   - Evidence: the review also cites the authors' OJSP 2025 paper (first public 2025-01, so prior). It records that paper's abstract as reporting "25 cognitive units in continuous speech EEG". That is very likely the same IIT Madras continuous set as DS2, and the direct "without NA" pipeline. The review uses it only for the reference-[12] point and never as a standing comparator. Yet `basis` says "No earlier... study reports syllabic-unit accuracy on these data".
   - Fix:
     - Drop "different unit set".
     - State in the first Verdict sentence that the KARA ONE imagined-only figure (about 32.6%) is below the same authors' 2020 figure of 35.82% on the 11 prompts. Add that the unit set and partition may differ because neither is stated.
     - Name OJSP 2025 as the closest prior on the continuous set (25 units, per its abstract), and stop claiming that no earlier study reports the measure there.

2. **Major: "cite neither" is likely wrong, because target reference [16] looks like a garbled citation of the Interspeech 2020 paper.**
   - Text at fault: "...with an EEG activity detector the same year [3], and cite neither" (Verdict). Also "credits the silence detector to its reference 16, not to either 2020 paper" (M06 section).
   - Evidence: target [16] reads "A. Sharon, G. Balaji, M. Sharma, N. C. Lal, and A. Ramakrishnan, 'Sound production from eeg...', BSPC vol. 57, p. 101770, 2020". The target cites it for "EEG-based voice activity detection" (Sec. 1) and as the inspiration for its EEG VAD module (Sec. 3.2). Its first author is "A. Sharon", the year is 2020, the title opens with "Sound", and the topic is EEG VAD. All of this fits "The 'Sound of Silence' in EEG — Cognitive voice activity detection" (Sharon & Murthy, Interspeech 2020). The review's own audit lists [16] as matching no indexed publication. 10.1016/j.bspc.2019.101770 does not resolve at Crossref.
   - Fix: say that the paper credits its VAD to a reference whose authors, title and locator match no publication but whose description fits the authors' Interspeech 2020 paper. Say that the KARA ONE non-activity labels of SMM 2020 are not cited. Do not claim the authors cite neither paper.

3. **Major: the verdict's run-variation claim conflicts with the paper's own reported spread.**
   - Text at fault: "With no class count, chance level, partition or repeated runs (Sec. 2; Sec. 4.2), a gain of one to two points is not separated from run variation."
   - Evidence: Sec. 4.2 reports the gain as "mean 2.13%, SD 0.7%" (DS1) and "mean 1.47%, SD 0.25%" (DS2). Taken at face value, both means are several SDs above zero. The real problem is that the unit the SD runs over is unstated, and that the Sec. 4.2 means do not match Fig. 3. In Fig. 3, no DS2 bar pair exceeds about 1.3 points, yet Sec. 4.2 gives a DS2 mean of 1.47 with SD 0.25. The Fig. 3 DS1 mean is about 1.3, not 2.13 <!--calc-->.
   - Fix: replace the sentence with something like this. "Sec. 4.2 gives SDs of 0.7 and 0.25 without saying what they run over. Its means (2.13 and 1.47) are not reproduced by the Fig. 3 bars (about 0.7–2.0 points per pair, with DS2 at most about 1.3), so the size of the gain is uncertain." Add the Fig. 3/Sec. 4.2 mismatch to "Where the claims outrun the evidence".

4. **Minor: the gain bullet omits that Sec. 4.2 itself states 1.8 as the two-dataset average.**
   - Text at fault: "Gains are reported three ways: Abstract and Conclusion, 1.8 points continuous and 1.15 isolated; Sec. 4.2, 2.13 ... and 1.47 ..."
   - Evidence: Sec. 4.2 says "an absolute average accuracy gain of 1.8% over the state-of-the-art model". That equals (2.13+1.47)/2 = 1.80 <!--calc-->. So the Abstract's "1.8% ... continuous" appears to be the pooled average reassigned to one dataset. The 1.15 figure appears nowhere else.
   - Fix: add this sentence to the bullet. The contradiction finding stands.

5. **Minor: "partition not stated" ignores the paper's one statement about the partition.**
   - Text at fault: "partition not stated" (M03, M12, the Verdict "(Sec. 2...)").
   - Evidence: Sec. 2 says "performance metrics were assessed both at the individual subject level and across multiple sessions."
   - Fix: write "partition ambiguous: Sec. 2 says only that metrics were assessed per subject and across sessions". The question for the authors already covers this.

6. **Minor: the 2020 comparison mixes conditions.**
   - Text at fault: "match the 1.8-point gain of a plain non-speech label in 2020 and fall below the 7.8 points of the 2020 hierarchical detector [3]<!--calc-->".
   - Evidence: 1.8 is the intra-session EGI difference (45.6 − 43.8). 7.8 is the authors' own stated average improvement "for the inter-session case" across set-ups (Sec. 5.1). It is quoted, not the review's own arithmetic. The matched intra-session EGI difference is 49.4 − 43.8 = 5.6.
   - Fix: use 5.6 (intra-session EGI) <!--calc-->, or cite 7.8 explicitly as the authors' inter-session average and drop the calc marker from it.

7. **Minor: the review's reference [5] gives the wrong volume, and its body claim about [12] is overstated.**
   - Text at fault: ref 5 "*Signal Processing*, 2021, 180, 107910". Body: "carries the volume and article number of an unrelated Signal Processing article".
   - Evidence: Crossref has 10.1016/j.sigpro.2020.107910 as Signal Processing **vol. 181** (April 2021), article 107910. The target's [12] says vol. 180, so only the article number (and DOI suffix) matches.
   - Fix: set the volume to 181. Change the body wording to "carries the article number of an unrelated Signal Processing article".

8. **Minor: the reference [18] error is understated, and ref 7's venue is out of date.**
   - Text at fault: "Reference 18 gives arXiv:2501.04844 with an author list that does not match the arXiv record". Ref 7: "*arXiv preprint*, 2025".
   - Evidence: the arXiv record (first public 2025-01-08) lists Lee, Feng, Kommineni, Kadiri, Narayanan under the title "Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction". The target's [18] differs in both authors (Lee, Han, Poria, Chakraborty, Das) and title ("Eeg-based parallel decoding of listened speech into speech waveforms and phoneme sequences"). The work appeared at ICASSP 2025, doi:10.1109/ICASSP49660.2025.10887915.
   - Fix: write "an author list and title that do not match". Give ref 7 as ICASSP 2025 with that DOI, keeping the arXiv id.

9. **Minor: the wider reference-list problem and a Fig. 2/text inconsistency are left out.**
   - Evidence: beyond [12] and [18], the audit found [5], [10], [13], [14], [16] and [25] match no indexed publication. [37] duplicates [2] with a different year (2011 vs 2010).
   - Evidence: Sec. 4.3 gives mean imagination duration 2.1 s (female) and 2.5 s (male). But Fig. 2, captioned "Production Vs Imagination duration", places female points at about 2.6–3.7 s and male points at about 3.7–4.9 s on that axis. The axis is labelled "Avg time to perceive".
   - Fix: add one bullet in "Where the claims outrun the evidence" saying that six further references match no publication (count stated). Add one bullet on the Fig. 2 versus Sec. 4.3 duration mismatch.

10. **Minor: the M06 usual-approach wording does not fit two of the nine designs.**
    - Text at fault: "9 of 12 classified earlier speech-EEG decoders (Appendix) label the whole imagery window with its prompt".
    - Evidence: Clayton et al. 2020 labels heard and spoken windows as well. Lee et al. 2025 is a listened-speech sequence model trained with CTC against a phoneme sequence, not a prompt label for an imagery window. The Appendix wording ("whole imagery or stimulus window") is more accurate. Counting a CTC model under "labelled with its prompt" is debatable, because the blank token absorbs non-activity frames.
    - Fix: use "whole imagery or stimulus window" in the body. Either move Lee et al. to its own category (sequence model with CTC blank) and report 8 of 12 plus 1, or keep it and state the boundary in the body.

11. **Minor: the M06 table cell repeats the count.**
    - Text at fault: "Whole imagery window labelled with its prompt (9 of 12) (9)".
    - Fix: render it as "Whole imagery or stimulus window labelled with its prompt (9 of 12)", for example by removing "(9 of 12)" from the `field` string and letting the renderer add "(9 of 12)".

12. **Minor: M02 is incomplete for DS2.**
    - Text at fault: "Spoken- and articulation-phase EEG as support phases in training".
    - Evidence: DS2 support phases are listening (H2) and verbalization (S2), per Sec. 2.2 and Algorithm 1 ("Hear, Imagine, Speak").
    - Fix: "Spoken, articulation (DS1) or listening (DS2) phase EEG as support phases in training".

13. **Minor: banned wording appears in the Appendix.**
    - Text at fault: "2 full-text matches", "12 classified from their methods", "without text in the collection" (twice), and "the KARA ONE and full-text search".
    - Evidence: "full text", "classified from" and "without text" are on the banned list.
    - Fix: use "2 keyword matches in the paper texts", "12 classified by their methods", "with no source text available", and "the KARA ONE and keyword searches".

Count: 13 findings (3 major, 10 minor).
