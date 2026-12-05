from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.git_hub_app_change import GitHubAppChange
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/connections/github/app",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GitHubAppChange | None:
    if response.status_code == 200:
        response_200 = GitHubAppChange.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GitHubAppChange]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GitHubAppChange]:
    """ Remove the app saved in the board

     Forgets the saved app with its client secret, private key and webhook
    secret, so the server's `GITHUB_APP_*` variables apply again, or no
    app if there are none. With no saved app it changes nothing and
    answers 200 the same way. Nothing is deleted or uninstalled on GitHub.

    The answer is `GitHubAppChange`, and the app it reports is in effect
    already: no restart. When the app's ID changes (the server's app is a
    different one, or there is none), or the saved app could not be read,
    the linked GitHub sign-in and the installations belonged to the old
    app and are removed together with it, in one step. `signInRemoved` is
    `true` when a sign-in was linked and is now gone. `revoked` says
    whether GitHub confirmed revoking the sign-in's grant (`false` when it
    refused or could not be reached, so the grant may still be live and is
    worth checking on GitHub; `null` when no revocation was tried: there
    was no sign-in, or no app in effect to revoke it as). Removing a saved
    app that has the server's own ID keeps both, and `signInRemoved` is
    `false`. If the answer is a 500, nothing was half done: send the
    request again.

    A signed-in browser session only: a personal API token is refused
    with 403.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GitHubAppChange]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | GitHubAppChange | None:
    """ Remove the app saved in the board

     Forgets the saved app with its client secret, private key and webhook
    secret, so the server's `GITHUB_APP_*` variables apply again, or no
    app if there are none. With no saved app it changes nothing and
    answers 200 the same way. Nothing is deleted or uninstalled on GitHub.

    The answer is `GitHubAppChange`, and the app it reports is in effect
    already: no restart. When the app's ID changes (the server's app is a
    different one, or there is none), or the saved app could not be read,
    the linked GitHub sign-in and the installations belonged to the old
    app and are removed together with it, in one step. `signInRemoved` is
    `true` when a sign-in was linked and is now gone. `revoked` says
    whether GitHub confirmed revoking the sign-in's grant (`false` when it
    refused or could not be reached, so the grant may still be live and is
    worth checking on GitHub; `null` when no revocation was tried: there
    was no sign-in, or no app in effect to revoke it as). Removing a saved
    app that has the server's own ID keeps both, and `signInRemoved` is
    `false`. If the answer is a 500, nothing was half done: send the
    request again.

    A signed-in browser session only: a personal API token is refused
    with 403.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GitHubAppChange
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GitHubAppChange]:
    """ Remove the app saved in the board

     Forgets the saved app with its client secret, private key and webhook
    secret, so the server's `GITHUB_APP_*` variables apply again, or no
    app if there are none. With no saved app it changes nothing and
    answers 200 the same way. Nothing is deleted or uninstalled on GitHub.

    The answer is `GitHubAppChange`, and the app it reports is in effect
    already: no restart. When the app's ID changes (the server's app is a
    different one, or there is none), or the saved app could not be read,
    the linked GitHub sign-in and the installations belonged to the old
    app and are removed together with it, in one step. `signInRemoved` is
    `true` when a sign-in was linked and is now gone. `revoked` says
    whether GitHub confirmed revoking the sign-in's grant (`false` when it
    refused or could not be reached, so the grant may still be live and is
    worth checking on GitHub; `null` when no revocation was tried: there
    was no sign-in, or no app in effect to revoke it as). Removing a saved
    app that has the server's own ID keeps both, and `signInRemoved` is
    `false`. If the answer is a 500, nothing was half done: send the
    request again.

    A signed-in browser session only: a personal API token is refused
    with 403.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GitHubAppChange]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | GitHubAppChange | None:
    """ Remove the app saved in the board

     Forgets the saved app with its client secret, private key and webhook
    secret, so the server's `GITHUB_APP_*` variables apply again, or no
    app if there are none. With no saved app it changes nothing and
    answers 200 the same way. Nothing is deleted or uninstalled on GitHub.

    The answer is `GitHubAppChange`, and the app it reports is in effect
    already: no restart. When the app's ID changes (the server's app is a
    different one, or there is none), or the saved app could not be read,
    the linked GitHub sign-in and the installations belonged to the old
    app and are removed together with it, in one step. `signInRemoved` is
    `true` when a sign-in was linked and is now gone. `revoked` says
    whether GitHub confirmed revoking the sign-in's grant (`false` when it
    refused or could not be reached, so the grant may still be live and is
    worth checking on GitHub; `null` when no revocation was tried: there
    was no sign-in, or no app in effect to revoke it as). Removing a saved
    app that has the server's own ID keeps both, and `signInRemoved` is
    `false`. If the answer is a 500, nothing was half done: send the
    request again.

    A signed-in browser session only: a personal API token is refused
    with 403.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GitHubAppChange
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
