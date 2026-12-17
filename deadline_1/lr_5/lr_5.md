```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод a, b/]
    B --> C[/"Вывод a+b, a-b, a*b, a/b"/]
    C --> D([Конец])
```


```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод a, b, c/]
    B --> C["mul1 = a * b<br>mul2 = b * c<br>mul3 = c * a"]
    C --> D["pow1 = mul1 ** 4<br>mod2 = mul2 % mul3<br>div3 = mul3 // mul1"]
    D --> E["total = pow1 + mod2 + div3"]
    E --> F[/Вывод mul1, mul2, mul3, pow1, mod2, div3, total/]
    F --> G([Конец])
```


```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод surname, name, patronymic/]
    B --> C[/Вывод surname.upper, name.upper, patronymic.upper/]
    C --> D([Конец])
```


```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод 5 чисел в список nums/]
    B --> C[/"Вывод min(nums), max(nums)"/]
    C --> D([Конец])
```


```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод message, n/]
    B --> C["encoded_message = ''"]
    C --> D{Для каждого символа char в message}
    D -- Да --> E["encoded_message += char + generate_random_string(n)"]
    E --> D
    D -- Нет --> F[/Вывод encoded_message/]
    F --> G([Конец])