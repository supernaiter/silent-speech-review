# Triage: evaluation-of-real-time-audio-visual-speech-recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Ma et al. 2023 (arxiv-2211.02133) Sec. 4: streaming AV "2.6 % which is 0.6 % higher than the non-streaming model"; Table 2 streaming A 23.6 vs AV 14.9 at 2.5 dB; also "slightly worse than the streaming audio-only" in clean speech (credited). Keyword run rerun with streaming/online terms (86 unique, 98 candidates; 45 new candidates decided, none an earlier live system). | Verdict last sentence; standing.today; M13 State of the art; needs-next M13; Appendix counts; audit state_of_the_art |
| 2 | accept | Connell et al. 2003 abstract now read (OpenAlex record): PC camera, appearance features fused with audio, real-time for connected digits, "We benchmark the resulting system performance on stored videos against prior research experiments". Lee et al. 2007 gates an audio-only recogniser. Counts redone: whole AV chain live 1 of 8; visual gates 2 of 8; Iyengar labelled from title only, not "confirmed". Verdict stays standard on the merits: Connell has the same design and the same replayed-recording evaluation. Chan et al. 1998 left unlabelled (title does not show which part runs live). | Verdict; M13 section; slots M13 note; Appendix labels; audit screen |
| 3 | accept | Sec. 3.2.2 "uses the real-time data that be read from video files"; Sec. 3.1 noise added to the audio. | Verdict sentence 3; first claims bullet; standing.task |
| 4 | accept | Goetzee et al. Table II: AV worse than audio-only offline too; different task. Demoted to one clause with its condition. | M13 State of the art |
| 5 | accept | Sec. 3.2.2 says "6.68% lower"; Fig. 6 shows four white-noise conditions. | Verdict sentence 1; claims bullet; question; short |
| 6 | accept | k/86 is also consistent with multiples of 86. | Verdict; claims bullet |
| 7 | accept | 99.3% is an interworking rate, not accuracy. | standing.prior_best = null |
| 8 | accept | CENSREC-1-AV (isca-tamura10_avsp, AVSP 2010): "made by 42 and 51 speakers as a training and a test sets". | Verdict sentence 1; standing.basis; needs-next M12 |
| 9 | accept in part | The ASJ 2010-03 report is a separate, shorter paper on the same system, not a version of this evaluation paper; first public stays 2010-09. It adds no separate design and changes no prior status. | Appendix window note |
| 10 | accept | Per-condition accuracy on a fixed test set is usual practice. | slots M12 standard; M13 cell |
| 11 | accept | Marcheret et al. Sec. 1 only cites Connell et al. as a real-time system. | Overreaching sentence removed |
| 12 | accept | DOI sentence and topic-table wording removed from open_items; body 6,927 characters. | extra.json |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
