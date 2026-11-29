---
Topic: ООП. Магические (Dunder) методы
tags:
  - theory
  - python
---
### Теоретический материал: Dunder методы, перегрузка операторов, итераторы

**Dunder методы** (от англ. **D**ouble **UNDER**score - двойное подчеркивание) - это специальные методы, которые начинаются и заканчиваются двумя подчеркиваниями (например, `__init__`, `__str__`, `__add__`).

Их также называют **магическими методами**, потому что они не вызываются напрямую. Вместо этого они вызываются **автоматически** при использовании встроенных функций Python или операторов.

**Зачем они нужны?**
Они позволяют вашим объектам вести себя как встроенные типы данных Python (числа, строки, списки). Это называется **перегрузка операторов** и **полиморфизм**.

#### 1. Строковое представление (`__str__` и `__repr__`)
Когда вы пытаетесь вывести свой объект через `print()`, Python по умолчанию выдает что-то некрасивое: `<__main__.Cat object at 0x000002>`. Исправим это.

*   **`__str__(self)`**: Отвечает за то, как объект будет выглядеть для **пользователя** (человекочитаемый вид). Вызывается функциями `print()` и `str()`.
*   **`__repr__(self)`**: Отвечает за то, как объект будет выглядеть для **программиста** (строка кода, по которой можно воссоздать объект). Вызывается в консоли отладки или при нахождении объекта в списке.

```python
class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Для людей
    def __str__(self):
        return f"Кот {self.name}, возраст: {self.age}"

    # Для отладки (обычно показывает тип и ключевые атрибуты)
    def __repr__(self):
        return f"Cat(name='{self.name}', age={self.age})"

barsik = Cat("Barsik", 3)

print(barsik)          # Вызовет __str__: Кот Barsik, возраст: 3
print([barsik])        # Внутри списка вызовется __repr__: [Cat(name='Barsik', age=3)]
```

#### 2. Математическая магия (Арифметика)
Вы можете научить свои объекты складываться, вычитаться и умножаться.
Представьте, что у вас есть класс `Wallet` (Кошелек). Логично, что два кошелька можно сложить.

*   `__add__(self, other)` -> `+`
*   `__sub__(self, other)` -> `-`
*   `__mul__(self, other)` -> `*`
*   `__truediv__(self, other)` -> `/`

```python
class Wallet:
    def __init__(self, money):
        self.money = money

    def __str__(self):
        return f"В кошельке: {self.money}$"

    # Перегрузка оператора сложения (+)
    def __add__(self, other):
        # other - это второй объект, с которым мы складываем self
        if isinstance(other, Wallet):
            return Wallet(self.money + other.money) # Возвращаем НОВЫЙ кошелек
        return Wallet(self.money + other) # Если прибавляем просто число

w1 = Wallet(100)
w2 = Wallet(50)

w3 = w1 + w2  # Python видит +, вызывает w1.__add__(w2)
print(w3)     # В кошельке: 150$

w4 = w1 + 500 # w1.__add__(500)
print(w4)     # В кошельке: 600$
```

**Как это работает под капотом:**
Синтаксический сахар превращает операторы в вызовы методов.

```mermaid
graph LR
    Code["Код: a + b"] --> Trans["Интерпретатор"]
    Trans --> Call["Вызов: a.__add__(b)"]
```

#### 3. Операторы сравнения
Чтобы объекты можно было сравнивать (`>`, `<`, `==`) или сортировать, используются следующие методы:

*   `__eq__(self, other)` -> `==` (Equal)
*   `__lt__(self, other)` -> `<` (Less Than)
*   `__gt__(self, other)` -> `>` (Greater Than)
*   `__le__`, `__ge__`, `__ne__` -> `<=`, `>=`, `!=`

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Учим Python сравнивать людей по возрасту
    def __lt__(self, other):
        return self.age < other.age

p1 = Person("Ivan", 20)
p2 = Person("Oleg", 30)

