from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.subject_event_kind import SubjectEventKind
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.issue import Issue
  from ..models.main_branch import MainBranch
  from ..models.pull_request import PullRequest





T = TypeVar("T", bound="SubjectEvent")



@_attrs_define
class SubjectEvent:
    """ The `data` of a `subject` event on the dashboard stream: one pull
    request, issue or main branch as GET /api/v1/dashboard lists it, or
    the news that it is no longer listed. A later event for the same
    subject replaces the earlier one. A subject is named by `kind`,
    `forge`, `repo` and `number` (a main branch by `branch` instead).

        Attributes:
            kind (SubjectEventKind):
            forge (str):
            repo (str): The repository, as `owner/repo`.
            removed (bool): True when the subject is no longer in the list this connection
                would get from GET /api/v1/dashboard, because it was closed,
                merged or deleted, or because it stopped matching `includeDrafts`
                or `includeHidden` or the user's settings. The data fields are
                then absent.
            number (int | Unset): The pull request or issue number. Absent for a main branch.
            branch (str | Unset): The branch name. Present for a main branch only.
            pull_request (PullRequest | Unset):
            issue (Issue | Unset):
            main_branch (MainBranch | Unset): One tracked repository and the CI status of its default branch.
     """

    kind: SubjectEventKind
    forge: str
    repo: str
    removed: bool
    number: int | Unset = UNSET
    branch: str | Unset = UNSET
    pull_request: PullRequest | Unset = UNSET
    issue: Issue | Unset = UNSET
    main_branch: MainBranch | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.issue import Issue # noqa: PLC0415
        from ..models.main_branch import MainBranch # noqa: PLC0415
        from ..models.pull_request import PullRequest # noqa: PLC0415
        kind = self.kind.value

        forge = self.forge

        repo = self.repo

        removed = self.removed

        number = self.number

        branch = self.branch

        pull_request: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pull_request, Unset):
            pull_request = self.pull_request.to_dict()

        issue: dict[str, Any] | Unset = UNSET
        if not isinstance(self.issue, Unset):
            issue = self.issue.to_dict()

        main_branch: dict[str, Any] | Unset = UNSET
        if not isinstance(self.main_branch, Unset):
            main_branch = self.main_branch.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "forge": forge,
            "repo": repo,
            "removed": removed,
        })
        if number is not UNSET:
            field_dict["number"] = number
        if branch is not UNSET:
            field_dict["branch"] = branch
        if pull_request is not UNSET:
            field_dict["pullRequest"] = pull_request
        if issue is not UNSET:
            field_dict["issue"] = issue
        if main_branch is not UNSET:
            field_dict["mainBranch"] = main_branch

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.issue import Issue # noqa: PLC0415
        from ..models.main_branch import MainBranch # noqa: PLC0415
        from ..models.pull_request import PullRequest # noqa: PLC0415
        d = dict(src_dict)
        kind = SubjectEventKind(d.pop("kind"))




        forge = d.pop("forge")

        repo = d.pop("repo")

        removed = d.pop("removed")

        number = d.pop("number", UNSET)

        branch = d.pop("branch", UNSET)

        _pull_request = d.pop("pullRequest", UNSET)
        pull_request: PullRequest | Unset
        if isinstance(_pull_request,  Unset):
            pull_request = UNSET
        else:
            pull_request = PullRequest.from_dict(_pull_request)




        _issue = d.pop("issue", UNSET)
        issue: Issue | Unset
        if isinstance(_issue,  Unset):
            issue = UNSET
        else:
            issue = Issue.from_dict(_issue)




        _main_branch = d.pop("mainBranch", UNSET)
        main_branch: MainBranch | Unset
        if isinstance(_main_branch,  Unset):
            main_branch = UNSET
        else:
            main_branch = MainBranch.from_dict(_main_branch)




        subject_event = cls(
            kind=kind,
            forge=forge,
            repo=repo,
            removed=removed,
            number=number,
            branch=branch,
            pull_request=pull_request,
            issue=issue,
            main_branch=main_branch,
        )


        subject_event.additional_properties = d
        return subject_event

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
