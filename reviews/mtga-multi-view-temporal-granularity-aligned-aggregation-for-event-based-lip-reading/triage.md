# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | MSTP states only 80 epochs, no selection rule (MSTP Sec. 4.2); v1 frame branch 73.38% and Bi-GRU-only 73.56% both exceed 72.10%, so the lead is weakened, not undone; the bin sweep shows sensitivity, not bias size. | M12 section rewritten; M12 slot note |
| 2 | applied | SGRU Table 1: ANN 75.1%, spiking SpikGRU2+ 75.3%. | Verdict; M06 section; Appendix |
| 3 | applied in part | RN-Net (arXiv 2303.10770v1, March 2023) reports 67.5% on the official DVS-Lip split with per-pixel reservoir encoding (Sec. 1, Sec. 3, Table 1); added as an earlier decoder, counts now 5 of 6 frame-only, 1 of 6 non-frame alone, 0 of 6 fused; M12 now 3 earlier studies. The ICONIP 2022 liquid-state-machine recogniser is included as earlier but unclassified (no text). | M06 and M12 usual approach, Appendix, slots, audits |
| 4 | applied | Target Table 1: AGCN 67.74%, GET 69.80%; RN-Net 67.5%. The graph branch alone (70.03%) is level with them; the gain is in the fusion. | M06 section |
| 5 | applied | MSTP++ (TNNLS, doi:10.1109/TNNLS.2024.3440495, early access 2024-08, concurrent) listed at 75.06% with mixup in TVTA Table 1. | M06 section; Appendix; refs |
| 6 | applied | Process qualifier removed from body and JSON. | Verdict; M06/M12 usual approach; extra.json |
| 7 | applied | v1 Sec. 4.2 says "to identify the parameters that yielded the highest accuracy on the test set"; no stopping. | Verdict; M12 section |
| 8 | applied | EventLip value from its abstract; TVTA Table 1 tops out at 77.49%. M12 state-of-the-art cell set to "–". | M06 state of the art; M12 state of the art; slots |
| 9 | applied | Fusion gain on Acc1 and Acc2 (Tables 3-4) and on DVS128-Gait-Day (Table 2); no repeated runs. | M06 section |
| 10 | applied | Publisher pages: EventLip 8263-8272; Bulzomi et al. 4101-4108. | refs.json, bib |

Totals: 9 applied, 1 applied in part, 0 rejected. The later triplane reference was dropped while shortening the M06 state-of-the-art line.
