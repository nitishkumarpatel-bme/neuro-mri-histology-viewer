# NeuroAtlas: Interactive 3D MRI-to-Histology Brain Viewer

![NeuroAtlas Demo](assets/demo_screenshot.png)

**Live Demo:** [Launch Web App](YOUR_STREAMLIT_URL)

## Overview
A lightweight multimodal neuroimaging viewer built to bridge macroscopic **T1-weighted MRI** (MNI152) with cellular-level **3D Human Brain Histology** (BigBrain) across Axial, Coronal, and Sagittal planes.

## Key Features
- **Orthogonal 3D Slicing:** Real-time navigation across Axial, Coronal, and Sagittal planes.
- **Multimodal Fusion:** Interactive alpha-blending slider to correlate macroscopic MRI gray/white matter boundaries with underlying histological cytoarchitecture.
- **Standardized Space:** Co-registered 1mm isotropic volumes in MNI152 coordinate space.

## Run Locally
    git clone https://github.com/YOUR_USERNAME/neuro-mri-histology-viewer.git
    cd neuro-mri-histology-viewer
    pip install -r requirements.txt
    streamlit run app.py
