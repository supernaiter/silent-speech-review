Evaluator: a language model separate from the writer

# Evaluation: A Multiple Deformable Template Approach for Visual Speech Recognition (isca-chandramohan96_icslp)

Checked: the target source text (ISCA PDF text, all sections, Table 1, reference list) against the review .md, verdict.json, slots.json, the .json row, the M06 audit and notes.json; Vogt 1997 (AVSP) and Luettin et al. 1996 source texts in the collection; abstracts of Hennecke, Prasad and Stork 1994 (doi:10.1109/acssc.1994.471518), Rao and Mersereau 1994 (doi:10.1109/acssc.1994.471520), Silsbee 1994 (doi:10.1109/icip.1994.413328), Hennecke, Prasad and Stork 1995 (doi:10.1109/acssc.1995.540892) and Silsbee and Bovik 1996 (doi:10.1109/89.536928) through OpenAlex; Yuille 1991 (J. Cognitive Neuroscience 3(1), "Deformable templates for face recognition", author PDF); DOIs against Crossref. check_review.py run read-only: 0 FAIL, 0 WARN, body 6,939 characters.

Correct as written: 22 x 4 = 88 test tokens; 16% and 33% of 88 = 14 and 29 tokens; unpaired two-proportion z = 2.63, p = 0.009; chance 1/22 = 4.5%; every quote checked (Abstract, Secs. 1, 2, 3.1, 3.2, 4, 5) is verbatim; Luettin 90.6% and Vogt 97.48% / 87.5% / "always uses the inner lip shape" are verbatim; all four DOIs resolve to the stated titles, venues and years; Vogt (Sept 1997) is correctly [later] and Luettin (ICSLP 96) correctly [concurrent]. "No shared measure" holds as far as can be confirmed (but see 8).

## Findings

**1. Major. The M06 verdict rests on the wrong count.**
Text: "is standard: 3 of 10 earlier decoders already fitted deformable lip templates (Appendix), and the step that sets this paper apart, more than one default shape, is backed by example figures and a test on 88 tokens".
Evidence: the changed component is the per-frame choice among several templates. The review's own Appendix says "Several templates chosen per frame: 0 of 10". Using a deformable template at all (3 of 10) is the inherited part, not the change. Under SKILL step 4, 0 of N with the deciding priors read is `ahead` by design. Thin evidence is a separate finding and does not by itself make a component `standard`. The review never reads the deciding priors (the template decoders; see 2), so it cannot claim `ahead` either. As written, though, the reason given contradicts the Appendix.
Fix: either (a) read the deciding priors (Hennecke et al. 1994 and 1995, Rao and Mersereau 1994, Silsbee 1994, Yuille 1991), confirm that none chooses among per-shape templates, and give `ahead` by design, keeping the 88-token test and the missing baselines as separate findings in the same section; or (b) keep `standard` and state the real reason in one sentence: "the per-frame choice among templates has no earlier counterpart (0 of 10, Appendix), but its benefit rests on one 88-token comparison against an unspecified single-template arm, too little to call it a gain". Option (b) needs no extra length if the "3 of 10" clause is cut.

**2. Major. The prior population and the 3/10, 5/10 and 1/10 counts are incomplete, and two of the three template "decoders" are not shown to be decoders.**
Text: "3 of 10 fitted a deformable lip template to image edges, and one measured lip width and height by thresholding [4]"; Appendix "(d) 3 of 10 (Hennecke et al. 1994, Rao and Mersereau 1994, Silsbee 1994, labelled from the target's Sec. 2)".
Evidence from the abstracts:
- Hennecke, Prasad and Stork 1994 describes deformable templates that "infer the dynamics of lip contours" and reports no recognition result.
- Silsbee 1994 (ICIP) adds motion to deformable templates for "the analysis of image sequences" and reports no recognition result.
- Rao and Mersereau 1994 is a decoder (visual-only, "85% accuracy on a two word discrimination task"). However, its fit is "similar to deformable templates, but we attempt to perform the minimization in closed form", so it is a borderline (d).
- Missed prior template decoder: Hennecke, Prasad and Stork 1995 (Asilomar, doi:10.1109/acssc.1995.540892), "a complete speech-reading system ... an improved template algorithm for tracking the lips", before 1996-04.
- Well-known pre-1996 decoders are also missing, and they change the (a)/(b) split: Petajan 1984, whose thresholded mouth height, width, area and perimeter are the canonical (b) and the better anchor than Watanabe 1990 for the review's "thresholding front end" point; Petajan et al. 1988, a codebook of mouth images matched per frame and the clearest ancestor of archetype matching; Goldschen 1993; Mase and Pentland 1991 (optical flow); Yuhas et al. 1989 (pixels); Bregler and Omohundro 1994/1995 (lip contours constrained by a learned surface, which Vogt 1997 lists among lip template models). These studies are not in the collection, but SKILL and the writer lessons require known studies to be counted even without source text.
On multiple templates before 1996: Yuille 1991 applies one mouth template to both open and closed mouths ("the region for the teeth vanishes"), with hand-set initial values. It proposes starting "several deformable templates off in parallel" and choosing the lowest final energy. No pre-1996 per-shape template set was found, so "0 of 10" survives, but Yuille 1991 is the closest prior idea and should be named.
Fix: recount with Hennecke 1995, Petajan 1984/1988, Goldschen 1993, Mase and Pentland 1991, Yuhas 1989 and Bregler and Omohundro 1994 included. Label Hennecke 1994 and Silsbee 1994 as template trackers without a recognition result: drop them from the decoder denominator, or count them under a stated boundary. Give the new denominators in the Usual-approach line, the table cell, the Verdict ("3 of 10") and the Appendix. Name Yuille 1991 as the closest prior to the multiple-template idea. Use Petajan 1984 with or instead of [4] for the thresholded height-and-width baseline.

