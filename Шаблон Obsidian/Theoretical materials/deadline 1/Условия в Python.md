---
Topic: Введение в Python. Условия в python
tags:
  - theory
  - python
---
### Теоретический материал

**Условия** - это такие конструкции, которые позволяют создавать ветвления в коде (если что-то / иначе). Условия - один из важнейших элементов в программировании и встречаются в любом языке

#### if
Ключевое слово <mark style="background: #FFB8EBA6;">if</mark> является аналогом слова <mark style="background: #FFB8EBA6;">если</mark> в русском языке. Например: если сегодня солнечно, то пойду на улицу:
```python
if sunny:
	print('Пойду на улицу')
```

Условие <mark style="background: #FFB8EBA6;">if</mark> выполняется только тогда, когда само условие является <mark style="background: #BBFABBA6;">Истиной.</mark> Также стоит заметить, что в конце условия всегда ставится ==двоеточие== - это синтаксис python. Также весь внутренний код, который определён табуляцией (четырьмя пробелами или нажатием кнопки tab), попадает под выполнение, если условие верно:
```python
if sunny: # если солнечно, только тогда пойду на улицу
	print('Пойду на улицу') # выполняется если if True
	
print('Посмотрю вечером телевизор') # выполняется без условия
```

#### Логические конструкции
Рассматривать условия невозможно без логических конструкций - они основная составляющая условий.

Для начала рассмотрим простые условия:
```python
if True: # Выполнится всегда, так как условие "если правда"
	print('Yes')

if False: # Никогда не выполнится, так как условие "если ложь"
	print('No')
```
Это самые простые типы условий, они содержат булевые значения (True/False), но что если нам нужно больше функционала?

##### Операторы сравнения
Тут появляются операторы сравнения:
- a > b (a больше b)
- a < b (a меньше b)
- a >= b (а больше или равно b)
- a <= b (а меньше или равно b)
- a == b (а равно b)
- a != b (a не равно b)

```python
a = 11
b = 6
if a > b: # True
	print('Success') # Success
	
if a < b: # False
	print('Success')
	
if a >= b: # True
	print('Success') # Success
	
if a <= b: # False
	print('Success')

if a == b: # False
	print('Success')

if a != b: # True
	print('Success')
```

Слева и справа от операторов можно выполнять любые действия:
```python
if 19 + 40 > 5 * 10: # True
	print('Success')
```

Также помимо численных данных, можно сравнивать строки:
```python
user_password = 'P@ssw0rd'
if user_password == 'P@ssw0rd':
	print('Access allowed')
```

##### Логические операторы
Помимо операторов сравнения есть логические операторы:
- and (Логическое И)
- or (Логическое Или)
- not (Логическое нет)

```python
a = 3
b = 6

if a % 3 == 0 and b % 3 == 0:
	print('True')

if a > 5 or b > 5:
	print('True')

if not a > 5:
	print('True') # Скопируй меня
```

##### Другие операторы
Другие операторы можно посмотреть тут:
https://codechick.io/tutorials/python/operators

#### if, elif, else
Помимо одного слова <mark style="background: #FFB8EBA6;">if</mark>, конструкция может содержать ещё два слова:
- elif (дополнительное условие)
- else (все остальные случаи)

Рассмотрим на примере:
```python
a = 10 # Измени меня
b = 25 # Измени меня

if a > b:
	print('answer 1')
elif b > a and b % a == 0:
	print('answer 2')
elif a == b:
	print('answer 3')
else:
	print('answer 4') # Скопируй меня
```

##### Вложенные конструкции
Если вам нужно проверять несколько условий подряд, можно использовать вложенные конструкции:
```python
# Примеры написания месяца и дня на японском
day = 10
month = 5

if month == 1:
	month_name = 'ichigatsu'
	
	if day == 1:
		day_name = 'tsuitachi'
		print(f'{month_name} {day_name}')
		
	elif day == 2:
		day_name = 'futsuka'
		print(f'{month_name} {day_name}')
		
	elif day == 3:
		day_name = 'mikka'
		print(f'{month_name} {day_name}')
		
	else:
		print('...')
		
elif month == 2:
	month_name = 'nigatsu'
	
	if day == 1:
		day_name = 'tsuitachi'
		print(f'{month_name} {day_name}')
		
	elif day == 2:
		day_name = 'futsuka'
		print(f'{month_name} {day_name}')
		
	elif day == 3:
		day_name = 'mikka'
		print(f'{month_name} {day_name}')
		
	else:
		print('...')
		
elif month == 3:
	pass
	
else:
	print('Another month')

```
стоит заметить, что код не особенно оптимизирован (написан чисто для примера)
##### match case
Недавно добавленная конструкция условий в python 3.10. Выглядит она вот так
```python
# Примеры написания месяца и дня на японском
day = 10
month = 5

match month:
	case 1:
		month_name = 'ichigatsu'
	case 2:
		month_name = 'nigatsu'
	case _:
		month_name = 'another'

match day:
	case 1:
		day_name = 'tsuitachi'
	case 2:
		day_name = 'futsuka'
	case 3:
		day_name = 'mikka'
	case _:
		day_name = 'another'

print(f'{month_name} {day_name}')
```

В match мы передаём переменную или значение, которое будем рассматривать `match <переменная>:`, далее идут случаи `case <случай>:`.

match case является ситуативной, но мощной конструкцией, которая позволяет очистить код и сделать его более читабельным. 

Дополнительные материалы по match case:
https://habr.com/ru/articles/585216/
https://habr.com/ru/articles/585518/
https://www.youtube.com/watch?v=HUdu1EivXAo