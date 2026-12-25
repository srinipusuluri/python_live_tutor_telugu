"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 119: Iterator ప్యాటర్న్

Iterator ఒక behavioral pattern. Items ఎలా store చేయబడ్డాయో బయటకు చూపించకుండా, వాటిని ఒక్కొక్కటిగా చూస్తుంది (visit చేస్తుంది).

Run చేయడానికి:  python 12F_10_iterator.py

ఆశించిన output (Expected output):
    Intro
    Outro
"""

class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def __iter__(self):                 # for loop దీన్ని పిలుస్తుంది
        for song in self.songs:
            yield song                  # ఒకసారికి ఒక song ఇస్తుంది

playlist = Playlist()
playlist.add("Intro")
playlist.add("Outro")
for song in playlist:
    print(song)
