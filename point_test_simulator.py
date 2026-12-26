"""Simulate SCADA point testing: field -> RTU -> control centre."""
from dataclasses import dataclass

@dataclass
class Point:
    name: str
    signal_type: str
    field_value: str
    rtu_value: str = ""
    scada_value: str = ""

    def test(self) -> bool:
        self.rtu_value = self.field_value
        self.scada_value = self.rtu_value
        return self.field_value == self.scada_value

POINTS = [
    Point("33kV Feeder Breaker", "status", "CLOSED"),
    Point("33kV Feeder Breaker", "status", "OPEN"),
    Point("Breaker Truck", "status", "RACKED IN"),
    Point("Overcurrent Protection", "trip", "TRIPPED"),
    Point("Earth Fault", "alarm", "ALARM"),
    Point("Transformer Temperature", "alarm", "HIGH"),
]

def main() -> None:
    print("SCADA POINT TEST - 33/11 kV SUBSTATION")
    print("Signal list -> Field -> RTU -> Control Centre -> Record\n")
    passed = 0
    for i, point in enumerate(POINTS, 1):
        ok = point.test()
        passed += ok
        print(f"{i}. {point.name} [{point.signal_type}] "
              f"field={point.field_value} RTU={point.rtu_value} "
              f"SCADA={point.scada_value} -> {'PASS' if ok else 'FAIL'}")
    print(f"\nResult: {passed}/{len(POINTS)} points passed end-to-end.")

if __name__ == "__main__":
    main()
