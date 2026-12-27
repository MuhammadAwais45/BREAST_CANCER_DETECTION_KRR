# 🎗️ Breast Cancer Detection System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3.0-orange.svg)
![Accuracy](https://img.shields.io/badge/Accuracy-97.37%25-brightgreen.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**An AI-Powered Web Application for Breast Cancer Classification**

[Demo](#-demo) • [Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Models](#-machine-learning-models) • [Dataset](#-dataset)

</div>

---

## 📖 About

This project implements a comprehensive **breast cancer classification system** using **5 different machine learning models** with a beautiful, modern web interface. Built as part of the Knowledge Representation & Reasoning (KRR) lab coursework, it achieves up to **97.37% accuracy** in distinguishing between benign and malignant breast tumors.

**Student Information:**
- **Name:** M. AWAIS
- **Roll Number:** F24607019
- **Class:** AI-24 A
- **Institution:** FAST-NUCES

---

## ✨ Features

- 🤖 **5 ML Models**: KNN, Naive Bayes, Decision Tree, Random Forest, SVM
- 🎨 **Beautiful UI**: Modern gradient design with smooth animations
- 📊 **Real-time Predictions**: Instant results from all 5 models simultaneously
- 📈 **Confidence Scores**: Each prediction includes confidence percentage
- 🎯 **High Accuracy**: Up to 97.37% accuracy on test data
- 📱 **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- 🚀 **Quick Test**: One-click default value population
- 🔄 **Interactive**: Animated input fields and notifications
- 📉 **Model Comparison**: Side-by-side comparison of all models

---

## 🖼️ Demo

### Hero Section
<img src="docs/hero-section.png" alt="Hero Section" width="800"/>

### Input Form
<img src="docs/input-form.png" alt="Input Form" width="800"/>

### Prediction Results
<img src="docs/results.png" alt="Results" width="800"/>

---

## 🚀 Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Git

### Clone Repository
```bash
git clone https://github.com/MuhammadAwais45/BREAST_CANCER_DETECTION_KRR.git
cd BREAST_CANCER_DETECTION_KRR
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Train Models (Optional - Pre-trained models included)
```bash
python train_models.py
```

### Run Application
```bash
python app.py
```

Open your browser and navigate to: **http://localhost:5000**

---

## 💻 Usage

### Quick Start
1. Click **"Use Default Values"** to auto-fill the form with sample data
2. Click **"Run Prediction"** to get results from all 5 models
3. View predictions, confidence scores, and model accuracies

### Manual Input
1. Enter all 30 feature values manually
2. Click **"Run Prediction"**
3. Compare results across different models

### Understanding Results
- **Benign (Green)**: Non-cancerous tumor
- **Malignant (Red)**: Cancerous tumor
- **Confidence**: Model's certainty in its prediction
- **Accuracy**: Model's performance on test data

---

## 🤖 Machine Learning Models

| Model | Accuracy | Description |
|-------|----------|-------------|
| **Random Forest** | **97.37%** | Ensemble of decision trees for robust predictions |
| **SVM** | **97.37%** | Optimal hyperplane separation |
| **KNN** | 95.61% | Distance-based classification |
| **Decision Tree** | 92.98% | Tree-based feature splitting |
| **Naive Bayes** | 92.11% | Probabilistic classifier |

### Training Details
- **Training Samples:** 455 (80%)
- **Testing Samples:** 114 (20%)
- **Features:** 30 (all standardized)
- **Cross-Validation:** Stratified split
- **Preprocessing:** StandardScaler normalization

---

## 📊 Dataset

**Wisconsin Breast Cancer Dataset** (from scikit-learn)

### Statistics
- **Total Samples:** 569
- **Benign Cases:** 357 (62.7%)
- **Malignant Cases:** 212 (37.3%)
- **Features:** 30 continuous variables

### Feature Groups

#### 1. Mean Values (10 features)
Average measurements across all cells:
- Radius, Texture, Perimeter, Area, Smoothness
- Compactness, Concavity, Concave Points
- Symmetry, Fractal Dimension

#### 2. Standard Error Values (10 features)
Variability in measurements:
- Indicates cell uniformity/irregularity
- Low error → more uniform (often benign)
- High error → more irregular (often malignant)

#### 3. Worst (Largest) Values (10 features)
Maximum measurements from worst cells:
- Average of 3 largest measurements
- Captures most abnormal cells
- Strong indicator of malignancy

---

## 🏗️ Project Structure

```
BREAST_CANCER_DETECTION_KRR/
├── app.py                      # Flask application
├── train_models.py             # Model training script
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
│
├── models/                     # Trained models (pickle files)
│   ├── knn.pkl
│   ├── naive_bayes.pkl
│   ├── decision_tree.pkl
│   ├── random_forest.pkl
│   ├── svm.pkl
│   └── scaler.pkl
│
├── templates/                  # HTML templates
│   └── index.html
│
├── static/                     # CSS and JavaScript
│   ├── style.css
│   └── script.js
│
└── docs/                       # Documentation images
    ├── hero-section.png
    ├── input-form.png
    └── results.png
```

---

## 🔬 Technical Details

### Technologies Used
- **Backend:** Flask (Python web framework)
- **ML Libraries:** scikit-learn, NumPy, pandas
- **Frontend:** HTML5, CSS3, JavaScript (ES6+)
- **Styling:** Custom CSS with gradients and animations
- **Data Serialization:** Pickle

### Model Pipeline
```python
1. Load Wisconsin Breast Cancer Dataset
2. Split data (80% train, 20% test)
3. Standardize features using StandardScaler
4. Train 5 different ML models
5. Evaluate on test set
6. Save models and scaler as pickle files
7. Load models in Flask for real-time predictions
```

### API Endpoint
```
POST /predict
Content-Type: application/json

Request Body: {
  "mean_radius": 17.99,
  "mean_texture": 10.38,
  ...
}

Response: {
  "success": true,
  "results": {
    "knn": {"prediction": "Malignant", "confidence": 0.95, "accuracy": "95.61%"},
    ...
  }
}
```

---

## 🎨 Design Features

### Color Scheme
- **Primary Gradient:** Blue-Purple (#667eea → #764ba2)
- **Success Gradient:** Green (#43e97b → #38f9d7)
- **Danger Gradient:** Pink-Yellow (#fa709a → #fee140)
- **Background:** Dark gradient (#0f0c29 → #302b63 → #24243e)

### Animations
- ✨ Fade-in animations for page elements
- 🔄 Floating decorative circles
- 📊 Animated confidence bars
- 💚 Green pulse when filling inputs
- 🧹 Red pulse when clearing inputs
- 📬 Slide-in notifications

### Responsive Breakpoints
- **Desktop:** 1400px+ (full layout)
- **Tablet:** 768px - 1399px (adjusted grid)
- **Mobile:** < 768px (single column)

---

## 📈 Model Performance

### Confusion Matrix Results

```
Random Forest:
[[70  2]
 [ 1 41]]
Accuracy: 97.37%

SVM:
[[70  2]
 [ 1 41]]
Accuracy: 97.37%
```

### Classification Metrics
- **Precision:** 95-98% across models
- **Recall:** 92-97% across models
- **F1-Score:** 94-97% across models
- **ROC-AUC:** 96-99% across models

---

## 🛡️ Disclaimer

⚠️ **IMPORTANT:** This is an **educational project** for academic purposes only. 

**DO NOT use this system for actual medical diagnosis.** Always consult qualified medical professionals for health concerns. This tool is meant to demonstrate machine learning techniques and should not replace professional medical advice, diagnosis, or treatment.

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Muhammad Awais**
- GitHub: [@MuhammadAwais45](https://github.com/MuhammadAwais45)
- Student ID: F24607019
- Institution: FAST-NUCES
- Course: Knowledge Representation & Reasoning (KRR)

---

## 🙏 Acknowledgments

- **Dataset:** Wisconsin Breast Cancer Dataset (scikit-learn)
- **Inspiration:** Medical AI applications in cancer detection
- **Technologies:** Flask, scikit-learn, and the open-source community

---

## 📚 References

1. Breast Cancer Wisconsin (Diagnostic) Dataset - UCI Machine Learning Repository
2. scikit-learn: Machine Learning in Python
3. Flask Web Development Framework
4. Modern web design principles and best practices

---

## 🔮 Future Enhancements

- [ ] Add more ML models (Neural Networks, XGBoost)
- [ ] Implement SHAP values for model explainability
- [ ] Add data visualization dashboard
- [ ] Export predictions to PDF reports
- [ ] Add user authentication system
- [ ] Deploy to cloud platform (Heroku, AWS, Azure)
- [ ] Add API documentation with Swagger
- [ ] Implement model retraining interface

---

## 🐛 Bug Reports & Feature Requests

Found a bug or have a feature request? Please open an issue on [GitHub Issues](https://github.com/MuhammadAwais45/BREAST_CANCER_DETECTION_KRR/issues).

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

<div align="center">

### ⭐ Star this repository if you found it helpful!

**Made with ❤️ by Muhammad Awais**

</div>
