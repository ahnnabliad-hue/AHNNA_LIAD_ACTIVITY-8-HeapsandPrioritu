from typing import List, Tuple

from activity2_max_heap import MaxHeap


class PriorityScheduler:
    """Releases the highest priority job first.

    Jobs are stored in a max-heap as (priority, -arrival_number, name).
    The negative arrival number makes the earlier job win ties.
    """

    def __init__(self) -> None:
        self.queue = MaxHeap()
        self._arrivals = 0

    def add_job(self, name: str, priority: int) -> None:
        self.queue.insert((priority, -self._arrivals, name))
        self._arrivals += 1

    def release_next(self) -> Tuple[str, int]:
        """Release the highest priority job as (name, priority)."""
        priority, _, name = self.queue.extract()
        return name, priority

    def has_jobs(self) -> bool:
        return self.queue.size() > 0

    def run(self) -> List[str]:
        """Release every job, one per step, and return the release order."""
        order = []
        step = 1
        while self.has_jobs():
            name, priority = self.release_next()
            print(f"Step {step}: released {name} (priority {priority})")
            order.append(name)
            step += 1
        return order


if __name__ == "__main__":
    scheduler = PriorityScheduler()
    jobs = [
        ("Print report", 2),
        ("Backup database", 5),
        ("Send email", 1),
        ("Security patch", 9),
        ("Update antivirus", 5),
        ("Clean temp files", 1),
    ]
    for name, priority in jobs:
        scheduler.add_job(name, priority)

    order = scheduler.run()
    print("Release order:", order)
    assert order == ["Security patch", "Backup database", "Update antivirus",
                     "Print report", "Send email", "Clean temp files"]

    # Empty and single job
    assert PriorityScheduler().run() == []
    single = PriorityScheduler()
    single.add_job("Only job", 3)
    assert single.run() == ["Only job"]

    print("All scheduler tests passed.")