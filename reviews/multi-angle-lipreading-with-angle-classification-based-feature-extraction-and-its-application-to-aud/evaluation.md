Evaluator: a language model separate from the writer

# Evaluation: multi-angle-lipreading-with-angle-classification-based-feature-extraction-and-its-application-to-aud (wiki pid mdpi-fi13070182)

Sources checked: target source text (wiki papers/mdpi-fi13070182/source/text.txt, Future Internet 13(7):182, published 15 July 2021; it is the target article itself, not a different version); Jeon and Kim 2022 (papers/pmc-9099765-mvlip, Tables 2 and 3, Sec. 3.1, 4.3); Petridis et al. BMVC 2017 (arxiv-1709.00443, Tables 2-3); Petridis et al. PRL 2020 (arxiv-1904.01954, Table 1, Sec. 6); Petridis et al. AVSP 2017 (arxiv-1709.04343, Sec. 5, Table 4); Lipper (arxiv-1907.01367, Table 1); Multi-Perspective LSTM 2021 (arxiv-2105.02802); Notic My Speech (arxiv-2006.08599); Crossref records for all DOIs in the reference list. check_review.py on the work dir: 0 FAIL, 0 WARN, body 6,914 characters.

Things the evaluator could confirm: all target numbers in the Verdict and M06 section (91.18 <!--calc--> = mean of 91.02/91.38/92.21/90.09; 90.95 for the conference version as tabulated by Jeon and Kim; 1.55, 4.08/3.41/3.69, 3.98/1.72/0.51/0.51, 0.32, 2.87 points). The Table 3 axes-swap claim is right: every column sums to 360 (12 test speakers x 10 phrases x 3 repetitions), rows sum to 360/342/278/459/361, and only the column reading fits the text ("misclassification ... particularly at 45°"). The oracle claim is right: "Ours without view classification" is the run "in which the classification result was correctly given" (Sec. 4.4.2), and it scores lower than the classifier run at 30°, 45° and 60° (Table 4). Values 91.8/87.3/88.8/86.4/91.2 are the 10-run means of arXiv:1709.00443 Table 2, so the attribution complaint about the target's reference 11 holds. Lee 2016 (Nov 2016), Han 2017 (ICIP, Sept 2017) and View2View (SLT, Dec 2018) all come before the March 2021 conference version. Lee is all-view training followed by per-view fine-tuning, Han is multitask phrase plus view (Petridis 2020 Sec. 6), and View2View is listed "with view classifier" in Jeon and Kim Table 3. So the M06 downgrade to standard is defensible.

## Findings

