import math
from fractions import Fraction

def calculate_expected_value(y, RR, risk, maker, L, taker, winrate, N):
    # Часть A: выигрышная сделка
    a_part1 = (100 + (1 / RR) * risk) / 100
    a_part2 = ((100 - maker * L) / 100) ** 2
    A = a_part1 * a_part2
    
    # Часть B: проигрышная сделка
    b_part1 = (100 - risk) / 100
    b_part2 = (100 - maker * L) / 100
    b_part3 = (100 - taker * L) / 100
    B = b_part1 * b_part2 * b_part3
    
    # Экспоненциальная часть
    exponent_win = winrate / 100
    exponent_loss = (100 - winrate) / 100
    inner = (A ** exponent_win) * (B ** exponent_loss)
    
    # Финальный результат
    result = y * (inner ** N)
    return result

# Входные данные
y = 1
RR = Fraction(1, 3)  # Явно задаем RR как дробь 1/3
risk = 5
maker = 0.02
taker = 0.05
L = 10
winrate = 70
N = 214

# Расчет
result = calculate_expected_value(y, RR, risk, maker, L, taker, winrate, N)
print(f"Ожидаемая прибыль после {N} трейдов: ${result:,.2f}")
print("Входные данные:")
print(f"y = {y}$")
print(f"RR = {RR}")
print(f"risk = {risk}%")
print(f"maker = {maker}%")
print(f"taker = {taker}%")
print(f"L = {L}")
print(f"winrate = {winrate}%")
print(f"N = {N} trades")
