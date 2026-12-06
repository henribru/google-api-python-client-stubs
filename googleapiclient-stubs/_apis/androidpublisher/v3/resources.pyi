import collections.abc
import typing

import httplib2

import googleapiclient.discovery
import googleapiclient.http

from .schemas import *

_list = list

@typing.type_check_only
class AndroidPublisherResource(googleapiclient.discovery.Resource):
    @typing.type_check_only
    class ApplicationsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class DeviceTierConfigsResource(googleapiclient.discovery.Resource):
            def create(
                self,
                *,
                packageName: str,
                body: DeviceTierConfig,
                allowUnknownDevices: bool | None = ...,
                **kwargs: typing.Any,
            ) -> DeviceTierConfigHttpRequest: ...
            def get(
                self, *, packageName: str, deviceTierConfigId: str, **kwargs: typing.Any
            ) -> DeviceTierConfigHttpRequest: ...
            def list(
                self,
                *,
                packageName: str,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListDeviceTierConfigsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListDeviceTierConfigsResponseHttpRequest,
                previous_response: ListDeviceTierConfigsResponse,
            ) -> ListDeviceTierConfigsResponseHttpRequest | None: ...

        @typing.type_check_only
        class TracksResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class ReleasesResource(googleapiclient.discovery.Resource):
                def list(
                    self, *, parent: str, **kwargs: typing.Any
                ) -> ListReleaseSummariesResponseHttpRequest: ...

            def releases(self) -> ReleasesResource: ...

        def dataSafety(
            self,
            *,
            packageName: str,
            body: SafetyLabelsUpdateRequest,
            **kwargs: typing.Any,
        ) -> SafetyLabelsUpdateResponseHttpRequest: ...
        def deviceTierConfigs(self) -> DeviceTierConfigsResource: ...
        def tracks(self) -> TracksResource: ...

    @typing.type_check_only
    class ApprecoveryResource(googleapiclient.discovery.Resource):
        def addTargeting(
            self,
            *,
            packageName: str,
            appRecoveryId: str,
            body: AddTargetingRequest,
            **kwargs: typing.Any,
        ) -> AddTargetingResponseHttpRequest: ...
        def cancel(
            self,
            *,
            packageName: str,
            appRecoveryId: str,
            body: CancelAppRecoveryRequest,
            **kwargs: typing.Any,
        ) -> CancelAppRecoveryResponseHttpRequest: ...
        def create(
            self,
            *,
            packageName: str,
            body: CreateDraftAppRecoveryRequest,
            **kwargs: typing.Any,
        ) -> AppRecoveryActionHttpRequest: ...
        def deploy(
            self,
            *,
            packageName: str,
            appRecoveryId: str,
            body: DeployAppRecoveryRequest,
            **kwargs: typing.Any,
        ) -> DeployAppRecoveryResponseHttpRequest: ...
        def list(
            self,
            *,
            packageName: str,
            versionCode: str | None = ...,
            **kwargs: typing.Any,
        ) -> ListAppRecoveriesResponseHttpRequest: ...

    @typing.type_check_only
    class AppsigningResource(googleapiclient.discovery.Resource):
        def enrollApp(
            self, *, name: str, body: EnrollAppRequest, **kwargs: typing.Any
        ) -> EnrollAppResponseHttpRequest: ...
        def rotateAppSigningKey(
            self, *, name: str, body: RotateAppSigningKeyRequest, **kwargs: typing.Any
        ) -> RotateAppSigningKeyResponseHttpRequest: ...

    @typing.type_check_only
    class AppstoreappsreviewResource(googleapiclient.discovery.Resource):
        def createappstorehostedapp(
            self,
            *,
            appStorePackageName: str,
            body: CreateAppStoreHostedAppRequest,
            **kwargs: typing.Any,
        ) -> CreateAppStoreHostedAppResponseHttpRequest: ...
        def updateappstorehostedapp(
            self,
            *,
            appStorePackageName: str,
            body: UpdateAppStoreHostedAppRequest,
            **kwargs: typing.Any,
        ) -> UpdateAppStoreHostedAppResponseHttpRequest: ...
        def updateappstorehostedapppublishstatus(
            self,
            *,
            appStorePackageName: str,
            packageName: str,
            body: UpdateAppStoreHostedAppPublishStatusRequest,
            **kwargs: typing.Any,
        ) -> UpdateAppStoreHostedAppPublishStatusResponseHttpRequest: ...
        def uploadapk(
            self,
            *,
            appStorePackageName: str,
            packageName: str,
            body: UploadApkRequest,
            **kwargs: typing.Any,
        ) -> UploadApkResponseHttpRequest: ...
        def uploadappstoreapppolicydeclarationfile(
            self,
            *,
            appStorePackageName: str,
            packageName: str,
            body: UploadAppStoreAppPolicyDeclarationFileRequest,
            **kwargs: typing.Any,
        ) -> UploadAppStoreAppPolicyDeclarationFileResponseHttpRequest: ...
        def uploadimage(
            self,
            *,
            appStorePackageName: str,
            packageName: str,
            body: UploadImageRequest,
            **kwargs: typing.Any,
        ) -> UploadImageResponseHttpRequest: ...

    @typing.type_check_only
    class AppstorecatalogResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class RecentappviewsResource(googleapiclient.discovery.Resource):
            def get(
                self,
                *,
                appStorePackageName: str,
                playAppPackageName: str,
                **kwargs: typing.Any,
            ) -> RecentAppViewHttpRequest: ...

        @typing.type_check_only
        class RecentupdateeventsResource(googleapiclient.discovery.Resource):
            def list(
                self,
                *,
                appStorePackageName: str,
                endTime: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                startTime: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListRecentUpdateEventsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListRecentUpdateEventsResponseHttpRequest,
                previous_response: ListRecentUpdateEventsResponse,
            ) -> ListRecentUpdateEventsResponseHttpRequest | None: ...

        def recentappviews(self) -> RecentappviewsResource: ...
        def recentupdateevents(self) -> RecentupdateeventsResource: ...

    @typing.type_check_only
    class EditsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class ApksResource(googleapiclient.discovery.Resource):
            def addexternallyhosted(
                self,
                *,
                packageName: str,
                editId: str,
                body: ApksAddExternallyHostedRequest,
                **kwargs: typing.Any,
            ) -> ApksAddExternallyHostedResponseHttpRequest: ...
            def list(
                self, *, packageName: str, editId: str, **kwargs: typing.Any
            ) -> ApksListResponseHttpRequest: ...
            def upload(
                self, *, packageName: str, editId: str, **kwargs: typing.Any
            ) -> ApkHttpRequest: ...

        @typing.type_check_only
        class BundlesResource(googleapiclient.discovery.Resource):
            def list(
                self, *, packageName: str, editId: str, **kwargs: typing.Any
            ) -> BundlesListResponseHttpRequest: ...
            def upload(
                self,
                *,
                packageName: str,
                editId: str,
                ackBundleInstallationWarning: bool | None = ...,
                deviceTierConfigId: str | None = ...,
                **kwargs: typing.Any,
            ) -> BundleHttpRequest: ...

        @typing.type_check_only
        class CountryavailabilityResource(googleapiclient.discovery.Resource):
            def get(
                self, *, packageName: str, editId: str, track: str, **kwargs: typing.Any
            ) -> TrackCountryAvailabilityHttpRequest: ...

        @typing.type_check_only
        class DeobfuscationfilesResource(googleapiclient.discovery.Resource):
            def upload(
                self,
                *,
                packageName: str,
                editId: str,
                apkVersionCode: int,
                deobfuscationFileType: typing.Literal[
                    "deobfuscationFileTypeUnspecified", "proguard", "nativeCode"
                ],
                **kwargs: typing.Any,
            ) -> DeobfuscationFilesUploadResponseHttpRequest: ...

        @typing.type_check_only
        class DetailsResource(googleapiclient.discovery.Resource):
            def get(
                self, *, packageName: str, editId: str, **kwargs: typing.Any
            ) -> AppDetailsHttpRequest: ...
            def patch(
                self,
                *,
                packageName: str,
                editId: str,
                body: AppDetails,
                **kwargs: typing.Any,
            ) -> AppDetailsHttpRequest: ...
            def update(
                self,
                *,
                packageName: str,
                editId: str,
                body: AppDetails,
                **kwargs: typing.Any,
            ) -> AppDetailsHttpRequest: ...

        @typing.type_check_only
        class ExpansionfilesResource(googleapiclient.discovery.Resource):
            def get(
                self,
                *,
                packageName: str,
                editId: str,
                apkVersionCode: int,
                expansionFileType: typing.Literal[
                    "expansionFileTypeUnspecified", "main", "patch"
                ],
                **kwargs: typing.Any,
            ) -> ExpansionFileHttpRequest: ...
            def patch(
                self,
                *,
                packageName: str,
                editId: str,
                apkVersionCode: int,
                expansionFileType: typing.Literal[
                    "expansionFileTypeUnspecified", "main", "patch"
                ],
                body: ExpansionFile,
                **kwargs: typing.Any,
            ) -> ExpansionFileHttpRequest: ...
            def update(
                self,
                *,
                packageName: str,
                editId: str,
                apkVersionCode: int,
                expansionFileType: typing.Literal[
                    "expansionFileTypeUnspecified", "main", "patch"
                ],
                body: ExpansionFile,
                **kwargs: typing.Any,
            ) -> ExpansionFileHttpRequest: ...
            def upload(
                self,
                *,
                packageName: str,
                editId: str,
                apkVersionCode: int,
                expansionFileType: typing.Literal[
                    "expansionFileTypeUnspecified", "main", "patch"
                ],
                **kwargs: typing.Any,
            ) -> ExpansionFilesUploadResponseHttpRequest: ...

        @typing.type_check_only
        class ImagesResource(googleapiclient.discovery.Resource):
            def delete(
                self,
                *,
                packageName: str,
                editId: str,
                language: str,
                imageType: typing.Literal[
                    "appImageTypeUnspecified",
                    "phoneScreenshots",
                    "sevenInchScreenshots",
                    "tenInchScreenshots",
                    "tvScreenshots",
                    "wearScreenshots",
                    "icon",
                    "featureGraphic",
                    "tvBanner",
                ],
                imageId: str,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def deleteall(
                self,
                *,
                packageName: str,
                editId: str,
                language: str,
                imageType: typing.Literal[
                    "appImageTypeUnspecified",
                    "phoneScreenshots",
                    "sevenInchScreenshots",
                    "tenInchScreenshots",
                    "tvScreenshots",
                    "wearScreenshots",
                    "icon",
                    "featureGraphic",
                    "tvBanner",
                ],
                **kwargs: typing.Any,
            ) -> ImagesDeleteAllResponseHttpRequest: ...
            def list(
                self,
                *,
                packageName: str,
                editId: str,
                language: str,
                imageType: typing.Literal[
                    "appImageTypeUnspecified",
                    "phoneScreenshots",
                    "sevenInchScreenshots",
                    "tenInchScreenshots",
                    "tvScreenshots",
                    "wearScreenshots",
                    "icon",
                    "featureGraphic",
                    "tvBanner",
                ],
                **kwargs: typing.Any,
            ) -> ImagesListResponseHttpRequest: ...
            def upload(
                self,
                *,
                packageName: str,
                editId: str,
                language: str,
                imageType: typing.Literal[
                    "appImageTypeUnspecified",
                    "phoneScreenshots",
                    "sevenInchScreenshots",
                    "tenInchScreenshots",
                    "tvScreenshots",
                    "wearScreenshots",
                    "icon",
                    "featureGraphic",
                    "tvBanner",
                ],
                aiGeneratedState: typing.Literal[
                    "aiGeneratedStateUnspecified",
                    "aiGeneratedStateNotAiGenerated",
                    "aiGeneratedStateAiGeneratedDeveloperAttested",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> ImagesUploadResponseHttpRequest: ...

        @typing.type_check_only
        class ListingsResource(googleapiclient.discovery.Resource):
            def delete(
                self,
                *,
                packageName: str,
                editId: str,
                language: str,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def deleteall(
                self, *, packageName: str, editId: str, **kwargs: typing.Any
            ) -> googleapiclient.http.HttpRequest: ...
            def get(
                self,
                *,
                packageName: str,
                editId: str,
                language: str,
                **kwargs: typing.Any,
            ) -> ListingHttpRequest: ...
            def list(
                self, *, packageName: str, editId: str, **kwargs: typing.Any
            ) -> ListingsListResponseHttpRequest: ...
            def patch(
                self,
                *,
                packageName: str,
                editId: str,
                language: str,
                body: Listing,
                **kwargs: typing.Any,
            ) -> ListingHttpRequest: ...
            def update(
                self,
                *,
                packageName: str,
                editId: str,
                language: str,
                body: Listing,
                **kwargs: typing.Any,
            ) -> ListingHttpRequest: ...

        @typing.type_check_only
        class TestersResource(googleapiclient.discovery.Resource):
            def get(
                self, *, packageName: str, editId: str, track: str, **kwargs: typing.Any
            ) -> TestersHttpRequest: ...
            def patch(
                self,
                *,
                packageName: str,
                editId: str,
                track: str,
                body: Testers,
                **kwargs: typing.Any,
            ) -> TestersHttpRequest: ...
            def update(
                self,
                *,
                packageName: str,
                editId: str,
                track: str,
                body: Testers,
                **kwargs: typing.Any,
            ) -> TestersHttpRequest: ...

        @typing.type_check_only
        class TracksResource(googleapiclient.discovery.Resource):
            def create(
                self,
                *,
                packageName: str,
                editId: str,
                body: TrackConfig,
                **kwargs: typing.Any,
            ) -> TrackHttpRequest: ...
            def get(
                self, *, packageName: str, editId: str, track: str, **kwargs: typing.Any
            ) -> TrackHttpRequest: ...
            def list(
                self, *, packageName: str, editId: str, **kwargs: typing.Any
            ) -> TracksListResponseHttpRequest: ...
            def patch(
                self,
                *,
                packageName: str,
                editId: str,
                track: str,
                body: Track,
                **kwargs: typing.Any,
            ) -> TrackHttpRequest: ...
            def update(
                self,
                *,
                packageName: str,
                editId: str,
                track: str,
                body: Track,
                **kwargs: typing.Any,
            ) -> TrackHttpRequest: ...

        def commit(
            self,
            *,
            packageName: str,
            editId: str,
            changesInReviewBehavior: typing.Literal[
                "CHANGES_IN_REVIEW_BEHAVIOR_TYPE_UNSPECIFIED",
                "CANCEL_IN_REVIEW_AND_SUBMIT",
                "ERROR_IF_IN_REVIEW",
            ]
            | None = ...,
            changesNotSentForReview: bool | None = ...,
            **kwargs: typing.Any,
        ) -> AppEditHttpRequest: ...
        def delete(
            self, *, packageName: str, editId: str, **kwargs: typing.Any
        ) -> googleapiclient.http.HttpRequest: ...
        def get(
            self, *, packageName: str, editId: str, **kwargs: typing.Any
        ) -> AppEditHttpRequest: ...
        def insert(
            self, *, packageName: str, body: AppEdit, **kwargs: typing.Any
        ) -> AppEditHttpRequest: ...
        def validate(
            self, *, packageName: str, editId: str, **kwargs: typing.Any
        ) -> AppEditHttpRequest: ...
        def apks(self) -> ApksResource: ...
        def bundles(self) -> BundlesResource: ...
        def countryavailability(self) -> CountryavailabilityResource: ...
        def deobfuscationfiles(self) -> DeobfuscationfilesResource: ...
        def details(self) -> DetailsResource: ...
        def expansionfiles(self) -> ExpansionfilesResource: ...
        def images(self) -> ImagesResource: ...
        def listings(self) -> ListingsResource: ...
        def testers(self) -> TestersResource: ...
        def tracks(self) -> TracksResource: ...

    @typing.type_check_only
    class ExternaltransactionsResource(googleapiclient.discovery.Resource):
        def createexternaltransaction(
            self,
            *,
            parent: str,
            body: ExternalTransaction,
            externalTransactionId: str | None = ...,
            **kwargs: typing.Any,
        ) -> ExternalTransactionHttpRequest: ...
        def getexternaltransaction(
            self, *, name: str, **kwargs: typing.Any
        ) -> ExternalTransactionHttpRequest: ...
        def refundexternaltransaction(
            self,
            *,
            name: str,
            body: RefundExternalTransactionRequest,
            **kwargs: typing.Any,
        ) -> ExternalTransactionHttpRequest: ...

    @typing.type_check_only
    class GeneratedapksResource(googleapiclient.discovery.Resource):
        def download(
            self,
            *,
            packageName: str,
            versionCode: int,
            downloadId: str,
            **kwargs: typing.Any,
        ) -> googleapiclient.http.HttpRequest: ...
        def download_media(
            self,
            *,
            packageName: str,
            versionCode: int,
            downloadId: str,
            **kwargs: typing.Any,
        ) -> BytesHttpRequest: ...
        def list(
            self, *, packageName: str, versionCode: int, **kwargs: typing.Any
        ) -> GeneratedApksListResponseHttpRequest: ...

    @typing.type_check_only
    class GrantsResource(googleapiclient.discovery.Resource):
        def create(
            self, *, parent: str, body: Grant, **kwargs: typing.Any
        ) -> GrantHttpRequest: ...
        def delete(
            self, *, name: str, **kwargs: typing.Any
        ) -> googleapiclient.http.HttpRequest: ...
        def patch(
            self,
            *,
            name: str,
            body: Grant,
            updateMask: str | None = ...,
            **kwargs: typing.Any,
        ) -> GrantHttpRequest: ...

    @typing.type_check_only
    class InappproductsResource(googleapiclient.discovery.Resource):
        def batchDelete(
            self,
            *,
            packageName: str,
            body: InappproductsBatchDeleteRequest,
            **kwargs: typing.Any,
        ) -> googleapiclient.http.HttpRequest: ...
        def batchGet(
            self,
            *,
            packageName: str,
            sku: str | _list[str] | None = ...,
            **kwargs: typing.Any,
        ) -> InappproductsBatchGetResponseHttpRequest: ...
        def batchUpdate(
            self,
            *,
            packageName: str,
            body: InappproductsBatchUpdateRequest,
            **kwargs: typing.Any,
        ) -> InappproductsBatchUpdateResponseHttpRequest: ...
        def delete(
            self,
            *,
            packageName: str,
            sku: str,
            latencyTolerance: typing.Literal[
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_UNSPECIFIED",
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_SENSITIVE",
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_TOLERANT",
            ]
            | None = ...,
            **kwargs: typing.Any,
        ) -> googleapiclient.http.HttpRequest: ...
        def get(
            self, *, packageName: str, sku: str, **kwargs: typing.Any
        ) -> InAppProductHttpRequest: ...
        def insert(
            self,
            *,
            packageName: str,
            body: InAppProduct,
            autoConvertMissingPrices: bool | None = ...,
            **kwargs: typing.Any,
        ) -> InAppProductHttpRequest: ...
        def list(
            self,
            *,
            packageName: str,
            maxResults: int | None = ...,
            startIndex: int | None = ...,
            token: str | None = ...,
            **kwargs: typing.Any,
        ) -> InappproductsListResponseHttpRequest: ...
        def patch(
            self,
            *,
            packageName: str,
            sku: str,
            body: InAppProduct,
            autoConvertMissingPrices: bool | None = ...,
            latencyTolerance: typing.Literal[
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_UNSPECIFIED",
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_SENSITIVE",
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_TOLERANT",
            ]
            | None = ...,
            **kwargs: typing.Any,
        ) -> InAppProductHttpRequest: ...
        def update(
            self,
            *,
            packageName: str,
            sku: str,
            body: InAppProduct,
            allowMissing: bool | None = ...,
            autoConvertMissingPrices: bool | None = ...,
            latencyTolerance: typing.Literal[
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_UNSPECIFIED",
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_SENSITIVE",
                "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_TOLERANT",
            ]
            | None = ...,
            **kwargs: typing.Any,
        ) -> InAppProductHttpRequest: ...

    @typing.type_check_only
    class InternalappsharingartifactsResource(googleapiclient.discovery.Resource):
        def uploadapk(
            self, *, packageName: str, **kwargs: typing.Any
        ) -> InternalAppSharingArtifactHttpRequest: ...
        def uploadbundle(
            self, *, packageName: str, **kwargs: typing.Any
        ) -> InternalAppSharingArtifactHttpRequest: ...

    @typing.type_check_only
    class MonetizationResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class OnetimeproductsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class PurchaseOptionsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OffersResource(googleapiclient.discovery.Resource):
                    def activate(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        purchaseOptionId: str,
                        offerId: str,
                        body: ActivateOneTimeProductOfferRequest,
                        **kwargs: typing.Any,
                    ) -> OneTimeProductOfferHttpRequest: ...
                    def batchDelete(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        purchaseOptionId: str,
                        body: BatchDeleteOneTimeProductOffersRequest,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def batchGet(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        purchaseOptionId: str,
                        body: BatchGetOneTimeProductOffersRequest,
                        **kwargs: typing.Any,
                    ) -> BatchGetOneTimeProductOffersResponseHttpRequest: ...
                    def batchUpdate(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        purchaseOptionId: str,
                        body: BatchUpdateOneTimeProductOffersRequest,
                        **kwargs: typing.Any,
                    ) -> BatchUpdateOneTimeProductOffersResponseHttpRequest: ...
                    def batchUpdateStates(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        purchaseOptionId: str,
                        body: BatchUpdateOneTimeProductOfferStatesRequest,
                        **kwargs: typing.Any,
                    ) -> BatchUpdateOneTimeProductOfferStatesResponseHttpRequest: ...
                    def cancel(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        purchaseOptionId: str,
                        offerId: str,
                        body: CancelOneTimeProductOfferRequest,
                        **kwargs: typing.Any,
                    ) -> OneTimeProductOfferHttpRequest: ...
                    def deactivate(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        purchaseOptionId: str,
                        offerId: str,
                        body: DeactivateOneTimeProductOfferRequest,
                        **kwargs: typing.Any,
                    ) -> OneTimeProductOfferHttpRequest: ...
                    def list(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        purchaseOptionId: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListOneTimeProductOffersResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListOneTimeProductOffersResponseHttpRequest,
                        previous_response: ListOneTimeProductOffersResponse,
                    ) -> ListOneTimeProductOffersResponseHttpRequest | None: ...

                def batchDelete(
                    self,
                    *,
                    packageName: str,
                    productId: str,
                    body: BatchDeletePurchaseOptionsRequest,
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def batchUpdateStates(
                    self,
                    *,
                    packageName: str,
                    productId: str,
                    body: BatchUpdatePurchaseOptionStatesRequest,
                    **kwargs: typing.Any,
                ) -> BatchUpdatePurchaseOptionStatesResponseHttpRequest: ...
                def offers(self) -> OffersResource: ...

            def batchDelete(
                self,
                *,
                packageName: str,
                body: BatchDeleteOneTimeProductsRequest,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def batchGet(
                self,
                *,
                packageName: str,
                productIds: str | _list[str] | None = ...,
                **kwargs: typing.Any,
            ) -> BatchGetOneTimeProductsResponseHttpRequest: ...
            def batchUpdate(
                self,
                *,
                packageName: str,
                body: BatchUpdateOneTimeProductsRequest,
                **kwargs: typing.Any,
            ) -> BatchUpdateOneTimeProductsResponseHttpRequest: ...
            def delete(
                self,
                *,
                packageName: str,
                productId: str,
                latencyTolerance: typing.Literal[
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_UNSPECIFIED",
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_SENSITIVE",
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_TOLERANT",
                ]
                | None = ...,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def get(
                self, *, packageName: str, productId: str, **kwargs: typing.Any
            ) -> OneTimeProductHttpRequest: ...
            def list(
                self,
                *,
                packageName: str,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListOneTimeProductsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListOneTimeProductsResponseHttpRequest,
                previous_response: ListOneTimeProductsResponse,
            ) -> ListOneTimeProductsResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                packageName: str,
                productId: str,
                body: OneTimeProduct,
                allowMissing: bool | None = ...,
                latencyTolerance: typing.Literal[
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_UNSPECIFIED",
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_SENSITIVE",
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_TOLERANT",
                ]
                | None = ...,
                regionsVersion_version: str | None = ...,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> OneTimeProductHttpRequest: ...
            def purchaseOptions(self) -> PurchaseOptionsResource: ...

        @typing.type_check_only
        class SubscriptionsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class BasePlansResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OffersResource(googleapiclient.discovery.Resource):
                    def activate(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        offerId: str,
                        body: ActivateSubscriptionOfferRequest,
                        **kwargs: typing.Any,
                    ) -> SubscriptionOfferHttpRequest: ...
                    def batchGet(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        body: BatchGetSubscriptionOffersRequest,
                        **kwargs: typing.Any,
                    ) -> BatchGetSubscriptionOffersResponseHttpRequest: ...
                    def batchUpdate(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        body: BatchUpdateSubscriptionOffersRequest,
                        **kwargs: typing.Any,
                    ) -> BatchUpdateSubscriptionOffersResponseHttpRequest: ...
                    def batchUpdateStates(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        body: BatchUpdateSubscriptionOfferStatesRequest,
                        **kwargs: typing.Any,
                    ) -> BatchUpdateSubscriptionOfferStatesResponseHttpRequest: ...
                    def create(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        body: SubscriptionOffer,
                        offerId: str | None = ...,
                        regionsVersion_version: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> SubscriptionOfferHttpRequest: ...
                    def deactivate(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        offerId: str,
                        body: DeactivateSubscriptionOfferRequest,
                        **kwargs: typing.Any,
                    ) -> SubscriptionOfferHttpRequest: ...
                    def delete(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        offerId: str,
                        **kwargs: typing.Any,
                    ) -> googleapiclient.http.HttpRequest: ...
                    def get(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        offerId: str,
                        **kwargs: typing.Any,
                    ) -> SubscriptionOfferHttpRequest: ...
                    def list(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListSubscriptionOffersResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListSubscriptionOffersResponseHttpRequest,
                        previous_response: ListSubscriptionOffersResponse,
                    ) -> ListSubscriptionOffersResponseHttpRequest | None: ...
                    def patch(
                        self,
                        *,
                        packageName: str,
                        productId: str,
                        basePlanId: str,
                        offerId: str,
                        body: SubscriptionOffer,
                        allowMissing: bool | None = ...,
                        latencyTolerance: typing.Literal[
                            "PRODUCT_UPDATE_LATENCY_TOLERANCE_UNSPECIFIED",
                            "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_SENSITIVE",
                            "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_TOLERANT",
                        ]
                        | None = ...,
                        regionsVersion_version: str | None = ...,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> SubscriptionOfferHttpRequest: ...

                def activate(
                    self,
                    *,
                    packageName: str,
                    productId: str,
                    basePlanId: str,
                    body: ActivateBasePlanRequest,
                    **kwargs: typing.Any,
                ) -> SubscriptionHttpRequest: ...
                def batchMigratePrices(
                    self,
                    *,
                    packageName: str,
                    productId: str,
                    body: BatchMigrateBasePlanPricesRequest,
                    **kwargs: typing.Any,
                ) -> BatchMigrateBasePlanPricesResponseHttpRequest: ...
                def batchUpdateStates(
                    self,
                    *,
                    packageName: str,
                    productId: str,
                    body: BatchUpdateBasePlanStatesRequest,
                    **kwargs: typing.Any,
                ) -> BatchUpdateBasePlanStatesResponseHttpRequest: ...
                def deactivate(
                    self,
                    *,
                    packageName: str,
                    productId: str,
                    basePlanId: str,
                    body: DeactivateBasePlanRequest,
                    **kwargs: typing.Any,
                ) -> SubscriptionHttpRequest: ...
                def delete(
                    self,
                    *,
                    packageName: str,
                    productId: str,
                    basePlanId: str,
                    **kwargs: typing.Any,
                ) -> googleapiclient.http.HttpRequest: ...
                def migratePrices(
                    self,
                    *,
                    packageName: str,
                    productId: str,
                    basePlanId: str,
                    body: MigrateBasePlanPricesRequest,
                    **kwargs: typing.Any,
                ) -> MigrateBasePlanPricesResponseHttpRequest: ...
                def offers(self) -> OffersResource: ...

            def archive(
                self,
                *,
                packageName: str,
                productId: str,
                body: ArchiveSubscriptionRequest,
                **kwargs: typing.Any,
            ) -> SubscriptionHttpRequest: ...
            def batchGet(
                self,
                *,
                packageName: str,
                productIds: str | _list[str] | None = ...,
                **kwargs: typing.Any,
            ) -> BatchGetSubscriptionsResponseHttpRequest: ...
            def batchUpdate(
                self,
                *,
                packageName: str,
                body: BatchUpdateSubscriptionsRequest,
                **kwargs: typing.Any,
            ) -> BatchUpdateSubscriptionsResponseHttpRequest: ...
            def create(
                self,
                *,
                packageName: str,
                body: Subscription,
                productId: str | None = ...,
                regionsVersion_version: str | None = ...,
                **kwargs: typing.Any,
            ) -> SubscriptionHttpRequest: ...
            def delete(
                self, *, packageName: str, productId: str, **kwargs: typing.Any
            ) -> googleapiclient.http.HttpRequest: ...
            def get(
                self, *, packageName: str, productId: str, **kwargs: typing.Any
            ) -> SubscriptionHttpRequest: ...
            def list(
                self,
                *,
                packageName: str,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                showArchived: bool | None = ...,
                **kwargs: typing.Any,
            ) -> ListSubscriptionsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListSubscriptionsResponseHttpRequest,
                previous_response: ListSubscriptionsResponse,
            ) -> ListSubscriptionsResponseHttpRequest | None: ...
            def patch(
                self,
                *,
                packageName: str,
                productId: str,
                body: Subscription,
                allowMissing: bool | None = ...,
                latencyTolerance: typing.Literal[
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_UNSPECIFIED",
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_SENSITIVE",
                    "PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_TOLERANT",
                ]
                | None = ...,
                regionsVersion_version: str | None = ...,
                updateMask: str | None = ...,
                **kwargs: typing.Any,
            ) -> SubscriptionHttpRequest: ...
            def basePlans(self) -> BasePlansResource: ...

        def convertRegionPrices(
            self,
            *,
            packageName: str,
            body: ConvertRegionPricesRequest,
            **kwargs: typing.Any,
        ) -> ConvertRegionPricesResponseHttpRequest: ...
        def onetimeproducts(self) -> OnetimeproductsResource: ...
        def subscriptions(self) -> SubscriptionsResource: ...

    @typing.type_check_only
    class OrdersResource(googleapiclient.discovery.Resource):
        def batchget(
            self,
            *,
            packageName: str,
            orderIds: str | _list[str] | None = ...,
            **kwargs: typing.Any,
        ) -> BatchGetOrdersResponseHttpRequest: ...
        def get(
            self, *, packageName: str, orderId: str, **kwargs: typing.Any
        ) -> OrderHttpRequest: ...
        def refund(
            self,
            *,
            packageName: str,
            orderId: str,
            revoke: bool | None = ...,
            **kwargs: typing.Any,
        ) -> googleapiclient.http.HttpRequest: ...
        def reviewrefund(
            self,
            *,
            packageName: str,
            orderId: str,
            body: OrdersReviewRefundRequest,
            **kwargs: typing.Any,
        ) -> googleapiclient.http.HttpRequest: ...

    @typing.type_check_only
    class PurchasesResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class ProductsResource(googleapiclient.discovery.Resource):
            def acknowledge(
                self,
                *,
                packageName: str,
                productId: str,
                token: str,
                body: ProductPurchasesAcknowledgeRequest,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def consume(
                self,
                *,
                packageName: str,
                productId: str,
                token: str,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def get(
                self,
                *,
                packageName: str,
                productId: str,
                token: str,
                **kwargs: typing.Any,
            ) -> ProductPurchaseHttpRequest: ...

        @typing.type_check_only
        class Productsv2Resource(googleapiclient.discovery.Resource):
            def getproductpurchasev2(
                self, *, packageName: str, token: str, **kwargs: typing.Any
            ) -> ProductPurchaseV2HttpRequest: ...

        @typing.type_check_only
        class SubscriptionsResource(googleapiclient.discovery.Resource):
            def acknowledge(
                self,
                *,
                packageName: str,
                subscriptionId: str,
                token: str,
                body: SubscriptionPurchasesAcknowledgeRequest,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def cancel(
                self,
                *,
                packageName: str,
                subscriptionId: str,
                token: str,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def defer(
                self,
                *,
                packageName: str,
                subscriptionId: str,
                token: str,
                body: SubscriptionPurchasesDeferRequest,
                **kwargs: typing.Any,
            ) -> SubscriptionPurchasesDeferResponseHttpRequest: ...

        @typing.type_check_only
        class Subscriptionsv2Resource(googleapiclient.discovery.Resource):
            def activateoffertargeting(
                self,
                *,
                packageName: str,
                purchaseToken: str,
                body: ActivateOfferTargetingRequest,
                **kwargs: typing.Any,
            ) -> ActivateOfferTargetingResponseHttpRequest: ...
            def cancel(
                self,
                *,
                packageName: str,
                token: str,
                body: CancelSubscriptionPurchaseRequest,
                **kwargs: typing.Any,
            ) -> CancelSubscriptionPurchaseResponseHttpRequest: ...
            def cancelplantransition(
                self,
                *,
                packageName: str,
                token: str,
                body: CancelPlanTransitionRequest,
                **kwargs: typing.Any,
            ) -> CancelPlanTransitionResponseHttpRequest: ...
            def deactivateoffertargeting(
                self,
                *,
                packageName: str,
                purchaseToken: str,
                body: DeactivateOfferTargetingRequest,
                **kwargs: typing.Any,
            ) -> DeactivateOfferTargetingResponseHttpRequest: ...
            def defer(
                self,
                *,
                packageName: str,
                token: str,
                body: DeferSubscriptionPurchaseRequest,
                **kwargs: typing.Any,
            ) -> DeferSubscriptionPurchaseResponseHttpRequest: ...
            def get(
                self, *, packageName: str, token: str, **kwargs: typing.Any
            ) -> SubscriptionPurchaseV2HttpRequest: ...
            def revoke(
                self,
                *,
                packageName: str,
                token: str,
                body: RevokeSubscriptionPurchaseRequest,
                **kwargs: typing.Any,
            ) -> RevokeSubscriptionPurchaseResponseHttpRequest: ...
            def scheduleplantransition(
                self,
                *,
                packageName: str,
                token: str,
                body: SchedulePlanTransitionRequest,
                **kwargs: typing.Any,
            ) -> SchedulePlanTransitionResponseHttpRequest: ...

        @typing.type_check_only
        class VoidedpurchasesResource(googleapiclient.discovery.Resource):
            def list(
                self,
                *,
                packageName: str,
                endTime: str | None = ...,
                includeQuantityBasedPartialRefund: bool | None = ...,
                maxResults: int | None = ...,
                startIndex: int | None = ...,
                startTime: str | None = ...,
                token: str | None = ...,
                type: int | None = ...,
                **kwargs: typing.Any,
            ) -> VoidedPurchasesListResponseHttpRequest: ...

        def products(self) -> ProductsResource: ...
        def productsv2(self) -> Productsv2Resource: ...
        def subscriptions(self) -> SubscriptionsResource: ...
        def subscriptionsv2(self) -> Subscriptionsv2Resource: ...
        def voidedpurchases(self) -> VoidedpurchasesResource: ...

    @typing.type_check_only
    class ReviewsResource(googleapiclient.discovery.Resource):
        def get(
            self,
            *,
            packageName: str,
            reviewId: str,
            translationLanguage: str | None = ...,
            **kwargs: typing.Any,
        ) -> ReviewHttpRequest: ...
        def list(
            self,
            *,
            packageName: str,
            maxResults: int | None = ...,
            startIndex: int | None = ...,
            token: str | None = ...,
            translationLanguage: str | None = ...,
            **kwargs: typing.Any,
        ) -> ReviewsListResponseHttpRequest: ...
        def reply(
            self,
            *,
            packageName: str,
            reviewId: str,
            body: ReviewsReplyRequest,
            **kwargs: typing.Any,
        ) -> ReviewsReplyResponseHttpRequest: ...

    @typing.type_check_only
    class SystemapksResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class VariantsResource(googleapiclient.discovery.Resource):
            def create(
                self,
                *,
                packageName: str,
                versionCode: str,
                body: Variant,
                **kwargs: typing.Any,
            ) -> VariantHttpRequest: ...
            def download(
                self,
                *,
                packageName: str,
                versionCode: str,
                variantId: int,
                **kwargs: typing.Any,
            ) -> googleapiclient.http.HttpRequest: ...
            def download_media(
                self,
                *,
                packageName: str,
                versionCode: str,
                variantId: int,
                **kwargs: typing.Any,
            ) -> BytesHttpRequest: ...
            def get(
                self,
                *,
                packageName: str,
                versionCode: str,
                variantId: int,
                **kwargs: typing.Any,
            ) -> VariantHttpRequest: ...
            def list(
                self, *, packageName: str, versionCode: str, **kwargs: typing.Any
            ) -> SystemApksListResponseHttpRequest: ...

        def variants(self) -> VariantsResource: ...

    @typing.type_check_only
    class UsersResource(googleapiclient.discovery.Resource):
        def create(
            self, *, parent: str, body: User, **kwargs: typing.Any
        ) -> UserHttpRequest: ...
        def delete(
            self, *, name: str, **kwargs: typing.Any
        ) -> googleapiclient.http.HttpRequest: ...
        def list(
            self,
            *,
            parent: str,
            pageSize: int | None = ...,
            pageToken: str | None = ...,
            **kwargs: typing.Any,
        ) -> ListUsersResponseHttpRequest: ...
        def list_next(
            self,
            previous_request: ListUsersResponseHttpRequest,
            previous_response: ListUsersResponse,
        ) -> ListUsersResponseHttpRequest | None: ...
        def patch(
            self,
            *,
            name: str,
            body: User,
            updateMask: str | None = ...,
            **kwargs: typing.Any,
        ) -> UserHttpRequest: ...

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
    def applications(self) -> ApplicationsResource: ...
    def apprecovery(self) -> ApprecoveryResource: ...
    def appsigning(self) -> AppsigningResource: ...
    def appstoreappsreview(self) -> AppstoreappsreviewResource: ...
    def appstorecatalog(self) -> AppstorecatalogResource: ...
    def edits(self) -> EditsResource: ...
    def externaltransactions(self) -> ExternaltransactionsResource: ...
    def generatedapks(self) -> GeneratedapksResource: ...
    def grants(self) -> GrantsResource: ...
    def inappproducts(self) -> InappproductsResource: ...
    def internalappsharingartifacts(self) -> InternalappsharingartifactsResource: ...
    def monetization(self) -> MonetizationResource: ...
    def orders(self) -> OrdersResource: ...
    def purchases(self) -> PurchasesResource: ...
    def reviews(self) -> ReviewsResource: ...
    def systemapks(self) -> SystemapksResource: ...
    def users(self) -> UsersResource: ...

@typing.type_check_only
class ActivateOfferTargetingResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ActivateOfferTargetingResponse: ...

@typing.type_check_only
class AddTargetingResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> AddTargetingResponse: ...

@typing.type_check_only
class ApkHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Apk: ...

@typing.type_check_only
class ApksAddExternallyHostedResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ApksAddExternallyHostedResponse: ...

@typing.type_check_only
class ApksListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ApksListResponse: ...

@typing.type_check_only
class AppDetailsHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> AppDetails: ...

@typing.type_check_only
class AppEditHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> AppEdit: ...

@typing.type_check_only
class AppRecoveryActionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> AppRecoveryAction: ...

@typing.type_check_only
class BatchGetOneTimeProductOffersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchGetOneTimeProductOffersResponse: ...

@typing.type_check_only
class BatchGetOneTimeProductsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchGetOneTimeProductsResponse: ...

@typing.type_check_only
class BatchGetOrdersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchGetOrdersResponse: ...

@typing.type_check_only
class BatchGetSubscriptionOffersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchGetSubscriptionOffersResponse: ...

@typing.type_check_only
class BatchGetSubscriptionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchGetSubscriptionsResponse: ...

@typing.type_check_only
class BatchMigrateBasePlanPricesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchMigrateBasePlanPricesResponse: ...

@typing.type_check_only
class BatchUpdateBasePlanStatesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchUpdateBasePlanStatesResponse: ...

@typing.type_check_only
class BatchUpdateOneTimeProductOfferStatesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchUpdateOneTimeProductOfferStatesResponse: ...

@typing.type_check_only
class BatchUpdateOneTimeProductOffersResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchUpdateOneTimeProductOffersResponse: ...

@typing.type_check_only
class BatchUpdateOneTimeProductsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchUpdateOneTimeProductsResponse: ...

@typing.type_check_only
class BatchUpdatePurchaseOptionStatesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchUpdatePurchaseOptionStatesResponse: ...

@typing.type_check_only
class BatchUpdateSubscriptionOfferStatesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchUpdateSubscriptionOfferStatesResponse: ...

@typing.type_check_only
class BatchUpdateSubscriptionOffersResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchUpdateSubscriptionOffersResponse: ...

@typing.type_check_only
class BatchUpdateSubscriptionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BatchUpdateSubscriptionsResponse: ...

@typing.type_check_only
class BundleHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Bundle: ...

@typing.type_check_only
class BundlesListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> BundlesListResponse: ...

@typing.type_check_only
class CancelAppRecoveryResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> CancelAppRecoveryResponse: ...

@typing.type_check_only
class CancelPlanTransitionResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> CancelPlanTransitionResponse: ...

@typing.type_check_only
class CancelSubscriptionPurchaseResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> CancelSubscriptionPurchaseResponse: ...

@typing.type_check_only
class ConvertRegionPricesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ConvertRegionPricesResponse: ...

@typing.type_check_only
class CreateAppStoreHostedAppResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> CreateAppStoreHostedAppResponse: ...

@typing.type_check_only
class DeactivateOfferTargetingResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> DeactivateOfferTargetingResponse: ...

@typing.type_check_only
class DeferSubscriptionPurchaseResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> DeferSubscriptionPurchaseResponse: ...

@typing.type_check_only
class DeobfuscationFilesUploadResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> DeobfuscationFilesUploadResponse: ...

@typing.type_check_only
class DeployAppRecoveryResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> DeployAppRecoveryResponse: ...

@typing.type_check_only
class DeviceTierConfigHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> DeviceTierConfig: ...

@typing.type_check_only
class EnrollAppResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> EnrollAppResponse: ...

@typing.type_check_only
class ExpansionFileHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ExpansionFile: ...

@typing.type_check_only
class ExpansionFilesUploadResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ExpansionFilesUploadResponse: ...

@typing.type_check_only
class ExternalTransactionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ExternalTransaction: ...

@typing.type_check_only
class GeneratedApksListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GeneratedApksListResponse: ...

@typing.type_check_only
class GrantHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Grant: ...

@typing.type_check_only
class ImagesDeleteAllResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ImagesDeleteAllResponse: ...

@typing.type_check_only
class ImagesListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ImagesListResponse: ...

@typing.type_check_only
class ImagesUploadResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ImagesUploadResponse: ...

@typing.type_check_only
class InAppProductHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> InAppProduct: ...

@typing.type_check_only
class InappproductsBatchGetResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> InappproductsBatchGetResponse: ...

@typing.type_check_only
class InappproductsBatchUpdateResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> InappproductsBatchUpdateResponse: ...

@typing.type_check_only
class InappproductsListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> InappproductsListResponse: ...

@typing.type_check_only
class InternalAppSharingArtifactHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> InternalAppSharingArtifact: ...

@typing.type_check_only
class ListAppRecoveriesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListAppRecoveriesResponse: ...

@typing.type_check_only
class ListDeviceTierConfigsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDeviceTierConfigsResponse: ...

@typing.type_check_only
class ListOneTimeProductOffersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListOneTimeProductOffersResponse: ...

@typing.type_check_only
class ListOneTimeProductsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListOneTimeProductsResponse: ...

@typing.type_check_only
class ListRecentUpdateEventsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListRecentUpdateEventsResponse: ...

@typing.type_check_only
class ListReleaseSummariesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListReleaseSummariesResponse: ...

@typing.type_check_only
class ListSubscriptionOffersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListSubscriptionOffersResponse: ...

@typing.type_check_only
class ListSubscriptionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListSubscriptionsResponse: ...

@typing.type_check_only
class ListUsersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListUsersResponse: ...

@typing.type_check_only
class ListingHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Listing: ...

@typing.type_check_only
class ListingsListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListingsListResponse: ...

@typing.type_check_only
class MigrateBasePlanPricesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> MigrateBasePlanPricesResponse: ...

@typing.type_check_only
class OneTimeProductHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> OneTimeProduct: ...

@typing.type_check_only
class OneTimeProductOfferHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> OneTimeProductOffer: ...

@typing.type_check_only
class OrderHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Order: ...

@typing.type_check_only
class ProductPurchaseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ProductPurchase: ...

@typing.type_check_only
class ProductPurchaseV2HttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ProductPurchaseV2: ...

@typing.type_check_only
class RecentAppViewHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> RecentAppView: ...

@typing.type_check_only
class ReviewHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Review: ...

@typing.type_check_only
class ReviewsListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ReviewsListResponse: ...

@typing.type_check_only
class ReviewsReplyResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ReviewsReplyResponse: ...

@typing.type_check_only
class RevokeSubscriptionPurchaseResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> RevokeSubscriptionPurchaseResponse: ...

@typing.type_check_only
class RotateAppSigningKeyResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> RotateAppSigningKeyResponse: ...

@typing.type_check_only
class SafetyLabelsUpdateResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SafetyLabelsUpdateResponse: ...

@typing.type_check_only
class SchedulePlanTransitionResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SchedulePlanTransitionResponse: ...

@typing.type_check_only
class SubscriptionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Subscription: ...

@typing.type_check_only
class SubscriptionOfferHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SubscriptionOffer: ...

@typing.type_check_only
class SubscriptionPurchaseV2HttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SubscriptionPurchaseV2: ...

@typing.type_check_only
class SubscriptionPurchasesDeferResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SubscriptionPurchasesDeferResponse: ...

@typing.type_check_only
class SystemApksListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> SystemApksListResponse: ...

@typing.type_check_only
class TestersHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Testers: ...

@typing.type_check_only
class TrackHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Track: ...

@typing.type_check_only
class TrackCountryAvailabilityHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> TrackCountryAvailability: ...

@typing.type_check_only
class TracksListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> TracksListResponse: ...

@typing.type_check_only
class UpdateAppStoreHostedAppPublishStatusResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> UpdateAppStoreHostedAppPublishStatusResponse: ...

@typing.type_check_only
class UpdateAppStoreHostedAppResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> UpdateAppStoreHostedAppResponse: ...

@typing.type_check_only
class UploadApkResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> UploadApkResponse: ...

@typing.type_check_only
class UploadAppStoreAppPolicyDeclarationFileResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> UploadAppStoreAppPolicyDeclarationFileResponse: ...

@typing.type_check_only
class UploadImageResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> UploadImageResponse: ...

@typing.type_check_only
class UserHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> User: ...

@typing.type_check_only
class VariantHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Variant: ...

@typing.type_check_only
class VoidedPurchasesListResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> VoidedPurchasesListResponse: ...

@typing.type_check_only
class BytesHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> bytes: ...
