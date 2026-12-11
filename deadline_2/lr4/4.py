temps = [15, 18, 12, 20, 16, 14, 19, 17, 13, 21, 15, 16, 18, 20]

max_temp = max(temps)
min_temp = min(temps)
avg_temp = sum(temps) / len(temps)
days_above_avg = sum(1 for t in temps if t > avg_temp)
sorted_temps = sorted(temps)
fahrenheit_temps = [round(t * 9 / 5 + 32, 1) for t in temps]

print(f"температуры: {temps}")
print(f"максимальная: {max_temp}°C")
print(f"минимальная: {min_temp}°C")
print(f"средняя: {avg_temp:.1f}°C")
print(f"дней выше средней: {days_above_avg}")
print(f"отсортированные температуры: {sorted_temps}")
print(f"в фаренгейтах: {fahrenheit_temps}")