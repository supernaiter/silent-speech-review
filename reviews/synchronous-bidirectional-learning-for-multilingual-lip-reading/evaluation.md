Evaluator: a language model separate from the writer

# Evaluation: synchronous-bidirectional-learning-for-multilingual-lip-reading (arxiv-2005.03846)

Sources checked: target text (arXiv v4, wiki) and the v1 PDF (arXiv, 8 May 2020; Tables 3/4 of v1 = Tables 4/5 of v4, same values 87.32% / 56.85%, so the first-public numbers are used correctly); LRW-1000 dataset paper (arxiv-1810.06990); MS-TCN (arxiv-2001.08702); Courtney 2019 (arxiv-1904.04817); Weng & Kitani 2019 (arxiv-1905.02540); Wang 2019 (arxiv-1908.11618); SyncVSR (arxiv-2406.12233, Table 1); SwinLip (arxiv-2505.04394, Table 10); the M03/M06 audits; Crossref for all 21 DOIs (all resolve to the stated titles). check_review.py: 0 FAIL, 1 WARN (read budget), body 6,970 characters.

Arithmetic verified: 87.32-85.3 = 2.02; 56.85-45.24 = 11.61; 87.32-84.63 = 2.69; 56.85-53.29 = 3.56; error reductions 17.5% and 7.6%; 83.0-76.22 = 6.78; 81.03-76.22 = 4.81; language token +1.14 / +0.54; 87.32-85.02 = 2.30; 93.2-87.32 = 5.88. Dates: MS-TCN arXiv 2001.08702 (23 Jan 2020), Zhang RoI 2003.03206, Zhao MIM 2003.06439 (38.79%), Luo PCPG 2003.03983 (38.70%), Xiao 2003.05709 (41.93%) are all [concurrent] (within 2019-11 to 2020-11); labels are right.

## Findings

1. **Major. The toneless-homophone confound is contradicted by how LRW-1000 defines its classes; the standing caveat rests on the wrong reason.**
   Text at fault: Verdict "Both leads come from one model trained on both datasets and scored by phoneme-string match (Sec. 4.1), so neither is like-for-like with the word classifiers of Table 5."; claims bullet "Mandarin phonemes carry no tones (Fig. 1), so toneless homophones count as correct; the 11.61-point lead mixes model gain and scorer difference"; Question "How many LRW-1000 classes share a toneless phoneme string"; `short` "scoring by phoneme string and extra training data blur the lead"; linkedin.txt "The headline lead also mixes scorers ... the Mandarin phonemes carry no tones."
   Evidence: the LRW-1000 paper states "Each class corresponds to the syllables of a Mandarin word composed of one or several Chinese characters" and the data cover "286 Chinese syllables" (Abstract; Sec. 1), i.e. classes are defined by (toneless) syllable strings, so a toneless phoneme string does not merge classes that the benchmark keeps apart. On LRW, an exact match of a freely decoded phoneme string is at least as strict as closed-set top-1 (output can fall outside the 500 words). The metric is therefore the same quantity on the same test clips (one word per clip, correct iff the class is identified), with an open-vocabulary output that, if anything, penalises the target. Answer to the standing question: not "no shared measure"; "new best" stands. What is not like-for-like is the training data: one model sees LRW plus LRW-1000, as Courtney 2019 (85.2%, LRS2 pre-training) and Zhang 2019 (83.7%, LRS2+LRS3 pre-training) saw extra data.
   Fix: keep `at_publication` "new best" and rewrite the caveat as "new best with extra training data": "Both figures come from one model trained on both datasets, so the comparison with single-dataset classifiers in Table 5 is an extra-data comparison; the phoneme-string scorer is no more lenient than top-1, because LRW-1000 classes are themselves syllable strings [LRW-1000]." Delete the toneless-homophone bullet (or replace it with a question on how out-of-vocabulary strings and syllable-to-phoneme mapping collisions are scored), change the `short` to "extra training data qualifies the lead", and drop the scorer sentence from linkedin.txt. Cite [17] for the class definition.

