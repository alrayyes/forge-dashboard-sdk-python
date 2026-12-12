from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.settings_response_theme import SettingsResponseTheme
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SettingsResponse")



@_attrs_define
class SettingsResponse:
    """ The signed-in user's own GitHub/Forgejo configuration. Never
    includes a forge token's value — only whether one is currently
    saved, so the UI can show a "Configured" badge without the secret
    ever reaching the browser. The webhook token and secret stay on the
    server too: the receivers read them from the store, and the browser
    never needs them.

        Attributes:
            github_username (str): Used as a token-free public-repos fallback when no GitHub token is set.
            github_token_set (bool): Whether a GitHub token is currently saved.
            github_app_installation_id (int): The first enabled and shown installation of the server's GitHub App that
                this user has saved, or 0 if none is enabled. Not a
                secret — it's an opaque integer GitHub already shows the
                user on its own installation settings page — so, unlike
                githubTokenSet, this round-trips as a plain value. Takes
                precedence over a saved githubToken whenever both are set
                and the server has an App configured (see
                githubAppConfigured).
            github_app_configured (bool): Whether this server has a GitHub App configured at all
                (server-wide GITHUB_APP_ID/GITHUB_APP_PRIVATE_KEY_BASE64 —
                not a saved setting). The Settings page uses this to
                explain why githubAppInstallationId can't be changed when
                it's false.
            forgejo_url (str): Always without a username, password, query string or fragment,
                even if the stored value predates those being refused.
            forgejo_username (str): Used as a token-free public-repos fallback when no Forgejo token is set.
            forgejo_token_set (bool): Whether a Forgejo token is currently saved.
            forgejo_o_auth_configured (bool): Whether this server has a Forgejo OAuth client (`FORGEJO_OAUTH_CLIENT_ID`
                and `FORGEJO_OAUTH_CLIENT_SECRET`), so `POST /api/v1/connections/forgejo`
                can work at all.
            forgejo_o_auth_connected (bool): Whether a Forgejo account is linked with OAuth. Like `forgejoTokenSet`
                it says only that one is on file; the access and refresh tokens are
                never returned. A linked account wins over a pasted token.
            github_o_auth_configured (bool): Whether this server has the GitHub App's OAuth client
                (`GITHUB_APP_CLIENT_ID` and `GITHUB_APP_CLIENT_SECRET`), so
                `POST /api/v1/connections/github` can work at all.
            github_o_auth_connected (bool): Whether a GitHub account is linked through the GitHub App's user
                sign-in. The access and refresh tokens are never returned.
            github_login (str): The login of the linked GitHub account, or an empty string when none
                is linked or GitHub can't be asked right now. Never a token.
            renovate_rebase_label (str): The label Renovate's own rebase/retry trigger listens for on
                a repo (Renovate's own `rebaseLabel` config option — genuinely
                per-repo configurable, so this is a user-set override rather
                than a hardcoded constant). Empty means Renovate's own
                documented default, `rebase`. The same value as botRebaseLabel,
                which new clients use.
            renovate_authors (list[str]): The logins that are Renovate on the user's forges. On GitHub the
                App's own `renovate` and `renovate[bot]` are always recognised.
                A Forgejo or GitLab instance has no App: Renovate runs there as
                an ordinary account with whatever name the instance gave it, so
                the user lists it here. A pull request by one of these gets
                Renovate's own rebase, with Update branch listed beside it, and is a
                `dependency`.
                Matched case-insensitively. Empty means only the GitHub slugs.
                The same list as botAuthors, which new clients use.
            bot_rebase_label (str): The label a repository's bot listens for to rebase or retry one of
                its pull requests. Today that bot is Renovate (its `rebaseLabel`
                option); empty means its default, `rebase`.
            bot_authors (list[str]): The logins that are a dependency bot on the user's forges beyond
                the ones recognised without being listed. A pull request by one of
                these gets the bot's own rebase. Matched case-insensitively.
            forgejo_skipped_avatar_hosts (list[str]): Other hosts a Forgejo avatar was refused for lately: the image
                proxy fetches from the saved instance and from Gravatar and
                Libravatar's own hosts, so an avatar on any other host is skipped
                and the page shows an initial.
                Lowercase, sorted, at most eight, and never the instance's own
                host. A host is listed while its avatars keep being asked for and
                drops off after about ten minutes without one, so the list is
                empty when nothing is skipped. Held in memory: a restart empties it.
            theme (SettingsResponseTheme): The signed-in user's own theme preference. Empty
                means "system" — follow the browser's prefers-color-scheme
                rather than a saved choice. Set only from Settings; every
                other page reads it via the lightweight
                GET /api/v1/settings/theme instead of this endpoint.
            ignored_title_counts (list[int | None]): Per pattern in `ignoredTitles`, same order and same length: how
                many of the viewer's currently open issues that pattern matches
                on its own. An issue two patterns match counts for both, so the
                entries can sum to more than `settingsHiddenIssueCount`. Every
                entry is null while the count is unknown (the viewer's first
                refresh has not finished, see `firstRefreshDone` on the
                dashboard snapshot, or there is no snapshot), never a made-up 0.
                Only this viewer's issues are counted. On GET and on the PUT
                response alike: a PUT returns the counts for the list it just
                saved, worked out from the issues the viewer had before the save.
            forgejo_o_auth_needs_sign_in (bool | Unset): True when the linked Forgejo account is still on file but the
                instance rejected its refresh token (revoked, expired or access
                removed), so only signing in again revives it. Absent otherwise.
                Never set because the instance was unreachable, rate limited or
                failing: those say nothing about the link. Cleared by a new sign-in
                or a disconnect.
            github_o_auth_needs_sign_in (bool | Unset): `forgejoOAuthNeedsSignIn` for the linked GitHub account.
            forgejo_sign_in_enabled (bool | Unset): True when the owner allowed the linked Forgejo account to sign in to
                the dashboard (`PUT /api/v1/connections/{forge}/sign-in`). Absent
                otherwise: off is the default for every new link.
            github_sign_in_enabled (bool | Unset): `forgejoSignInEnabled` for the linked GitHub account.
            timezone (str | Unset): The signed-in user's own time zone as an IANA name such as
                `Europe/Amsterdam`. Empty means the browser's own zone. Set only
                from Settings (PUT /api/v1/settings/timezone); every other page reads
                it via GET /api/v1/settings/timezone.
            hide_dependency_dashboard (bool | Unset): Whether the user hides the bot-kept "Dependency Dashboard" issue
                everywhere: the server leaves a `housekeeping` issue out of the
                `issues` of GET /api/v1/dashboard and its stream, and out of every
                count and total built from them (`navCounts`, Insights). Always
                present once the server applies it.
            ignored_titles (list[str] | Unset): Patterns for issue titles to leave out, in the server's own
                regular expression syntax (Go RE2: no lookahead and no
                backreferences). A pattern matches anywhere in the title and
                ignores case; an issue matching any one is left out of `issues`
                and of every count and total built from them, the same as
                `hideDependencyDashboard`. Always present once the server
                applies it. Empty means none.
     """

    github_username: str
    github_token_set: bool
    github_app_installation_id: int
    github_app_configured: bool
    forgejo_url: str
    forgejo_username: str
    forgejo_token_set: bool
    forgejo_o_auth_configured: bool
    forgejo_o_auth_connected: bool
    github_o_auth_configured: bool
    github_o_auth_connected: bool
    github_login: str
    renovate_rebase_label: str
    renovate_authors: list[str]
    bot_rebase_label: str
    bot_authors: list[str]
    forgejo_skipped_avatar_hosts: list[str]
    theme: SettingsResponseTheme
    ignored_title_counts: list[int | None]
    forgejo_o_auth_needs_sign_in: bool | Unset = UNSET
    github_o_auth_needs_sign_in: bool | Unset = UNSET
    forgejo_sign_in_enabled: bool | Unset = UNSET
    github_sign_in_enabled: bool | Unset = UNSET
    timezone: str | Unset = UNSET
    hide_dependency_dashboard: bool | Unset = UNSET
    ignored_titles: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        github_username = self.github_username

        github_token_set = self.github_token_set

        github_app_installation_id = self.github_app_installation_id

        github_app_configured = self.github_app_configured

        forgejo_url = self.forgejo_url

        forgejo_username = self.forgejo_username

        forgejo_token_set = self.forgejo_token_set

        forgejo_o_auth_configured = self.forgejo_o_auth_configured

        forgejo_o_auth_connected = self.forgejo_o_auth_connected

        github_o_auth_configured = self.github_o_auth_configured

        github_o_auth_connected = self.github_o_auth_connected

        github_login = self.github_login

        renovate_rebase_label = self.renovate_rebase_label

        renovate_authors = self.renovate_authors



        bot_rebase_label = self.bot_rebase_label

        bot_authors = self.bot_authors



        forgejo_skipped_avatar_hosts = self.forgejo_skipped_avatar_hosts



        theme = self.theme.value

        ignored_title_counts = []
        for ignored_title_counts_item_data in self.ignored_title_counts:
            ignored_title_counts_item: int | None
            ignored_title_counts_item = ignored_title_counts_item_data
            ignored_title_counts.append(ignored_title_counts_item)



        forgejo_o_auth_needs_sign_in = self.forgejo_o_auth_needs_sign_in

        github_o_auth_needs_sign_in = self.github_o_auth_needs_sign_in

        forgejo_sign_in_enabled = self.forgejo_sign_in_enabled

        github_sign_in_enabled = self.github_sign_in_enabled

        timezone = self.timezone

        hide_dependency_dashboard = self.hide_dependency_dashboard

        ignored_titles: list[str] | Unset = UNSET
        if not isinstance(self.ignored_titles, Unset):
            ignored_titles = self.ignored_titles




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "githubUsername": github_username,
            "githubTokenSet": github_token_set,
            "githubAppInstallationId": github_app_installation_id,
            "githubAppConfigured": github_app_configured,
            "forgejoUrl": forgejo_url,
            "forgejoUsername": forgejo_username,
            "forgejoTokenSet": forgejo_token_set,
            "forgejoOAuthConfigured": forgejo_o_auth_configured,
            "forgejoOAuthConnected": forgejo_o_auth_connected,
            "githubOAuthConfigured": github_o_auth_configured,
            "githubOAuthConnected": github_o_auth_connected,
            "githubLogin": github_login,
            "renovateRebaseLabel": renovate_rebase_label,
            "renovateAuthors": renovate_authors,
            "botRebaseLabel": bot_rebase_label,
            "botAuthors": bot_authors,
            "forgejoSkippedAvatarHosts": forgejo_skipped_avatar_hosts,
            "theme": theme,
            "ignoredTitleCounts": ignored_title_counts,
        })
        if forgejo_o_auth_needs_sign_in is not UNSET:
            field_dict["forgejoOAuthNeedsSignIn"] = forgejo_o_auth_needs_sign_in
        if github_o_auth_needs_sign_in is not UNSET:
            field_dict["githubOAuthNeedsSignIn"] = github_o_auth_needs_sign_in
        if forgejo_sign_in_enabled is not UNSET:
            field_dict["forgejoSignInEnabled"] = forgejo_sign_in_enabled
        if github_sign_in_enabled is not UNSET:
            field_dict["githubSignInEnabled"] = github_sign_in_enabled
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if hide_dependency_dashboard is not UNSET:
            field_dict["hideDependencyDashboard"] = hide_dependency_dashboard
        if ignored_titles is not UNSET:
            field_dict["ignoredTitles"] = ignored_titles

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        github_username = d.pop("githubUsername")

        github_token_set = d.pop("githubTokenSet")

        github_app_installation_id = d.pop("githubAppInstallationId")

        github_app_configured = d.pop("githubAppConfigured")

        forgejo_url = d.pop("forgejoUrl")

        forgejo_username = d.pop("forgejoUsername")

        forgejo_token_set = d.pop("forgejoTokenSet")

        forgejo_o_auth_configured = d.pop("forgejoOAuthConfigured")

        forgejo_o_auth_connected = d.pop("forgejoOAuthConnected")

        github_o_auth_configured = d.pop("githubOAuthConfigured")

        github_o_auth_connected = d.pop("githubOAuthConnected")

        github_login = d.pop("githubLogin")

        renovate_rebase_label = d.pop("renovateRebaseLabel")

        renovate_authors = cast(list[str], d.pop("renovateAuthors"))


        bot_rebase_label = d.pop("botRebaseLabel")

        bot_authors = cast(list[str], d.pop("botAuthors"))


        forgejo_skipped_avatar_hosts = cast(list[str], d.pop("forgejoSkippedAvatarHosts"))


        theme = SettingsResponseTheme(d.pop("theme"))




        ignored_title_counts = []
        _ignored_title_counts = d.pop("ignoredTitleCounts")
        for ignored_title_counts_item_data in (_ignored_title_counts):
            def _parse_ignored_title_counts_item(data: object) -> int | None:
                if data is None:
                    return data
                return cast(int | None, data)

            ignored_title_counts_item = _parse_ignored_title_counts_item(ignored_title_counts_item_data)

            ignored_title_counts.append(ignored_title_counts_item)


        forgejo_o_auth_needs_sign_in = d.pop("forgejoOAuthNeedsSignIn", UNSET)

        github_o_auth_needs_sign_in = d.pop("githubOAuthNeedsSignIn", UNSET)

        forgejo_sign_in_enabled = d.pop("forgejoSignInEnabled", UNSET)

        github_sign_in_enabled = d.pop("githubSignInEnabled", UNSET)

        timezone = d.pop("timezone", UNSET)

        hide_dependency_dashboard = d.pop("hideDependencyDashboard", UNSET)

        ignored_titles = cast(list[str], d.pop("ignoredTitles", UNSET))


        settings_response = cls(
            github_username=github_username,
            github_token_set=github_token_set,
            github_app_installation_id=github_app_installation_id,
            github_app_configured=github_app_configured,
            forgejo_url=forgejo_url,
            forgejo_username=forgejo_username,
            forgejo_token_set=forgejo_token_set,
            forgejo_o_auth_configured=forgejo_o_auth_configured,
            forgejo_o_auth_connected=forgejo_o_auth_connected,
            github_o_auth_configured=github_o_auth_configured,
            github_o_auth_connected=github_o_auth_connected,
            github_login=github_login,
            renovate_rebase_label=renovate_rebase_label,
            renovate_authors=renovate_authors,
            bot_rebase_label=bot_rebase_label,
            bot_authors=bot_authors,
            forgejo_skipped_avatar_hosts=forgejo_skipped_avatar_hosts,
            theme=theme,
            ignored_title_counts=ignored_title_counts,
            forgejo_o_auth_needs_sign_in=forgejo_o_auth_needs_sign_in,
            github_o_auth_needs_sign_in=github_o_auth_needs_sign_in,
            forgejo_sign_in_enabled=forgejo_sign_in_enabled,
            github_sign_in_enabled=github_sign_in_enabled,
            timezone=timezone,
            hide_dependency_dashboard=hide_dependency_dashboard,
            ignored_titles=ignored_titles,
        )


        settings_response.additional_properties = d
        return settings_response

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
