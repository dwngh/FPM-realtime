# Realtime implementation of Detecting Anomaly in Smart Homes Based on Mahalanobis Distance
**Note**: The current version is only stream based implementation!
## How to run
* Download ```mini_hh102.txt``` (a small version of original CASAS hh102) to the current directory at [here](https://drive.google.com/file/d/1Y9OYNS-wMc2xJGMKxCOJ-mNhRgEHZmSO/view?usp=sharing).
* Run the ```main.py```
```commandline
python3 main.py
```
* The anomalies should be appeared under this form
```
Anomaly detected for rule 7 at 2011-06-15 20:41:28.097064: Devices ['D003', 'MA009'], Distance: 2.37, Threshold: 2.37
=============== Anomaly Detected for Actuator D002 at 2011-06-15 20:41:28.097064 =============== 
Anomalous Devices in this pattern: ['MA009', 'D003']
```