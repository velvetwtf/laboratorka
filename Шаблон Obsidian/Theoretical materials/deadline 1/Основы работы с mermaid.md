---
Topic: Основы работы с mermaid
tags:
  - "#theory"
  - block_diagrams
  - mermaid
---
### Теоретический материал

В этом материале не будет рассказано, что означают блоки в блок-схемах (смотри [[Основные блоки Блок-схем]]).

**Mermaid** - инструмент для создания диаграмм по средством написания специального кода. С помощью данного инструмента диаграммы можно хранить не в виде картинок, а лишь в виде специального кода mermaid, что очень удобно в среде разработке и других сферах IT.

#### Создание первой диаграммы

Для сначала создадим простую диаграмму с 1 блоком:

```
---
title: Node with text
---
flowchart LR
    id1[This is the text in the box]
```

**title** определяет название самой диаграммы и находиться в блоке настроек (блок настроек находиться внутри --- ---)

**flowchart** - это тип диаграммы. В нашем случае это обычная блок-схема.

*LR* - это направление диаграммы при её инициализации. (все направления будут рассмотрены далее)

==id1== - это наш блок с именем id1 и текстом внутри `[This is the text in the box]`

Получается вот такая диаграмма
```mermaid
---
title: Node with text
---
flowchart LR
    id1[This is the text in the box]
```

#### Экранирование текста
При вставке текста в блоки лучше экранировать его во избежание ошибок с помощью двойных кавычек ("text")

```mermaid
flowchart LR
    id1["This is the text in the box"]
```

#### Направление текста
- TB/TD - Направление сверху вниз
- BT - Снизу вверх
- RL - Справа налево
- LR - Слева направо

#### Виды блоков

##### Квадратный блок
```mermaid
flowchart LR
    id1["This is the text in the box"]
```
##### Квадратный блок с округлыми углами
```mermaid
flowchart LR
    id1(This is the text in the box)

```
##### Овальный блок
```mermaid
flowchart LR
    id1([This is the text in the box])

```
##### Подпроцесс
```mermaid
flowchart LR
    id1[[This is the text in the box]]

```
##### Ромб
```mermaid
flowchart LR
    id1{This is the text in the box}

```

##### Шестиугольник
```mermaid
flowchart LR
    id1{{This is the text in the box}}

```

##### Параллелограмм
```mermaid
flowchart TD
    id1[/This is the text in the box/]

```

#### Соединения
##### Обычная стрелочка
```mermaid
flowchart LR
    A-->B

```
##### Линия с текстом
```mermaid
flowchart LR
    A-- This is the text! ---B

```
##### Пунктирная линия
```mermaid
flowchart LR
   A-.->B;

```

##### Пунктирная линия c текстом
```mermaid
flowchart LR
   A-. text .-> B

```

##### Связывания блоков
Можно связывать несколько блоков подряд
```mermaid
flowchart LR
   A -- text --> B -- text2 --> C
```

Также можно связывать один блок с несколькими вот таким образом:
```mermaid
flowchart LR
   a --> b & c--> d

```
Или можно так
```mermaid
flowchart TB
    A & B--> C & D

```

##### Увеличение длины соединений
можно увеличить длину соединений, добавив дополнительные чёрточки при соединении:
```mermaid
flowchart TD
    A[Start] --> B{Is it?}
    B -->|Yes| C[OK]
    C --> D[Rethink]
    D --> B
    B ---->|No| E[End]

```

#### Подграфы
Можно создавать подграфы для определения области действий:

```mermaid
flowchart TB
    c1-->a2
    subgraph one
    a1-->a2
    end
    subgraph two
    b1-->b2
    end
    subgraph three
    c1-->c2
    end
```

Подграфы можно соединять между собой и с другими блоками:
```mermaid
flowchart TB
    c1-->a2
    subgraph one
    a1-->a2
    end
    subgraph two
    b1-->b2
    end
    subgraph three
    c1-->c2
    end
    one --> two
    three --> two
    two --> c2
```

Также можно выбирать направление для подграфов:
```mermaid
flowchart LR
  subgraph TOP
    direction TB
    subgraph B1
        direction RL
        i1 -->f1
    end
    subgraph B2
        direction BT
        i2 -->f2
    end
  end
  A --> TOP --> B
  B1 --> B2
```

Вся полная информация доступна по ссылке: 
https://docs.mermaidchart.com/