# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The same group's IEEE TBME 2014 paper (doi 10.1109/TBME.2014.2319000) exists and its PubMed abstract (PMID 24760900) states up to 14.3% relative gain from spectral mapping and a best average silent WER of 34.7%. No open full text exists (Unpaywall and Semantic Scholar list it as closed), so its test set, session count and averaging cannot be matched. It is named as a later extension with its conditions stated as not given; the table cell keeps the matched-test value 47.13% labelled with its session count. The "mapping on top of joint training" next step is dropped. | Verdict sentence 2; M03 State of the art; Appendix; References; verdict.json standing.today and short; extra.json |
| 2 | accept | Verdict now says the later results come from larger session sets and that none of the gaps is matched; standing.basis names the session weighting. | Verdict sentence 2; verdict.json standing.basis |
| 3 | accept | Wand et al. 2009, Sec. 3.4, uses a 10-sentence test with a 108-word vocabulary; Sec. 4.1 reports most speakers above 80% WER. Worded as a test of the same size and vocabulary, not as identical sentences. | Verdict sentence 1; standing.basis |
| 4 | accept | Sec. 5 says only "all utterances of one session"; Verdict now says "on the paper's wording includes the 10 test sentences". Maier-Hein et al. 2005, Sec. 4.3, call test-set statistics impractical and use enrollment data. | Verdict; claims section, test-data bullet |
| 5 | accept | Maier-Hein et al. 2005, Sec. 4.2, apply per-session mean and variance normalization across sessions of one mode. | M03 section, after the verdict line |
| 6 | accept | Wand et al. 2009, Sec. 4.2, attribute a similar session-1 to session-2 magnitude drop to the speakers getting tired. | Claims section, order bullet |
| 7 | accept in part | The authors explain the channel-2 value themselves (Sec. 4.1); the "start at 0.44" clause is dropped rather than expanded. | Claims section, correlation bullet |

Totals: 5 accepted, 2 accepted in part, 0 rejected.