1. **Major. Standing "today" is wrong: a later per-angle phrase result above 92.60% exists, and it is in the source the review itself cites.**
   Text at fault (Verdict sentence 1): "which no later per-angle phrase result has passed (Appendix)". Also verdict.json `standing.today`: "unchanged: no later per-angle phrase result above 92.60% on this protocol [@jeon2022end]", and Appendix "[later] 0".
   Evidence: Jeon and Kim 2022 (Sensors 22:3597, the review's [4]) report their own model at 98.31/97.89/97.21/96.78% at 0/30/45/60° (mean 97.55%) in Table 2. Sec. 4.3 says "The results presented in this section correspond to the OuluVS2 dataset phrases" and claims a gain "over the previous SOTA results in all of the conditions". Sec. 3.1 says "we used the Phrase dataset ... the same data split as in other previous studies [21,22,31] ... Twelve speakers were used for testing". The audit excludes both copies of this paper (doi-10.3390-s22093597, pmc-9099765-mvlip) as "sentence-level task (TIMIT sentences), no phrase classification of its own". That reason is false: the paper names the ten phrases and uses no TIMIT data. The protocol does differ: the authors crop their own mouth regions, drop 90°, decode characters with CTC, label the metric "Top 10 Accuracy" without defining it, and give a garbled test-speaker list.
   Fix: include Jeon and Kim 2022 as [later] in the M06 population and name it in the Verdict and the State-of-the-art line. Either rate it as today's best on this split (97.55% over 0-60°) or reject it with the stated protocol differences (own mouth crops, CTC decoding, undefined "Top 10 Accuracy", no 90°). Do not claim that nothing later passed 92.60%. Update standing.today, the Appendix later count and the audit decision.

2. **Major. The paper is a journal article with no arXiv version, yet linkedin.txt exists in the work dir.**
   Text at fault: the file linkedin.txt ("Isobe, Tamura, Hayamizu, Gotoh and Nose (Future Internet, July 2021 ...").
   Evidence: <slug>.json has `arxiv_id: ""`. Under RUNBOOK.md, social posts are banned except for reviews of new arXiv papers, so linkedin.txt is written only for the arXiv-new route. The text also links the GitHub path instead of the prescribed short URL.
   Fix: delete linkedin.txt and do not log a pending LinkedIn post for this review.

3. **Minor. The prior best is compared one-sidedly, and the 0° gap uses the wrong prior.**
   Text at fault: "below the 92.60% of one network trained on all views ..." and "**State of the art:** Still Han et al. 2017 ... The paper is 3.98 points behind at 0°".
   Evidence: Han's values come second-hand from Jeon and Kim Table 3. That table carries two Han rows: 90.30/84.70/90.60/88.60 (mean 88.55, below the target) and 95.00/93.10/91.70/90.60. Only the 95.0% frontal value of the second row is confirmed by Petridis et al. 2020 Table 1, where Han has a "Max" column and no mean. The target reports a mean of three runs (Sec. 4.2), so the comparison sets a mean against a single reported value. At 0° the best prior is not Han: Petridis et al. 2020 (arXiv April 2019) report 95.6% max and 93.6% mean on frontal OuluVS2 phrases, and arXiv:1709.00443 reports 94.7% max.
   Fix: say that the 92.60% row is Han's multitask configuration as tabulated by Jeon and Kim and confirmed at 0° by Petridis et al. 2020, and that it is one reported value against the target's three-run mean. Give the 0° gap against 95.6% (Petridis et al. 2020 [11]), or limit the per-angle gap sentence to Han's numbers explicitly.

4. **Minor. "Label-matched" is the wrong word.**
   Text at fault: "The 1.55-point lead over per-angle BLSTMs (90.65% against 89.1%) [7] is not label-matched".
   Evidence: both systems use the same ten phrase labels. The mismatch is in the training data (multi-angle subsets plus digit sequences, Sec. 3.1.2 and 4.3, against 1050 single-view phrase utterances in [7]).
   Fix: "is not matched for training data".

5. **Minor. Lee et al. 2016 is presented as a single model trained on all angles.**
   Text at fault (M06 Usual approach): "one model trained on all angles (2: [5], [3])". Also Verdict: "training on all angles existed [5], [3]".
   Evidence: arXiv:1709.00443 Table 3 footnote: "In cross-view training, the model is first trained with data from all views and then fine-tuned with data from the corresponding view." Lee's reported numbers therefore come from per-view fine-tuned models.
   Fix: describe Lee as "pretraining on all angles, then per-angle fine-tuning", and keep Han as the only single all-angle model. The verdict stays standard.

6. **Minor. The noise contrast mixes up the training condition.**
   Text at fault (Verdict): "car-interior noise leaves audio-only accuracy at 95.83% or more, whereas 0 dB babble on the same corpus drops it to 28.4% [8]".
   Evidence: the audio model in [8] is trained on clean audio (Sec. 5: "the audiovisual system is trained with clean audio"). The target's audio model is trained with car noise at 0/10/20 dB (Table 2). The gap reflects both noise type and noise-matched training. The review mentions matched training only later, in "claims outrun".
   Fix: add "with a clean-trained audio model" after "28.4%", or state that the car noise was also in the target's audio training data.

7. **Minor. Author list of [7] is wrong.**
   Text at fault: "Petridis, S., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.”"
   Evidence: the arXiv:1709.00443 title page lists Stavros Petridis, Yujiang Wang, Zuwei Li, Maja Pantic. Jeon and Kim ref 24 agrees.
   Fix: "Petridis, S., Wang, Y., Li, Z., Pantic, M." Correct the .bib entry too.

8. **Minor. Lipper venue is wrong.**
   Text at fault: [12] "*arXiv preprint*, 2019. arXiv:1907.01367".
   Evidence: Crossref has it as Proceedings of the AAAI Conference on Artificial Intelligence 33 (2019), doi:10.1609/aaai.v33i01.33012588.
   Fix: give AAAI 2019 with the DOI and keep the arXiv id.

9. **Minor. The target itself carries a timing label.**
   Text at fault: reference 2 "... Target. Published 15 July 2021; ... [concurrent]". Also the Verdict's "[concurrent] conference version [1]".
   Evidence: prior/concurrent/later labels place other work relative to the target. The ICCSPA paper is an earlier version of the same work (the target's footnote says so), not concurrent work.
   Fix: remove [concurrent] from ref 2 and call [1] "its conference version (March 2021)" without the label.

10. **Minor. The quotes change case.**
   Text at fault: "Clarified the effectiveness of view classification" (Sec. 5) and "Significant AVSR accuracy in noisy environments" (Sec. 1).
   Evidence: the paper reads "we clarified the effectiveness of view classification and feature extraction from pre-trained angle-specific models" and "achieve significant AVSR accuracy in noisy environments" (both lower case, mid-sentence).
   Fix: quote in lower case with a leading ellipsis, or quote the full clause.

11. **Minor. A reference-list prior has no recorded decision.**
   Text at fault: Appendix, "6 cited by the target or by read papers". In the audit's cited-absent list, target references [15]-[21] and [23]-[30] are decided, but [13] (Sahrawat et al. 2020, "Notic My Speech") has no entry in that list.
   Evidence: arxiv-2006.08599 is in the wiki. It reports viseme error rates with multi-view input (Table 2) and no per-angle phrase accuracy, so it is correctly outside the population, but the decision is not recorded as one.
   Fix: add an exclude entry for target reference [13] (viseme error rate, multi-view input at test). No count changes.

Count: 11 findings (2 major, 9 minor).
