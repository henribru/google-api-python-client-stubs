import collections.abc
import typing

import httplib2

import googleapiclient.discovery
import googleapiclient.http

from .schemas import *

_list = list

@typing.type_check_only
class TravelImpactModelResource(googleapiclient.discovery.Resource):
    @typing.type_check_only
    class FlightsResource(googleapiclient.discovery.Resource):
        def computeDetailedFlightEmissions(
            self, *, body: ComputeDetailedFlightEmissionsRequest, **kwargs: typing.Any
        ) -> ComputeDetailedFlightEmissionsResponseHttpRequest: ...
        def computeFlightEmissions(
            self, *, body: ComputeFlightEmissionsRequest, **kwargs: typing.Any
        ) -> ComputeFlightEmissionsResponseHttpRequest: ...
        def computeScope3DetailedFlightEmissions(
            self,
            *,
            body: ComputeScope3DetailedFlightEmissionsRequest,
            **kwargs: typing.Any,
        ) -> ComputeScope3DetailedFlightEmissionsResponseHttpRequest: ...
        def computeScope3FlightEmissions(
            self, *, body: ComputeScope3FlightEmissionsRequest, **kwargs: typing.Any
        ) -> ComputeScope3FlightEmissionsResponseHttpRequest: ...
        def computeTypicalFlightEmissions(
            self, *, body: ComputeTypicalFlightEmissionsRequest, **kwargs: typing.Any
        ) -> ComputeTypicalFlightEmissionsResponseHttpRequest: ...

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
    def flights(self) -> FlightsResource: ...

@typing.type_check_only
class ComputeDetailedFlightEmissionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ComputeDetailedFlightEmissionsResponse: ...

@typing.type_check_only
class ComputeFlightEmissionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ComputeFlightEmissionsResponse: ...

@typing.type_check_only
class ComputeScope3DetailedFlightEmissionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ComputeScope3DetailedFlightEmissionsResponse: ...

@typing.type_check_only
class ComputeScope3FlightEmissionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ComputeScope3FlightEmissionsResponse: ...

@typing.type_check_only
class ComputeTypicalFlightEmissionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ComputeTypicalFlightEmissionsResponse: ...
