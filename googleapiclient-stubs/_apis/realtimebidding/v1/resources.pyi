import collections.abc
import typing

import httplib2

import googleapiclient.discovery
import googleapiclient.http

from .schemas import *

_list = list

@typing.type_check_only
class RealTimeBiddingResource(googleapiclient.discovery.Resource):
    @typing.type_check_only
    class BiddersResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class CreativesResource(googleapiclient.discovery.Resource):
            def list(
                self,
                *,
                parent: str,
                adCategoryTaxonomyOverride: typing.Literal[
                    "AD_CATEGORY_TAXONOMY_UNSPECIFIED",
                    "GOOGLE_AD_CATEGORY_TAXONOMY",
                    "IAB_CONTENT_1_0",
                    "IAB_CONTENT_2_2",
                ]
                | None = ...,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                view: typing.Literal[
                    "CREATIVE_VIEW_UNSPECIFIED", "SERVING_DECISION_ONLY", "FULL"
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> ListCreativesResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListCreativesResponseHttpRequest,
                previous_response: ListCreativesResponse,
            ) -> ListCreativesResponseHttpRequest | None: ...
            def watch(
                self, *, parent: str, body: WatchCreativesRequest, **kwargs: typing.Any
            ) -> WatchCreativesResponseHttpRequest: ...

        @typing.type_check_only
        class EndpointsResource(googleapiclient.discovery.Resource):
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> EndpointHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListEndpointsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListEndpointsResponseHttpRequest,
                previous_response: ListEndpointsResponse,
            ) -> ListEndpointsResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: Endpoint,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> EndpointHttpRequest: ...

        @typing.type_check_only
        class PretargetingConfigsResource(googleapiclient.discovery.Resource):
            def activate(
                self,
                *,
                name: str,
                body: ActivatePretargetingConfigRequest,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...
            def addTargetedApps(
                self,
                *,
                pretargetingConfig: str,
                body: AddTargetedAppsRequest,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...
            def addTargetedPublishers(
                self,
                *,
                pretargetingConfig: str,
                body: AddTargetedPublishersRequest,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...
            def addTargetedSites(
                self,
                *,
                pretargetingConfig: str,
                body: AddTargetedSitesRequest,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...
            def create(
                self, *, parent: str, body: PretargetingConfig, **kwargs: typing.Any
            ) -> PretargetingConfigHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> EmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> PretargetingConfigHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListPretargetingConfigsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListPretargetingConfigsResponseHttpRequest,
                previous_response: ListPretargetingConfigsResponse,
            ) -> ListPretargetingConfigsResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: PretargetingConfig,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...
            def removeTargetedApps(
                self,
                *,
                pretargetingConfig: str,
                body: RemoveTargetedAppsRequest,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...
            def removeTargetedPublishers(
                self,
                *,
                pretargetingConfig: str,
                body: RemoveTargetedPublishersRequest,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...
            def removeTargetedSites(
                self,
                *,
                pretargetingConfig: str,
                body: RemoveTargetedSitesRequest,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...
            def suspend(
                self,
                *,
                name: str,
                body: SuspendPretargetingConfigRequest,
                **kwargs: typing.Any,
            ) -> PretargetingConfigHttpRequest: ...

        @typing.type_check_only
        class PublisherConnectionsResource(googleapiclient.discovery.Resource):
            def batchApprove(
                self,
                *,
                parent: str,
                body: BatchApprovePublisherConnectionsRequest,
                **kwargs: typing.Any,
            ) -> BatchApprovePublisherConnectionsResponseHttpRequest: ...
            def batchReject(
                self,
                *,
                parent: str,
                body: BatchRejectPublisherConnectionsRequest,
                **kwargs: typing.Any,
            ) -> BatchRejectPublisherConnectionsResponseHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> PublisherConnectionHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                orderBy: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListPublisherConnectionsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListPublisherConnectionsResponseHttpRequest,
                previous_response: ListPublisherConnectionsResponse,
            ) -> ListPublisherConnectionsResponseHttpRequest | None: ...

        def get(self, *, name: str, **kwargs: typing.Any) -> BidderHttpRequest: ...
        def list(
            self,
            *,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            **kwargs: typing.Any,
        ) -> ListBiddersResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: ListBiddersResponseHttpRequest,
            previous_response: ListBiddersResponse,
        ) -> ListBiddersResponseHttpRequest | None: ...
        def creatives(self) -> CreativesResource: ...
        def endpoints(self) -> EndpointsResource: ...
        def pretargetingConfigs(self) -> PretargetingConfigsResource: ...
        def publisherConnections(self) -> PublisherConnectionsResource: ...

    @typing.type_check_only
    class BuyersResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class CreativesResource(googleapiclient.discovery.Resource):
            def addDeals(
                self, *, name: str, body: AddDealsRequest, **kwargs: typing.Any
            ) -> CreativeHttpRequest: ...
            def create(
                self, *, parent: str, body: Creative, **kwargs: typing.Any
            ) -> CreativeHttpRequest: ...
            def get(
                self,
                *,
                name: str,
                adCategoryTaxonomyOverride: typing.Literal[
                    "AD_CATEGORY_TAXONOMY_UNSPECIFIED",
                    "GOOGLE_AD_CATEGORY_TAXONOMY",
                    "IAB_CONTENT_1_0",
                    "IAB_CONTENT_2_2",
                ]
                | None = ...,
                view: typing.Literal[
                    "CREATIVE_VIEW_UNSPECIFIED", "SERVING_DECISION_ONLY", "FULL"
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> CreativeHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                adCategoryTaxonomyOverride: typing.Literal[
                    "AD_CATEGORY_TAXONOMY_UNSPECIFIED",
                    "GOOGLE_AD_CATEGORY_TAXONOMY",
                    "IAB_CONTENT_1_0",
                    "IAB_CONTENT_2_2",
                ]
                | None = ...,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                view: typing.Literal[
                    "CREATIVE_VIEW_UNSPECIFIED", "SERVING_DECISION_ONLY", "FULL"
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> ListCreativesResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListCreativesResponseHttpRequest,
                previous_response: ListCreativesResponse,
            ) -> ListCreativesResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: Creative,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> CreativeHttpRequest: ...

        @typing.type_check_only
        class UserListsResource(googleapiclient.discovery.Resource):
            def close(  # type: ignore[override]
                self, *, name: str, body: CloseUserListRequest, **kwargs: typing.Any
            ) -> UserListHttpRequest: ...
            def create(
                self, *, parent: str, body: UserList, **kwargs: typing.Any
            ) -> UserListHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> UserListHttpRequest: ...
            def getRemarketingTag(
                self, *, name: str, **kwargs: typing.Any
            ) -> GetRemarketingTagResponseHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListUserListsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListUserListsResponseHttpRequest,
                previous_response: ListUserListsResponse,
            ) -> ListUserListsResponseHttpRequest | None: ...
            def open(
                self, *, name: str, body: OpenUserListRequest, **kwargs: typing.Any
            ) -> UserListHttpRequest: ...
            def update(
                self, *, name: str, body: UserList, **kwargs: typing.Any
            ) -> UserListHttpRequest: ...

        def get(self, *, name: str, **kwargs: typing.Any) -> BuyerHttpRequest: ...
        def getRemarketingTag(
            self, *, name: str, **kwargs: typing.Any
        ) -> GetRemarketingTagResponseHttpRequest: ...
        def list(
            self,
            *,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            **kwargs: typing.Any,
        ) -> ListBuyersResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: ListBuyersResponseHttpRequest,
            previous_response: ListBuyersResponse,
        ) -> ListBuyersResponseHttpRequest | None: ...
        def creatives(self) -> CreativesResource: ...
        def userLists(self) -> UserListsResource: ...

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
    def bidders(self) -> BiddersResource: ...
    def buyers(self) -> BuyersResource: ...

@typing.type_check_only
class BatchApprovePublisherConnectionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchApprovePublisherConnectionsResponse: ...

@typing.type_check_only
class BatchRejectPublisherConnectionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchRejectPublisherConnectionsResponse: ...

@typing.type_check_only
class BidderHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Bidder: ...

@typing.type_check_only
class BuyerHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Buyer: ...

@typing.type_check_only
class CreativeHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Creative: ...

@typing.type_check_only
class EmptyHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Empty: ...

@typing.type_check_only
class EndpointHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Endpoint: ...

@typing.type_check_only
class GetRemarketingTagResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GetRemarketingTagResponse: ...

@typing.type_check_only
class ListBiddersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListBiddersResponse: ...

@typing.type_check_only
class ListBuyersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListBuyersResponse: ...

@typing.type_check_only
class ListCreativesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListCreativesResponse: ...

@typing.type_check_only
class ListEndpointsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListEndpointsResponse: ...

@typing.type_check_only
class ListPretargetingConfigsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListPretargetingConfigsResponse: ...

@typing.type_check_only
class ListPublisherConnectionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListPublisherConnectionsResponse: ...

@typing.type_check_only
class ListUserListsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListUserListsResponse: ...

@typing.type_check_only
class PretargetingConfigHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> PretargetingConfig: ...

@typing.type_check_only
class PublisherConnectionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> PublisherConnection: ...

@typing.type_check_only
class UserListHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> UserList: ...

@typing.type_check_only
class WatchCreativesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> WatchCreativesResponse: ...
