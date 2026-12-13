\# 5G/6G Network Performance Simulator



An interactive Python-based network performance simulation dashboard built using Streamlit, Pandas, NumPy, Plotly, and Scikit-learn.



\## Project Overview



This project simulates network performance for 50 synthetic users using latency and download speed measurements. It provides an interactive dashboard to explore network performance, predict network quality, and demonstrate simulated optimization techniques.



\## Features



\- Interactive Streamlit dashboard with a custom dark theme.

\- Synthetic network data generation for 50 users.

\- Network latency classification.

\- Performance metrics and interactive Plotly charts.

\- User search and performance filters.

\- Machine Learning-based network quality prediction using Random Forest.

\- Prediction confidence visualization.

\- Rule-based network optimization simulation.

\- Optimization history during the current dashboard session.



\## Technologies Used



\- Python

\- Streamlit

\- NumPy

\- Pandas

\- Plotly

\- Scikit-learn

\- Matplotlib

\- Joblib



\## Project Files



| File | Description |

|---|---|

| `dashboard.py` | Main interactive dashboard |

| `main.py` | Standalone network simulation |

| `train\_model.py` | Trains and evaluates the Random Forest model |

| `optimize\_network.py` | Rule-based network optimization |

| `network\_quality\_model.pkl` | Saved trained ML model |

| `.gitignore` | Excludes unnecessary files |



\## Installation



1\. Clone this repository:



&#x20;  ```bash

&#x20;  git clone YOUR\_REPOSITORY\_URL

&#x20;  cd 6G-Network-Simulator

&#x20;  ```



2\. Create a virtual environment:



&#x20;  ```bash

&#x20;  python -m venv venv

&#x20;  ```



3\. Activate the environment on Windows:



&#x20;  ```bash

&#x20;  venv\\Scripts\\activate

&#x20;  ```



4\. Install dependencies:



&#x20;  ```bash

&#x20;  pip install streamlit numpy pandas plotly scikit-learn matplotlib joblib

&#x20;  ```



\## Run the Dashboard



```bash

streamlit run dashboard.py

```



The dashboard will open in your browser.



\## Machine Learning



The project uses a Random Forest Classifier trained on 1,000 synthetically generated samples. Network quality labels are assigned using predefined latency and download-speed rules.



The model is evaluated using accuracy and a classification report, then saved as `network

