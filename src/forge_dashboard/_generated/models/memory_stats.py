from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.memory_owner import MemoryOwner
  from ..models.memory_runtime import MemoryRuntime





T = TypeVar("T", bound="MemoryStats")



@_attrs_define
class MemoryStats:
    """ 
        Attributes:
            generated_at (datetime.datetime):
            runtime (MemoryRuntime): The Go runtime's memory figures, read from `runtime/metrics`.
            owners (list[MemoryOwner]): The large in-memory stores, biggest first.
            owners_bytes (int): The sum of `bytes` over `owners`.
     """

    generated_at: datetime.datetime
    runtime: MemoryRuntime
    owners: list[MemoryOwner]
    owners_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.memory_owner import MemoryOwner # noqa: PLC0415
        from ..models.memory_runtime import MemoryRuntime # noqa: PLC0415
        generated_at = self.generated_at.isoformat()

        runtime = self.runtime.to_dict()

        owners = []
        for owners_item_data in self.owners:
            owners_item = owners_item_data.to_dict()
            owners.append(owners_item)



        owners_bytes = self.owners_bytes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "generatedAt": generated_at,
            "runtime": runtime,
            "owners": owners,
            "ownersBytes": owners_bytes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_owner import MemoryOwner # noqa: PLC0415
        from ..models.memory_runtime import MemoryRuntime # noqa: PLC0415
        d = dict(src_dict)
        generated_at = datetime.datetime.fromisoformat(d.pop("generatedAt"))




        runtime = MemoryRuntime.from_dict(d.pop("runtime"))




        owners = []
        _owners = d.pop("owners")
        for owners_item_data in (_owners):
            owners_item = MemoryOwner.from_dict(owners_item_data)



            owners.append(owners_item)


        owners_bytes = d.pop("ownersBytes")

        memory_stats = cls(
            generated_at=generated_at,
            runtime=runtime,
            owners=owners,
            owners_bytes=owners_bytes,
        )


        memory_stats.additional_properties = d
        return memory_stats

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
