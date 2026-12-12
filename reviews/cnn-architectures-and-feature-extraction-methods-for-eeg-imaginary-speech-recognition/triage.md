# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The populations end at 2021-12, so "still" needed a later screen. I added one from the KARA ONE topic table's later groups (13 later decoders): STCCA 25.91% is the 11-prompt result on whole held-out trials with source text; TeleProNet 93.84% and Hernandez-Galvan 2023 use labelled test-subject trials. MVGSF 2025 (53.85%) is not in the collection and its protocol is unverified, so it is not used. | Verdict sentence 1; standing.today; M12 Appendix later screen; audit later_screen key |
| 2 | accept | Saha et al. ICASSP and Interspeech split 1913 recordings 80/10/10 (Sec. 3.2) and run held-out-subject comparisons. Relabelled as whole-recording splits with held-out-subject comparisons; the total of 6 of 10 and the behind verdict are unchanged. | M12 Usual approach; Appendix; audit groups and design counts |
| 3 | accept | Saha: 14 subjects, 1913 signals, phonological-category stage (Sec. 3.2, Table 5); Panachakel: 8 participants, within participant (Table I). | Verdict sentence 1; standing.prior_best |
| 4 | accept in part | Target Table 1 gives "NES-G model; Leave-One-Out", 41.5%, and Sec. 2 says NES-B/G use EEG from actual speech. Zhao and Rudzicz's label comes from Saha et al.'s description (14-fold, train on 13 subjects), not from Table 1, so the two are not treated alike; Sun and Qin stays "unit not stated", with the reason given. The 41.5% figure is now mentioned. | M12 evidence; Appendix; standing.prior_best |
| 5 | accept in part | Bakhshali et al. 2020 exists (DOI 10.1016/j.bspc.2020.101899, BSPC 59:101899). It is labelled from its title as a frequency-domain channel-pair input and counted in M06 (now 10 of 71, frequency domain 3). Its use of KARA ONE is not confirmed, so it is not added to the KARA ONE population. | Verdict; M06 Usual approach; table; Appendix; M06 audit |
| 6 | accept | Reference [11] is Rusnac and Grigore 2020, with a random 80-10-10 split (target Table 1). | Verdict; M12 evidence |
| 7 | accept | Sharon and Murthy: 10 channels, spoken-phase EEG in training (topic table). The condition was added to the line, and the table cell now shows the like-for-like 57.15%. | M12 State of the art; slots M12 sota |
| 8 | accept | Table 1 band-pass: 1-50 Hz for [7], [9], [10] and [12]; 0.5-100 Hz for [11]; 1-200 Hz for [8]. Bin arithmetic at the corpus's 1000 Hz (STCCA Sec. 3.1): 4-Hz bins, 113 of 125 above 50 Hz (the evaluator's 112 is recounted as 113). | M06 evidence |
| 9 | accept | Sec. 3.2 states random 50/50 assignment within each recording; neighbouring windows on both sides is the consequence. | Verdict |
| 10 | accept | Tables 3-6 report every configuration on the test windows, and Sec. 3.3 gives no selection role for the validation split. | Claims bullet; Questions |

Counts: accepted 7, accepted in part 3, rejected 0.
