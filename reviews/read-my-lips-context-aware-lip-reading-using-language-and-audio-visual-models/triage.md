# Triage: Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models

Evaluation round 1: 20 findings (5 major, 7 medium, 8 minor). Accepted 20, rejected 0.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The M12 table excludes arXiv 2602.11477 and Mattheyses et al. 2010; the included studies are 5 prior, 1 [concurrent], 1 date unresolved. Recounted over the 5 included prior studies: ASR WER 5, listener test 5, SyncNet 4, interval 0. | M12 section, Appendix, M12 slot (n = 5), appended M12 table entry, component_review |
| 2 | accepted | Sec. 5.1 reads "best results across all word-accuracy and span-recovery metrics" and concedes parity with USR 2.0 ("on par with or above"); App. D.1 states the tie. | Claims bullet 1 now quotes exactly and credits the concession |
| 3 | accepted | Table 19 (unfiltered cuts, same significant comparisons), Table 20/21 (Parakeet keeps the ranking and significance pattern), App. E.1 (Spearman 0.71 with listeners). | Verdict, M12 section, claims bullet on Parakeet, verdict position, LinkedIn text |
| 4 | accepted | Parakeet re-scoring (App. D.6) and manual reference correction (App. A.2) already exist. | Needs-next bullet now asks for context and evidence from a recognizer other than the scorer and human-transcribed references |
| 5 | accepted | AlignDiT (Table 7: video, span, transcript) and SpeechPainter (Sec. 3) regenerate spans from a transcript. | M06 usual approach limited to the 84 studies; AlignDiT and SpeechPainter added as priors described through the target citation; Appendix gives 1 pattern match, 0 after the design check |
| 6 | accepted | Table 24: hard-set context alone equals the full list; the missing arm is context-free N-best correction on TalkVid and VoxMM. | Verdict sentence 3, verdict position |
| 7 | accepted | Sec. 3 positions the method after DualHyp and inpainting; Sec. 5.2 names the VisualVoice and −5 dB ties; App. D.9 states the list is used as candidates. | Verdict, M07, M06 and claims bullets credit the authors |
| 8 | accepted | Four-condition means without the competing talker: 26.6% against 38.9% (reviewer's calculation from Table 3). | Claims bullet on the noisy average |
| 9 | accepted | M12 state of the art now cites Montesinos et al. (prior, 2023; PESQ, STOI, MAE, no word recovery); verdict stays standard because intervals appear in 2 prior restoration studies. | M12 section, M12 slot, component_review timing |
| 10 | accepted | The target restores damaged audio, so evaluation practice is also counted on the M06 restoration set (PESQ or STOI 66 of 84, ASR WER 17, interval 2); the setting boundary is stated. | M12 section, Appendix, component_review setting |
| 11 | accepted | USR 2.0 Table 2: 656 h labelled, 2,649 h unlabelled, 17.6%; LP Conformer 12.8% at 100,000 h; Auto-AVSR decodes with an external language model (Sec. 3.3). | M07 state of the art, M07 slot, M07 audit entry |
| 12 | accepted | No include or exclude decisions in the M06 set; off-rule matches remain. | M06 section and Appendix state pattern matches as an upper bound; gap inpainting 6 matches, 3 after the check |
| 13 | accepted | Process wording removed. | M06 and M07 text, verdict position, LinkedIn text, slot notes |
| 14 | accepted | Table 20: 28.8% against 29.3% under Parakeet, interval [−1.0, 0.0]. | M06 section |
| 15 | accepted | Intervals over videos are reported; the gap is spread over generator seeds. | Claims bullet, M12 slot note |
| 16 | accepted | ReVISE was cited without its own source being checked. | ReVISE citation removed; counted only within the pattern set |
| 17 | accepted | Crossref resolves 10.18653/v1/2026.findings-acl.26 to DualHyp, pages 544-564. | Reference entry |
| 18 | accepted | DualHyp abstract: RelPrompt gives the temporal reliability of each modality stream. | M07 usual approach names it as the nearest analogue to the gap placeholder |
| 19 | accepted | Both readers have published LRS3 results; the unplaced stage is the R→L transcript. | Verdict |
| 20 | accepted | 70 of 539 is the most frequently named design, not a majority. | M07 and M06 usual approach wording, slots, Appendix |
