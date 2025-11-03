from json_dict_processing import create_processor
from prizes_configs import prize_processor


def process_year(date_string):
    """
    извлекает год из строки даты в формате "YYYY-MM-DD"

    param:
        date_string: строка с датой

    return:
        год как целое число
    """
    if date_string and '-' in date_string:
        return int(date_string.split('-')[0])
    return None


CONFIG_PERSON = {
    'id': ['id'],
    'name': ['knownName', 'en'],
    'gender': ['gender'],
    'birth_year': (['birth', 'date'], process_year),
    'country_birth': ['birth', 'place', 'country', 'en'],
    'country_now': ['birth', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor)
}

CONFIG_ORG = {
    'id': ['id'],
    'name': ['orgName', 'en'],
    'founded_year': (['founded', 'date'], process_year),
    'country_founded': ['founded', 'place', 'country', 'en'],
    'country_now': ['founded', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor)
}

person_processor = create_processor(CONFIG_PERSON, list_processor=False)
org_processor = create_processor(CONFIG_ORG, list_processor=False)
