def filter_data(data, condition_func):
    """
    фильтрует список словарей по условию (по аналогии с WHERE)

    param:
        data: список словарей
        condition_func: функция условия

    return:
        отфильтрованный список
    """
    return [item for item in data if condition_func(item)]


def group_by_attributes(data, group_keys):
    """
    группирует данные по атрибутам (по аналогии с GROUP BY)

    param:
        data: список словарей
        group_keys: список ключей для группировки

    return:
        словарь {кортеж: [элементы]}
    """
    grouped = {}
    for item in data:
        key = tuple(item.get(k) for k in group_keys)
        if key not in grouped:
            grouped[key] = []
        grouped[key].append(item)
    return grouped


def apply_aggregation(grouped_data, aggregation_func, agg_key=None):
    """
    применение агрегаций к списку словарей

    param:
        grouped_data: результат функкции group_by_attributes
        aggregation_func: функция агрегации
        agg_key: ключ для агрегации

    return:
        словарь {группа: результат}
    """
    result = {}
    for group, items in grouped_data.items():
        if agg_key:
            values = [item.get(agg_key)
                      for item in items if item.get(agg_key) is not None]
        else:
            values = items
        result[group] = aggregation_func(values)
    return result
