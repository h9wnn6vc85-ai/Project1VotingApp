from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox

from voting import VotingSystem
from storage import CsvVoteStorage


class VotingWindow(QMainWindow):
    """Main window for the voting application."""

    def __init__(self) -> None:
        """Set up the voting application window."""
        super().__init__()
        uic.loadUi("voting_app.ui", self)

        self.voting_system = VotingSystem()
        self.storage = CsvVoteStorage()

        self.voteButton.clicked.connect(self.submit_vote)
        self.clearButton.clicked.connect(self.clear_form)

        self.load_saved_votes()
        self.update_results()

    # AI-assisted section
    def get_selected_candidate(self) -> str:
        """Return the selected candidate name."""
        if self.laurentRadioButton.isChecked():
            return "Laurent"
        if self.kwasiRadioButton.isChecked():
            return "Kwasi"
        if self.jessicaRadioButton.isChecked():
            return "Jessica"

        return ""

    # AI-assisted section
    def submit_vote(self) -> None:
        """Validate the input and submit a vote."""
        voter_id = self.voterIdInput.text().strip()
        candidate = self.get_selected_candidate()

        if voter_id == "":
            QMessageBox.warning(self, "Invalid Input", "Please enter a voter ID.")
            return

        if not voter_id.isdigit():
            QMessageBox.warning(
                self,
                "Invalid Input",
                "Voter ID must contain numbers only."
            )
            return

        if candidate == "":
            QMessageBox.warning(
                self,
                "Invalid Input",
                "Please choose a candidate."
            )
            return

        try:
            if self.storage.voter_exists(voter_id):
                QMessageBox.warning(
                    self,
                    "Already Voted",
                    "This voter ID has already voted."
                )
                return

            self.storage.save_vote(voter_id, candidate)
            self.voting_system.vote(candidate)

            self.update_results()
            self.clear_form()

            QMessageBox.information(
                self,
                "Vote Submitted",
                "Your vote was submitted successfully."
            )

        except (OSError, ValueError) as error:
            QMessageBox.critical(self, "Error", str(error))

    def update_results(self) -> None:
        """Display the current vote totals."""
        self.laurentResultLabel.setText(
            f"Laurent: {self.voting_system.get_votes('Laurent')}"
        )
        self.kwasiResultLabel.setText(
            f"Kwasi: {self.voting_system.get_votes('Kwasi')}"
        )
        self.jessicaResultLabel.setText(
            f"Jessica: {self.voting_system.get_votes('Jessica')}"
        )

    # AI-assisted section
    def clear_form(self) -> None:
        """Clear the voter ID and candidate selection."""
        self.voterIdInput.clear()

        buttons = [
            self.laurentRadioButton,
            self.kwasiRadioButton,
            self.jessicaRadioButton
        ]

        for button in buttons:
            button.setAutoExclusive(False)
            button.setChecked(False)
            button.setAutoExclusive(True)

    # AI-assisted section
    def load_saved_votes(self) -> None:
        """Load existing votes from the CSV file."""
        try:
            votes = self.storage.load_votes()

            for voter_id, candidate in votes:
                self.voting_system.vote(candidate)

        except (OSError, ValueError) as error:
            QMessageBox.critical(self, "Error", str(error))