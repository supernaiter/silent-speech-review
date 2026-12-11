# Triage: cross-lingual-compositional-learning-for-code-switched-lip-reading

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Rule (b) needs matched conditions; Table 2 shows composition raises CSLR MER 12.00 -> 16.48. Ahead kept under rule (a), design (0 of 33 prior compose clips; priors read). | M03 section rewritten (ahead by design, not on result; one benchmark, one run); slots note |
| 2 | accept | Sec. 4.1: 843K/41K is the full MultiVSR set; 540K/26K were the clips accessible for composition; the backbone is the released MultiVSR model (Sec. 3.1, 3.3). | M03 usual-approach sentence; 566K calc dropped; verification_status replaced |
| 3 | accept | Table 3 Shared 16.60/17.85/17.39, Multiple 19.73/19.21/19.49; Table 1 16.69/16.23/16.48. Only on WER does the disagreement exceed the advantage. | Claims section, shared-adapter bullet |
| 4 | accept | Table 2 isolates composition only; the authors concede CSLR-only is best (Sec. 4.4). | Verdict sentence reworded as inference with credit; short: "most likely carried"; linkedin.txt |
| 5 | accept | CSLR Sec. 3.2: 1:1:1 Chinese / English / code-switched; composed clips differ in length from fixed 3-second CSLR clips (Sec. 3.2, 4.1). | M03 boundary-cue paragraph |
| 6 | accept in part | LipLearner (visual keyword spotting, text-free labels) and Perception Point (viseme classification) are not text decoders; excluded, so 31 of 33. CSLR systems are now named beside the count in the body; MultiVSR stays outside the collection, named in the Appendix. No new pattern run: the existing main-text scan of all 208 candidates for concatenation, splicing and mixed-language terms is recorded in the audit. | Audit decisions, population, usual_approach; M03 opening; Appendix; slots M03 n/matched; extra.json |
| 7 | accept | Crossref and the PDF give pp. 2450-2455. | refs.json, References, bib, JSON, extra.json, notes.json target version |
| 8 | accept | 300 designed sentences is a closed set; the MultiVSR verification_status line was a process note. | en.vocabulary; verification_status |
