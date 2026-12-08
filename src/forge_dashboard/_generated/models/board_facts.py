from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.auto_merged_pull_request import AutoMergedPullRequest
  from ..models.counts_by_kind import CountsByKind
  from ..models.forge_health import ForgeHealth
  from ..models.hidden_draft_counts import HiddenDraftCounts
  from ..models.hidden_drafts_by_kind import HiddenDraftsByKind
  from ..models.nav_counts import NavCounts
  from ..models.queued_action import QueuedAction
  from ..models.repo_status import RepoStatus
  from ..models.shared_failure import SharedFailure





T = TypeVar("T", bound="BoardFacts")



@_attrs_define
class BoardFacts:
    """ The `data` of a `board` event on the dashboard stream: every field of
    GET /api/v1/dashboard that belongs to no single pull request, issue
    or main branch. It carries the whole set each time, and a client
    replaces what it holds.

        Attributes:
            generated_at (datetime.datetime): When this snapshot was refreshed, not when it was requested.
            forges (list[ForgeHealth]):
            first_refresh_done (bool): False from process start until this viewer's first refresh has
                finished, whether it succeeded or failed; true from then on,
                including after later refreshes. Per viewer: another user's
                refresh does not flip it. A client shows a loading state instead
                of empty lists while it is false; a failed first refresh is
                reported through forge health, not by keeping this false. It is
                false again while there are no pull requests to show and a forge's
                first read is still running ("slow" with no `rowsReadAt`), since
                that is not an empty board. It is
                also true when the server started from the snapshot saved by its
                last run: those rows are on the page, and their forge reports
                `reachable: false` with `staleSince` until the first refresh
                succeeds. The same
                on `GET /api/v1/dashboard`, the stream and the MCP `get_dashboard`
                output. Always present. A client of an older server that
                lacks it should treat a missing flag as true (loaded).
            open_issue_count (int): How many of `issues` are real work: all of them except the
                `housekeeping` ones. What the Issues badge shows.
            settings_hidden_issue_count (int): How many open issues the user's own settings (`hideDependencyDashboard`
                and `ignoredTitles`) left out of `issues`, so a client can say
                "N hidden by your settings" and link to Settings; it cannot work
                that out, the issues are not sent. Always present once the
                server applies the settings; 0 when none are hidden.
            hide_dependency_dashboard (bool): The signed-in user's own `hideDependencyDashboard` setting, so a
                client knows whether the Dependency Dashboard issue is left out of
                `issues` without reading GET /api/v1/settings. Always present.
            ignored_titles_set (bool): True when the signed-in user's ignored-titles list has at least
                one pattern, whether or not a pattern matches anything. Always
                present.
            nav_counts (NavCounts): `countsByKind` under older names, kept while an open page still reads
                them. A new client reads `countsByKind`.

                The numbers behind the navigation badges, counted from what the
                board shows by default, so they match each page when it opens. Pull
                requests leave out ignored repos, draft pull requests and hidden pull
                requests whatever `includeDrafts` and `includeHidden` ask for, so the
                badge doesn't jump when a toggle flips. Pull requests are
                split by `kind`
                (release pull requests under `releases`, Dependabot and Renovate
                under `bots`, the rest under `pullRequests`). Always present, with
                zeros when there is nothing. A client hides a page's whole nav item at
                zero total, and a state's number at zero. Every page except Issues also
                carries `running`, `passed` and `cancelled`. The Branches badge isn't here: a
                client counts the rows of `mainBranchPage`.
            repos (list[RepoStatus]):
            hidden_drafts (int): How many draft pull requests `pullRequests` leaves out. Always
                present, and `0` when the request set `includeDrafts=true`, so
                a client can render "N hidden" without a special case. Drafts
                in a repo the account ignores aren't counted, since none of
                that repo's pull requests show. The sum of `hiddenDraftsByPage`.
            hidden_drafts_by_page (HiddenDraftCounts): `hiddenDraftsByKind` under older names, kept while an open page still
                reads them. A new client reads `hiddenDraftsByKind`.

                How many draft pull requests the board left out, per page that lists
                them: release pull requests under `releases`, Dependabot and Renovate
                under `bots`, the rest under `pullRequests`, the same split as
                `navCounts`. A page shows its Show drafts button only when its own
                number is above zero, so the button never appears on a page where it
                would reveal nothing. Always present, with zeros when there is nothing
                hidden or the request set `includeDrafts=true`.
            hidden_pull_requests (int): How many pull requests the user hid that are still open and not
                expired. Always present, so a client can render "Hidden (N)"
                without a special case. With `includeHidden=true` they are in
                `pullRequests`, marked `hidden`, and this still counts them.
            auto_merged (list[AutoMergedPullRequest]): Pull requests this app auto-merged in the last ten minutes, newest
                first. They have already left `pullRequests`, so this is how a
                client shows "Auto-merged owner/repo#N after checks passed". Always
                present, empty when there are none. A client shows each one once,
                matched on `forge`, `fullName`, `number` and `mergedAt`.
            queued_actions (list[QueuedAction]): The signed-in user's queued actions, waiting and finished in the
                last 24 hours (GET /api/v1/queued-actions), so a client shows them on
                its rows and learns an outcome from the stream it
                already reads. Always present, empty when there are none.
            read_interval_seconds (int): How often, in seconds, a client should re-read GET
                /api/v1/dashboard. The server's advice, so a client needs no
                interval of its own. The read is cheap and never calls a
                forge; this is not the backend's refresh schedule. It is
                shorter (2) until the viewer's first refresh has finished, so a
                page that is still loading picks the data up soon after it is
                ready, and the normal 30 from then on.
            recently_started (bool): True for the first five minutes after the server process started.
                A restart empties the in-memory state and the first full refresh is
                the heaviest moment, so a forge that has not answered yet is
                starting up, not down. A client words its unreachable banner as
                starting up while this is true. Always present.
            shared_failure (SharedFailure | Unset): What every forge failing together says about where the fault is
                (Dashboard.sharedFailure). Facts only, read from each forge's `failure` and never from error text.
            counts_by_kind (CountsByKind | Unset): The board's numbers by the data they count, so a client decides where
                each is shown. Pull requests are grouped by their `kind`, and leave out
                ignored repos, drafts and hidden pull requests whatever `includeDrafts`
                and `includeHidden` ask for. Always present, with zeros when there is
                nothing. Main branches aren't counted: a client counts the rows.
            webhook_origin_problem (str | Unset): Why the automatic webhook pass creates no hook on any repo: the
                dashboard's public origin (RP_ORIGIN) is not a full URL, is plain
                HTTP, or points at localhost or a private address a forge can't
                reach. One sentence, the same for every repo, so a client shows
                it once and not on each row. Present only while at least one repo
                has no hook and the credential could create one; absent when
                the origin is fine or there is nothing to create.
            hidden_drafts_by_kind (HiddenDraftsByKind | Unset): How many draft pull requests the board left out, by `kind`.
                Always
                present, with zeros when there is nothing hidden or the request set
                `includeDrafts=true`.
     """

    generated_at: datetime.datetime
    forges: list[ForgeHealth]
    first_refresh_done: bool
    open_issue_count: int
    settings_hidden_issue_count: int
    hide_dependency_dashboard: bool
    ignored_titles_set: bool
    nav_counts: NavCounts
    repos: list[RepoStatus]
    hidden_drafts: int
    hidden_drafts_by_page: HiddenDraftCounts
    hidden_pull_requests: int
    auto_merged: list[AutoMergedPullRequest]
    queued_actions: list[QueuedAction]
    read_interval_seconds: int
    recently_started: bool
    shared_failure: SharedFailure | Unset = UNSET
    counts_by_kind: CountsByKind | Unset = UNSET
    webhook_origin_problem: str | Unset = UNSET
    hidden_drafts_by_kind: HiddenDraftsByKind | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.auto_merged_pull_request import AutoMergedPullRequest # noqa: PLC0415
        from ..models.counts_by_kind import CountsByKind # noqa: PLC0415
        from ..models.forge_health import ForgeHealth # noqa: PLC0415
        from ..models.hidden_draft_counts import HiddenDraftCounts # noqa: PLC0415
        from ..models.hidden_drafts_by_kind import HiddenDraftsByKind # noqa: PLC0415
        from ..models.nav_counts import NavCounts # noqa: PLC0415
        from ..models.queued_action import QueuedAction # noqa: PLC0415
        from ..models.repo_status import RepoStatus # noqa: PLC0415
        from ..models.shared_failure import SharedFailure # noqa: PLC0415
        generated_at = self.generated_at.isoformat()

        forges = []
        for forges_item_data in self.forges:
            forges_item = forges_item_data.to_dict()
            forges.append(forges_item)



        first_refresh_done = self.first_refresh_done

        open_issue_count = self.open_issue_count

        settings_hidden_issue_count = self.settings_hidden_issue_count

        hide_dependency_dashboard = self.hide_dependency_dashboard

        ignored_titles_set = self.ignored_titles_set

        nav_counts = self.nav_counts.to_dict()

        repos = []
        for repos_item_data in self.repos:
            repos_item = repos_item_data.to_dict()
            repos.append(repos_item)



        hidden_drafts = self.hidden_drafts

        hidden_drafts_by_page = self.hidden_drafts_by_page.to_dict()

        hidden_pull_requests = self.hidden_pull_requests

        auto_merged = []
        for auto_merged_item_data in self.auto_merged:
            auto_merged_item = auto_merged_item_data.to_dict()
            auto_merged.append(auto_merged_item)



        queued_actions = []
        for queued_actions_item_data in self.queued_actions:
            queued_actions_item = queued_actions_item_data.to_dict()
            queued_actions.append(queued_actions_item)



        read_interval_seconds = self.read_interval_seconds

        recently_started = self.recently_started

        shared_failure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shared_failure, Unset):
            shared_failure = self.shared_failure.to_dict()

        counts_by_kind: dict[str, Any] | Unset = UNSET
        if not isinstance(self.counts_by_kind, Unset):
            counts_by_kind = self.counts_by_kind.to_dict()

        webhook_origin_problem = self.webhook_origin_problem

        hidden_drafts_by_kind: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hidden_drafts_by_kind, Unset):
            hidden_drafts_by_kind = self.hidden_drafts_by_kind.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "generatedAt": generated_at,
            "forges": forges,
            "firstRefreshDone": first_refresh_done,
            "openIssueCount": open_issue_count,
            "settingsHiddenIssueCount": settings_hidden_issue_count,
            "hideDependencyDashboard": hide_dependency_dashboard,
            "ignoredTitlesSet": ignored_titles_set,
            "navCounts": nav_counts,
            "repos": repos,
            "hiddenDrafts": hidden_drafts,
            "hiddenDraftsByPage": hidden_drafts_by_page,
            "hiddenPullRequests": hidden_pull_requests,
            "autoMerged": auto_merged,
            "queuedActions": queued_actions,
            "readIntervalSeconds": read_interval_seconds,
            "recentlyStarted": recently_started,
        })
        if shared_failure is not UNSET:
            field_dict["sharedFailure"] = shared_failure
        if counts_by_kind is not UNSET:
            field_dict["countsByKind"] = counts_by_kind
        if webhook_origin_problem is not UNSET:
            field_dict["webhookOriginProblem"] = webhook_origin_problem
        if hidden_drafts_by_kind is not UNSET:
            field_dict["hiddenDraftsByKind"] = hidden_drafts_by_kind

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.auto_merged_pull_request import AutoMergedPullRequest # noqa: PLC0415
        from ..models.counts_by_kind import CountsByKind # noqa: PLC0415
        from ..models.forge_health import ForgeHealth # noqa: PLC0415
        from ..models.hidden_draft_counts import HiddenDraftCounts # noqa: PLC0415
        from ..models.hidden_drafts_by_kind import HiddenDraftsByKind # noqa: PLC0415
        from ..models.nav_counts import NavCounts # noqa: PLC0415
        from ..models.queued_action import QueuedAction # noqa: PLC0415
        from ..models.repo_status import RepoStatus # noqa: PLC0415
        from ..models.shared_failure import SharedFailure # noqa: PLC0415
        d = dict(src_dict)
        generated_at = datetime.datetime.fromisoformat(d.pop("generatedAt"))




        forges = []
        _forges = d.pop("forges")
        for forges_item_data in (_forges):
            forges_item = ForgeHealth.from_dict(forges_item_data)



            forges.append(forges_item)


        first_refresh_done = d.pop("firstRefreshDone")

        open_issue_count = d.pop("openIssueCount")

        settings_hidden_issue_count = d.pop("settingsHiddenIssueCount")

        hide_dependency_dashboard = d.pop("hideDependencyDashboard")

        ignored_titles_set = d.pop("ignoredTitlesSet")

        nav_counts = NavCounts.from_dict(d.pop("navCounts"))




        repos = []
        _repos = d.pop("repos")
        for repos_item_data in (_repos):
            repos_item = RepoStatus.from_dict(repos_item_data)



            repos.append(repos_item)


        hidden_drafts = d.pop("hiddenDrafts")

        hidden_drafts_by_page = HiddenDraftCounts.from_dict(d.pop("hiddenDraftsByPage"))




        hidden_pull_requests = d.pop("hiddenPullRequests")

        auto_merged = []
        _auto_merged = d.pop("autoMerged")
        for auto_merged_item_data in (_auto_merged):
            auto_merged_item = AutoMergedPullRequest.from_dict(auto_merged_item_data)



            auto_merged.append(auto_merged_item)


        queued_actions = []
        _queued_actions = d.pop("queuedActions")
        for queued_actions_item_data in (_queued_actions):
            queued_actions_item = QueuedAction.from_dict(queued_actions_item_data)



            queued_actions.append(queued_actions_item)


        read_interval_seconds = d.pop("readIntervalSeconds")

        recently_started = d.pop("recentlyStarted")

        _shared_failure = d.pop("sharedFailure", UNSET)
        shared_failure: SharedFailure | Unset
        if isinstance(_shared_failure,  Unset):
            shared_failure = UNSET
        else:
            shared_failure = SharedFailure.from_dict(_shared_failure)




        _counts_by_kind = d.pop("countsByKind", UNSET)
        counts_by_kind: CountsByKind | Unset
        if isinstance(_counts_by_kind,  Unset):
            counts_by_kind = UNSET
        else:
            counts_by_kind = CountsByKind.from_dict(_counts_by_kind)




        webhook_origin_problem = d.pop("webhookOriginProblem", UNSET)

        _hidden_drafts_by_kind = d.pop("hiddenDraftsByKind", UNSET)
        hidden_drafts_by_kind: HiddenDraftsByKind | Unset
        if isinstance(_hidden_drafts_by_kind,  Unset):
            hidden_drafts_by_kind = UNSET
        else:
            hidden_drafts_by_kind = HiddenDraftsByKind.from_dict(_hidden_drafts_by_kind)




        board_facts = cls(
            generated_at=generated_at,
            forges=forges,
            first_refresh_done=first_refresh_done,
            open_issue_count=open_issue_count,
            settings_hidden_issue_count=settings_hidden_issue_count,
            hide_dependency_dashboard=hide_dependency_dashboard,
            ignored_titles_set=ignored_titles_set,
            nav_counts=nav_counts,
            repos=repos,
            hidden_drafts=hidden_drafts,
            hidden_drafts_by_page=hidden_drafts_by_page,
            hidden_pull_requests=hidden_pull_requests,
            auto_merged=auto_merged,
            queued_actions=queued_actions,
            read_interval_seconds=read_interval_seconds,
            recently_started=recently_started,
            shared_failure=shared_failure,
            counts_by_kind=counts_by_kind,
            webhook_origin_problem=webhook_origin_problem,
            hidden_drafts_by_kind=hidden_drafts_by_kind,
        )


        board_facts.additional_properties = d
        return board_facts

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