print(p1 < p2)  # True, так как 20 < 30
```
*Совет: Если вы определите `__eq__` и `__lt__`, Python достаточно умный, чтобы автоматически понять, как работают остальные сравнения (через декоратор `@functools.total_ordering`, но об этом позже).*

#### 4. Работа с длиной и элементами (`len`, `[]`)
Если ваш объект — это контейнер (как список или колода карт), ему пригодятся эти методы:

*   **`__len__(self)`**: Вызывается функцией `len()`. Должен возвращать целое число.
*   **`__getitem__(self, key)`**: Позволяет обращаться к объекту по индексу `obj[key]` или ключу.

```python
class Group:
    def __init__(self, students):
        self.students = students # Список студентов

    def __len__(self):
        return len(self.students)

    def __getitem__(self, index):
        return self.students[index]

my_group = Group(["Neo", "Morpheus", "Trinity"])

print(len(my_group)) # 3 (работает __len__)
print(my_group[0])   # Neo (работает __getitem__)
```

#### 5. Вызов объекта как функции (`__call__`)
Метод `__call__` позволяет экземпляру класса вести себя как функция. Это часто используется для создания декораторов или объектов с изменяемым состоянием, которые нужно "запускать".

```python
class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, number):
        return number * self.factor

x2 = Multiplier(2) # Создали объект
x3 = Multiplier(3)

print(x2(10)) # Вызываем объект как функцию! Вернет 20
print(x3(10)) # Вернет 30
```

#### 6. Жизненный цикл объекта: `__new__` и `__del__`
Многие путают `__init__` с конструктором. На самом деле:
*   **`__new__(cls, ...)`**: Настоящий конструктор. Он **создает** экземпляр класса в памяти. Вызывается ПЕРЕД `__init__`. Используется редко (например, в метаклассах или для реализации паттерна Singleton).
*   **`__del__(self)`**: Деструктор. Вызывается, когда объект удаляется из памяти (сборщиком мусора).

```python
class DatabaseConnection:
    def __new__(cls, *args, **kwargs):
        print("1. Выделение памяти под объект")
        return super().__new__(cls)

    def __init__(self, db_name):
        print(f"2. Инициализация объекта для БД: {db_name}")
        self.db = db_name

    def __del__(self):
        print(f"3. Соединение с {self.db} закрыто, объект удален")

db = DatabaseConnection("Users_DB")
del db  # Явное удаление
```

#### 7. Управление атрибутами: `__getattr__`, `__setattr__` и `__dict__`
Эти методы позволяют перехватить любое обращение к свойствам объекта.

*   **`__getattr__(self, name)`**: Вызывается **только тогда**, когда атрибута с именем `name` не существует.
*   **`__getattribute__(self, name)`**: Вызывается **всегда** при любом обращении к атрибуту. (Опасно: легко уйти в бесконечную рекурсию!).
*   **`__setattr__(self, name, value)`**: Вызывается при попытке присвоить значение атрибуту.
*   **`__delattr__(self, name)`**: Вызывается при удалении атрибута (`del obj.attr`).

```python
class SmartPhone:
    def __init__(self, model):
        self.model = model

    def __getattr__(self, name):
        # Если атрибута нет, не выдаем ошибку, а возвращаем заглушку
        return f"Свойства '{name}' не существует, но мы можем его добавить!"

    def __setattr__(self, name, value):
        print(f"Установка значения {value} для поля {name}")
        # Чтобы избежать рекурсии, используем super() или self.__dict__
        super().__setattr__(name, value)

phone = SmartPhone("iPhone 15")
print(phone.price) # Вызовет __getattr__
```

#### 8. Магия итерации: `__iter__` и `__next__`
Чтобы объект можно было перебирать циклом `for`, он должен реализовать протокол итератора.

*   **`__iter__(self)`**: Должен вернуть объект-итератор (чаще всего `self`).
*   **`__next__(self)`**: Должен возвращать следующее значение. Если значения кончились — выбрасывает исключение `StopIteration`.

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

for num in Countdown(3):
    print(num) # 3, 2, 1
```

