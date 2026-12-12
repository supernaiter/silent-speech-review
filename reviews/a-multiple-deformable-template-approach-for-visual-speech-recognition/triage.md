# Triage: A Multiple Deformable Template Approach for Visual Speech Recognition

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The Appendix showed 0 prior decoders choosing among per-shape templates, so "3 of 10 used templates" was the wrong reason for standard. Yuille 1991 (author PDF, Fig. 6 and the initialisation discussion) uses one mouth template for open and closed mouths, and his "several deformable templates off in parallel" are copies of one template at different starting places. The recounted population has 0 of 15 with the design. M06 is now ahead by design; the 88-token test is kept as a separate evaluation finding. | Verdict; M06 section; slots M06; extra verdicts |
| 2 | accept | Abstracts: Hennecke et al. 1994 and Silsbee 1994 report no recognition result, so they are moved to trackers outside the denominator. Rao and Mersereau 1994 fits a closed-form lip model and reports 85% on two words. Hennecke et al. 1995 is a template-based speechreading system. Bregler and Omohundro 1994 constrains tracking during recognition with a learned surface. Added from descriptions: Petajan 1984 (survey chapter in the collection), Petajan 1988, Yuhas 1989, Goldschen 1993 and Mase and Pentland 1991. Recount: 15 prior decoders; 7 pixel/codebook, 3 geometry, 3 fitted lip model, 1 optical flow, 1 conflicting. | Usual approach; Verdict; table cell; Appendix; audit |
| 3 | accept | Vogt Sec. 3.3: about 96% with the preferred classifier, best epoch 97.48%, up to 5% epoch spread. Sec. 4.1 postpones use of state data. Sec. 4.3: 87.5% is the overall maximum over configurations. | State of the art line; Verdict |
| 4 | accept | Vogt cites the target once (Sec. 4.1) and his model adds parts per state. | Verdict; M06 section |
| 5 | accept | The target lists Luettin's active-shape-model chapter in Sec. 2. | M06 section |
| 6 | accept | The archetype matcher is described in Sec. 3.2, not Sec. 3.1. | Verdict; claims |
| 7 | accept in part | The paired-design point is applied. M12 stays not reported, because the talker count and classifier are missing; the cell now names what is not stated. | Claims section; slots M12 |
| 8 | accept in part | Silsbee and Bovik 1996 (concurrent, same group) reports "two small phoneme discrimination tasks" in its abstract; whether they are the same consonants is not stated. The standing basis now mentions it, and it is added as a question. | Standing basis; Questions; refs |
| 9 | accept | Cut the repeated last Verdict sentence and the second next-step bullet; body 6,824 characters. | Body |
