
# AI-Based Blind-Turn Accident Prediction and Early Warning System

## 1. Project Overview
The AI-Based Blind-Turn Accident Prediction and Early Warning System is a software-based road safety prototype designed to identify potential vehicle conflicts near blind turns.

The system estimates the time taken by two approaching vehicles to reach a common conflict point. By comparing their estimated arrival times, it displays a risk level and provides an early safety recommendation.

## 2. Problem Statement
Blind turns and sharp curves reduce visibility for drivers. Vehicles approaching from opposite directions may not be visible to each other, increasing the possibility of road accidents.

## 3. Proposed Solution
Our prototype uses vehicle distance and speed inputs to estimate arrival times and identify potentially unsafe situations.

## 4. Key Features
- Interactive vehicle distance and speed inputs.
- Time-to-arrival calculation.
- Low, Medium, and High risk classification.
- Visual blind-turn road illustration.
- Arrival-time comparison chart.
- Safety recommendations.
- Session-based safety alert history.

## 5. Technologies Used
- Python
- Streamlit
- Plotly
- Pandas
- NumPy

## 6. System Working
1. Enter the distance of Vehicle A and Vehicle B.
2. Enter their respective speeds.
3. Calculate the estimated arrival time of each vehicle.
4. Compare the arrival-time difference.
5. Display the corresponding risk level.
6. Show a safety recommendation and record the alert.

## 7. Risk Classification
The prototype uses configurable time-difference thresholds to classify risk:
- High Risk: Arrival-time difference is 2 seconds or less.
- Medium Risk: Difference is greater than 2 seconds and within the selected warning threshold.
- Low Risk: Difference is greater than the selected warning threshold.

## 8. Installation and Execution

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## 9. Current Prototype Limitations
- Vehicle data is entered manually for simulation.
- The current version uses rule-based time-to-arrival estimation, not a trained machine-learning model.
- It has not yet been validated on real roads.
- Alert history is maintained during the current application session.

## 10. Future Enhancements
- Real-time vehicle detection using cameras or sensors.
- Machine-learning-based risk prediction.
- Live alerts and communication between vehicles.
- Field testing and validation on actual blind-turn locations.

## 11. Road Safety Impact
The proposed concept aims to improve driver awareness near blind turns and encourage safer speed decisions by providing early warnings about potential vehicle conflicts.
