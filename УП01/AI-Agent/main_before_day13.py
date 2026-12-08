import logging

from config import ROOT, log_error, make_client, setup_logging
from prompts import SYSTEM_PROMPT
from tools import InvalidToolArguments, run_agent


def missing_code(question, history):
    text = question.lower().replace('ё', 'е')
    requests = ['проверь код', 'проверь мой код', 'посмотри мой код',
                'посмотреть мой код', 'разбери мой код', 'исправь мой код',
                'проверь мое решение', 'найди ошибку в моем коде']

    check_code = False
    for phrase in requests:
        if phrase in text:
            check_code = True
            break
    if not check_code:
        return False

    messages = [question]
    for message in history:
        if message['role'] == 'user':
            messages.append(message['content'])

    marks = ['`', '=', '[', '{', 'print(', 'import ', 'def ',
             ' in ', 'return ', 'if ', 'while ']
    for message in messages:
        for mark in marks:
            if mark in message:
                return False
        if '(' in message and ')' in message:
            if '?' not in message or ':' in message:
                return False
    return True


def main():
    setup_logging()
    logging.info("Запуск программы")
    try:
        with (ROOT / "chat_history.txt").open("a", encoding="utf-8") as file:
            file.write("Новый запуск\n\n")
    except Exception as error:
        log_error(error)
        print("Не удалось открыть файл истории.")
        return

    system_message = {"role": "system", "content": SYSTEM_PROMPT}
    messages = [system_message]
    max_pairs = 3
    success_count = 0
    print("Команды: выход, очистить, история")

    while True:
        try:
            question = input("Что вы хотите узнать о Python? ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nРабота завершена.")
            break

        command = question.lower()
        if command == "выход":
            print("Успешных обменов:", success_count)
            print("Работа завершена.")
            break
        if command == "очистить":
            try:
                with (ROOT / "chat_history.txt").open("a", encoding="utf-8") as file:
                    file.write("История текущего диалога очищена\n\n")
            except Exception as error:
                log_error(error)
                print("Не удалось записать событие очистки в файл.")
            messages = [system_message]
            print("История очищена. Сообщений:", len(messages))
            continue
        if command == "история":
            print("Сообщений:", len(messages))
            for message in messages:
                print(message["role"])
            continue
        if not question:
            print("Введите запрос")
            logging.warning("Пустой ввод")
            continue
        if missing_code(question, messages[1:]):
            print("Пришли свой фрагмент кода и текст ошибки, если он есть.")
            continue

        try:
            with make_client() as client:
                tool, answer, sources = run_agent(client, question)
        except InvalidToolArguments as error:
            logging.warning("Некорректные аргументы инструмента")
            print(error)
            continue
        except Exception as error:
            log_error(error)
            print("Не удалось получить ответ. Проверьте ключ, доступ к API и подключение.")
            continue

        print("Инструмент:", tool)
        print(answer)
        if sources:
            print("Найденные источники:", ", ".join(sources))
        if tool == "search" and not sources:
            logging.info("В базе нет подходящих фрагментов")
            continue
        messages.append({"role": "user", "content": question})
        messages.append({"role": "assistant", "content": answer})
        success_count += 1
        while len(messages) > 1 + 2 * max_pairs:
            messages.pop(1)
        print("Сообщений в истории:", len(messages))

        try:
            with (ROOT / "chat_history.txt").open("a", encoding="utf-8") as file:
                file.write("Вы: " + question + "\n")
                file.write("Помощник: " + answer + "\n\n")
        except Exception as error:
            log_error(error)
            print("Не удалось сохранить этот диалог в файл.")
        logging.info("Успех: %s", tool)


if __name__ == "__main__":
    main()
