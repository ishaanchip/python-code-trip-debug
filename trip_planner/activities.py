"""The catalog of New York City activities a traveller can choose from."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Activity:
    id: int
    name: str
    neighborhood: str
    category: str
    hours: float
    cost: int  # estimated cost per person, in US dollars

    def summary(self):
        price = "free" if self.cost == 0 else f"~${self.cost}"
        return (f"[{self.id:>2}] {self.name} ({self.neighborhood}) - "
                f"{self.category}, {self.hours:g}h, {price}")


CATALOG = [
    Activity(1, "Statue of Liberty & Ellis Island", "Lower Manhattan", "Landmark", 4, 25),
    Activity(2, "The Metropolitan Museum of Art", "Upper East Side", "Museum", 3, 30),
    Activity(3, "Walk through Central Park", "Central Park", "Outdoors", 2, 0),
    Activity(4, "Top of the Rock observation deck", "Midtown", "Views", 1.5, 40),
    Activity(5, "Brooklyn Bridge walk & DUMBO", "Brooklyn", "Outdoors", 2, 0),
    Activity(6, "Broadway show", "Theater District", "Entertainment", 3, 150),
    Activity(7, "9/11 Memorial & Museum", "Lower Manhattan", "Museum", 2.5, 33),
    Activity(8, "The High Line & Chelsea Market", "Chelsea", "Food", 2, 20),
    Activity(9, "American Museum of Natural History", "Upper West Side", "Museum", 3, 28),
    Activity(10, "Times Square at night", "Midtown", "Landmark", 1, 0),
    Activity(11, "Pizza crawl in Greenwich Village", "Greenwich Village", "Food", 2, 30),
    Activity(12, "Staten Island Ferry ride", "Lower Manhattan", "Views", 1, 0),
    Activity(13, "Yankees game", "The Bronx", "Entertainment", 3.5, 60),
    Activity(14, "Smorgasburg food market", "Williamsburg", "Food", 2, 25),
    Activity(15, "Museum of Modern Art (MoMA)", "Midtown", "Museum", 2.5, 30),
]

_BY_ID = {activity.id: activity for activity in CATALOG}


def get_activity(activity_id):
    """Return the activity with this id, or raise KeyError."""
    if activity_id not in _BY_ID:
        raise KeyError(f"No activity with id {activity_id}. Use 'catalog' to see ids 1-{len(CATALOG)}.")
    return _BY_ID[activity_id]


def categories():
    """Return the distinct categories, in catalog order."""
    seen = []
    for activity in CATALOG:
        if activity.category not in seen:
            seen.append(activity.category)
    return seen
