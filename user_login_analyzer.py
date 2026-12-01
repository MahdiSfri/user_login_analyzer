"""User Login Analyzer | Python 3.10+ | Standard library only."""

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta

TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"
FREQUENT_LOGIN_THRESHOLD = 3


@dataclass(frozen=True)
class LoginEvent:
    username: str
    timestamp: datetime

    @classmethod
    def parse(cls, raw: str) -> "LoginEvent":
        """Convert a comma-separated input line into a validated event."""
        username, separator, timestamp = raw.partition(",")
        username = username.strip()
        if not separator or not username:
            raise ValueError("Expected: username, YYYY-MM-DD HH:MM:SS")
        try:
            login_time = datetime.strptime(timestamp.strip(), TIMESTAMP_FORMAT)
        except ValueError as exc:
            raise ValueError("Invalid date/time. Use YYYY-MM-DD HH:MM:SS.") from exc
        return cls(username, login_time)


class LoginAnalyzer:
    """Group login events and calculate per-user statistics."""

    def __init__(self) -> None:
        self._logins: dict[str, list[datetime]] = defaultdict(list)

    def add(self, event: LoginEvent) -> None:
        self._logins[event.username].append(event.timestamp)

    @property
    def total_logins(self) -> int:
        return sum(len(times) for times in self._logins.values())

    @property
    def unique_users(self) -> int:
        return len(self._logins)

    def login_counts(self) -> dict[str, int]:
        return {
            name: len(times)
            for name, times in sorted(self._logins.items())
        }

    def single_login_users(self) -> list[str]:
        return [name for name, count in self.login_counts().items() if count == 1]

    def frequent_users(self) -> list[str]:
        return [
            name for name, count in self.login_counts().items()
            if count > FREQUENT_LOGIN_THRESHOLD
        ]

    def login_intervals(self, username: str) -> list[timedelta]:
        times = sorted(self._logins.get(username, []))
        return [later - earlier for earlier, later in zip(times, times[1:])]


def print_report(analyzer: LoginAnalyzer) -> None:
    """Display an aggregated report without modifying stored events."""
    print("\n" + "=" * 58)
    print("                    LOGIN ANALYTICS")
    print("=" * 58)
    print(f"Total logins : {analyzer.total_logins}")
    print(f"Unique users : {analyzer.unique_users}")

    if not analyzer.total_logins:
        print("\nNo login events were recorded.")
        return

    print("\n[01] LOGIN COUNTS")
    print(f"{'Username':<38} {'Logins':>8}")
    print("-" * 48)
    for name, count in analyzer.login_counts().items():
        print(f"{name:<38} {count:>8}")

    print("\n[02] SINGLE-LOGIN USERS")
    users = analyzer.single_login_users()
    print(", ".join(users) if users else "None")

    print(f"\n[03] USERS WITH MORE THAN {FREQUENT_LOGIN_THRESHOLD} LOGINS")
    users = analyzer.frequent_users()
    print(", ".join(users) if users else "None")

    print("\n[04] CONSECUTIVE LOGIN INTERVALS")
    if not users:
        print("No frequent users to analyze.")
    for name in users:
        print(f"\n{name}:")
        for index, interval in enumerate(analyzer.login_intervals(name), start=1):
            print(f"  Login {index} -> {index + 1}: {interval}")
    print("=" * 58)


def main() -> None:
    analyzer = LoginAnalyzer()
    print("=" * 58)
    print("              USER LOGIN ANALYZER  |  v1.0")
    print("=" * 58)
    print("Enter one login per line, using the following format:")
    print("  ali, 2026-11-20 08:00:00")
    print("Type 'done' or press Enter on an empty line to view the report.\n")

    while True:
        try:
            raw = input(f"Login #{analyzer.total_logins + 1}: ").strip()
        except EOFError:
            break
        except KeyboardInterrupt:
            print("\nInput stopped. Showing recorded events.")
            break
        if not raw or raw.lower() == "done":
            break
        try:
            analyzer.add(LoginEvent.parse(raw))
        except ValueError as exc:
            print(f"  [!] {exc}")
            continue
        print("  [+] Login recorded.")

    print_report(analyzer)


if __name__ == "__main__":
    main()
