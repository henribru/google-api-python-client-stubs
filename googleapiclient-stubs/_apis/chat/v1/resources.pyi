import collections.abc
import typing

import httplib2

import googleapiclient.discovery
import googleapiclient.http

from .schemas import *

_list = list

@typing.type_check_only
class HangoutsChatResource(googleapiclient.discovery.Resource):
    @typing.type_check_only
    class CustomEmojisResource(googleapiclient.discovery.Resource):
        def create(
            self, *, body: CustomEmoji, **kwargs: typing.Any
        ) -> CustomEmojiHttpRequest: ...
        def delete(self, *, name: str, **kwargs: typing.Any) -> EmptyHttpRequest: ...
        def get(self, *, name: str, **kwargs: typing.Any) -> CustomEmojiHttpRequest: ...
        def list(
            self,
            *,
            filter: str | None = ...,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            **kwargs: typing.Any,
        ) -> ListCustomEmojisResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: ListCustomEmojisResponseHttpRequest,
            previous_response: ListCustomEmojisResponse,
        ) -> ListCustomEmojisResponseHttpRequest | None: ...

    @typing.type_check_only
    class MediaResource(googleapiclient.discovery.Resource):
        def download(
            self, *, resourceName: str, **kwargs: typing.Any
        ) -> MediaHttpRequest: ...
        def download_media(
            self, *, resourceName: str, **kwargs: typing.Any
        ) -> BytesHttpRequest: ...
        def upload(
            self, *, parent: str, body: UploadAttachmentRequest, **kwargs: typing.Any
        ) -> UploadAttachmentResponseHttpRequest: ...

    @typing.type_check_only
    class SpacesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class MembersResource(googleapiclient.discovery.Resource):
            def create(
                self,
                *,
                parent: str,
                body: Membership,
                useAdminAccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> MembershipHttpRequest: ...
            def delete(
                self,
                *,
                name: str,
                useAdminAccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> MembershipHttpRequest: ...
            def get(
                self,
                *,
                name: str,
                useAdminAccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> MembershipHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                showGroups: bool | None = ...,
                showInvited: bool | None = ...,
                useAdminAccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> ListMembershipsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListMembershipsResponseHttpRequest,
                previous_response: ListMembershipsResponse,
            ) -> ListMembershipsResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: Membership,
                updateMask: str | None = ...,
                useAdminAccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> MembershipHttpRequest: ...

        @typing.type_check_only
        class MessagePinsResource(googleapiclient.discovery.Resource):
            def create(
                self, *, parent: str, body: MessagePin, **kwargs: typing.Any
            ) -> MessagePinHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> EmptyHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListMessagePinsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListMessagePinsResponseHttpRequest,
                previous_response: ListMessagePinsResponse,
            ) -> ListMessagePinsResponseHttpRequest | None: ...

        @typing.type_check_only
        class MessagesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class AttachmentsResource(googleapiclient.discovery.Resource):
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> AttachmentHttpRequest: ...

            @typing.type_check_only
            class ReactionsResource(googleapiclient.discovery.Resource):
                def create(
                    self, *, parent: str, body: Reaction, **kwargs: typing.Any
                ) -> ReactionHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> EmptyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListReactionsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListReactionsResponseHttpRequest,
                    previous_response: ListReactionsResponse,
                ) -> ListReactionsResponseHttpRequest | None: ...

            def create(
                self,
                *,
                parent: str,
                body: Message,
                createMessageNotificationOptions_notificationType: typing.Literal[
                    "NOTIFICATION_TYPE_NONE",
                    "NOTIFICATION_TYPE_FORCE_NOTIFY",
                    "NOTIFICATION_TYPE_SILENT",
                ]
                | None = ...,
                messageId: str | None = ...,
                messageReplyOption: typing.Literal[
                    "MESSAGE_REPLY_OPTION_UNSPECIFIED",
                    "REPLY_MESSAGE_FALLBACK_TO_NEW_THREAD",
                    "REPLY_MESSAGE_OR_FAIL",
                ]
                | None = ...,
                requestId: str | None = ...,
                threadKey: str | None = ...,
                **kwargs: typing.Any,
            ) -> MessageHttpRequest: ...
            def delete(
                self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
            ) -> EmptyHttpRequest: ...
            def get(
                self,
                *,
                name: str,
                markupSyntax: typing.Literal[
                    "MARKUP_SYNTAX_UNSPECIFIED",
                    "MARKUP_SYNTAX_CHAT",
                    "MARKUP_SYNTAX_MARKDOWN",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> MessageHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                markupSyntax: typing.Literal[
                    "MARKUP_SYNTAX_UNSPECIFIED",
                    "MARKUP_SYNTAX_CHAT",
                    "MARKUP_SYNTAX_MARKDOWN",
                ]
                | None = ...,
                orderBy: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                showDeleted: bool | None = ...,
                **kwargs: typing.Any,
            ) -> ListMessagesResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListMessagesResponseHttpRequest,
                previous_response: ListMessagesResponse,
            ) -> ListMessagesResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: Message,
                allowMissing: bool | None = ...,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> MessageHttpRequest: ...
            def replaceCards(
                self,
                *,
                name: str,
                body: ReplaceMessageCardsRequest,
                **kwargs: typing.Any,
            ) -> ReplaceMessageCardsResponseHttpRequest: ...
            def search(
                self, *, parent: str, body: SearchMessagesRequest, **kwargs: typing.Any
            ) -> SearchMessagesResponseHttpRequest: ...
            def search_next(
                self,
                previous_request: SearchMessagesResponseHttpRequest,
                previous_response: SearchMessagesResponse,
            ) -> SearchMessagesResponseHttpRequest | None: ...
            def update(
                self,
                *,
                name: str,
                body: Message,
                allowMissing: bool | None = ...,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> MessageHttpRequest: ...
            def attachments(self) -> AttachmentsResource: ...
            def reactions(self) -> ReactionsResource: ...

        @typing.type_check_only
        class SpaceEventsResource(googleapiclient.discovery.Resource):
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> SpaceEventHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListSpaceEventsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListSpaceEventsResponseHttpRequest,
                previous_response: ListSpaceEventsResponse,
            ) -> ListSpaceEventsResponseHttpRequest | None: ...

        def completeImport(
            self, *, name: str, body: CompleteImportSpaceRequest, **kwargs: typing.Any
        ) -> CompleteImportSpaceResponseHttpRequest: ...
        def create(
            self, *, body: Space, requestId: str | None = ..., **kwargs: typing.Any
        ) -> SpaceHttpRequest: ...
        def delete(
            self, *, name: str, useAdminAccess: bool | None = ..., **kwargs: typing.Any
        ) -> EmptyHttpRequest: ...
        def findDirectMessage(
            self, *, name: str | None = ..., **kwargs: typing.Any
        ) -> SpaceHttpRequest: ...
        def findGroupChats(
            self,
            *,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            spaceView: typing.Literal[
                "SPACE_VIEW_UNSPECIFIED",
                "SPACE_VIEW_RESOURCE_NAME_ONLY",
                "SPACE_VIEW_EXPANDED",
            ]
            | None = ...,
            users: str | _list[str] | None = ...,
            **kwargs: typing.Any,
        ) -> FindGroupChatsResponseHttpRequest: ...
        def findGroupChats_next(
            self,
            previous_request: FindGroupChatsResponseHttpRequest,
            previous_response: FindGroupChatsResponse,
        ) -> FindGroupChatsResponseHttpRequest | None: ...
        def get(
            self, *, name: str, useAdminAccess: bool | None = ..., **kwargs: typing.Any
        ) -> SpaceHttpRequest: ...
        def list(
            self,
            *,
            filter: str | None = ...,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            **kwargs: typing.Any,
        ) -> ListSpacesResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: ListSpacesResponseHttpRequest,
            previous_response: ListSpacesResponse,
        ) -> ListSpacesResponseHttpRequest | None: ...
        def patch(
            self,
            *,
            name: str,
            body: Space,
            updateMask: str | None = ...,
            useAdminAccess: bool | None = ...,
            **kwargs: typing.Any,
        ) -> SpaceHttpRequest: ...
        def search(
            self,
            *,
            orderBy: str | None = ...,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            query: str | None = ...,
            useAdminAccess: bool | None = ...,
            **kwargs: typing.Any,
        ) -> SearchSpacesResponseHttpRequest: ...
        def search_next(
            self,
            previous_request: SearchSpacesResponseHttpRequest,
            previous_response: SearchSpacesResponse,
        ) -> SearchSpacesResponseHttpRequest | None: ...
        def setup(
            self, *, body: SetUpSpaceRequest, **kwargs: typing.Any
        ) -> SpaceHttpRequest: ...
        def members(self) -> MembersResource: ...
        def messagePins(self) -> MessagePinsResource: ...
        def messages(self) -> MessagesResource: ...
        def spaceEvents(self) -> SpaceEventsResource: ...

    @typing.type_check_only
    class UsersResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class AvailabilityResource(googleapiclient.discovery.Resource):
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> AvailabilityHttpRequest: ...
            def markAsActive(
                self, *, name: str, body: MarkAsActiveRequest, **kwargs: typing.Any
            ) -> AvailabilityHttpRequest: ...
            def markAsAway(
                self, *, name: str, body: MarkAsAwayRequest, **kwargs: typing.Any
            ) -> AvailabilityHttpRequest: ...
            def markAsDoNotDisturb(
                self,
                *,
                name: str,
                body: MarkAsDoNotDisturbRequest,
                **kwargs: typing.Any,
            ) -> AvailabilityHttpRequest: ...
            def patch(
                self,
                *,
                name: str,
                body: Availability,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> AvailabilityHttpRequest: ...

        @typing.type_check_only
        class SectionsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class ItemsResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListSectionItemsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListSectionItemsResponseHttpRequest,
                    previous_response: ListSectionItemsResponse,
                ) -> ListSectionItemsResponseHttpRequest | None: ...
                def move(
                    self,
                    *,
                    name: str,
                    body: MoveSectionItemRequest,
                    **kwargs: typing.Any,
                ) -> MoveSectionItemResponseHttpRequest: ...

            def create(
                self, *, parent: str, body: GoogleChatV1Section, **kwargs: typing.Any
            ) -> GoogleChatV1SectionHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> EmptyHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListSectionsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListSectionsResponseHttpRequest,
                previous_response: ListSectionsResponse,
            ) -> ListSectionsResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: GoogleChatV1Section,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleChatV1SectionHttpRequest: ...
            def position(
                self, *, name: str, body: PositionSectionRequest, **kwargs: typing.Any
            ) -> PositionSectionResponseHttpRequest: ...
            def items(self) -> ItemsResource: ...

        @typing.type_check_only
        class SpacesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class SpaceNotificationSettingResource(googleapiclient.discovery.Resource):
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> SpaceNotificationSettingHttpRequest: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: SpaceNotificationSetting,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> SpaceNotificationSettingHttpRequest: ...

            @typing.type_check_only
            class ThreadsResource(googleapiclient.discovery.Resource):
                def getThreadReadState(
                    self, *, name: str, **kwargs: typing.Any
                ) -> ThreadReadStateHttpRequest: ...
                def updateThreadReadState(
                    self,
                    *,
                    name: str,
                    body: ThreadReadState,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ThreadReadStateHttpRequest: ...

            def getSpaceReadState(
                self, *, name: str, **kwargs: typing.Any
            ) -> SpaceReadStateHttpRequest: ...
            def updateSpaceReadState(
                self,
                *,
                name: str,
                body: SpaceReadState,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> SpaceReadStateHttpRequest: ...
            def spaceNotificationSetting(self) -> SpaceNotificationSettingResource: ...
            def threads(self) -> ThreadsResource: ...

        def availability(self) -> AvailabilityResource: ...
        def sections(self) -> SectionsResource: ...
        def spaces(self) -> SpacesResource: ...

    def new_batch_http_request(
        self,
        callback: collections.abc.Callable[
            [
                str,
                googleapiclient.http.HttpRequest,
                googleapiclient.errors.HttpError | None,
            ],
            typing.Any,
        ]
        | None = None,
    ) -> googleapiclient.http.BatchHttpRequest: ...
    def customEmojis(self) -> CustomEmojisResource: ...
    def media(self) -> MediaResource: ...
    def spaces(self) -> SpacesResource: ...
    def users(self) -> UsersResource: ...

@typing.type_check_only
class AttachmentHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Attachment: ...

@typing.type_check_only
class AvailabilityHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Availability: ...

@typing.type_check_only
class CompleteImportSpaceResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> CompleteImportSpaceResponse: ...

@typing.type_check_only
class CustomEmojiHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> CustomEmoji: ...

@typing.type_check_only
class EmptyHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Empty: ...

@typing.type_check_only
class FindGroupChatsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> FindGroupChatsResponse: ...

@typing.type_check_only
class GoogleChatV1SectionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleChatV1Section: ...

@typing.type_check_only
class ListCustomEmojisResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListCustomEmojisResponse: ...

@typing.type_check_only
class ListMembershipsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListMembershipsResponse: ...

@typing.type_check_only
class ListMessagePinsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListMessagePinsResponse: ...

@typing.type_check_only
class ListMessagesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListMessagesResponse: ...

@typing.type_check_only
class ListReactionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListReactionsResponse: ...

@typing.type_check_only
class ListSectionItemsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListSectionItemsResponse: ...

@typing.type_check_only
class ListSectionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListSectionsResponse: ...

@typing.type_check_only
class ListSpaceEventsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListSpaceEventsResponse: ...

@typing.type_check_only
class ListSpacesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListSpacesResponse: ...

@typing.type_check_only
class MediaHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Media: ...

@typing.type_check_only
class MembershipHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Membership: ...

@typing.type_check_only
class MessageHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Message: ...

@typing.type_check_only
class MessagePinHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> MessagePin: ...

@typing.type_check_only
class MoveSectionItemResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> MoveSectionItemResponse: ...

@typing.type_check_only
class PositionSectionResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> PositionSectionResponse: ...

@typing.type_check_only
class ReactionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Reaction: ...

@typing.type_check_only
class ReplaceMessageCardsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ReplaceMessageCardsResponse: ...

@typing.type_check_only
class SearchMessagesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SearchMessagesResponse: ...

@typing.type_check_only
class SearchSpacesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SearchSpacesResponse: ...

@typing.type_check_only
class SpaceHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Space: ...

@typing.type_check_only
class SpaceEventHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SpaceEvent: ...

@typing.type_check_only
class SpaceNotificationSettingHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SpaceNotificationSetting: ...

@typing.type_check_only
class SpaceReadStateHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SpaceReadState: ...

@typing.type_check_only
class ThreadReadStateHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ThreadReadState: ...

@typing.type_check_only
class UploadAttachmentResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> UploadAttachmentResponse: ...

@typing.type_check_only
class BytesHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> bytes: ...
