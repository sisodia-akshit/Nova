import json
import os

FILE_PATH = "data/conversation.json"


def load():

    if not os.path.exists(FILE_PATH):
        return None

    with open(FILE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def save(conversation):

    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(
            conversation,
            file,
            indent=4,
            ensure_ascii=False
        )