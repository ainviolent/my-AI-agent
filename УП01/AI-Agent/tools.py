import json

from rag import ask, rag_answer


class InvalidToolArguments(ValueError):
    pass


def practice_minutes(sessions, minutes_per_session):
    for value in (sessions, minutes_per_session):
        if type(value) is not int or not 1 <= value <= 10000:
            raise InvalidToolArguments("Количество занятий и минуты должны быть целыми числами от 1 до 10000")
    return sessions * minutes_per_session


def run_agent(client, question):
    rules = (
        "Выбери инструмент. Если явно спрашивают, сколько всего минут займут "
        "занятия Python, и даны число занятий и минуты на одно занятие, "
        'верни {"tool":"practice_minutes","sessions":3,"minutes_per_session":25} '
        'с числами пользователя. Сохраняй знак чисел и не подменяй аргументы. '
        'Для остальных вопросов верни {"tool":"search"}. Только JSON без Markdown.'
    )
    call = json.loads(ask(client, rules, question))
    if not isinstance(call, dict):
        raise ValueError("Ожидался объект JSON")

    tool = call.get("tool")
    if tool == "search":
        answer, sources = rag_answer(client, question)
        return tool, answer, sources
    if tool == "practice_minutes":
        minutes = practice_minutes(call.get("sessions"), call.get("minutes_per_session"))
        return tool, f"Всего минут: {minutes}.", []
    raise ValueError("Неизвестный инструмент")
