# mCTA-to-CTP Medical Image Reconstruction

##  Overview

This project explores deep learning-based reconstruction of CT perfusion (CTP) parameter maps from multi-phase CT angiography (mCTA) images for acute ischemic stroke (AIS) diagnosis.

Different generative models were evaluated to improve reconstruction quality and support rapid medical imaging analysis in resource-limited clinical environments.

![result](results/reconstruction_result.png)

---

##  Main Tasks

- Medical image preprocessing and normalization
- Deep learning-based image generation
- Multi-model experimental comparison
- Quantitative evaluation using:
  - MAE
  - PSNR
  - SSIM
  - FID

---

##  Models Evaluated

- UNet-GAN
- UNet-LSGAN
- ResViT-GAN
- SimVP-GAN
- MmHD-cLSGAN

---

##  Tech Stack

- Python
- PyTorch
- OpenCV
- NumPy
- Matplotlib

---

##  Repository Structure

```text
models/        Generator and discriminator architectures
scripts/       Training and evaluation scripts
results/       Reconstruction and comparison results
```

---

##  Experimental Results

The experiments demonstrate that the MmHD-cLSGAN model achieved superior reconstruction performance compared with several baseline generative models.

| Metric | Value |
|---|---|
| MAE | 0.02471 |
| SSIM | 0.5919 |
| PSNR | 23.7065 |
| FID | 78.0861 |

![comparison](results/model_comparison.png)

---

##  Research Topics

- Medical Image Generation
- GAN-based Reconstruction
- CT Perfusion Imaging
- Deep Learning for Medical Imaging
- Acute Ischemic Stroke (AIS)

---

##  Running the Project

```bash
python train.py
```
