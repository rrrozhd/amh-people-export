"""Return a CSV string with a name and team column for every person."""


def export_people(rows):
    return "name,team\n" + "".join(f"{name},{team}\n" for name, team in rows)
