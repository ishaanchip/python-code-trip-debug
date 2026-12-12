import unittest

from trip_planner.cli import TripPlannerCLI


class CLITests(unittest.TestCase):
    def setUp(self):
        self.lines = []
        self.cli = TripPlannerCLI(out=self.lines.append)

    def run_commands(self, *commands):
        for command in commands:
            self.cli.handle(command)
        return "\n".join(self.lines)

    def test_add_and_show_plan(self):
        output = self.run_commands("add 3", "add 6", "plan")
        self.assertIn("1. [ 3] Walk through Central Park", output)
        self.assertIn("2. [ 6] Broadway show", output)

    def test_quit(self):
        self.assertFalse(self.cli.handle("quit"))

    def test_unknown_command(self):
        self.assertIn("Unknown command", self.run_commands("fly 1"))

    def test_bad_arguments(self):
        self.assertIn("whole numbers", self.run_commands("add pizza"))

    def test_unknown_activity(self):
        self.assertIn("No activity with id 42", self.run_commands("add 42"))

    def test_catalog_category_filter(self):
        output = self.run_commands("catalog food")
        self.assertIn("Smorgasburg", output)
        self.assertNotIn("Broadway", output)


if __name__ == "__main__":
    unittest.main()
