from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SettingsRequest")



@_attrs_define
class SettingsRequest:
    """ Changes the signed-in user's saved GitHub/Forgejo configuration. A
    property left out keeps what is saved, and an empty value clears it,
    except a blank `githubToken` or `forgejoToken`, which keeps the
    saved token. A user can have several GitHub App installations saved,
    and a client may not have read the latest list, so a save says what
    it changes: previousGithubAppInstallationId is the ID the client
    last saw saved, and githubAppInstallationId the one it wants in its
    place. When githubAppInstallationId is omitted, or the two are equal
    (an omitted previous one counting as 0), no installation changes.
    When they differ, the previous one is removed, if it is still saved,
    and no other. Then the new one, unless it is 0 or already saved,
    enabled or suspended, is added as the first. Sending the same save
    again changes nothing more. Adding an installation is rejected (400)
    if the server has no GitHub App configured (see
    SettingsResponse.githubAppConfigured). Theme isn't settable
    here at all — see PUT /api/v1/settings/theme.

        Attributes:
            github_token (None | str | Unset):
            github_username (None | str | Unset):
            github_app_installation_id (int | None | Unset): The installation wanted in place of
                previousGithubAppInstallationId, 0 for none. Omitted changes no
                installation. On its own 0 removes nothing. A negative or non-integer value is a 400 naming
                this field, as is one that would add an installation on a server
                with no GitHub App configured.
            previous_github_app_installation_id (int | None | Unset): The installation ID the client last saw saved, as
                SettingsResponse.githubAppInstallationId reported it when the
                client's value was set, 0 or omitted for none. It is the only
                installation this save can remove, and only when
                githubAppInstallationId differs from it. A negative or
                non-integer value is a 400 naming this field.
            forgejo_url (None | str | Unset): Required, once the save is merged with what is already stored,
                whenever a Forgejo token or username is set. That depends on
                stored state, so a schema alone can't express it: a save that
                breaks it is a 400 naming `forgejoUrl`.

                Must be a plain `http://` or `https://` base URL with a host,
                optionally with a path prefix. One that carries a username,
                password, query string or fragment, or has another scheme, is a
                400 naming `forgejoUrl`, and nothing is saved. The error never
                repeats the URL.
            forgejo_token (None | str | Unset):
            forgejo_username (None | str | Unset):
            renovate_rebase_label (None | str | Unset):
            renovate_authors (list[str] | None | Unset): Replaces the saved list; an empty one clears it, and omitting the
                property keeps it. Entries are trimmed; blanks and repeats
                (ignoring case) are dropped.
            bot_rebase_label (None | str | Unset): SettingsResponse.botRebaseLabel. It saves the same value as
                renovateRebaseLabel, so a client can send back the whole object it
                read with either one changed: of two different values, the one that
                differs from what is saved wins. A 400 naming `botRebaseLabel`,
                with nothing saved, only when both differ from what is saved and
                from each other.
            bot_authors (list[str] | None | Unset): SettingsResponse.botAuthors. It replaces the same list as
                renovateAuthors, with the same trimming. Of two different lists,
                compared once trimmed, the one that differs from what is saved
                wins. A 400 naming `botAuthors`, with nothing saved, only when both
                differ from what is saved and from each other.
            hide_dependency_dashboard (bool | None | Unset): Replaces the saved choice; omitting the property keeps it. See
                SettingsResponse.hideDependencyDashboard.
            ignored_titles (list[str] | None | Unset): Replaces the saved list; an empty one clears it, and omitting the
                property keeps it. Entries are trimmed; blanks and repeats (ignoring case) are dropped. Each
                must compile as a Go RE2 regular expression: one that does not
                is a 400 naming `ignoredTitles` and the entry, with the reason in
                plain words ("ignoredTitles entry 2, "(": missing closing )"),
                and nothing is saved. More than 20 entries, or an entry over 200
                characters, is a 400 too. See SettingsResponse.ignoredTitles.
     """

    github_token: None | str | Unset = UNSET
    github_username: None | str | Unset = UNSET
    github_app_installation_id: int | None | Unset = UNSET
    previous_github_app_installation_id: int | None | Unset = UNSET
    forgejo_url: None | str | Unset = UNSET
    forgejo_token: None | str | Unset = UNSET
    forgejo_username: None | str | Unset = UNSET
    renovate_rebase_label: None | str | Unset = UNSET
    renovate_authors: list[str] | None | Unset = UNSET
    bot_rebase_label: None | str | Unset = UNSET
    bot_authors: list[str] | None | Unset = UNSET
    hide_dependency_dashboard: bool | None | Unset = UNSET
    ignored_titles: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        github_token: None | str | Unset
        if isinstance(self.github_token, Unset):
            github_token = UNSET
        else:
            github_token = self.github_token

        github_username: None | str | Unset
        if isinstance(self.github_username, Unset):
            github_username = UNSET
        else:
            github_username = self.github_username

        github_app_installation_id: int | None | Unset
        if isinstance(self.github_app_installation_id, Unset):
            github_app_installation_id = UNSET
        else:
            github_app_installation_id = self.github_app_installation_id

        previous_github_app_installation_id: int | None | Unset
        if isinstance(self.previous_github_app_installation_id, Unset):
            previous_github_app_installation_id = UNSET
        else:
            previous_github_app_installation_id = self.previous_github_app_installation_id

        forgejo_url: None | str | Unset
        if isinstance(self.forgejo_url, Unset):
            forgejo_url = UNSET
        else:
            forgejo_url = self.forgejo_url

        forgejo_token: None | str | Unset
        if isinstance(self.forgejo_token, Unset):
            forgejo_token = UNSET
        else:
            forgejo_token = self.forgejo_token

        forgejo_username: None | str | Unset
        if isinstance(self.forgejo_username, Unset):
            forgejo_username = UNSET
        else:
            forgejo_username = self.forgejo_username

        renovate_rebase_label: None | str | Unset
        if isinstance(self.renovate_rebase_label, Unset):
            renovate_rebase_label = UNSET
        else:
            renovate_rebase_label = self.renovate_rebase_label

        renovate_authors: list[str] | None | Unset
        if isinstance(self.renovate_authors, Unset):
            renovate_authors = UNSET
        elif isinstance(self.renovate_authors, list):
            renovate_authors = self.renovate_authors


        else:
            renovate_authors = self.renovate_authors

        bot_rebase_label: None | str | Unset
        if isinstance(self.bot_rebase_label, Unset):
            bot_rebase_label = UNSET
        else:
            bot_rebase_label = self.bot_rebase_label

        bot_authors: list[str] | None | Unset
        if isinstance(self.bot_authors, Unset):
            bot_authors = UNSET
        elif isinstance(self.bot_authors, list):
            bot_authors = self.bot_authors


        else:
            bot_authors = self.bot_authors

        hide_dependency_dashboard: bool | None | Unset
        if isinstance(self.hide_dependency_dashboard, Unset):
            hide_dependency_dashboard = UNSET
        else:
            hide_dependency_dashboard = self.hide_dependency_dashboard

        ignored_titles: list[str] | None | Unset
        if isinstance(self.ignored_titles, Unset):
            ignored_titles = UNSET
        elif isinstance(self.ignored_titles, list):
            ignored_titles = self.ignored_titles


        else:
            ignored_titles = self.ignored_titles


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if github_token is not UNSET:
            field_dict["githubToken"] = github_token
        if github_username is not UNSET:
            field_dict["githubUsername"] = github_username
        if github_app_installation_id is not UNSET:
            field_dict["githubAppInstallationId"] = github_app_installation_id
        if previous_github_app_installation_id is not UNSET:
            field_dict["previousGithubAppInstallationId"] = previous_github_app_installation_id
        if forgejo_url is not UNSET:
            field_dict["forgejoUrl"] = forgejo_url
        if forgejo_token is not UNSET:
            field_dict["forgejoToken"] = forgejo_token
        if forgejo_username is not UNSET:
            field_dict["forgejoUsername"] = forgejo_username
        if renovate_rebase_label is not UNSET:
            field_dict["renovateRebaseLabel"] = renovate_rebase_label
        if renovate_authors is not UNSET:
            field_dict["renovateAuthors"] = renovate_authors
        if bot_rebase_label is not UNSET:
            field_dict["botRebaseLabel"] = bot_rebase_label
        if bot_authors is not UNSET:
            field_dict["botAuthors"] = bot_authors
        if hide_dependency_dashboard is not UNSET:
            field_dict["hideDependencyDashboard"] = hide_dependency_dashboard
        if ignored_titles is not UNSET:
            field_dict["ignoredTitles"] = ignored_titles

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_github_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_token = _parse_github_token(d.pop("githubToken", UNSET))


        def _parse_github_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_username = _parse_github_username(d.pop("githubUsername", UNSET))


        def _parse_github_app_installation_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        github_app_installation_id = _parse_github_app_installation_id(d.pop("githubAppInstallationId", UNSET))


        def _parse_previous_github_app_installation_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        previous_github_app_installation_id = _parse_previous_github_app_installation_id(d.pop("previousGithubAppInstallationId", UNSET))


        def _parse_forgejo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        forgejo_url = _parse_forgejo_url(d.pop("forgejoUrl", UNSET))


        def _parse_forgejo_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        forgejo_token = _parse_forgejo_token(d.pop("forgejoToken", UNSET))


        def _parse_forgejo_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        forgejo_username = _parse_forgejo_username(d.pop("forgejoUsername", UNSET))


        def _parse_renovate_rebase_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        renovate_rebase_label = _parse_renovate_rebase_label(d.pop("renovateRebaseLabel", UNSET))


        def _parse_renovate_authors(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                renovate_authors_type_0 = cast(list[str], data)

                return renovate_authors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        renovate_authors = _parse_renovate_authors(d.pop("renovateAuthors", UNSET))


        def _parse_bot_rebase_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bot_rebase_label = _parse_bot_rebase_label(d.pop("botRebaseLabel", UNSET))


        def _parse_bot_authors(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                bot_authors_type_0 = cast(list[str], data)

                return bot_authors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        bot_authors = _parse_bot_authors(d.pop("botAuthors", UNSET))


        def _parse_hide_dependency_dashboard(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        hide_dependency_dashboard = _parse_hide_dependency_dashboard(d.pop("hideDependencyDashboard", UNSET))


        def _parse_ignored_titles(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ignored_titles_type_0 = cast(list[str], data)

                return ignored_titles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        ignored_titles = _parse_ignored_titles(d.pop("ignoredTitles", UNSET))


        settings_request = cls(
            github_token=github_token,
            github_username=github_username,
            github_app_installation_id=github_app_installation_id,
            previous_github_app_installation_id=previous_github_app_installation_id,
            forgejo_url=forgejo_url,
            forgejo_token=forgejo_token,
            forgejo_username=forgejo_username,
            renovate_rebase_label=renovate_rebase_label,
            renovate_authors=renovate_authors,
            bot_rebase_label=bot_rebase_label,
            bot_authors=bot_authors,
            hide_dependency_dashboard=hide_dependency_dashboard,
            ignored_titles=ignored_titles,
        )


        settings_request.additional_properties = d
        return settings_request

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
