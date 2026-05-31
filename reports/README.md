\# 🐟 Fish Market Price Forecasting System



An end-to-end Machine Learning and Deep Learning project that predicts fish market prices using weather conditions, market demand, historical prices, and seasonal factors.



\---



\# 📌 Project Overview



Fish prices vary due to multiple factors such as:



\* Weather conditions

\* Rainfall

\* Temperature

\* Market demand

\* Festivals

\* Weekends

\* Historical price trends



This project forecasts fish prices using:



\* XGBoost (Production Model)

\* LSTM (Deep Learning Model)

\* FastAPI Backend

\* Streamlit Dashboard

\* Open-Meteo Weather API



\---



\# 🚀 Features



✅ Weather Data Integration via Open-Meteo API



✅ Exploratory Data Analysis (EDA)



✅ Feature Engineering



✅ XGBoost Price Prediction



✅ LSTM Time-Series Forecasting



✅ FastAPI Backend Deployment



✅ Professional Streamlit Dashboard



✅ Fish Image Visualization



✅ Real-Time Predictions



\---



\# 🛠 Technologies Used



\## Programming



\* Python



\## Data Analysis



\* Pandas

\* NumPy



\## Visualization



\* Matplotlib

\* Seaborn



\## Machine Learning



\* Scikit-Learn

\* XGBoost



\## Deep Learning



\* PyTorch



\## API Development



\* FastAPI

\* Uvicorn



\## Frontend



\* Streamlit



\## Weather Data



\* Open-Meteo API



\---



\# 📂 Project Structure



```text

fisheries/

│

├── data/

│   ├── raw/

│   ├── processed/

│

├── notebooks/

│   ├── 01\_data\_collection.ipynb

│   ├── 02\_eda.ipynb

│   ├── 03\_feature\_engineering.ipynb

│   ├── 04\_xgboost\_model.ipynb

│   ├── 05\_lstm\_model.ipynb

│   ├── 06\_fastapi\_backend.ipynb

│

├── models/

│   ├── xgboost\_model.pkl

│   ├── lstm\_model.pth

│

├── api/

│   ├── app.py

│   ├── schema.py

│

├── streamlit\_app/

│   ├── app.py

│   ├── assets/

│       ├── tuna\_whole.webp

│       ├── Seer\_Fish.webp

│       ├── sardine.webp

│       ├── prawn.webp

│       ├── crab.webp

│

├── reports/

│

├── requirements.txt

│

└── README.md

```



\---



\# 📊 Dataset



Dataset Features:



| Feature     | Description         |

| ----------- | ------------------- |

| Date        | Observation Date    |

| FishType    | Fish Species        |

| Market      | Fish Market         |

| Price       | Price per Kg        |

| Temperature | Daily Temperature   |

| Humidity    | Relative Humidity   |

| Rainfall    | Daily Rainfall      |

| Festival    | Festival Indicator  |

| Weekend     | Weekend Indicator   |

| DemandIndex | Market Demand Score |



Dataset Size:



\* 5480 Records

\* 5 Fish Types

\* 4 Markets



\---



\# 📈 Exploratory Data Analysis



Performed:



\* Price Distribution Analysis

\* Fish Type Comparison

\* Monthly Trend Analysis

\* Rainfall vs Price Analysis

\* Correlation Heatmap

\* Outlier Detection (IQR)



Key Findings:



\* Seer Fish has the highest average price.

\* Sardine has the lowest average price.

\* Seasonal price patterns exist.

\* Fish type is the strongest predictor of price.



\---



\# ⚙ Feature Engineering



Created:



\* Month

\* Quarter

\* Year

\* DayOfWeek

\* DayOfYear



Lag Features:



\* Price\_Lag\_1

\* Price\_Lag\_7

\* Price\_Lag\_30



Rolling Features:



\* Rolling\_Mean\_7

\* Rolling\_Mean\_30

\* Rolling\_STD\_7



Additional Features:



\* Price\_Change

\* FishType\_Encoded

\* Market\_Encoded



Total Features: 24



\---



\# 🤖 Model Development



\## XGBoost



Performance:



MAE = 3.22



RMSE = 4.17



R² = 0.9995



Selected as Production Model.



\---



\## LSTM



Performance:



MAE = 10.98



RMSE = 13.40



R² = 0.727



Used for Time-Series Forecasting comparison.



\---



\# 🔌 FastAPI Backend



Run API:



```bash

uvicorn app:app --reload

```



API Endpoint:



```text

POST /predict

```



Swagger Documentation:



```text

http://127.0.0.1:8000/docs

```



\---



\# 🖥 Streamlit Dashboard



Run Dashboard:



```bash

streamlit run app.py

```



Features:



\* Fish Selection

\* Market Selection

\* Weather Inputs

\* Fish Image Display

\* Real-Time Prediction



\---



\# 🌦 Open-Meteo API Integration



Weather data is collected using:



https://open-meteo.com/



Used Parameters:



\* Temperature

\* Rainfall

\* Humidity



Benefits:



\* No API Key Required

\* Free Access

\* Historical Weather Data



\---



\# 📊 Results



| Model   | MAE   | RMSE  | R²     |

| ------- | ----- | ----- | ------ |

| XGBoost | 3.22  | 4.17  | 0.9995 |

| LSTM    | 10.98 | 13.40 | 0.727  |



Best Model:



🏆 XGBoost



\---



\# 🔮 Future Improvements



\* Real-Time Market Data

\* AWS Deployment

\* Mobile Application

\* Multi-State Forecasting

\* Live Weather Integration

\* Automated Report Generation



\---



\# 👨‍💻 Author



Selva Kumar



Final Year B.Tech Biotechnology



Data Science \& Machine Learning Enthusiast



