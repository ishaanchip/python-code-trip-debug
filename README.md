# NYC Trip Planner

A command-line app for planning a trip to New York City. Browse a catalog of
15 activities, then build your own plan of up to **5 stops**. You can add,
remove and reorder stops. Each plan is stored as a **singly linked list**,
where each stop points to the one after it.

Plain Python 3.10+, standard library only: nothing to install.

## Run it

```bash
python main.py
```

```
nyc> catalog food
  [ 8] The High Line & Chelsea Market (Chelsea) - Food, 2h, ~$20
  [11] Pizza crawl in Greenwich Village (Greenwich Village) - Food, 2h, ~$30
  [14] Smorgasburg food market (Williamsburg) - Food, 2h, ~$25
nyc> add 3
Added 'Walk through Central Park' as stop 1.
nyc> add 2
Added 'The Metropolitan Museum of Art' as stop 2.
nyc> move 2 1
Moved stop 2 to position 1.
nyc> plan
Your NYC trip (2/5 stops):
  1. [ 2] The Metropolitan Museum of Art (Upper East Side) - Museum, 3h, ~$30
  2. [ 3] Walk through Central Park (Central Park) - Outdoors, 2h, free
Total: about 5 hours, ~$30 per person
```

## Commands

| Command | What it does |
| --- | --- |
| `catalog [category]` | List all 15 activities, or one category (`*` marks ones in your plan) |
| `categories` | List the categories: Landmark, Museum, Outdoors, Views, Entertainment, Food |
| `info <id>` | Show one activity, and where it sits in your plan |
| `plan` | Show your plan in order, with total hours and cost |
| `add <id> [position]` | Add an activity to the end, or insert it at a position |
| `remove <position>` | Remove the stop at a position |
| `move <from> <to>` | Move a stop to a new position |
| `clear` | Empty your plan |
| `help` | Show the commands |
| `quit` | Leave (`exit`, `q` and Ctrl-D also work) |

Positions start at 1. A plan can't hold the same activity twice or more than
5 stops.

## Project layout

```
main.py                   Entry point: python main.py
trip_planner/
  activities.py           Activity dataclass and the 15-activity CATALOG
  plan.py                 TripPlan: the linked list (Node, head, tail, size)
  cli.py                  TripPlannerCLI: parses commands, prints results
tests/
  test_plan.py            Tests for the linked list
  test_cli.py             Tests for the command line
```

### How the linked list works

`TripPlan` keeps a `head` (first stop), a `tail` (last stop) and a `size`.
Every change goes through two private helpers:

- `_insert_node(node, index)` links a node in at a 0-based index. Appending
  uses `tail` so it doesn't walk the list.
- `_detach(index)` unlinks the node at an index and returns it.

`add` uses `_insert_node`, `remove` uses `_detach`, and `move` detaches a node
and inserts the same node somewhere else. Whenever you change these helpers,
`head`, `tail` and `size` must still describe the list correctly.

## Tests

```bash
python -m unittest
```