2. **Major. "Today" anchor for LRW-1000 uses a different condition from the target.**
   Text at fault: Verdict "today LRW stands at 93.2% [4] and LRW-1000 at 59.41% with word boundaries [5] (both [later])"; linkedin.txt "59.41% on LRW-1000 with word boundaries".
   Evidence: the target uses no word-boundary input. SwinLip Table 10 gives 48.09% without word boundaries (video only) and 59.41% only with word boundaries; SyncVSR Table 1 gives 58.2% on CAS-VSR-W1K (no WB column; SwinLip lists it under audio-aided "auxiliary techniques", not under WB). The same-condition anchor is 58.2% (audio-token training targets) and, for video-only training, 48.09%; against the latter the target's 56.85% still leads, which is itself worth stating.
   Fix: "today LRW stands at 93.2% and LRW-1000 at 58.2% without word-boundary input, both with audio-token training targets [4] ([later]); the best video-only classifier without word boundaries reaches 48.09% [5]<!--calc-->". Mention 59.41% only as the word-boundary figure, in the M06 state-of-the-art line where it already is.

3. **Minor. Standing at publication names only [concurrent] anchors; the strictly prior anchors are missing from the body.**
   Text at fault: Verdict first sentence (only MS-TCN 85.3% and Zhang 45.24%).
   Evidence: before 2019-11, the best LRW figures are 85.2% with LRS2 pre-training (Courtney 2019, already [12]) and 84.07% without extra data (Weng & Kitani 2019, [19]); the best LRW-1000 figure is 38.19% (LRW-1000 paper, [17]; Wang 2019 36.91%). Rule 6 asks for the best prior comparable result.
   Fix: add "(prior to 2019-11: 85.2% with LRS2 pre-training [12] and 38.19% [17])"; the concurrent margins can stay.

4. **Major. Appendix "further studies" cite records outside the stated population, including an ECoG synthesis paper, and contradict the Appendix's own claim.**
   Text at fault: "every record of the M06 topic table maps onto this population" and "Further studies in this topic table: [13] ... [24]".
   Evidence: [22] Angrick 2019 (speech synthesis from ECoG), [13] Wand 2016 and [14] LipNet (GRID), [23] Koumparoulis 2017 (in-house AV data) contain no LRW or LRW-1000 experiment (0 mentions of "LRW" in their text); [16] Afouras 2018 is excluded in this review's own dated population ("sentence-level LRS2 decoder; LRW used only for front-end pre-training"). They support no statement and make the population look contaminated.
   Fix: delete [13], [14], [16], [22], [23] from the Appendix and references (renumber), and delete "every record of the M06 topic table maps onto this population" or restrict it to the LRW / LRW-1000 records. Keep only in-population works that a count or an anchor uses ([15], [17], [18], [19], [20], [21], [24] may stay as named members of the 19 prior / 12 concurrent decoders; better, say what each is for). [25]-[27] are relevant (later multilingual decoders) and should move into the M03 state-of-the-art line (finding 7).

5. **Minor. The "weak baseline" point holds only for LRW and compares across scorers.**
   Text at fault: Verdict "Its gain starts from a baseline 6.78 points below the 2017 ResNet-LSTM [8]"; M03 "the baseline sits 6.78 points below the 83.0% ResNet-LSTM [8], so the 4.81-point gain is untested on a competitive front end".
   Evidence: on LRW-1000 the monolingual baseline is 41.83% (Table 3), above every prior result (38.19%, [17]) and above concurrent MS-TCN (41.4%); the review's own finding 1-style scorer argument also says LRW top-1 and phoneme-string accuracy are different scorers.
   Fix: "On LRW the monolingual baseline (76.22%) sits 6.78 points below the ResNet-LSTM [8]; on LRW-1000 it (41.83%) already exceeds every prior result [17], and joint training adds 2.75 points there<!--calc-->." Keep the equal-data control point, which is correct and the stronger objection.

6. **Minor. M03 novelty: credit the authors' own claim, and the "ahead" stands.**
   Text at fault: "Joint English-Mandarin training (M03) is ahead as a first demonstration at benchmark scale (Appendix)".
   Evidence: counterexample hunt: no lip-reading text decoder first public before 2019-11 in the collection trains on two languages (keyword search over the collection for multilingual / cross-lingual / bilingual / cross-language / two languages / language-independent with lip-reading terms returns only perception studies, video-to-speech (Kumar 2018/2019 Lipper), and Kumar 2019 GANs); no joint LRW + LRW-1000 training before May 2020 was found (MS-TCN, Zhang, Zhao, Xiao all train per dataset; Ma et al. 2022 and Zinonos 2023 are [later]). Verdict confirmed. The authors themselves claim it: "multilingual lip reading, which has not been considered before to the best of our knowledge" (Sec. 1) and "explore the possibility of multilingual synergized lip reading with large scale datasets for the first time" (Sec. 5).
   Fix: add "as the authors state (Sec. 1, Sec. 5)" to the M03 sentence so the first-demonstration claim is credited to them and confirmed by the Appendix.

