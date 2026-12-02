class TextFormatter:
    def format(self, s):
        raise NotImplementedError


class UpperFormatter(TextFormatter):
    def format(self, s):
        return s.upper()


class ReverseFormatter(TextFormatter):
    def format(self, s):
        return s[::-1]


class TrimFormatter(TextFormatter):
    def format(self, s):
        return s.strip()


class CensorFormatter(TextFormatter):
    def __init__(self, words):
        self.words = words

    def format(self, s):
        for word in self.words:
            s = s.replace(word, "*" * len(word))
        return s


class Pipeline:
    def __init__(self, formatters):
        self.formatters = formatters

    def format(self, s):
        for formatter in self.formatters:
            s = formatter.format(s)
        return s


pipeline = Pipeline([
    TrimFormatter(),
    UpperFormatter(),
    CensorFormatter(["ПОГАНО"]),
    ReverseFormatter()
])

text = "   Це погано написаний текст   "

print(pipeline.format(text))
