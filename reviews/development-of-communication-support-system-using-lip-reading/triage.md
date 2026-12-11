# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | MVA 2009 transducer obtained (https://www.mva-org.jp/Proceedings/2009CD/papers/13-07.pdf, sha256 a35ca998...49e0): live, speaker dependent, three unimpaired subjects, 90.0% on 14 words and 82.6% on 47 words, fifteen learning samples per word (Sec. 5.3, Conclusion). | Standing set to "level with the best" (81.6% on 50 phrases vs 82.6% on 47 words); Verdict first sentence, verdict.json standing and short; ref. saitoh2009novel added; notes m1-m1d. |
| 2 | accept | Brumberg and Guenther 2010 (doi-10.1586-erd.10.34, p. 6): Graz-BCI Virtual Keyboard "then verification and error-correction selections are made". The cross-signal absence sentence was wrong. | M09 downgraded from ahead to standard with the BCI precedent cited; cross-signal sentence removed; Appendix and M09 audit recall_sample record the missed match; slots M09. |
| 3 | accept | The 2009 transducer text speaks the recognized word directly (Abstract, Sec. 1), so it is labelled "no confirmation" and "live, visual-only". Refs. 1, 2, 4, 7 have no text and are placed outside the population by a plain inclusion rule. | Population 110 prior studies; M09 110 of 110, M13 94 of 110 (live 3); "available for examination" and "known only" wording removed from body, slots, JSON; open item on the 2008 IEICE reports kept in verification_status only. |
| 4 | accept | Crossref: 10.21437/Interspeech.2004-53 is Zhang et al.; 10.21437/Interspeech.2004-428 is Chaloupka 2004. | refs.json, rebuilt .md and .bib. |
| 5 | accept | "more than five frames" is at least six frames, about 0.39 s at 15.4 fps, matching tk = 0.4 s. tr is used for the 3.0 s window (Sec. 3.5, Table 1) and the 0.161 s recognition time (Sec. 4.2, Table 3). | Bullet and question removed; tr double use added (notes t62). |
| 6 | accept | Sec. 4.2 defines tv as the time "that the voice output ends after displaying the recognition result", and also as "from finishing the utterance of the user to the end of transmission". | M09 section and question rewritten (notes t63). |
| 7 | accept | With the 2009 transducer labelled, three earlier live recognizers exist, none with a confirmation step. | M09 usual approach sentence. |
| 8 | accept | Arthur and Csapo 2021 let the user pick from a ranked list, a selection step, not an accept-or-timeout gate. | Verdict no longer says the design reappears; State of the art line says "a related [later] step". |
| 9 | accept | Body was close to the cap. | M13 latency sentence and offline-lineage comparison removed; body 6,744 characters. |
| 10 | accept in part | "known only from the reference list", "labelled from the target's citation" and "cited-only" removed. "Whole-collection check" reworded to "Other signals, 987 collection texts". A tier label stays in the Appendix as required ("design labels, confirmed tier"). | Appendix, audits, extra.json. |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
