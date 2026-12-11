# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | ISCSLP 2014 abstract (doi:10.1109/ISCSLP.2014.6936700): "We use Bimodal Deep Autoencoder algorithm based on RBM to learn the relationship between speech and articulation"; denoising autoencoder maps ultrasound to sound. The target's novelty narrows to a tongue-lip shared layer, which is never ablated. | M06 verdict ahead -> standard; Verdict sentence 2; M06 section rewritten with Wei 2014 as the in-field precedent; reference [5] note corrected; M06 audit (Wei 2014 merged with the 2016 journal version, design relabelled, read entry added); slots, extra.json |
| 2 | accept | Only the abstract of Zhang 2021 is available; its comparator ("handcrafted features and multilayer perceptrons") is unclear and no value is given. | Verdict sentence 1 reworded (lower than an earlier MLP study, no claim against 4.3 dB); M04/M06 text notes the comparator fits the PCA arm; State-of-the-art cells for M04, M06, M08 set to "-"; standing.today reworded; verification_status |
| 3 | accept in part | ICPhS 2015 abstract (hal-01366237): deep autoencoder on ultrasound for contour extraction, same authors. The 30x33 input detail of the 2013 Ultrafest paper was not confirmed, so it is not stated. | M06 Usual approach names the group's contour-extraction lineage [ICPhS 2015]; added to References and to the M06 audit as an excluded same-group prior |
| 4 | accept in part | Birkholz 2007 Sec. 3.1: "in order to specify the song notes and their attributes". Physical-model singing synthesizers outside the population would raise the denominator without a counterexample; the verdict stands. | M04 text cites Sec. 3.1 and bounds the count to the population; Appendix notes parameter-controlled synthesizers; M04 audit read entry at Sec. 3.1 |
| 5 | accept | The paper never says Table 1 used the test set; equality of the 4.3 dB values only makes it likely. | "apparently on the test frames" with <!--calc-->; notes question answer marked as inference |
| 6 | accept | Sec. 4.2 (MLP sizes on validation error) vs Sec. 3.2/Table 1 (RBM size on spectral distortion). | slots M03 note |
| 7 | accept | M08 cell named a capability, not a result; denominators differed without explanation. | M08 State-of-the-art cell "-"; M08 Usual approach says "with source text"; Appendix explains 7 of the 10 M06-population studies |

Counts: 5 accepted, 2 accepted in part, 0 rejected.
