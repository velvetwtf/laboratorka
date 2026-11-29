a, b, c = map(int, input("введите 3 целых числа через пробел: ").split())

mul1 = a * b
mul2 = b * c
mul3 = c * a

pow1 = mul1 ** 4
mod2 = mul2 % mul3
div3 = mul3 // mul1

print("a * b =", mul1)
print("b * c =", mul2)
print("c * a =", mul3)

print("mul1 ** 4 =", pow1)
print("mul2 % mul3 =", mod2)
print("mul3 // mul1 =", div3)

print("сумма новых промежуточных переменных =", pow1 + mod2 + div3)