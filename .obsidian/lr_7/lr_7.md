```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод direction/]
    B --> C{direction}
    C -- left --> D[/Иду влево/]
    C -- right --> E[/Иду вправо/]
    C -- straight --> F[/Иду прямо/]
    C -- back --> G[/Иду назад/]
    C -- иначе --> H[/Неправильное направление/]
    D & E & F & G & H --> I([Конец])
```

```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод password, confirm/]
    B --> C{password == confirm?}
    C -- Нет --> D[/Пароли не совпадают/]
    C -- Да --> E[/Ввод login_pass/]
    E --> F{login_pass == password?}
    F -- Да --> G[/Access/]
    F -- Нет --> H[/Denied/]
    D & G & H --> I([Конец])
```

```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод text, word/]
    B --> C{word in text?}
    C -- Да --> D[/"Вывод: слово есть, count = text.count(word)"/]
    C -- Нет --> E[/Вывод: слова нет/]
    D & E --> F([Конец])
```

```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод year/]
    B --> C{"(year % 4 == 0 и year % 100 != 0)<br>или year % 400 == 0?"}
    C -- Да --> D[/Год високосный/]
    C -- Нет --> E[/Год не високосный/]
    D & E --> F([Конец])
```

```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод num1, op, num2/]
    B --> C{Проверка знака op}
    C -- "+, -, *, /" --> D[/Вывод базовой операции/]
    C -- "%, //, **" --> E[/Вывод остатка / целочисл. / степени/]
    C -- "%%" --> F[/"Вывод (num1 * num2) / 100"/]
    C -- "/**" --> G[/"Вывод math.sqrt(num1)"/]
    C -- иначе --> H[/Неизвестный оператор/]
    D & E & F & G & H --> I([Конец])
```