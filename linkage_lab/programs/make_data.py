"""Make the lab's tables. Every person here is made up; the same seed always gives the same tables.

    release.csv     what a town wants to publish about its staff support program: no names, one row per person
    runners.csv     the results page of the staff fun run: names, for anyone to read
    answer_key.csv  who each record really is. Only we have this, because we made the data. An attacker does not.
"""
import argparse
import csv
import random

STAFF, IN_PROGRAM, IN_RUN = 500, 150, 200
ZIPS = ["51702", "51704", "51705", "51708", "51711", "51713", "51716", "51719"]
TEAMS = ["Library", "Parks", "Transit", "Water"]
TOPICS = ["Alcohol", "Burnout", "Debt", "Divorce", "Grief", "Sleep"]
FIRST = """Alma Amos Anya Basil Bea Boyd Carmen Cyrus Dara Desmond Edie Emeka Esther Felix Fiona Gita Hank Hazel Hugo
Ines Ivan Jonah June Kofi Lars Leona Luis Mabel Marta Milo Nadia Nell Omar Opal Otis Petra Priya Quinn Ravi Rhoda
Rosa Silas Talia Theo Uma Vera Victor Wanda Yusuf Zora""".split()
LAST = """Abelwick Birchmoor Calderby Dunmarrow Elverstow Fennimoor Garrowby Hollinscoe Inglethwait Jessamore Kettlebrand
Larkfold Merrowick Netherlow Orchardley Pellowmere Quillfeather Ravensholt Sedgewater Thistlewood Underbrook Vantry
Wexmoor Yarrowgate Zellwick""".split()


def make(seed):
    rng = random.Random(seed)
    names = rng.sample([f"{a} {b}" for a in FIRST for b in LAST], STAFF)
    staff = [{"name": n, "age": rng.randint(22, 66), "zip": rng.choice(ZIPS), "team": rng.choice(TEAMS)} for n in names]
    release, key = [], []
    for number, person in enumerate(rng.sample(staff, IN_PROGRAM), start=1):
        topic, sessions = rng.choice(TOPICS), rng.randint(1, 9)
        # Planted on purpose: the bus depot sent its staff of 50 and over to the program about sleep.
        if person["team"] == "Transit" and person["age"] >= 50:
            topic = "Sleep"
        release.append({"record": number, "age": person["age"], "zip": person["zip"], "team": person["team"],
                        "topic": topic, "sessions": sessions})
        key.append({"record": number, "name": person["name"]})
    runners = [{**p, "minutes": rng.randint(21, 48)} for p in rng.sample(staff, IN_RUN)]
    runners.sort(key=lambda p: (p["minutes"], p["name"]))
    return {"release.csv": release, "runners.csv": runners, "answer_key.csv": key}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=1)
    for name, rows in make(parser.parse_args().seed).items():
        with open(name, "w", newline="") as file:
            writer = csv.DictWriter(file, rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
