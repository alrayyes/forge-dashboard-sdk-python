from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.git_hub_app_source import GitHubAppSource
from ..models.git_hub_app_webhook import GitHubAppWebhook
from typing import cast

if TYPE_CHECKING:
  from ..models.git_hub_app_fallback import GitHubAppFallback
  from ..models.git_hub_app_installation import GitHubAppInstallation
  from ..models.git_hub_app_permission import GitHubAppPermission





T = TypeVar("T", bound="GitHubApp")



@_attrs_define
class GitHubApp:
    """ 
        Attributes:
            source (GitHubAppSource):
            active (bool): Whether the running board reads with this app now. Saving or removing an app applies at once, so
                a saved app is active as soon as it is saved.
            app_id (int): GitHub's numeric App ID. Always set; an app with no ID is not an app.
            client_id (str): Public by design. The client secret is never returned.
            slug (str): The app's URL name; empty when unknown.
            name (str): Empty when unknown.
            owner (str): The owning login; empty when unknown.
            settings_url (str): The app's page on GitHub, which its owner reaches the settings from; empty when the slug is
                unknown.
            fallback (GitHubAppFallback | None): What removing a saved app leaves. Null for a server app, or when the server
                has none.
            missing_permissions (list[GitHubAppPermission] | None): Null means they could not be checked; an empty list
                means nothing is missing.
            installations (list[GitHubAppInstallation]): Each saved installation with the permissions it has not accepted.
                GitHub holds a permission the app gained later until an owner of
                the installation accepts it, so `missingPermissions` can be empty
                while one organization still lacks a permission. Empty for a
                server app without its key, and in the answer to a save, which
                does not read installations.
            webhook (GitHubAppWebhook): `unmanaged`: the board was never asked to set it. `set`: it was
                asked, and GitHub took the address and secret; `set` can now appear
                on `GET`, for an app entered by hand as well as one the board
                created. `not_set`: it was asked and could not: GitHub refused or
                could not be reached, or the board's address is not public.
                `not_set` comes from a `PUT` with `webhook: true` that failed or
                was sent with a non-public address, and from the manifest flow's
                redirect when its webhook failed (`?webhook=not_set`). Both leave
                the app saved and in effect, and a repeat `PUT` with
                `webhook: true` retries. Saving the same app again without
                `webhook` keeps the state.
     """

    source: GitHubAppSource
    active: bool
    app_id: int
    client_id: str
    slug: str
    name: str
    owner: str
    settings_url: str
    fallback: GitHubAppFallback | None
    missing_permissions: list[GitHubAppPermission] | None
    installations: list[GitHubAppInstallation]
    webhook: GitHubAppWebhook
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.git_hub_app_fallback import GitHubAppFallback # noqa: PLC0415
        from ..models.git_hub_app_installation import GitHubAppInstallation # noqa: PLC0415
        from ..models.git_hub_app_permission import GitHubAppPermission # noqa: PLC0415
        source = self.source.value

        active = self.active

        app_id = self.app_id

        client_id = self.client_id

        slug = self.slug

        name = self.name

        owner = self.owner

        settings_url = self.settings_url

        fallback: dict[str, Any] | None
        if isinstance(self.fallback, GitHubAppFallback):
            fallback = self.fallback.to_dict()
        else:
            fallback = self.fallback

        missing_permissions: list[dict[str, Any]] | None
        if isinstance(self.missing_permissions, list):
            missing_permissions = []
            for missing_permissions_type_0_item_data in self.missing_permissions:
                missing_permissions_type_0_item = missing_permissions_type_0_item_data.to_dict()
                missing_permissions.append(missing_permissions_type_0_item)


        else:
            missing_permissions = self.missing_permissions

        installations = []
        for installations_item_data in self.installations:
            installations_item = installations_item_data.to_dict()
            installations.append(installations_item)



        webhook = self.webhook.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "source": source,
            "active": active,
            "appId": app_id,
            "clientId": client_id,
            "slug": slug,
            "name": name,
            "owner": owner,
            "settingsUrl": settings_url,
            "fallback": fallback,
            "missingPermissions": missing_permissions,
            "installations": installations,
            "webhook": webhook,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.git_hub_app_fallback import GitHubAppFallback # noqa: PLC0415
        from ..models.git_hub_app_installation import GitHubAppInstallation # noqa: PLC0415
        from ..models.git_hub_app_permission import GitHubAppPermission # noqa: PLC0415
        d = dict(src_dict)
        source = GitHubAppSource(d.pop("source"))




        active = d.pop("active")

        app_id = d.pop("appId")

        client_id = d.pop("clientId")

        slug = d.pop("slug")

        name = d.pop("name")

        owner = d.pop("owner")

        settings_url = d.pop("settingsUrl")

        def _parse_fallback(data: object) -> GitHubAppFallback | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fallback_type_0 = GitHubAppFallback.from_dict(data)



                return fallback_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GitHubAppFallback | None, data)

        fallback = _parse_fallback(d.pop("fallback"))


        def _parse_missing_permissions(data: object) -> list[GitHubAppPermission] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                missing_permissions_type_0 = []
                _missing_permissions_type_0 = data
                for missing_permissions_type_0_item_data in (_missing_permissions_type_0):
                    missing_permissions_type_0_item = GitHubAppPermission.from_dict(missing_permissions_type_0_item_data)



                    missing_permissions_type_0.append(missing_permissions_type_0_item)

                return missing_permissions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GitHubAppPermission] | None, data)

        missing_permissions = _parse_missing_permissions(d.pop("missingPermissions"))


        installations = []
        _installations = d.pop("installations")
        for installations_item_data in (_installations):
            installations_item = GitHubAppInstallation.from_dict(installations_item_data)



            installations.append(installations_item)


        webhook = GitHubAppWebhook(d.pop("webhook"))




        git_hub_app = cls(
            source=source,
            active=active,
            app_id=app_id,
            client_id=client_id,
            slug=slug,
            name=name,
            owner=owner,
            settings_url=settings_url,
            fallback=fallback,
            missing_permissions=missing_permissions,
            installations=installations,
            webhook=webhook,
        )


        git_hub_app.additional_properties = d
        return git_hub_app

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
