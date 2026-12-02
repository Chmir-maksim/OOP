class Playlist:
    def __init__(self, songs=None):
        self.songs = songs if songs is not None else []

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index]

    def __contains__(self, song):
        return song in self.songs

    def __iter__(self):
        return iter(self.songs)

    def __bool__(self):
        return len(self.songs) > 0

    def __add__(self, other):
        return Playlist(self.songs + other.songs)

    def __iadd__(self, song):
        self.songs.append(song)
        return self

    def __str__(self):
        return ", ".join(self.songs)


playlist = Playlist(["Пісня 1", "Пісня 2"])

playlist += "Пісня 3"

print(len(playlist))
print(playlist[0])
print("Пісня 2" in playlist)

for song in playlist:
    print(song)

print(bool(playlist))
