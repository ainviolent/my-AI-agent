from config import make_client


if __name__ == "__main__":
    try:
        with make_client() as client:
            for model in client.get_models().data:
                print(model.id_)
    except Exception as error:
        print("Ошибка проверки моделей:", type(error).__name__)
        raise SystemExit(1)
