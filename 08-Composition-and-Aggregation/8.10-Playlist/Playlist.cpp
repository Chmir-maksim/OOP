import copy


class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __repr__(self):
        return f"{self.title} — {self.artist}"


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def shallow_copy(self):
        return copy.copy(self)

    def deep_copy(self):
        return copy.deepcopy(self)


playlist = Playlist("Мій плейлист")

playlist.add(Song("Пісня 1", "Виконавець 1"))
playlist.add(Song("Пісня 2", "Виконавець 2"))

# Поверхнева копія
shallow = playlist.shallow_copy()

shallow.songs[0].title = "Змінена назва"

print("Оригінал після shallow_copy:")
print(playlist.songs[0].title)

# Глибока копія
deep = playlist.deep_copy()

deep.songs[1].title = "Інша назва"

print("\nОригінал після deep_copy:")
print(playlist.songs[1].title)

print("Глибока копія:")
print(deep.songs[1].title)
