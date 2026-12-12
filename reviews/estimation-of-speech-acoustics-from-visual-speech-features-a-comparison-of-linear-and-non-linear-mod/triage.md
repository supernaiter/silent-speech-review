# Triage: Estimation of speech acoustics from visual speech features (Barker and Berthommier, AVSP 1999)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | Sejnowski, Yuhas, Goldstein and Jenkins (NIPS 1989, Sec. 3 and 5.1) map 20 x 25 mouth images to a 32-channel spectral envelope with five-hidden-unit non-linear networks, 12% better on test data than a linear estimate; Sejnowski and Yuhas (1991, Sec. 6) add feedback networks over image sequences, shown only as a spectrogram. Both are prior and inside the inclusion rule. Neither uses velocity features or compares static with dynamic input. M06 stays ahead, resting only on the static, velocity and combined comparison, with these two works named as the closest priors. | Verdict, M06 section, `short`, slots M06 note and count (6 of 8), Appendix population (n = 8) and design counts, audit keys, refs |
| 2 | accepted | Jiang et al. 2002 Table 4 (sentence-independent, one repetition held out): face to LSP 0.57, 0.61, 0.47, 0.57, mean about 0.56, level with the target's linear 0.55. Table 3 is one model per syllable, and Sec. 4.2 notes that this gave the lowest face-to-LSP correlations. | Verdict sentence 1, `standing.today` and `basis` |
| 3 | accepted | Sec. 3.1 says "three sets each containing an equal number of utterances" (linear); Sec. 4.1 says "three partitions of equal size" (networks), unit unstated. | Verdict, claims section (frame-level split favours the network), new question, slots M11 |
| 4 | accepted | Table 6 energy, static: 0.55 against 0.58; Table 4 consonant energy: 0.50 against 0.46 to 0.48; the authors themselves say "modest" (Sec. 4.2). | Overreach limited to LSP (Verdict, first claims bullet) |
| 5 | accepted | Sec. 1 gives "72 and 85% of the variance"; Sec. 3.2 gives correlations of about 0.73 and 0.83; Jiang et al. Sec. 1 report Yehia's face-to-LSP result as 53% of variance (r = 0.73). | New claims bullet |
| 6 | accepted | The partition contents are not reported. | Verdict wording "almost certainly", marked as the reviewer's estimate |
| 7 | accepted | The Engwall quote had been cut mid-sentence. | Paraphrased without quotation marks |
| 8 | accepted | The clause about the earlier run described the process, not the literature. | Clause deleted from the Appendix |
| 9 | accepted | Jiang et al. Sec. 1 group [15] with [18-20] under "nonlinear techniques" but describe its multilinear result. | M06 section wording |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
