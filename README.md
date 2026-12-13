\# 5G/6G Network Performance Simulator



An interactive Python-based network performance simulation dashboard built using Streamlit, Pandas, NumPy, Plotly, and Scikit-learn.



\## Dashboard Preview



<p align="center">

&#x20; <img src="https://raw.githubusercontent.com/sivakumar-karadi/6G-Network-Simulator/main/dashboard.webp" alt="6G Network Simulator Dashboard" width="900">

</p>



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



```text

6G-Network-Simulator/

│

├── dashboard.py

├── main.py

├── train\_model.py

├── optimize\_network.py

├── network\_quality\_model.pkl

├── dashboard.webp

├── .gitignore

└── README.md

```



\## Installation



\*\*1. Clone the repository\*\*



```bash

git clone https://github.com/sivakumar-karadi/6G-Network-Simulator.git

cd 6G-Network-Simulator

```



\*\*2. Create a virtual environment\*\*



```bash

python -m venv venv

```



\*\*3. Activate the virtual environment on Windows\*\*



```bash

venv\\Scripts\\activate

```



\*\*4. Install the required dependencies\*\*



```bash

pip install streamlit numpy pandas plotly scikit-learn matplotlib joblib

```



\## Run the Dashboard



Start the Streamlit application:



```bash

streamlit run dashboard.py

```



The dashboard will open in your default web browser.



\## Machine Learning



The project uses a Random Forest Classifier trained on 1,000 synthetically generated samples.



\- Uses latency and download speed as input features.

\- Assigns network quality labels using predefined rules.

\- Splits the dataset into training and testing sets.

\- Evaluates the model using accuracy and a classification report.

\- Saves the trained model using Joblib.



\*\*Train the model again:\*\*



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



This is an educational network performance simulation project. It uses synthetically generated data and simulated optimization calculations.



It does not measure or modify real network infrastructure or perform actual 5G/6G network optimization.



The Machine Learning model is trained using synthetic, rule-generated labels rather than real-world network measurements.



\## Author



\*\*Siva Kumar Reddy Karadi\*\*



\- GitHub: \[sivakumar-karadi](https://github.com/sivakumar-karadi)

\- LinkedIn: \[Siva Kumar Karadi](https://linkedin.com/in/siva-kumar-karadi/)

\- Portfolio: \[Personal Portfolio](https://sivakumar07.netlify.app/)



\---



If you find this project interesting, feel free to explore the repository and give it a star!

