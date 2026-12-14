from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.board_facts import BoardFacts
from ...models.dashboard import Dashboard
from ...models.error import Error
from ...models.restarting_event import RestartingEvent
from ...models.run_event import RunEvent
from ...models.subject_event import SubjectEvent
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    include_drafts: bool | Unset = False,
    include_hidden: bool | Unset = False,
    sid: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["includeDrafts"] = include_drafts

    params["includeHidden"] = include_hidden

    params["sid"] = sid


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/dashboard/stream",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error | None:
    if response.status_code == 200:
        def _parse_response_200(data: object) -> BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = Dashboard.from_dict(data)



                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_1 = SubjectEvent.from_dict(data)



                return response_200_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_2 = BoardFacts.from_dict(data)



                return response_200_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_3 = RunEvent.from_dict(data)



                return response_200_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_4 = RestartingEvent.from_dict(data)



            return response_200_type_4

        response_200 = _parse_response_200(response.text)

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    include_drafts: bool | Unset = False,
    include_hidden: bool | Unset = False,
    sid: str | Unset = UNSET,

) -> Response[BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error]:
    """ Server-Sent Events stream of the signed-in user's own dashboard

     Pushes a fresh snapshot every time this user's background
    refresh produces one — most notably right after a verified
    webhook delivery (see the webhooks tag) triggers an immediate
    one, which is what turns that into a live update instead of
    something only the next scheduled refresh picks up.

    The whole snapshot is the first message on every connection, so a
    client that connects or reconnects starts from the full board. It is
    the only default message: after it, the stream sends what changed as
    named events, in the shape GET /api/v1/dashboard lists the same
    things in. A refresh that changed no subject sends no event.

    - A `subject` event for each pull request, issue or main branch that
      is new, changed, or no longer listed (`removed`). One event changes
      one subject, so a change to several sends several. A subject that
      stops matching this connection's `includeDrafts` or
      `includeHidden` is sent as removed, and one that starts matching
      is sent as changed.
    - A `board` event when something that belongs to no single subject
      changed: forge health, counts, repositories, rate limits, queued
      actions, auto-merged pull requests.

    Each connection is told what differs from what it was last sent, not
    from the previous snapshot. A client that reads slowly may miss whole
    snapshots, but never a change: the next events carry every difference.
    A snapshot older than one already sent on the connection is dropped, so
    a subject never goes back to an earlier state. Before this change the
    whole snapshot followed every change as a default message, so a client
    that listens only for default messages no longer sees updates after the
    first and must follow the named events. The poll below still reads the
    whole board.

    The frontend's own 30-second poll against GET /api/v1/dashboard
    keeps running unconditionally, connected or not — a browser or
    proxy that can't hold an SSE connection open just never
    benefits from this, rather than the dashboard going stale
    silently.

    `includeDrafts` is read once, when the connection opens, and
    applies to every event on it. A client that changes its mind
    reconnects with the new value.

    A client that passes `sid` can also follow the job lists of the
    pull requests and default branches it has open, through
    `POST /api/v1/dashboard/stream/watch`. Each list arrives as named
    `run` events on this stream, one for each workflow run attempt, so a
    client that only listens for default messages never sees one. A
    reconnect reuses the same `sid` with nothing watched, so the client
    sends its watch again.

    Args:
        include_drafts (bool | Unset):  Default: False.
        include_hidden (bool | Unset):  Default: False.
        sid (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error]
     """


    kwargs = _get_kwargs(
        include_drafts=include_drafts,
include_hidden=include_hidden,
sid=sid,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    include_drafts: bool | Unset = False,
    include_hidden: bool | Unset = False,
    sid: str | Unset = UNSET,

) -> BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error | None:
    """ Server-Sent Events stream of the signed-in user's own dashboard

     Pushes a fresh snapshot every time this user's background
    refresh produces one — most notably right after a verified
    webhook delivery (see the webhooks tag) triggers an immediate
    one, which is what turns that into a live update instead of
    something only the next scheduled refresh picks up.

    The whole snapshot is the first message on every connection, so a
    client that connects or reconnects starts from the full board. It is
    the only default message: after it, the stream sends what changed as
    named events, in the shape GET /api/v1/dashboard lists the same
    things in. A refresh that changed no subject sends no event.

    - A `subject` event for each pull request, issue or main branch that
      is new, changed, or no longer listed (`removed`). One event changes
      one subject, so a change to several sends several. A subject that
      stops matching this connection's `includeDrafts` or
      `includeHidden` is sent as removed, and one that starts matching
      is sent as changed.
    - A `board` event when something that belongs to no single subject
      changed: forge health, counts, repositories, rate limits, queued
      actions, auto-merged pull requests.

    Each connection is told what differs from what it was last sent, not
    from the previous snapshot. A client that reads slowly may miss whole
    snapshots, but never a change: the next events carry every difference.
    A snapshot older than one already sent on the connection is dropped, so
    a subject never goes back to an earlier state. Before this change the
    whole snapshot followed every change as a default message, so a client
    that listens only for default messages no longer sees updates after the
    first and must follow the named events. The poll below still reads the
    whole board.

    The frontend's own 30-second poll against GET /api/v1/dashboard
    keeps running unconditionally, connected or not — a browser or
    proxy that can't hold an SSE connection open just never
    benefits from this, rather than the dashboard going stale
    silently.

    `includeDrafts` is read once, when the connection opens, and
    applies to every event on it. A client that changes its mind
    reconnects with the new value.

    A client that passes `sid` can also follow the job lists of the
    pull requests and default branches it has open, through
    `POST /api/v1/dashboard/stream/watch`. Each list arrives as named
    `run` events on this stream, one for each workflow run attempt, so a
    client that only listens for default messages never sees one. A
    reconnect reuses the same `sid` with nothing watched, so the client
    sends its watch again.

    Args:
        include_drafts (bool | Unset):  Default: False.
        include_hidden (bool | Unset):  Default: False.
        sid (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error
     """


    return sync_detailed(
        client=client,
include_drafts=include_drafts,
include_hidden=include_hidden,
sid=sid,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    include_drafts: bool | Unset = False,
    include_hidden: bool | Unset = False,
    sid: str | Unset = UNSET,

) -> Response[BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error]:
    """ Server-Sent Events stream of the signed-in user's own dashboard

     Pushes a fresh snapshot every time this user's background
    refresh produces one — most notably right after a verified
    webhook delivery (see the webhooks tag) triggers an immediate
    one, which is what turns that into a live update instead of
    something only the next scheduled refresh picks up.

    The whole snapshot is the first message on every connection, so a
    client that connects or reconnects starts from the full board. It is
    the only default message: after it, the stream sends what changed as
    named events, in the shape GET /api/v1/dashboard lists the same
    things in. A refresh that changed no subject sends no event.

    - A `subject` event for each pull request, issue or main branch that
      is new, changed, or no longer listed (`removed`). One event changes
      one subject, so a change to several sends several. A subject that
      stops matching this connection's `includeDrafts` or
      `includeHidden` is sent as removed, and one that starts matching
      is sent as changed.
    - A `board` event when something that belongs to no single subject
      changed: forge health, counts, repositories, rate limits, queued
      actions, auto-merged pull requests.

    Each connection is told what differs from what it was last sent, not
    from the previous snapshot. A client that reads slowly may miss whole
    snapshots, but never a change: the next events carry every difference.
    A snapshot older than one already sent on the connection is dropped, so
    a subject never goes back to an earlier state. Before this change the
    whole snapshot followed every change as a default message, so a client
    that listens only for default messages no longer sees updates after the
    first and must follow the named events. The poll below still reads the
    whole board.

    The frontend's own 30-second poll against GET /api/v1/dashboard
    keeps running unconditionally, connected or not — a browser or
    proxy that can't hold an SSE connection open just never
    benefits from this, rather than the dashboard going stale
    silently.

    `includeDrafts` is read once, when the connection opens, and
    applies to every event on it. A client that changes its mind
    reconnects with the new value.

    A client that passes `sid` can also follow the job lists of the
    pull requests and default branches it has open, through
    `POST /api/v1/dashboard/stream/watch`. Each list arrives as named
    `run` events on this stream, one for each workflow run attempt, so a
    client that only listens for default messages never sees one. A
    reconnect reuses the same `sid` with nothing watched, so the client
    sends its watch again.

    Args:
        include_drafts (bool | Unset):  Default: False.
        include_hidden (bool | Unset):  Default: False.
        sid (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error]
     """


    kwargs = _get_kwargs(
        include_drafts=include_drafts,
include_hidden=include_hidden,
sid=sid,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    include_drafts: bool | Unset = False,
    include_hidden: bool | Unset = False,
    sid: str | Unset = UNSET,

) -> BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error | None:
    """ Server-Sent Events stream of the signed-in user's own dashboard

     Pushes a fresh snapshot every time this user's background
    refresh produces one — most notably right after a verified
    webhook delivery (see the webhooks tag) triggers an immediate
    one, which is what turns that into a live update instead of
    something only the next scheduled refresh picks up.

    The whole snapshot is the first message on every connection, so a
    client that connects or reconnects starts from the full board. It is
    the only default message: after it, the stream sends what changed as
    named events, in the shape GET /api/v1/dashboard lists the same
    things in. A refresh that changed no subject sends no event.

    - A `subject` event for each pull request, issue or main branch that
      is new, changed, or no longer listed (`removed`). One event changes
      one subject, so a change to several sends several. A subject that
      stops matching this connection's `includeDrafts` or
      `includeHidden` is sent as removed, and one that starts matching
      is sent as changed.
    - A `board` event when something that belongs to no single subject
      changed: forge health, counts, repositories, rate limits, queued
      actions, auto-merged pull requests.

    Each connection is told what differs from what it was last sent, not
    from the previous snapshot. A client that reads slowly may miss whole
    snapshots, but never a change: the next events carry every difference.
    A snapshot older than one already sent on the connection is dropped, so
    a subject never goes back to an earlier state. Before this change the
    whole snapshot followed every change as a default message, so a client
    that listens only for default messages no longer sees updates after the
    first and must follow the named events. The poll below still reads the
    whole board.

    The frontend's own 30-second poll against GET /api/v1/dashboard
    keeps running unconditionally, connected or not — a browser or
    proxy that can't hold an SSE connection open just never
    benefits from this, rather than the dashboard going stale
    silently.

    `includeDrafts` is read once, when the connection opens, and
    applies to every event on it. A client that changes its mind
    reconnects with the new value.

    A client that passes `sid` can also follow the job lists of the
    pull requests and default branches it has open, through
    `POST /api/v1/dashboard/stream/watch`. Each list arrives as named
    `run` events on this stream, one for each workflow run attempt, so a
    client that only listens for default messages never sees one. A
    reconnect reuses the same `sid` with nothing watched, so the client
    sends its watch again.

    Args:
        include_drafts (bool | Unset):  Default: False.
        include_hidden (bool | Unset):  Default: False.
        sid (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BoardFacts | Dashboard | RestartingEvent | RunEvent | SubjectEvent | Error
     """


    return (await asyncio_detailed(
        client=client,
include_drafts=include_drafts,
include_hidden=include_hidden,
sid=sid,

    )).parsed