#### 9. Менеджеры контекста: `__enter__` и `__exit__`
Позволяют использовать ваш объект в конструкции `with`. Это гарантирует, что ресурсы (файлы, сокеты) будут закрыты корректно.

```python
class Timer:
    def __enter__(self):
        import time
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        print(f"Затрачено времени: {time.time() - self.start} сек.")

with Timer():
    # Какой-то долгий код
    sum(range(10**6))
```

#### 10. Приведение типов
Вы можете управлять тем, как ваш объект превращается в базовые типы данных.
*   `__bool__(self)` — для `if obj:`.
*   `__int__(self)` — для `int(obj)`.
*   `__float__(self)` — для `float(obj)`.

```python
class Cargo:
    def __init__(self, weight):
        self.weight = weight

    def __bool__(self):
        return self.weight > 0

    def __int__(self):
        return int(self.weight)

box = Cargo(10.5)
if box: print("Груз не пуст") # Вызовет __bool__
print(int(box))               # 10
```

#### 11. Контейнеры и поиск: `__contains__`
Позволяет использовать оператор `in`.

```python
class Library:
    def __init__(self, books):
        self.books = books

    def __contains__(self, item):
        return item in self.books

lib = Library(["Python Crash Course", "Fluent Python"])
print("Fluent Python" in lib) # True
```

#### 12. "Правые" и In-place операторы (`__radd__`, `__iadd__`)
*   **`__radd__` (Right add)**: Вызывается, если ваш объект стоит **справа** от знака плюс, а левый объект не знает, как с вами складываться.
    *Пример:* `5 + my_obj` (если `5` не умеет складываться с `my_obj`, вызовется `my_obj.__radd__(5)`).
*   **`__iadd__` (In-place add)**: Оператор `+=`. Позволяет модифицировать текущий объект, а не создавать новый.


---

#### Сводная таблица Dunder методов

| Группа | Методы | Когда срабатывает |
| :--- | :--- | :--- |
| **Жизнь** | `__new__`, `__init__`, `__del__` | Создание, настройка и удаление объекта |
| **Строки** | `__str__`, `__repr__`, `__format__` | Вывод на экран и форматирование |
| **Математика** | `__add__`, `__sub__`, `__mul__`, `__truediv__`, `__floordiv__`, `__mod__`, `__pow__` | Арифметические действия (`+`, `-`, `*`, `/`, `//`, `%`, `**`) |
| **I-Math** | `__iadd__`, `__isub__` | Сокращенная запись (`+=`, `-=`) |
| **R-Math** | `__radd__`, `__rsub__` | Отраженная арифметика (когда объект справа) |
| **Сравнение** | `__eq__`, `__ne__`, `__lt__`, `__gt__`, `__le__`, `__ge__` | Операторы сравнения (`==`, `!=`, `<`, `>`, `<=`, `>=`) |
| **Доступ** | `__getattr__`, `__setattr__`, `__getattribute__`, `__delattr__` | Работа со свойствами через точку |
| **Контейнеры** | `__len__`, `__getitem__`, `__setitem__`, `__delitem__`, `__contains__` | Работа как со списком или словарем (`len()`, `[]`, `in`) |
| **Итерация** | `__iter__`, `__next__` | Работа в циклах `for` |
| **Контекст** | `__enter__`, `__exit__` | Работа с оператором `with` |
| **Типы** | `__int__`, `__float__`, `__bool__`, `__hash__` | Приведение к типам и расчет хеша для словарей |
| **Прочее** | `__call__` | Вызов объекта как функции `obj()` |

**Важное правило:**
Не создавайте свои собственные методы с именами `__myname__`. Это зарезервированное пространство имен Python. Если в будущих версиях языка добавят такой метод, ваш код сломается. Используйте обычные имена или одно подчеркивание `_private` для внутренних методов.