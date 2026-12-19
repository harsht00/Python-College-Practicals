import matplotlib.pyplot as plt
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
temperature = [28, 30, 29, 32, 31]
plt.plot(days, temperature, marker="o", label="Temperature")
plt.title("Weekly Temperature")
plt.xlabel("Day")
plt.ylabel("Temperature (C)")
plt.legend()
plt.grid(True)
plt.show()
