import nibabel as nib
from nilearn import datasets, image

print("Loading 1mm MNI152 T1 MRI template...")
mri_img = datasets.load_mni152_template(resolution=1)
nib.save(mri_img, "data/mri_t1_1mm.nii.gz")

print("Loading and resampling BigBrain Histology to match MNI152 1mm grid...")
histo_raw = nib.load("data/bigbrain_raw.nii.gz")
histo_aligned = image.resample_to_img(histo_raw, mri_img, interpolation="continuous")
nib.save(histo_aligned, "data/histology_1mm.nii.gz")

print("Done! Both volumes are now aligned to shape:", mri_img.shape)
