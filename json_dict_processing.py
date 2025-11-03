def extract_nested_value(obj, keys):
    """
    извлекает значение из вложенных структур данных по цепочке ключей

    param:
        obj: dложенный словарь
        keys: cписок ключей

    return:
        извлеченное значение
    """
    value_in_dict = obj

    for key in keys:
        if type(value_in_dict) is dict and key in value_in_dict:
            value_in_dict = value_in_dict[key]
        else:
            return None

    return value_in_dict


def process_dictionary_with_config(dictionary, config):
    """
    обрабатывает словарь согласно конфигу и возвращает плоский словарь

    param:
        dictionary: исходный вложенный словарь с данными
        config: конфигурация в нужном формате

    return:
        плоский словарь формата {atribute: value}
    """
    result = {}

    for attribute, config_value in config.items():
        # проверка на тип конфига
        if type(config_value) is tuple:
            path, process_function = config_value
            raw_value = extract_nested_value(dictionary, path)

            # обработка, если атрибут существует
            if raw_value is not None:
                result[attribute] = process_function(raw_value)
            else:
                result[attribute] = None
        else:
            path = config_value
            result[attribute] = extract_nested_value(dictionary, path)

    return result


def process_list_of_dicts_with_config(list_of_dicts, config):
    """
    обрабатывает список словарей согласно конфигу

    param:
        list_of_dicts: список вложенных словарей (список призов)
        config: конфигурация в нужном формате

    return:
        список плоских словарей формата [{atribute: value}, ...]
    """
    result_list = []

    for dictionary in list_of_dicts:
        processed_dict = process_dictionary_with_config(dictionary, config)
        result_list.append(processed_dict)

    return result_list


def create_processor(config, list_processor=False):
    """
    создает готовый процессор с предзагруженной конфигурацией

    param:
        config: конфигурация для обработки данных
        list_processor: if True - создает процессор для списков,
                       if False - для одиночных словарей

    return:
        функция-процессор с уже заданным конфигом
    """
    if list_processor:
        def processor(list_of_dicts):
            return process_list_of_dicts_with_config(list_of_dicts, config)
    else:
        def processor(dictionary):
            return process_dictionary_with_config(dictionary, config)

    return processor
