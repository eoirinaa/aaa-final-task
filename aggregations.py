import statistics


def amount_cnt(values):
    """
    подсчитывает количество элементов

    param:
        values: значения списком

    return:
        количество элементов
    """
    return len(values)


def amount_mean(values):
    """
    вычисляет среднее значение

    param:
        values: список значений

    return:
        среднее значение
    """
    return statistics.mean(values)


def median(values):
    """
    вычисляет медиану

    param:
        values: список значений

    return:
        медианное значение
    """
    return statistics.median(values)


def top_n(values, n=5):
    """
    возвращает топ-N элементов

    param:
        values: список значений
        n: количество элементов в топе

    return:
        список топ-N элементов
    """
    sorted_values = sorted(values, reverse=True)

    return sorted_values[:n]


def top_n_dict(dictionary, n=5, key_func=None):
    """
    возвращает топ-N элементов словаря

    param:
        dictionary: словарь для сортировки
        n: количество элементов в топе
        key_func: ключ сортировки
    """
    if key_func:
        sorted_items = sorted(dictionary.items(), key=key_func, reverse=True)
    else:
        sorted_items = sorted(
            dictionary.items(),
            key=lambda x: x[1],
            reverse=True)

    return sorted_items[:n]
