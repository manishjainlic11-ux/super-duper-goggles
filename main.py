import math

def calculate_trig(angle_deg):
    angle_rad = math.radians(angle_deg)
    
    s = math.sin(angle_rad)
    c = math.cos(angle_rad)
    t = math.tan(angle_rad)
    
    return s, c, t

angle = int(input("Enter the angle: "))
sine, cosine, tangent = calculate_trig(angle)

print(f"Angle: {angle}°")
print(f"Sin: {sine}")
print(f"Cos: {cosine}")
print(f"Tan: {tangent}")