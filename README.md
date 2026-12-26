# SCADA Point Test Simulator

A small Python simulator by Abdallah Mohamed Farah Abdallah (Doodi17), an electrical engineer with 10+ years in SCADA/RTU and substation automation, including connecting 65+ 33/11 kV substations to a central SCADA control centre.

## What it does
Simulates end-to-end point testing for a 33/11 kV substation:
signal list -> field device -> RTU -> SCADA control centre -> record.

Points include breaker open/close, rack-in/rack-out, overcurrent trip,
earth-fault alarm, and transformer temperature alarm.

## Run
```bash
python3 point_test_simulator.py
```

## Skills shown
SCADA, RTU, signal lists, DNP3/Modbus concepts, substation automation, Python.

## Honest scope
Simulation for learning and portfolio only. Not for operating real switchgear.
