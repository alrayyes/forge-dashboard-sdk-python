from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.settings_request import SettingsRequest
from ...models.settings_response import SettingsResponse
from typing import cast



def _get_kwargs(
    *,
    body: SettingsRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/settings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SettingsResponse | None:
    if response.status_code == 200:
        response_200 = SettingsResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SettingsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SettingsRequest,

) -> Response[Error | SettingsResponse]:
    """ Save the signed-in user's forge configuration

     Changes only the fields the request sends. An omitted field, or one
    sent as `null`, keeps what is saved; an empty string, an empty list
    or `false` clears it. A blank token is the exception: it keeps the
    saved one too, since the browser is never shown the current value.
    The GitHub App installations change only when
    `githubAppInstallationId` is sent and differs from
    `previousGithubAppInstallationId`.

    When the save changes a token, a username, `forgejoUrl` or an
    installation, the dashboard rebuilds its forge connections and
    starts refreshing from them. Any other save keeps the running
    connections, and open dashboard streams are told the new choices.
    Two saves rebuild without such a change. One comes after any rebuild
    that failed, whatever asked for it. The other sends a token, a
    username, `forgejoUrl` or `githubAppInstallationId` while a GitHub
    App installation is in use, so a permission accepted on GitHub is
    read at once.

    The response holds what is saved afterwards, as a following
    `GET /api/v1/settings` reports it, so `githubAppInstallationId` can
    differ from the one sent.

    Saving a `forgejoUrl` that names another instance than the one the
    Forgejo choices were made on deletes those choices: the repositories
    ignored or set to auto-update, the armed auto-merges, the queued
    actions, and the hidden pull requests and webhook deliveries kept per
    repository. They are keyed by `owner/repo`, so they would otherwise
    act on a same-named repository of the new instance. The delete and
    the save are one transaction: a save that fails changes neither. The
    same address in another spelling (case, a default port, a trailing
    slash) keeps them, and so does a token refresh. GitHub's choices are
    never touched.

    Args:
        body (SettingsRequest): Changes the signed-in user's saved GitHub/Forgejo configuration. A
            property left out keeps what is saved, and an empty value clears it,
            except a blank `githubToken` or `forgejoToken`, which keeps the
            saved token. A user can have several GitHub App installations saved,
            and a client may not have read the latest list, so a save says what
            it changes: previousGithubAppInstallationId is the ID the client
            last saw saved, and githubAppInstallationId the one it wants in its
            place. When githubAppInstallationId is omitted, or the two are equal
            (an omitted previous one counting as 0), no installation changes.
            When they differ, the previous one is removed, if it is still saved,
            and no other. Then the new one, unless it is 0 or already saved,
            enabled or suspended, is added as the first. Sending the same save
            again changes nothing more. Adding an installation is rejected (400)
            if the server has no GitHub App configured (see
            SettingsResponse.githubAppConfigured). Theme isn't settable
            here at all — see PUT /api/v1/settings/theme.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SettingsResponse]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: SettingsRequest,

) -> Error | SettingsResponse | None:
    """ Save the signed-in user's forge configuration

     Changes only the fields the request sends. An omitted field, or one
    sent as `null`, keeps what is saved; an empty string, an empty list
    or `false` clears it. A blank token is the exception: it keeps the
    saved one too, since the browser is never shown the current value.
    The GitHub App installations change only when
    `githubAppInstallationId` is sent and differs from
    `previousGithubAppInstallationId`.

    When the save changes a token, a username, `forgejoUrl` or an
    installation, the dashboard rebuilds its forge connections and
    starts refreshing from them. Any other save keeps the running
    connections, and open dashboard streams are told the new choices.
    Two saves rebuild without such a change. One comes after any rebuild
    that failed, whatever asked for it. The other sends a token, a
    username, `forgejoUrl` or `githubAppInstallationId` while a GitHub
    App installation is in use, so a permission accepted on GitHub is
    read at once.

    The response holds what is saved afterwards, as a following
    `GET /api/v1/settings` reports it, so `githubAppInstallationId` can
    differ from the one sent.

    Saving a `forgejoUrl` that names another instance than the one the
    Forgejo choices were made on deletes those choices: the repositories
    ignored or set to auto-update, the armed auto-merges, the queued
    actions, and the hidden pull requests and webhook deliveries kept per
    repository. They are keyed by `owner/repo`, so they would otherwise
    act on a same-named repository of the new instance. The delete and
    the save are one transaction: a save that fails changes neither. The
    same address in another spelling (case, a default port, a trailing
    slash) keeps them, and so does a token refresh. GitHub's choices are
    never touched.

    Args:
        body (SettingsRequest): Changes the signed-in user's saved GitHub/Forgejo configuration. A
            property left out keeps what is saved, and an empty value clears it,
            except a blank `githubToken` or `forgejoToken`, which keeps the
            saved token. A user can have several GitHub App installations saved,
            and a client may not have read the latest list, so a save says what
            it changes: previousGithubAppInstallationId is the ID the client
            last saw saved, and githubAppInstallationId the one it wants in its
            place. When githubAppInstallationId is omitted, or the two are equal
            (an omitted previous one counting as 0), no installation changes.
            When they differ, the previous one is removed, if it is still saved,
            and no other. Then the new one, unless it is 0 or already saved,
            enabled or suspended, is added as the first. Sending the same save
            again changes nothing more. Adding an installation is rejected (400)
            if the server has no GitHub App configured (see
            SettingsResponse.githubAppConfigured). Theme isn't settable
            here at all — see PUT /api/v1/settings/theme.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SettingsResponse
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SettingsRequest,

) -> Response[Error | SettingsResponse]:
    """ Save the signed-in user's forge configuration

     Changes only the fields the request sends. An omitted field, or one
    sent as `null`, keeps what is saved; an empty string, an empty list
    or `false` clears it. A blank token is the exception: it keeps the
    saved one too, since the browser is never shown the current value.
    The GitHub App installations change only when
    `githubAppInstallationId` is sent and differs from
    `previousGithubAppInstallationId`.

    When the save changes a token, a username, `forgejoUrl` or an
    installation, the dashboard rebuilds its forge connections and
    starts refreshing from them. Any other save keeps the running
    connections, and open dashboard streams are told the new choices.
    Two saves rebuild without such a change. One comes after any rebuild
    that failed, whatever asked for it. The other sends a token, a
    username, `forgejoUrl` or `githubAppInstallationId` while a GitHub
    App installation is in use, so a permission accepted on GitHub is
    read at once.

    The response holds what is saved afterwards, as a following
    `GET /api/v1/settings` reports it, so `githubAppInstallationId` can
    differ from the one sent.

    Saving a `forgejoUrl` that names another instance than the one the
    Forgejo choices were made on deletes those choices: the repositories
    ignored or set to auto-update, the armed auto-merges, the queued
    actions, and the hidden pull requests and webhook deliveries kept per
    repository. They are keyed by `owner/repo`, so they would otherwise
    act on a same-named repository of the new instance. The delete and
    the save are one transaction: a save that fails changes neither. The
    same address in another spelling (case, a default port, a trailing
    slash) keeps them, and so does a token refresh. GitHub's choices are
    never touched.

    Args:
        body (SettingsRequest): Changes the signed-in user's saved GitHub/Forgejo configuration. A
            property left out keeps what is saved, and an empty value clears it,
            except a blank `githubToken` or `forgejoToken`, which keeps the
            saved token. A user can have several GitHub App installations saved,
            and a client may not have read the latest list, so a save says what
            it changes: previousGithubAppInstallationId is the ID the client
            last saw saved, and githubAppInstallationId the one it wants in its
            place. When githubAppInstallationId is omitted, or the two are equal
            (an omitted previous one counting as 0), no installation changes.
            When they differ, the previous one is removed, if it is still saved,
            and no other. Then the new one, unless it is 0 or already saved,
            enabled or suspended, is added as the first. Sending the same save
            again changes nothing more. Adding an installation is rejected (400)
            if the server has no GitHub App configured (see
            SettingsResponse.githubAppConfigured). Theme isn't settable
            here at all — see PUT /api/v1/settings/theme.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SettingsResponse]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SettingsRequest,

) -> Error | SettingsResponse | None:
    """ Save the signed-in user's forge configuration

     Changes only the fields the request sends. An omitted field, or one
    sent as `null`, keeps what is saved; an empty string, an empty list
    or `false` clears it. A blank token is the exception: it keeps the
    saved one too, since the browser is never shown the current value.
    The GitHub App installations change only when
    `githubAppInstallationId` is sent and differs from
    `previousGithubAppInstallationId`.

    When the save changes a token, a username, `forgejoUrl` or an
    installation, the dashboard rebuilds its forge connections and
    starts refreshing from them. Any other save keeps the running
    connections, and open dashboard streams are told the new choices.
    Two saves rebuild without such a change. One comes after any rebuild
    that failed, whatever asked for it. The other sends a token, a
    username, `forgejoUrl` or `githubAppInstallationId` while a GitHub
    App installation is in use, so a permission accepted on GitHub is
    read at once.

    The response holds what is saved afterwards, as a following
    `GET /api/v1/settings` reports it, so `githubAppInstallationId` can
    differ from the one sent.

    Saving a `forgejoUrl` that names another instance than the one the
    Forgejo choices were made on deletes those choices: the repositories
    ignored or set to auto-update, the armed auto-merges, the queued
    actions, and the hidden pull requests and webhook deliveries kept per
    repository. They are keyed by `owner/repo`, so they would otherwise
    act on a same-named repository of the new instance. The delete and
    the save are one transaction: a save that fails changes neither. The
    same address in another spelling (case, a default port, a trailing
    slash) keeps them, and so does a token refresh. GitHub's choices are
    never touched.

    Args:
        body (SettingsRequest): Changes the signed-in user's saved GitHub/Forgejo configuration. A
            property left out keeps what is saved, and an empty value clears it,
            except a blank `githubToken` or `forgejoToken`, which keeps the
            saved token. A user can have several GitHub App installations saved,
            and a client may not have read the latest list, so a save says what
            it changes: previousGithubAppInstallationId is the ID the client
            last saw saved, and githubAppInstallationId the one it wants in its
            place. When githubAppInstallationId is omitted, or the two are equal
            (an omitted previous one counting as 0), no installation changes.
            When they differ, the previous one is removed, if it is still saved,
            and no other. Then the new one, unless it is 0 or already saved,
            enabled or suspended, is added as the first. Sending the same save
            again changes nothing more. Adding an installation is rejected (400)
            if the server has no GitHub App configured (see
            SettingsResponse.githubAppConfigured). Theme isn't settable
            here at all — see PUT /api/v1/settings/theme.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SettingsResponse
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
