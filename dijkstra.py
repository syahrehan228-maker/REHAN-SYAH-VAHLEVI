"""
Algoritma Dijkstra - Jalur Terpendek Antar Kecamatan Kota Jambi
Mata Kuliah : Matematika Diskrit
Nama        : Rehan Syah Vahlevi
NIM         : F1E126073

Catatan: bobot (jarak dalam km) bersifat ilustratif untuk pembelajaran.
"""
import heapq

# Graf tak berarah berbobot: kecamatan = simpul, jalan penghubung = sisi (km)
SISI = [
    ("Pasar Jambi", "Pelayangan", 2),
    ("Pelayangan", "Danau Teluk", 3),
    ("Pasar Jambi", "Danau Sipin", 3),
    ("Danau Sipin", "Danau Teluk", 4),
    ("Danau Sipin", "Telanaipura", 4),
    ("Pasar Jambi", "Telanaipura", 5),
    ("Telanaipura", "Kota Baru", 6),
    ("Pasar Jambi", "Jambi Timur", 3),
    ("Pasar Jambi", "Jelutung", 3),
    ("Jambi Timur", "Jelutung", 4),
    ("Jelutung", "Paal Merah", 5),
    ("Jelutung", "Jambi Selatan", 6),
    ("Jambi Selatan", "Paal Merah", 4),
    ("Jambi Selatan", "Alam Barajo", 5),
    ("Paal Merah", "Alam Barajo", 6),
    ("Kota Baru", "Alam Barajo", 7),
    ("Kota Baru", "Paal Merah", 8),
]


def buat_graf(sisi):
    graf = {}
    for a, b, w in sisi:
        graf.setdefault(a, []).append((b, w))
        graf.setdefault(b, []).append((a, w))
    return graf


def dijkstra(graf, awal):
    """Mengembalikan (jarak, induk) terpendek dari simpul awal."""
    jarak = {v: float("inf") for v in graf}
    induk = {v: None for v in graf}
    jarak[awal] = 0
    pq = [(0, awal)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > jarak[u]:
            continue
        for v, w in graf[u]:
            if d + w < jarak[v]:        # relaksasi
                jarak[v] = d + w
                induk[v] = u
                heapq.heappush(pq, (jarak[v], v))
    return jarak, induk


def jalur(induk, tujuan):
    rute = []
    while tujuan is not None:
        rute.append(tujuan)
        tujuan = induk[tujuan]
    return " -> ".join(reversed(rute))


if __name__ == "__main__":
    graf = buat_graf(SISI)
    awal = "Pasar Jambi"
    jarak, induk = dijkstra(graf, awal)

    print(f"Jarak terpendek dari {awal}\n" + "-" * 60)
    for kec in sorted(jarak, key=jarak.get):
        if kec != awal:
            print(f"{kec:<15} {jarak[kec]:>3} km   {jalur(induk, kec)}")
