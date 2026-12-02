class File:
    def __init__(self, name, size):
        self.name = name
        self.size = size

    def total_size(self):
        return self.size

    def count_files(self):
        return 1

    def find(self, name, path=""):
        current_path = f"{path}/{self.name}" if path else self.name

        if self.name == name:
            return current_path

        return None


class Folder:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, item):
        self.children.append(item)

    def total_size(self):
        return sum(item.total_size() for item in self.children)

    def count_files(self):
        return sum(item.count_files() for item in self.children)

    def find(self, name, path=""):
        current_path = f"{path}/{self.name}" if path else self.name

        if self.name == name:
            return current_path

        for item in self.children:
            result = item.find(name, current_path)

            if result is not None:
                return result

        return None


root = Folder("root")

documents = Folder("documents")
images = Folder("images")

root.add(documents)
root.add(images)

documents.add(File("report.txt", 100))
documents.add(File("notes.txt", 50))

images.add(File("photo.png", 500))

print("Загальний розмір:", root.total_size(), "KB")
print("Кількість файлів:", root.count_files())

print("Пошук report.txt:", root.find("report.txt"))
print("Пошук photo.png:", root.find("photo.png"))
print("Пошук video.mp4:", root.find("video.mp4"))
