import csv
import os


def baca_data(nama_file):
    if not os.path.exists(nama_file):
        return []

    with open(nama_file, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def simpan_data(nama_file, data, fieldnames):
    os.makedirs(os.path.dirname(nama_file), exist_ok=True)

    with open(nama_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
