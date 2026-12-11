def build_user_profile(user_id: int, **kwargs) -> dict:
    """формирует словарь профиля пользователя, объединяя id и доп. поля.

    Args:
        user_id (int): идентификатор пользователя.
        **kwargs: произвольные именованные данные о пользователе.

    Returns:
        dict: словарь с объединёнными данными пользователя.
    """
    profile = {"user_id": user_id}
    profile.update(kwargs)
    return profile


profile = build_user_profile(101, name="Анна", status="online", email="anna@example.com")
print(profile)