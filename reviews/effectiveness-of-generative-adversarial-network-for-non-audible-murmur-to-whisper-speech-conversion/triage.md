# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Shah 2024 Table 1 lists "DiscoGAN [13] ... 6.65" and "Mspec-Net [13] ... 8.19" MCD on CSTR NAM TIMIT Plus; its ref. [13] is Malaviya et al., ICASSP 2020 (DOI checked). Sec. 5.1 notes MSpec-Net MCD uses studio-recorded speech. | M02 State of the art; Appendix corpus line (4 studies); audit corpus_use; new reference |
| 2 | accept | Verdict said "by design", section said "first demonstration"; repetition across context lengths (Fig. 2), training sizes (Fig. 3) and 31 listeners is in the paper. | Verdict sentence 2; M02 section |
| 3 | accept | MMSE DiscoGAN (MLSLP 2018, same group) is ref. 53 of arxiv-2303.01639 and ref. 8 of arxiv-2307.03168; concurrent. No DOI or URL, so named inline without a numbered reference. | M02 section; Appendix concurrent line (4 studies, 2 adversarial); audit |
| 4 | accept | 42.57 is Shah 2024 Table 2 (LJNAM + NAM); 48.83 without (Table 1); WER from Whisper-ASR transcripts; raw NAM 66.99% under the same recognizer (MultiNAM Sec. II). | M02 State of the art; verdict.json standing.today; audit state_of_the_art |
| 5 | accept | Sec. 3.2.2 and Fig. 3 concern MCD and PESQ; WER only at 400 utterances; Sec. 3.3 says the DNN reuses the generator's hyper-parameters. | Verdict sentence 3; claims bullet 2 ("likely") |
| 6 | accept | The paper does not state the speaker count; Shah 2024 Sec. 4 does ("a female speaker"). | Claims bullet 4, field-needs M01 cite [2]; speaker question dropped; slots M01 |
| 7 | accept | Sec. 3.3 wording is ambiguous on per-system allocation. | slots M12 cell |
| 8 | accept | Sec. 3.3: MOS shown with 95% confidence intervals (Fig. 4). | Claims bullet 4 |
| 9 | accept | Sec. 1: "this is the first attempt of its kind". | M02 section |
| 10 | accept | Meenakshi 2018 Sec. 1 and refs. 8-12 name Janke et al. 2014 (DNN, ICASSP, DOI checked), Ahmadi et al. 2008 and McLoughlin et al. 2015 as earlier whisper converters; none adversarial. Prior population 12 -> 15; usual approach 10 of 15 GMM, 1 DNN, 4 signal processing. | Verdict; M02 usual approach; Appendix; slots M02; audit; extra.json |
| 11 | accept in part | "label-matched" replaced by "controlled"; "pattern match" kept once as the tier label because the Appendix must name the tier; "(confirmed, earlier count of this table)" shortened to "(confirmed)". | M02 section; Appendix |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
