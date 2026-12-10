from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.milestone_issues_milestone_state import MilestoneIssuesMilestoneState
from typing import cast
import datetime






T = TypeVar("T", bound="MilestoneIssuesMilestone")



@_attrs_define
class MilestoneIssuesMilestone:
    """ The milestone's header.

        Attributes:
            number (int):
            title (str):
            state (MilestoneIssuesMilestoneState):
            due_on (datetime.date | None): As `Milestone.dueOn`.
            url (str): The milestone's page on its forge.
     """

    number: int
    title: str
    state: MilestoneIssuesMilestoneState
    due_on: datetime.date | None
    url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        title = self.title

        state = self.state.value

        due_on: None | str
        if isinstance(self.due_on, datetime.date):
            due_on = self.due_on.isoformat()
        else:
            due_on = self.due_on

        url = self.url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "title": title,
            "state": state,
            "dueOn": due_on,
            "url": url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        title = d.pop("title")

        state = MilestoneIssuesMilestoneState(d.pop("state"))




        def _parse_due_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_on_type_0 = datetime.date.fromisoformat(data)



                return due_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        due_on = _parse_due_on(d.pop("dueOn"))


        url = d.pop("url")

        milestone_issues_milestone = cls(
            number=number,
            title=title,
            state=state,
            due_on=due_on,
            url=url,
        )


        milestone_issues_milestone.additional_properties = d
        return milestone_issues_milestone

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
