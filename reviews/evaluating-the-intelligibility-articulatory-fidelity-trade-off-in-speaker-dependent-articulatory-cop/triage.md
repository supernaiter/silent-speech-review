# Triage of the evaluation

Target: arXiv:2612.07208v1. 21 findings: 21 accepted, one of them (4) with a corrected count; 0 rejected. Verdicts unchanged: M02 standard, M12 standard. The files as they were before triage are in work-aux/<slug>/pre-triage/.

Sources added: Sun et al. 2022c (Interspeech 2022-659, ISCA archive), Krug et al. 2023 (Interspeech 2023-2173, UCL repository) and Cho et al. 2024 (arXiv:2406.12998v3) were read in full. Parrot 2020, McGhee 2023 and Richmond 2003 were checked for design and evaluation. Gao 2024, Krug 2025 and Shibata 2021 are paywalled, so they were classified from their abstracts and from how the target and Sun 2022c describe them. URLs, retrieval dates and SHA-256 hashes are in work-aux/<slug>/fetched/sources.json.

## 1. Major: Huckvale 2005 misattributed. Accepted
- Evidence: in Huckvale 2005, Sec. 7, the two networks are the place-labelling network and the inversion network. There is no forward network.
- Change: the sentence is deleted from M02. In notes p18 the text is corrected and the location changed to Sec. 7. The audit read_fulltext entry is corrected the same way. Huckvale 2005 stays only as an example of training on synthesizer-generated pairs, which is correct.

## 2. Major: Tongue Dorsum Z is not below zero for every system. Accepted
- Evidence: in Fig. 3 (page 6, pixel read), TensorTract 2 is about +0.17. The baseline is about -0.05 and λ=0.1 about -0.04.
- Change: the text now says "negative for both VTL systems". Notes t33 is updated.

## 3. Major: Fig. 3 framing and the abstract quote. Accepted
- Evidence: the abstract reads "this degradation is concentrated in specific tracking dimensions".
- The pixel read of all 12 sites reproduces Table I: means 0.288 and 0.258.
  - Upper Lip Z falls by 0.17 and Lower Lip Z rises by 0.16, so the two nearly cancel.
  - 8 of the other 10 sites decline. Four of them fall by 0.06 to 0.08: Tongue Tip X, Lower Lip X, Tongue Body Z and Lower Incisor X.
- Change: the bullet now quotes the abstract exactly (the quoted part stops where the two-column text breaks) and argues that the figure does not support "concentrated". It credits §V-D for reporting the Lower Lip Z gain. Notes t33 now holds all the values, and t47 is added.

## 4. Major: in-setting studies missing from the population, the recall statement, SPARC and Shibata 2021. Accepted with a corrected count
- Evidence: the target cites 12 inversion systems that fall in the setting, not 11.
  - Gao 2019 [2], Sivaraman 2017 [7] and Sun 2022b [18] were already in the population.
  - Ghosh 2011 [5] uses inversion only as an ASR front end, which the inclusion rule excludes.
- Nine cited studies were added: Gao 2024, Parrot 2020, McGhee 2023, Ghosh 2010, Richmond 2003, Sun 2022c, Krug 2025, Krug 2023 and Shibata 2021. SPARC (Cho 2024) was added as well.
- New totals: 311 records, 92 included (91 prior, 1 concurrent), 0 unclassified.
- M02 recount, of 91:

  | Training signal | Studies |
  |---|---|
  | Measured targets | 65 |
  | Synthesizer search with an acoustic cost | 16 |
  | Synthesizer-generated pairs, articulatory loss only | 6 |
  | Learned acoustic surrogate (Krug 2023, Gao 2024, Krug 2025, Shibata 2021) | 4 |

- M12 recount, of 91:

  | Evaluation | Studies |
  |---|---|
  | Articulation only | 75 |
  | Articulation and acoustics | 8 |
  | Acoustics only | 8 |
  | ASR WER of the resynthesis (across classes: Krug 2023, Gao 2024, Cho 2024) | 3 |

- Krug 2023, which was read, is a stronger precedent than the eval expected. It trains the inverse model through a frozen learned forward model plus decoder as an acoustic loss, and it scores VTL resynthesis by ASR WER. The M02 verdict now rests on this read paper.
- Change:
  - Counts in the body and Appendix are recounted with denominators.
  - The known-item recall statement is removed from the Appendix. The audit field now lists 16 known items, all in the population.
  - The Verdict says WER appears in 3 of 91 earlier studies, none on HPRC with speakers seen. The only anchor is TensorTract 2.
  - Nothing in the published text refers to how studies were found.

## 5. Medium: McGhee 2024 setting mismatch. Accepted
- Evidence: McGhee 2024 is forward synthesis only, which the inclusion rule excludes.
- Change: the citation and its reference are removed. The WER precedents are now Krug 2023, Gao 2024 and Cho 2024, which are inversion systems.

