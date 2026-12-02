class Document:
    def render(self, elements):
        raise NotImplementedError


class PlainText(Document):
    def render(self, elements):
        result = []

        for element in elements:
            if element["type"] == "heading":
                result.append(element["text"].upper())
            elif element["type"] == "paragraph":
                result.append(element["text"])
            elif element["type"] == "list":
                result.extend("- " + item for item in element["items"])

        return "\n".join(result)


class Markdown(Document):
    def render(self, elements):
        result = []

        for element in elements:
            if element["type"] == "heading":
                result.append("# " + element["text"])
            elif element["type"] == "paragraph":
                result.append(element["text"])
            elif element["type"] == "list":
                result.extend("- " + item for item in element["items"])

        return "\n\n".join(result)


class Html(Document):
    def render(self, elements):
        result = []

        for element in elements:
            if element["type"] == "heading":
                result.append(f"<h1>{element['text']}</h1>")
            elif element["type"] == "paragraph":
                result.append(f"<p>{element['text']}</p>")
            elif element["type"] == "list":
                items = "".join(
                    f"<li>{item}</li>" for item in element["items"]
                )
                result.append(f"<ul>{items}</ul>")

        return "\n".join(result)


elements = [
    {"type": "heading", "text": "Мій документ"},
    {"type": "paragraph", "text": "Це приклад документа."},
    {"type": "list", "items": ["Python", "Java", "C++"]}
]

documents = [PlainText(), Markdown(), Html()]

for document in documents:
    print("\n", type(document).__name__)
    print(document.render(elements))
