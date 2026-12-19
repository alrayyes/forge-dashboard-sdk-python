from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.issue_details_kind import IssueDetailsKind
from ..models.issue_details_state import IssueDetailsState
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.details_body import DetailsBody
  from ..models.details_comment import DetailsComment
  from ..models.details_stale import DetailsStale
  from ..models.issue_pull_request import IssuePullRequest
  from ..models.item_reference import ItemReference





T = TypeVar("T", bound="IssueDetails")



@_attrs_define
class IssueDetails:
    """ What the issue dialog shows.

        Attributes:
            kind (IssueDetailsKind): What the number turned out to be. A forge shares one number space
                between issues and pull requests, so a bare number in a description
                can name either, and this endpoint answers for both. The
                client decides which dialog to open; a pull request's `state` is
                `closed` once it is merged as well as when it is closed unmerged.
            state (IssueDetailsState): Whether the forge has the issue open or closed right now. The
                dialog draws its status from this, so an issue closed or reopened
                while the dialog is open shows the change.
            close_reason_supported (bool): Whether closing this issue can record a `reason` (`completed` or
                `not_planned`, see `POST /api/v1/issues/close`). False when the
                forge has no such thing, and always false when `kind` is
                `pullRequest`.
            description (DetailsBody): A pull request's description, or the release notes of a release pull request.
            comments (list[DetailsComment]): The conversation, oldest first, at most the first 50.
            comment_count (int): How many comments the forge has on the issue.
            comments_truncated (bool): True when `commentCount` is more than the comments returned.
            references (list[ItemReference]): The items related to this one, incoming first and then outgoing.
                An empty array means nothing is related. A closed or merged item
                has them as well as an open one: the board's own pills list open
                pull requests only.

                The `incoming` entries are the items that refer to this one, as
                the forge's own timeline records them, newest first, at most the
                first 50.

                The `outgoing` entries are the items this one's own title and
                description refer to, in the order the text names them (closing
                ones first, then references, then mentions), at most 20. The
                forge records only what refers to an item, so the text is read
                the way the board reads a pull request's and each named item is
                looked up for its title and state. An item that can't be read
                (missing, no access) is left out, and a lookup that fails leaves
                the outgoing entries out without failing the read. A closing
                keyword counts as `closes` only in a pull request, and the base
                branch isn't checked; in an issue it is a `mentions`.
            read_at (datetime.datetime | Unset): When the forge was last read for this content. On a `stale` answer
                this is the earlier read being shown, not now.
            stale (DetailsStale | Unset): Set on a details answer when the forge couldn't be read just now and
                the content is the last read, kept from before. The same for every
                forge. A client shows the content with a "may be out of date" notice
                built from this, and drops the notice when a later read succeeds.
            current (bool | Unset): Set only on a `cached=true` answer, when the server can vouch that
                nothing shown has changed since the read: no comment, review, label,
                edit or state delivery named this item since the read began or in
                the few seconds before it, the read is under a minute old (a
                reaction sends no event) and the repository's webhook sends those
                events: the last refresh found it, switched on and subscribed to
                them, when the read began and since. A hook since seen broken, or
                created or repaired by the dashboard, withdraws earlier reads. A
                client may then skip the live read. Absent means read live. Always
                absent on Forgejo and after a restart.
            partial (bool | Unset): Set only on a `cached=true` answer that nothing was read for, built
                from the description a GitHub webhook delivery stated. The
                description (and the state of an issue) are the forge's own words as
                of that delivery. Comments, reactions, references and the review
                comment count were not read, so the lists are empty and the counts
                are zero, and that is not a claim about the forge. `current` is
                never set with it: the client reads live for the rest. Absent on any
                answer from a read, and where no delivery was held (after a restart,
                or on a forge that sends no such events). Also absent when the
                comments were served from the ones held from deliveries. Their ids
                and count were proven against full reads, their text and author come
                from the deliveries, and the reactions, references and review
                comment count are left for the live read. `partial` absent does not
                mean a full read was made: read `current` to tell.
            pull_request (IssuePullRequest | Unset): Present only when `kind` is `pullRequest`: what the header of a pull
                request needs when the board has no row for it, because it is closed,
                merged or in a repository the board doesn't track. The dialog words it.
     """

    kind: IssueDetailsKind
    state: IssueDetailsState
    close_reason_supported: bool
    description: DetailsBody
    comments: list[DetailsComment]
    comment_count: int
    comments_truncated: bool
    references: list[ItemReference]
    read_at: datetime.datetime | Unset = UNSET
    stale: DetailsStale | Unset = UNSET
    current: bool | Unset = UNSET
    partial: bool | Unset = UNSET
    pull_request: IssuePullRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.details_body import DetailsBody # noqa: PLC0415
        from ..models.details_comment import DetailsComment # noqa: PLC0415
        from ..models.details_stale import DetailsStale # noqa: PLC0415
        from ..models.issue_pull_request import IssuePullRequest # noqa: PLC0415
        from ..models.item_reference import ItemReference # noqa: PLC0415
        kind = self.kind.value

        state = self.state.value

        close_reason_supported = self.close_reason_supported

        description = self.description.to_dict()

        comments = []
        for comments_item_data in self.comments:
            comments_item = comments_item_data.to_dict()
            comments.append(comments_item)



        comment_count = self.comment_count

        comments_truncated = self.comments_truncated

        references = []
        for references_item_data in self.references:
            references_item = references_item_data.to_dict()
            references.append(references_item)



        read_at: str | Unset = UNSET
        if not isinstance(self.read_at, Unset):
            read_at = self.read_at.isoformat()

        stale: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stale, Unset):
            stale = self.stale.to_dict()

        current = self.current

        partial = self.partial

        pull_request: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pull_request, Unset):
            pull_request = self.pull_request.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "state": state,
            "closeReasonSupported": close_reason_supported,
            "description": description,
            "comments": comments,
            "commentCount": comment_count,
            "commentsTruncated": comments_truncated,
            "references": references,
        })
        if read_at is not UNSET:
            field_dict["readAt"] = read_at
        if stale is not UNSET:
            field_dict["stale"] = stale
        if current is not UNSET:
            field_dict["current"] = current
        if partial is not UNSET:
            field_dict["partial"] = partial
        if pull_request is not UNSET:
            field_dict["pullRequest"] = pull_request

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.details_body import DetailsBody # noqa: PLC0415
        from ..models.details_comment import DetailsComment # noqa: PLC0415
        from ..models.details_stale import DetailsStale # noqa: PLC0415
        from ..models.issue_pull_request import IssuePullRequest # noqa: PLC0415
        from ..models.item_reference import ItemReference # noqa: PLC0415
        d = dict(src_dict)
        kind = IssueDetailsKind(d.pop("kind"))




        state = IssueDetailsState(d.pop("state"))




        close_reason_supported = d.pop("closeReasonSupported")

        description = DetailsBody.from_dict(d.pop("description"))




        comments = []
        _comments = d.pop("comments")
        for comments_item_data in (_comments):
            comments_item = DetailsComment.from_dict(comments_item_data)



            comments.append(comments_item)


        comment_count = d.pop("commentCount")

        comments_truncated = d.pop("commentsTruncated")

        references = []
        _references = d.pop("references")
        for references_item_data in (_references):
            references_item = ItemReference.from_dict(references_item_data)



            references.append(references_item)


        _read_at = d.pop("readAt", UNSET)
        read_at: datetime.datetime | Unset
        if isinstance(_read_at,  Unset):
            read_at = UNSET
        else:
            read_at = datetime.datetime.fromisoformat(_read_at)




        _stale = d.pop("stale", UNSET)
        stale: DetailsStale | Unset
        if isinstance(_stale,  Unset):
            stale = UNSET
        else:
            stale = DetailsStale.from_dict(_stale)




        current = d.pop("current", UNSET)

        partial = d.pop("partial", UNSET)

        _pull_request = d.pop("pullRequest", UNSET)
        pull_request: IssuePullRequest | Unset
        if isinstance(_pull_request,  Unset):
            pull_request = UNSET
        else:
            pull_request = IssuePullRequest.from_dict(_pull_request)




        issue_details = cls(
            kind=kind,
            state=state,
            close_reason_supported=close_reason_supported,
            description=description,
            comments=comments,
            comment_count=comment_count,
            comments_truncated=comments_truncated,
            references=references,
            read_at=read_at,
            stale=stale,
            current=current,
            partial=partial,
            pull_request=pull_request,
        )


        issue_details.additional_properties = d
        return issue_details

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
