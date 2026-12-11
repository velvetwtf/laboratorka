def format_report(report_title: str, *data: str, **properties: str) -> None:
    """выводит отформатированный отчёт с пунктами данных и свойствами.

    Args:
        report_title (str): заголовок отчёта.
        *data (str): пункты отчёта.
        **properties (str): метаданные отчёта в формате ключ=значение.
    """
    print(f"--- отчет: {report_title} ---")
    print("данные:")
    for item in data:
        print(f" - {item}")

    print("\nсвойства:")
    for key, value in properties.items():
        print(f" - {key}: {value}")
    print("-" * 30)


format_report(
    "Ежедневный отчет",
    "Продажи выросли на 10%",
    "Новых клиентов: 5",
    author="Сидоров А.В.",
    date="2025-11-04"
)