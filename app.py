import streamlit as st
import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="NeuroAtlas: MRI-to-Histology Viewer", layout="wide")

st.title("NeuroAtlas: 3D MRI-to-Histology Brain Viewer")
st.markdown(
    "Interactive multimodal alignment of **MNI152 T1-weighted MRI** and **BigBrain 3D Histology** "
    "to visualize macroscopic-to-cytoarchitectural correspondence."
)

@st.cache_data
def load_volumes():
    mri = nib.load("data/mri_t1_1mm.nii.gz").get_fdata()
    histo = nib.load("data/histology_1mm.nii.gz").get_fdata()

    mri = (mri - np.min(mri)) / (np.max(mri) - np.min(mri) + 1e-8)
    histo = (histo - np.min(histo)) / (np.max(histo) - np.min(histo) + 1e-8)
    return mri, histo

mri_vol, histo_vol = load_volumes()

st.sidebar.header("Navigation Controls")
plane = st.sidebar.selectbox("Anatomical Plane", ["Axial (Z)", "Coronal (Y)", "Sagittal (X)"])

axis_map = {"Sagittal (X)": 0, "Coronal (Y)": 1, "Axial (Z)": 2}
axis = axis_map[plane]
max_slice = mri_vol.shape[axis] - 1

slice_idx = st.sidebar.slider("Slice Index", 0, max_slice, max_slice // 2)
alpha = st.sidebar.slider("Histology Overlay Opacity", 0.0, 1.0, 0.5, 0.05)
cmap_histo = st.sidebar.selectbox("Histology Colormap", ["magma", "viridis", "inferno", "gray"])

def get_slice(vol, ax, idx):
    if ax == 0:
        return np.rot90(vol[idx, :, :])
    elif ax == 1:
        return np.rot90(vol[:, idx, :])
    return np.rot90(vol[:, :, idx])

mri_slice = get_slice(mri_vol, axis, slice_idx)
histo_slice = get_slice(histo_vol, axis, slice_idx)

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("T1-Weighted MRI")
    fig1, ax1 = plt.subplots(facecolor="black")
    ax1.imshow(mri_slice, cmap="gray")
    ax1.axis("off")
    st.pyplot(fig1)

with col2:
    st.subheader("BigBrain Histology")
    fig2, ax2 = plt.subplots(facecolor="black")
    ax2.imshow(histo_slice, cmap=cmap_histo)
    ax2.axis("off")
    st.pyplot(fig2)

with col3:
    st.subheader(f"Fused Overlay (α = {alpha:.2f})")
    fig3, ax3 = plt.subplots(facecolor="black")
    ax3.imshow(mri_slice, cmap="gray")
    ax3.imshow(histo_slice, cmap=cmap_histo, alpha=alpha)
    ax3.axis("off")
    st.pyplot(fig3)

st.sidebar.markdown("---")
st.sidebar.info(
    f"**Volume Shape:** {mri_vol.shape}\n\n"
    f"**Voxel Resolution:** 1.0 mm isotropic\n\n"
    f"**Coordinate Space:** MNI152"
)
