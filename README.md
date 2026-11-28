
# 🏠 Automated House Price Predictor

An end-to-end Machine Learning project that predicts residential house prices using property characteristics and location information.

The project covers the complete ML workflow, including data inspection, preprocessing, feature engineering, model comparison, experiment tracking, model versioning, and application deployment using Docker.

## 🚀 Project Overview

This project uses the King County House Sales dataset to develop a machine learning model for estimating residential property prices.

Multiple regression algorithms were evaluated, and Linear Regression was selected based on its performance on the test dataset.

The trained model is integrated into an interactive Streamlit application where users can enter property details and receive an estimated house price.

## ✨ Features

- Data inspection and exploratory data analysis
- Data cleaning and preprocessing
- Feature engineering
- Multiple regression model comparison
- Model evaluation using MAE, RMSE and R²
- Experiment tracking with MLflow
- Dataset and model versioning with DVC
- Interactive Streamlit prediction application
- Docker containerization and deployment

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Experiment Tracking | MLflow |
| Data & Model Versioning | DVC, Git |
| Frontend | Streamlit |
| Deployment | Docker |
| Development | Google Colab, VS Code |

## 📊 Dataset

**Dataset:** King County House Sales Dataset

The dataset contains residential property sales information, including:

- Number of bedrooms and bathrooms
- Living area and lot area
- Number of floors
- Waterfront and property view information
- House condition
- Year built and renovation details
- City and ZIP code
- Sale information
- House sale price (target variable)

**Dataset size:**
- Original records: 4,600
- Cleaned records: 4,549
- Target variable: `price`

## 🔄 Project Workflow

### 1. Data Inspection
- Examined dataset structure and data types.
- Identified missing values, duplicate records and inconsistent entries.
- Analysed feature distributions and relationships.

### 2. Data Cleaning
- Removed records with invalid zero prices.
- Removed records with invalid bedroom and bathroom combinations.
- Handled irrelevant and constant columns.
- Prepared the cleaned dataset for modelling.

### 3. Feature Engineering
Created additional features to improve model representation:

- `sale_month`
- `sale_day`
- `house_age`
- `is_renovated`
- `years_since_renovation`

### 4. Data Preprocessing
- Split the dataset into training and testing sets (80:20).
- Applied median imputation and StandardScaler to numerical features.
- Applied most-frequent imputation and OneHotEncoder to categorical features.
- Combined preprocessing and modelling using Scikit-learn pipelines.

### 5. Model Training and Evaluation

The following regression algorithms were compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

### 📈 Model Performance

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 121,848.51 | 210,061.06 | 0.7147 |
| Gradient Boosting | 127,556.53 | 242,110* | 0.6211 |
| Random Forest | 136,812.13 | 409,506* | -0.0841 |
| Decision Tree | 205,326.16 | 1,267,134* | -9.3800 |

*Rounded RMSE values for the last three models.*

**Selected Model: Linear Regression**

Linear Regression achieved the best overall performance among the evaluated models.

- MAE: 121,848.51
- RMSE: 210,061.06
- R² Score: 0.7147

The R² score indicates that the model explains approximately 71.47% of the variance in the test-set house prices.

### 6. Experiment Tracking

MLflow was used to track model experiments and evaluation metrics.

Logged information includes:
- Model name
- Training configuration
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score
- Trained model artifact

### 7. Data and Model Versioning

DVC was used alongside Git to track datasets and the trained model.

Git manages source code and project files, while DVC tracks larger data and model artifacts.

## 🖥️ Application Preview

The Streamlit application provides an interactive interface where users can enter property details such as:

- Bedrooms and bathrooms
- Living area and lot area
- House condition and view rating
- Year built and renovation details
- City and ZIP code

After entering the details, users can generate an estimated house price using the trained Linear Regression model.

## 🐳 Docker Deployment

The application is containerized using Docker.

**Docker Hub Image:**

`theraniyarahman/house-price-predictor:latest`

Pull the image:

```bash
docker pull theraniyarahman/house-price-predictor:latest
```

Run the container:

```bash
docker run -p 8501:8501 theraniyarahman/house-price-predictor:latest
```

Open the application:

http://localhost:8501

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/theraniyarahman/Automated-House-Price-Predictor.git
```

```bash
cd Automated-House-Price-Predictor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Retrieve DVC-tracked files

After configuring the project's DVC remote:

```bash
dvc pull
```

### 5. Run the application

```bash
streamlit run app/app.py
```

Open http://localhost:8501 in your browser.

## 📁 Project Structure

```text
Automated-House-Price-Predictor/
│
├── .dvc/
├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── house_price_model.pkl.dvc
│
├── notebooks/
│   ├── Data_inspection.ipynb
│   ├── data_cleaning.ipynb
│   └── model_preparation.ipynb
│
├── .dockerignore
├── .dvcignore
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## ⚠️ Limitations

- Predictions are estimates and may differ from actual market prices.
- Model performance depends on the dataset and its features.
- The dataset represents historical house sales from 2014.
- The model may not accurately reflect current property market conditions.
- PyCaret was considered during development but Scikit-learn was used for model training due to environment compatibility.

## 🔮 Future Improvements

- Experiment with advanced regression algorithms.
- Perform hyperparameter tuning and cross-validation.
- Improve model generalization.
- Add interactive data visualizations.
- Integrate real-time property data.
- Enhance model monitoring and experiment tracking.

## 👩‍💻 Author

**Raniya Rahman**

Aspiring AI/ML Engineer and Data Science Enthusiast

- GitHub: https://github.com/theraniyarahman

---

⭐ If you find this project interesting, feel free to explore the repository!
