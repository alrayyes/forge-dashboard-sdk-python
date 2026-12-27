from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    code: str | Unset = UNSET,
    state: str | Unset = UNSET,
    error: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["code"] = code

    params["state"] = state

    params["error"] = error


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/connections/github/callback",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
    if response.status_code == 303:
        response_303 = cast(Any, None)
        return response_303

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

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
    *,
    client: AuthenticatedClient,
    code: str | Unset = UNSET,
    state: str | Unset = UNSET,
    error: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ GitHub's redirect back after consent

     Checks `state` (single use, ten minutes), exchanges `code` with the
    PKCE verifier, reads the account's login, stores the token pair
    encrypted, saves the App's installations the account already has
    (`GET /user/installations`), and redirects the browser to the page the
    sign-in was started from. Anything that goes wrong before the tokens
    are stored stores nothing and redirects there with an error code.

    A suspended installation is saved as suspended, which reads skip. One
    saved already keeps whether it is enabled, except that a suspended one
    GitHub no longer lists as suspended is enabled again. When the
    installations can't be listed or saved, the account stays linked and
    the browser goes there with `installations_unavailable`; the next `GET
    /api/v1/setup` that can list them saves them. After a server restart
    that read saves only installations no earlier listing had.

    Where the browser goes was fixed when the sign-in started
    (`returnTo`), held by the server with `state`; nothing in this request
    can change it. A sign-in started for `setup` goes to `/setup`, or
    `/setup?error=<code>`. One started for `settings` goes to
    `/settings.html#connections`, or
    `/settings.html?error=<code>&forge=github#connections`. One started
    for `account` goes to `/account.html`, or
    `/account.html?error=<code>&forge=github`. `<code>` is a
    `SetupErrorCode`. Every answer uses up the `state`, a denied consent
    included. When `state` is missing, unknown, used or older than ten
    minutes (or the server restarted, or the forge was disconnected,
    since), the browser goes to `/setup?error=<code>`, wherever the sign-in
    was started. A disconnect that lands while the code is being exchanged
    wins too: nothing is stored, and the browser goes to the page the
    sign-in was started from with `invalid_state`.

    For the browser holding setup for `github`, it finishes the sign-in
    started in that hold, and no other: the account becomes the owner, the
    app kept aside is saved and applied, sign-in by GitHub is turned on,
    a session starts and the hold ends. On an error the board still has no
    owner and the hold stays. If the app kept aside was asked to have a
    webhook, it is set then; when that fails the browser goes to
    `/setup?webhook=not_set`.

    The same address finishes a sign-in to the dashboard begun with
    `POST /api/v1/auth/oauth/{forge}/begin`, chosen by the state, and needs
    no session. It checks the browser holds the `__Host-fd_login` cookie of
    that attempt, exchanges the code, and reads the account. It saves
    nothing and revokes nothing. If the account's id, on Forgejo with its
    instance, is the one linked and opted in, it starts a session
    and redirects (303, `Referrer-Policy: no-referrer`) to the `next` page
    chosen at begin, else `/`. Anything else redirects to `/login.html` with
    `?error=<code>&forge=<forge>`: `access_denied`, `invalid_state`,
    `not_linked`, `not_available`, `no_account`, `exchange_failed`,
    `account_unreadable`, `forge_unreachable`, `rate_limited`,
    `grant_exists` (see `SetupErrorCode`; Forgejo only) or
    `internal`. `forge_unreachable` means the forge didn't answer, or
    answered with a server error. When the account is the linked one but
    the forge has rejected the link stored for it (a revoked or expired
    token), the session still starts, and the redirect goes to
    `/account.html?error=needs_reconnect&forge=<forge>`
    instead of `next`, so the Account page can say to sign in again. A sign-in's
    callback counts against the address's sign-in allowance
    (`AuthRateLimited`); past it the attempt is dropped and the redirect
    says `rate_limited`, not 429. A connection's callback isn't counted.

    Args:
        code (str | Unset):
        state (str | Unset):
        error (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        code=code,
state=state,
error=error,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    code: str | Unset = UNSET,
    state: str | Unset = UNSET,
    error: str | Unset = UNSET,

) -> Any | Error | None:
    """ GitHub's redirect back after consent

     Checks `state` (single use, ten minutes), exchanges `code` with the
    PKCE verifier, reads the account's login, stores the token pair
    encrypted, saves the App's installations the account already has
    (`GET /user/installations`), and redirects the browser to the page the
    sign-in was started from. Anything that goes wrong before the tokens
    are stored stores nothing and redirects there with an error code.

    A suspended installation is saved as suspended, which reads skip. One
    saved already keeps whether it is enabled, except that a suspended one
    GitHub no longer lists as suspended is enabled again. When the
    installations can't be listed or saved, the account stays linked and
    the browser goes there with `installations_unavailable`; the next `GET
    /api/v1/setup` that can list them saves them. After a server restart
    that read saves only installations no earlier listing had.

    Where the browser goes was fixed when the sign-in started
    (`returnTo`), held by the server with `state`; nothing in this request
    can change it. A sign-in started for `setup` goes to `/setup`, or
    `/setup?error=<code>`. One started for `settings` goes to
    `/settings.html#connections`, or
    `/settings.html?error=<code>&forge=github#connections`. One started
    for `account` goes to `/account.html`, or
    `/account.html?error=<code>&forge=github`. `<code>` is a
    `SetupErrorCode`. Every answer uses up the `state`, a denied consent
    included. When `state` is missing, unknown, used or older than ten
    minutes (or the server restarted, or the forge was disconnected,
    since), the browser goes to `/setup?error=<code>`, wherever the sign-in
    was started. A disconnect that lands while the code is being exchanged
    wins too: nothing is stored, and the browser goes to the page the
    sign-in was started from with `invalid_state`.

    For the browser holding setup for `github`, it finishes the sign-in
    started in that hold, and no other: the account becomes the owner, the
    app kept aside is saved and applied, sign-in by GitHub is turned on,
    a session starts and the hold ends. On an error the board still has no
    owner and the hold stays. If the app kept aside was asked to have a
    webhook, it is set then; when that fails the browser goes to
    `/setup?webhook=not_set`.

    The same address finishes a sign-in to the dashboard begun with
    `POST /api/v1/auth/oauth/{forge}/begin`, chosen by the state, and needs
    no session. It checks the browser holds the `__Host-fd_login` cookie of
    that attempt, exchanges the code, and reads the account. It saves
    nothing and revokes nothing. If the account's id, on Forgejo with its
    instance, is the one linked and opted in, it starts a session
    and redirects (303, `Referrer-Policy: no-referrer`) to the `next` page
    chosen at begin, else `/`. Anything else redirects to `/login.html` with
    `?error=<code>&forge=<forge>`: `access_denied`, `invalid_state`,
    `not_linked`, `not_available`, `no_account`, `exchange_failed`,
    `account_unreadable`, `forge_unreachable`, `rate_limited`,
    `grant_exists` (see `SetupErrorCode`; Forgejo only) or
    `internal`. `forge_unreachable` means the forge didn't answer, or
    answered with a server error. When the account is the linked one but
    the forge has rejected the link stored for it (a revoked or expired
    token), the session still starts, and the redirect goes to
    `/account.html?error=needs_reconnect&forge=<forge>`
    instead of `next`, so the Account page can say to sign in again. A sign-in's
    callback counts against the address's sign-in allowance
    (`AuthRateLimited`); past it the attempt is dropped and the redirect
    says `rate_limited`, not 429. A connection's callback isn't counted.

    Args:
        code (str | Unset):
        state (str | Unset):
        error (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
code=code,
state=state,
error=error,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    code: str | Unset = UNSET,
    state: str | Unset = UNSET,
    error: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ GitHub's redirect back after consent

     Checks `state` (single use, ten minutes), exchanges `code` with the
    PKCE verifier, reads the account's login, stores the token pair
    encrypted, saves the App's installations the account already has
    (`GET /user/installations`), and redirects the browser to the page the
    sign-in was started from. Anything that goes wrong before the tokens
    are stored stores nothing and redirects there with an error code.

    A suspended installation is saved as suspended, which reads skip. One
    saved already keeps whether it is enabled, except that a suspended one
    GitHub no longer lists as suspended is enabled again. When the
    installations can't be listed or saved, the account stays linked and
    the browser goes there with `installations_unavailable`; the next `GET
    /api/v1/setup` that can list them saves them. After a server restart
    that read saves only installations no earlier listing had.

    Where the browser goes was fixed when the sign-in started
    (`returnTo`), held by the server with `state`; nothing in this request
    can change it. A sign-in started for `setup` goes to `/setup`, or
    `/setup?error=<code>`. One started for `settings` goes to
    `/settings.html#connections`, or
    `/settings.html?error=<code>&forge=github#connections`. One started
    for `account` goes to `/account.html`, or
    `/account.html?error=<code>&forge=github`. `<code>` is a
    `SetupErrorCode`. Every answer uses up the `state`, a denied consent
    included. When `state` is missing, unknown, used or older than ten
    minutes (or the server restarted, or the forge was disconnected,
    since), the browser goes to `/setup?error=<code>`, wherever the sign-in
    was started. A disconnect that lands while the code is being exchanged
    wins too: nothing is stored, and the browser goes to the page the
    sign-in was started from with `invalid_state`.

    For the browser holding setup for `github`, it finishes the sign-in
    started in that hold, and no other: the account becomes the owner, the
    app kept aside is saved and applied, sign-in by GitHub is turned on,
    a session starts and the hold ends. On an error the board still has no
    owner and the hold stays. If the app kept aside was asked to have a
    webhook, it is set then; when that fails the browser goes to
    `/setup?webhook=not_set`.

    The same address finishes a sign-in to the dashboard begun with
    `POST /api/v1/auth/oauth/{forge}/begin`, chosen by the state, and needs
    no session. It checks the browser holds the `__Host-fd_login` cookie of
    that attempt, exchanges the code, and reads the account. It saves
    nothing and revokes nothing. If the account's id, on Forgejo with its
    instance, is the one linked and opted in, it starts a session
    and redirects (303, `Referrer-Policy: no-referrer`) to the `next` page
    chosen at begin, else `/`. Anything else redirects to `/login.html` with
    `?error=<code>&forge=<forge>`: `access_denied`, `invalid_state`,
    `not_linked`, `not_available`, `no_account`, `exchange_failed`,
    `account_unreadable`, `forge_unreachable`, `rate_limited`,
    `grant_exists` (see `SetupErrorCode`; Forgejo only) or
    `internal`. `forge_unreachable` means the forge didn't answer, or
    answered with a server error. When the account is the linked one but
    the forge has rejected the link stored for it (a revoked or expired
    token), the session still starts, and the redirect goes to
    `/account.html?error=needs_reconnect&forge=<forge>`
    instead of `next`, so the Account page can say to sign in again. A sign-in's
    callback counts against the address's sign-in allowance
    (`AuthRateLimited`); past it the attempt is dropped and the redirect
    says `rate_limited`, not 429. A connection's callback isn't counted.

    Args:
        code (str | Unset):
        state (str | Unset):
        error (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        code=code,
state=state,
error=error,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    code: str | Unset = UNSET,
    state: str | Unset = UNSET,
    error: str | Unset = UNSET,

) -> Any | Error | None:
    """ GitHub's redirect back after consent

     Checks `state` (single use, ten minutes), exchanges `code` with the
    PKCE verifier, reads the account's login, stores the token pair
    encrypted, saves the App's installations the account already has
    (`GET /user/installations`), and redirects the browser to the page the
    sign-in was started from. Anything that goes wrong before the tokens
    are stored stores nothing and redirects there with an error code.

    A suspended installation is saved as suspended, which reads skip. One
    saved already keeps whether it is enabled, except that a suspended one
    GitHub no longer lists as suspended is enabled again. When the
    installations can't be listed or saved, the account stays linked and
    the browser goes there with `installations_unavailable`; the next `GET
    /api/v1/setup` that can list them saves them. After a server restart
    that read saves only installations no earlier listing had.

    Where the browser goes was fixed when the sign-in started
    (`returnTo`), held by the server with `state`; nothing in this request
    can change it. A sign-in started for `setup` goes to `/setup`, or
    `/setup?error=<code>`. One started for `settings` goes to
    `/settings.html#connections`, or
    `/settings.html?error=<code>&forge=github#connections`. One started
    for `account` goes to `/account.html`, or
    `/account.html?error=<code>&forge=github`. `<code>` is a
    `SetupErrorCode`. Every answer uses up the `state`, a denied consent
    included. When `state` is missing, unknown, used or older than ten
    minutes (or the server restarted, or the forge was disconnected,
    since), the browser goes to `/setup?error=<code>`, wherever the sign-in
    was started. A disconnect that lands while the code is being exchanged
    wins too: nothing is stored, and the browser goes to the page the
    sign-in was started from with `invalid_state`.

    For the browser holding setup for `github`, it finishes the sign-in
    started in that hold, and no other: the account becomes the owner, the
    app kept aside is saved and applied, sign-in by GitHub is turned on,
    a session starts and the hold ends. On an error the board still has no
    owner and the hold stays. If the app kept aside was asked to have a
    webhook, it is set then; when that fails the browser goes to
    `/setup?webhook=not_set`.

    The same address finishes a sign-in to the dashboard begun with
    `POST /api/v1/auth/oauth/{forge}/begin`, chosen by the state, and needs
    no session. It checks the browser holds the `__Host-fd_login` cookie of
    that attempt, exchanges the code, and reads the account. It saves
    nothing and revokes nothing. If the account's id, on Forgejo with its
    instance, is the one linked and opted in, it starts a session
    and redirects (303, `Referrer-Policy: no-referrer`) to the `next` page
    chosen at begin, else `/`. Anything else redirects to `/login.html` with
    `?error=<code>&forge=<forge>`: `access_denied`, `invalid_state`,
    `not_linked`, `not_available`, `no_account`, `exchange_failed`,
    `account_unreadable`, `forge_unreachable`, `rate_limited`,
    `grant_exists` (see `SetupErrorCode`; Forgejo only) or
    `internal`. `forge_unreachable` means the forge didn't answer, or
    answered with a server error. When the account is the linked one but
    the forge has rejected the link stored for it (a revoked or expired
    token), the session still starts, and the redirect goes to
    `/account.html?error=needs_reconnect&forge=<forge>`
    instead of `next`, so the Account page can say to sign in again. A sign-in's
    callback counts against the address's sign-in allowance
    (`AuthRateLimited`); past it the attempt is dropped and the redirect
    says `rate_limited`, not 429. A connection's callback isn't counted.

    Args:
        code (str | Unset):
        state (str | Unset):
        error (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
code=code,
state=state,
error=error,

    )).parsed
