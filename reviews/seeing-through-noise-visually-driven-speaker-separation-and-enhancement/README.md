# Seeing Through Noise: Visually Driven Speaker Separation and Enhancement

Aviv Gabbay, Ariel Ephrat, Tavi Halperin, Shmuel Peleg  
arXiv 2017 · [arXiv](https://arxiv.org/abs/1708.06767)

**Section:** [Lip & face video](../../README.md#lip--face-video) · **Format:** itemized summary (earlier format; see the [component reviews](../../README.md#component-reviews))

A structured review of *Seeing Through Noise: Visually Driven Speaker Separation and Enhancement* (Aviv Gabbay et al., arXiv 2017) for the silent speech interface field: sensor, task, evaluation conditions, results and limitations.

Uses visual speech predictions from face video to build masks that separate or enhance a target speaker from audio mixtures, beating audio-only separation on GRID and TCD-TIMIT. Not an SSI paper.

## Evaluation conditions

| | |
| --- | --- |
| Sensor | Camera plus microphone (face video and audio) |
| Task | Audiovisual speech separation and enhancement |
| Vocabulary | Not applicable |
| Speaker | Speaker-dependent |
| Session | Not stated |
| Online / offline | Offline |
| Key result | GRID separation SDR 5.62, PESQ 2.6 vs audio-only 1.74, 1.85 |

**Limitations.** Not SSI; speaker-dependent models, unknown speakers need fine-tuning, and evaluation uses synthetic two-speaker mixtures.

## Full review

### In short

Strong audiovisual speech separation and enhancement leveraging face video for speaker-dependent masking; not a silent speech interface paper.

### Review

This paper presents a visually driven speech separation and enhancement system that uses speaker-dependent video-to-speech network predictions as spectrogram priors to build masking filters over mixed audio input. Experiments on synthetic two-speaker mixtures from GRID and TCD-TIMIT show the approach significantly outperforms audio-only baselines and raw video-to-speech outputs, with ratio masking achieving GRID SDR 5.62 and PESQ 2.6 (vs. audio-only 1.74/1.85), and TCD-TIMIT SDR 8.68 and PESQ 2.71 (vs. audio-only 2.91/2.16). Enhancement experiments similarly surpass raw predictions. An unknown-speaker transfer experiment on GRID demonstrates reduced but viable performance after limited fine-tuning (SDR 3.06, PESQ 2.42). The approach leverages visual information to overcome challenges in audio-only same-gender speaker separation but still requires known faces and training per speaker, limiting direct application in silent speech interfaces. Although effective for audiovisual separation and enhancement in controlled datasets, the method has medium-high deployment readiness gaps due to reliance on speaker-dependent models, lack of comprehensive real-world noisy testing, and limited zero-shot generalization.

### Why it matters

Demonstrates that visual speech predictions can effectively guide mask construction for separating or enhancing a known target speaker from noisy audio mixtures, notably improving on audio-only separation especially for same-gender mixtures.

### Prior state of the art

Audio-only speech separation methods struggled especially on same-gender mixtures, and prior video-to-speech methods generated speech directly without using them as separation priors.

### What changed

Reframes vid2speech predictions as an intermediate prior for constructing masks for speech separation and enhancement, rather than as final speech output.

### Position in the field

Strong 2017 audiovisual speech separation paper that effectively uses visual priors for masking, adjacent to but distinct from silent speech interface research.

### Practical value

Useful in scenarios requiring isolation of a visible speaker's voice from mixtures or background noise using audiovisual data.

### Advanced

system_design; evaluation

### Unresolved

real-world multi-speaker video; zero-shot unknown speakers; end-to-end training

### Evaluation details

| Item | Details |
| --- | --- |
| Task | speech-enhancement |
| Input | audio plus face video |
| Sensor | camera + microphone |
| Body site | face |
| Output | speech-audio |
| Metrics and results | Table 1 reports GRID ratio-mask separation SDR 5.62 and PESQ 2.6 vs. audio-only 1.74 and 1.85; TCD-TIMIT ratio-mask SDR 8.68 and PESQ 2.71 vs. audio-only 2.91 and 2.16. Table 3 shows unknown-speaker GRID fine-tuned separation SDR 3.06 and PESQ 2.42. |
| Evaluation protocol | Speech separation and enhancement evaluated with SDR, SIR, SAR, PESQ metrics, plus unknown-speaker transfer test. |

### Limits

- **Technical:** Limited to speaker-dependent models; unknown-speaker separation requires fine-tuning with audiovisual samples; evaluated mostly on synthetic mixtures; real-world noisy environment performance not fully benchmarked.
- **Evaluation:** Evaluations use synthetic benchmark mixtures (GRID and TCD-TIMIT) with known speakers; unknown speaker separation evaluated with 5-min fine-tuning; no large-scale real-world noisy environment benchmarks.
- **Deployment:** Requires visible speaker face video and speaker-dependent model training; unknown speaker separation requires fine-tuning with audiovisual data.
- **Scope of this review:** Audiovisual speaker separation and enhancement tested on synthetic GRID and TCD-TIMIT two-speaker mixtures and limited unknown speaker transfer on GRID.

### Evidence

- Uses face video to separate or enhance a target speaker from noisy mixtures by applying video-to-speech neural network predictions as filters on the mixed audio. Compares results to audio-only baselines and raw vid2speech predictions. (ABSTRACT)
- The system predicts mel-scale speech spectrograms from the speaker's face video using a vid2speech neural network and uses these spectrograms as control signals to construct time-frequency masks (binary or ratio) to separate or enhance the target speaker from the audio mixture. (2. VISUALLY)
- Table 1 reports GRID ratio-mask separation SDR 5.62 and PESQ 2.6 vs. audio-only 1.74 and 1.85; TCD-TIMIT ratio-mask SDR 8.68 and PESQ 2.71 vs. audio-only 2.91 and 2.16. Table 3 shows unknown-speaker GRID fine-tuned separation SDR 3.06 and PESQ 2.42. (4.3. Results)
- Evaluations use synthetic benchmark mixtures (GRID and TCD-TIMIT) with known speakers; unknown speaker separation evaluated with 5-min fine-tuning; no large-scale real-world noisy environment benchmarks. (4. EXPERIMENTS)
- Requires visible speaker face video and speaker-dependent model training; unknown speaker separation requires fine-tuning with audiovisual data. (4.3. Results)
- This is an audiovisual separation system, not a silent speech interface. Unknown speaker separation still requires fine-tuning and visible face video, limiting immediate deployment. (5. CONCLUDING REMARKS)

## More reviews in Lip & face video

- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM (M06), which became the field default, and per-step training (M03) are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units (M08) and DNN-HMM (M06) are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features (M06) are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.
- [Generating Intelligible Audio Speech From Visual Speech](../generating-intelligible-audio-speech-from-visual-speech/) (2017). Codebook classification (M06) and training-mean excitation (M08) are standard; the controlled gain over windowed regression is 7.2 points, untested, on two speaker-dependent GRID speakers.
- [Improved Speech Reconstruction from Silent Video](../improved-speech-reconstruction-from-silent-video/) (2017). Optical-flow tower (M05) and mel-to-linear post-net (M06) are standard: no flow gain in Table 5; trails Le Cornu on S3; no listener test (M12); Lip2Wav's re-run: 27.83% vs 14.08% WER.
- [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../improving-speaker-independent-lipreading-with-domain-adversarial-training/) (2017). Adversarial speaker removal (M03) is ahead for non-acoustic decoders and repeats over 10 speakers; the 40% headline is a development figure, multi-speaker 15-20 s gains are not significant.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
