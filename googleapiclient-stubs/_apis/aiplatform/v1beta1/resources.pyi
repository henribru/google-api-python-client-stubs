import collections.abc
import typing

import httplib2

import googleapiclient.discovery
import googleapiclient.http

from .schemas import *

_list = list

@typing.type_check_only
class AiplatformResource(googleapiclient.discovery.Resource):
    @typing.type_check_only
    class AgentsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class AppsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class BatchPredictionJobsResource(googleapiclient.discovery.Resource):
        def create(
            self,
            *,
            body: GoogleCloudAiplatformV1beta1BatchPredictionJob,
            parent: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1BatchPredictionJobHttpRequest: ...
        def get(
            self, *, name: str, **kwargs: typing.Any
        ) -> GoogleCloudAiplatformV1beta1BatchPredictionJobHttpRequest: ...
        def list(
            self,
            *,
            filter: str | None = ...,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            parent: str | None = ...,
            readMask: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponseHttpRequest,
            previous_response: GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponse,
        ) -> (
            GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponseHttpRequest
            | None
        ): ...

    @typing.type_check_only
    class CollaborativeProjectsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class CustomJobsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class DataLabelingJobsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class DatasetsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class AnnotationSpecsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class DataItemsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class AnnotationsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def annotations(self) -> AnnotationsResource: ...
            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class DatasetVersionsResource(googleapiclient.discovery.Resource):
            def create(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1DatasetVersion,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def get(
                self, *, name: str, readMask: str | None = ..., **kwargs: typing.Any
            ) -> GoogleCloudAiplatformV1beta1DatasetVersionHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                orderBy: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                readMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1ListDatasetVersionsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleCloudAiplatformV1beta1ListDatasetVersionsResponseHttpRequest,
                previous_response: GoogleCloudAiplatformV1beta1ListDatasetVersionsResponse,
            ) -> (
                GoogleCloudAiplatformV1beta1ListDatasetVersionsResponseHttpRequest
                | None
            ): ...
            def patch(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1DatasetVersion,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1DatasetVersionHttpRequest: ...
            def restore(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        @typing.type_check_only
        class SavedQueriesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        def create(
            self,
            *,
            body: GoogleCloudAiplatformV1beta1Dataset,
            parent: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def delete(
            self, *, name: str, **kwargs: typing.Any
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def get(
            self, *, name: str, readMask: str | None = ..., **kwargs: typing.Any
        ) -> GoogleCloudAiplatformV1beta1DatasetHttpRequest: ...
        def list(
            self,
            *,
            filter: str | None = ...,
            orderBy: str | None = ...,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            parent: str | None = ...,
            readMask: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1ListDatasetsResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: GoogleCloudAiplatformV1beta1ListDatasetsResponseHttpRequest,
            previous_response: GoogleCloudAiplatformV1beta1ListDatasetsResponse,
        ) -> GoogleCloudAiplatformV1beta1ListDatasetsResponseHttpRequest | None: ...
        def patch(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1Dataset,
            updateMask: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1DatasetHttpRequest: ...
        def annotationSpecs(self) -> AnnotationSpecsResource: ...
        def dataItems(self) -> DataItemsResource: ...
        def datasetVersions(self) -> DatasetVersionsResource: ...
        def operations(self) -> OperationsResource: ...
        def savedQueries(self) -> SavedQueriesResource: ...

    @typing.type_check_only
    class DeploymentResourcePoolsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class EdgeDevicesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class EndpointsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class ChatResource(googleapiclient.discovery.Resource):
            def completions(
                self, *, endpoint: str, body: GoogleApiHttpBody, **kwargs: typing.Any
            ) -> GoogleApiHttpBodyHttpRequest: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def computeTokens(
            self,
            *,
            endpoint: str,
            body: GoogleCloudAiplatformV1beta1ComputeTokensRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1ComputeTokensResponseHttpRequest: ...
        def countTokens(
            self,
            *,
            endpoint: str,
            body: GoogleCloudAiplatformV1beta1CountTokensRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1CountTokensResponseHttpRequest: ...
        def fetchPredictOperation(
            self,
            *,
            endpoint: str,
            body: GoogleCloudAiplatformV1beta1FetchPredictOperationRequest,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def generateContent(
            self,
            *,
            model: str,
            body: GoogleCloudAiplatformV1beta1GenerateContentRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest: ...
        def predict(
            self,
            *,
            endpoint: str,
            body: GoogleCloudAiplatformV1beta1PredictRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1PredictResponseHttpRequest: ...
        def predictLongRunning(
            self,
            *,
            endpoint: str,
            body: GoogleCloudAiplatformV1beta1PredictLongRunningRequest,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def streamGenerateContent(
            self,
            *,
            model: str,
            body: GoogleCloudAiplatformV1beta1GenerateContentRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest: ...
        def chat(self) -> ChatResource: ...
        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class EvaluationItemsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class EvaluationMetricsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class EvaluationRunsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class EvaluationSetsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ExampleStoresResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ExtensionControllersResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ExtensionsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class FeatureGroupsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class FeatureMonitorsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class FeaturesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def featureMonitors(self) -> FeatureMonitorsResource: ...
        def features(self) -> FeaturesResource: ...
        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class FeatureOnlineStoresResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class FeatureViewsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def featureViews(self) -> FeatureViewsResource: ...
        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class FeaturestoresResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class EntityTypesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class FeaturesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def features(self) -> FeaturesResource: ...
            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def entityTypes(self) -> EntityTypesResource: ...
        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class HyperparameterTuningJobsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class IndexEndpointsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class IndexesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class InteractionsResource(googleapiclient.discovery.Resource):
        def cancel(
            self, *, name: str, **kwargs: typing.Any
        ) -> GenaiVertexV1beta1InteractionHttpRequest: ...
        def getPoll(
            self,
            *,
            name: str,
            includeInput: bool | None = ...,
            lastEventId: str | None = ...,
            stream: bool | None = ...,
            **kwargs: typing.Any,
        ) -> GenaiVertexV1beta1InteractionHttpRequest: ...
        def getStream(
            self,
            *,
            name: str,
            includeInput: bool | None = ...,
            lastEventId: str | None = ...,
            stream: bool | None = ...,
            **kwargs: typing.Any,
        ) -> GenaiVertexV1beta1InteractionStreamingEventHttpRequest: ...

    @typing.type_check_only
    class LearningSetsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class MediaResource(googleapiclient.discovery.Resource):
        def download(
            self,
            *,
            name: str,
            path: str | None = ...,
            processingConfig_outputMimeType: str | None = ...,
            **kwargs: typing.Any,
        ) -> GdataMediaHttpRequest: ...
        def download_media(
            self,
            *,
            name: str,
            path: str | None = ...,
            processingConfig_outputMimeType: str | None = ...,
            **kwargs: typing.Any,
        ) -> BytesHttpRequest: ...

    @typing.type_check_only
    class MemoryBanksResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class MemoriesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            @typing.type_check_only
            class RevisionsResource(googleapiclient.discovery.Resource):
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1MemoryRevisionHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest
                    | None
                ): ...

            def create(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1Memory,
                memoryId: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def generate(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1GenerateMemoriesRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleCloudAiplatformV1beta1MemoryHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                orderBy: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest,
                previous_response: GoogleCloudAiplatformV1beta1ListMemoriesResponse,
            ) -> GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1Memory,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def purge(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1PurgeMemoriesRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def retrieve(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1RetrieveMemoriesRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1RetrieveMemoriesResponseHttpRequest: ...
            def retrieveProfiles(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1RetrieveProfilesRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1RetrieveProfilesResponseHttpRequest: ...
            def rollback(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1RollbackMemoryRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def operations(self) -> OperationsResource: ...
            def revisions(self) -> RevisionsResource: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def ingestEvents(
            self,
            *,
            parent: str,
            body: GoogleCloudAiplatformV1beta1IngestEventsRequest,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def memories(self) -> MemoriesResource: ...
        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class MetadataStoresResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class ArtifactsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class ContextsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class ExecutionsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def artifacts(self) -> ArtifactsResource: ...
        def contexts(self) -> ContextsResource: ...
        def executions(self) -> ExecutionsResource: ...
        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class MigratableResourcesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ModelDeploymentMonitoringJobsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ModelMonitorsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ModelsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class EvaluationsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def evaluations(self) -> EvaluationsResource: ...
        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class NotebookExecutionJobsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class NotebookRuntimeTemplatesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class NotebookRuntimesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class OnlineEvaluatorsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class OperationsResource(googleapiclient.discovery.Resource):
        def cancel(
            self, *, name: str, **kwargs: typing.Any
        ) -> GoogleProtobufEmptyHttpRequest: ...
        def delete(
            self, *, name: str, **kwargs: typing.Any
        ) -> GoogleProtobufEmptyHttpRequest: ...
        def get(
            self, *, name: str, **kwargs: typing.Any
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def list(
            self,
            *,
            filter: str | None = ...,
            name: str | None = ...,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            returnPartialSuccess: bool | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
            previous_response: GoogleLongrunningListOperationsResponse,
        ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
        def wait(
            self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
        ) -> GoogleLongrunningOperationHttpRequest: ...

    @typing.type_check_only
    class PersistentResourcesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class PipelineJobsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ProjectsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class LocationsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class AgentAnomalyDetectionScopesResource(
                googleapiclient.discovery.Resource
            ):
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScope,
                    agentAnomalyDetectionScopeId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> (
                    GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScopeHttpRequest
                ): ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponseHttpRequest
                    | None
                ): ...

            @typing.type_check_only
            class AgentsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class TasksResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class ArtifactsResource(googleapiclient.discovery.Resource):
                        def add(
                            self,
                            *,
                            task: str,
                            body: GoogleCloudAiplatformV1beta1AddArtifactRequest,
                            **kwargs: typing.Any,
                        ) -> (
                            GoogleCloudAiplatformV1beta1AddArtifactResponseHttpRequest
                        ): ...
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            path: str | None = ...,
                            recursive: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponseHttpRequest
                            | None
                        ): ...
                        def move(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1MoveArtifactRequest,
                            **kwargs: typing.Any,
                        ) -> (
                            GoogleCloudAiplatformV1beta1MoveArtifactResponseHttpRequest
                        ): ...
                        def preview(
                            self,
                            *,
                            parent: str,
                            outputMimeType: str | None = ...,
                            path: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleApiHttpBodyHttpRequest: ...
                        def remove(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactResponseHttpRequest: ...

                    def cancel(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1CancelTaskRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TaskHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Task,
                        uniqueCreationToken: str | None = ...,
                        userContext_channel: typing.Literal[
                            "CHANNEL_UNSPECIFIED", "CHAT", "EMAIL"
                        ]
                        | None = ...,
                        userContext_location: str | None = ...,
                        userContext_timeZone: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TaskHttpRequest: ...
                    def delete(
                        self,
                        *,
                        name: str,
                        operateOnSelf: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def deleteArtifact(
                        self,
                        *,
                        task: str,
                        body: GoogleCloudAiplatformV1beta1DeleteTaskArtifactRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1DeleteTaskArtifactResponseHttpRequest: ...
                    def download(
                        self,
                        *,
                        name: str,
                        path: str | None = ...,
                        processingConfig_outputMimeType: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GdataMediaHttpRequest: ...
                    def download_media(
                        self,
                        *,
                        name: str,
                        path: str | None = ...,
                        processingConfig_outputMimeType: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> BytesHttpRequest: ...
                    def downloadArtifact(
                        self,
                        *,
                        task: str,
                        path: str | None = ...,
                        processingConfig_outputMimeType: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1TaskHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListTasksResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListTasksResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListTasksResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListTasksResponseHttpRequest | None
                    ): ...
                    def listArtifacts(
                        self,
                        *,
                        task: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        path: str | None = ...,
                        recursive: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListTaskArtifactsResponseHttpRequest
                    ): ...
                    def listArtifacts_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListTaskArtifactsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListTaskArtifactsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListTaskArtifactsResponseHttpRequest
                        | None
                    ): ...
                    def listEvents(
                        self,
                        *,
                        task: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListTaskEventsResponseHttpRequest
                    ): ...
                    def listEvents_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListTaskEventsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListTaskEventsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListTaskEventsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1Task,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TaskHttpRequest: ...
                    def resume(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1ResumeTaskRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TaskHttpRequest: ...
                    def steer(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1SteerTaskRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1SteerTaskResponseHttpRequest: ...
                    def stream(
                        self,
                        *,
                        name: str,
                        continuationToken: str | None = ...,
                        nextStepSeqNum: str | None = ...,
                        snapshot: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1TaskServerEventBatchHttpRequest
                    ): ...
                    def suspend(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1SuspendTaskRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def upload(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1UploadArtifactRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1UploadArtifactResponseHttpRequest
                    ): ...
                    def uploadArtifact(
                        self,
                        *,
                        task: str,
                        body: GoogleApiHttpBody,
                        path: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TaskArtifactFileHttpRequest: ...
                    def artifacts(self) -> ArtifactsResource: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Agent,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1AgentHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    options_requestedPolicyVersion: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListAgentsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListAgentsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListAgentsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListAgentsResponseHttpRequest | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Agent,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def search(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SearchAgentsResponseHttpRequest: ...
                def search_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1SearchAgentsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1SearchAgentsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1SearchAgentsResponseHttpRequest | None
                ): ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    permissions: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def operations(self) -> OperationsResource: ...
                def tasks(self) -> TasksResource: ...

            @typing.type_check_only
            class AppsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class BatchPredictionJobsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelBatchPredictionJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1BatchPredictionJob,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1BatchPredictionJobHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1BatchPredictionJobHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponseHttpRequest
                    | None
                ): ...

            @typing.type_check_only
            class CachedContentsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1CachedContent,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1CachedContentHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1CachedContentHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListCachedContentsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListCachedContentsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListCachedContentsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListCachedContentsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CachedContent,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1CachedContentHttpRequest: ...

            @typing.type_check_only
            class CollaborativeProjectsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class ArtifactsResource(googleapiclient.discovery.Resource):
                    def add(
                        self,
                        *,
                        collaborativeProject: str,
                        body: GoogleCloudAiplatformV1beta1AddArtifactRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AddArtifactResponseHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        path: str | None = ...,
                        recursive: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponseHttpRequest
                        | None
                    ): ...
                    def preview(
                        self,
                        *,
                        parent: str,
                        outputMimeType: str | None = ...,
                        path: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def remove(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactResponseHttpRequest: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1CollaborativeProject,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1CollaborativeProjectHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CollaborativeProject,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def artifacts(self) -> ArtifactsResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class CustomJobsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelCustomJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1CustomJob,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1CustomJobHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1CustomJobHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListCustomJobsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListCustomJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListCustomJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListCustomJobsResponseHttpRequest | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class DataLabelingJobsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelDataLabelingJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1DataLabelingJob,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1DataLabelingJobHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1DataLabelingJobHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListDataLabelingJobsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListDataLabelingJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListDataLabelingJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListDataLabelingJobsResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class DatasetsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class AnnotationSpecsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def get(
                        self,
                        *,
                        name: str,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AnnotationSpecHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class DataItemsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class AnnotationsResource(googleapiclient.discovery.Resource):
                        @typing.type_check_only
                        class OperationsResource(googleapiclient.discovery.Resource):
                            def cancel(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleProtobufEmptyHttpRequest: ...
                            def delete(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleProtobufEmptyHttpRequest: ...
                            def get(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleLongrunningOperationHttpRequest: ...
                            def list(
                                self,
                                *,
                                name: str,
                                filter: str | None = ...,
                                pageSize: int | None = ...,
                                pageToken: str | None = ...,
                                returnPartialSuccess: bool | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                            def list_next(
                                self,
                                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                                previous_response: GoogleLongrunningListOperationsResponse,
                            ) -> (
                                GoogleLongrunningListOperationsResponseHttpRequest
                                | None
                            ): ...
                            def wait(
                                self,
                                *,
                                name: str,
                                timeout: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleLongrunningOperationHttpRequest: ...

                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            orderBy: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            readMask: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListAnnotationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListAnnotationsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListAnnotationsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListAnnotationsResponseHttpRequest
                            | None
                        ): ...
                        def operations(self) -> OperationsResource: ...

                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListDataItemsResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListDataItemsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListDataItemsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListDataItemsResponseHttpRequest
                        | None
                    ): ...
                    def annotations(self) -> AnnotationsResource: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class DatasetVersionsResource(googleapiclient.discovery.Resource):
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1DatasetVersion,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self,
                        *,
                        name: str,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1DatasetVersionHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListDatasetVersionsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListDatasetVersionsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListDatasetVersionsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListDatasetVersionsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1DatasetVersion,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1DatasetVersionHttpRequest: ...
                    def restore(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class SavedQueriesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListSavedQueriesResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListSavedQueriesResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListSavedQueriesResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListSavedQueriesResponseHttpRequest
                        | None
                    ): ...
                    def operations(self) -> OperationsResource: ...

                def assemble(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1AssembleDataRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def assess(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1AssessDataRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Dataset,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def export(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ExportDataRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, readMask: str | None = ..., **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1DatasetHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    options_requestedPolicyVersion: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def import_(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ImportDataRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListDatasetsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListDatasetsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListDatasetsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListDatasetsResponseHttpRequest | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Dataset,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1DatasetHttpRequest: ...
                def searchDataItems(
                    self,
                    *,
                    dataset: str,
                    annotationFilters: str | _list[str] | None = ...,
                    annotationsFilter: str | None = ...,
                    annotationsLimit: int | None = ...,
                    dataItemFilter: str | None = ...,
                    dataLabelingJob: str | None = ...,
                    fieldMask: str | None = ...,
                    orderBy: str | None = ...,
                    orderByAnnotation_orderBy: str | None = ...,
                    orderByAnnotation_savedQuery: str | None = ...,
                    orderByDataItem: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    savedQuery: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SearchDataItemsResponseHttpRequest: ...
                def searchDataItems_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1SearchDataItemsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1SearchDataItemsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1SearchDataItemsResponseHttpRequest
                    | None
                ): ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    permissions: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def annotationSpecs(self) -> AnnotationSpecsResource: ...
                def dataItems(self) -> DataItemsResource: ...
                def datasetVersions(self) -> DatasetVersionsResource: ...
                def operations(self) -> OperationsResource: ...
                def savedQueries(self) -> SavedQueriesResource: ...

            @typing.type_check_only
            class DeploymentResourcePoolsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1CreateDeploymentResourcePoolRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1DeploymentResourcePoolHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListDeploymentResourcePoolsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListDeploymentResourcePoolsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListDeploymentResourcePoolsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListDeploymentResourcePoolsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1DeploymentResourcePool,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def queryDeployedModels(
                    self,
                    *,
                    deploymentResourcePool: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1QueryDeployedModelsResponseHttpRequest
                ): ...
                def queryDeployedModels_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1QueryDeployedModelsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1QueryDeployedModelsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1QueryDeployedModelsResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class DetectorsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Detector,
                    detectorId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1DetectorHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def disable(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1DisableDetectorRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1DetectorHttpRequest: ...
                def enable(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1EnableDetectorRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1DetectorHttpRequest: ...
                def get(
                    self,
                    *,
                    name: str,
                    revisionId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1DetectorHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListDetectorsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListDetectorsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListDetectorsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListDetectorsResponseHttpRequest | None
                ): ...
                def listRevisions(
                    self,
                    *,
                    name: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListDetectorRevisionsResponseHttpRequest
                ): ...
                def listRevisions_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListDetectorRevisionsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListDetectorRevisionsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListDetectorRevisionsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Detector,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1DetectorHttpRequest: ...

            @typing.type_check_only
            class EdgeDevicesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class EndpointsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class ChatResource(googleapiclient.discovery.Resource):
                    def completions(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleApiHttpBody,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...

                @typing.type_check_only
                class DeployedModelsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class InvokeResource(googleapiclient.discovery.Resource):
                        def invoke(
                            self,
                            *,
                            endpoint: str,
                            deployedModelId: str,
                            invokeId: str,
                            body: GoogleCloudAiplatformV1beta1InvokeRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleApiHttpBodyHttpRequest: ...

                    def invoke(self) -> InvokeResource: ...

                @typing.type_check_only
                class GoogleResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class ScienceResource(googleapiclient.discovery.Resource):
                        def inference(
                            self,
                            *,
                            endpoint: str,
                            body: GoogleApiHttpBody,
                            deployedModelId: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleApiHttpBodyHttpRequest: ...

                    def science(self) -> ScienceResource: ...

                @typing.type_check_only
                class InvokeResource(googleapiclient.discovery.Resource):
                    def invoke(
                        self,
                        *,
                        endpoint: str,
                        invokeId: str,
                        body: GoogleCloudAiplatformV1beta1InvokeRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...

                @typing.type_check_only
                class OpenapiResource(googleapiclient.discovery.Resource):
                    def completions(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleApiHttpBody,
                        deployedModelId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def embeddings(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleApiHttpBody,
                        deployedModelId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def responses(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleApiHttpBody,
                        deployedModelId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class ResponsesResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleApiHttpBodyHttpRequest: ...

                def computeTokens(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1ComputeTokensRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ComputeTokensResponseHttpRequest: ...
                def countTokens(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1CountTokensRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1CountTokensResponseHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Endpoint,
                    endpointId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def deployModel(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1DeployModelRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def directPredict(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1DirectPredictRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1DirectPredictResponseHttpRequest: ...
                def directRawPredict(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1DirectRawPredictRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1DirectRawPredictResponseHttpRequest
                ): ...
                def explain(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1ExplainRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ExplainResponseHttpRequest: ...
                def fetchPredictOperation(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1FetchPredictOperationRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def generateContent(
                    self,
                    *,
                    model: str,
                    body: GoogleCloudAiplatformV1beta1GenerateContentRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1EndpointHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    options_requestedPolicyVersion: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    gdcZone: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListEndpointsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListEndpointsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListEndpointsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEndpointsResponseHttpRequest | None
                ): ...
                def mutateDeployedModel(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1MutateDeployedModelRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Endpoint,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EndpointHttpRequest: ...
                def predict(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1PredictRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1PredictResponseHttpRequest: ...
                def predictLongRunning(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1PredictLongRunningRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def rawPredict(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1RawPredictRequest,
                    **kwargs: typing.Any,
                ) -> GoogleApiHttpBodyHttpRequest: ...
                def serverStreamingPredict(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1StreamingPredictRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1StreamingPredictResponseHttpRequest
                ): ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def streamGenerateContent(
                    self,
                    *,
                    model: str,
                    body: GoogleCloudAiplatformV1beta1GenerateContentRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest: ...
                def streamRawPredict(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1StreamRawPredictRequest,
                    **kwargs: typing.Any,
                ) -> GoogleApiHttpBodyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    permissions: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def undeployModel(
                    self,
                    *,
                    endpoint: str,
                    body: GoogleCloudAiplatformV1beta1UndeployModelRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def update(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1UpdateEndpointLongRunningRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def chat(self) -> ChatResource: ...
                def deployedModels(self) -> DeployedModelsResource: ...
                def google(self) -> GoogleResource: ...
                def invoke(self) -> InvokeResource: ...
                def openapi(self) -> OpenapiResource: ...
                def operations(self) -> OperationsResource: ...
                def responses(self) -> ResponsesResource: ...

            @typing.type_check_only
            class EvaluationExperimentsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1EvaluationExperiment,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EvaluationExperimentHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1EvaluationExperimentHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListEvaluationExperimentsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListEvaluationExperimentsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListEvaluationExperimentsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationExperimentsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1EvaluationExperiment,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EvaluationExperimentHttpRequest: ...

            @typing.type_check_only
            class EvaluationItemsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class RevisionsResource(googleapiclient.discovery.Resource):
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> (
                        GoogleCloudAiplatformV1beta1EvaluationItemRevisionHttpRequest
                    ): ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1EvaluationItem,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EvaluationItemHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1EvaluationItemHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationItemsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListEvaluationItemsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListEvaluationItemsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationItemsResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...
                def revisions(self) -> RevisionsResource: ...

            @typing.type_check_only
            class EvaluationMetricsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1EvaluationMetric,
                    evaluationMetricId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EvaluationMetricHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1EvaluationMetricHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationMetricsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListEvaluationMetricsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListEvaluationMetricsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationMetricsResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class EvaluationRunsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelEvaluationRunRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1EvaluationRun,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EvaluationRunHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1EvaluationRunHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationRunsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListEvaluationRunsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListEvaluationRunsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationRunsResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class EvaluationSetsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class RevisionsResource(googleapiclient.discovery.Resource):
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1EvaluationSetRevision,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> (
                        GoogleCloudAiplatformV1beta1EvaluationSetRevisionHttpRequest
                    ): ...
                    def list(
                        self,
                        *,
                        parent: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListEvaluationSetRevisionsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListEvaluationSetRevisionsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListEvaluationSetRevisionsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListEvaluationSetRevisionsResponseHttpRequest
                        | None
                    ): ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1EvaluationSet,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EvaluationSetHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1EvaluationSetHttpRequest: ...
                def import_(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1ImportEvaluationSetRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationSetsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListEvaluationSetsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListEvaluationSetsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEvaluationSetsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1EvaluationSet,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EvaluationSetHttpRequest: ...
                def operations(self) -> OperationsResource: ...
                def revisions(self) -> RevisionsResource: ...

            @typing.type_check_only
            class ExampleStoresResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    exampleStore_createTime: str | None = ...,
                    exampleStore_description: str | None = ...,
                    exampleStore_displayName: str | None = ...,
                    exampleStore_exampleStoreConfig_vertexEmbeddingModel: str
                    | None = ...,
                    exampleStore_name: str | None = ...,
                    exampleStore_updateTime: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def fetchExamples(
                    self,
                    *,
                    exampleStore: str,
                    body: GoogleCloudAiplatformV1beta1FetchExamplesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1FetchExamplesResponseHttpRequest: ...
                def fetchExamples_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1FetchExamplesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1FetchExamplesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1FetchExamplesResponseHttpRequest | None
                ): ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1ExampleStoreHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListExampleStoresResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListExampleStoresResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListExampleStoresResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListExampleStoresResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ExampleStore,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def removeExamples(
                    self,
                    *,
                    exampleStore: str,
                    body: GoogleCloudAiplatformV1beta1RemoveExamplesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1RemoveExamplesResponseHttpRequest: ...
                def searchExamples(
                    self,
                    *,
                    exampleStore: str,
                    body: GoogleCloudAiplatformV1beta1SearchExamplesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SearchExamplesResponseHttpRequest: ...
                def upsertExamples(
                    self,
                    *,
                    exampleStore: str,
                    body: GoogleCloudAiplatformV1beta1UpsertExamplesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1UpsertExamplesResponseHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class ExtensionControllersResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class ExtensionsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def execute(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ExecuteExtensionRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ExecuteExtensionResponseHttpRequest
                ): ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1ExtensionHttpRequest: ...
                def import_(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Extension,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListExtensionsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListExtensionsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListExtensionsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListExtensionsResponseHttpRequest | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Extension,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ExtensionHttpRequest: ...
                def query(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1QueryExtensionRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1QueryExtensionResponseHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class FeatureGroupsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class FeatureMonitorsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class FeatureMonitorJobsResource(
                        googleapiclient.discovery.Resource
                    ):
                        def create(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1FeatureMonitorJob,
                            featureMonitorJobId: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> (
                            GoogleCloudAiplatformV1beta1FeatureMonitorJobHttpRequest
                        ): ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> (
                            GoogleCloudAiplatformV1beta1FeatureMonitorJobHttpRequest
                        ): ...
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            orderBy: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListFeatureMonitorJobsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListFeatureMonitorJobsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListFeatureMonitorJobsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListFeatureMonitorJobsResponseHttpRequest
                            | None
                        ): ...

                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1FeatureMonitor,
                        featureMonitorId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1FeatureMonitorHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListFeatureMonitorsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListFeatureMonitorsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListFeatureMonitorsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListFeatureMonitorsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1FeatureMonitor,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def featureMonitorJobs(self) -> FeatureMonitorJobsResource: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class FeaturesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def batchCreate(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1BatchCreateFeaturesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Feature,
                        featureId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self,
                        *,
                        name: str,
                        featureStatsAndAnomalySpec_latestStatsCount: int | None = ...,
                        featureStatsAndAnomalySpec_statsTimeRange_endTime: str
                        | None = ...,
                        featureStatsAndAnomalySpec_statsTimeRange_startTime: str
                        | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1FeatureHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        latestStatsCount: int | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListFeaturesResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListFeaturesResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListFeaturesResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListFeaturesResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1Feature,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1FeatureGroup,
                    featureGroupId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1FeatureGroupHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    options_requestedPolicyVersion: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListFeatureGroupsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListFeatureGroupsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListFeatureGroupsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListFeatureGroupsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1FeatureGroup,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    permissions: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def featureMonitors(self) -> FeatureMonitorsResource: ...
                def features(self) -> FeaturesResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class FeatureOnlineStoresResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class FeatureViewsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class FeatureViewSyncsResource(googleapiclient.discovery.Resource):
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleCloudAiplatformV1beta1FeatureViewSyncHttpRequest: ...
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            orderBy: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListFeatureViewSyncsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListFeatureViewSyncsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListFeatureViewSyncsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListFeatureViewSyncsResponseHttpRequest
                            | None
                        ): ...

                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1FeatureView,
                        featureViewId: str | None = ...,
                        runSyncImmediately: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def directWrite(
                        self,
                        *,
                        featureView: str,
                        body: GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1FeatureViewDirectWriteResponseHttpRequest: ...
                    def fetchFeatureValues(
                        self,
                        *,
                        featureView: str,
                        body: GoogleCloudAiplatformV1beta1FetchFeatureValuesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1FetchFeatureValuesResponseHttpRequest: ...
                    def generateFetchAccessToken(
                        self,
                        *,
                        featureView: str,
                        body: GoogleCloudAiplatformV1beta1GenerateFetchAccessTokenRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1GenerateFetchAccessTokenResponseHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1FeatureViewHttpRequest: ...
                    def getIamPolicy(
                        self,
                        *,
                        resource: str,
                        options_requestedPolicyVersion: int | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleIamV1PolicyHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListFeatureViewsResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListFeatureViewsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListFeatureViewsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListFeatureViewsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1FeatureView,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def searchNearestEntities(
                        self,
                        *,
                        featureView: str,
                        body: GoogleCloudAiplatformV1beta1SearchNearestEntitiesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1SearchNearestEntitiesResponseHttpRequest: ...
                    def setIamPolicy(
                        self,
                        *,
                        resource: str,
                        body: GoogleIamV1SetIamPolicyRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleIamV1PolicyHttpRequest: ...
                    def streamingFetchFeatureValues(
                        self,
                        *,
                        featureView: str,
                        body: GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesResponseHttpRequest: ...
                    def sync(
                        self,
                        *,
                        featureView: str,
                        body: GoogleCloudAiplatformV1beta1SyncFeatureViewRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1SyncFeatureViewResponseHttpRequest
                    ): ...
                    def testIamPermissions(
                        self,
                        *,
                        resource: str,
                        permissions: str | _list[str] | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                    def featureViewSyncs(self) -> FeatureViewSyncsResource: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1FeatureOnlineStore,
                    featureOnlineStoreId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1FeatureOnlineStoreHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    options_requestedPolicyVersion: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListFeatureOnlineStoresResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListFeatureOnlineStoresResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListFeatureOnlineStoresResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListFeatureOnlineStoresResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1FeatureOnlineStore,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    permissions: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def featureViews(self) -> FeatureViewsResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class FeaturestoresResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class EntityTypesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class FeaturesResource(googleapiclient.discovery.Resource):
                        @typing.type_check_only
                        class OperationsResource(googleapiclient.discovery.Resource):
                            def cancel(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleProtobufEmptyHttpRequest: ...
                            def delete(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleProtobufEmptyHttpRequest: ...
                            def get(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleLongrunningOperationHttpRequest: ...
                            def list(
                                self,
                                *,
                                name: str,
                                filter: str | None = ...,
                                pageSize: int | None = ...,
                                pageToken: str | None = ...,
                                returnPartialSuccess: bool | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                            def list_next(
                                self,
                                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                                previous_response: GoogleLongrunningListOperationsResponse,
                            ) -> (
                                GoogleLongrunningListOperationsResponseHttpRequest
                                | None
                            ): ...
                            def wait(
                                self,
                                *,
                                name: str,
                                timeout: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleLongrunningOperationHttpRequest: ...

                        def batchCreate(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1BatchCreateFeaturesRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def create(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1Feature,
                            featureId: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def get(
                            self,
                            *,
                            name: str,
                            featureStatsAndAnomalySpec_latestStatsCount: int
                            | None = ...,
                            featureStatsAndAnomalySpec_statsTimeRange_endTime: str
                            | None = ...,
                            featureStatsAndAnomalySpec_statsTimeRange_startTime: str
                            | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1FeatureHttpRequest: ...
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            latestStatsCount: int | None = ...,
                            orderBy: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            readMask: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListFeaturesResponseHttpRequest
                        ): ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListFeaturesResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListFeaturesResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListFeaturesResponseHttpRequest
                            | None
                        ): ...
                        def patch(
                            self,
                            *,
                            name: str,
                            body: GoogleCloudAiplatformV1beta1Feature,
                            updateMask: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1FeatureHttpRequest: ...
                        def operations(self) -> OperationsResource: ...

                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1EntityType,
                        entityTypeId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self,
                        *,
                        name: str,
                        force: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def deleteFeatureValues(
                        self,
                        *,
                        entityType: str,
                        body: GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def exportFeatureValues(
                        self,
                        *,
                        entityType: str,
                        body: GoogleCloudAiplatformV1beta1ExportFeatureValuesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1EntityTypeHttpRequest: ...
                    def getIamPolicy(
                        self,
                        *,
                        resource: str,
                        options_requestedPolicyVersion: int | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleIamV1PolicyHttpRequest: ...
                    def importFeatureValues(
                        self,
                        *,
                        entityType: str,
                        body: GoogleCloudAiplatformV1beta1ImportFeatureValuesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListEntityTypesResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListEntityTypesResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListEntityTypesResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListEntityTypesResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1EntityType,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1EntityTypeHttpRequest: ...
                    def readFeatureValues(
                        self,
                        *,
                        entityType: str,
                        body: GoogleCloudAiplatformV1beta1ReadFeatureValuesRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseHttpRequest
                    ): ...
                    def setIamPolicy(
                        self,
                        *,
                        resource: str,
                        body: GoogleIamV1SetIamPolicyRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleIamV1PolicyHttpRequest: ...
                    def streamingReadFeatureValues(
                        self,
                        *,
                        entityType: str,
                        body: GoogleCloudAiplatformV1beta1StreamingReadFeatureValuesRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseHttpRequest
                    ): ...
                    def testIamPermissions(
                        self,
                        *,
                        resource: str,
                        permissions: str | _list[str] | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                    def writeFeatureValues(
                        self,
                        *,
                        entityType: str,
                        body: GoogleCloudAiplatformV1beta1WriteFeatureValuesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1WriteFeatureValuesResponseHttpRequest: ...
                    def features(self) -> FeaturesResource: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def batchReadFeatureValues(
                    self,
                    *,
                    featurestore: str,
                    body: GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Featurestore,
                    featurestoreId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1FeaturestoreHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1GetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListFeaturestoresResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListFeaturestoresResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListFeaturestoresResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListFeaturestoresResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Featurestore,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def searchFeatures(
                    self,
                    *,
                    location: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    query: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SearchFeaturesResponseHttpRequest: ...
                def searchFeatures_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1SearchFeaturesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1SearchFeaturesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1SearchFeaturesResponseHttpRequest | None
                ): ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1TestIamPermissionsRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def entityTypes(self) -> EntityTypesResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class HyperparameterTuningJobsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelHyperparameterTuningJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1HyperparameterTuningJob,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1HyperparameterTuningJobHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1HyperparameterTuningJobHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListHyperparameterTuningJobsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListHyperparameterTuningJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListHyperparameterTuningJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListHyperparameterTuningJobsResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class IndexEndpointsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1IndexEndpoint,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def deployIndex(
                    self,
                    *,
                    indexEndpoint: str,
                    body: GoogleCloudAiplatformV1beta1DeployIndexRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def findNeighbors(
                    self,
                    *,
                    indexEndpoint: str,
                    body: GoogleCloudAiplatformV1beta1FindNeighborsRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1FindNeighborsResponseHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1IndexEndpointHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListIndexEndpointsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListIndexEndpointsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListIndexEndpointsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListIndexEndpointsResponseHttpRequest
                    | None
                ): ...
                def mutateDeployedIndex(
                    self,
                    *,
                    indexEndpoint: str,
                    body: GoogleCloudAiplatformV1beta1DeployedIndex,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1IndexEndpoint,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1IndexEndpointHttpRequest: ...
                def readIndexDatapoints(
                    self,
                    *,
                    indexEndpoint: str,
                    body: GoogleCloudAiplatformV1beta1ReadIndexDatapointsRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ReadIndexDatapointsResponseHttpRequest
                ): ...
                def undeployIndex(
                    self,
                    *,
                    indexEndpoint: str,
                    body: GoogleCloudAiplatformV1beta1UndeployIndexRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class IndexesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Index,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1IndexHttpRequest: ...
                def import_(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ImportIndexRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListIndexesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListIndexesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListIndexesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListIndexesResponseHttpRequest | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Index,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def removeDatapoints(
                    self,
                    *,
                    index: str,
                    body: GoogleCloudAiplatformV1beta1RemoveDatapointsRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1RemoveDatapointsResponseHttpRequest
                ): ...
                def upsertDatapoints(
                    self,
                    *,
                    index: str,
                    body: GoogleCloudAiplatformV1beta1UpsertDatapointsRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1UpsertDatapointsResponseHttpRequest
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class InteractionsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    projectsId: str,
                    locationsId: str,
                    body: GenaiVertexV1beta1CreateInteractionRequest,
                    **kwargs: typing.Any,
                ) -> GenaiVertexV1beta1InteractionHttpRequest: ...
                def createStream(
                    self,
                    *,
                    projectsId: str,
                    locationsId: str,
                    body: GenaiVertexV1beta1CreateInteractionRequest,
                    **kwargs: typing.Any,
                ) -> GenaiVertexV1beta1InteractionStreamingEventHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GenaiVertexV1beta1DeleteInteractionResponseHttpRequest: ...

            @typing.type_check_only
            class InteractionsHttpResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleApiHttpBodyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GenaiVertexV1beta1CreateInteractionHttpRequest,
                    **kwargs: typing.Any,
                ) -> GoogleApiHttpBodyHttpRequest: ...
                def get(
                    self,
                    *,
                    name: str,
                    includeInput: bool | None = ...,
                    lastEventId: str | None = ...,
                    stream: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleApiHttpBodyHttpRequest: ...

            @typing.type_check_only
            class LearningSetsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class MemoryBanksResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class MemoriesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    @typing.type_check_only
                    class RevisionsResource(googleapiclient.discovery.Resource):
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleCloudAiplatformV1beta1MemoryRevisionHttpRequest: ...
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest
                            | None
                        ): ...

                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Memory,
                        memoryId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def generate(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1GenerateMemoriesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1MemoryHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListMemoriesResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1Memory,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def purge(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1PurgeMemoriesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def retrieve(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1RetrieveMemoriesRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1RetrieveMemoriesResponseHttpRequest
                    ): ...
                    def retrieveProfiles(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1RetrieveProfilesRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1RetrieveProfilesResponseHttpRequest
                    ): ...
                    def rollback(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1RollbackMemoryRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def operations(self) -> OperationsResource: ...
                    def revisions(self) -> RevisionsResource: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1MemoryBank,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1MemoryBankHttpRequest: ...
                def ingestEvents(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1IngestEventsRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListMemoryBanksResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListMemoryBanksResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListMemoryBanksResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMemoryBanksResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1MemoryBank,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def retrieveScopes(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponseHttpRequest: ...
                def retrieveScopes_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponseHttpRequest
                    | None
                ): ...
                def memories(self) -> MemoriesResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class MetadataStoresResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class ArtifactsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Artifact,
                        artifactId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ArtifactHttpRequest: ...
                    def delete(
                        self, *, name: str, etag: str | None = ..., **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1ArtifactHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListArtifactsResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListArtifactsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListArtifactsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListArtifactsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1Artifact,
                        allowMissing: bool | None = ...,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ArtifactHttpRequest: ...
                    def purge(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1PurgeArtifactsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def queryArtifactLineageSubgraph(
                        self,
                        *,
                        artifact: str,
                        filter: str | None = ...,
                        maxHops: int | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1LineageSubgraphHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class ContextsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def addContextArtifactsAndExecutions(
                        self,
                        *,
                        context: str,
                        body: GoogleCloudAiplatformV1beta1AddContextArtifactsAndExecutionsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AddContextArtifactsAndExecutionsResponseHttpRequest: ...
                    def addContextChildren(
                        self,
                        *,
                        context: str,
                        body: GoogleCloudAiplatformV1beta1AddContextChildrenRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AddContextChildrenResponseHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Context,
                        contextId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ContextHttpRequest: ...
                    def delete(
                        self,
                        *,
                        name: str,
                        etag: str | None = ...,
                        force: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1ContextHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListContextsResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListContextsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListContextsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListContextsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1Context,
                        allowMissing: bool | None = ...,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ContextHttpRequest: ...
                    def purge(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1PurgeContextsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def queryContextLineageSubgraph(
                        self, *, context: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1LineageSubgraphHttpRequest: ...
                    def removeContextChildren(
                        self,
                        *,
                        context: str,
                        body: GoogleCloudAiplatformV1beta1RemoveContextChildrenRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1RemoveContextChildrenResponseHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class ExecutionsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def addExecutionEvents(
                        self,
                        *,
                        execution: str,
                        body: GoogleCloudAiplatformV1beta1AddExecutionEventsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AddExecutionEventsResponseHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Execution,
                        executionId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ExecutionHttpRequest: ...
                    def delete(
                        self, *, name: str, etag: str | None = ..., **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1ExecutionHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListExecutionsResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListExecutionsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListExecutionsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListExecutionsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1Execution,
                        allowMissing: bool | None = ...,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ExecutionHttpRequest: ...
                    def purge(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1PurgeExecutionsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def queryExecutionInputsAndOutputs(
                        self, *, execution: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1LineageSubgraphHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class MetadataSchemasResource(googleapiclient.discovery.Resource):
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1MetadataSchema,
                        metadataSchemaId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1MetadataSchemaHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1MetadataSchemaHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListMetadataSchemasResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListMetadataSchemasResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListMetadataSchemasResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListMetadataSchemasResponseHttpRequest
                        | None
                    ): ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1MetadataStore,
                    metadataStoreId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1MetadataStoreHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMetadataStoresResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListMetadataStoresResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListMetadataStoresResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMetadataStoresResponseHttpRequest
                    | None
                ): ...
                def artifacts(self) -> ArtifactsResource: ...
                def contexts(self) -> ContextsResource: ...
                def executions(self) -> ExecutionsResource: ...
                def metadataSchemas(self) -> MetadataSchemasResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class MigratableResourcesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def batchMigrate(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1BatchMigrateResourcesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def search(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1SearchMigratableResourcesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SearchMigratableResourcesResponseHttpRequest: ...
                def search_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1SearchMigratableResourcesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1SearchMigratableResourcesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1SearchMigratableResourcesResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class ModelDeploymentMonitoringJobsResource(
                googleapiclient.discovery.Resource
            ):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJob,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJobHttpRequest
                ): ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> (
                    GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJobHttpRequest
                ): ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListModelDeploymentMonitoringJobsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListModelDeploymentMonitoringJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListModelDeploymentMonitoringJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListModelDeploymentMonitoringJobsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJob,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def pause(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1PauseModelDeploymentMonitoringJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def resume(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ResumeModelDeploymentMonitoringJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def searchModelDeploymentMonitoringStatsAnomalies(
                    self,
                    *,
                    modelDeploymentMonitoringJob: str,
                    body: GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesResponseHttpRequest: ...
                def searchModelDeploymentMonitoringStatsAnomalies_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class ModelMonitorsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class ModelMonitoringJobsResource(googleapiclient.discovery.Resource):
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1ModelMonitoringJob,
                        modelMonitoringJobId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ModelMonitoringJobHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1ModelMonitoringJobHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListModelMonitoringJobsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListModelMonitoringJobsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListModelMonitoringJobsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListModelMonitoringJobsResponseHttpRequest
                        | None
                    ): ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1ModelMonitor,
                    modelMonitorId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1ModelMonitorHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListModelMonitorsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListModelMonitorsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListModelMonitorsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListModelMonitorsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ModelMonitor,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def searchModelMonitoringAlerts(
                    self,
                    *,
                    modelMonitor: str,
                    body: GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsResponseHttpRequest: ...
                def searchModelMonitoringAlerts_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsResponseHttpRequest
                    | None
                ): ...
                def searchModelMonitoringStats(
                    self,
                    *,
                    modelMonitor: str,
                    body: GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsResponseHttpRequest: ...
                def searchModelMonitoringStats_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsResponseHttpRequest
                    | None
                ): ...
                def modelMonitoringJobs(self) -> ModelMonitoringJobsResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class ModelsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class EvaluationsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    @typing.type_check_only
                    class SlicesResource(googleapiclient.discovery.Resource):
                        def batchImport(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1BatchImportEvaluatedAnnotationsRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1BatchImportEvaluatedAnnotationsResponseHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> (
                            GoogleCloudAiplatformV1beta1ModelEvaluationSliceHttpRequest
                        ): ...
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            readMask: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListModelEvaluationSlicesResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListModelEvaluationSlicesResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListModelEvaluationSlicesResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListModelEvaluationSlicesResponseHttpRequest
                            | None
                        ): ...

                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1ModelEvaluationHttpRequest: ...
                    def import_(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1ImportModelEvaluationRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ModelEvaluationHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListModelEvaluationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListModelEvaluationsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListModelEvaluationsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListModelEvaluationsResponseHttpRequest
                        | None
                    ): ...
                    def operations(self) -> OperationsResource: ...
                    def slices(self) -> SlicesResource: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def copy(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1CopyModelRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def deleteVersion(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def export(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ExportModelRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1ModelHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    options_requestedPolicyVersion: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListModelsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListModelsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListModelsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListModelsResponseHttpRequest | None
                ): ...
                def listCheckpoints(
                    self,
                    *,
                    name: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListModelVersionCheckpointsResponseHttpRequest: ...
                def listCheckpoints_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListModelVersionCheckpointsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListModelVersionCheckpointsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListModelVersionCheckpointsResponseHttpRequest
                    | None
                ): ...
                def listVersions(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListModelVersionsResponseHttpRequest
                ): ...
                def listVersions_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListModelVersionsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListModelVersionsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListModelVersionsResponseHttpRequest
                    | None
                ): ...
                def mergeVersionAliases(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1MergeVersionAliasesRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ModelHttpRequest: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Model,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ModelHttpRequest: ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    permissions: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def updateExplanationDataset(
                    self,
                    *,
                    model: str,
                    body: GoogleCloudAiplatformV1beta1UpdateExplanationDatasetRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def upload(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1UploadModelRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def evaluations(self) -> EvaluationsResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class MonitoredAgentsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class AnalyzedSessionsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class AnalyzedInvocationsResource(
                        googleapiclient.discovery.Resource
                    ):
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> (
                            GoogleCloudAiplatformV1beta1AnalyzedInvocationHttpRequest
                        ): ...
                        def list(
                            self,
                            *,
                            parent: str,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponseHttpRequest
                            | None
                        ): ...

                    def aggregate(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponseHttpRequest: ...
                    def aggregate_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponseHttpRequest
                        | None
                    ): ...
                    def get(
                        self,
                        *,
                        name: str,
                        view: typing.Literal[
                            "ANALYZED_SESSION_VIEW_UNSPECIFIED",
                            "ANALYZED_SESSION_VIEW_BASIC",
                            "ANALYZED_SESSION_VIEW_FULL",
                        ]
                        | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AnalyzedSessionHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        view: typing.Literal[
                            "ANALYZED_SESSION_VIEW_UNSPECIFIED",
                            "ANALYZED_SESSION_VIEW_BASIC",
                            "ANALYZED_SESSION_VIEW_FULL",
                        ]
                        | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponseHttpRequest
                        | None
                    ): ...
                    def analyzedInvocations(self) -> AnalyzedInvocationsResource: ...

                def clearTrainingData(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ClearTrainingDataRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def disable(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1DisableMonitoredAgentRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def enable(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1EnableMonitoredAgentRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1MonitoredAgentHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMonitoredAgentsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListMonitoredAgentsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListMonitoredAgentsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMonitoredAgentsResponseHttpRequest
                    | None
                ): ...
                def analyzedSessions(self) -> AnalyzedSessionsResource: ...

            @typing.type_check_only
            class NasJobsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class NasTrialDetailsResource(googleapiclient.discovery.Resource):
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1NasTrialDetailHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListNasTrialDetailsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListNasTrialDetailsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListNasTrialDetailsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListNasTrialDetailsResponseHttpRequest
                        | None
                    ): ...

                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelNasJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1NasJob,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1NasJobHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1NasJobHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListNasJobsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListNasJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListNasJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListNasJobsResponseHttpRequest | None
                ): ...
                def nasTrialDetails(self) -> NasTrialDetailsResource: ...

            @typing.type_check_only
            class NotebookExecutionJobsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1NotebookExecutionJob,
                    notebookExecutionJobId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def generateAccessToken(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1GenerateAccessTokenRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1GenerateAccessTokenResponseHttpRequest
                ): ...
                def get(
                    self,
                    *,
                    name: str,
                    view: typing.Literal[
                        "NOTEBOOK_EXECUTION_JOB_VIEW_UNSPECIFIED",
                        "NOTEBOOK_EXECUTION_JOB_VIEW_BASIC",
                        "NOTEBOOK_EXECUTION_JOB_VIEW_FULL",
                    ]
                    | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1NotebookExecutionJobHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    view: typing.Literal[
                        "NOTEBOOK_EXECUTION_JOB_VIEW_UNSPECIFIED",
                        "NOTEBOOK_EXECUTION_JOB_VIEW_BASIC",
                        "NOTEBOOK_EXECUTION_JOB_VIEW_FULL",
                    ]
                    | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListNotebookExecutionJobsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListNotebookExecutionJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListNotebookExecutionJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListNotebookExecutionJobsResponseHttpRequest
                    | None
                ): ...
                def reportEvent(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ReportExecutionEventRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ReportExecutionEventResponseHttpRequest
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class NotebookRuntimeTemplatesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate,
                    notebookRuntimeTemplateId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1NotebookRuntimeTemplateHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    options_requestedPolicyVersion: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListNotebookRuntimeTemplatesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListNotebookRuntimeTemplatesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListNotebookRuntimeTemplatesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListNotebookRuntimeTemplatesResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1NotebookRuntimeTemplateHttpRequest: ...
                def setDefault(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateResponseHttpRequest: ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    permissions: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class NotebookRuntimesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def assign(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1AssignNotebookRuntimeRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def generateAccessToken(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1GenerateAccessTokenRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1GenerateAccessTokenResponseHttpRequest
                ): ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1NotebookRuntimeHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListNotebookRuntimesResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListNotebookRuntimesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListNotebookRuntimesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListNotebookRuntimesResponseHttpRequest
                    | None
                ): ...
                def reportEvent(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ReportRuntimeEventRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ReportRuntimeEventResponseHttpRequest
                ): ...
                def start(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1StartNotebookRuntimeRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def stop(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1StopNotebookRuntimeRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def upgrade(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1UpgradeNotebookRuntimeRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class OnlineEvaluatorsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def activate(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ActivateOnlineEvaluatorRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1OnlineEvaluator,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1OnlineEvaluatorHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListOnlineEvaluatorsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListOnlineEvaluatorsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListOnlineEvaluatorsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListOnlineEvaluatorsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1OnlineEvaluator,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def suspend(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1SuspendOnlineEvaluatorRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            @typing.type_check_only
            class PersistentResourcesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1PersistentResource,
                    persistentResourceId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1PersistentResourceHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListPersistentResourcesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListPersistentResourcesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListPersistentResourcesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListPersistentResourcesResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1PersistentResource,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def reboot(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1RebootPersistentResourceRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class PipelineJobsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def batchCancel(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1BatchCancelPipelineJobsRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def batchDelete(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1BatchDeletePipelineJobsRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelPipelineJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1PipelineJob,
                    pipelineJobId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1PipelineJobHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1PipelineJobHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListPipelineJobsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListPipelineJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListPipelineJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListPipelineJobsResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class PublishersResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class FilesResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1DeleteFileResponseHttpRequest: ...
                    def download(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> (
                        GoogleCloudAiplatformV1beta1DownloadFileResponseHttpRequest
                    ): ...
                    def download_media(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> BytesHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1ClaudeFileHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        publishersId: str,
                        limit: int | None = ...,
                        page: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListFilesResponseHttpRequest: ...
                    def upload(
                        self,
                        *,
                        parent: str,
                        publishersId: str,
                        body: GoogleCloudAiplatformV1beta1CreateFileRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ClaudeFileHttpRequest: ...

                @typing.type_check_only
                class ModelsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class InvokeResource(googleapiclient.discovery.Resource):
                        def invoke(
                            self,
                            *,
                            endpoint: str,
                            invokeId: str,
                            body: GoogleCloudAiplatformV1beta1InvokeRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleApiHttpBodyHttpRequest: ...

                    def batchEmbedContents(
                        self,
                        *,
                        model: str,
                        body: GoogleCloudAiplatformV1beta1BatchEmbedContentsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1BatchEmbedContentsResponseHttpRequest: ...
                    def computeTokens(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleCloudAiplatformV1beta1ComputeTokensRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ComputeTokensResponseHttpRequest
                    ): ...
                    def countTokens(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleCloudAiplatformV1beta1CountTokensRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1CountTokensResponseHttpRequest: ...
                    def embedContent(
                        self,
                        *,
                        model: str,
                        body: GoogleCloudAiplatformV1beta1EmbedContentRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1EmbedContentResponseHttpRequest
                    ): ...
                    def export(
                        self,
                        *,
                        parent: str,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1ExportPublisherModelRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def fetchPredictOperation(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleCloudAiplatformV1beta1FetchPredictOperationRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def fetchPublisherModelConfig(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> (
                        GoogleCloudAiplatformV1beta1PublisherModelConfigHttpRequest
                    ): ...
                    def generateContent(
                        self,
                        *,
                        model: str,
                        body: GoogleCloudAiplatformV1beta1GenerateContentRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest
                    ): ...
                    def getIamPolicy(
                        self,
                        *,
                        resource: str,
                        options_requestedPolicyVersion: int | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleIamV1PolicyHttpRequest: ...
                    def predict(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleCloudAiplatformV1beta1PredictRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1PredictResponseHttpRequest: ...
                    def predictLongRunning(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleCloudAiplatformV1beta1PredictLongRunningRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def rawPredict(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleCloudAiplatformV1beta1RawPredictRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def serverStreamingPredict(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleCloudAiplatformV1beta1StreamingPredictRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1StreamingPredictResponseHttpRequest
                    ): ...
                    def setPublisherModelConfig(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1SetPublisherModelConfigRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def streamGenerateContent(
                        self,
                        *,
                        model: str,
                        body: GoogleCloudAiplatformV1beta1GenerateContentRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest
                    ): ...
                    def streamRawPredict(
                        self,
                        *,
                        endpoint: str,
                        body: GoogleCloudAiplatformV1beta1StreamRawPredictRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def invoke(self) -> InvokeResource: ...

                @typing.type_check_only
                class V1Resource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class ResponsesResource(googleapiclient.discovery.Resource):
                        def compact(
                            self,
                            *,
                            endpoint: str,
                            body: GoogleApiHttpBody,
                            deployedModelId: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleApiHttpBodyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleApiHttpBodyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleApiHttpBodyHttpRequest: ...

                    def responses(self) -> ResponsesResource: ...

                def files(self) -> FilesResource: ...
                def models(self) -> ModelsResource: ...
                def v1(self) -> V1Resource: ...

            @typing.type_check_only
            class RagCorporaResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class RagDataSchemasResource(googleapiclient.discovery.Resource):
                    def batchCreate(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1BatchCreateRagDataSchemasRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def batchDelete(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1BatchDeleteRagDataSchemasRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1RagDataSchema,
                        ragDataSchemaId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1RagDataSchemaHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1RagDataSchemaHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListRagDataSchemasResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListRagDataSchemasResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListRagDataSchemasResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListRagDataSchemasResponseHttpRequest
                        | None
                    ): ...

                @typing.type_check_only
                class RagFilesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    @typing.type_check_only
                    class RagMetadataResource(googleapiclient.discovery.Resource):
                        def batchCreate(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1BatchCreateRagMetadataRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def batchDelete(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1BatchDeleteRagMetadataRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def create(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1RagMetadata,
                            ragMetadataId: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1RagMetadataHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleCloudAiplatformV1beta1RagMetadataHttpRequest: ...
                        def list(
                            self,
                            *,
                            parent: str,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListRagMetadataResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListRagMetadataResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListRagMetadataResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListRagMetadataResponseHttpRequest
                            | None
                        ): ...
                        def patch(
                            self,
                            *,
                            name: str,
                            body: GoogleCloudAiplatformV1beta1RagMetadata,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1RagMetadataHttpRequest: ...

                    def delete(
                        self,
                        *,
                        name: str,
                        forceDelete: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1RagFileHttpRequest: ...
                    def import_(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1ImportRagFilesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListRagFilesResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListRagFilesResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListRagFilesResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListRagFilesResponseHttpRequest
                        | None
                    ): ...
                    def operations(self) -> OperationsResource: ...
                    def ragMetadata(self) -> RagMetadataResource: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1RagCorpus,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    force: bool | None = ...,
                    forceDelete: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1RagCorpusHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListRagCorporaResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListRagCorporaResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListRagCorporaResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListRagCorporaResponseHttpRequest | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1RagCorpus,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def operations(self) -> OperationsResource: ...
                def ragDataSchemas(self) -> RagDataSchemasResource: ...
                def ragFiles(self) -> RagFilesResource: ...

            @typing.type_check_only
            class RagEngineConfigResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class ReasoningEnginesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class A2aResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class MessageResource(googleapiclient.discovery.Resource):
                        def send(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            body: dict[str, typing.Any],
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def stream(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            body: dict[str, typing.Any],
                            **kwargs: typing.Any,
                        ) -> GoogleApiHttpBodyHttpRequest: ...

                    @typing.type_check_only
                    class TasksResource(googleapiclient.discovery.Resource):
                        @typing.type_check_only
                        class PushNotificationConfigsResource(
                            googleapiclient.discovery.Resource
                        ):
                            def a2aGetReasoningEngine(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                historyLength: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...

                        def a2aGetReasoningEngine(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            historyLength: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def cancel(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            body: dict[str, typing.Any],
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def subscribe(
                            self, *, name: str, a2aEndpoint: str, **kwargs: typing.Any
                        ) -> GoogleApiHttpBodyHttpRequest: ...
                        def pushNotificationConfigs(
                            self,
                        ) -> PushNotificationConfigsResource: ...

                    @typing.type_check_only
                    class V1Resource(googleapiclient.discovery.Resource):
                        @typing.type_check_only
                        class MessageResource(googleapiclient.discovery.Resource):
                            def send(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                body: dict[str, typing.Any],
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...
                            def stream(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                body: dict[str, typing.Any],
                                **kwargs: typing.Any,
                            ) -> GoogleApiHttpBodyHttpRequest: ...

                        @typing.type_check_only
                        class TasksResource(googleapiclient.discovery.Resource):
                            @typing.type_check_only
                            class PushNotificationConfigsResource(
                                googleapiclient.discovery.Resource
                            ):
                                def a2aGetReasoningEngine(
                                    self,
                                    *,
                                    name: str,
                                    a2aEndpoint: str,
                                    historyLength: str | None = ...,
                                    **kwargs: typing.Any,
                                ) -> googleapiclient.http.HttpRequest: ...

                            def a2aGetReasoningEngine(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                historyLength: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...
                            def cancel(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                body: dict[str, typing.Any],
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...
                            def subscribe(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                **kwargs: typing.Any,
                            ) -> GoogleApiHttpBodyHttpRequest: ...
                            def pushNotificationConfigs(
                                self,
                            ) -> PushNotificationConfigsResource: ...

                        def card(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            historyLength: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def extendedAgentCard(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            historyLength: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def message(self) -> MessageResource: ...
                        def tasks(self) -> TasksResource: ...

                    def card(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        historyLength: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def extendedAgentCard(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        historyLength: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def message(self) -> MessageResource: ...
                    def tasks(self) -> TasksResource: ...
                    def v1(self) -> V1Resource: ...

                @typing.type_check_only
                class A2aTasksResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class EventsResource(googleapiclient.discovery.Resource):
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            orderBy: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponseHttpRequest
                            | None
                        ): ...

                    def appendEvents(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1AppendA2aTaskEventsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AppendA2aTaskEventsResponseHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1A2aTask,
                        a2aTaskId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1A2aTaskHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self,
                        *,
                        name: str,
                        view: typing.Literal[
                            "A2A_TASK_VIEW_UNSPECIFIED",
                            "A2A_TASK_VIEW_BASIC",
                            "A2A_TASK_VIEW_FULL",
                        ]
                        | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1A2aTaskHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListA2aTasksResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListA2aTasksResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListA2aTasksResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListA2aTasksResponseHttpRequest
                        | None
                    ): ...
                    def events(self) -> EventsResource: ...

                @typing.type_check_only
                class ExamplesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class FeedbackEntriesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1FeedbackEntry,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1FeedbackEntryHttpRequest: ...
                    def getFeedbackContext(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1FeedbackContextHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListFeedbackEntriesResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListFeedbackEntriesResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListFeedbackEntriesResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListFeedbackEntriesResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1FeedbackEntry,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def updateFeedbackContext(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1FeedbackContext,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class MemoriesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    @typing.type_check_only
                    class RevisionsResource(googleapiclient.discovery.Resource):
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleCloudAiplatformV1beta1MemoryRevisionHttpRequest: ...
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest
                            | None
                        ): ...

                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Memory,
                        memoryId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def generate(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1GenerateMemoriesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1MemoryHttpRequest: ...
                    def ingestEvents(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1IngestEventsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListMemoriesResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1Memory,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def purge(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1PurgeMemoriesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def retrieve(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1RetrieveMemoriesRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1RetrieveMemoriesResponseHttpRequest
                    ): ...
                    def retrieveProfiles(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1RetrieveProfilesRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1RetrieveProfilesResponseHttpRequest
                    ): ...
                    def rollback(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1RollbackMemoryRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def operations(self) -> OperationsResource: ...
                    def revisions(self) -> RevisionsResource: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class RuntimeRevisionsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class A2aResource(googleapiclient.discovery.Resource):
                        @typing.type_check_only
                        class MessageResource(googleapiclient.discovery.Resource):
                            def send(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                body: dict[str, typing.Any],
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...
                            def stream(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                body: dict[str, typing.Any],
                                **kwargs: typing.Any,
                            ) -> GoogleApiHttpBodyHttpRequest: ...

                        @typing.type_check_only
                        class TasksResource(googleapiclient.discovery.Resource):
                            @typing.type_check_only
                            class PushNotificationConfigsResource(
                                googleapiclient.discovery.Resource
                            ):
                                def a2aGetReasoningEngine(
                                    self,
                                    *,
                                    name: str,
                                    a2aEndpoint: str,
                                    historyLength: str | None = ...,
                                    **kwargs: typing.Any,
                                ) -> googleapiclient.http.HttpRequest: ...

                            def a2aGetReasoningEngine(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                historyLength: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...
                            def cancel(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                body: dict[str, typing.Any],
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...
                            def subscribe(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                **kwargs: typing.Any,
                            ) -> GoogleApiHttpBodyHttpRequest: ...
                            def pushNotificationConfigs(
                                self,
                            ) -> PushNotificationConfigsResource: ...

                        @typing.type_check_only
                        class V1Resource(googleapiclient.discovery.Resource):
                            @typing.type_check_only
                            class MessageResource(googleapiclient.discovery.Resource):
                                def send(
                                    self,
                                    *,
                                    name: str,
                                    a2aEndpoint: str,
                                    body: dict[str, typing.Any],
                                    **kwargs: typing.Any,
                                ) -> googleapiclient.http.HttpRequest: ...
                                def stream(
                                    self,
                                    *,
                                    name: str,
                                    a2aEndpoint: str,
                                    body: dict[str, typing.Any],
                                    **kwargs: typing.Any,
                                ) -> GoogleApiHttpBodyHttpRequest: ...

                            @typing.type_check_only
                            class TasksResource(googleapiclient.discovery.Resource):
                                @typing.type_check_only
                                class PushNotificationConfigsResource(
                                    googleapiclient.discovery.Resource
                                ):
                                    def a2aGetReasoningEngine(
                                        self,
                                        *,
                                        name: str,
                                        a2aEndpoint: str,
                                        historyLength: str | None = ...,
                                        **kwargs: typing.Any,
                                    ) -> googleapiclient.http.HttpRequest: ...

                                def a2aGetReasoningEngine(
                                    self,
                                    *,
                                    name: str,
                                    a2aEndpoint: str,
                                    historyLength: str | None = ...,
                                    **kwargs: typing.Any,
                                ) -> googleapiclient.http.HttpRequest: ...
                                def cancel(
                                    self,
                                    *,
                                    name: str,
                                    a2aEndpoint: str,
                                    body: dict[str, typing.Any],
                                    **kwargs: typing.Any,
                                ) -> googleapiclient.http.HttpRequest: ...
                                def subscribe(
                                    self,
                                    *,
                                    name: str,
                                    a2aEndpoint: str,
                                    **kwargs: typing.Any,
                                ) -> GoogleApiHttpBodyHttpRequest: ...
                                def pushNotificationConfigs(
                                    self,
                                ) -> PushNotificationConfigsResource: ...

                            def card(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                historyLength: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...
                            def extendedAgentCard(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                historyLength: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...
                            def message(self) -> MessageResource: ...
                            def tasks(self) -> TasksResource: ...

                        def card(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            historyLength: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def extendedAgentCard(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            historyLength: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def message(self) -> MessageResource: ...
                        def tasks(self) -> TasksResource: ...
                        def v1(self) -> V1Resource: ...

                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1ReasoningEngineRuntimeRevisionHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListReasoningEngineRuntimeRevisionsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListReasoningEngineRuntimeRevisionsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListReasoningEngineRuntimeRevisionsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListReasoningEngineRuntimeRevisionsResponseHttpRequest
                        | None
                    ): ...
                    def query(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1QueryReasoningEngineResponseHttpRequest: ...
                    def streamQuery(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def a2a(self) -> A2aResource: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class SandboxEnvironmentSnapshotsResource(
                    googleapiclient.discovery.Resource
                ):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshotHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponseHttpRequest
                        | None
                    ): ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class SandboxEnvironmentTemplatesResource(
                    googleapiclient.discovery.Resource
                ):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplateHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class SandboxEnvironmentsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def authorizeAccess(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessResponseHttpRequest: ...
                    def bidiExecute(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentResponseHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1SandboxEnvironment,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def execute(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentResponseHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1SandboxEnvironmentHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponseHttpRequest
                        | None
                    ): ...
                    def pause(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1PauseSandboxEnvironmentRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def resume(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1ResumeSandboxEnvironmentRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def snapshot(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshot,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                @typing.type_check_only
                class SessionsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class EventsResource(googleapiclient.discovery.Resource):
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            orderBy: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListEventsResponseHttpRequest
                        ): ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListEventsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListEventsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListEventsResponseHttpRequest
                            | None
                        ): ...

                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def appendEvent(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1SessionEvent,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AppendEventResponseHttpRequest: ...
                    def compact(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1CompactSessionRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Session,
                        sessionId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1SessionHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListSessionsResponseHttpRequest
                    ): ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListSessionsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListSessionsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListSessionsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1Session,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1SessionHttpRequest: ...
                    def events(self) -> EventsResource: ...
                    def operations(self) -> OperationsResource: ...

                def asyncQuery(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1AsyncQueryReasoningEngineRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def cancelAsyncQuery(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineResponseHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1ReasoningEngine,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def executeCode(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ExecuteCodeRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ExecuteCodeResponseHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1ReasoningEngineHttpRequest: ...
                def getIamPolicy(
                    self,
                    *,
                    resource: str,
                    options_requestedPolicyVersion: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListReasoningEnginesResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListReasoningEnginesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListReasoningEnginesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListReasoningEnginesResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ReasoningEngine,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def query(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1QueryReasoningEngineResponseHttpRequest
                ): ...
                def setIamPolicy(
                    self,
                    *,
                    resource: str,
                    body: GoogleIamV1SetIamPolicyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1PolicyHttpRequest: ...
                def streamQuery(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest,
                    **kwargs: typing.Any,
                ) -> GoogleApiHttpBodyHttpRequest: ...
                def testIamPermissions(
                    self,
                    *,
                    resource: str,
                    permissions: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleIamV1TestIamPermissionsResponseHttpRequest: ...
                def a2a(self) -> A2aResource: ...
                def a2aTasks(self) -> A2aTasksResource: ...
                def examples(self) -> ExamplesResource: ...
                def feedbackEntries(self) -> FeedbackEntriesResource: ...
                def memories(self) -> MemoriesResource: ...
                def operations(self) -> OperationsResource: ...
                def runtimeRevisions(self) -> RuntimeRevisionsResource: ...
                def sandboxEnvironmentSnapshots(
                    self,
                ) -> SandboxEnvironmentSnapshotsResource: ...
                def sandboxEnvironmentTemplates(
                    self,
                ) -> SandboxEnvironmentTemplatesResource: ...
                def sandboxEnvironments(self) -> SandboxEnvironmentsResource: ...
                def sessions(self) -> SessionsResource: ...

            @typing.type_check_only
            class SchedulesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Schedule,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ScheduleHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1ScheduleHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListSchedulesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListSchedulesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListSchedulesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListSchedulesResponseHttpRequest | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Schedule,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ScheduleHttpRequest: ...
                def pause(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1PauseScheduleRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def resume(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ResumeScheduleRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class SemanticGovernancePoliciesResource(
                googleapiclient.discovery.Resource
            ):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1SemanticGovernancePolicy,
                    semanticGovernancePolicyId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, etag: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> (
                    GoogleCloudAiplatformV1beta1SemanticGovernancePolicyHttpRequest
                ): ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListSemanticGovernancePoliciesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListSemanticGovernancePoliciesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListSemanticGovernancePoliciesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListSemanticGovernancePoliciesResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1SemanticGovernancePolicy,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class SemanticGovernancePolicyEngineResource(
                googleapiclient.discovery.Resource
            ):
                def deprovision(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1DeprovisionSemanticGovernancePolicyEngineRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...

            @typing.type_check_only
            class ServingProfilesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1ServingProfile,
                    servingProfileId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1ServingProfileHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListServingProfilesResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListServingProfilesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListServingProfilesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListServingProfilesResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1ServingProfile,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ServingProfileHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class SkillsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class RevisionsResource(googleapiclient.discovery.Resource):
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1SkillRevisionHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListSkillRevisionsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListSkillRevisionsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListSkillRevisionsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListSkillRevisionsResponseHttpRequest
                        | None
                    ): ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Skill,
                    skillId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1SkillHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListSkillsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListSkillsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListSkillsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListSkillsResponseHttpRequest | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Skill,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def retrieve(
                    self,
                    *,
                    parent: str,
                    query: str | None = ...,
                    topK: int | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1RetrieveSkillsResponseHttpRequest: ...
                def operations(self) -> OperationsResource: ...
                def revisions(self) -> RevisionsResource: ...

            @typing.type_check_only
            class SolversResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...

                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class SpecialistPoolsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1SpecialistPool,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1SpecialistPoolHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListSpecialistPoolsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListSpecialistPoolsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListSpecialistPoolsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListSpecialistPoolsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1SpecialistPool,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class StudiesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class TrialsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def addTrialMeasurement(
                        self,
                        *,
                        trialName: str,
                        body: GoogleCloudAiplatformV1beta1AddTrialMeasurementRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TrialHttpRequest: ...
                    def checkTrialEarlyStoppingState(
                        self,
                        *,
                        trialName: str,
                        body: GoogleCloudAiplatformV1beta1CheckTrialEarlyStoppingStateRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def complete(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1CompleteTrialRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TrialHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1Trial,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TrialHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1TrialHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListTrialsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListTrialsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListTrialsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListTrialsResponseHttpRequest | None
                    ): ...
                    def listOptimalTrials(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1ListOptimalTrialsRequest,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListOptimalTrialsResponseHttpRequest
                    ): ...
                    def stop(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1StopTrialRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1TrialHttpRequest: ...
                    def suggest(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1SuggestTrialsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def operations(self) -> OperationsResource: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Study,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1StudyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1StudyHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListStudiesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListStudiesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListStudiesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListStudiesResponseHttpRequest | None
                ): ...
                def lookup(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1LookupStudyRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1StudyHttpRequest: ...
                def operations(self) -> OperationsResource: ...
                def trials(self) -> TrialsResource: ...

            @typing.type_check_only
            class TaskStoresResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class A2aTaskRecordsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class EventsResource(googleapiclient.discovery.Resource):
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            orderBy: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponseHttpRequest
                            | None
                        ): ...

                    def appendEvents(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsResponseHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1A2ATaskRecord,
                        a2aTaskRecordId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1A2ATaskRecordHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleCloudAiplatformV1beta1A2ATaskRecordHttpRequest: ...
                    def get(
                        self,
                        *,
                        name: str,
                        view: typing.Literal[
                            "A2A_TASK_RECORD_VIEW_UNSPECIFIED",
                            "A2A_TASK_RECORD_VIEW_BASIC",
                            "A2A_TASK_RECORD_VIEW_FULL",
                        ]
                        | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1A2ATaskRecordHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponseHttpRequest
                        | None
                    ): ...
                    def events(self) -> EventsResource: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def a2aTaskRecords(self) -> A2aTaskRecordsResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class TasksResource(googleapiclient.discovery.Resource):
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1TaskHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListTasksResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListTasksResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListTasksResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListTasksResponseHttpRequest | None
                ): ...

            @typing.type_check_only
            class TensorboardsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class ExperimentsResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    @typing.type_check_only
                    class RunsResource(googleapiclient.discovery.Resource):
                        @typing.type_check_only
                        class OperationsResource(googleapiclient.discovery.Resource):
                            def cancel(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleProtobufEmptyHttpRequest: ...
                            def delete(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleProtobufEmptyHttpRequest: ...
                            def get(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleLongrunningOperationHttpRequest: ...
                            def list(
                                self,
                                *,
                                name: str,
                                filter: str | None = ...,
                                pageSize: int | None = ...,
                                pageToken: str | None = ...,
                                returnPartialSuccess: bool | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                            def list_next(
                                self,
                                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                                previous_response: GoogleLongrunningListOperationsResponse,
                            ) -> (
                                GoogleLongrunningListOperationsResponseHttpRequest
                                | None
                            ): ...
                            def wait(
                                self,
                                *,
                                name: str,
                                timeout: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleLongrunningOperationHttpRequest: ...

                        @typing.type_check_only
                        class TimeSeriesResource(googleapiclient.discovery.Resource):
                            @typing.type_check_only
                            class OperationsResource(
                                googleapiclient.discovery.Resource
                            ):
                                def cancel(
                                    self, *, name: str, **kwargs: typing.Any
                                ) -> GoogleProtobufEmptyHttpRequest: ...
                                def delete(
                                    self, *, name: str, **kwargs: typing.Any
                                ) -> GoogleProtobufEmptyHttpRequest: ...
                                def get(
                                    self, *, name: str, **kwargs: typing.Any
                                ) -> GoogleLongrunningOperationHttpRequest: ...
                                def list(
                                    self,
                                    *,
                                    name: str,
                                    filter: str | None = ...,
                                    pageSize: int | None = ...,
                                    pageToken: str | None = ...,
                                    returnPartialSuccess: bool | None = ...,
                                    **kwargs: typing.Any,
                                ) -> (
                                    GoogleLongrunningListOperationsResponseHttpRequest
                                ): ...
                                def list_next(
                                    self,
                                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                                    previous_response: GoogleLongrunningListOperationsResponse,
                                ) -> (
                                    GoogleLongrunningListOperationsResponseHttpRequest
                                    | None
                                ): ...
                                def wait(
                                    self,
                                    *,
                                    name: str,
                                    timeout: str | None = ...,
                                    **kwargs: typing.Any,
                                ) -> GoogleLongrunningOperationHttpRequest: ...

                            def create(
                                self,
                                *,
                                parent: str,
                                body: GoogleCloudAiplatformV1beta1TensorboardTimeSeries,
                                tensorboardTimeSeriesId: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleCloudAiplatformV1beta1TensorboardTimeSeriesHttpRequest: ...
                            def delete(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleLongrunningOperationHttpRequest: ...
                            def exportTensorboardTimeSeries(
                                self,
                                *,
                                tensorboardTimeSeries: str,
                                body: GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataRequest,
                                **kwargs: typing.Any,
                            ) -> GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponseHttpRequest: ...
                            def exportTensorboardTimeSeries_next(
                                self,
                                previous_request: GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponseHttpRequest,
                                previous_response: GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponse,
                            ) -> (
                                GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponseHttpRequest
                                | None
                            ): ...
                            def get(
                                self, *, name: str, **kwargs: typing.Any
                            ) -> GoogleCloudAiplatformV1beta1TensorboardTimeSeriesHttpRequest: ...
                            def list(
                                self,
                                *,
                                parent: str,
                                filter: str | None = ...,
                                orderBy: str | None = ...,
                                pageSize: int | None = ...,
                                pageToken: str | None = ...,
                                readMask: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleCloudAiplatformV1beta1ListTensorboardTimeSeriesResponseHttpRequest: ...
                            def list_next(
                                self,
                                previous_request: GoogleCloudAiplatformV1beta1ListTensorboardTimeSeriesResponseHttpRequest,
                                previous_response: GoogleCloudAiplatformV1beta1ListTensorboardTimeSeriesResponse,
                            ) -> (
                                GoogleCloudAiplatformV1beta1ListTensorboardTimeSeriesResponseHttpRequest
                                | None
                            ): ...
                            def patch(
                                self,
                                *,
                                name: str,
                                body: GoogleCloudAiplatformV1beta1TensorboardTimeSeries,
                                updateMask: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleCloudAiplatformV1beta1TensorboardTimeSeriesHttpRequest: ...
                            def read(
                                self,
                                *,
                                tensorboardTimeSeries: str,
                                filter: str | None = ...,
                                maxDataPoints: int | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleCloudAiplatformV1beta1ReadTensorboardTimeSeriesDataResponseHttpRequest: ...
                            def readBlobData(
                                self,
                                *,
                                timeSeries: str,
                                blobIds: str | _list[str] | None = ...,
                                **kwargs: typing.Any,
                            ) -> GoogleCloudAiplatformV1beta1ReadTensorboardBlobDataResponseHttpRequest: ...
                            def operations(self) -> OperationsResource: ...

                        def batchCreate(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsResponseHttpRequest: ...
                        def create(
                            self,
                            *,
                            parent: str,
                            body: GoogleCloudAiplatformV1beta1TensorboardRun,
                            tensorboardRunId: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1TensorboardRunHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleCloudAiplatformV1beta1TensorboardRunHttpRequest: ...
                        def list(
                            self,
                            *,
                            parent: str,
                            filter: str | None = ...,
                            orderBy: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            readMask: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1ListTensorboardRunsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleCloudAiplatformV1beta1ListTensorboardRunsResponseHttpRequest,
                            previous_response: GoogleCloudAiplatformV1beta1ListTensorboardRunsResponse,
                        ) -> (
                            GoogleCloudAiplatformV1beta1ListTensorboardRunsResponseHttpRequest
                            | None
                        ): ...
                        def patch(
                            self,
                            *,
                            name: str,
                            body: GoogleCloudAiplatformV1beta1TensorboardRun,
                            updateMask: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1TensorboardRunHttpRequest: ...
                        def write(
                            self,
                            *,
                            tensorboardRun: str,
                            body: GoogleCloudAiplatformV1beta1WriteTensorboardRunDataRequest,
                            **kwargs: typing.Any,
                        ) -> GoogleCloudAiplatformV1beta1WriteTensorboardRunDataResponseHttpRequest: ...
                        def operations(self) -> OperationsResource: ...
                        def timeSeries(self) -> TimeSeriesResource: ...

                    def batchCreate(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesResponseHttpRequest: ...
                    def create(
                        self,
                        *,
                        parent: str,
                        body: GoogleCloudAiplatformV1beta1TensorboardExperiment,
                        tensorboardExperimentId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1TensorboardExperimentHttpRequest
                    ): ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> (
                        GoogleCloudAiplatformV1beta1TensorboardExperimentHttpRequest
                    ): ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        readMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1ListTensorboardExperimentsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleCloudAiplatformV1beta1ListTensorboardExperimentsResponseHttpRequest,
                        previous_response: GoogleCloudAiplatformV1beta1ListTensorboardExperimentsResponse,
                    ) -> (
                        GoogleCloudAiplatformV1beta1ListTensorboardExperimentsResponseHttpRequest
                        | None
                    ): ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: GoogleCloudAiplatformV1beta1TensorboardExperiment,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> (
                        GoogleCloudAiplatformV1beta1TensorboardExperimentHttpRequest
                    ): ...
                    def write(
                        self,
                        *,
                        tensorboardExperiment: str,
                        body: GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataRequest,
                        **kwargs: typing.Any,
                    ) -> GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataResponseHttpRequest: ...
                    def operations(self) -> OperationsResource: ...
                    def runs(self) -> RunsResource: ...

                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def batchRead(
                    self,
                    *,
                    tensorboard: str,
                    timeSeries: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1BatchReadTensorboardTimeSeriesDataResponseHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1Tensorboard,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1TensorboardHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListTensorboardsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListTensorboardsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListTensorboardsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListTensorboardsResponseHttpRequest
                    | None
                ): ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1Tensorboard,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def readSize(
                    self, *, tensorboard: str, **kwargs: typing.Any
                ) -> (
                    GoogleCloudAiplatformV1beta1ReadTensorboardSizeResponseHttpRequest
                ): ...
                def readUsage(
                    self, *, tensorboard: str, **kwargs: typing.Any
                ) -> (
                    GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponseHttpRequest
                ): ...
                def experiments(self) -> ExperimentsResource: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class TrainingPipelinesResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelTrainingPipelineRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1TrainingPipeline,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1TrainingPipelineHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1TrainingPipelineHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    readMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListTrainingPipelinesResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListTrainingPipelinesResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListTrainingPipelinesResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListTrainingPipelinesResponseHttpRequest
                    | None
                ): ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class TuningJobsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                def cancel(
                    self,
                    *,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1CancelTuningJobRequest,
                    **kwargs: typing.Any,
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1TuningJob,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1TuningJobHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1TuningJobHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListTuningJobsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListTuningJobsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListTuningJobsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListTuningJobsResponseHttpRequest | None
                ): ...
                def optimizePrompt(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1OptimizePromptRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1OptimizePromptResponseHttpRequest: ...
                def processData(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1ProcessDataRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def rebaseTunedModel(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1RebaseTunedModelRequest,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def validateReinforcementTuningReward(
                    self,
                    *,
                    parent: str,
                    body: GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponseHttpRequest: ...
                def operations(self) -> OperationsResource: ...

            @typing.type_check_only
            class VoicesResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoogleLearningVertexApiInteractionsV1beta1CreateVoiceRequest,
                    **kwargs: typing.Any,
                ) -> GenaiVertexV1beta1VoiceHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLearningVertexApiInteractionsV1beta1DeleteVoiceResponseHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GenaiVertexV1beta1VoiceHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    accent: str | _list[str] | None = ...,
                    context: str | _list[str] | None = ...,
                    gender: str | _list[str] | None = ...,
                    languageCode: str | _list[str] | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    persona: str | _list[str] | None = ...,
                    pitch: str | _list[str] | None = ...,
                    regionCode: str | _list[str] | None = ...,
                    search: str | None = ...,
                    type: str | _list[str] | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponseHttpRequest,
                    previous_response: GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponse,
                ) -> (
                    GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponseHttpRequest
                    | None
                ): ...

            def askContexts(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1AskContextsRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1AskContextsResponseHttpRequest: ...
            def asyncRetrieveContexts(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1AsyncRetrieveContextsRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def augmentPrompt(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1AugmentPromptRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1AugmentPromptResponseHttpRequest: ...
            def corroborateContent(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1CorroborateContentRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1CorroborateContentResponseHttpRequest: ...
            def deploy(
                self,
                *,
                destination: str,
                body: GoogleCloudAiplatformV1beta1DeployRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def deployPublisherModel(
                self,
                *,
                destination: str,
                body: GoogleCloudAiplatformV1beta1DeployPublisherModelRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def evaluateDataset(
                self,
                *,
                location: str,
                body: GoogleCloudAiplatformV1beta1EvaluateDatasetRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def evaluateInstances(
                self,
                *,
                location: str,
                body: GoogleCloudAiplatformV1beta1EvaluateInstancesRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1EvaluateInstancesResponseHttpRequest: ...
            def generateInstanceRubrics(
                self,
                *,
                location: str,
                body: GoogleCloudAiplatformV1beta1GenerateInstanceRubricsRequest,
                **kwargs: typing.Any,
            ) -> (
                GoogleCloudAiplatformV1beta1GenerateInstanceRubricsResponseHttpRequest
            ): ...
            def generateLossClusters(
                self,
                *,
                location: str,
                body: GoogleCloudAiplatformV1beta1GenerateLossClustersRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def generateSyntheticData(
                self,
                *,
                location: str,
                body: GoogleCloudAiplatformV1beta1GenerateSyntheticDataRequest,
                **kwargs: typing.Any,
            ) -> (
                GoogleCloudAiplatformV1beta1GenerateSyntheticDataResponseHttpRequest
            ): ...
            def generateUserScenarios(
                self,
                *,
                location: str,
                body: GoogleCloudAiplatformV1beta1GenerateUserScenariosRequest,
                **kwargs: typing.Any,
            ) -> (
                GoogleCloudAiplatformV1beta1GenerateUserScenariosResponseHttpRequest
            ): ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleCloudLocationLocationHttpRequest: ...
            def getRagEngineConfig(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleCloudAiplatformV1beta1RagEngineConfigHttpRequest: ...
            def getSemanticGovernancePolicyEngine(
                self, *, name: str, **kwargs: typing.Any
            ) -> (
                GoogleCloudAiplatformV1beta1SemanticGovernancePolicyEngineHttpRequest
            ): ...
            def list(
                self,
                *,
                name: str,
                extraLocationTypes: str | _list[str] | None = ...,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudLocationListLocationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleCloudLocationListLocationsResponseHttpRequest,
                previous_response: GoogleCloudLocationListLocationsResponse,
            ) -> GoogleCloudLocationListLocationsResponseHttpRequest | None: ...
            def recommendSpec(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1RecommendSpecRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1RecommendSpecResponseHttpRequest: ...
            def retrieveContexts(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1RetrieveContextsRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1RetrieveContextsResponseHttpRequest: ...
            def updateRagEngineConfig(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1RagEngineConfig,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def updateSemanticGovernancePolicyEngine(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1SemanticGovernancePolicyEngine,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def agentAnomalyDetectionScopes(
                self,
            ) -> AgentAnomalyDetectionScopesResource: ...
            def agents(self) -> AgentsResource: ...
            def apps(self) -> AppsResource: ...
            def batchPredictionJobs(self) -> BatchPredictionJobsResource: ...
            def cachedContents(self) -> CachedContentsResource: ...
            def collaborativeProjects(self) -> CollaborativeProjectsResource: ...
            def customJobs(self) -> CustomJobsResource: ...
            def dataLabelingJobs(self) -> DataLabelingJobsResource: ...
            def datasets(self) -> DatasetsResource: ...
            def deploymentResourcePools(self) -> DeploymentResourcePoolsResource: ...
            def detectors(self) -> DetectorsResource: ...
            def edgeDevices(self) -> EdgeDevicesResource: ...
            def endpoints(self) -> EndpointsResource: ...
            def evaluationExperiments(self) -> EvaluationExperimentsResource: ...
            def evaluationItems(self) -> EvaluationItemsResource: ...
            def evaluationMetrics(self) -> EvaluationMetricsResource: ...
            def evaluationRuns(self) -> EvaluationRunsResource: ...
            def evaluationSets(self) -> EvaluationSetsResource: ...
            def exampleStores(self) -> ExampleStoresResource: ...
            def extensionControllers(self) -> ExtensionControllersResource: ...
            def extensions(self) -> ExtensionsResource: ...
            def featureGroups(self) -> FeatureGroupsResource: ...
            def featureOnlineStores(self) -> FeatureOnlineStoresResource: ...
            def featurestores(self) -> FeaturestoresResource: ...
            def hyperparameterTuningJobs(self) -> HyperparameterTuningJobsResource: ...
            def indexEndpoints(self) -> IndexEndpointsResource: ...
            def indexes(self) -> IndexesResource: ...
            def interactions(self) -> InteractionsResource: ...
            def interactionsHttp(self) -> InteractionsHttpResource: ...
            def learningSets(self) -> LearningSetsResource: ...
            def memoryBanks(self) -> MemoryBanksResource: ...
            def metadataStores(self) -> MetadataStoresResource: ...
            def migratableResources(self) -> MigratableResourcesResource: ...
            def modelDeploymentMonitoringJobs(
                self,
            ) -> ModelDeploymentMonitoringJobsResource: ...
            def modelMonitors(self) -> ModelMonitorsResource: ...
            def models(self) -> ModelsResource: ...
            def monitoredAgents(self) -> MonitoredAgentsResource: ...
            def nasJobs(self) -> NasJobsResource: ...
            def notebookExecutionJobs(self) -> NotebookExecutionJobsResource: ...
            def notebookRuntimeTemplates(self) -> NotebookRuntimeTemplatesResource: ...
            def notebookRuntimes(self) -> NotebookRuntimesResource: ...
            def onlineEvaluators(self) -> OnlineEvaluatorsResource: ...
            def operations(self) -> OperationsResource: ...
            def persistentResources(self) -> PersistentResourcesResource: ...
            def pipelineJobs(self) -> PipelineJobsResource: ...
            def publishers(self) -> PublishersResource: ...
            def ragCorpora(self) -> RagCorporaResource: ...
            def ragEngineConfig(self) -> RagEngineConfigResource: ...
            def reasoningEngines(self) -> ReasoningEnginesResource: ...
            def schedules(self) -> SchedulesResource: ...
            def semanticGovernancePolicies(
                self,
            ) -> SemanticGovernancePoliciesResource: ...
            def semanticGovernancePolicyEngine(
                self,
            ) -> SemanticGovernancePolicyEngineResource: ...
            def servingProfiles(self) -> ServingProfilesResource: ...
            def skills(self) -> SkillsResource: ...
            def solvers(self) -> SolversResource: ...
            def specialistPools(self) -> SpecialistPoolsResource: ...
            def studies(self) -> StudiesResource: ...
            def taskStores(self) -> TaskStoresResource: ...
            def tasks(self) -> TasksResource: ...
            def tensorboards(self) -> TensorboardsResource: ...
            def trainingPipelines(self) -> TrainingPipelinesResource: ...
            def tuningJobs(self) -> TuningJobsResource: ...
            def voices(self) -> VoicesResource: ...

        @typing.type_check_only
        class ModelGardenEulaResource(googleapiclient.discovery.Resource):
            def accept(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1AcceptPublisherModelEulaRequest,
                **kwargs: typing.Any,
            ) -> (
                GoogleCloudAiplatformV1beta1PublisherModelEulaAcceptanceHttpRequest
            ): ...
            def check(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1CheckPublisherModelEulaAcceptanceRequest,
                **kwargs: typing.Any,
            ) -> (
                GoogleCloudAiplatformV1beta1PublisherModelEulaAcceptanceHttpRequest
            ): ...

        @typing.type_check_only
        class PublishersResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class ModelsResource(googleapiclient.discovery.Resource):
                def enableModel(
                    self,
                    *,
                    parent: str,
                    name: str,
                    body: GoogleCloudAiplatformV1beta1EnableModelRequest,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1EnableModelResponseHttpRequest: ...

            def models(self) -> ModelsResource: ...

        def fetchPublisherModelConfig(
            self, *, name: str, **kwargs: typing.Any
        ) -> GoogleCloudAiplatformV1beta1PublisherModelConfigHttpRequest: ...
        def getCacheConfig(
            self, *, name: str, **kwargs: typing.Any
        ) -> GoogleCloudAiplatformV1beta1CacheConfigHttpRequest: ...
        def setPublisherModelConfig(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1SetPublisherModelConfigRequest,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def updateCacheConfig(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1CacheConfig,
            updateMask: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def locations(self) -> LocationsResource: ...
        def modelGardenEula(self) -> ModelGardenEulaResource: ...
        def publishers(self) -> PublishersResource: ...

    @typing.type_check_only
    class PublishersResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class ModelsResource(googleapiclient.discovery.Resource):
            def computeTokens(
                self,
                *,
                endpoint: str,
                body: GoogleCloudAiplatformV1beta1ComputeTokensRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1ComputeTokensResponseHttpRequest: ...
            def countTokens(
                self,
                *,
                endpoint: str,
                body: GoogleCloudAiplatformV1beta1CountTokensRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1CountTokensResponseHttpRequest: ...
            def fetchPredictOperation(
                self,
                *,
                endpoint: str,
                body: GoogleCloudAiplatformV1beta1FetchPredictOperationRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def generateContent(
                self,
                *,
                model: str,
                body: GoogleCloudAiplatformV1beta1GenerateContentRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest: ...
            def get(
                self,
                *,
                name: str,
                huggingFaceToken: str | None = ...,
                includeEquivalentModelGardenModelDeploymentConfigs: bool | None = ...,
                isHuggingFaceModel: bool | None = ...,
                languageCode: str | None = ...,
                view: typing.Literal[
                    "PUBLISHER_MODEL_VIEW_UNSPECIFIED",
                    "PUBLISHER_MODEL_VIEW_BASIC",
                    "PUBLISHER_MODEL_VIEW_FULL",
                    "PUBLISHER_MODEL_VERSION_VIEW_BASIC",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1PublisherModelHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                languageCode: str | None = ...,
                listAllVersions: bool | None = ...,
                orderBy: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                view: typing.Literal[
                    "PUBLISHER_MODEL_VIEW_UNSPECIFIED",
                    "PUBLISHER_MODEL_VIEW_BASIC",
                    "PUBLISHER_MODEL_VIEW_FULL",
                    "PUBLISHER_MODEL_VERSION_VIEW_BASIC",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1ListPublisherModelsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleCloudAiplatformV1beta1ListPublisherModelsResponseHttpRequest,
                previous_response: GoogleCloudAiplatformV1beta1ListPublisherModelsResponse,
            ) -> (
                GoogleCloudAiplatformV1beta1ListPublisherModelsResponseHttpRequest
                | None
            ): ...
            def predict(
                self,
                *,
                endpoint: str,
                body: GoogleCloudAiplatformV1beta1PredictRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1PredictResponseHttpRequest: ...
            def predictLongRunning(
                self,
                *,
                endpoint: str,
                body: GoogleCloudAiplatformV1beta1PredictLongRunningRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def streamGenerateContent(
                self,
                *,
                model: str,
                body: GoogleCloudAiplatformV1beta1GenerateContentRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest: ...

        def models(self) -> ModelsResource: ...

    @typing.type_check_only
    class RagCorporaResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        @typing.type_check_only
        class RagFilesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        def operations(self) -> OperationsResource: ...
        def ragFiles(self) -> RagFilesResource: ...

    @typing.type_check_only
    class RagEngineConfigResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ReasoningEnginesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class A2aResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class MessageResource(googleapiclient.discovery.Resource):
                def send(
                    self,
                    *,
                    name: str,
                    a2aEndpoint: str,
                    body: dict[str, typing.Any],
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def stream(
                    self,
                    *,
                    name: str,
                    a2aEndpoint: str,
                    body: dict[str, typing.Any],
                    **kwargs: typing.Any,
                ) -> GoogleApiHttpBodyHttpRequest: ...

            @typing.type_check_only
            class TasksResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class PushNotificationConfigsResource(
                    googleapiclient.discovery.Resource
                ):
                    def a2aGetReasoningEngine(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        historyLength: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...

                def a2aGetReasoningEngine(
                    self,
                    *,
                    name: str,
                    a2aEndpoint: str,
                    historyLength: str | None = ...,
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def cancel(
                    self,
                    *,
                    name: str,
                    a2aEndpoint: str,
                    body: dict[str, typing.Any],
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def subscribe(
                    self, *, name: str, a2aEndpoint: str, **kwargs: typing.Any
                ) -> GoogleApiHttpBodyHttpRequest: ...
                def pushNotificationConfigs(
                    self,
                ) -> PushNotificationConfigsResource: ...

            @typing.type_check_only
            class V1Resource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class MessageResource(googleapiclient.discovery.Resource):
                    def send(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        body: dict[str, typing.Any],
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def stream(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        body: dict[str, typing.Any],
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...

                @typing.type_check_only
                class TasksResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class PushNotificationConfigsResource(
                        googleapiclient.discovery.Resource
                    ):
                        def a2aGetReasoningEngine(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            historyLength: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...

                    def a2aGetReasoningEngine(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        historyLength: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def cancel(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        body: dict[str, typing.Any],
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def subscribe(
                        self, *, name: str, a2aEndpoint: str, **kwargs: typing.Any
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def pushNotificationConfigs(
                        self,
                    ) -> PushNotificationConfigsResource: ...

                def card(
                    self,
                    *,
                    name: str,
                    a2aEndpoint: str,
                    historyLength: str | None = ...,
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def extendedAgentCard(
                    self,
                    *,
                    name: str,
                    a2aEndpoint: str,
                    historyLength: str | None = ...,
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def message(self) -> MessageResource: ...
                def tasks(self) -> TasksResource: ...

            def card(
                self,
                *,
                name: str,
                a2aEndpoint: str,
                historyLength: str | None = ...,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def extendedAgentCard(
                self,
                *,
                name: str,
                a2aEndpoint: str,
                historyLength: str | None = ...,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def message(self) -> MessageResource: ...
            def tasks(self) -> TasksResource: ...
            def v1(self) -> V1Resource: ...

        @typing.type_check_only
        class ExamplesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class FeedbackEntriesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class MemoriesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            @typing.type_check_only
            class RevisionsResource(googleapiclient.discovery.Resource):
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleCloudAiplatformV1beta1MemoryRevisionHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest
                ): ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest
                    | None
                ): ...

            def create(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1Memory,
                memoryId: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def generate(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1GenerateMemoriesRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleCloudAiplatformV1beta1MemoryHttpRequest: ...
            def ingestEvents(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1IngestEventsRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                orderBy: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest,
                previous_response: GoogleCloudAiplatformV1beta1ListMemoriesResponse,
            ) -> GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1Memory,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def purge(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1PurgeMemoriesRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def retrieve(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1RetrieveMemoriesRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1RetrieveMemoriesResponseHttpRequest: ...
            def retrieveProfiles(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1RetrieveProfilesRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1RetrieveProfilesResponseHttpRequest: ...
            def rollback(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1RollbackMemoryRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def operations(self) -> OperationsResource: ...
            def revisions(self) -> RevisionsResource: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        @typing.type_check_only
        class RuntimeRevisionsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class A2aResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class MessageResource(googleapiclient.discovery.Resource):
                    def send(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        body: dict[str, typing.Any],
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def stream(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        body: dict[str, typing.Any],
                        **kwargs: typing.Any,
                    ) -> GoogleApiHttpBodyHttpRequest: ...

                @typing.type_check_only
                class TasksResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class PushNotificationConfigsResource(
                        googleapiclient.discovery.Resource
                    ):
                        def a2aGetReasoningEngine(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            historyLength: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...

                    def a2aGetReasoningEngine(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        historyLength: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def cancel(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        body: dict[str, typing.Any],
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def subscribe(
                        self, *, name: str, a2aEndpoint: str, **kwargs: typing.Any
                    ) -> GoogleApiHttpBodyHttpRequest: ...
                    def pushNotificationConfigs(
                        self,
                    ) -> PushNotificationConfigsResource: ...

                @typing.type_check_only
                class V1Resource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class MessageResource(googleapiclient.discovery.Resource):
                        def send(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            body: dict[str, typing.Any],
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def stream(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            body: dict[str, typing.Any],
                            **kwargs: typing.Any,
                        ) -> GoogleApiHttpBodyHttpRequest: ...

                    @typing.type_check_only
                    class TasksResource(googleapiclient.discovery.Resource):
                        @typing.type_check_only
                        class PushNotificationConfigsResource(
                            googleapiclient.discovery.Resource
                        ):
                            def a2aGetReasoningEngine(
                                self,
                                *,
                                name: str,
                                a2aEndpoint: str,
                                historyLength: str | None = ...,
                                **kwargs: typing.Any,
                            ) -> googleapiclient.http.HttpRequest: ...

                        def a2aGetReasoningEngine(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            historyLength: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def cancel(
                            self,
                            *,
                            name: str,
                            a2aEndpoint: str,
                            body: dict[str, typing.Any],
                            **kwargs: typing.Any,
                        ) -> googleapiclient.http.HttpRequest: ...
                        def subscribe(
                            self, *, name: str, a2aEndpoint: str, **kwargs: typing.Any
                        ) -> GoogleApiHttpBodyHttpRequest: ...
                        def pushNotificationConfigs(
                            self,
                        ) -> PushNotificationConfigsResource: ...

                    def card(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        historyLength: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def extendedAgentCard(
                        self,
                        *,
                        name: str,
                        a2aEndpoint: str,
                        historyLength: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def message(self) -> MessageResource: ...
                    def tasks(self) -> TasksResource: ...

                def card(
                    self,
                    *,
                    name: str,
                    a2aEndpoint: str,
                    historyLength: str | None = ...,
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def extendedAgentCard(
                    self,
                    *,
                    name: str,
                    a2aEndpoint: str,
                    historyLength: str | None = ...,
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def message(self) -> MessageResource: ...
                def tasks(self) -> TasksResource: ...
                def v1(self) -> V1Resource: ...

            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def query(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest,
                **kwargs: typing.Any,
            ) -> (
                GoogleCloudAiplatformV1beta1QueryReasoningEngineResponseHttpRequest
            ): ...
            def streamQuery(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest,
                **kwargs: typing.Any,
            ) -> GoogleApiHttpBodyHttpRequest: ...
            def a2a(self) -> A2aResource: ...
            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class SandboxEnvironmentSnapshotsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshotHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponseHttpRequest,
                previous_response: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponse,
            ) -> (
                GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponseHttpRequest
                | None
            ): ...
            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class SandboxEnvironmentTemplatesResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def create(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplateHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponseHttpRequest,
                previous_response: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponse,
            ) -> (
                GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponseHttpRequest
                | None
            ): ...
            def patch(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class SandboxEnvironmentsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def authorizeAccess(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessResponseHttpRequest: ...
            def bidiExecute(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentRequest,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentResponseHttpRequest: ...
            def create(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1SandboxEnvironment,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def execute(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentRequest,
                **kwargs: typing.Any,
            ) -> (
                GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentResponseHttpRequest
            ): ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleCloudAiplatformV1beta1SandboxEnvironmentHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> (
                GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponseHttpRequest
            ): ...
            def list_next(
                self,
                previous_request: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponseHttpRequest,
                previous_response: GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponse,
            ) -> (
                GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponseHttpRequest
                | None
            ): ...
            def pause(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1PauseSandboxEnvironmentRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def resume(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1ResumeSandboxEnvironmentRequest,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def snapshot(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshot,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def operations(self) -> OperationsResource: ...

        @typing.type_check_only
        class SessionsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class EventsResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleCloudAiplatformV1beta1ListEventsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleCloudAiplatformV1beta1ListEventsResponseHttpRequest,
                    previous_response: GoogleCloudAiplatformV1beta1ListEventsResponse,
                ) -> (
                    GoogleCloudAiplatformV1beta1ListEventsResponseHttpRequest | None
                ): ...

            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def appendEvent(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1SessionEvent,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1AppendEventResponseHttpRequest: ...
            def create(
                self,
                *,
                parent: str,
                body: GoogleCloudAiplatformV1beta1Session,
                sessionId: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleCloudAiplatformV1beta1SessionHttpRequest: ...
            def list(
                self,
                *,
                parent: str,
                filter: str | None = ...,
                orderBy: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1ListSessionsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleCloudAiplatformV1beta1ListSessionsResponseHttpRequest,
                previous_response: GoogleCloudAiplatformV1beta1ListSessionsResponse,
            ) -> GoogleCloudAiplatformV1beta1ListSessionsResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                name: str,
                body: GoogleCloudAiplatformV1beta1Session,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleCloudAiplatformV1beta1SessionHttpRequest: ...
            def events(self) -> EventsResource: ...
            def operations(self) -> OperationsResource: ...

        def asyncQuery(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1AsyncQueryReasoningEngineRequest,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def cancelAsyncQuery(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineResponseHttpRequest: ...
        def create(
            self,
            *,
            body: GoogleCloudAiplatformV1beta1ReasoningEngine,
            parent: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def delete(
            self, *, name: str, force: bool | None = ..., **kwargs: typing.Any
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def executeCode(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1ExecuteCodeRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1ExecuteCodeResponseHttpRequest: ...
        def get(
            self, *, name: str, **kwargs: typing.Any
        ) -> GoogleCloudAiplatformV1beta1ReasoningEngineHttpRequest: ...
        def list(
            self,
            *,
            filter: str | None = ...,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            parent: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1ListReasoningEnginesResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: GoogleCloudAiplatformV1beta1ListReasoningEnginesResponseHttpRequest,
            previous_response: GoogleCloudAiplatformV1beta1ListReasoningEnginesResponse,
        ) -> (
            GoogleCloudAiplatformV1beta1ListReasoningEnginesResponseHttpRequest | None
        ): ...
        def patch(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1ReasoningEngine,
            updateMask: str | None = ...,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def query(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1QueryReasoningEngineResponseHttpRequest: ...
        def streamQuery(
            self,
            *,
            name: str,
            body: GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest,
            **kwargs: typing.Any,
        ) -> GoogleApiHttpBodyHttpRequest: ...
        def a2a(self) -> A2aResource: ...
        def examples(self) -> ExamplesResource: ...
        def feedbackEntries(self) -> FeedbackEntriesResource: ...
        def memories(self) -> MemoriesResource: ...
        def operations(self) -> OperationsResource: ...
        def runtimeRevisions(self) -> RuntimeRevisionsResource: ...
        def sandboxEnvironmentSnapshots(
            self,
        ) -> SandboxEnvironmentSnapshotsResource: ...
        def sandboxEnvironmentTemplates(
            self,
        ) -> SandboxEnvironmentTemplatesResource: ...
        def sandboxEnvironments(self) -> SandboxEnvironmentsResource: ...
        def sessions(self) -> SessionsResource: ...

    @typing.type_check_only
    class SchedulesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class SemanticGovernancePoliciesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class ServingProfilesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class SkillsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class SolversResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class SpecialistPoolsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class StudiesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        @typing.type_check_only
        class TrialsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            def operations(self) -> OperationsResource: ...

        def operations(self) -> OperationsResource: ...
        def trials(self) -> TrialsResource: ...

    @typing.type_check_only
    class TaskStoresResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class TensorboardsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class ExperimentsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleProtobufEmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                    previous_response: GoogleLongrunningListOperationsResponse,
                ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                def wait(
                    self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
                ) -> GoogleLongrunningOperationHttpRequest: ...

            @typing.type_check_only
            class RunsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OperationsResource(googleapiclient.discovery.Resource):
                    def cancel(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def delete(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleProtobufEmptyHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> GoogleLongrunningOperationHttpRequest: ...
                    def list(
                        self,
                        *,
                        name: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        returnPartialSuccess: bool | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                        previous_response: GoogleLongrunningListOperationsResponse,
                    ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
                    def wait(
                        self,
                        *,
                        name: str,
                        timeout: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> GoogleLongrunningOperationHttpRequest: ...

                @typing.type_check_only
                class TimeSeriesResource(googleapiclient.discovery.Resource):
                    @typing.type_check_only
                    class OperationsResource(googleapiclient.discovery.Resource):
                        def cancel(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def delete(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleProtobufEmptyHttpRequest: ...
                        def get(
                            self, *, name: str, **kwargs: typing.Any
                        ) -> GoogleLongrunningOperationHttpRequest: ...
                        def list(
                            self,
                            *,
                            name: str,
                            filter: str | None = ...,
                            pageSize: int | None = ...,
                            pageToken: str | None = ...,
                            returnPartialSuccess: bool | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
                        def list_next(
                            self,
                            previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                            previous_response: GoogleLongrunningListOperationsResponse,
                        ) -> (
                            GoogleLongrunningListOperationsResponseHttpRequest | None
                        ): ...
                        def wait(
                            self,
                            *,
                            name: str,
                            timeout: str | None = ...,
                            **kwargs: typing.Any,
                        ) -> GoogleLongrunningOperationHttpRequest: ...

                    def operations(self) -> OperationsResource: ...

                def operations(self) -> OperationsResource: ...
                def timeSeries(self) -> TimeSeriesResource: ...

            def operations(self) -> OperationsResource: ...
            def runs(self) -> RunsResource: ...

        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def experiments(self) -> ExperimentsResource: ...
        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class TrainingPipelinesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                returnPartialSuccess: bool | None = ...,
                **kwargs: typing.Any,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: GoogleLongrunningListOperationsResponseHttpRequest,
                previous_response: GoogleLongrunningListOperationsResponse,
            ) -> GoogleLongrunningListOperationsResponseHttpRequest | None: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class TuningJobsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OperationsResource(googleapiclient.discovery.Resource):
            def cancel(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def delete(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleProtobufEmptyHttpRequest: ...
            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...
            def wait(
                self, *, name: str, timeout: str | None = ..., **kwargs: typing.Any
            ) -> GoogleLongrunningOperationHttpRequest: ...

        def operations(self) -> OperationsResource: ...

    @typing.type_check_only
    class V1beta1Resource(googleapiclient.discovery.Resource):
        def evaluateDataset(
            self,
            *,
            body: GoogleCloudAiplatformV1beta1EvaluateDatasetRequest,
            **kwargs: typing.Any,
        ) -> GoogleLongrunningOperationHttpRequest: ...
        def evaluateInstances(
            self,
            *,
            body: GoogleCloudAiplatformV1beta1EvaluateInstancesRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1EvaluateInstancesResponseHttpRequest: ...
        def generateInstanceRubrics(
            self,
            *,
            body: GoogleCloudAiplatformV1beta1GenerateInstanceRubricsRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1GenerateInstanceRubricsResponseHttpRequest: ...

    @typing.type_check_only
    class VertexExpressResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class EligibilityResource(googleapiclient.discovery.Resource):
            def check(
                self, **kwargs: typing.Any
            ) -> (
                GoogleCloudAiplatformV1beta1CheckSignUpEligibilityResponseHttpRequest
            ): ...

        def retrieveExpressProject(
            self, *, getDefaultApiKey: bool | None = ..., **kwargs: typing.Any
        ) -> GoogleCloudAiplatformV1beta1RetrieveExpressProjectResponseHttpRequest: ...
        def signUp(
            self,
            *,
            body: GoogleCloudAiplatformV1beta1SignUpRequest,
            **kwargs: typing.Any,
        ) -> GoogleCloudAiplatformV1beta1ExpressProjectHttpRequest: ...
        def Eligibility(self) -> EligibilityResource: ...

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
    def agents(self) -> AgentsResource: ...
    def apps(self) -> AppsResource: ...
    def batchPredictionJobs(self) -> BatchPredictionJobsResource: ...
    def collaborativeProjects(self) -> CollaborativeProjectsResource: ...
    def customJobs(self) -> CustomJobsResource: ...
    def dataLabelingJobs(self) -> DataLabelingJobsResource: ...
    def datasets(self) -> DatasetsResource: ...
    def deploymentResourcePools(self) -> DeploymentResourcePoolsResource: ...
    def edgeDevices(self) -> EdgeDevicesResource: ...
    def endpoints(self) -> EndpointsResource: ...
    def evaluationItems(self) -> EvaluationItemsResource: ...
    def evaluationMetrics(self) -> EvaluationMetricsResource: ...
    def evaluationRuns(self) -> EvaluationRunsResource: ...
    def evaluationSets(self) -> EvaluationSetsResource: ...
    def exampleStores(self) -> ExampleStoresResource: ...
    def extensionControllers(self) -> ExtensionControllersResource: ...
    def extensions(self) -> ExtensionsResource: ...
    def featureGroups(self) -> FeatureGroupsResource: ...
    def featureOnlineStores(self) -> FeatureOnlineStoresResource: ...
    def featurestores(self) -> FeaturestoresResource: ...
    def hyperparameterTuningJobs(self) -> HyperparameterTuningJobsResource: ...
    def indexEndpoints(self) -> IndexEndpointsResource: ...
    def indexes(self) -> IndexesResource: ...
    def interactions(self) -> InteractionsResource: ...
    def learningSets(self) -> LearningSetsResource: ...
    def media(self) -> MediaResource: ...
    def memoryBanks(self) -> MemoryBanksResource: ...
    def metadataStores(self) -> MetadataStoresResource: ...
    def migratableResources(self) -> MigratableResourcesResource: ...
    def modelDeploymentMonitoringJobs(
        self,
    ) -> ModelDeploymentMonitoringJobsResource: ...
    def modelMonitors(self) -> ModelMonitorsResource: ...
    def models(self) -> ModelsResource: ...
    def notebookExecutionJobs(self) -> NotebookExecutionJobsResource: ...
    def notebookRuntimeTemplates(self) -> NotebookRuntimeTemplatesResource: ...
    def notebookRuntimes(self) -> NotebookRuntimesResource: ...
    def onlineEvaluators(self) -> OnlineEvaluatorsResource: ...
    def operations(self) -> OperationsResource: ...
    def persistentResources(self) -> PersistentResourcesResource: ...
    def pipelineJobs(self) -> PipelineJobsResource: ...
    def projects(self) -> ProjectsResource: ...
    def publishers(self) -> PublishersResource: ...
    def ragCorpora(self) -> RagCorporaResource: ...
    def ragEngineConfig(self) -> RagEngineConfigResource: ...
    def reasoningEngines(self) -> ReasoningEnginesResource: ...
    def schedules(self) -> SchedulesResource: ...
    def semanticGovernancePolicies(self) -> SemanticGovernancePoliciesResource: ...
    def servingProfiles(self) -> ServingProfilesResource: ...
    def skills(self) -> SkillsResource: ...
    def solvers(self) -> SolversResource: ...
    def specialistPools(self) -> SpecialistPoolsResource: ...
    def studies(self) -> StudiesResource: ...
    def taskStores(self) -> TaskStoresResource: ...
    def tensorboards(self) -> TensorboardsResource: ...
    def trainingPipelines(self) -> TrainingPipelinesResource: ...
    def tuningJobs(self) -> TuningJobsResource: ...
    def v1beta1(self) -> V1beta1Resource: ...
    def vertexExpress(self) -> VertexExpressResource: ...

@typing.type_check_only
class GdataMediaHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GdataMedia: ...

@typing.type_check_only
class GenaiVertexV1beta1DeleteInteractionResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GenaiVertexV1beta1DeleteInteractionResponse: ...

@typing.type_check_only
class GenaiVertexV1beta1InteractionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GenaiVertexV1beta1Interaction: ...

@typing.type_check_only
class GenaiVertexV1beta1InteractionStreamingEventHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GenaiVertexV1beta1InteractionStreamingEvent: ...

@typing.type_check_only
class GenaiVertexV1beta1VoiceHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GenaiVertexV1beta1Voice: ...

@typing.type_check_only
class GoogleApiHttpBodyHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleApiHttpBody: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1A2ATaskRecordHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1A2ATaskRecord: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1A2aTaskHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1A2aTask: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AddArtifactResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AddArtifactResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AddContextArtifactsAndExecutionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AddContextArtifactsAndExecutionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AddContextChildrenResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AddContextChildrenResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AddExecutionEventsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AddExecutionEventsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AgentHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Agent: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScopeHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScope: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AnalyzedInvocationHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AnalyzedInvocation: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AnalyzedSessionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AnalyzedSession: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AnnotationSpecHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AnnotationSpec: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AppendA2aTaskEventsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AppendA2aTaskEventsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AppendEventResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AppendEventResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ArtifactHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Artifact: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AskContextsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AskContextsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AugmentPromptResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AugmentPromptResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1BatchEmbedContentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1BatchEmbedContentsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1BatchImportEvaluatedAnnotationsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1BatchImportEvaluatedAnnotationsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1BatchPredictionJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1BatchPredictionJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1BatchReadTensorboardTimeSeriesDataResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1BatchReadTensorboardTimeSeriesDataResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1CacheConfigHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1CacheConfig: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1CachedContentHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1CachedContent: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1CheckSignUpEligibilityResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1CheckSignUpEligibilityResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ClaudeFileHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ClaudeFile: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1CollaborativeProjectHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1CollaborativeProject: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ComputeTokensResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ComputeTokensResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ContextHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Context: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1CorroborateContentResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1CorroborateContentResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1CountTokensResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1CountTokensResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1CustomJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1CustomJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DataLabelingJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1DataLabelingJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DatasetHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Dataset: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DatasetVersionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1DatasetVersion: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DeleteFileResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1DeleteFileResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DeleteTaskArtifactResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1DeleteTaskArtifactResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DeploymentResourcePoolHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1DeploymentResourcePool: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DetectorHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Detector: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DirectPredictResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1DirectPredictResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DirectRawPredictResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1DirectRawPredictResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1DownloadFileResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1DownloadFileResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EmbedContentResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EmbedContentResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EnableModelResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EnableModelResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EndpointHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Endpoint: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EntityTypeHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EntityType: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EvaluateInstancesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EvaluateInstancesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EvaluationExperimentHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EvaluationExperiment: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EvaluationItemHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EvaluationItem: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EvaluationItemRevisionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EvaluationItemRevision: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EvaluationMetricHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EvaluationMetric: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EvaluationRunHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EvaluationRun: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EvaluationSetHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EvaluationSet: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1EvaluationSetRevisionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1EvaluationSetRevision: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExampleStoreHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ExampleStore: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExecuteCodeResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ExecuteCodeResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExecuteExtensionResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ExecuteExtensionResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExecutionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Execution: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExplainResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ExplainResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExpressProjectHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ExpressProject: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ExtensionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Extension: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeatureHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Feature: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeatureGroupHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeatureGroup: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeatureMonitorHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeatureMonitor: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeatureMonitorJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeatureMonitorJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeatureOnlineStoreHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeatureOnlineStore: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeatureViewHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeatureView: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeatureViewDirectWriteResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeatureViewDirectWriteResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeatureViewSyncHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeatureViewSync: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeaturestoreHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Featurestore: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeedbackContextHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeedbackContext: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FeedbackEntryHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FeedbackEntry: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FetchExamplesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FetchExamplesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FetchFeatureValuesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FetchFeatureValuesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1FindNeighborsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1FindNeighborsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1GenerateAccessTokenResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1GenerateAccessTokenResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1GenerateContentResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1GenerateContentResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1GenerateFetchAccessTokenResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1GenerateFetchAccessTokenResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1GenerateInstanceRubricsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1GenerateInstanceRubricsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1GenerateSyntheticDataResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1GenerateSyntheticDataResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1GenerateUserScenariosResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1GenerateUserScenariosResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1HyperparameterTuningJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1HyperparameterTuningJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1IndexHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Index: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1IndexEndpointHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1IndexEndpoint: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1LineageSubgraphHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1LineageSubgraph: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListA2aTasksResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListA2aTasksResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListAgentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListAgentsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListAnnotationsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListAnnotationsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListArtifactsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListArtifactsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListCachedContentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListCachedContentsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListContextsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListContextsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListCustomJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListCustomJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListDataItemsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListDataItemsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListDataLabelingJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListDataLabelingJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListDatasetVersionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListDatasetVersionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListDatasetsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListDatasetsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListDeploymentResourcePoolsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListDeploymentResourcePoolsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListDetectorRevisionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListDetectorRevisionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListDetectorsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListDetectorsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEndpointsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEndpointsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEntityTypesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEntityTypesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEvaluationExperimentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEvaluationExperimentsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEvaluationItemsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEvaluationItemsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEvaluationMetricsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEvaluationMetricsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEvaluationRunsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEvaluationRunsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEvaluationSetRevisionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEvaluationSetRevisionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEvaluationSetsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEvaluationSetsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListEventsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListEventsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListExampleStoresResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListExampleStoresResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListExecutionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListExecutionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListExtensionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListExtensionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeatureGroupsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeatureGroupsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeatureMonitorJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeatureMonitorJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeatureMonitorsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeatureMonitorsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeatureOnlineStoresResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeatureOnlineStoresResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeatureViewSyncsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeatureViewSyncsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeatureViewsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeatureViewsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeaturesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeaturesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeaturestoresResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeaturestoresResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFeedbackEntriesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFeedbackEntriesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListFilesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListFilesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListHyperparameterTuningJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListHyperparameterTuningJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListIndexEndpointsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListIndexEndpointsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListIndexesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListIndexesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListMemoriesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListMemoriesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListMemoryBanksResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListMemoryBanksResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListMetadataSchemasResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListMetadataSchemasResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListMetadataStoresResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListMetadataStoresResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListModelDeploymentMonitoringJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListModelDeploymentMonitoringJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListModelEvaluationSlicesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListModelEvaluationSlicesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListModelEvaluationsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListModelEvaluationsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListModelMonitoringJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListModelMonitoringJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListModelMonitorsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListModelMonitorsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListModelVersionCheckpointsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListModelVersionCheckpointsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListModelVersionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListModelVersionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListModelsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListModelsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListMonitoredAgentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListMonitoredAgentsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListNasJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListNasJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListNasTrialDetailsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListNasTrialDetailsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListNotebookExecutionJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListNotebookExecutionJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListNotebookRuntimeTemplatesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListNotebookRuntimeTemplatesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListNotebookRuntimesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListNotebookRuntimesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListOnlineEvaluatorsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListOnlineEvaluatorsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListOptimalTrialsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListOptimalTrialsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListPersistentResourcesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListPersistentResourcesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListPipelineJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListPipelineJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListPublisherModelsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListPublisherModelsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListRagCorporaResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListRagCorporaResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListRagDataSchemasResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListRagDataSchemasResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListRagFilesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListRagFilesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListRagMetadataResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListRagMetadataResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListReasoningEngineRuntimeRevisionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListReasoningEngineRuntimeRevisionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListReasoningEnginesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListReasoningEnginesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSavedQueriesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSavedQueriesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSchedulesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSchedulesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSemanticGovernancePoliciesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSemanticGovernancePoliciesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListServingProfilesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListServingProfilesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSessionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSessionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSkillRevisionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSkillRevisionsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSkillsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSkillsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListSpecialistPoolsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListSpecialistPoolsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListStudiesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListStudiesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTaskArtifactsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTaskArtifactsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTaskEventsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTaskEventsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTasksResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTasksResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTensorboardExperimentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTensorboardExperimentsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTensorboardRunsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTensorboardRunsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTensorboardTimeSeriesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTensorboardTimeSeriesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTensorboardsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTensorboardsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTrainingPipelinesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTrainingPipelinesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTrialsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTrialsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListTuningJobsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListTuningJobsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1MemoryHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Memory: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1MemoryBankHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1MemoryBank: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1MemoryRevisionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1MemoryRevision: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1MetadataSchemaHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1MetadataSchema: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1MetadataStoreHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1MetadataStore: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ModelHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Model: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ModelEvaluationHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ModelEvaluation: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ModelEvaluationSliceHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ModelEvaluationSlice: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ModelMonitorHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ModelMonitor: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ModelMonitoringJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ModelMonitoringJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1MonitoredAgentHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1MonitoredAgent: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1MoveArtifactResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1MoveArtifactResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1NasJobHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1NasJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1NasTrialDetailHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1NasTrialDetail: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1NotebookExecutionJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1NotebookExecutionJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1NotebookRuntimeHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1NotebookRuntime: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1NotebookRuntimeTemplateHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1OnlineEvaluatorHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1OnlineEvaluator: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1OptimizePromptResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1OptimizePromptResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1PersistentResourceHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1PersistentResource: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1PipelineJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1PipelineJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1PredictResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1PredictResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1PublisherModelHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1PublisherModel: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1PublisherModelConfigHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1PublisherModelConfig: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1PublisherModelEulaAcceptanceHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1PublisherModelEulaAcceptance: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1QueryDeployedModelsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1QueryDeployedModelsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1QueryExtensionResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1QueryExtensionResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1QueryReasoningEngineResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1QueryReasoningEngineResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RagCorpusHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RagCorpus: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RagDataSchemaHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RagDataSchema: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RagEngineConfigHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RagEngineConfig: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RagFileHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RagFile: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RagMetadataHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RagMetadata: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReadFeatureValuesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReadIndexDatapointsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReadIndexDatapointsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReadTensorboardBlobDataResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReadTensorboardBlobDataResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReadTensorboardSizeResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReadTensorboardSizeResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReadTensorboardTimeSeriesDataResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReadTensorboardTimeSeriesDataResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReasoningEngineHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReasoningEngine: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReasoningEngineRuntimeRevisionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReasoningEngineRuntimeRevision: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RecommendSpecResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RecommendSpecResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RemoveContextChildrenResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RemoveContextChildrenResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RemoveDatapointsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RemoveDatapointsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RemoveExamplesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RemoveExamplesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReportExecutionEventResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReportExecutionEventResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ReportRuntimeEventResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ReportRuntimeEventResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RetrieveContextsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RetrieveContextsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RetrieveExpressProjectResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RetrieveExpressProjectResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RetrieveMemoriesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RetrieveMemoriesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RetrieveProfilesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RetrieveProfilesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1RetrieveSkillsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1RetrieveSkillsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SandboxEnvironmentHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SandboxEnvironment: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshotHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshot: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplateHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ScheduleHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Schedule: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchAgentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchAgentsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchDataItemsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchDataItemsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchExamplesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchExamplesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchFeaturesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchFeaturesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchMigratableResourcesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchMigratableResourcesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SearchNearestEntitiesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SearchNearestEntitiesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SemanticGovernancePolicyHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SemanticGovernancePolicy: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SemanticGovernancePolicyEngineHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SemanticGovernancePolicyEngine: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ServingProfileHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ServingProfile: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SessionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Session: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SkillHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Skill: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SkillRevisionHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SkillRevision: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SpecialistPoolHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SpecialistPool: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SteerTaskResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SteerTaskResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1StreamingPredictResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1StreamingPredictResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1StudyHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Study: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1SyncFeatureViewResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1SyncFeatureViewResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TaskHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Task: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TaskArtifactFileHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1TaskArtifactFile: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TaskServerEventBatchHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1TaskServerEventBatch: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TensorboardHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Tensorboard: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TensorboardExperimentHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1TensorboardExperiment: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TensorboardRunHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1TensorboardRun: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TensorboardTimeSeriesHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1TensorboardTimeSeries: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TrainingPipelineHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1TrainingPipeline: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TrialHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1Trial: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1TuningJobHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1TuningJob: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1UploadArtifactResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1UploadArtifactResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1UpsertDatapointsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1UpsertDatapointsResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1UpsertExamplesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1UpsertExamplesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1WriteFeatureValuesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1WriteFeatureValuesResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataResponse: ...

@typing.type_check_only
class GoogleCloudAiplatformV1beta1WriteTensorboardRunDataResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudAiplatformV1beta1WriteTensorboardRunDataResponse: ...

@typing.type_check_only
class GoogleCloudLocationListLocationsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudLocationListLocationsResponse: ...

@typing.type_check_only
class GoogleCloudLocationLocationHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleCloudLocationLocation: ...

@typing.type_check_only
class GoogleIamV1PolicyHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleIamV1Policy: ...

@typing.type_check_only
class GoogleIamV1TestIamPermissionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleIamV1TestIamPermissionsResponse: ...

@typing.type_check_only
class GoogleLearningVertexApiInteractionsV1beta1DeleteVoiceResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleLearningVertexApiInteractionsV1beta1DeleteVoiceResponse: ...

@typing.type_check_only
class GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponse: ...

@typing.type_check_only
class GoogleLongrunningListOperationsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleLongrunningListOperationsResponse: ...

@typing.type_check_only
class GoogleLongrunningOperationHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleLongrunningOperation: ...

@typing.type_check_only
class GoogleProtobufEmptyHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoogleProtobufEmpty: ...

@typing.type_check_only
class BytesHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> bytes: ...
