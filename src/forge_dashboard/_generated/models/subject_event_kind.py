from enum import StrEnum

class SubjectEventKind(StrEnum):
    ISSUE = "issue"
    MAINBRANCH = "mainBranch"
    PULLREQUEST = "pullRequest"

    def __str__(self) -> str:
        return str(self.value)
