# StoneEye

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)]()
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)]()
[![Status](https://img.shields.io/badge/status-experimental-yellow)]()

StoneEye is a deep-learning pipeline for detecting and classifying kidney stones from medical imaging (CT / ultrasound / X‑ray). The project demonstrates end-to-end ML for a clinical imaging task: data ingestion and preprocessing, segmentation & detection, classification of stone type/size, model evaluation with clinically-relevant metrics, and deployment-ready inference.

This repository is intended to showcase practical skills in medical imaging, computer vision, and reproducible ML engineering — ideal for demonstrating domain knowledge to recruiters and interviewers.

Why StoneEye matters
- Clinical relevance: automates a tedious step in radiology workflows — detection and characterization of kidney stones — enabling faster triage and improved reporting.
- Technical breadth: image preprocessing, segmentation/detection networks, transfer learning, explainability (saliency / Grad-CAM), and integrated evaluation.
- Product-thinking: end-to-end reproducible experiments, inference API, Dockerized deployment, and attention to ethics & data privacy.

Key features
- Preprocessing pipeline for DICOM / NIfTI / PNG inputs: resampling, windowing, normalization.
- Segmentation & detection: U-Net / Mask R-CNN style architectures adapted for stone localization.
- Classification head for stone composition/size categories (e.g., calcium oxalate, uric acid, struvite).
- Training scripts with configurable hyperparameters, data augmentation, and cross-validation.
- Evaluation with clinically-relevant metrics: Dice, IoU, sensitivity, specificity, precision, recall, and detection F1.
- Inference service example (FastAPI) and a Dockerfile for containerized deployment.
- Explainability visualizations (Grad-CAM, segmentation overlays) for model inspection.

Tech stack
- Python 3.8+
- PyTorch (preferred) or TensorFlow
- MONAI / SimpleITK / nibabel for medical image I/O and preprocessing
- scikit-learn, NumPy, pandas
- OpenCV, matplotlib / seaborn
- FastAPI + Uvicorn for inference
- Docker for reproducible deployment

Repository structure (recommended)
- README.md
- requirements.txt
- data/
  - raw/ — raw DICOM / images (not tracked)
  - processed/ — preprocessed arrays / cached patches
- notebooks/ — exploration, model analysis, visualizations
- src/
  - io.py — image loading & DICOM helpers
  - preprocessing.py — resampling, windowing, augmentation
  - dataset.py — PyTorch Dataset / samplers
  - models.py — model architectures (UNet, detection heads)
  - train.py — training loop & checkpointing
  - evaluate.py — metrics & reporting
  - predict.py — inference utilities
  - explainability.py — Grad-CAM / saliency tools
  - api.py — FastAPI app for serving predictions
- experiments/ — saved checkpoints, logs, TensorBoard summaries
- tests/ — unit & integration tests
- Dockerfile
- configs/ — YAML experiment configs
- assets/ — example predictions, GIFs, screenshots

Getting started (quick)
1. Clone
   git clone https://github.com/nivethitha-code/StoneEye.git
   cd StoneEye

2. Virtual environment & install
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt

3. Prepare data
   - Place clinical images in data/raw/ following the README in data/
   - For public datasets, include download & preprocessing scripts (e.g., RCSA, private clinical DICOMs — ensure IRB / privacy compliance)

4. Preprocess
   python src/preprocessing.py --input_dir data/raw --output_dir data/processed --config configs/preprocess.yaml

5. Train
   python src/train.py --config configs/train_unet.yaml

6. Evaluate
   python src/evaluate.py --checkpoint experiments/run_2026-01-01/checkpoint_best.pth --data_dir data/processed

7. Run inference server
   uvicorn src.api:app --host 0.0.0.0 --port 8000
   # Or use Docker:
   docker build -t stoneeye:latest .
   docker run -p 8000:8000 stoneeye:latest

Model & approach (summary)
- Input preprocessing: resample to isotropic spacing, clamp CT window, normalize intensity, crop to kidney region using heuristics or detection model.
- Data augmentation: rotations, flips, elastic deformations, intensity jitter, simulated noise — critical for generalization on small medical datasets.
- Architectures: U-Net / Attention U-Net for segmentation; optional Mask R-CNN / RetinaNet for detection + classification. For classification of stone composition, use a dedicated classification head or a 2-stage pipeline (crop → classify).
- Training best practices: mixed-precision (AMP), weighted loss / focal loss to handle class imbalance, cross-validation, early stopping, and checkpointing.

Evaluation & expected results
- Report per-fold metrics: Dice / IoU for segmentation, detection F1 @ IoU thresholds, sensitivity & specificity (important clinically), ROC-AUC for classification.
- Include confusion matrices, calibration plots, and failure-case visualizations.
- Replace placeholders with your actual numbers. Example section:
  - Dataset: N cases (train/val/test split)
  - Segmentation Dice (test): 0.XX
  - Detection F1 (IoU 0.3): 0.XX
  - Classification ROC-AUC (stone type): 0.XX

Reproducibility
- Use configs/ YAML for experiments; set seeds and log git commit hashes.
- Store conda/pip environment: requirements.txt or environment.yml.
- Save checkpoints, training logs, and random seeds under experiments/<run>.

Deployment & integration
- Provide a FastAPI endpoint accepting DICOM or PNG, returning predicted masks, bounding boxes, and confidence scores.
- Add authentication & logging for clinical deployment.
- Consider a lightweight web UI for radiologists that overlays predictions on images and allows correction.

Clinical & ethical considerations
- Data privacy: DO NOT commit PHI to the repo. Anonymize and follow IRB / HIPAA rules.
- Validation: thoroughly validate on external data before clinical use. Document limitations and failure modes.
- Explainability: provide visual explanations (Grad-CAM) to help clinical trust.
- Regulatory: this code is research / demo only — not cleared for clinical use.

How to present StoneEye to recruiters
- Elevator pitch: "StoneEye is an end-to-end medical imaging pipeline for kidney stone detection and classification. It combines robust preprocessing, segmentation/detection models, and deployable inference with explainability suited for clinical workflows."
- Highlight key technical achievements: handling medical image formats, managing class imbalance, evaluation with clinically-relevant metrics, and Dockerized deployment.
- Show demos: overlayed segmentation/heatmaps, training curves, and a short video of the inference API in action.
- Discuss trade-offs & next steps: more data, active learning, semi-supervised pretraining, supporting multi-modal input (clinical notes + imaging).

Contributing
- Fork, add tests, and open a pull request. For dataset contributions, provide metadata and confirm de-identification.

License & contact
- License: MIT (update if different)
- Author: nivethitha-code
- Contact: add your email / LinkedIn

Acknowledgements
- MONAI, SimpleITK, PyTorch communities and any dataset providers you used. 

Notes
- Replace all placeholders (dataset details, numeric results, demo links) with real project data to maximize recruiter impact.
- Consider adding a short one-page project summary and a demo GIF in assets/ to make the README stand out.
