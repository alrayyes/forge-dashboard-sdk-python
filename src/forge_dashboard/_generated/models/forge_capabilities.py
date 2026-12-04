from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.forge_capabilities_badge_tone import ForgeCapabilitiesBadgeTone
from typing import cast






T = TypeVar("T", bound="ForgeCapabilities")



@_attrs_define
class ForgeCapabilities:
    """ What one forge can do, as facts a client reads instead of testing the forge's name. A forge this service learns to
    talk to is one more set of values here, so a client that reads these needs no change for it.

        Attributes:
            auto_merge_held_by_app (bool): True when this app holds an armed auto-merge and merges the pull request itself
                once its checks pass. False when the forge holds it and merges on its own. Deprecated: read `autoMergeManager`,
                which can also say it doesn't know, where this flag can only say no.
            auto_merge_manager (str): Who manages auto-merge on this forge, for wording that has no pull request at hand
                (the group callout, the Settings cards). `app` means this app stores the intent and merges the pull request
                itself. `forge` means the forge's own auto-merge does it. `unknown` says the server has no answer for this
                forge, which is not the same as `forge`: a client keeps cautious wording, never says auto-merge is unavailable,
                and doesn't guess from the forge's identifier. A client treats a value it doesn't know like `unknown`. For one
                pull request, read its `autoMergeManager`.
            serves_running_log (bool): True when a job's log can be read while the job runs.
            server_log_excerpts (bool): True when a failed job's excerpt is read from the log endpoint (`excerpt=true`).
                False when the check list already carries it.
            approval_gated_runs (bool): True when a run can be held until a person approves it.
            advisory_source (str): Where the repository advisories come from. Open-ended, so a new source is not a breaking
                change; today `dependabot` and `osv`. A client keys its advisory wording (notice text, unreadable reasons) by
                this value, not by the forge's name, and says something neutral for a source it has no words for.
            advisory_source_label (str): The advisory source's name as a person reads it, such as `Dependabot` or `OSV`. A
                client names the source with it and needs no change for a new one. Empty when the server does not know the
                forge, which says nothing about its advisories: a client shows no source name and never reads it as no
                advisories.
            advisory_unknown_needs_reason (bool): True when an `unknown` advisory answer is worth showing only if the row
                names a reason. Without one it usually means a repository with nothing to check. False when every `unknown`
                answer is a failure to read.
            reports_repo_permissions (bool): Deprecated: no client should read it, and a later release removes it. True when
                the forge sends the signed-in user's permissions with each repo it lists, so a repo that arrives without them is
                the forge's omission and says nothing about the user's role. False when the dashboard finds out by trying the
                endpoint instead.
            status_page_url (str): The forge's public status page, or an empty string when it has none.
            rate_limit_model (str): How the forge budgets requests. Open-ended; today `graphql_and_rest` (two separate
                allowances) and `rest`.
            rate_limit_docs_url (str): The forge's published rules for its request budget, or an empty string when it has
                none. A client links to it from the rate limit explanation and shows no link when it is empty.
            issue_ref_syntax (str): The forms the forge's text uses to reference an issue. Open-ended; today
                `hash_or_gh_prefix` (a hash sign or a `GH-` prefix before the number) and `hash` (the hash sign only).
            pull_request_path_segment (str): The path segment the forge's web address puts between a repository and a pull
                request's number, such as `pull` on GitHub and `pulls` on Forgejo. A client swaps it for an issue's `issues`
                segment to reach the pull request behind a reference.
            label (str): The forge's name as a person reads it, such as `GitHub`.
            brand_mark (None | str): Which logo the forge has, as a stable slug. Open-ended, so a new mark is not a breaking
                change; today `github` and `forgejo`. A client draws the mark it has for the slug and shows none for a slug it
                doesn't know. Null when the forge has no known mark. It is a different fact from the forge's name, so a client
                keys its logo by this value, not by the forge's id or `label`.
            image_hosts (list[str]): The fixed public hosts an image embedded in the forge's text may come from, each
                matched by its exact name, over https on the default port. Empty means the forge's own saved instance. See `GET
                /api/v1/images`.
            avatar_hosts (list[str]): Further fixed hosts that only avatars and repository logos load from. Empty when they
                live on the forge's own instance.
            signed_attachment_prefix (str): The address prefix of an attachment the forge serves only at a signed link found
                in the item's rendered body, such as `https://github.com/user-attachments/`. Empty when the forge has no such
                links. Passing `fullName` with the item then lets the server find the signed link.
            badge_tone (ForgeCapabilitiesBadgeTone): The tone the forge's badge takes, from a short fixed set. `slate` and
                `orange` are two tones that pass the 4.5:1 contrast floor in light and dark, each with its own text and
                background colour in the client's palette. `none` says the forge takes no tone, so its badge is neutral and
                still names the forge. `unknown` says the server has no answer for this forge, which is not the same as `none`;
                a client treats it like `none` and does not guess from the forge's identifier. A later release may add a tone,
                and a client that doesn't know one shows the neutral badge.
     """

    auto_merge_held_by_app: bool
    auto_merge_manager: str
    serves_running_log: bool
    server_log_excerpts: bool
    approval_gated_runs: bool
    advisory_source: str
    advisory_source_label: str
    advisory_unknown_needs_reason: bool
    reports_repo_permissions: bool
    status_page_url: str
    rate_limit_model: str
    rate_limit_docs_url: str
    issue_ref_syntax: str
    pull_request_path_segment: str
    label: str
    brand_mark: None | str
    image_hosts: list[str]
    avatar_hosts: list[str]
    signed_attachment_prefix: str
    badge_tone: ForgeCapabilitiesBadgeTone
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        auto_merge_held_by_app = self.auto_merge_held_by_app

        auto_merge_manager = self.auto_merge_manager

        serves_running_log = self.serves_running_log

        server_log_excerpts = self.server_log_excerpts

        approval_gated_runs = self.approval_gated_runs

        advisory_source = self.advisory_source

        advisory_source_label = self.advisory_source_label

        advisory_unknown_needs_reason = self.advisory_unknown_needs_reason

        reports_repo_permissions = self.reports_repo_permissions

        status_page_url = self.status_page_url

        rate_limit_model = self.rate_limit_model

        rate_limit_docs_url = self.rate_limit_docs_url

        issue_ref_syntax = self.issue_ref_syntax

        pull_request_path_segment = self.pull_request_path_segment

        label = self.label

        brand_mark: None | str
        brand_mark = self.brand_mark

        image_hosts = self.image_hosts



        avatar_hosts = self.avatar_hosts



        signed_attachment_prefix = self.signed_attachment_prefix

        badge_tone = self.badge_tone.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "autoMergeHeldByApp": auto_merge_held_by_app,
            "autoMergeManager": auto_merge_manager,
            "servesRunningLog": serves_running_log,
            "serverLogExcerpts": server_log_excerpts,
            "approvalGatedRuns": approval_gated_runs,
            "advisorySource": advisory_source,
            "advisorySourceLabel": advisory_source_label,
            "advisoryUnknownNeedsReason": advisory_unknown_needs_reason,
            "reportsRepoPermissions": reports_repo_permissions,
            "statusPageUrl": status_page_url,
            "rateLimitModel": rate_limit_model,
            "rateLimitDocsUrl": rate_limit_docs_url,
            "issueRefSyntax": issue_ref_syntax,
            "pullRequestPathSegment": pull_request_path_segment,
            "label": label,
            "brandMark": brand_mark,
            "imageHosts": image_hosts,
            "avatarHosts": avatar_hosts,
            "signedAttachmentPrefix": signed_attachment_prefix,
            "badgeTone": badge_tone,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        auto_merge_held_by_app = d.pop("autoMergeHeldByApp")

        auto_merge_manager = d.pop("autoMergeManager")

        serves_running_log = d.pop("servesRunningLog")

        server_log_excerpts = d.pop("serverLogExcerpts")

        approval_gated_runs = d.pop("approvalGatedRuns")

        advisory_source = d.pop("advisorySource")

        advisory_source_label = d.pop("advisorySourceLabel")

        advisory_unknown_needs_reason = d.pop("advisoryUnknownNeedsReason")

        reports_repo_permissions = d.pop("reportsRepoPermissions")

        status_page_url = d.pop("statusPageUrl")

        rate_limit_model = d.pop("rateLimitModel")

        rate_limit_docs_url = d.pop("rateLimitDocsUrl")

        issue_ref_syntax = d.pop("issueRefSyntax")

        pull_request_path_segment = d.pop("pullRequestPathSegment")

        label = d.pop("label")

        def _parse_brand_mark(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        brand_mark = _parse_brand_mark(d.pop("brandMark"))


        image_hosts = cast(list[str], d.pop("imageHosts"))


        avatar_hosts = cast(list[str], d.pop("avatarHosts"))


        signed_attachment_prefix = d.pop("signedAttachmentPrefix")

        badge_tone = ForgeCapabilitiesBadgeTone(d.pop("badgeTone"))




        forge_capabilities = cls(
            auto_merge_held_by_app=auto_merge_held_by_app,
            auto_merge_manager=auto_merge_manager,
            serves_running_log=serves_running_log,
            server_log_excerpts=server_log_excerpts,
            approval_gated_runs=approval_gated_runs,
            advisory_source=advisory_source,
            advisory_source_label=advisory_source_label,
            advisory_unknown_needs_reason=advisory_unknown_needs_reason,
            reports_repo_permissions=reports_repo_permissions,
            status_page_url=status_page_url,
            rate_limit_model=rate_limit_model,
            rate_limit_docs_url=rate_limit_docs_url,
            issue_ref_syntax=issue_ref_syntax,
            pull_request_path_segment=pull_request_path_segment,
            label=label,
            brand_mark=brand_mark,
            image_hosts=image_hosts,
            avatar_hosts=avatar_hosts,
            signed_attachment_prefix=signed_attachment_prefix,
            badge_tone=badge_tone,
        )


        forge_capabilities.additional_properties = d
        return forge_capabilities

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
