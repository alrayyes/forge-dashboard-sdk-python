from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.installation_show_request import InstallationShowRequest
from ...models.installation_show_response import InstallationShowResponse
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: InstallationShowRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/settings/installations/{id}".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | InstallationShowResponse | None:
    if response.status_code == 200:
        response_200 = InstallationShowResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | InstallationShowResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: InstallationShowRequest,

) -> Response[Error | InstallationShowResponse]:
    """ Show a saved GitHub App installation on the board, or hide it

     The "Show on board" tick on a saved installation. It applies at once:
    the running sources are rebuilt before this answers, so reads use
    every installation that is shown, enabled and not suspended, and skip
    the rest. A hidden installation stays saved and listed. Lifting a
    GitHub suspension doesn't show it again.

    Args:
        id (int):
        body (InstallationShowRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InstallationShowResponse]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient,
    body: InstallationShowRequest,

) -> Error | InstallationShowResponse | None:
    """ Show a saved GitHub App installation on the board, or hide it

     The "Show on board" tick on a saved installation. It applies at once:
    the running sources are rebuilt before this answers, so reads use
    every installation that is shown, enabled and not suspended, and skip
    the rest. A hidden installation stays saved and listed. Lifting a
    GitHub suspension doesn't show it again.

    Args:
        id (int):
        body (InstallationShowRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InstallationShowResponse
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: InstallationShowRequest,

) -> Response[Error | InstallationShowResponse]:
    """ Show a saved GitHub App installation on the board, or hide it

     The "Show on board" tick on a saved installation. It applies at once:
    the running sources are rebuilt before this answers, so reads use
    every installation that is shown, enabled and not suspended, and skip
    the rest. A hidden installation stays saved and listed. Lifting a
    GitHub suspension doesn't show it again.

    Args:
        id (int):
        body (InstallationShowRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InstallationShowResponse]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
    body: InstallationShowRequest,

) -> Error | InstallationShowResponse | None:
    """ Show a saved GitHub App installation on the board, or hide it

     The "Show on board" tick on a saved installation. It applies at once:
    the running sources are rebuilt before this answers, so reads use
    every installation that is shown, enabled and not suspended, and skip
    the rest. A hidden installation stays saved and listed. Lifting a
    GitHub suspension doesn't show it again.

    Args:
        id (int):
        body (InstallationShowRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InstallationShowResponse
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
