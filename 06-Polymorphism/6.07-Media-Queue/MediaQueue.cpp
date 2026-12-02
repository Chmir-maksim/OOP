class Media:
    def play(self):
        raise NotImplementedError

    def duration(self):
        raise NotImplementedError


class Song(Media):
    def __init__(self, name, minutes):
        self.name = name
        self.minutes = minutes

    def play(self):
        return f"Грає пісня: {self.name}"

    def duration(self):
        return self.minutes


class Podcast(Media):
    def __init__(self, name, minutes):
        self.name = name
        self.minutes = minutes

    def play(self):
        return f"Відтворюється подкаст: {self.name}"

    def duration(self):
        return self.minutes


class Video(Media):
    def __init__(self, name, minutes):
        self.name = name
        self.minutes = minutes

    def play(self):
        return f"Відтворюється відео: {self.name}"

    def duration(self):
        return self.minutes


class MediaQueue:
    def __init__(self):
        self.items = []

    def add(self, media):
        self.items.append(media)

    def total_duration(self):
        return sum(item.duration() for item in self.items)

    def play_all(self):
        return [item.play() for item in self.items]


queue = MediaQueue()

queue.add(Song("Моя пісня", 4))
queue.add(Podcast("Технології", 30))
queue.add(Video("Навчальне відео", 15))

print("Загальна тривалість:", queue.total_duration(), "хвилин")

for item in queue.play_all():
    print(item)
