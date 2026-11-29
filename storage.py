import csv
import os


class VoteStorage:
    """Base class for storing voting information."""

    def save_vote(self, voter_id: str, candidate: str) -> None:
        """Save one vote."""
        raise NotImplementedError

    def load_votes(self) -> list[tuple[str, str]]:
        """Return all saved votes."""
        raise NotImplementedError

    def voter_exists(self, voter_id: str) -> bool:
        """Check if a voter already voted."""
        raise NotImplementedError


class CsvVoteStorage(VoteStorage):
    """Stores voting information in a CSV file."""

    def __init__(self, file_name: str = "votes.csv") -> None:
        """Create CSV storage with a file name."""
        self.__file_name = file_name

    # AI-assisted section
    def save_vote(self, voter_id: str, candidate: str) -> None:
        """Save a voter ID and candidate to the CSV file."""
        new_file = (
            not os.path.exists(self.__file_name)
            or os.path.getsize(self.__file_name) == 0
        )

        with open(
            self.__file_name,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.writer(file)

            if new_file:
                writer.writerow(["Voter ID", "Candidate"])

            writer.writerow([voter_id, candidate])

    # AI-assisted section
    def load_votes(self) -> list[tuple[str, str]]:
        """Load all votes from the CSV file."""
        votes = []

        if not os.path.exists(self.__file_name):
            return votes

        with open(
            self.__file_name,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:
            reader = csv.DictReader(file)

            for row in reader:
                votes.append((row["Voter ID"], row["Candidate"]))

        return votes

    # AI-assisted section
    def voter_exists(self, voter_id: str) -> bool:
        """Return True if the voter ID already exists."""
        votes = self.load_votes()

        for saved_voter_id, candidate in votes:
            if saved_voter_id == voter_id:
                return True

        return False