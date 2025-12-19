# Max-Profit-Problem
 the purposes of this problem is earning maximum profit with the given unit and sources. 
 Max Profit Optimization – Streamlit Application

This project is an interview-ready Streamlit application that solves the Max Profit Problem using Python. The app calculates the best mix of properties (Theatre, Pub, Commercial Park) 
to maximize earnings based on the given time units.
Problem Statement

Mr. X owns infinite land on Mars and can build:

Establishment	Build Time	Earnings	Land Used
Theatre (T)	5 units	$1500	2×1
Pub (P)	4 units	$1000	1×1
Commercial Park (C)	10 units	$2000	3×1

Constraints

Only one building can be constructed at a time
After n time units, earnings are calculated
Goal: maximize total earnings

Tech Stack

Python 3.10+
Streamlit
VS Code

Project Structure

max/
│── max.py # Streamlit UI
│── maxagent.py # Business logic / profit calculation
│── requirements.txt
│── README.md


How the Logic Works (High Level)

User inputs time units (n)

The agent checks all valid combinations

Computes total earnings for each

Returns the maximum profit combination

UI displays:

Number of Theatres

Number of Pubs

Number of Commercial Parks

Total Earnings
Sample Test Cases
Time Unit: 7
T: 1 P: 0 C: 0
Earnings: $3000

