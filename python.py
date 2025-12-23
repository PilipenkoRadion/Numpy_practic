import numpy as np
temp = [18, 20, 22, 19, 25, 24, 21]


input("Нажмите Enter показать все температуры")
arr = np.array(temp)
print("Температуры", temp)
print("Средння температура", np.mean(temp))
print("Минимальная температура", min(temp))



above_avg = arr > np.mean(arr)
print("ВНИМАНИЕ!!!!!!!!!!!")
print("Всего тёплых дней", np.sum(above_avg))

if np.mean(arr) > 21:
    print("Неделя была тёплой.")
else:
    print("Погода была холодной!")