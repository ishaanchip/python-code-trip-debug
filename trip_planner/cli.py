"""Interactive command-line interface for building a NYC trip plan."""

from .activities import CATALOG, categories, get_activity
from .plan import MAX_STOPS, PlanError, TripPlan

HELP = f"""Commands:
  catalog [category]   List all {len(CATALOG)} activities, or only one category
  categories           List the activity categories
  info <id>            Show details for one activity
  plan                 Show your trip plan, in order
  add <id> [position]  Add an activity to the end of your plan, or at a position
  remove <position>    Remove the stop at a position
  move <from> <to>     Move a stop to a new position
  clear                Remove every stop from your plan
  help                 Show this help
  quit                 Leave the planner

You can plan up to {MAX_STOPS} stops. Positions start at 1."""


class TripPlannerCLI:
    def __init__(self, plan=None, out=print):
        self.plan = plan if plan is not None else TripPlan()
        self.out = out
        self.commands = {
            "catalog": self.do_catalog,
            "categories": self.do_categories,
            "info": self.do_info,
            "plan": self.do_plan,
            "add": self.do_add,
            "remove": self.do_remove,
            "move": self.do_move,
            "clear": self.do_clear,
            "help": self.do_help,
        }

    def handle(self, line):
        """Run one command. Return False when the user wants to quit."""
        words = line.strip().split()
        if not words:
            return True
        command, args = words[0].lower(), words[1:]
        if command in ("quit", "exit", "q"):
            return False
        action = self.commands.get(command)
        if action is None:
            self.out(f"Unknown command '{command}'. Type 'help' to see the commands.")
            return True
        try:
            action(args)
        except PlanError as error:
            self.out(f"Can't do that: {error}")
        except KeyError as error:
            self.out(error.args[0])
        except ValueError:
            self.out(f"'{command}' needs whole numbers. Type 'help' for usage.")
        return True

    # ----- commands ------------------------------------------------------

    def do_catalog(self, args):
        wanted = " ".join(args).lower()
        shown = [a for a in CATALOG if not wanted or a.category.lower() == wanted]
        if not shown:
            self.out(f"No category called '{wanted}'. Try: {', '.join(categories())}")
            return
        for activity in shown:
            marker = "*" if activity in self.plan else " "
            self.out(f"{marker} {activity.summary()}")
        self.out("(* = already in your plan)")

    def do_categories(self, args):
        self.out(", ".join(categories()))

    def do_info(self, args):
        activity = get_activity(self._ints(args, 1)[0])
        self.out(activity.summary())
        position = self.plan.position_of(activity.id)
        if position:
            self.out(f"It is stop {position} in your plan.")

    def do_plan(self, args):
        if self.plan.is_empty():
            self.out("Your plan is empty. Use 'catalog' to browse and 'add <id>' to start.")
            return
        self.out(f"Your NYC trip ({len(self.plan)}/{self.plan.max_stops} stops):")
        for position, activity in enumerate(self.plan, start=1):
            self.out(f"  {position}. {activity.summary()}")
        self.out(f"Total: about {self.plan.total_hours():g} hours, ~${self.plan.total_cost()} per person")

    def do_add(self, args):
        numbers = self._ints(args, 1, 2)
        activity = get_activity(numbers[0])
        position = numbers[1] if len(numbers) == 2 else None
        self.plan.add(activity, position)
        where = position if position is not None else len(self.plan)
        self.out(f"Added '{activity.name}' as stop {where}.")

    def do_remove(self, args):
        activity = self.plan.remove(self._ints(args, 1)[0])
        self.out(f"Removed '{activity.name}'.")

    def do_move(self, args):
        from_position, to_position = self._ints(args, 2)
        self.plan.move(from_position, to_position)
        self.out(f"Moved stop {from_position} to position {to_position}.")

    def do_clear(self, args):
        self.plan.clear()
        self.out("Your plan is now empty.")

    def do_help(self, args):
        self.out(HELP)

    # ----- helpers -------------------------------------------------------

    @staticmethod
    def _ints(args, minimum, maximum=None):
        maximum = minimum if maximum is None else maximum
        if not minimum <= len(args) <= maximum:
            raise ValueError
        return [int(arg) for arg in args]


def main():
    cli = TripPlannerCLI()
    print("Welcome to the NYC trip planner! Pick up to "
          f"{MAX_STOPS} of {len(CATALOG)} activities. Type 'help' for commands.")
    while True:
        try:
            line = input("nyc> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not cli.handle(line):
            break
    print("Enjoy New York!")
