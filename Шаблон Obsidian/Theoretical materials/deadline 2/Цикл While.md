---
Topic: Введение в Python. Цикл while
tags:
  - theory
  - python
---
### Теоретический материал

**Циклы** - это такие конструкции, которые позволяют повторять одно и тоже действие. Цикл <mark style="background: #FFB8EBA6;">while</mark> выполняется пока какое-то условие верно 
(<mark style="background: #ADCCFFA6;">True</mark>)

**Итерацией** называют полное выполнение одного алгоритма действий в цикле (жирным цветом показана итерация):
```mermaid
flowchart TD
	A["a = 0"] --> B{"Пока а != 3"}
	B ==>|True| C["a += 1"] ==> D[/"Вывод а"/]
	D ==> B
	B --->|False| E["Конец цикла"]
```

В ходе цикла выполняется данное действие:
**Итерация 1:**
	Изначально a = 0    ==(0 != 3 - True)==
	a += 1
	Вывод a (a = 1)

**Итерация 2:**
	a = 1     ==(1 != 3 - True)==
	a += 1
	Вывод a (a = 2)

**Итерация 3:**
	a = 2    ==(2 != 3 - True)==
	a += 1
	Вывод a (a = 3)

**Итерация 4:**
	a = 3 ==(3 != 3 - False)==
	!Прерывание цикла
#### while <условие>
Как было сказано выше, цикл <mark style="background: #FFB8EBA6;">while</mark> повторяется пока заданное ему условие верно:
```python
num = 0
while num <= 10:
	num += 1
	print(num) # Каким num станет в последней итерации?
```

Некоторые примеры условий
```python
num = 10
while num != 0:
	num -= 2
	print(num)
```

```python
num = 500
while num % 5 == 0:
	num / 5
	print(num)
```

#### continue и break
В теле цикла можно прописывать специальные слова - <mark style="background: #D2B3FFA6;">continue</mark> и <mark style="background: #D2B3FFA6;">break</mark>.

<mark style="background: #D2B3FFA6;">continue</mark> - останавливает выполнение цикла в данной итерации и переходит на следующую. Очень удобно, когда происходит множество операций в цикле и какую то часть требуется пропускать.

**Пример:**

```mermaid
flowchart TD
	A["a = 0"] --> B{"Пока а < 30"}
	B ==>|True| C["a += 1"] ==> D{"Если а % 2 != 0"}
	D ==>|True| E[/"Вывод а"/]
	D ==>|False| G["continue"] ==> B
	E ==> B
	B ---->|False| F["Конец цикла"]
```

```python
a = 0
while a < 30:
	a += 1
	if a % 2 != 0:
		print(a)
	else:
		continue

print('Конец цикла')
```

<mark style="background: #D2B3FFA6;">break</mark> - останавливает цикл полностью и продолжает выполнение кода после цикла

**Пример:**
```mermaid
flowchart TD
	A["a = 0"] --> B{"Пока а < 30"}
	B ==>|True| C["a += 7"] ==> D{"Если а % 2 != 0"}
	D ==>|True| E[/"Вывод а"/]
	D ==>|False| G["break"] --> F
	E ==> B
	B ---->|False| F["Конец цикла"]
```

```python
a = 0
while a < 30:
	a += 7
	if a % 2 != 0:
		print(a)
	else:
		break

print('Конец цикла')
```

#### while True
Выражение `while True` является бесконечным циклом, из которого можно выйти только с помощью <mark style="background: #D2B3FFA6;">break</mark>:
```python
a = 0
while True:
	a += 1
	print(a) # О нет, я буду выводиться бесконечно
```

```python
a = 0
while True:
	a += 1
	print(a)
	if a == 10:
		break # Я остановлюсь, когда a будет равен 10
```

#### while else
В Python есть неоднозначная конструкция - `while else`. В такой конструкции else выполняется только тогда, когда цикл завершится сам (без <mark style="background: #D2B3FFA6;">break</mark>):
```python
a = 0
while True:
	a += 1
	print(a)
	if a == 10:
		break
else:
	print('cycle success') # я никогда не выведусь :_(
```

```python
a = 0
while a < 10:
	a += 1
	print(a)
else:
	print('cycle success') # я выведусь, когда a == 10
```

#### Вложенные циклы
В Python вам никто не мешает использовать цикл внутри цикла:

```python
strs = ("Произвольный текст", "Ещё один текст", "Дополнительный текст")

t_cntr = 0
idx = 0
while True:
	find_str = strs[idx]
	print(f'Проверяю слово {find_str} на наличие буквы "т" ')
	inner_idx = 0
	
	while inner_idx < len(find_str):
	
		if find_str[inner_idx] == 't':
			t_cntr += 1
	
	if t_cntr > 5:
		break

print(f'В {idx} словах найдено {t_cntr} букв "т"')

# Скопируй меня
```