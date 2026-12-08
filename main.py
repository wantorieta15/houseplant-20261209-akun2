"""Your Houseplant's One-Line Review of You — entry program (Akun 2).

The houseplant files a formal complaint with HR: 41 days without
water, zero sunlight, and a single apology leaf as compensation.
Its demand is modest — a transfer to the neighbor's windowsill,
where the light is better and the watering schedule exists.
"""

import os


class NeglectRecord:
    """The plant's HR file: days dry, light received, apologies."""

    def __init__(self, days_without_water, sunlight_hours, apology_leaves):
        self.days_without_water = days_without_water
        self.sunlight_hours = sunlight_hours
        self.apology_leaves = apology_leaves

    def is_neglect(self):
        """Neglect means a long drought with no light at all."""
        return self.days_without_water >= 30 and self.sunlight_hours == 0

    def complaint_summary(self):
        """One clause per grievance, in HR-filing order."""
        parts = [
            "%d days without water" % self.days_without_water,
            "zero sunlight",
            "one apology leaf" if self.apology_leaves == 1
            else "%d apology leaves" % self.apology_leaves,
        ]
        return ", ".join(parts)


class TransferRequest:
    """The plant's formal request: a sunnier windowsill elsewhere."""

    DESTINATION = "the neighbor's windowsill"

    def __init__(self, record):
        self.record = record

    def text(self):
        """Compose the single-line complaint and transfer request."""
        header = "Formal complaint to HR:"
        grievances = self.record.complaint_summary()
        demand = "Requesting immediate transfer to %s." % self.DESTINATION
        return " ".join([header, grievances + ".", demand])


def main():
    record = NeglectRecord(41, 0, 1)
    request = TransferRequest(record)
    entry = request.text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
