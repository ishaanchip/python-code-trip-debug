import unittest

from trip_planner.activities import CATALOG, get_activity
from trip_planner.plan import PlanError, TripPlan


def ids(plan):
    return [activity.id for activity in plan]


def plan_with(*activity_ids):
    plan = TripPlan()
    for activity_id in activity_ids:
        plan.add(get_activity(activity_id))
    return plan


class CatalogTests(unittest.TestCase):
    def test_catalog_has_fifteen_unique_activities(self):
        self.assertEqual(len(CATALOG), 15)
        self.assertEqual(len({a.id for a in CATALOG}), 15)

    def test_unknown_id_raises(self):
        with self.assertRaises(KeyError):
            get_activity(99)


class AddTests(unittest.TestCase):
    def test_add_appends_in_order(self):
        self.assertEqual(ids(plan_with(3, 1, 7)), [3, 1, 7])

    def test_add_at_position(self):
        plan = plan_with(1, 2, 3)
        plan.add(get_activity(9), 1)
        plan.add(get_activity(8), 3)
        self.assertEqual(ids(plan), [9, 1, 8, 2, 3])

    def test_plan_holds_at_most_five(self):
        plan = plan_with(1, 2, 3, 4, 5)
        with self.assertRaises(PlanError):
            plan.add(get_activity(6))
        self.assertEqual(len(plan), 5)

    def test_no_duplicates(self):
        plan = plan_with(1)
        with self.assertRaises(PlanError):
            plan.add(get_activity(1))

    def test_bad_position(self):
        plan = plan_with(1)
        with self.assertRaises(PlanError):
            plan.add(get_activity(2), 5)


class RemoveTests(unittest.TestCase):
    def test_remove_first_middle_last(self):
        plan = plan_with(1, 2, 3, 4)
        self.assertEqual(plan.remove(1).id, 1)
        self.assertEqual(plan.remove(2).id, 3)
        self.assertEqual(plan.remove(2).id, 4)
        self.assertEqual(ids(plan), [2])

    def test_remove_only_stop_then_add(self):
        plan = plan_with(1)
        plan.remove(1)
        self.assertTrue(plan.is_empty())
        plan.add(get_activity(2))
        self.assertEqual(ids(plan), [2])

    def test_remove_last_stop_then_add(self):
        plan = plan_with(1, 2, 3)
        plan.remove(3)
        plan.add(get_activity(4))
        self.assertEqual(ids(plan), [1, 2, 4])
        self.assertEqual(len(plan), 3)

    def test_remove_from_empty_plan(self):
        with self.assertRaises(PlanError):
            TripPlan().remove(1)


class MoveTests(unittest.TestCase):
    def test_move_forward_and_back(self):
        plan = plan_with(1, 2, 3, 4, 5)
        plan.move(1, 4)
        self.assertEqual(ids(plan), [2, 3, 4, 1, 5])
        plan.move(5, 1)
        self.assertEqual(ids(plan), [5, 2, 3, 4, 1])

    def test_move_to_end_then_add(self):
        plan = plan_with(1, 2, 3)
        plan.move(1, 3)
        plan.add(get_activity(4))
        self.assertEqual(ids(plan), [2, 3, 1, 4])

    def test_move_out_of_range(self):
        plan = plan_with(1, 2)
        with self.assertRaises(PlanError):
            plan.move(1, 3)


class TotalsTests(unittest.TestCase):
    def test_totals(self):
        plan = plan_with(3, 6)  # Central Park (2h, free) + Broadway (3h, $150)
        self.assertEqual(plan.total_hours(), 5)
        self.assertEqual(plan.total_cost(), 150)


if __name__ == "__main__":
    unittest.main()