## 6. Medium: 0.291 compared across pipelines. Accepted
- Evidence: Table I gives the like-for-like pair, 0.291 (λ=0) against 0.289 (reimplemented baseline).
- The target's baselines reimplement Sun et al. [17]. That is Sun 2022c, and its Table 1 MixNet value is 0.34 (now read).
- Change:
  - The Verdict, verdict.short, the M02 slot and linkedin.txt compare 0.291 with 0.289 and treat 0.34 as the value published under another pipeline.
  - The MixNet bullet now compares with Sun 2022c's 0.34. The earlier "0.28 to 0.34" range came from Sun 2022b.

## 7. Medium: TensorTract 2's 0.374 missing from the State of the art. Accepted
- Change: the M02 State of the art adds 0.374 under the target's pipeline, not speaker-dependent (§IV-D, Table I). The slots sota cells add "TT2 0.374 (Table I)".

## 8. Medium: Wu 2023's metric. Accepted
- Evidence: Wu 2023, Sec. 3.1 and Table 1, report correlation on nine tract variables.
- Change: the text now says "0.784 on nine tract variables, a different target space". Notes p15 is corrected and p21 added.

## 9. Medium: reason for the iteration counts. Accepted
- Evidence: §IV-B says "We do this to compare systems trained for the same amount" of optimizer steps. §III-B does not say whether the baselines share the shortened noise schedule.
- Change: M02 states both points. Notes t50 is added and t44 reworded.

## 10. Medium: the M02 verdict rested on unread papers and the wrong comparator set. Accepted
- Change: the verdict now rests on Krug 2023 (read; quoted in M02). The comparator set is the 26 of 91 studies trained without EMA, listed by design. The slots M02 cell gives n 91, matched 65, and a note naming the 26 and the 4.

## 11. Medium: WER items that do not apply. Accepted
- Evidence: §IV-C scores WER against the ground-truth transcription, so there is no audio reference.
- Change: the M11 next step is now "score MCD and STOI against original references and report Whisper WER on the denoised inputs". The question is now "What WER does Whisper-small give on the denoised test inputs?". Notes t45 is reworded and t52 added.

## 12. Medium: the authors' own scope limit. Accepted
- Evidence: "In this setting, this work thus suggests a trade-off" (§I), "in this setting" (§V-B), and the caution about TensorTract 2 (§V-A).
- Change: the Verdict and the last bullet first credit this scoping, then direct the criticism at the title and the abstract's general recommendation. Notes t48 and t49 are added.

## 13. Medium: linkedin.txt. Accepted
- Change: it is rewritten.
  - The authors credit the decoder loss to earlier work.
  - It compares 0.291 with 0.289 and calls 0.34 a value from another pipeline.
  - It notes one seed "as the authors note".
  - It credits the authors' scoping.
  - It names TensorTract 2023 and the 2022 policy-gradient result as precedents.

## 14. Minor: one-seed caveat cited to the wrong section and presented as the reviewer's finding. Accepted
- Change: the bullet now reads "With one seed, as the authors note (§VI), and 7 of 8 speakers declining (§V-B)". The Verdict cites §V-B and §VI.

## 15. Minor: "no spread" overlooks Fig. 3. Accepted
- Change: the text now says "Table I and Fig. 2 carry no spread; the intervals in Fig. 3 are across utterances, not seeds". "With no spread" is removed from the Verdict. Notes t41 is reworded and t53 added.

## 16. Minor: restated results. Accepted
- Change: the sentence "Inside the sweep the effect is large..." is deleted.

## 17. Minor: unsupported 2013 origin claim. Accepted
- Change: the Verdict no longer claims an origin date. The M02 sentence was cut for length; Prom-on 2013 stays as an example of acoustic-cost search.

## 18. Minor: the M06 next step overreached toward silent-speech interfaces. Accepted
- Change: the silent-speech clause is deleted. The step now asks for the decoder's fidelity to VTL and whether the encoder exploits its errors. Krug 2023 describes this failure (notes p28).

## 19. Minor: the TensorTract 2 anchor inside the paper. Accepted (merged with 4)
- Change: the Verdict names TensorTract 2 at 49.9% under the same protocol as the only anchor for the WER gain.

## 20. Minor: the M12 table cell lacked its conditions. Accepted
- Change: both sota cells now read "EMA r 0.34, speech-only, speakers seen, 2022; TT2 0.374 (Table I)".

## 21. Minor: character budget. Accepted
- Change: the body is 6,946 characters, cut by as much as was added. Also removed: the duplicate noise-schedule question, the decoder-fidelity question (it is kept as the M06 step) and the lip example.

## Gates after triage
- check_review: 0 FAIL, 1 WARN. The WARN is the read budget: 9 papers besides the target against a budget of 8.
- verify_quotes: 78 found, 0 missing, 6 unchecked (figure-only or not stated in the source).
- audit_tally: OK for both topics.
