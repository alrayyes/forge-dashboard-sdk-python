from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GitHubAppInput")



@_attrs_define
class GitHubAppInput:
    """ 
        Attributes:
            app_id (int): The numeric App ID from the app's settings page.
            client_id (str): The Client ID, which is not the App ID.
            client_secret (str):
            private_key (str): The `.pem` file's text.
            webhook (bool | Unset): Whether to point the app's webhook at this board
                (`PATCH /app/hook/config`) with the board's own webhook secret.
                Left out or false, nothing changes on GitHub. With a board
                address GitHub can't reach (`publicAddress` false) nothing is
                sent and the app reports `webhook: not_set`. The app's "Active"
                switch is not part of that API: the person ticks it on GitHub.
                 Default: False.
     """

    app_id: int
    client_id: str
    client_secret: str
    private_key: str
    webhook: bool | Unset = False





    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        client_id = self.client_id

        client_secret = self.client_secret

        private_key = self.private_key

        webhook = self.webhook


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "appId": app_id,
            "clientId": client_id,
            "clientSecret": client_secret,
            "privateKey": private_key,
        })
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("appId")

        client_id = d.pop("clientId")

        client_secret = d.pop("clientSecret")

        private_key = d.pop("privateKey")

        webhook = d.pop("webhook", UNSET)

        git_hub_app_input = cls(
            app_id=app_id,
            client_id=client_id,
            client_secret=client_secret,
            private_key=private_key,
            webhook=webhook,
        )

        return git_hub_app_input