7. **Minor. M03 state-of-the-art line names a single-language system.**
   Text at fault: "single-language SyncVSR (2024, [later]) reaches 93.2% and 58.2% [4]".
   Evidence: the state of the art for one model serving several languages is the later multilingual VSR work already in the references ([25] Ma 2022, [27] Zinonos 2023, [26] MuAViC).
   Fix: "Later shared multilingual visual speech recognisers train one model on several languages at sentence level [25], [27]; none uses LRW-1000." Keep the table cell "–" (different task).

8. **Minor. M06: the origin of the mechanism is an inference, and the lineage is wider than one paper; the "ahead" stands.**
   Text at fault: "though the mechanism comes from uncited translation work [6]"; "Synchronous bidirectional decoding was published for translation a year earlier [6]".
   Evidence: the target cites no right-to-left or bidirectional decoding work (References 1-25; [25] is Zhou et al. multilingual ASR, not SB-NMT). The design and name match Zhou, Zhang & Zong (TACL 2019, arXiv 1905.04847), but borrowing is an inference. Counterexample hunt for lip reading / AVSR: Petridis 2018 [15] and Stafylakis 2017 [8] use bidirectional recurrent encoders, not two-direction decoders; WAS [10] and Zhang 2019 [11] decode left to right only; the collection search found no earlier lip-reading decoder with both directions. Earlier two-direction decoders exist in speech recognition and translation (e.g. forward-backward attention decoders in ASR, Mimura et al., Interspeech 2018; target-bidirectional agreement in NMT, Liu et al., AAAI 2016), which strengthens the missing-citation point without touching the lip-reading "ahead" (by design and by a matched +2.69 / +3.56 gain on two benchmarks, well above the ±0.1 run spread SyncVSR reports on LRW).
   Fix: "the design matches synchronous bidirectional decoding from translation [6], which the paper does not cite". Optionally note that two-direction decoders were also used in speech recognition before 2020.

9. **Minor. Date interval.**
   Text at fault: "Table 5 omits MS-TCN [2], public four months earlier".
   Evidence: arXiv 2001.08702 v1 23 Jan 2020; target v1 8 May 2020: about three and a half months.
   Fix: "public three and a half months earlier<!--calc-->".

10. **Minor. Bibliographic detail.**
   Text at fault: ref [19] "British Machine Vision Conference (BMVC), 2019. doi:10.48550/arXiv.1905.02540".
   Evidence: the DOI is arXiv's DataCite DOI, not a BMVC DOI; [24] is dated 2016 (ACCV 2016) while the LNCS DOI is issued 2017 (acceptable).
   Fix: drop the arXiv DOI from [19] and keep the arXiv id, or give the BMVC proceedings link.

11. **Minor. linkedin.txt.**
   Evidence: it matches the review (87.32% / 56.85%, 93.2%, 2.69 / 3.56 points, 19 earlier decoders, SB-NMT not cited, M03 first at benchmark scale) and links to https://nao-ki-mura.com/r/linkedin/reviews/synchronous-bidirectional-learning-for-multilingual-lip-reading, the correct pattern. It carries the two major errors above.
   Fix: replace "59.41% on LRW-1000 with word boundaries" with "58.2% on LRW-1000 without word boundaries"; replace the last two sentences on scorers and tones with "The headline lead also rests on extra training data: one model saw both datasets."

Checked and correct: M06 counts (19 prior: 17 word classification, 2 left-to-right sequence decoders; 12 concurrent: 1 left-to-right), 41-hit absence check, M02 19/19 word labels, the TM-ML-BD-Flag vs SBL-All-Flag matched comparison (same data, targets, flag, C-Bi entropy selection, Sec. 3.3, Tables 3-4), the LRS2/LRS3 claim (Sec. 4.3), "both the quantity and the diversity" quote (Sec. 4.2), "three or more" (Sec. 5) with the authors' own dataset caveat (Sec. 4, Sec. 5). No banned or pipeline vocabulary before the Appendix; English only; M12 has no section; `short` has no slot codes.

Count: 11 findings (3 major: 1, 2, 4; 8 minor).
