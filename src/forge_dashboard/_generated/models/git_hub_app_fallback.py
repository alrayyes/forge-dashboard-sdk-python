from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.git_hub_app_fallback_source import GitHubAppFallbackSource






T = TypeVar("T", bound="GitHubAppFallback")



@_attrs_define
class GitHubAppFallback:
    """ 
        Attributes:
            source (GitHubAppFallbackSource):
            app_id (int):
            name (str): Empty when unknown.
     """

    source: GitHubAppFallbackSource
    app_id: int
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        source = self.source.value

        app_id = self.app_id

        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "source": source,
            "appId": app_id,
            "name": name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = GitHubAppFallbackSource(d.pop("source"))




        app_id = d.pop("appId")

        name = d.pop("name")

        git_hub_app_fallback = cls(
            source=source,
            app_id=app_id,
            name=name,
        )


        git_hub_app_fallback.additional_properties = d
        return git_hub_app_fallback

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
