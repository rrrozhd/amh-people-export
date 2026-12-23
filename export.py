"""Return a CSV string with a name and team column for every person."""

import csv
import io


def export_people(rows):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["name", "team"])
    writer.writerows(rows)
    return out.getvalue()
