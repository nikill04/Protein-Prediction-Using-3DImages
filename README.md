# Protein Image Classification using Deep Learning

## About the Project  
The goal is to classify protein structure images captured at multiple orientations and
map them hierarchically to biologically meaningful labels.

Instead of using a single view, each protein is trained using multiple rotated images
so that the model learns orientation-invariant structural features.

And the main point to is, we haven't trained the model on the available datasets on online, we have generated our own dataset(for each and every protein)

---

## What the Model Predicts
Given a protein image, the model predicts:
1. Closest matching **Protein ID**
2. Corresponding **Protein Category**
3. **High-level Protein Category**
4. Associated **Virus / Disease**

---

## Dataset
- Each protein is represented using **125 images**
  We have kept 0, 45, 90, 135 and 180(5 * 5) as our base angles and generated all the images in all the possible combinations to train in the best possible way.
- We have trained the model on 4 high level classes(Sars-Cov2, Dengue, Ebola and HIV) and trained high resolution 1600 x 1600 images with approx 9000 images.
- Total dataset size: approximately **2.5 GB**

The dataset is **not included** in this repository due to size constraints.

🔗 **Dataset Link:**  
https://drive.google.com/drive/folders/1HHQA27ZJ4O2um_OgcZ6V-w_e4hBr0HqF?usp=sharing


## Model Architecture
- **Backbone**: ResNet50 (pretrained, final layer removed)
- **Classifier**: Custom Multi-Layer Perceptron (MLP)
- **Framework**: PyTorch

---

## Training and Experiments
The main experimentation and training logic is available in the following notebooks:

- `model_resnet.ipynb` – model architecture and training pipeline
- `pre-process.ipynb` – dataset preprocessing and image handling
- `small_deploy.ipynb` – inference and deployment testing



## Environment Setup
This project was developed using **Python 3.10**.

To install all required dependencies:
`pip install -r requirements.txt`
