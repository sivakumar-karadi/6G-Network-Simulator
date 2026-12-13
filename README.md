\# 5G/6G Network Performance Simulator



An interactive Python-based network performance simulation dashboard built using Streamlit, Pandas, NumPy, Plotly, and Scikit-learn.



\## Dashboard Preview



!\[6G Network Simulator Dashboard](https://raw.githubusercontent.com/sivakumar-karadi/6G-Network-Simulator/main/dashboard.webp)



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



\## Project Structure



| File | Description |

|---|---|

| `dashboard.py` | Main interactive dashboard |

| `main.py` | Standalone network simulation |

| `train\_model.py` | Trains and evaluates the Random Forest model |

| `optimize\_network.py` | Rule-based network optimization |

| `network\_quality\_model.pkl` | Saved trained ML model |

| `dashboard.webp` | Dashboard screenshot |

| `.gitignore` | Excludes unnecessary files |



\## Installation



1\. Clone this repository:



&#x20;  ```bash

&#x20;  git clone https://github.com/sivakumar-karadi/6G-Network-Simulator.git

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



The project uses a Random Forest Classifier trained on 1,000 synthetically generated samples.



\- Uses latency and download speed as input features.

\- Assigns network quality labels using predefined rules.

\- Splits the dataset into training and testing sets.

\- Evaluates the model using accuracy and a classification report.

\- Saves the trained model using Joblib.



To train the model again:



```bash

python train\_model.py

```



\## Network Optimization



The project demonstrates rule-based network optimization using simulated calculations.



\- High latency: simulated latency reduction of 20%.

\- Medium latency: simulated latency reduction of 10%.

\- Low download speed: simulated speed improvement of 25%.

\- Moderate download speed: simulated speed improvement of 10%.



Optimization results are stored in Streamlit session state during the current session.



\## Important Note



This is an educational network performance simulation project. It uses synthetically generated data and simulated optimization calculations. It does not measure or modify real network infrastructure or perform actual 5G/6G network optimization.



The Machine Learning model is trained using synthetic, rule-generated labels rather than real-world network measurements.



\## Author



\*\*Siva Kumar Reddy Karadi\*\*



\- GitHub: https://github.com/sivakumar-karadi

\- LinkedIn: https://linkedin.com/in/siva-kumar-karadi/

\- Portfolio: https://sivakumar07.netlify.app/



\---



If you find this project interesting, feel free to explore the repository and give it a star!

