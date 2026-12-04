from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.git_hub_app_status import GitHubAppStatus





T = TypeVar("T", bound="GitHubAppChange")



@_attrs_define
class GitHubAppChange:
    """ 
        Attributes:
            status (GitHubAppStatus):
            sign_in_removed (bool): The app ID changed, so the linked sign-in and installations were removed.
            revoked (bool | None): Whether the old grant was revoked; null when there was nothing to revoke.
     """

    status: GitHubAppStatus
    sign_in_removed: bool
    revoked: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.git_hub_app_status import GitHubAppStatus # noqa: PLC0415
        status = self.status.to_dict()

        sign_in_removed = self.sign_in_removed

        revoked: bool | None
        revoked = self.revoked


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "signInRemoved": sign_in_removed,
            "revoked": revoked,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.git_hub_app_status import GitHubAppStatus # noqa: PLC0415
        d = dict(src_dict)
        status = GitHubAppStatus.from_dict(d.pop("status"))




        sign_in_removed = d.pop("signInRemoved")

        def _parse_revoked(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        revoked = _parse_revoked(d.pop("revoked"))


        git_hub_app_change = cls(
            status=status,
            sign_in_removed=sign_in_removed,
            revoked=revoked,
        )


        git_hub_app_change.additional_properties = d
        return git_hub_app_change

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