**3. Minor. The Vogt state-of-the-art line overstates what Vogt measured.**
Text: "the best later figure (1997) is 97.48% correct six-state classification on one talker's 40 words, feeding an 87.5% visual-only word recognizer [2]".
Evidence:
- Vogt postpones how to use the state outputs ("the decision of how to reunify different model state's data is postponed to future research", Sec. 4.1). His recognizer uses PCA of the outer-contour nodes plus the encoded colour profile, so the state choice does not feed it.
- 97.48% is the best epoch of a network whose "test performance changed during training from epoch to epoch by an amount of up to 5%". Vogt prefers the encoder-decoder classifier at about 96% (Sec. 3.3).
- 87.5% is "the overall maximum" over a grid of feature configurations on a 40-word test set (35 of 40<!--calc-->), chosen on the test set (Sec. 4.3).
Fix: "the best later figure (1997) is 96-97% six-state classification on one talker's 40 words (best epoch 97.48%, epoch-to-epoch spread up to 5%); the same system's best visual-only word accuracy, 87.5% (the maximum over several feature sets on 40 test words), does not use the state output [2]". In the Verdict, "87.5% ... on one talker's 40 words" can stay, with "best of several feature sets" added.

**4. Minor. "Defines itself against this paper" is overstated.**
Text (Verdict): "the later multi-state lip model of Vogt defines itself against this paper [2]"; M06: "kept the structure while letting states add parts".
Evidence: Vogt mentions the target once, in a comparison sentence in Sec. 4.1. His model grows out of his own dynamic lip model and modelling language (Vogt 1996; Sec. 2). It also drops the target's key constraint, one shared topology, so "kept the structure" is not accurate.
Fix: "Vogt's later multi-state lip model compares itself with this paper [2]: it also switches lip models by a per-frame classifier, but lets each state add parts such as inner edges, where this paper keeps one topology".

**5. Minor. The concurrent alternative is presented as first appearing at the same conference.**
Text: "the route the field followed, one shape model learned from training contours, appeared at the same conference [3]".
Evidence: the target itself cites Luettin, Thacker and Beet, "Active shape models for visual speech feature extraction" (its ref. [6], NATO ASI 1996), and lists it among deformable-template users (Sec. 2). The learned shape model was therefore already known to the authors.
Fix: "was also presented at the same conference [3], and the paper itself lists Luettin's earlier active-shape-model chapter among template methods (Sec. 2)".

**6. Minor. Wrong section location.**
Text: "neither thresholding nor the pixel matcher the system runs first (Sec. 3.1) is scored as a rival".
Evidence: Sec. 3.1 is the survey of other pixel-based systems. The system's matcher is described in Sec. 3.2 ("Image Classification").
Fix: "(Sec. 3.2)".

**7. Minor. The M12 cell and the significance arithmetic.**
Text: the table row "M12 Evaluation | Four test tokens per consonant; one against six templates | ... | not reported", and "an unpaired two-proportion test gives p near 0.009".
Evidence:
- A filled cell with `not reported` breaks the SKILL checklist ("no `not_reported` with a filled cell"). The review's own arithmetic shows that the gain survives chance, so M12 undoes no conclusion and warrants no stronger verdict.
- Both arms are scored on the same 88 test tokens. The correct test is paired (McNemar), which needs per-token results the paper does not give. The unpaired test is only a stand-in.
Fix: set M12 to `standard`, or state which element is missing. Rephrase as "an unpaired two-proportion test, the only one the reported figures allow since both arms score the same 88 tokens, gives p near 0.009<!--calc-->".

**8. Minor. A possible same-group matched prior is not ruled out.**
Text: standing "no earlier or later study reports a result on these consonant data".
Evidence:
- The target says its matcher is "essentially the same as outlined in [9]" (Silsbee 1993 thesis).
- Silsbee and Bovik 1996 (IEEE Trans. Speech and Audio Processing 4(5), September 1996, [concurrent]) report "two small phoneme discrimination tasks" with a pixel-based HMM lipreader, speaker-dependent.
- If either uses the same 22 /a/-C-/a/ consonants (the same lab and setup), it is the matched pixel baseline the review says is missing, and possibly a higher number. This could not be confirmed from the abstracts.
Fix: check the consonant task in Silsbee and Bovik 1996 and the 1993 thesis. If it matches, the standing becomes "below/level with the best" against that number. If not, add a question for the authors: "How does Table 1 compare with the pixel-matching lipreader of [9] on the same consonants?"

**9. Minor. Length headroom.**
The body is 6,939 of 7,000 characters. Fixes 1-5 must be offset by cuts, for example the last Verdict sentence, which repeats the "Credit to the templates" bullet, or the second "What the field needs next" bullet.

No language, banned-wording, internal-tag, citation (DOI/venue/year) or `short` problems found. The JSON uses schema keys only.

Count: 9 findings (2 major, 7 minor).
