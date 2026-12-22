from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.listed_milestone import ListedMilestone
  from ..models.milestone_forge import MilestoneForge





T = TypeVar("T", bound="MilestoneList")



@_attrs_define
class MilestoneList:
    """ 
        Attributes:
            milestones (list[ListedMilestone]):
            forges (list[MilestoneForge]): Each forge that has a repository on the list or being read.
            filling (bool): True while a repository's first read has neither finished nor
                failed, so a short list is not mistaken for a repository with no
                milestones.
     """

    milestones: list[ListedMilestone]
    forges: list[MilestoneForge]
    filling: bool





    def to_dict(self) -> dict[str, Any]:
        from ..models.listed_milestone import ListedMilestone # noqa: PLC0415
        from ..models.milestone_forge import MilestoneForge # noqa: PLC0415
        milestones = []
        for milestones_item_data in self.milestones:
            milestones_item = milestones_item_data.to_dict()
            milestones.append(milestones_item)



        forges = []
        for forges_item_data in self.forges:
            forges_item = forges_item_data.to_dict()
            forges.append(forges_item)



        filling = self.filling


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "milestones": milestones,
            "forges": forges,
            "filling": filling,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listed_milestone import ListedMilestone # noqa: PLC0415
        from ..models.milestone_forge import MilestoneForge # noqa: PLC0415
        d = dict(src_dict)
        milestones = []
        _milestones = d.pop("milestones")
        for milestones_item_data in (_milestones):
            milestones_item = ListedMilestone.from_dict(milestones_item_data)



            milestones.append(milestones_item)


        forges = []
        _forges = d.pop("forges")
        for forges_item_data in (_forges):
            forges_item = MilestoneForge.from_dict(forges_item_data)



            forges.append(forges_item)


        filling = d.pop("filling")

        milestone_list = cls(
            milestones=milestones,
            forges=forges,
            filling=filling,
        )

        return milestone_list

