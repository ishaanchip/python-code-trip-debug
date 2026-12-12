"""A trip plan stored as a singly linked list of activities.

Positions given to and returned from the public methods are 1-based, matching
what the user types on the command line.
"""

MAX_STOPS = 5


class PlanError(Exception):
    """Raised when a change to the plan is not allowed."""


class Node:
    def __init__(self, activity, next_node=None):
        self.activity = activity
        self.next = next_node


class TripPlan:
    def __init__(self, max_stops=MAX_STOPS):
        self.head = None
        self.tail = None
        self.size = 0
        self.max_stops = max_stops

    # ----- reading -------------------------------------------------------

    def __len__(self):
        return self.size

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.activity
            node = node.next

    def __contains__(self, activity):
        return any(item.id == activity.id for item in self)

    def is_full(self):
        return self.size >= self.max_stops

    def is_empty(self):
        return self.size == 0

    def to_list(self):
        return list(self)

    def position_of(self, activity_id):
        """Return the 1-based position of an activity, or None if it is not in the plan."""
        for position, activity in enumerate(self, start=1):
            if activity.id == activity_id:
                return position
        return None

    def total_hours(self):
        return sum(activity.hours for activity in self)

    def total_cost(self):
        return sum(activity.cost for activity in self)

    # ----- changing ------------------------------------------------------

    def add(self, activity, position=None):
        """Add an activity at the end, or at a 1-based position."""
        if self.is_full():
            raise PlanError(f"Your plan already has {self.max_stops} stops. Remove one first.")
        if activity in self:
            raise PlanError(f"'{activity.name}' is already in your plan.")
        if position is None:
            position = self.size + 1
        self._check_position(position, allow_end=True)
        self._insert_node(Node(activity), position - 1)

    def remove(self, position):
        """Remove the stop at a 1-based position and return its activity."""
        self._check_position(position)
        return self._detach(position - 1).activity

    def move(self, from_position, to_position):
        """Move the stop at from_position so that it ends up at to_position."""
        self._check_position(from_position)
        self._check_position(to_position)
        if from_position == to_position:
            return
        node = self._detach(from_position - 1)
        self._insert_node(node, to_position - 1)

    def clear(self):
        self.head = None
        self.tail = None
        self.size = 0

    # ----- internals -----------------------------------------------------

    def _check_position(self, position, allow_end=False):
        last = self.size + 1 if allow_end else self.size
        if last == 0:
            raise PlanError("Your plan is empty.")
        if not 1 <= position <= last:
            raise PlanError(f"Position must be between 1 and {last}.")

    def _insert_node(self, node, index):
        """Link node in so that it sits at 0-based index."""
        if index == 0:
            node.next = self.head
            self.head = node
            if self.tail is None:
                self.tail = node
        elif index == self.size:
            node.next = None
            self.tail.next = node
            self.tail = node
        else:
            prev = self._node_at(index - 1)
            node.next = prev.next
            prev.next = node
        self.size += 1

    def _detach(self, index):
        """Unlink the node at 0-based index and return it."""
        if index == 0:
            node = self.head
            self.head = node.next
            if self.head is None:
                self.tail = None
        else:
            prev = self._node_at(index - 1)
            node = prev.next
            prev.next = node.next
        node.next = None
        self.size -= 1
        return node

    def _node_at(self, index):
        node = self.head
        for _ in range(index):
            node = node.next
        return node
