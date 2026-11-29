```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод ФИО/]
    B --> C["formatted_fio = fio.title()"]
    C --> D[/"Вывод: Добро пожаловать + formatted_fio"/]
    D --> E([Конец])
```


```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод text/]
    B --> C[/Ввод str1, str2/]
    C --> D["result = text.replace(str1, str2)"]
    D --> E[/Вывод result/]
    E --> F([Конец])
```


```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод text/]
    B --> C[/Ввод step/]
    C --> D[/"Вывод text[::step]"/]
    D --> E([Конец])
```


```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод text/]
    B --> C[/Ввод start, end/]
    C --> D[/"Вывод text[start - 1 : end]"/]
    D --> E([Конец])
```


```mermaid
flowchart TD
    A([Начало]) --> B[/Ввод text/]
    B --> C[/Ввод word/]
    C --> D["count = text.count(word)<br>index = text.find(word)<br>cleaned = text.replace(word, '')"]
    D --> E[/Вывод count, index, cleaned/]
    E --> F([Конец])
```
