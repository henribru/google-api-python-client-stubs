import collections.abc
import typing

import httplib2

import googleapiclient.discovery
import googleapiclient.http

from .schemas import *

_list = list

@typing.type_check_only
class DataflowResource(googleapiclient.discovery.Resource):
    @typing.type_check_only
    class FoldersResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class LocationsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class ConfigStoreSettingsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: ConfigStoreSetting,
                    configStoreSettingId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ConfigStoreSettingHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> EmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> ConfigStoreSettingHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListConfigStoreSettingsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListConfigStoreSettingsResponseHttpRequest,
                    previous_response: ListConfigStoreSettingsResponse,
                ) -> ListConfigStoreSettingsResponseHttpRequest | None: ...
                def resolve(
                    self,
                    *,
                    name: str,
                    body: ResolveConfigStoreSettingRequest,
                    **kwargs: typing.Any,
                ) -> ResolveConfigStoreSettingResponseHttpRequest: ...

            def configStoreSettings(self) -> ConfigStoreSettingsResource: ...

        def locations(self) -> LocationsResource: ...

    @typing.type_check_only
    class OrganizationsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class LocationsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class ConfigStoreSettingsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: ConfigStoreSetting,
                    configStoreSettingId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ConfigStoreSettingHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> EmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> ConfigStoreSettingHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListConfigStoreSettingsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListConfigStoreSettingsResponseHttpRequest,
                    previous_response: ListConfigStoreSettingsResponse,
                ) -> ListConfigStoreSettingsResponseHttpRequest | None: ...
                def resolve(
                    self,
                    *,
                    name: str,
                    body: ResolveConfigStoreSettingRequest,
                    **kwargs: typing.Any,
                ) -> ResolveConfigStoreSettingResponseHttpRequest: ...

            def configStoreSettings(self) -> ConfigStoreSettingsResource: ...

        def locations(self) -> LocationsResource: ...

    @typing.type_check_only
    class ProjectsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class JobsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class DebugResource(googleapiclient.discovery.Resource):
                def getConfig(
                    self,
                    *,
                    projectId: str,
                    jobId: str,
                    body: GetDebugConfigRequest,
                    **kwargs: typing.Any,
                ) -> GetDebugConfigResponseHttpRequest: ...
                def sendCapture(
                    self,
                    *,
                    projectId: str,
                    jobId: str,
                    body: SendDebugCaptureRequest,
                    **kwargs: typing.Any,
                ) -> SendDebugCaptureResponseHttpRequest: ...

            @typing.type_check_only
            class MessagesResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    projectId: str,
                    jobId: str,
                    endTime: str | None = ...,
                    location: str | None = ...,
                    minimumImportance: typing.Literal[
                        "JOB_MESSAGE_IMPORTANCE_UNKNOWN",
                        "JOB_MESSAGE_DEBUG",
                        "JOB_MESSAGE_DETAILED",
                        "JOB_MESSAGE_BASIC",
                        "JOB_MESSAGE_WARNING",
                        "JOB_MESSAGE_ERROR",
                    ]
                    | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    startTime: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListJobMessagesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListJobMessagesResponseHttpRequest,
                    previous_response: ListJobMessagesResponse,
                ) -> ListJobMessagesResponseHttpRequest | None: ...

            @typing.type_check_only
            class WorkItemsResource(googleapiclient.discovery.Resource):
                def lease(
                    self,
                    *,
                    projectId: str,
                    jobId: str,
                    body: LeaseWorkItemRequest,
                    **kwargs: typing.Any,
                ) -> LeaseWorkItemResponseHttpRequest: ...
                def reportStatus(
                    self,
                    *,
                    projectId: str,
                    jobId: str,
                    body: ReportWorkItemStatusRequest,
                    **kwargs: typing.Any,
                ) -> ReportWorkItemStatusResponseHttpRequest: ...

            def aggregated(
                self,
                *,
                projectId: str,
                createTimeRange_endTime: str | None = ...,
                createTimeRange_startTime: str | None = ...,
                filter: typing.Literal["UNKNOWN", "ALL", "TERMINATED", "ACTIVE"]
                | None = ...,
                filterExpression: str | None = ...,
                location: str | None = ...,
                name: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                regionalFanoutRequested: bool | None = ...,
                terminationTimeRange_endTime: str | None = ...,
                terminationTimeRange_startTime: str | None = ...,
                view: typing.Literal[
                    "JOB_VIEW_UNKNOWN",
                    "JOB_VIEW_SUMMARY",
                    "JOB_VIEW_ALL",
                    "JOB_VIEW_DESCRIPTION",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> ListJobsResponseHttpRequest: ...
            def aggregated_next(
                self,
                previous_request: ListJobsResponseHttpRequest,
                previous_response: ListJobsResponse,
            ) -> ListJobsResponseHttpRequest | None: ...
            def create(
                self,
                *,
                projectId: str,
                body: Job,
                location: str | None = ...,
                replaceJobId: str | None = ...,
                view: typing.Literal[
                    "JOB_VIEW_UNKNOWN",
                    "JOB_VIEW_SUMMARY",
                    "JOB_VIEW_ALL",
                    "JOB_VIEW_DESCRIPTION",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> JobHttpRequest: ...
            def get(
                self,
                *,
                projectId: str,
                jobId: str,
                location: str | None = ...,
                view: typing.Literal[
                    "JOB_VIEW_UNKNOWN",
                    "JOB_VIEW_SUMMARY",
                    "JOB_VIEW_ALL",
                    "JOB_VIEW_DESCRIPTION",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> JobHttpRequest: ...
            def getMetrics(
                self,
                *,
                projectId: str,
                jobId: str,
                location: str | None = ...,
                startTime: str | None = ...,
                **kwargs: typing.Any,
            ) -> JobMetricsHttpRequest: ...
            def list(
                self,
                *,
                projectId: str,
                createTimeRange_endTime: str | None = ...,
                createTimeRange_startTime: str | None = ...,
                filter: typing.Literal["UNKNOWN", "ALL", "TERMINATED", "ACTIVE"]
                | None = ...,
                filterExpression: str | None = ...,
                location: str | None = ...,
                name: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                regionalFanoutRequested: bool | None = ...,
                terminationTimeRange_endTime: str | None = ...,
                terminationTimeRange_startTime: str | None = ...,
                view: typing.Literal[
                    "JOB_VIEW_UNKNOWN",
                    "JOB_VIEW_SUMMARY",
                    "JOB_VIEW_ALL",
                    "JOB_VIEW_DESCRIPTION",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> ListJobsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListJobsResponseHttpRequest,
                previous_response: ListJobsResponse,
            ) -> ListJobsResponseHttpRequest | None: ...
            def snapshot(
                self,
                *,
                projectId: str,
                jobId: str,
                body: SnapshotJobRequest,
                **kwargs: typing.Any,
            ) -> SnapshotHttpRequest: ...
            def update(
                self,
                *,
                projectId: str,
                jobId: str,
                body: Job,
                location: str | None = ...,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> JobHttpRequest: ...
            def debug(self) -> DebugResource: ...
            def messages(self) -> MessagesResource: ...
            def workItems(self) -> WorkItemsResource: ...

        @typing.type_check_only
        class LocationsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class ConfigStoreSettingsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: ConfigStoreSetting,
                    configStoreSettingId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ConfigStoreSettingHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> EmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> ConfigStoreSettingHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListConfigStoreSettingsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListConfigStoreSettingsResponseHttpRequest,
                    previous_response: ListConfigStoreSettingsResponse,
                ) -> ListConfigStoreSettingsResponseHttpRequest | None: ...
                def resolve(
                    self,
                    *,
                    name: str,
                    body: ResolveConfigStoreSettingRequest,
                    **kwargs: typing.Any,
                ) -> ResolveConfigStoreSettingResponseHttpRequest: ...

            @typing.type_check_only
            class FlexTemplatesResource(googleapiclient.discovery.Resource):
                def launch(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    body: LaunchFlexTemplateRequest,
                    **kwargs: typing.Any,
                ) -> LaunchFlexTemplateResponseHttpRequest: ...

            @typing.type_check_only
            class JobsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class DebugResource(googleapiclient.discovery.Resource):
                    def getConfig(
                        self,
                        *,
                        projectId: str,
                        location: str,
                        jobId: str,
                        body: GetDebugConfigRequest,
                        **kwargs: typing.Any,
                    ) -> GetDebugConfigResponseHttpRequest: ...
                    def getWorkerStacktraces(
                        self,
                        *,
                        projectId: str,
                        location: str,
                        jobId: str,
                        body: GetWorkerStacktracesRequest,
                        **kwargs: typing.Any,
                    ) -> GetWorkerStacktracesResponseHttpRequest: ...
                    def sendCapture(
                        self,
                        *,
                        projectId: str,
                        location: str,
                        jobId: str,
                        body: SendDebugCaptureRequest,
                        **kwargs: typing.Any,
                    ) -> SendDebugCaptureResponseHttpRequest: ...

                @typing.type_check_only
                class MessagesResource(googleapiclient.discovery.Resource):
                    def list(
                        self,
                        *,
                        projectId: str,
                        location: str,
                        jobId: str,
                        endTime: str | None = ...,
                        minimumImportance: typing.Literal[
                            "JOB_MESSAGE_IMPORTANCE_UNKNOWN",
                            "JOB_MESSAGE_DEBUG",
                            "JOB_MESSAGE_DETAILED",
                            "JOB_MESSAGE_BASIC",
                            "JOB_MESSAGE_WARNING",
                            "JOB_MESSAGE_ERROR",
                        ]
                        | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        startTime: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListJobMessagesResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListJobMessagesResponseHttpRequest,
                        previous_response: ListJobMessagesResponse,
                    ) -> ListJobMessagesResponseHttpRequest | None: ...

                @typing.type_check_only
                class SnapshotsResource(googleapiclient.discovery.Resource):
                    def list(
                        self,
                        *,
                        projectId: str,
                        location: str,
                        jobId: str,
                        **kwargs: typing.Any,
                    ) -> ListSnapshotsResponseHttpRequest: ...

                @typing.type_check_only
                class StagesResource(googleapiclient.discovery.Resource):
                    def getExecutionDetails(
                        self,
                        *,
                        projectId: str,
                        location: str,
                        jobId: str,
                        stageId: str,
                        endTime: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        startTime: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> StageExecutionDetailsHttpRequest: ...
                    def getExecutionDetails_next(
                        self,
                        previous_request: StageExecutionDetailsHttpRequest,
                        previous_response: StageExecutionDetails,
                    ) -> StageExecutionDetailsHttpRequest | None: ...

                @typing.type_check_only
                class WorkItemsResource(googleapiclient.discovery.Resource):
                    def lease(
                        self,
                        *,
                        projectId: str,
                        location: str,
                        jobId: str,
                        body: LeaseWorkItemRequest,
                        **kwargs: typing.Any,
                    ) -> LeaseWorkItemResponseHttpRequest: ...
                    def reportStatus(
                        self,
                        *,
                        projectId: str,
                        location: str,
                        jobId: str,
                        body: ReportWorkItemStatusRequest,
                        **kwargs: typing.Any,
                    ) -> ReportWorkItemStatusResponseHttpRequest: ...

                def create(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    body: Job,
                    replaceJobId: str | None = ...,
                    view: typing.Literal[
                        "JOB_VIEW_UNKNOWN",
                        "JOB_VIEW_SUMMARY",
                        "JOB_VIEW_ALL",
                        "JOB_VIEW_DESCRIPTION",
                    ]
                    | None = ...,
                    **kwargs: typing.Any,
                ) -> JobHttpRequest: ...
                def get(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    jobId: str,
                    view: typing.Literal[
                        "JOB_VIEW_UNKNOWN",
                        "JOB_VIEW_SUMMARY",
                        "JOB_VIEW_ALL",
                        "JOB_VIEW_DESCRIPTION",
                    ]
                    | None = ...,
                    **kwargs: typing.Any,
                ) -> JobHttpRequest: ...
                def getExecutionDetails(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    jobId: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> JobExecutionDetailsHttpRequest: ...
                def getExecutionDetails_next(
                    self,
                    previous_request: JobExecutionDetailsHttpRequest,
                    previous_response: JobExecutionDetails,
                ) -> JobExecutionDetailsHttpRequest | None: ...
                def getMetrics(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    jobId: str,
                    startTime: str | None = ...,
                    **kwargs: typing.Any,
                ) -> JobMetricsHttpRequest: ...
                def list(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    createTimeRange_endTime: str | None = ...,
                    createTimeRange_startTime: str | None = ...,
                    filter: typing.Literal["UNKNOWN", "ALL", "TERMINATED", "ACTIVE"]
                    | None = ...,
                    filterExpression: str | None = ...,
                    name: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    regionalFanoutRequested: bool | None = ...,
                    terminationTimeRange_endTime: str | None = ...,
                    terminationTimeRange_startTime: str | None = ...,
                    view: typing.Literal[
                        "JOB_VIEW_UNKNOWN",
                        "JOB_VIEW_SUMMARY",
                        "JOB_VIEW_ALL",
                        "JOB_VIEW_DESCRIPTION",
                    ]
                    | None = ...,
                    **kwargs: typing.Any,
                ) -> ListJobsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListJobsResponseHttpRequest,
                    previous_response: ListJobsResponse,
                ) -> ListJobsResponseHttpRequest | None: ...
                def snapshot(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    jobId: str,
                    body: SnapshotJobRequest,
                    **kwargs: typing.Any,
                ) -> SnapshotHttpRequest: ...
                def update(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    jobId: str,
                    body: Job,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> JobHttpRequest: ...
                def debug(self) -> DebugResource: ...
                def messages(self) -> MessagesResource: ...
                def snapshots(self) -> SnapshotsResource: ...
                def stages(self) -> StagesResource: ...
                def workItems(self) -> WorkItemsResource: ...

            @typing.type_check_only
            class SnapshotsResource(googleapiclient.discovery.Resource):
                def delete(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    snapshotId: str,
                    **kwargs: typing.Any,
                ) -> DeleteSnapshotResponseHttpRequest: ...
                def get(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    snapshotId: str,
                    **kwargs: typing.Any,
                ) -> SnapshotHttpRequest: ...
                def list(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    jobId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListSnapshotsResponseHttpRequest: ...

            @typing.type_check_only
            class TemplatesResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    body: CreateJobFromTemplateRequest,
                    **kwargs: typing.Any,
                ) -> JobHttpRequest: ...
                def get(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    gcsPath: str | None = ...,
                    view: typing.Literal["METADATA_ONLY"] | None = ...,
                    **kwargs: typing.Any,
                ) -> GetTemplateResponseHttpRequest: ...
                def launch(
                    self,
                    *,
                    projectId: str,
                    location: str,
                    body: LaunchTemplateParameters,
                    dynamicTemplate_gcsPath: str | None = ...,
                    dynamicTemplate_stagingLocation: str | None = ...,
                    gcsPath: str | None = ...,
                    validateOnly: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> LaunchTemplateResponseHttpRequest: ...

            def workerMessages(
                self,
                *,
                projectId: str,
                location: str,
                body: SendWorkerMessagesRequest,
                **kwargs: typing.Any,
            ) -> SendWorkerMessagesResponseHttpRequest: ...
            def configStoreSettings(self) -> ConfigStoreSettingsResource: ...
            def flexTemplates(self) -> FlexTemplatesResource: ...
            def jobs(self) -> JobsResource: ...
            def snapshots(self) -> SnapshotsResource: ...
            def templates(self) -> TemplatesResource: ...

        @typing.type_check_only
        class SnapshotsResource(googleapiclient.discovery.Resource):
            def get(
                self,
                *,
                projectId: str,
                snapshotId: str,
                location: str | None = ...,
                **kwargs: typing.Any,
            ) -> SnapshotHttpRequest: ...
            def list(
                self,
                *,
                projectId: str,
                jobId: str | None = ...,
                location: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListSnapshotsResponseHttpRequest: ...

        @typing.type_check_only
        class TemplatesResource(googleapiclient.discovery.Resource):
            def create(
                self,
                *,
                projectId: str,
                body: CreateJobFromTemplateRequest,
                **kwargs: typing.Any,
            ) -> JobHttpRequest: ...
            def get(
                self,
                *,
                projectId: str,
                gcsPath: str | None = ...,
                location: str | None = ...,
                view: typing.Literal["METADATA_ONLY"] | None = ...,
                **kwargs: typing.Any,
            ) -> GetTemplateResponseHttpRequest: ...
            def launch(
                self,
                *,
                projectId: str,
                body: LaunchTemplateParameters,
                dynamicTemplate_gcsPath: str | None = ...,
                dynamicTemplate_stagingLocation: str | None = ...,
                gcsPath: str | None = ...,
                location: str | None = ...,
                validateOnly: bool | None = ...,
                **kwargs: typing.Any,
            ) -> LaunchTemplateResponseHttpRequest: ...

        def deleteSnapshots(
            self,
            *,
            projectId: str,
            location: str | None = ...,
            snapshotId: str | None = ...,
            **kwargs: typing.Any,
        ) -> DeleteSnapshotResponseHttpRequest: ...
        def workerMessages(
            self,
            *,
            projectId: str,
            body: SendWorkerMessagesRequest,
            **kwargs: typing.Any,
        ) -> SendWorkerMessagesResponseHttpRequest: ...
        def jobs(self) -> JobsResource: ...
        def locations(self) -> LocationsResource: ...
        def snapshots(self) -> SnapshotsResource: ...
        def templates(self) -> TemplatesResource: ...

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
    def folders(self) -> FoldersResource: ...
    def organizations(self) -> OrganizationsResource: ...
    def projects(self) -> ProjectsResource: ...

@typing.type_check_only
class ConfigStoreSettingHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ConfigStoreSetting: ...

@typing.type_check_only
class DeleteSnapshotResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> DeleteSnapshotResponse: ...

@typing.type_check_only
class EmptyHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Empty: ...

@typing.type_check_only
class GetDebugConfigResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GetDebugConfigResponse: ...

@typing.type_check_only
class GetTemplateResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GetTemplateResponse: ...

@typing.type_check_only
class GetWorkerStacktracesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GetWorkerStacktracesResponse: ...

@typing.type_check_only
class JobHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Job: ...

@typing.type_check_only
class JobExecutionDetailsHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> JobExecutionDetails: ...

@typing.type_check_only
class JobMetricsHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> JobMetrics: ...

@typing.type_check_only
class LaunchFlexTemplateResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> LaunchFlexTemplateResponse: ...

@typing.type_check_only
class LaunchTemplateResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> LaunchTemplateResponse: ...

@typing.type_check_only
class LeaseWorkItemResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> LeaseWorkItemResponse: ...

@typing.type_check_only
class ListConfigStoreSettingsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListConfigStoreSettingsResponse: ...

@typing.type_check_only
class ListJobMessagesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListJobMessagesResponse: ...

@typing.type_check_only
class ListJobsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListJobsResponse: ...

@typing.type_check_only
class ListSnapshotsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListSnapshotsResponse: ...

@typing.type_check_only
class ReportWorkItemStatusResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ReportWorkItemStatusResponse: ...

@typing.type_check_only
class ResolveConfigStoreSettingResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ResolveConfigStoreSettingResponse: ...

@typing.type_check_only
class SendDebugCaptureResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SendDebugCaptureResponse: ...

@typing.type_check_only
class SendWorkerMessagesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SendWorkerMessagesResponse: ...

@typing.type_check_only
class SnapshotHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Snapshot: ...

@typing.type_check_only
class StageExecutionDetailsHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> StageExecutionDetails: ...
