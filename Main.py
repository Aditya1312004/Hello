X = float(input("Enter speed of first train (km/hr): "))
Y = float(input("Enter speed of second train (km/hr): "))

if X > 0 and Y > 0:
    total_length = 1000
    relative_speed = X + Y
    relative_speed_mps = (relative_speed * 1000) / 3600
    time = total_length / relative_speed_mps
    print("Time taken (seconds):", time)
else:
    print("Values must be positive and non-zero.")

print("Hello Git")
