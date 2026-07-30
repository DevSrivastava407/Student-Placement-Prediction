# AI Based Student Placement Prediction System

## Technology Used

- Python
- Scikit-learn
- Random Forest
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Installation

1. Create and activate a Python virtual environment (recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the App

Start the Streamlit app:

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501` by default.

## Usage

- Open the `Quick Tests` tab and complete the two 5-question quizzes (Soft Skills and Coding). Each quiz maps answers to a 0–100 score.
- Go to the `Predict` tab and choose the checkbox to use recorded quiz scores, or provide manual slider values for coding and soft skills.
- Click `Predict Placement` to see the placement probability and a small metric breakdown.

If you want a different visual style (dark theme, brand colors, or card layout), tell me and I can apply it.
