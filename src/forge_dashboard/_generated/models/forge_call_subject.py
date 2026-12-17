from enum import StrEnum

class ForgeCallSubject(StrEnum):
    AUTO_MERGE = "auto_merge"
    CANCEL_AUTO_MERGE = "cancel_auto_merge"
    CANCEL_RENOVATE_REBASE = "cancel_renovate_rebase"
    CANCEL_RUN = "cancel_run"
    CLOSE = "close"
    DEPENDABOT = "dependabot"
    IMAGE = "image"
    LIST_CHECKS = "list_checks"
    MERGE = "merge"
    REFRESH = "refresh"
    RENOVATE_REBASE = "renovate_rebase"
    REOPEN = "reopen"
    RERUN_BRANCH_CHECKS = "rerun_branch_checks"
    RERUN_CHECKS = "rerun_checks"
    RETARGET = "retarget"
    TOKEN_REFRESH = "token_refresh"
    UPDATE_BRANCH = "update_branch"

    def __str__(self) -> str:
        return str(self.value)
