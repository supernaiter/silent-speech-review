# Triage: Deep Multimodal Learning for Audio-Visual Speech Recognition

Verdicts unchanged: M06 standard, M12 behind (basis narrowed to decoding). 21 applied, 4 rejected, 0 unverified.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1a (H1) M12 rule: name same-setting priors and best one | applied | Potamianos et al. 2001 Sec. 3 (26 additional test subjects, decoded WER; note q2); Potamianos and Neti 2003 Table 2 caption (WER; q6); Marcheret et al. 2004 Table 1 (WER; m3); 43 of 70 prior AVSR decoders name word-level decoding (rerun with fixed regex) | Verdict sentence 3; M12 evidence paragraph; M12 audit `classified_on_reading.same_setting_ibm_multispeaker_read` and `rule` |
| 1b Krone and Talle as context only | applied | Krone Sec. 2 "one speaker. This leads to 25 word classes" (kr1); Talle Sec. 2 "by one speaker", 1255 letter-words (ta1) | M12 evidence; audit `context_not_comparable`; refs notes |
| 1c P2003 held-out tuning on 50-subject digit STU subset; P2000 multi-subject | applied | P&N 2003 Sec. 3 "A 50-subject subset ... connected-digit" (q7); P2000 Sec. 6 "Data from all 260 subjects are present in all three sets" (p4) | M12 evidence; clean-speech claim bullet |
| 1d Drop run count from basis | applied | Run variability 11 of 70 by mention, 4 on reading; USR 2.0 main runs "We fix seed to 42." (u2) | M12 evidence ("not yet usual"); verdict basis now decoding |
| 1e Drop speaker disjointness (M11 double count) | applied | Kept only in M11 (not_reported) | Verdict; M12 evidence |
| 1f Replace "Four read priors meet the held-out condition" | applied | See 1a | M12 evidence |
| 2 (H2) USR 2.0 three seeds only in appendix Table 13 | applied | Table 13 "USR 2.0 50 36.2±0.5 3.0±0.1 2.9±0.1" (u3); "We fix seed to 42." (u2) | M12 state of the art; slots M12 `sota`; M12 audit `state_of_the_art_<slug>` (value 2.9 +- 0.1) |
| 3 Huang and Kingsbury 2013 as closest prior to approach one | applied (in M06, not the Verdict, for the body limit) | Ninomiya et al. 2015 Sec. 1 "combining mid- level features obtained from single modality DBNs" (ni1); Liu et al. 2019 Sec. 1 "21% relative over HMM models on the 5.3 hours" (li1); not in target reference list (t64) | M06 evidence; refs ninomiya2015integration, liu2019exploiting (Crossref DOIs checked); M06 audit `uncited_prior_not_in_wiki` |
| 4 Miyajima 2000 model-dependent weights; class-dependent count | applied | Miyajima Abstract "model-dependent stream weights ... GPD" (mi1); regex extended to "model-dependent": 6 mentions, 2 designs (Miyajima, Karpov) | M06 evidence ("nearest priors"); Appendix M06 counts; ref miyajima2000audiovisual (DOI 10.21437/ICSLP.2000-446) |
| 5 Capacity and initialisation confound; protocol basis; needs-next control | applied | Target Sec. 3 unimodal stacks of 1,024 units vs 500/600-unit bilinear networks, random initialisation (t72, t67) | M06 evidence sentence; M06 verdict line ("no matched no-bilinear control, one corpus"); needs-next bullet 1; slots M06 note |
| 6a "New" scoped to AVSR; non-AVSR origins | applied | Target Sec. 4.1 [MZHP] (t66); Sec. 1 / references [SCMN] (t69, t70) | Verdict sentence 1; Appendix M06 |
| 6b Name target-cited priors absent from the wiki | applied | Target reference list: Yuhas 1989, Meier 1996, Pitsikalis 2006, Papandreou 2007, Lucey and Sridharan 2006 | Appendix M06; M06 audit `target_cited_not_in_wiki`; open items |
| 7a Clean-speech bullet framing | applied | Target Sec. 1 "While most previous works in AV-ASR focused on enhancing the performance in the noisy case" (t71); reference list cites only the survey PNLM04 from that group (t73) | Claims bullet "Clean-speech framing"; Verdict sentence on clean gains removed |
| 7b Cite JSALT 2000 report as primary source of 7% | rejected | Optional; the review now labels the figure as "cited in" Potamianos et al. 2001, which is accurate, and the body is at its limit | none |
| 8 "Single runs" contradicts the question | applied | No run count in target (Sec. 6, Tables 1-2) | M12 evidence; claims bullet; slots M03 and M12; en.json key_result and limitations; verdict short |
| 9a M06 SOTA: hours and conditions; Llama-AVSR 0.81 to 0.77 | applied | Whisper-Flamingo Table 3 rows (w1, w5) and caption (w3, w4) | M06 state of the art; Verdict last sentence; slots M06 `sota`; M06 audit `state_of_the_art_<slug>` (value 0.77) |
| 9b Mention AutoAVSR 1.0 to 0.9 in the Verdict | rejected | The Verdict now names the best clean pair in the same table (Llama-AVSR); AutoAVSR stays in the audit; body limit | none |
| 10a Stewart et al. (tcyb) as prior | applied | Crossref print issue IEEE Trans. Cybernetics 44(2), February 2014 | Appendix dating; audit cutoffs; population 270 (prior 70, concurrent 3, later 197, unresolved 0) |
| 10b Remove Vanegas 1998 (visual-only) | applied | Paper is visual-only recognition | `--exclude` in run_fusion.sh and run_m12.sh; Appendix |
| 10c "16 of the 70 prior rows have no full text" | rejected | Rerun: all 70 prior rows have source text of at least 3,000 characters; not reproduced | none |
| 11a Krone pages 57-60 | applied | ISCA Archive record | refs.json krone1997neural |
| 11b Talle locator "paper 17" | rejected | An ISCA paper number, not a page range; the archive URL already identifies the paper | none |
| 12 M12 read list includes P&N 2003 | applied | Read entries q5-q7 added with by=<slug> | M12 audit `tally_<slug>.read_this_review` (now lists isca-potamianos03_eurospeech, isca-marcheret04-interspeech); Appendix M12 read list |
| 13 Credit the authors' own PER definition | applied | Target Sec. 2.3 "this is referred to as phone error rate (PER)" (t63) | Claims bullet "Metric name" |
| Row 5 P2000 multi-subject caveat | applied | P2000 Sec. 6 (p4) | Claims bullet "Clean-speech framing" |

Gates after triage: check_review 0 FAIL, 1 WARN (read budget, from reused published tables); verify_quotes 112 found, 0 missing; audit_tally 0 FAIL for both topics; body 6,972 characters. compact.md regenerated; snapshot not rerun.
