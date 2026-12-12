# M11 Eval reference

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## asr-retranscribed-evaluation-reference

- Table: [`asr-retranscribed-evaluation-reference.csv`](asr-retranscribed-evaluation-reference.csv) (234 slot-filled, 165 pattern match, usual design in 20, 5 read in full)
- Inclusion rule: Include the video-to-speech population of components/M06 (speech waveform synthesized from talking-face or lip video, audio muted at test) and classify from the full text (reference list removed) how the text reference for ASR-scored intelligibility is built: ASR transcripts of the real audio used as the reference (re-transcription), and whether the ASR error on the real test audio is reported beside the systems. Boundary: a study counts under every design its text names (upper bound); audio-visual enhancement, talking-head generation and text-only lip reading excluded; versions counted once.
- Used in: [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../../reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/), [RobustL2S: Speaker-Specific Lip-to-Speech Synthesis exploiting Self-Supervised Representations](../../reviews/robustl2s-speaker-specific-lip-to-speech-synthesis-exploiting-self-supervised-representations/), [SVTS: Scalable Video-to-Speech Synthesis](../../reviews/svts-scalable-video-to-speech-synthesis/)

## brain-concept-label-granularity

- Table: [`brain-concept-label-granularity.csv`](brain-concept-label-granularity.csv) (234 slot-filled, 93 pattern match, usual design in 11, 3 read in full)
- Inclusion rule: EEG or MEG classifiers of the identity or semantic category of words or object concepts, elicited during reading, listening, viewing or concept imagery; imagined or overt speech-item classifiers, multi-word text generators, phonetic categorization, perception studies without a classifier, reviews and datasets excluded. Labelled by the number of semantic levels at which classification is run (one level vs two or more, e.g. category and exemplar).
- Used in: [Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels](../../reviews/hierarchic-eeg2text-assessing-eeg-to-text-decoding-across-hierarchical-abstraction-levels/)

| Paper | Year | Evidence |
| --- | --- | --- |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Using data from cue presentations results in grossly overestimating semantic BCI performance | 2024 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Decoding the Mind: Neural Differences and Semantic Representation in Perception and Imagination Across Modalities | 2024 |  |
| Semantic categorization of naming responses based on pre-articulatory EEG | 2023 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Brain wave recognition of words | 1997 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| A multivariate comparison of electroencephalogram and functional magnetic resonance imaging to electrocorticogram using visual object representations in humans | 2022 |  |
| Kaneshiro et al., A representational similarity analysis of the dynamics of object processing using single-trial EEG classification | 2015 |  |
| Zhu et al., EEG-ImageNet | 2024 |  |
| Carlson et al., Representational dynamics of object vision (MEG) | 2013 |  |
| Cichy et al., Resolving human object recognition in space and time (MEG) | 2014 |  |
| Spampinato et al., Deep learning human mind for automated visual classification | 2017 |  |
| Tirupattur et al., ThoughtViz | 2018 |  |
| Singh et al., EEG2IMAGE | 2023 |  |
| Song et al., Decoding natural images from EEG for object recognition (NICE) | 2023 |  |
| Singh et al., Learning robust deep visual representations from EEG brain recordings | 2024 |  |

## conversational-av-speech-test-corpus

- Table: [`conversational-av-speech-test-corpus.csv`](conversational-av-speech-test-corpus.csv) (234 slot-filled, 59 pattern match, usual design in 16, 2 read in full)
- Inclusion rule: Studies that build or release an audio-visual (face video plus audio) speech test set drawn from spontaneous conversation, meetings or video calls, with transcripts used as ground truth for AVSR or VSR scoring. Boundary: audio-only meeting corpora, read-prompt corpora and broadcast monologue sets selected without a conversation criterion are excluded; corpora derived from conversational recordings of TV or web video count; versions count once.
- Used in: [AVSRBench: A Multi-Condition AVSR Benchmark](../../reviews/avsrbench-a-multi-condition-avsr-benchmark/), [Beyond Intelligibility: Minute-Long Lip-to-Speech](../../reviews/beyond-intelligibility-minute-long-lip-to-speech/)

## covert-neural-reconstruction-reference

- Table: [`covert-neural-reconstruction-reference.csv`](covert-neural-reconstruction-reference.csv) (234 slot-filled, 167 pattern match, usual design in 54, 4 read in full)
- Inclusion rule: Neural (ECoG, sEEG, intracortical, EEG, MEG) studies of covert, imagined, mimed, inner or silent speech that decode or reconstruct speech and state how the covert ground truth is constructed. Design of interest: a continuous acoustic reconstruction scored against the same participant's overt recording of the same text, time-aligned (e.g. DTW). Boundary: class-label references, heard-stimulus references in perception studies and text-only references are other designs; acoustic whisper or NAM conversion is not neural; versions of one study count once.
- Used in: [Decoding spectrotemporal features of overt and covert speech from the human cortex](../../reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex/)

## imagined-speech-acoustic-reference

