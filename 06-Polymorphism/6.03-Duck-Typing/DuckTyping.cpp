class Duck:
    def quote(self):
        return "Кря-кря!"


class Robot:
    def quote(self):
        return "Біп-біп!"


class Person:
    def quote(self):
        return "Привіт!"


class Rock:
    pass


def chorus(objs):
    result = []

    for obj in objs:
        if callable(getattr(obj, "quote", None)):
            result.append(obj.quote())

    return result


objects = [Duck(), Robot(), Person(), Rock()]

print(chorus(objects))
