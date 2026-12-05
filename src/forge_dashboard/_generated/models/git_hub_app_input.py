from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
     """

    app_id: int
    client_id: str
    client_secret: str
    private_key: str





    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        client_id = self.client_id

        client_secret = self.client_secret

        private_key = self.private_key


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "appId": app_id,
            "clientId": client_id,
            "clientSecret": client_secret,
            "privateKey": private_key,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("appId")

        client_id = d.pop("clientId")

        client_secret = d.pop("clientSecret")

        private_key = d.pop("privateKey")

        git_hub_app_input = cls(
            app_id=app_id,
            client_id=client_id,
            client_secret=client_secret,
            private_key=private_key,
        )

        return git_hub_app_input