- Table: [`imagined-speech-acoustic-reference.csv`](imagined-speech-acoustic-reference.csv) (234 slot-filled, 179 pattern match, usual design in 3, 3 read in full)
- Inclusion rule: Same population as the M06 topic (acoustic reconstruction from neural recordings during speech production). Design compared: the reference for trials without an audio track (imagined, covert, mimed, whispered): the same participant's overt recording of the same item, time-aligned (DTW). Boundary: overt-only studies have no such reference; class labels and text are other references; versions count once; prior = first public before 2022-07.
- Used in: [Synthesizing intelligible utterances from EEG of imagined speech](../../reviews/synthesizing-intelligible-utterances-from-eeg-of-imagined-speech/), [Towards Voice Reconstruction from EEG during Imagined Speech](../../reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech/), [VocalMind: a Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language](../../reviews/vocalmind-a-stereotactic-eeg-dataset-for-vocalized-mimed-and-imagined-speech-in-tonal-language/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework | 2022 |  |
| doi-10.1038-s41586-019-1119-1 |  |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus | 2021 |  |
| Speech Production in Intracranial Electroencephalography: iBIDS Dataset | 2022 |  |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks |  |  |
| Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach | 2021 |  |
| Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach | 2022 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |

## imagined-speech-detection-label-timing

- Table: [`imagined-speech-detection-label-timing.csv`](imagined-speech-detection-label-timing.csv) (234 slot-filled, 22 pattern match, usual design in 2, 3 read in full)
- Inclusion rule: Same population as M06 neural-speech-event-detection, restricted for the design count to detectors of imagined speech. Design compared: where the imagined-speech timing labels come from: copied or averaged from a paired overt or heard condition; paced by a visual stimulus during imagery; cue-locked windows. Boundary: overt, attempted and perceived detectors take labels from audio or task timing and are not classified here.
- Used in: [Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects](../../reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and/), [The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings](../../reviews/the-nested-hierarchy-of-overt-mouthed-and-imagined-speech-activity-evident-in-intracranial-recording/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding |  |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| doi-10.1016-j.celrep.2024.114924 |  |  |
| Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses | 2024 |  |
| Key considerations in designing a speech brain-computer interface | 2017 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| doi-10.1101-2024.03.16.585337 |  |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| doi-10.1101-2025.04.24.25326368 |  |  |
| doi-10.1109-tnsre.2022.3207624 | 2022 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings | 2019 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| The “Sound of Silence” in EEG — Cognitive voice activity detection |  |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Consistent spectro-spatial features of human ECoG successfully decode naturalistic behavioral states | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2023 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: A pilot study with an ALS participant | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal language | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Unsupervised Decoding of Long-Term, Naturalistic Human Neural Recordings | 2016 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings. | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |

## imagined-speech-eeg-segment-labelling

- Table: [`imagined-speech-eeg-segment-labelling.csv`](imagined-speech-eeg-segment-labelling.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders that classify imagined or covert vowels (two or more vowel classes) from scalp EEG, first public before 2022-11 (target first public 2023-05), as in the M06 and M12 entries of this review; versions merged by real title. Design compared: how the classified segment is located within the imagery period, by the cue protocol with a fixed rule (whole period, fixed windows or segments) or by inspection of the recorded signal (hand-labelled chunks). Boundary: labels of overt or perceived speech taken from audio, and artifact rejection by visual inspection, are not segment labelling.
- Used in: [Linguistic representation of vowels in speech imagery EEG](../../reviews/linguistic-representation-of-vowels-in-speech-imagery-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques |  |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible |  |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods |  |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |

## in-the-wild-sentence-benchmark

- Table: [`in-the-wild-sentence-benchmark.csv`](in-the-wild-sentence-benchmark.csv) (5 confirmed, 49 candidates read, 293 unread)
- Inclusion rule: Include studies that build sentence- or phrase-level audio-visual data with automatically generated transcriptions from video with uncontrolled recording conditions, such as broadcast, YouTube or TED, and define a test split for evaluation (record how the split was made). Boundary: exclude word-level data (LRW, LRW-1000). Exclude those that only reuse existing data or only add training data (no test split defined). Count different versions of the same study as one item.
- Used in: [Deep Audio-Visual Speech Recognition](../../reviews/deep-audio-visual-speech-recognition/), [Lip Reading Sentences in the Wild](../../reviews/lip-reading-sentences-in-the-wild/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip Reading Sentences in the Wild | 2017 | §4, Table 2 |
| Large-Scale Visual Speech Recognition |  | §5 |
| LRS3-TED: a large-scale dataset for visual speech recognition | 2018 | §2 |
| Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language |  | §1 |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 | §2 |

## lip-reading-corpus-source-and-scale

- Table: [`lip-reading-corpus-source-and-scale.csv`](lip-reading-corpus-source-and-scale.csv) (234 slot-filled, 371 pattern match, usual design in 130, 3 read in full)
- Inclusion rule: Machine lip-reading recognizers (visual-only or audio-visual) that recognise words, phrases, letters, digits, phones or sentences from lip or face video and report a recognition result, first public up to May 2017, merged by real title, plus every lip-reading corpus or decoder the target cites. Candidates: records with a camera modality whose title or component text names lip reading, speechreading, visual or audio-visual speech recognition, visemes, or a lip-reading corpus (OuluVS, AVLetters, CUAVE, GRID, LRW). Boundary: human speechreading and perception studies, neuroscience, synthesis and animation, enhancement and separation, voice-activity and prominence detection, lip tracking, tongue or ultrasound sensing and surveys are excluded; works with no source text are decided on the target's description. Classified by where the decoder's training and test video comes from (laboratory, studio or in-car recording versus broadcast or web video) and by its scale (speakers, classes). Every main-text keyword match for broadcast, television, TV, subtitle, YouTube, movie or film among the earlier studies is decided at the matching passage.
- Used in: [Lip Reading in the Wild](../../reviews/lip-reading-in-the-wild/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Visual Speech Recognition (InTech book chapter) |  |  |
| Visual Words for Automatic Lip-Reading (PhD thesis, 204pp) |  |  |
| Definition of Visual Speech Element and Research on a Method of Extracting Feature Vector for Korean Lip-Reading |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms |  |  |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild |  |  |
| arxiv-1611.06986 |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| End-To-End Visual Speech Recognition With LSTMs (ICASSP 2017) |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| A Diffusion Network Approach to Visual Speech Recognition |  |  |
| An audio-visual corpus for multimodal automatic speech recognition |  |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition |  |  |
| Development of Novel Lip-Reading Recognition Algorithm |  |  |
| 3D Convolutional Neural Networks for Cross Audio-Visual Matching Recognition |  |  |
| Deep Complementary Bottleneck Features for Visual Speech Recognition |  |  |
| An Investigation Into Features For Multi-View Lipreading |  |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition |  |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions |  |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition |  |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing |  |  |
| doi-10.1155-s1110865702206046 |  |  |
| Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise |  |  |
| Phoneme-to-Viseme Mapping for Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System |  |  |
| Multipose Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect |  |  |
| Automatic Visual Speech Recognition |  |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition |  |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition |  |  |
| Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines |  |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading |  |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models |  |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition |  |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition |  |  |
| isca-almajai09_avsp |  |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| isca-barker07_avsp |  |  |
| Finding phonemes: improving machine lip-reading |  |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers |  |  |
| Viseme Comparison Based on Phonetic Cues for Varying Speech Accents |  |  |
| Automatic lips reading for audio-visual speech processing and recognition |  |  |
| Audio-visual voice command recognition in noisy conditions |  |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments |  |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition |  |  |
| UWB-05-HSCAVC: A Czech audio-visual corpus for evaluation of visual speech parameterizations |  |  |
| isca-cisar05_avsp |  |  |
| Development and Testing of New Combined Visual Speech Parameterization |  |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition |  |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition |  |  |
| Bilingual corpus for AVASR using multiple sensors and depth information |  |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features |  |  |
| isca-gan07_avsp |  |  |
| Towards robust lipreading |  |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR |  |  |
| isca-gergen16_interspeech |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system |  |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| isca-heckmann03_avsp |  |  |
| isca-hilder09_avsp |  |  |
| isca-huang05d_interspeech |  |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition |  |  |
| isca-huang09b_interspeech |  |  |
| isca-hueber08_interspeech |  |  |
| Cross database training of audio-visual hidden Markov models for phone recognition |  |  |
| isca-karpov10 |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition |  |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data |  |  |
| isca-lan10_avsp |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| Visual Voice Mail to Text on the iPhone/iPad |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques |  |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR |  |  |
| An Extended Pose-Invariant Lipreading System |  |  |
| Continuous Pose-Invariant Lipreading |  |  |
| Patch-based analysis of visual speech from multiple views |  |  |
| isca-lucey08_interspeech |  |  |
| Speechreading using shape and intensity information |  |  |
| isca-marcheret04-interspeech |  |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition |  |  |
| Speech recognition using motion based lipreading |  |  |
| isca-matthews98_avsp |  |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS |  |  |
| isca-melenchon07_avsp |  |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| isca-movellan99_avsp |  |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| Lipreading using Convolutional Neural Network |  |  |
| isca-pachoud09_avsp |  |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Automatic speechreading of impaired speech |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| Exploiting lower face symmetry in appearance-based automatic speechreading |  |  |
| isca-potamianos05_avsp |  |  |
| isca-saitoh10_avsp |  |  |
| Development of communication support system using lip reading |  |  |
| isca-scanlon03_avsp |  |  |
| isca-scanlon04-interspeech |  |  |
| Mutual information based visual feature selection for lipreading |  |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors |  |  |
| isca-shen10_avsp |  |  |
| isca-shen13_avsp |  |  |
| CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition |  |  |
| Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech |  |  |
| isca-thangthai15b_avsp |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques |  |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training |  |  |
| Analysing the importance of different visual feature coefficients |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| isca-wu06d_interspeech |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition |  |  |
| isca-wu07d_interspeech |  |  |
| Consonant confusion structure based on machine classification of visual features in continuous speech |  |  |
| Automatic Lipreading in the Dutch Language |  |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition |  |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) |  |  |
| A Motion Based Approach for Audio-Visual Automatic Speech Recognition |  |  |
| Visual Speech Recognition using Histogram of Oriented Displacements |  |  |
| Multistream Articulatory Feature-Based Models for Visual Speech Recognition |  |  |
| Dictionary-Based Lip Reading Classification |  |  |
| Lip Location Normalized Training for Visual Speech Recognition |  |  |
| Multimodal Deep Learning |  |  |
| Unsupervised random forest manifold alignment for lipreading (Pei, Kim and Zha, ICCV 2013) |  |  |
| A compact representation of visual speech data using latent variables (Zhou et al., IEEE TPAMI 2014) |  |  |
| Lipreading with local spatiotemporal descriptors (Zhao, Barnard and Pietikainen, IEEE TMM 2009) |  |  |
| Deep learning of mouth shapes for sign language (Koller, Ney and Bowden, ICCV Workshops 2015) |  |  |
| Audio-visual speech recognition using deep bottleneck features and high-performance lipreading (Tamura et al., APSIPA 2015) |  |  |
| Classification and feature extraction by simplexization (Fu, Yan and Huang, IEEE TIFS 2008) |  |  |
| OuluVS2: a multi-view audiovisual database for non-rigid mouth motion analysis (Anina et al., FG 2015) |  |  |
| Extraction of visual features for lipreading (Matthews et al., IEEE TPAMI 2002) |  |  |
| AVICAR: audio-visual speech corpus in a car environment (Lee et al., Interspeech 2004) |  |  |
| An audio-visual corpus for speech perception and automatic speech recognition (Cooke et al., JASA 2006) |  |  |
| CUAVE: a new audio-visual database for multimodal human-computer interface research (Patterson et al., ICASSP 2002) |  |  |

## mandarin-lipreading-reference-transcripts

- Table: [`mandarin-lipreading-reference-transcripts.csv`](mandarin-lipreading-reference-transcripts.csv) (234 slot-filled, 62 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: The same Mandarin lip-reading decoder population, classified from the full text (reference list removed) by how the text references of the corpus are named: ASR-generated transcripts, broadcast subtitles or manuscripts, or manual checking or annotation. Boundary: mention counts (pattern match, upper bound), including descriptions of reused corpora; versions once. Population: Mandarin lip-reading decoders: text-output lip-reading, VSR or AVSR systems that take lip or face video at test and report a result on a Mandarin corpus (LRW-1000, CMLR, CAS-VSR, CN-CVS, CNVSRC, MAVD, own corpora). Excluded: perception, neuroimaging and education studies, surveys, dataset or challenge description papers that report no decoder (dataset papers with baseline decoders such as LRW-1000 are included), enhancement, separation, synthesis and talking-face generation, cued speech, keyword spotting, non-visual modalities, non-Mandarin decoders. Versions merged by title (titles filled from manifests). Dated by first public version against 2019-08 (window 2019-02 to 2020-02 = concurrent).
- Used in: [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../../reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/)

## multi-mode-speech-corpus

- Table: [`multi-mode-speech-corpus.csv`](multi-mode-speech-corpus.csv) (234 slot-filled, 24 pattern match, usual design in 14, 3 read in full)
- Inclusion rule: Studies or corpora that record the same speech material in normal (audible), whispered and silent (mouthed) modes with any non-acoustic or visual channel (EMG, EMA, ultrasound, lip or face video, neural recordings), and use or release the recordings. Boundary: acoustic-only whisper corpora, two-mode corpora without whisper and reviews are pattern matches only; versions of one study count once.
- Used in: [Visual-Only Recognition of Normal, Whispered and Silent Speech](../../reviews/visual-only-recognition-of-normal-whispered-and-silent-speech/)

## open-vocabulary-silent-speech-corpus

- Table: [`open-vocabulary-silent-speech-corpus.csv`](open-vocabulary-silent-speech-corpus.csv) (234 slot-filled, 110 pattern match, usual design in 62, 4 read in full)
- Inclusion rule: Studies whose ledger names silent (mouthed, silently articulated or unvoiced) speech, sentence-level or open- or large-vocabulary material, and a word error rate, with any signal (EMG, ultrasound, video, EEG, intracranial, acoustic sensing); the design compared is the recording signal and whether the corpus comes from a single speaker, counted by full-text pattern. Boundary: imagined or inner speech and silent reading match the ledger pattern and stay in the count (upper bound); closed command sets without sentences are excluded by the pattern; reviews count as pattern matches only; versions of one study count once.
- Used in: [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../../reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/)

## overt-speech-reference-for-imagined-eeg

- Table: [`overt-speech-reference-for-imagined-eeg.csv`](overt-speech-reference-for-imagined-eeg.csv) (234 slot-filled, 49 pattern match, usual design in 10, 2 read in full)
- Inclusion rule: Include EEG imagined-speech detection studies that construct or align imagined-speech ground-truth labels using overt speech or another explicit reference source. Boundary: exclude overt-speech recognition where overt speech itself is the decoder input, and distinguish directly observed labels from timing labels transferred from a paired overt utterance.
- Used in: [Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration](../../reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration/)

## paired-imagery-perception-neural-recordings

- Table: [`paired-imagery-perception-neural-recordings.csv`](paired-imagery-perception-neural-recordings.csv) (234 slot-filled, 112 pattern match, usual design in 83, 3 read in full)
- Inclusion rule: Neural recordings (any modality) in which the same participants both perceive and imagine the same speech or music stimuli in matched trials, so that imagined and perceived responses can be paired. Boundary: imagery-only or perception-only recordings are excluded; overt-versus-covert production without a perception condition is excluded; a recording reused across papers counts once per paper (unique studies).
- Used in: [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../../reviews/a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/), [Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping](../../reviews/zero-shot-imagined-speech-decoding-via-imagined-to-listened-meg-mapping/)

## reference-for-3d-tongue-display-from-measured-data

- Table: [`reference-for-3d-tongue-display-from-measured-data.csv`](reference-for-3d-tongue-display-from-measured-data.csv) (7345 slot-filled, 145 pattern match, usual design in 3, 4 read in full)
- Inclusion rule: Include systems that animate a 3D tongue shape (model, mesh or surface) frame by frame from direct measurements of the tongue during speech (ultrasound, EMA, optopalatography, tagged MRI), any signal. Boundary: exclude 3D tongues driven by acoustics, text, face motion or muscle commands, static 3D anatomy or static reconstructions of sustained sounds, 2D-only displays, face-only talking heads, perception (listener) studies of an animation, decoders and reviews; count versions once by title and one system once across papers. Rule tightened in triage (2026-12-01) to apply the population rules; the earlier wording included reconstructions and did not exclude perception studies.
- Used in: [Contour-based 3D tongue motion visualization using ultrasound image sequences](../../reviews/contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Progress in Animation of an EMA-Controlled Tongue Model for Acoustic-Visual Speech Synthesis |  |  |
| Speech animation using electromagnetic articulography as motion capture data |  |  |
| Contour-based 3D tongue motion visualization using ultrasound image sequences |  |  |
| A real-time framework for visual feedback of articulatory data using statistical shape models |  |  |
| Automatic animation of an articulatory tongue model from ultrasound images of the vocal tract | 2018 |  |
| Automatic animation of an articulatory tongue model from ultrasound images using Gaussian mixture regression | 2014 |  |
| A real-time framework for visual feedback of articulatory data using statistical shape models | 2016 |  |
| Opti-speech: a real-time, 3d visual feedback system for speech training | 2014 |  |
| From experiments to articulatory motion—A three dimensional talking head model | 2009 |  |
| From experiments to articulatory motion — A three dimensional talking head model | 2009 |  |
| Speech animation using EMA as motion capture data | 2013 |  |
| Optopalatograph: real-time feedback of tongue movement in 3D | 1998 |  |
| 3d tongue motion visualization based on ultrasound image sequences | 2014 |  |

## self-supervised-lip-reading-test-protocol

- Table: [`self-supervised-lip-reading-test-protocol.csv`](self-supervised-lip-reading-test-protocol.csv) (1526 slot-filled, 123 pattern match, usual design in 19, 5 read in full)
- Inclusion rule: The same 20 prior self-supervised lip-reading encoders as the M03 topic, classified by test protocol: the official test split of a public lip-reading benchmark with human-made transcripts (LRS2, LRS3, LRW, GRID, CMLR, CAS-VSR) versus self-made random splits scored against machine transcripts. Boundary: a study counts as public-benchmark if any visual-only result uses such a split.
- Used in: [SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations](../../reviews/synclipmae-contrastive-masked-pretraining-for-audio-visual-talking-face-representation/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Perfect match: Improved cross-modal embeddings for audio-visual synchronisation |  |  |
| Contrastive Learning of Global-Local Video Representations |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer (u-HuBERT) | 2022 |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data |  |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| LiRA: Learning Visual Speech Representations from Audio Through Self-Supervision | 2021 |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision | 2021 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Jointly Learning Visual and Auditory Speech Representations from Raw Data |  |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| Is Lip Region-of-Interest Sufficient for Lipreading? |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping | 2023 |  |

## silent-speech-prompt-text-selection

- Table: [`silent-speech-prompt-text-selection.csv`](silent-speech-prompt-text-selection.csv) (234 slot-filled, 1689 pattern match, usual design in 160, 8 read in full)
- Inclusion rule: Non-acoustic speech recognition or decoding studies (any signal) whose body text names silent, imagined, inner or lip-read speech, an automatic recognizer or decoder, and a recognition or decoding metric, classified by how the prompted text was chosen: closed word or command set; standard read corpus (phonetically or phoneme balanced, TIMIT, MOCHA, Harvard, CMU-Arctic, WSJ, CID); grammar or template sentences (GRID-type); a set chosen for users' needs or AAC (own use confirmed from the text); everyday greeting phrases (OuluVS, OuluVS2; own use confirmed); automatic text generation. Boundary: reviews, perception and clinical studies without an automatic recognizer, and studies without a metric are excluded; a study counts under every design its body text names (pattern match, upper bound for the first three designs); studies with no design detected stay in the population as unclassified; versions count once; prior means first public before 2018-10, concurrent 2018-10 to 2019-10, date unresolved when the month is unknown in 2018-2019.
- Used in: [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../../reviews/a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Visual Speech Recognition (InTech book chapter) |  |  |
| Visual Words for Automatic Lip-Reading (PhD thesis, 204pp) | 2014 |  |
| Definition of Visual Speech Element and Research on a Method of Extracting Feature Vector for Korean Lip-Reading | 2014 |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Video-Based Action Recognition Using Rate-Invariant Analysis of Covariance Trajectories | 2015 |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms |  |  |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| arxiv-1611.06986 | 2016 |  |
| Vid2speech: Speech Reconstruction from Silent Video (CVPR 2017) | 2017 |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| End-To-End Visual Speech Recognition With LSTMs (ICASSP 2017) |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| arxiv-1703.10893 | 2017 |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database (FG 2017) |  |  |
| Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading (ICCV 2011 study) | 2017 |  |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Estimating speech from lip dynamics | 2017 |  |
| Improved Speech Reconstruction from Silent Video (Ephrat & Peleg ICCV 2017) | 2017 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training (Wand & Schmidhuber) |  |  |
| End-to-End Multi-View Lipreading (Petridis & Pantic BMVC 2017) |  |  |
| XFlow: Cross-modal Deep Neural Networks for Audiovisual Classification | 2017 |  |
| arxiv-1709.04343 | 2017 |  |
| Updating the silent speech challenge benchmark with deep learning |  |  |
| Resolution limits on visual speech recognition (Bear ISVC 2015) |  |  |
| Some observations on computer lip-reading: moving from the dream to the reality (Bear SPIE) | 2017 |  |
| Which phoneme-to-viseme maps best improve visual-only computer lip-reading? (Bear 2014) | 2017 |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers (FAAVSP 2015) | 2017 |  |
| Finding phonemes: improving machine lip-reading (FAAVSP) | 2017 |  |
| Decoding visemes: improving machine lipreading (ICASSP version) |  |  |
| Decoding visemes: improving machine lipreading (PhD thesis, Bear 2017) |  |  |
| Visual gesture variability between talkers in continuous visual speech | 2017 |  |
| Understanding the visual speech signal |  |  |
| Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System |  |  |
| Combining Multiple Views for Visual Speech Recognition |  |  |
| Lip2AudSpec: Speech reconstruction from silent lip movements video | 2017 |  |
| Deep word embeddings for visual speech recognition |  |  |
| Visual Speech Enhancement |  |  |
| Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language |  |  |
| Visual-Only Recognition of Normal, Whispered and Silent Speech |  |  |
| End-to-End Audiovisual Speech Recognition | 2018 |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion | 2018 |  |
| arxiv-1804.03619 | 2018 |  |
| arxiv-1804.04121 | 2018 |  |
| arxiv-1804.11127 | 2018 |  |
| Comparing phonemes and visemes with DNN-based lipreading |  |  |
| Phoneme-to-viseme mappings: the good, the bad, and the ugly | 2018 |  |
| Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals | 2018 |  |
| Task-dependent modulation of the visual sensory thalamus assists visual-speech recognition | 2018 |  |
| arxiv-1805.09313 | 2018 |  |
| Can DNNs Learn to Lipread Full Sentences? |  |  |
| Towards Lipreading Sentences with Active Appearance Models |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| A Framework for Speechreading Acquisition Tools | 2018 |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed | 2018 |  |
| Emotion Recognition from Human Speech: Emphasizing on Relevant Feature Selection and Majority Voting Technique | 2018 |  |
| Large-Scale Visual Speech Recognition |  |  |
| arxiv-1807.07860 | 2018 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild |  |  |
| Lip-Reading Driven Deep Learning Approach for Speech Enhancement | 2018 |  |
| Contextual Audio-Visual Switching For Speech Enhancement in Real-World Environments | 2018 |  |
| Whispered-to-voiced Alaryngeal Speech Conversion with Generative Adversarial Networks | 2018 |  |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| EEG-based Subjects Identification based on Biometrics of Imagined Speech using EMD |  |  |
| Visual Speech Language Models | 2018 |  |
| Perfect match: Improved cross-modal embeddings for audio-visual synchronisation | 2018 |  |
| arxiv-1810.03414 | 2018 |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition | 2018 |  |
| Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition |  |  |
| Denoising convolutional autoencoder based B-mode ultrasound tongue image feature extraction |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading | 2019 |  |
| End-to-End Visual Speech Recognition for Small-Scale Datasets |  |  |
| arxiv-1904.03760 | 2019 |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts | 2019 |  |
| Learning from Videos with Deep Convolutional LSTM Networks |  |  |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| DNN-based Acoustic-to-Articulatory Inversion using Ultrasound Tongue Imaging | 2019 |  |
| arxiv-1904.07002 | 2019 |  |
| arxiv-1904.08248 | 2019 |  |
| Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading |  |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| arxiv-1905.12605 | 2019 |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| BowNet: Dilated Convolution Neural Network for Ultrasound Tongue Contour Extraction | 2019 |  |
| Transfer Learning for Ultrasound Tongue Contour Extraction with Different Domains | 2019 |  |
| arxiv-1906.06337 | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models |  |  |
| Ultrasound tongue imaging for diarization and alignment of child speech therapy sessions | 2019 |  |
| Lipper: Synthesizing Thy Speech using Multi-View Lipreading |  |  |
| Speaker-independent classification of phonetic segments from raw ultrasound in child speech | 2019 |  |
| arxiv-1907.04975 | 2019 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2019 |  |
| Multi-Grained Spatio-temporal Modeling for Lip-reading | 2019 |  |
| Alternative Visual Units for an Optimized Phoneme-Based Lipreading System |  |  |
| A Study of Joint Effect on Denoising Techniques and Visual Cues to Improve Speech Intelligibility in Cochlear Implant Simulation | 2019 |  |
| Statistical Analysis of the Relationship between Audio and Video Speech Parameters for Australian English | 2003 |  |
| Improvement of Three Simultaneous Speech Recognition By Using AV Integration and Scattering Theory for Humanoid | 2003 |  |
| Is it easier to lipread one's own speech gestures than those of somebody else? It seems not! | 2001 |  |
| A Diffusion Network Approach to Visual Speech Recognition | 1999 |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading | 2019 |  |
| Differential Representation of Articulatory Gestures and Phonemes in Precentral and Inferior Frontal Gyri | 2018 |  |
| doi-10.1007-978-3-319-54184-6_6 | 2016 |  |
| Towards an Intraoral-based Silent Speech Restoration System for Post-Laryngectomy Voice Replacement | 2017 |  |
| doi-10.1007-s10489-014-0629-7 | 2015 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| The Potential for a Speech Brain-Computer Interface Using Chronic Electrocorticography | 2019 |  |
| A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech |  |  |
| Current state of digital signal processing in myoelectric interfaces and related applications | 2015 |  |
| Data driven articulatory synthesis with deep neural networks | 2016 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| A silent speech system based on permanent magnet articulography and direct synthesis |  |  |
| Correlated lip motion and voice audio data | 2018 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| Neurolinguistics Research Advancing Development of a Direct-Speech Brain-Computer Interface | 2018 |  |
| Key considerations in designing a speech brain-computer interface | 2017 |  |
| Neural restoration of degraded audiovisual speech | 2012 |  |
| doi-10.1016-j.neuroimage.2017.10.011 | 2018 |  |
| doi-10.1016-j.neuron.2018.04.031 | 2018 |  |
| Trait related sensorimotor deficits in people who stutter: An EEG investigation of μ rhythm dynamics during spontaneous fluency | 2018 |  |
| A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy | 2018 |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Modeling Coarticulation in EMG-based Continuous Speech Recognition | 2010 |  |
| doi-10.1016-j.specom.2010.01.001 | 2010 |  |
| There Goes the Neighborhood: Lipreading and the Structure of the Mental Lexicon | 2011 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Automatic animation of an articulatory tongue model from ultrasound images of the vocal tract | 2018 |  |
| Updating the Silent Speech Challenge benchmark with deep learning | 2018 |  |
| doi-10.1038-nature11020 | 2012 |  |
| doi-10.1038-nature12935 |  |  |
| doi-10.1038-nrn3158 | 2012 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| doi-10.1038-s41586-019-1119-1 | 2019 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production | 2019 |  |
| Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates | 2019 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification | 2016 |  |
| doi-10.1088-1741-2552-aa8235 | 2018 |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| doi-10.1088-1741-2552-aac965 | 2018 |  |
| Brain-to-speech decoding will require linguistic and pragmatic data | 2018 |  |
| doi-10.1088-1741-2560-11-3-035015 | 2014 |  |
| doi-10.1088-1741-2560-13-5-056004 | 2016 |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| doi-10.1088-1741-2560-7-5-056007 | 2010 |  |
| doi-10.1088-1741-2560-8-4-046028 | 2011 |  |
| Development of Novel Lip-Reading Recognition Algorithm | 2017 |  |
| 3D Convolutional Neural Networks for Cross Audio-Visual Matching Recognition | 2017 |  |
| Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Blocks | 2019 |  |
| Session Independent Non-Audible Speech Recognition Using Surface Electromyography | 2005 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| doi-10.1109-icassp.2006.1660093 | 2006 |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture | 2007 |  |
| Voice conversion for various types of body transmitted speech | 2009 |  |
| Deep Complementary Bottleneck Features for Visual Speech Recognition | 2016 |  |
| Lipreading with Long Short-Term Memory | 2016 |  |
| Visual-Only Recognition of Normal, Whispered and Silent Speech | 2018 |  |
| doi-10.1109-iccme.2012.6275604 |  |  |
| An Investigation Into Features For Multi-View Lipreading | 2010 |  |
| Resolution Limits on Visual Speech Recognition | 2014 |  |
| doi-10.1109-iscslp.2012.6423522 | 2012 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals | 2017 |  |
| Speaker-Independent Silent Speech Recognition from Flesh-Point Articulatory Movements Using an LSTM Neural Network | 2017 |  |
| Speaker-Adaptive Acoustic-Articulatory Inversion using Cascaded Gaussian Mixture Regression | 2015 |  |
| Generating Intelligible Audio Speech from Visual Speech | 2017 |  |
| Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy | 2017 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| A BCI for Real-Time Speech Synthesis via EEG Motor Imagery | 2018 |  |
| Deep Audio-Visual Speech Recognition | 2019 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| The Role of Auditory and Visual Speech in Word Learning at 18 Months and in Adulthood | 2017 |  |
| Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics | 2017 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Unvoiced speech recognition using tissue-conductive acoustic sensor | 2007 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| doi-10.1155-s1110865702206046 |  |  |
| doi-10.1371-journal.pbio.1001251 | 2012 |  |
| doi-10.1371-journal.pcbi.1004288 | 2015 |  |
| Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces | 2016 |  |
| Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex | 2019 |  |
| Spatio-Temporal Progression of Cortical Activity Related to Continuous Overt and Covert Speech Production in a Reading Task | 2016 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| doi-10.14400-jdc.2016.14.8.233 | 2016 |  |
| Desarrollo de interfaces para la detección del habla sub-vocal | 2013 |  |
| Subvocal Speech Recognition via Close-Talk Microphone and Surface Electromyogram Using Deep Learning | 2017 |  |
| Development of speech prostheses: current status and recent advances | 2010 |  |
| Exploiting visual information for NAM recognition | 2009 |  |
| Numerical Simulation of Air Flow through Glottis during Very Weak Whisper Sound Production | 2011 |  |
| Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese | 2019 |  |
| Accuracy increase for automatic visual Russian speech recognition: optimization of viseme classes | 2018 |  |
| Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition |  |  |
| Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface |  |  |
| Silent Speech: Restoring the Power of Speech to People whose Larynx has been Removed | 2018 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise | 2006 |  |
| Technologies for Processing Body-Conducted Speech Detected with Non-Audible Murmur Microphone | 2009 |  |
| Multimodal HMM-based speech-to-speech conversion system for silent speech interfaces | 2009 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Announcing the Electromagnetic Articulography (Day 1) Subset of the mngu0 Articulatory Corpus | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications | 2014 |  |
| Reconstructing intelligible audio speech from visual speech features | 2015 |  |
| Non-audible murmur enhancement based on statistical conversion using air- and body-conductive microphones in noisy environments | 2015 |  |
| UltraSuite: A Repository of Ultrasound and Acoustic Data from Child Speech Therapy Sessions | 2018 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Predicting F0 and voicing from NAM-captured whispered speech | 2008 |  |
| Decoding Speech Comprehension from Continuous EEG recordings | 2019 |  |
| Characterization and Decoding of Speech Representations From the Electrocorticogram | 2015 |  |
| doi-10.31142-ijtsrd5774 | 2017 |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| doi-10.3389-fnhum.2014.00125 |  |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| doi-10.3389-fninf.2019.00074 | 2019 |  |
| doi-10.3389-fnins.2011.00065 | 2011 |  |
| doi-10.3389-fnins.2015.00217 | 2015 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| Target Speaker Detection with Concealed EEG Around the Ear | 2016 |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex | 2018 |  |
| Decoding Inner Speech Using Electrocorticography: Progress and Challenges Toward a Speech Prosthesis | 2018 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings | 2019 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| doi-10.3389-fpsyg.2011.00255 | 2011 |  |
| The ConDialInt Model: Condensation, Dialogality, and Intentionality Dimensions of Inner Speech Within a Hierarchical Predictive Control Framework | 2019 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar | 2016 |  |
| Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface | 2018 |  |
| Statistical electrolaryngeal speech production toward voice restoration | 2017 |  |
| DNN-based Acoustic-to-Articulatory Inversion using Ultrasound Tongue Imaging | 2019 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography | 2008 |  |
| A Spectral Mapping Method for EMG-based Recognition of Silent Speech | 2010 |  |
| Session-Independent EMG-Based Speech Recognition | 2011 |  |
| Phoneme-to-Viseme Mapping for Visual Speech Recognition | 2012 |  |
| Towards a Silent Speech Interface for Portuguese: Surface Electromyography and the nasality challenge | 2010 |  |
| Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography | 2016 |  |
| Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing | 2016 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Towards Augmentative Speech Communication | 2011 |  |
| Automatic Visual Speech Recognition | 2012 |  |
| Silent Speech Recognition by Surface Electromyography | 2016 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition | 2004 |  |
| Audio-visual speech-processing system for Polish applicable to human-computer interaction | 2018 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor | 2007 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data | 2011 |  |
| Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition | 2017 |  |
| Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines | 2015 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| Automatic Visual Speech Recognition | 2011 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition |  |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-Robust Audio-Visual Speech Recognition |  |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| The Conversation: Deep Audio-Visual Speech Enhancement | 2018 |  |
| Deep Lip Reading: a comparison of models and an online application | 2018 |  |
| Deep Lip Reading: A Comparison of Models and an Online Application | 2018 |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| My lips are concealed: Audio-visual speech enhancement through obstructions | 2019 |  |
| My Lips Are Concealed: Audio-Visual Speech Enhancement Through Obstructions | 2019 |  |
| Synthetic faces as a lipreading support | 1998 |  |
| Human Mouth State Detection Using Low Frequency Ultrasound | 2013 |  |
| Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise | 2006 |  |
| Enhancing Audio Speech using Visual Speech Features | 2009 |  |
| Enhancing Audio Speech using Visual Speech Features | 2009 |  |
| Enhancing Audio Speech using Visual Speech Features | 2009 |  |
| Acoustic-to-Articulatory Inversion based on Local Regression | 2010 |  |
| In search of Non-uniqueness in the Acoustic-to-Articulatory Mapping | 2009 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| Articulatory-based conversion of foreign accents with deep neural networks | 2015 |  |
| isca-badino17_interspeech | 2017 |  |
| Retargeting cued speech hand gestures for different talking heads and speakers | 2008 |  |
| isca-baldwin99_avsp | 1999 |  |
| Using Articulatory Features and Inferred Phonological Segments in Zero Resource Speech Processing | 2015 |  |
| Speech planning as an index of speech motor control maturity | 2013 |  |
| Audio-Visual Speech Fragment Decoding | 2007 |  |
| isca-barker07_avsp | 2007 |  |
| Finding phonemes: improving machine lip-reading | 2015 |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers | 2015 |  |
| Data-driven design of a sentence list for an articulatory speech corpus | 2013 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| Audiovisual Speech Enhancement Based on the Association between Speech Envelope and Video Features | 2003 |  |
| isca-berthommier04_interspeech | 2004 |  |
| Viseme Comparison Based on Phonetic Cues for Varying Speech Accents | 2015 |  |
| Viseme Comparison Based on Phonetic Cues for Varying Speech Accents |  |  |
| Modeling Labial Coarticulation with Bidirectional Gated Recurrent Networks and Transfer Learning | 2019 |  |
| Advances in combined electro-optical palatography | 2012 |  |
| Towards Minimally Invasive Velar State Detection in Normal and Silent Speech | 2016 |  |
| Towards Minimally Invasive Velar State Detection in Normal and Silent Speech |  |  |
| Robust articulatory speech synthesis using deep neural networks for BCI applications | 2014 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a Pilot Study | 2015 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study |  |  |
| Temporal dynamics of the speech readiness potential, and its use in a neural decoder of speech-related movements | 2015 |  |
| Temporal dynamics of the speech readiness potential, and its use in a neural decoder of speech-motor intention | 2015 |  |
| Air-Tissue Boundary Segmentation in Real-Time Magnetic Resonance Imaging Video Using Semantic Segmentation with Fully Convolutional Networks | 2018 |  |
| isca-cai10 |  |  |
| An Analytic Modeling Approach to Enhancing Throat Microphone Speech Commands for Keyword Spotting | 2010 |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface | 2011 |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model |  |  |
| Design and Recording of Czech Sign Language Corpus for Automatic Sign Language Recognition | 2007 |  |
| A new Italian dataset of parallel acoustic and articulatory data | 2015 |  |
| isca-cao17_interspeech | 2017 |  |
| isca-chaloupka04-interspeech |  |  |
| Automatic lips reading for audio-visual speech processing and recognition | 2004 |  |
| Visual Speech Segmentation and Speaker Recognition for Transcription of TV News | 2006 |  |
| Audio-visual voice command recognition in noisy conditions | 2008 |  |
| Audio-visual television broadcast programs processing, transcription, indexing and searching | 2010 |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| isca-cisar04-interspeech | 2004 |  |
| UWB-05-HSCAVC: A Czech audio-visual corpus for evaluation of visual speech parameterizations | 2005 |  |
| isca-cisar05_avsp | 2005 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| Development and testing of new combined visual speech parameterization | 2007 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| Reconstructing intelligible audio speech from visual speech features | 2015 |  |
| Voicing classification of visual speech using convolutional neural networks | 2015 |  |
| Reconstructing intelligible audio speech from visual speech features | 2015 |  |
| isca-cox08_avsp | 2008 |  |
| Discovering patterns in visual speech | 2015 |  |
| Error analysis of extracted tongue contours from 2D ultrasound images | 2015 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Lip representation by image ellipse | 2000 |  |
| isca-czap11_avsp | 2011 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Lip-reading based on a fully automatic statistical model | 2002 |  |
| The LIUM-AVS database: a corpus to test lip segmentation and speechreading systems in natural conditions |  |  |
| isca-daubias05_interspeech | 2005 |  |
| Audio-visual speaker identification using the CUAVE database | 2005 |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| isca-dean07_avsp | 2007 |  |
| isca-dean07_interspeech | 2007 |  |
| isca-dean08_interspeech | 2008 |  |
| Audio-visual speech enhancement with AVCDCN (audio-visual codebook dependent cepstral normalization) | 2002 |  |
| Continuous episodic memory based speech recognition using articulatory dynamics | 2011 |  |
| Disordered Speech Recognition Using Acoustic and sEMG Signals | 2009 |  |
| isca-deng09_interspeech | 2009 |  |
| Towards a Practical Silent Speech Recognition System | 2014 |  |
| Towards a Practical Silent Speech Recognition System |  |  |
| Codebook Clustering for Unit Selection based EMG-to-Speech Conversion | 2015 |  |
| Investigating Objective Intelligibility in Real-Time EMG-to-Speech Conversion | 2018 |  |
| Audiovisual discrimination of CV syllables: a simultaneous fMRI-EEG study | 2012 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading | 1994 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| Creating and controlling video-realistic talking heads | 2001 |  |
| Articulatory synthesis using corpus-based estimation of line spectrum pairs | 2005 |  |
| Can you tell if tongue movements are real or synthesized? | 2009 |  |
| UltraSuite: A Repository of Ultrasound and Acoustic Data from Child Speech Therapy Sessions | 2018 |  |
| UltraSuite: A Repository of Ultrasound and Acoustic Data from Child Speech Therapy Sessions | 2018 |  |
| UltraSuite: A Repository of Ultrasound and Acoustic Data from Child Speech Therapy Sessions | 2018 |  |
| Synchronising audio and ultrasound by learning cross-modal embeddings | 2019 |  |
| Synchronising audio and ultrasound by learning cross-modal embeddings | 2019 |  |
| Automatic animation of an articulatory tongue model from ultrasound images using Gaussian mixture regression | 2014 |  |
| Reconstruction of mistracked articulatory trajectories | 2014 |  |
| The "Audio-Visual Face Cover Corpus": Investigations into audio-visual speech and speaker recognition | 2012 |  |
| The 'Audio-Visual Face Cover Corpus': Investigations into audio-visual speech and speaker recognition when the speaker's face is occluded by facewear | 2012 |  |
| Relying on critical articulators to estimate vocal tract spectra in an articulatory-acoustic database | 2010 |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces | 2000 |  |
| Enhancing Multimodal Silent Speech Interfaces with Feature Selection | 2014 |  |
| Enhancing Multimodal Silent Speech Interfaces with Feature Selection |  |  |
| Visual Speech Enhancement | 2018 |  |
| isca-gabbay18_interspeech |  |  |
| Visual Speech Enhancement | 2018 |  |
| Bilingual corpus for AVASR using multiple sensors and depth information | 2011 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An audio-visual speech recognition framework based on articulatory features | 2007 |  |
| isca-gan07_avsp | 2007 |  |
| Towards robust lipreading |  |  |
| isca-gao19e_interspeech | 2019 |  |
| isca-gemello05_interspeech | 2005 |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR | 2016 |  |
| isca-gergen16_interspeech | 2016 |  |
| Information theoretic acoustic feature selection for acoustic-to-articulatory inversion | 2013 |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography | 2014 |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Corpus | 2017 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| Spectro-Temporal Interactions in Auditory and Auditory-Visual Speech Processing | 2003 |  |
| Word Identification using Phonetic Features: towards a method to support multivariate fMRI speech decoding |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Audio-visual feature selection and reduction for emotion classification | 2008 |  |
| Speaker-dependent audio-visual emotion recognition | 2009 |  |
| Emotion Recognition from Speech using Extended Feature Selection and a Simple Classifier | 2009 |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| isca-heckmann01_avsp | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| isca-heckmann03_avsp | 2003 |  |
| Audio-visual Evaluation and Detection of Word Prominence in a Human-Machine Interaction Scenario | 2012 |  |
| Feature-level Decision Fusion for Audio-visual Word Prominence Detection | 2016 |  |
| Continuous Speech Recognition from ECoG |  |  |
| isca-heracleous05b_interspeech | 2005 |  |
| isca-heracleous09_interspeech | 2009 |  |
| isca-heracleous10 |  |  |
| Non-Audible Murmur recognition based on fusion of audio and visual streams | 2010 |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| Non-Audible Murmur Recognition Based on Fusion of Audio and Visual Streams | 2010 |  |
| Impact of Different Feedback Mechanisms in EMG-based Speech Recognition | 2011 |  |
| isca-hilder09_avsp | 2009 |  |
| In pursuit of visemes | 2010 |  |
| isca-hofe10 |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing | 2010 |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing | 2010 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA | 2011 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA |  |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers | 2013 |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Comparison of HMM and TMDN methods for lip synchronisation | 2010 |  |
| Characterizing Silent and Pseudo-Silent Speech using Radar-like Sensors | 2009 |  |
| isca-holzrichter09_interspeech |  |  |
| Characterizing Silent and Pseudo-Silent Speech using Radar-like Sensors | 2009 |  |
| Correcting Korean Vowel Speech Recognition Errors with Limited Lip Features | 2004 |  |
| isca-howell13_avsp | 2013 |  |
| Consonant Classification in Mandarin Based on the Depth Image Feature: A Pilot Study | 2019 |  |
| isca-huang03_avsp | 2003 |  |
| Mixture Language Models for Call Routing | 2004 |  |
| isca-huang05d_interspeech | 2005 |  |
| isca-huang05e_interspeech | 2005 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| isca-hueber08_interspeech |  |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| isca-hueber08b_interspeech | 2008 |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| isca-hueber09_interspeech |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface |  |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface |  |  |
| Cross-speaker Acoustic-to-Articulatory Inversion using Phone-based Trajectory HMM for Pronunciation Training | 2012 |  |
| Speaker Adaptation of an Acoustic-Articulatory Inversion Model using Cascaded Gaussian Mixture Regressions | 2013 |  |
| Speaker Adaptation of an Acoustic-Articulatory Inversion Model using Cascaded Gaussian Mixture Regressions | 2013 |  |
| isca-illa18_interspeech | 2018 |  |
| isca-illa19_interspeech | 2019 |  |
| Evaluating Audiovisual Source Separation in the Context of Video Conferencing | 2019 |  |
| Evaluating Audiovisual Source Separation in the Context of Video Conferencing | 2019 |  |
| Real-time audio-visual voice activity detection for speech recognition in noisy environments | 2010 |  |
| isca-janke10 |  |  |
| Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition | 2010 |  |
| Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition | 2010 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging | 2016 |  |
| Palate-referenced articulatory features for acoustic-to-articulator inversion | 2014 |  |
| Towards Continuous Speech Recognition Using Surface Electromyography | 2006 |  |
| Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database | 1998 |  |
| Visual front-end wars: Viola-Jones vs Fourier Lucas-Kanade | 2013 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Incorporating visual information for spoken term detection | 2015 |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors | 2019 |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors | 2019 |  |
| Audio-Visual Speech Asynchrony Modeling in a Talking Head | 2009 |  |
| Audio-Visual Speech Asynchrony Modeling in a Talking Head | 2009 |  |
| isca-karpov10 | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Validating rt-MRI based articulatory representations via articulatory recognition | 2011 |  |
| Speech Estimation in Non-Stationary Noise Environments Using Timing Structures between Mouth Movements and Sound Signals | 2010 |  |
| Speaker Separation Using Visual Speech Features and Single-channel Audio | 2013 |  |
| Using audio and visual information for single channel speaker separation | 2015 |  |
| Development of a lip-sync algorithm based on an audio-visual corpus | 2001 |  |
| Development of a lip-sync algorithm based on an audio-visual corpus | 2001 |  |
| Speaker discriminability for visual speech modes | 2009 |  |
| isca-kim10g_interspeech | 2010 |  |
| Kinematic Analysis of Tongue Movement Control in Spastic Dysarthria | 2010 |  |
| Estimation of the movement trajectories of non-crucial articulators based on the detection of crucial moments and physiological constraints | 2014 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| The Contribution of Lip Protrusion to Anglo-English /r/: Evidence from Hyper- and Non-Hyperarticulated Speech | 2019 |  |
| Reconstructing Tongue Movements from Audio and Video | 2006 |  |
| Audio-visual phoneme classification for pronunciation training applications | 2007 |  |
| Audio-visual phoneme classification for pronunciation training applications | 2007 |  |
| isca-kolossa09_avsp | 2009 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Exploring ROI size in deep learning based lipreading | 2017 |  |
| MobiLipNet: Resource-efﬁcient deep learning based lipreading | 2019 |  |
| MobiLipNet: Resource-Efficient Deep Learning Based Lipreading |  |  |
| Innovations in Czech Audio-Visual Speech Synthesis for Precise Articulation | 2007 |  |
| Evaluation of synthesized sign and visual speech by deaf | 2008 |  |
| Using deep neural networks to estimate tongue movements from speech face motion | 2017 |  |
| Learning the mapping function from voltage amplitudes to sensor positions in 3D-EMA using deep neural networks | 2017 |  |
| isca-lan09_avsp | 2009 |  |
| isca-lan10_avsp | 2010 |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| isca-lee04m-interspeech | 2004 |  |
| AVICAR: audio-visual speech corpus in a car environment | 2004 |  |
| AVICAR: Audio-Visual Speech Corpus in a Car Environment | 2004 |  |
| isca-lee07b_interspeech | 2007 |  |
| Preventing an External Acoustic Noise from being Misrecognized as a Speech Recognition Object by Confirming the Lip Movement Image Signal | 2007 |  |
| CNN-based phoneme classifier from vocal tract MRI learns embedding consistent with articulatory topology |  |  |
| Cross Linguistic Comparison of Mandarin and English EMA Articulatory Data | 2012 |  |
| Speaker verification based on fusion of acoustic and articulatory information | 2013 |  |
| Extraction of 3D facial motion parameters from mirror-reflected multi-view video for audio-visual synthesis | 2001 |  |
| Extraction of 3D Facial Motion Parameters from Mirror-Reflected Multi-View Video for Audio-Visual Synthesis | 2001 |  |
| HMM-based Text-to-Articulatory-Movement Prediction and Analysis of Critical Articulators | 2010 |  |
| Feature-Space Transform Tying in Unified Acoustic-Articulatory Modelling for Articulatory Control of HMM-based Speech Synthesis | 2011 |  |
| Audio-visual continuous speech recognition using a coupled hidden Markov model | 2002 |  |
| Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks | 2016 |  |
| Inner Lips Parameter Estimation based on Adaptive Ellipse Model | 2017 |  |
| Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach | 2018 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |
| Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech | 2019 |  |
| Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition | 2019 |  |
| isca-liu19j_interspeech | 2019 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| isca-lucey07_avsp | 2007 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| Continuous Pose-Invariant Lipreading | 2008 |  |
| Patch-based analysis of visual speech from multiple views | 2008 |  |
| isca-lucey08_interspeech |  |  |
| Continuous pose-invariant lipreading | 2008 |  |
| Speechreading using shape and intensity information | 1996 |  |
| Speaker identification by lipreading |  |  |
| Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models | 2009 |  |
| Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models | 2009 |  |
| Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models | 2009 |  |
| Investigating the Lombard Effect Inﬂuence on End-to-End Audio-Visual Speech Recognition | 2019 |  |
| isca-ma19b_interspeech | 2019 |  |
| isca-maguer17_interspeech | 2017 |  |
| An HMM/DNN Comparison for Synchronized Text-to-speech and Tongue Motion Synthesis | 2017 |  |
| Speech Recognition Using EMG; Mime Speech Recognition |  |  |
| isca-marcheret04-interspeech | 2004 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Detecting Audio-Visual Synchrony Using Deep Neural Networks | 2015 |  |
| isca-martinez04-interspeech | 2004 |  |
| Speech recognition using motion based lipreading | 2004 |  |
| Multimodal Exemplar-based Voice Conversion using Lip Features in Noisy Environments | 2014 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| isca-matthews98_avsp |  |  |
| Robust Bimodal Person Identification using Face and Speech with Limited Training Data and Corruption of Both Modalities | 2011 |  |
| The Use of Low-Frequency Ultrasound for Voice Activity Detection | 2014 |  |
| The Use of Low-Frequency Ultrasound for Voice Activity Detection |  |  |
| Low Frequency Ultrasonic Voice Activity Detection using Convolutional Neural Networks | 2015 |  |
| Comparison of speech quality with and without sensors in electromagnetic articulograph AG 501 recording | 2014 |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs | 2018 |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs | 2018 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Objective Viseme Extraction and Audiovisual Uncertainty: Estimation Limits between Auditory and Visual Modes | 2007 |  |
| Objective Viseme Extraction and Audiovisual Uncertainty: Estimation Limits between Auditory and Visual Modes | 2007 |  |
| isca-melenchon07_avsp | 2007 |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face | 2008 |  |
| isca-meltzner08_interspeech | 2008 |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face | 2008 |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face | 2008 |  |
| The MUTE Silent Speech Recognition System | 2013 |  |
| The MUTE Silent Speech Recognition System |  |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Noisy audio speech enhancement using Wiener filters derived from visual speech | 2007 |  |
| Noisy audio speech enhancement using Wiener filters derived from visual speech | 2007 |  |
| Noisy audio speech enhancement using Wiener filters derived from visual speech | 2007 |  |
| Estimation of Speech Lip Features from Discrete Cosinus Transform | 2010 |  |
| GMM mapping of CS visual features from speech spectral features | 2013 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| A study of the effectiveness of articulatory strokes for phonemic recognition | 2011 |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement | 2013 |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement based on Real-Time Statistical Voice Conversion | 2013 |  |
| isca-movellan99_avsp | 1999 |  |
| isca-nakagiri06_interspeech |  |  |
| Impact of Various Small Sound Source Signals on Voice Conversion Accuracy in Speech Communication Aid for Laryngectomees | 2007 |  |
| Electrolaryngeal Speech Enhancement Based on Statistical Voice Conversion | 2009 |  |
| PRAV: A Phonetically Rich Audio Visual Corpus | 2017 |  |
| PRAV: A Phonetically Rich Audio Visual Corpus | 2017 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment? | 2011 |  |
| On Acquiring Speech Production Knowledge from Articulatory Measurements for Phoneme Recognition | 2009 |  |
| isca-newman10_avsp | 2010 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| Lipreading using Convolutional Neural Network | 2014 |  |
| Lipreading using Convolutional Neural Network | 2014 |  |
| Multimodal SpeakerBeam: Single channel target speech extraction with audio-visual speaker clues | 2019 |  |
| Formant Trajectories for Acoustic-to-Articulatory Inversion | 2009 |  |
| Lip segmentation using adaptive color space training | 2008 |  |
| Missing samples estimation in electromagnetic articulography data using equality constrained Kalman smoother | 2014 |  |
| isca-pachoud09_avsp | 2009 |  |
| Estimation of the air-tissue boundaries of the vocal tract in the mid-sagittal plane from electromagnetic articulograph data | 2015 |  |
| Noise-based audio-visual fusion for robust speech recognition | 2001 |  |
| isca-patterson01_avsp | 2001 |  |
| A novel method of formant analysis and glottal inverse filtering | 1998 |  |
| End-to-End Audiovisual Fusion with LSTMs | 2017 |  |
| Detection of specific mispronunciations using audiovisual features | 2010 |  |
| Acoustic Correlates for Perceived Effort Levels in Expressive Speech | 2015 |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| Exploiting lower face symmetry in appearance-based automatic speechreading | 2005 |  |
| Predicting tongue shapes from a few landmark locations | 2008 |  |
| Predicting tongue shapes from a few landmark locations | 2008 |  |
| Estimating missing data sequences in X-ray microbeam recordings | 2010 |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading | 2019 |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading |  |  |
| Automatic Data-Driven Learning of Articulatory Primitives from Real-Time MRI Data using Convolutive NMF with Sparseness Constraints | 2011 |  |
| Articulatory settings facilitate mechanically advantageous motor control of vocal tract articulators | 2013 |  |
| Stochastic calculus, non-linear filtering, and the internal model principle: implications for articulatory speech recognition | 1998 |  |
| isca-raugas10 |  |  |
| Multi resolution discriminative models for subvocalic speech recognition | 2010 |  |
| Multi Resolution Discriminative Models for Subvocalic Speech Recognition | 2010 |  |
| Identifying articulatory goals from kinematic data using principal differential analysis | 2010 |  |
| Ultrasound Tongue Imaging for Diarization and Alignment of Child Speech Therapy Sessions | 2019 |  |
| Preliminary inversion mapping results with a new EMA corpus | 2009 |  |
| Announcing the Electromagnetic Articulography (Day 1) Subset of the mngu0 Articulatory Corpus | 2011 |  |
| Announcing the Electromagnetic Articulography (Day 1) Subset of the mngu0 Articulatory Corpus | 2011 |  |
| On the Evaluation of Inversion Mapping Performance in the Acoustic Domain | 2013 |  |
| Estimating velum height from acoustics during continuous speech | 1999 |  |
| Towards Automatic Speech Identiﬁcation from Vocal Tract Shape Dynamics in Real-time MRI | 2018 |  |
| Towards Automatic Speech Identification from Vocal Tract Shape Dynamics in Real-time MRI | 2018 |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| isca-saitoh10_avsp | 2010 |  |
| Development of communication support system using lip reading | 2011 |  |
| isca-saitoh13_avsp | 2013 |  |
| isca-saitoh19_avsp | 2019 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| isca-scanlon03_avsp | 2003 |  |
| isca-scanlon04-interspeech | 2004 |  |
| Mutual information based visual feature selection for lipreading | 2004 |  |
| Is it easier to lipread one’s own speech gestures than those of somebody else? it seems not! | 2001 |  |
| Is it easier to lipread one’s own speech gestures than those of somebody else? It seems not! | 2001 |  |
| isca-seko13_avsp | 2013 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion | 2018 |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion |  |  |
| isca-shao06_interspeech | 2006 |  |
| Real Time Online Visual End Point Detection Using Unidirectional LSTM | 2019 |  |
| Real Time Online Visual End Point Detection Using Unidirectional LSTM | 2019 |  |
| isca-shdaifat03_avsp | 2003 |  |
| isca-shdaifat05_interspeech | 2005 |  |
| isca-shen10_avsp | 2010 |  |
| isca-shen13_avsp | 2013 |  |
| Identifying input features for development of real-time translation of neural signals to text | 2019 |  |
| Large-Scale Visual Speech Recognition | 2019 |  |
| isca-shillingford19_interspeech |  |  |
| MobiVSR: Efﬁcient and Light-weight Neural Network for Visual Speech Recognition on Mobile Devices | 2019 |  |
| MobiVSR: Efficient and Light-weight Neural Network for Visual Speech Recognition on Mobile Devices |  |  |
| Analysis of acoustic-to-articulatory speech inversion across different accents and languages | 2017 |  |
| isca-sivaraman17_interspeech | 2017 |  |
| isca-sridhar10 | 2010 |  |
| Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition | 2010 |  |
| Combining Residual Networks with LSTMs for Lipreading | 2017 |  |
| isca-stafylakis17_interspeech |  |  |
| Combining Residual Networks with LSTMs for Lipreading | 2017 |  |
| Towards unsupervised articulatory resynthesis of German utterances using EMA data | 2009 |  |
| Towards Lipreading Sentences with Active Appearance Models | 2017 |  |
| Silent-Speech Command Word Recognition using Electro-Optical Stomatography | 2016 |  |
| Silent-Speech Command Word Recognition using Electro-Optical Stomatography | 2016 |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| isca-su18b_interspeech | 2018 |  |
| Tongue Segmentation with Geometrically Constrained Snake Model | 2018 |  |
| Sparse smoothing of articulatory features from Gaussian mixture model based acoustic-to-articulatory inversion: benefit to speech recognition | 2014 |  |
| A Preliminary Study on Cross-Databases Emotion Recognition using the Glottal Features in Speech | 2012 |  |
| isca-taguchi18_interspeech | 2018 |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones | 2015 |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones in Noisy Environments | 2015 |  |
| Voice activity detection based on fusion of audio and visual information | 2009 |  |
| Decision fusion by boosting method for multi-modal voice activity detection | 2010 |  |
| isca-tamura08_avsp | 2008 |  |
| CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition | 2010 |  |
| isca-tamura10c | 2010 |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| isca-tamura17_avsp |  |  |
| Audio-visual Voice Conversion Using Deep Canonical Correlation Analysis for Deep Bottleneck Features | 2018 |  |
| A Hybrid Approach to Electrolaryngeal Speech Enhancement Based on Spectral Subtraction and Statistical Voice Conversion | 2013 |  |
| Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech | 2014 |  |
| Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech |  |  |
| An Unsupervised Visual-only Voice Activity Detection Approach Using Temporal Orofacial Features | 2015 |  |
| An Unsupervised Visual-only Voice Activity Detection Approach Using Temporal Orofacial Features | 2015 |  |
| Improving Boundary Estimation in Audiovisual Speech Activity Detection Using Bayesian Information and Dynamic Programming | 2016 |  |
| Bimodal Recurrent Neural Network for Audiovisual Voice Activity Detection | 2017 |  |
| Audiovisual Speech Activity Detection with Advanced Long Short-Term Memory | 2018 |  |
| BioKIT - real-time decoder for biosignal processing | 2014 |  |
| A French-Spanish Multimodal Speech Communication Corpus Incorporating Acoustic Data, Facial, Hands and Arms Gestures Information | 2018 |  |
| Audio-Visual Anticipatory Coarticulation Modeling by Human and Machine | 2010 |  |
| isca-thangthai15b_avsp | 2015 |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Building large-vocabulary speaker-independent lipreading systems | 2018 |  |
| Building Large-Vocabulary Speaker-Independent Lipreading Systems |  |  |
| Building Large-vocabulary Speaker-independent Lipreading Systems | 2018 |  |
| LIPS2008: Visual speech synthesis challenge | 2008 |  |
| Articulatory controllable speech modification based on statistical feature mapping with Gaussian mixture models | 2014 |  |
| Acoustic-to-articulatory inversion mapping with Gaussian mixture model | 2004 |  |
| Technologies for Processing Body-Conducted Speech Detected with Non-Audible Murmur Microphone | 2009 |  |
| Word frequency, vowel length and vowel quality in speech production: An EMA study of the importance of experience | 2013 |  |
| Cross-Speaker Articulatory Position Data for Phonetic Feature Prediction | 2005 |  |
| isca-toth09_interspeech | 2009 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Predicting Tongue Positions from Acoustics and Facial Features | 2011 |  |
| A New Statistical Excitation Mapping for Enhancement of Throat Microphone Recordings | 2013 |  |
| Statistical Acoustic-to-Articulatory Mapping Unified with Speaker Normalization Based on Voice Conversion | 2015 |  |
| Stream weight estimation using higher order statistics in multi-modal speech recognition | 2015 |  |
| Deep Architectures for Articulatory Inversion | 2012 |  |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos | 2019 |  |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos | 2019 |  |
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Video-Driven Speech Reconstruction Using Generative Adversarial Networks | 2019 |  |
| Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography | 2006 |  |
| Polynomial Dynamic Time Warping Kernel Support Vector Machines for Dysarthric Speech Recognition with Sparse Training Data | 2005 |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition | 2007 |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition | 2007 |  |
| isca-wand09_interspeech | 2009 |  |
| Investigations on Speaking Mode Discrepancies in EMG-based Speech Recognition | 2011 |  |
| Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation | 2014 |  |
| The EMG-UKA Corpus for Electromyographic Speech Processing | 2014 |  |
| Deep Neural Network Frontend for Continuous EMG-based Speech Recognition | 2016 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| isca-wand17_interspeech | 2017 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| Domain-Adversarial Training for Session Independent EMG-based Speech Recognition | 2018 |  |
| Static and dynamic lip feature analysis for speaker verification | 2008 |  |
| Evaluation of External and Internal Articulator Dynamics for Pronunciation Learning | 2009 |  |
| Evaluation of External and Internal Articulator Dynamics for Pronunciation Learning | 2009 |  |
| Quantifying Articulatory Distinctiveness of Vowels | 2011 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Contribution of tongue lateral to consonant production | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition |  |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training | 2015 |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training |  |  |
| Towards Automatic Detection of Amyotrophic Lateral Sclerosis from Speech Acoustic and Articulatory Samples | 2016 |  |
| Lip-reading of Japanese Vowels Using Neural Networks | 1990 |  |
| Analysing the importance of different visual feature coefficients | 2015 |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading | 2001 |  |
| An audio-visual corpus for multimodal speech recognition in Dutch language | 2002 |  |
| Continuous Speech Recognition Using Articulatory Data | 2000 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio- Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech | 2007 |  |
| Photo-realistic visual speech synthesis based on AAM features and an articulatory DBN model with constrained asynchrony | 2011 |  |
| Speech Pattern Discovery using Audio-Visual Fusion and Canonical Correlation Analysis | 2012 |  |
| Speech Pattern Discovery using Audio-Visual Fusion and Canonical Correlation Analysis | 2012 |  |
| Generalized Variable Parameter HMMs Based Acoustic-to-articulatory Inversion | 2015 |  |
| 3d tongue motion visualization based on ultrasound image sequences | 2014 |  |
| Consonant confusion structure based on machine classification of visual features in continuous speech | 2005 |  |
| SUBJECTIVE EVALUATION FOR HMM-BASED SPEECH-TO-LIP MOVEMENT SYNTHESIS | 1998 |  |
| Speech-to-lip movement synthesis based on the EM algorithm using audio-visual HMMs | 1998 |  |
| isca-yang10_interspeech | 2010 |  |
| Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks | 2015 |  |
| isca-yang98_avsp | 1998 |  |
| isca-yoshida10_avsp | 2010 |  |
| isca-yoshinaga03_avsp | 2003 |  |
| Acoustic-to-articulatory inversion using speech recognition and trajectory formation based on phoneme hidden Markov models | 2009 |  |
| Acoustic-to-articulatory inversion in speech based on statistical models | 2010 |  |
| Can tongue be recovered from face? The answer of data-driven statistical models | 2010 |  |
| Toward a multi-speaker visual articulatory feedback system | 2011 |  |
| Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach | 2014 |  |
| Introducing the Turbo-Twin-HMM for Audio-Visual Speech Enhancement | 2016 |  |
| Introducing the Turbo-Twin-HMM for Audio-Visual Speech Enhancement | 2016 |  |
| isca-zelezny03_avsp | 2003 |  |
| Analysis of technologies and resources for multimodal information kiosk for deaf users | 2008 |  |
| Revealing Spatiotemporal Brain Dynamics of Speech Production Based on EEG and Eye Movement | 2018 |  |
| Physiologically-inspired Feature Extraction for Emotion Recognition | 2009 |  |
| Multimodal Speech Recognition with Ultrasonic Sensors | 2007 |  |
| Articulatory Movement Prediction Using Deep Bidirectional Long Short-Term Memory Based Recurrent Neural Networks and Word/Phone Embeddings | 2015 |  |
| Combining Multiple Views for Visual Speech Recognition | 2017 |  |
| Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging | 2011 |  |
| Differences in articulatory strategies between silent, whispered and normal speech? A pilot study using electromagnetic articulography | 2011 |  |
| Visual articulatory feedback for phonetic correction in second language learning | 2010 |  |
| Tissue-conductive unvoiced speech recognition in clean and noisy environments | 2005 |  |
| Improving Performance of Non-Audible Murmur Recognition Using Transformed Normal Speech Data | 2011 |  |
| Speaker Verification using Non-Audible Murmur | 2007 |  |
| Accuracy Improvement of Acoustic Models for Non-Audible Murmur Recognition | 2009 |  |
| Technologies for Supporting NAM Utterance Acquisition | 2010 |  |
| NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis | 2005 |  |
| Speaking-Aid Systems Using Statistical Voice Conversion for Electrolaryngeal Speech | 2010 |  |
| Tissue-conductive unvoiced speech recognition in clean and noisy environments | 2005 |  |
| 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| Improving Intelligibility of Enhanced Non-Audible Murmur Speech in Noisy Environments | 2015 |  |
| Automatic Lipreading in the Dutch Language | 2003 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Improving Performance of Non-Audible Murmur Recognition Using Transformed Normal Speech Data | 2011 |  |
| Tissue-conductive unvoiced speech recognition in clean and noisy environments | 2005 |  |
| What Was I Thinking? Using Multi-Voxel Pattern Analysis to Identify Shared Neural Representations Between External and Internal Speech | 2017 |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| A Motion Based Approach for Audio-Visual Automatic Speech Recognition | 2011 |  |
| Visual Speech Recognition using Histogram of Oriented Displacements | 2015 |  |
| Improving intelligibility of Nonaudible Murmur Enhancement in Noisy Environments / 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| リアルタイム統計的声質変換のDSP上への実装 (Real-time statistical voice conversion implementation on DSP) | 2013 |  |
| Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models | 1999 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| NARRATIVE SPEECH PRODUCTION: AN fMRI STUDY USING CONTINUOUS ARTERIAL SPIN LABELING | 2008 |  |
| Brain-Computer Interfaces for Speech Communication | 2010 |  |
| Decoding spoken words using local field potentials recorded from the cortical | 2011 |  |
| Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex | 2011 |  |
| Classification of intended phoneme production from chronic intracortic | 2011 |  |
| Reconstructing Speech from Human Auditory Cortex | 2012 |  |
| Reconstructing speech from human auditory cortex | 2012 |  |
| Doctor or darling? Decoding the communication partner from ECoG of | 2012 |  |
| A Geometric Morphometric Approach to the Analysis of Lip Shape | 2013 |  |
| Brain-Machine Interfaces for Real-time Speech Synthesis | 2011 |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Neural decoding of single vowels during covert articulation using elec | 2014 |  |
| Sensory-motor transformations for speech occur bilaterally | 2014 |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Multisensory and modality specific processing of visual speech in diff | 2014 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Decoding spectrotemporal features of overt and covert speech from the | 2014 |  |
| Direct classification of all American English phonemes using signals from functional speech motor cortex | 2014 |  |
| No, there is no 150 ms lead of visual speech on auditory speech, but a range of audiovisual asynchronies varying from small audio lead to large audio lag | 2014 |  |
| Control of Spoken Vowel Acoustics and the Influence of Phonetic Context in Human Speech Sensorimotor Cortex | 2014 |  |
| Making the lifetime connection between brain and machine for restoring | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Cognitive-motor brain-machine interfaces | 2013 |  |
| Detecting Silent Vocalizations in a Locked-In Subject | 2015 |  |
| Processing of audiovisually congruent and incongruent speech in school | 2015 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Dynamics of Self-monitoring and Error Detection in Speech Production: Evidence from Mental Imagery | 2015 |  |
| Detecting Nasal Vowels in Speech Interfaces Based on Surface Electromyography | 2015 |  |
| Speech encoding by coupled cortical theta and gamma oscillations | 2015 |  |
| Inner speech: development, cognitive functions, phenomenology, and neurobiology | 2015 |  |
| Inner Speech: Development, Cognitive Functions, Phenomenology, and Neurobiology | 2015 |  |
| Text as a Supplement to Speech in Young and Older Adults | 2016 |  |
| High-Resolution, Non-Invasive Imaging of Upper Vocal Tract Articulators Compatible | 2016 |  |
| Unsupervised Decoding of Long-Term, Naturalistic Human Neural Recordings | 2016 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Looking but not seeing: atypical visual scanning and recognition of faces in 2 and 4-year-old children with autism spectrum disorder | 2009 |  |
| Visual Acuity does not Moderate Effect Sizes of Higher-Level Cognitive Tasks | 2016 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Target Speaker Detection with Concealed EEG Around the Ear | 2016 |  |
| Multisensory Processes: A Balancing Act across the Lifespan | 2016 |  |
| Histological evaluation of a chronically-implanted electrocorticographic electrode grid in a non-human primate. | 2016 |  |
| A hierarchy of event-related potential markers of auditory processing | 2016 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations | 2016 |  |
| Vowels and Consonants in the Brain: Evidence from Magnetoencephalograp | 2016 |  |
| Spatio-Temporal Progression of Cortical Activity Related to Continuous Overt and Covert Speech Production in a Reading Task | 2016 |  |
| Spatio-Temporal Progression of Cortical Activity Related to Continuous Overt and Covert Speech Production in a Reading Task | 2016 |  |
| The Multivariate Temporal Response Function mTRF Toolbox: A MATLAB Toolbox for Relating Neural Signals to Continuous Stimuli | 2016 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Ac | 2016 |  |
| Towards contactless silent speech recognition based on detection of active and visible articulators using IR-UWB radar | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2017 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Predicting the Multisensory Consequences of Ones Own Action: BOLD Suppression in Auditory and Visual Cortices | 2017 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |
| Auditory, Visual and Audiovisual Speech Processing Streams in Superior Temporal Sulcus | 2017 |  |
| Gaze Behavior Consistency among Older and Younger Adults When Looking at Emotional Faces | 2017 |  |
| Intact word processing in developmental prosopagnosia | 2017 |  |
| Deep temporal models and active inference | 2017 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach | 2017 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological | 2017 |  |
| Feature Selection Methods for Zero-Shot Learning of Neural Activity. | 2017 |  |
| The electrolarynx: voice restoration after total laryngectomy | 2017 |  |
| Connecting the Brain to Itself through an Emulation. | 2017 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| Psycholinguistic, cognitive, and neural implications of bimodal bilingualism | 2016 |  |
| 26th Annual Computational Neuroscience Meeting (CNS*2017): Part 2. | 2017 |  |
| Hidden Markov Modeling of Frequency-Following Responses to Mandarin Lexical Tones | 2017 |  |
| Tolerance for audiovisual asynchrony is enhanced by the spectrotemporal fidelity of the speaker’s mouth movements and speech | 2017 |  |
| A group independent component analysis of covert verb generation in children: a functional magnetic resonance imaging study. | 2010 |  |
| Characterizing the dynamics of mental representations: the temporal generalization method. | 2014 |  |
| A computational analysis of neural mechanisms underlying the maturation of multisensory speech integration in neurotypical children and those on the autism spectrum | 2017 |  |
| A Computational Analysis of Neural Mechanisms Underlying the Maturation of Multisensory Speech Integration in Neurotypical Children and Those on the Autism Spectrum | 2017 |  |
| Neurophysiological evidence of efference copies to inner speech | 2017 |  |
| Neurophysiological evidence of efference copies to inner speech | 2017 |  |
| Functional and spatial segregation within the inferior frontal and supramarginal gyrus | 2017 |  |
| Functional and spatial segregation within the inferior frontal and superior temporal cortices during listening, articulation imagery, and production of vowels | 2017 |  |
| Common Modality Effects in Immediate Free Recall and Immediate Serial Recall | 2017 |  |
| Real-time estimation of horizontal gaze angle by saccade integration using in-ear electrooculography | 2018 |  |
| Operation of a P300-based brain-computer interface in patients with Duchenne muscular dystrophy | 2018 |  |
| Recognizing Whispered Speech Produced by an Individual with Surgically | 2018 |  |
| Focal versus distributed temporal cortex activity for speech sound category assignment | 2018 |  |
| Portable Brain-Computer Interface for the Intensive Care Unit Patient Communication Using Subject-Dependent SSVEP Identification | 2018 |  |
| Remapping cortical modulation for electrocorticographic brain-computer interfaces: a somatotopy-based approach in individuals with upper-limb paralysis. | 2018 |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human | 2018 |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex | 2018 |  |
| A Non-Invasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback | 2018 |  |
| Vocal Tract Images Reveal Neural Representations of Sensorimotor Transformation During Speech Imitation. | 2017 |  |
| Language and Sensory Neural Plasticity in the Superior Temporal Cortex of the Deaf | 2018 |  |
| Trait related sensorimotor deficits in people who stutter | 2018 |  |
| Encoding of Articulatory Kinematic Trajectories in Human Speech Sensorimotor Cortex. | 2018 |  |
| Deep temporal models and active inference | 2018 |  |
| Decoding Inner Speech Using Electrocorticography: Progress and Challenges | 2018 |  |
| Decoding Inner Speech Using Electrocorticography: Progress and Challen | 2018 |  |
| Decoding Inner Speech Using Electrocorticography: Progress and Challenges Toward a Speech Prosthesis | 2018 |  |
| Cortical Gray Matter Loss, Augmented Vulnerability to Speech-on-Speech Masking, and Delusion in Schizophrenia | 2018 |  |
| Neurolinguistics Research Advancing Development of a Direct-Speech Brain-Computer Interface. | 2018 |  |
| Neurolinguistics Research Advancing Development of a Direct-Speech Brain-Computer Interface | 2018 |  |
| Neurolinguistics Research Advancing Development of a Direct-Speech Brain-Computer Interface | 2018 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| Speech Recognition via fNIRS Based Brain Signals. | 2018 |  |
| Multi-Channel Convolutional Neural Networks Architecture Feeding for EEG | 2018 |  |
| Correlated lip motion and voice audio data | 2018 |  |
| Correlated lip motion and voice audio data | 2018 |  |
| Restoration and Efficiency of the Neural Processing of Continuous Speech Are Promoted by Prior Knowledge. | 2018 |  |
| The influence of prior pronunciations on sensorimotor cortex activity patterns during vowel production | 2018 |  |
| The influence of prior pronunciations on sensorimotor cortex activity | 2018 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages | 2018 |  |
| A causal inference explanation for enhancement of multisensory integration by co-articulation | 2018 |  |
| Control freaks: Towards optimal selection of control conditions for fMRI neurofeedback studies | 2019 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Formant Space Reconstruction From Brain Activity in Frontal and Tempor | 2019 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings. | 2019 |  |
| Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG | 2018 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production. | 2019 |  |
| New and emerging access technologies for adults with complex communication needs and severe motor impairments: State of the science | 2019 |  |
| The role of auditory and visual speech in word-learning at 18 months | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Consonant and Vowel Confusions in Well-Performing Children and Adolescents With Cochlear Implants | 2019 |  |
| MVPA Analysis of Intertrial Phase Coherence of Neuromagnetic Responses to Words Reliably Classifies Multiple Levels of Language Processing in the Brain. | 2019 |  |
| Deep learning as a tool for neural data analysis: Speech classification | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Se | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Determining the Optimal Number of MEG Trials: A Machine Learning and | 2019 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Decoding speech from spike-based neural population recordings in secondary | 2019 |  |
| Multimodal Speaker Diarization Using a Pre-Trained Audio-Visual Synchronization Model | 2019 |  |
| Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis | 2019 |  |
| Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis | 2019 |  |
| Speech synthesis from neural decoding of spoken sentences | 2019 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| The Natural Statistics of Audiovisual Speech | 2009 |  |
| Measuring Pre-Speech Articulation | 2019 |  |
| Multistream Articulatory Feature-Based Models for Visual Speech Recognition | 2009 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| EEG-based Neural Representation and Decoding of Imagined Phonemes |  |  |
| Silent Communication: whispered speech-to-clear speech conversion | 2010 |  |
| Dictionary-Based Lip Reading Classification | 2006 |  |
| Lip Location Normalized Training for Visual Speech Recognition | 2000 |  |
| Multimodal Deep Learning | 2011 |  |
| Lip Reading in the Wild | 2016 |  |
| Lip-Reading via Deep Neural Networks Using Hybrid Visual Features | 2018 |  |
| Lip Reading Using Convolutional Neural Networks with and without Data Augmentation | 2019 |  |
| Lip Reading with Hahn Convolutional Neural Networks | 2019 |  |

## ultrasound-tongue-tracker-reference-agreement

- Table: [`ultrasound-tongue-tracker-reference-agreement.csv`](ultrasound-tongue-tracker-reference-agreement.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include methods or tool evaluations that extract or track the tongue surface (contour, segmentation mask, keypoints or speckle-tracked surface points) from ultrasound tongue images, any year, classified by the reference the extracted surface is scored against (human agreement measured, single manual reference, external sensor, none). Boundary: exclude phonetic studies that only use traced contours as measurements, decoders that consume contours or images, reviews and datasets, MRI or camera segmentation, and contour prediction from non-ultrasound inputs; count versions once by title.
- Used in: [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../../reviews/ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Contour-based 3D tongue motion visualization using ultrasound image sequences |  |  |
| BowNet: Dilated Convolution Neural Network for Ultrasound Tongue Contour Extraction |  |  |
| Transfer Learning for Ultrasound Tongue Contour Extraction with Different Domains |  |  |
| A CNN-based tool for automatic tongue contour tracking in ultrasound images |  |  |
| IrisNet: Deep Learning for Automatic and Real-time Tongue Contour Tracking in Ultrasound Video Data using Peripheral Vision |  |  |
| Deep Learning for Automatic Tracking of Tongue Surface in Real-time Ultrasound Videos, Landmarks instead of Contours |  |  |
| UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions | 2025 |  |
| DUALCO-TRAIN: CROSS-DATASET ULTRASOUND TONGUE SEGMENTATION UNDER EXTREME DATA SCARCITY | 2026 |  |
| Tongue Tracking in Ultrasound Images using EigenTongue Decomposition and Artificial Neural Networks |  |  |
| Beyond the Edge: Markerless Pose Estimation of Speech Articulators from Ultrasound and Camera Images Using DeepLabCut | 2022 |  |
| Error analysis of extracted tongue contours from 2D ultrasound images | 2015 |  |
| Tongue Tracking in Ultrasound Images using EigenTongue Decomposition and Artificial Neural Networks |  |  |
| Robust tongue tracking in ultrasound images: a multi-hypothesis approach | 2015 |  |
| 3d tongue motion visualization based on ultrasound image sequences | 2014 |  |
| Improving ultrasound pose estimation accuracy by training on co-registered EMA data | 2024 |  |
