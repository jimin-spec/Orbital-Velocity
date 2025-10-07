import math

G = 6.674e-11         # 중력상수
M = 5.972e24          # 지구 질량
R_earth = 6.371e6     # 지구 반지름 (m)
h = 400e3             # 고도 400km

r = R_earth + h
v = math.sqrt(G * M / r)

print(f"400km 높이 원궤도 속도: {v/1000:.2f} km/s")
