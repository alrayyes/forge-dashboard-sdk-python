from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.forge import Forge
from ...models.list_milestones_state import ListMilestonesState
from ...models.milestone_list import MilestoneList
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    forge: Forge | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: ListMilestonesState | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_forge: str | Unset = UNSET
    if not isinstance(forge, Unset):
        json_forge = forge.value

    params["forge"] = json_forge

    params["repository"] = repository

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state.value

    params["state"] = json_state


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/milestones",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MilestoneList | None:
    if response.status_code == 200:
        response_200 = MilestoneList.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | MilestoneList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    forge: Forge | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: ListMilestonesState | Unset = UNSET,

) -> Response[Error | MilestoneList]:
    """ List the milestones of every repository, open and closed

     Every milestone of the connected repositories, open and closed, with the
    facts to show it: title, description, state, due date, how many issues
    are open and closed, and when it last changed. A repository ignored for
    pull requests, or no longer tracked, is left out. A milestone with no
    open issues is listed with its closed count. The server states facts
    only: whether a milestone is overdue or done is for the caller to
    decide from `dueOn` and the counts.

    The server keeps the list. It reads each repository's milestones from
    the forge once, then keeps them current, so this request never reads a
    forge. GitHub sends a webhook for a milestone created, edited, closed,
    reopened or deleted, which is applied as it arrives, and for the issues
    in it, which moves the counts after a short delay. Forgejo has no
    webhook for a milestone itself, only for an issue or pull request
    gaining or losing one. Any issue or pull request event of a Forgejo
    repository, and a milestone event, marks its list stale, and the list
    is read again within a minute or two. A Forgejo milestone edited,
    closed or deleted with no issue activity near it is picked up by the
    full read each repository gets about every hour. `forges[].lastReadAt`
    says how recent the list is.

    `openCount` and `closedCount` count issues only, pull requests not
    included, as the milestone's issues list does.

    Args:
        forge (Forge | Unset):
        repository (str | Unset):
        state (ListMilestonesState | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MilestoneList]
     """


    kwargs = _get_kwargs(
        forge=forge,
repository=repository,
state=state,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    forge: Forge | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: ListMilestonesState | Unset = UNSET,

) -> Error | MilestoneList | None:
    """ List the milestones of every repository, open and closed

     Every milestone of the connected repositories, open and closed, with the
    facts to show it: title, description, state, due date, how many issues
    are open and closed, and when it last changed. A repository ignored for
    pull requests, or no longer tracked, is left out. A milestone with no
    open issues is listed with its closed count. The server states facts
    only: whether a milestone is overdue or done is for the caller to
    decide from `dueOn` and the counts.

    The server keeps the list. It reads each repository's milestones from
    the forge once, then keeps them current, so this request never reads a
    forge. GitHub sends a webhook for a milestone created, edited, closed,
    reopened or deleted, which is applied as it arrives, and for the issues
    in it, which moves the counts after a short delay. Forgejo has no
    webhook for a milestone itself, only for an issue or pull request
    gaining or losing one. Any issue or pull request event of a Forgejo
    repository, and a milestone event, marks its list stale, and the list
    is read again within a minute or two. A Forgejo milestone edited,
    closed or deleted with no issue activity near it is picked up by the
    full read each repository gets about every hour. `forges[].lastReadAt`
    says how recent the list is.

    `openCount` and `closedCount` count issues only, pull requests not
    included, as the milestone's issues list does.

    Args:
        forge (Forge | Unset):
        repository (str | Unset):
        state (ListMilestonesState | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MilestoneList
     """


    return sync_detailed(
        client=client,
forge=forge,
repository=repository,
state=state,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    forge: Forge | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: ListMilestonesState | Unset = UNSET,

) -> Response[Error | MilestoneList]:
    """ List the milestones of every repository, open and closed

     Every milestone of the connected repositories, open and closed, with the
    facts to show it: title, description, state, due date, how many issues
    are open and closed, and when it last changed. A repository ignored for
    pull requests, or no longer tracked, is left out. A milestone with no
    open issues is listed with its closed count. The server states facts
    only: whether a milestone is overdue or done is for the caller to
    decide from `dueOn` and the counts.

    The server keeps the list. It reads each repository's milestones from
    the forge once, then keeps them current, so this request never reads a
    forge. GitHub sends a webhook for a milestone created, edited, closed,
    reopened or deleted, which is applied as it arrives, and for the issues
    in it, which moves the counts after a short delay. Forgejo has no
    webhook for a milestone itself, only for an issue or pull request
    gaining or losing one. Any issue or pull request event of a Forgejo
    repository, and a milestone event, marks its list stale, and the list
    is read again within a minute or two. A Forgejo milestone edited,
    closed or deleted with no issue activity near it is picked up by the
    full read each repository gets about every hour. `forges[].lastReadAt`
    says how recent the list is.

    `openCount` and `closedCount` count issues only, pull requests not
    included, as the milestone's issues list does.

    Args:
        forge (Forge | Unset):
        repository (str | Unset):
        state (ListMilestonesState | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MilestoneList]
     """


    kwargs = _get_kwargs(
        forge=forge,
repository=repository,
state=state,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    forge: Forge | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: ListMilestonesState | Unset = UNSET,

) -> Error | MilestoneList | None:
    """ List the milestones of every repository, open and closed

     Every milestone of the connected repositories, open and closed, with the
    facts to show it: title, description, state, due date, how many issues
    are open and closed, and when it last changed. A repository ignored for
    pull requests, or no longer tracked, is left out. A milestone with no
    open issues is listed with its closed count. The server states facts
    only: whether a milestone is overdue or done is for the caller to
    decide from `dueOn` and the counts.

    The server keeps the list. It reads each repository's milestones from
    the forge once, then keeps them current, so this request never reads a
    forge. GitHub sends a webhook for a milestone created, edited, closed,
    reopened or deleted, which is applied as it arrives, and for the issues
    in it, which moves the counts after a short delay. Forgejo has no
    webhook for a milestone itself, only for an issue or pull request
    gaining or losing one. Any issue or pull request event of a Forgejo
    repository, and a milestone event, marks its list stale, and the list
    is read again within a minute or two. A Forgejo milestone edited,
    closed or deleted with no issue activity near it is picked up by the
    full read each repository gets about every hour. `forges[].lastReadAt`
    says how recent the list is.

    `openCount` and `closedCount` count issues only, pull requests not
    included, as the milestone's issues list does.

    Args:
        forge (Forge | Unset):
        repository (str | Unset):
        state (ListMilestonesState | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MilestoneList
     """


    return (await asyncio_detailed(
        client=client,
forge=forge,
repository=repository,
state=state,

    )).parsed
