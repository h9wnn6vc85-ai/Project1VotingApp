class Candidate:
    """Represents a candidate in the voting system."""

    def __init__(self, name: str) -> None:
        """Create a candidate with zero votes."""
        self.__name = name
        self.__votes = 0

    def get_name(self) -> str:
        """Return the candidate name."""
        return self.__name

    def get_votes(self) -> int:
        """Return the candidate vote total."""
        return self.__votes

    def add_vote(self) -> None:
        """Add one vote to the candidate."""
        self.__votes += 1


class VotingSystem:
    """Manages candidates and voting."""

    def __init__(self) -> None:
        """Create the voting system with three candidates."""
        self.__candidates = {
            "Laurent": Candidate("Laurent"),
            "Kwasi": Candidate("Kwasi"),
            "Jessica": Candidate("Jessica")
        }

    # AI-assisted section
    def vote(self, candidate_name: str) -> None:
        """Add a vote to the selected candidate."""
        if candidate_name not in self.__candidates:
            raise ValueError("Invalid candidate.")

        self.__candidates[candidate_name].add_vote()

    # AI-assisted section
    def get_votes(self, candidate_name: str) -> int:
        """Return the number of votes for a candidate."""
        if candidate_name not in self.__candidates:
            raise ValueError("Invalid candidate.")

        return self.__candidates[candidate_name].get_votes()