from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.connection_sign_in_request import ConnectionSignInRequest
from ...models.error import Error
from ...models.set_connection_sign_in_forge import SetConnectionSignInForge
from typing import cast



def _get_kwargs(
    forge: SetConnectionSignInForge,
    *,
    body: ConnectionSignInRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/connections/{forge}/sign-in".format(forge=quote(str(forge), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    forge: SetConnectionSignInForge,
    *,
    client: AuthenticatedClient,
    body: ConnectionSignInRequest,

) -> Response[Any | Error]:
    """ Allow, or stop allowing, sign-in with a connected forge account

     The per-forge opt-in for signing in to the dashboard with the account
    linked for that forge. Off for every new link, and reset when
    the forge is linked again. Turning it on needs the account id recorded
    at link time; a link from before that was recorded answers 409 and
    needs reconnecting. Turning it off answers 409 while it is the only way
    in: no other forge is on and no passkey is registered. A browser session
    only: a personal API token is refused with 403.

    Args:
        forge (SetConnectionSignInForge):
        body (ConnectionSignInRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        forge=forge,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    forge: SetConnectionSignInForge,
    *,
    client: AuthenticatedClient,
    body: ConnectionSignInRequest,

) -> Any | Error | None:
    """ Allow, or stop allowing, sign-in with a connected forge account

     The per-forge opt-in for signing in to the dashboard with the account
    linked for that forge. Off for every new link, and reset when
    the forge is linked again. Turning it on needs the account id recorded
    at link time; a link from before that was recorded answers 409 and
    needs reconnecting. Turning it off answers 409 while it is the only way
    in: no other forge is on and no passkey is registered. A browser session
    only: a personal API token is refused with 403.

    Args:
        forge (SetConnectionSignInForge):
        body (ConnectionSignInRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        forge=forge,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    forge: SetConnectionSignInForge,
    *,
    client: AuthenticatedClient,
    body: ConnectionSignInRequest,

) -> Response[Any | Error]:
    """ Allow, or stop allowing, sign-in with a connected forge account

     The per-forge opt-in for signing in to the dashboard with the account
    linked for that forge. Off for every new link, and reset when
    the forge is linked again. Turning it on needs the account id recorded
    at link time; a link from before that was recorded answers 409 and
    needs reconnecting. Turning it off answers 409 while it is the only way
    in: no other forge is on and no passkey is registered. A browser session
    only: a personal API token is refused with 403.

    Args:
        forge (SetConnectionSignInForge):
        body (ConnectionSignInRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        forge=forge,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    forge: SetConnectionSignInForge,
    *,
    client: AuthenticatedClient,
    body: ConnectionSignInRequest,

) -> Any | Error | None:
    """ Allow, or stop allowing, sign-in with a connected forge account

     The per-forge opt-in for signing in to the dashboard with the account
    linked for that forge. Off for every new link, and reset when
    the forge is linked again. Turning it on needs the account id recorded
    at link time; a link from before that was recorded answers 409 and
    needs reconnecting. Turning it off answers 409 while it is the only way
    in: no other forge is on and no passkey is registered. A browser session
    only: a personal API token is refused with 403.

    Args:
        forge (SetConnectionSignInForge):
        body (ConnectionSignInRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        forge=forge,
client=client,
body=body,

    )).parsed
