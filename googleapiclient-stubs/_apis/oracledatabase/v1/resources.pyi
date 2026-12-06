import collections.abc
import typing

import httplib2

import googleapiclient.discovery
import googleapiclient.http

from .schemas import *

_list = list

@typing.type_check_only
class OracleDatabaseResource(googleapiclient.discovery.Resource):
    @typing.type_check_only
    class ProjectsResource(googleapiclient.discovery.Resource):
        @typing.type_check_only
        class LocationsResource(googleapiclient.discovery.Resource):
            @typing.type_check_only
            class AutonomousDatabaseBackupsResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListAutonomousDatabaseBackupsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListAutonomousDatabaseBackupsResponseHttpRequest,
                    previous_response: ListAutonomousDatabaseBackupsResponse,
                ) -> ListAutonomousDatabaseBackupsResponseHttpRequest | None: ...

            @typing.type_check_only
            class AutonomousDatabaseCharacterSetsResource(
                googleapiclient.discovery.Resource
            ):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListAutonomousDatabaseCharacterSetsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListAutonomousDatabaseCharacterSetsResponseHttpRequest,
                    previous_response: ListAutonomousDatabaseCharacterSetsResponse,
                ) -> ListAutonomousDatabaseCharacterSetsResponseHttpRequest | None: ...

            @typing.type_check_only
            class AutonomousDatabasesResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: AutonomousDatabase,
                    autonomousDatabaseId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def failover(
                    self,
                    *,
                    name: str,
                    body: FailoverAutonomousDatabaseRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def generateWallet(
                    self,
                    *,
                    name: str,
                    body: GenerateAutonomousDatabaseWalletRequest,
                    **kwargs: typing.Any,
                ) -> GenerateAutonomousDatabaseWalletResponseHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> AutonomousDatabaseHttpRequest: ...
                def getRefreshableClones(
                    self, *, name: str, **kwargs: typing.Any
                ) -> AutonomousDatabaseRefreshableClonesHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListAutonomousDatabasesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListAutonomousDatabasesResponseHttpRequest,
                    previous_response: ListAutonomousDatabasesResponse,
                ) -> ListAutonomousDatabasesResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: AutonomousDatabase,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def refresh(
                    self,
                    *,
                    name: str,
                    body: RefreshAutonomousDatabaseRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def restart(
                    self,
                    *,
                    name: str,
                    body: RestartAutonomousDatabaseRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def restore(
                    self,
                    *,
                    name: str,
                    body: RestoreAutonomousDatabaseRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def start(
                    self,
                    *,
                    name: str,
                    body: StartAutonomousDatabaseRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def stop(
                    self,
                    *,
                    name: str,
                    body: StopAutonomousDatabaseRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def switchover(
                    self,
                    *,
                    name: str,
                    body: SwitchoverAutonomousDatabaseRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...

            @typing.type_check_only
            class AutonomousDbVersionsResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListAutonomousDbVersionsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListAutonomousDbVersionsResponseHttpRequest,
                    previous_response: ListAutonomousDbVersionsResponse,
                ) -> ListAutonomousDbVersionsResponseHttpRequest | None: ...

            @typing.type_check_only
            class CloudExadataInfrastructuresResource(
                googleapiclient.discovery.Resource
            ):
                @typing.type_check_only
                class DbServersResource(googleapiclient.discovery.Resource):
                    def list(
                        self,
                        *,
                        parent: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListDbServersResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListDbServersResponseHttpRequest,
                        previous_response: ListDbServersResponse,
                    ) -> ListDbServersResponseHttpRequest | None: ...

                def configureExascale(
                    self,
                    *,
                    name: str,
                    body: ConfigureExascaleCloudExadataInfrastructureRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def create(
                    self,
                    *,
                    parent: str,
                    body: CloudExadataInfrastructure,
                    cloudExadataInfrastructureId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    force: bool | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> CloudExadataInfrastructureHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListCloudExadataInfrastructuresResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListCloudExadataInfrastructuresResponseHttpRequest,
                    previous_response: ListCloudExadataInfrastructuresResponse,
                ) -> ListCloudExadataInfrastructuresResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: CloudExadataInfrastructure,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def dbServers(self) -> DbServersResource: ...

            @typing.type_check_only
            class CloudVmClustersResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class DbNodesResource(googleapiclient.discovery.Resource):
                    def list(
                        self,
                        *,
                        parent: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListDbNodesResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListDbNodesResponseHttpRequest,
                        previous_response: ListDbNodesResponse,
                    ) -> ListDbNodesResponseHttpRequest | None: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: CloudVmCluster,
                    cloudVmClusterId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    force: bool | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def disableIdentityConnector(
                    self,
                    *,
                    name: str,
                    body: DisableCloudVmClusterIdentityConnectorRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def enableIdentityConnector(
                    self,
                    *,
                    name: str,
                    body: EnableCloudVmClusterIdentityConnectorRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> CloudVmClusterHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListCloudVmClustersResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListCloudVmClustersResponseHttpRequest,
                    previous_response: ListCloudVmClustersResponse,
                ) -> ListCloudVmClustersResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: CloudVmCluster,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def dbNodes(self) -> DbNodesResource: ...

            @typing.type_check_only
            class DatabaseCharacterSetsResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListDatabaseCharacterSetsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListDatabaseCharacterSetsResponseHttpRequest,
                    previous_response: ListDatabaseCharacterSetsResponse,
                ) -> ListDatabaseCharacterSetsResponseHttpRequest | None: ...

            @typing.type_check_only
            class DatabaseConnectionsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: DatabaseConnection,
                    databaseConnectionId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def executeSql(
                    self, *, name: str, body: ExecuteSqlRequest, **kwargs: typing.Any
                ) -> ExecuteSqlResponseHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> DatabaseConnectionHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListDatabaseConnectionsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListDatabaseConnectionsResponseHttpRequest,
                    previous_response: ListDatabaseConnectionsResponse,
                ) -> ListDatabaseConnectionsResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: DatabaseConnection,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def test(
                    self,
                    *,
                    name: str,
                    body: TestDatabaseConnectionRequest,
                    **kwargs: typing.Any,
                ) -> TestDatabaseConnectionResponseHttpRequest: ...

            @typing.type_check_only
            class DatabasesResource(googleapiclient.discovery.Resource):
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> DatabaseHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListDatabasesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListDatabasesResponseHttpRequest,
                    previous_response: ListDatabasesResponse,
                ) -> ListDatabasesResponseHttpRequest | None: ...

            @typing.type_check_only
            class DbSystemComputePerformancesResource(
                googleapiclient.discovery.Resource
            ):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListDbSystemComputePerformancesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListDbSystemComputePerformancesResponseHttpRequest,
                    previous_response: ListDbSystemComputePerformancesResponse,
                ) -> ListDbSystemComputePerformancesResponseHttpRequest | None: ...

            @typing.type_check_only
            class DbSystemInitialStorageSizesResource(
                googleapiclient.discovery.Resource
            ):
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListDbSystemInitialStorageSizesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListDbSystemInitialStorageSizesResponseHttpRequest,
                    previous_response: ListDbSystemInitialStorageSizesResponse,
                ) -> ListDbSystemInitialStorageSizesResponseHttpRequest | None: ...

            @typing.type_check_only
            class DbSystemShapesResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListDbSystemShapesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListDbSystemShapesResponseHttpRequest,
                    previous_response: ListDbSystemShapesResponse,
                ) -> ListDbSystemShapesResponseHttpRequest | None: ...

            @typing.type_check_only
            class DbSystemsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: DbSystem,
                    dbSystemId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> DbSystemHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListDbSystemsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListDbSystemsResponseHttpRequest,
                    previous_response: ListDbSystemsResponse,
                ) -> ListDbSystemsResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: DbSystem,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...

            @typing.type_check_only
            class DbVersionsResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListDbVersionsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListDbVersionsResponseHttpRequest,
                    previous_response: ListDbVersionsResponse,
                ) -> ListDbVersionsResponseHttpRequest | None: ...

            @typing.type_check_only
            class EntitlementsResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListEntitlementsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListEntitlementsResponseHttpRequest,
                    previous_response: ListEntitlementsResponse,
                ) -> ListEntitlementsResponseHttpRequest | None: ...

            @typing.type_check_only
            class ExadbVmClustersResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class DbNodesResource(googleapiclient.discovery.Resource):
                    def list(
                        self,
                        *,
                        parent: str,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListDbNodesResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListDbNodesResponseHttpRequest,
                        previous_response: ListDbNodesResponse,
                    ) -> ListDbNodesResponseHttpRequest | None: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: ExadbVmCluster,
                    exadbVmClusterId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def disableIdentityConnector(
                    self,
                    *,
                    name: str,
                    body: DisableExadbVmClusterIdentityConnectorRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def enableIdentityConnector(
                    self,
                    *,
                    name: str,
                    body: EnableExadbVmClusterIdentityConnectorRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> ExadbVmClusterHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListExadbVmClustersResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListExadbVmClustersResponseHttpRequest,
                    previous_response: ListExadbVmClustersResponse,
                ) -> ListExadbVmClustersResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: ExadbVmCluster,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def removeVirtualMachine(
                    self,
                    *,
                    name: str,
                    body: RemoveVirtualMachineExadbVmClusterRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def dbNodes(self) -> DbNodesResource: ...

            @typing.type_check_only
            class ExascaleDbStorageVaultsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: ExascaleDbStorageVault,
                    exascaleDbStorageVaultId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> ExascaleDbStorageVaultHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListExascaleDbStorageVaultsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListExascaleDbStorageVaultsResponseHttpRequest,
                    previous_response: ListExascaleDbStorageVaultsResponse,
                ) -> ListExascaleDbStorageVaultsResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: ExascaleDbStorageVault,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...

            @typing.type_check_only
            class FlexComponentsResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListFlexComponentsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListFlexComponentsResponseHttpRequest,
                    previous_response: ListFlexComponentsResponse,
                ) -> ListFlexComponentsResponseHttpRequest | None: ...

            @typing.type_check_only
            class GiVersionsResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class MinorVersionsResource(googleapiclient.discovery.Resource):
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListMinorVersionsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListMinorVersionsResponseHttpRequest,
                        previous_response: ListMinorVersionsResponse,
                    ) -> ListMinorVersionsResponseHttpRequest | None: ...

                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListGiVersionsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListGiVersionsResponseHttpRequest,
                    previous_response: ListGiVersionsResponse,
                ) -> ListGiVersionsResponseHttpRequest | None: ...
                def minorVersions(self) -> MinorVersionsResource: ...

            @typing.type_check_only
            class GoldengateConnectionAssignmentsResource(
                googleapiclient.discovery.Resource
            ):
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoldengateConnectionAssignment,
                    goldengateConnectionAssignmentId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoldengateConnectionAssignmentHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListGoldengateConnectionAssignmentsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListGoldengateConnectionAssignmentsResponseHttpRequest,
                    previous_response: ListGoldengateConnectionAssignmentsResponse,
                ) -> ListGoldengateConnectionAssignmentsResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoldengateConnectionAssignment,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def test(
                    self,
                    *,
                    name: str,
                    body: TestGoldengateConnectionAssignmentRequest,
                    **kwargs: typing.Any,
                ) -> TestGoldengateConnectionAssignmentResponseHttpRequest: ...

            @typing.type_check_only
            class GoldengateConnectionTypesResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListGoldengateConnectionTypesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListGoldengateConnectionTypesResponseHttpRequest,
                    previous_response: ListGoldengateConnectionTypesResponse,
                ) -> ListGoldengateConnectionTypesResponseHttpRequest | None: ...

            @typing.type_check_only
            class GoldengateConnectionsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoldengateConnection,
                    goldengateConnectionId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoldengateConnectionHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListGoldengateConnectionsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListGoldengateConnectionsResponseHttpRequest,
                    previous_response: ListGoldengateConnectionsResponse,
                ) -> ListGoldengateConnectionsResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoldengateConnection,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...

            @typing.type_check_only
            class GoldengateDeploymentEnvironmentsResource(
                googleapiclient.discovery.Resource
            ):
                def list(
                    self,
                    *,
                    parent: str,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListGoldengateDeploymentEnvironmentsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListGoldengateDeploymentEnvironmentsResponseHttpRequest,
                    previous_response: ListGoldengateDeploymentEnvironmentsResponse,
                ) -> ListGoldengateDeploymentEnvironmentsResponseHttpRequest | None: ...

            @typing.type_check_only
            class GoldengateDeploymentTypesResource(googleapiclient.discovery.Resource):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListGoldengateDeploymentTypesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListGoldengateDeploymentTypesResponseHttpRequest,
                    previous_response: ListGoldengateDeploymentTypesResponse,
                ) -> ListGoldengateDeploymentTypesResponseHttpRequest | None: ...

            @typing.type_check_only
            class GoldengateDeploymentVersionsResource(
                googleapiclient.discovery.Resource
            ):
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListGoldengateDeploymentVersionsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListGoldengateDeploymentVersionsResponseHttpRequest,
                    previous_response: ListGoldengateDeploymentVersionsResponse,
                ) -> ListGoldengateDeploymentVersionsResponseHttpRequest | None: ...

            @typing.type_check_only
            class GoldengateDeploymentsResource(googleapiclient.discovery.Resource):
                def create(
                    self,
                    *,
                    parent: str,
                    body: GoldengateDeployment,
                    goldengateDeploymentId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> GoldengateDeploymentHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListGoldengateDeploymentsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListGoldengateDeploymentsResponseHttpRequest,
                    previous_response: ListGoldengateDeploymentsResponse,
                ) -> ListGoldengateDeploymentsResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: GoldengateDeployment,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def start(
                    self,
                    *,
                    name: str,
                    body: StartGoldengateDeploymentRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def stop(
                    self,
                    *,
                    name: str,
                    body: StopGoldengateDeploymentRequest,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...

            @typing.type_check_only
            class OdbNetworksResource(googleapiclient.discovery.Resource):
                @typing.type_check_only
                class OdbDnsZonesResource(googleapiclient.discovery.Resource):
                    def create(
                        self,
                        *,
                        parent: str,
                        body: OdbDnsZone,
                        odbDnsZoneId: str | None = ...,
                        requestId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> OperationHttpRequest: ...
                    def delete(
                        self,
                        *,
                        name: str,
                        requestId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> OperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> OdbDnsZoneHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListOdbDnsZonesResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListOdbDnsZonesResponseHttpRequest,
                        previous_response: ListOdbDnsZonesResponse,
                    ) -> ListOdbDnsZonesResponseHttpRequest | None: ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: OdbDnsZone,
                        requestId: str | None = ...,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> OperationHttpRequest: ...

                @typing.type_check_only
                class OdbSubnetsResource(googleapiclient.discovery.Resource):
                    def create(
                        self,
                        *,
                        parent: str,
                        body: OdbSubnet,
                        odbSubnetId: str | None = ...,
                        requestId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> OperationHttpRequest: ...
                    def delete(
                        self,
                        *,
                        name: str,
                        requestId: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> OperationHttpRequest: ...
                    def get(
                        self, *, name: str, **kwargs: typing.Any
                    ) -> OdbSubnetHttpRequest: ...
                    def list(
                        self,
                        *,
                        parent: str,
                        filter: str | None = ...,
                        orderBy: str | None = ...,
                        pageSize: int | None = ...,
                        pageToken: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> ListOdbSubnetsResponseHttpRequest: ...
                    def list_next(
                        self,
                        previous_request: ListOdbSubnetsResponseHttpRequest,
                        previous_response: ListOdbSubnetsResponse,
                    ) -> ListOdbSubnetsResponseHttpRequest | None: ...
                    def patch(
                        self,
                        *,
                        name: str,
                        body: OdbSubnet,
                        requestId: str | None = ...,
                        updateMask: str | None = ...,
                        **kwargs: typing.Any,
                    ) -> OperationHttpRequest: ...

                def create(
                    self,
                    *,
                    parent: str,
                    body: OdbNetwork,
                    odbNetworkId: str | None = ...,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def delete(
                    self,
                    *,
                    name: str,
                    requestId: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> OdbNetworkHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    orderBy: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListOdbNetworksResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListOdbNetworksResponseHttpRequest,
                    previous_response: ListOdbNetworksResponse,
                ) -> ListOdbNetworksResponseHttpRequest | None: ...
                def patch(
                    self,
                    *,
                    name: str,
                    body: OdbNetwork,
                    requestId: str | None = ...,
                    updateMask: str | None = ...,
                    **kwargs: typing.Any,
                ) -> OperationHttpRequest: ...
                def odbDnsZones(self) -> OdbDnsZonesResource: ...
                def odbSubnets(self) -> OdbSubnetsResource: ...

            @typing.type_check_only
            class OperationsResource(googleapiclient.discovery.Resource):
                def cancel(
                    self,
                    *,
                    name: str,
                    body: CancelOperationRequest,
                    **kwargs: typing.Any,
                ) -> EmptyHttpRequest: ...
                def delete(
                    self, *, name: str, **kwargs: typing.Any
                ) -> EmptyHttpRequest: ...
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> OperationHttpRequest: ...
                def list(
                    self,
                    *,
                    name: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    returnPartialSuccess: bool | None = ...,
                    **kwargs: typing.Any,
                ) -> ListOperationsResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListOperationsResponseHttpRequest,
                    previous_response: ListOperationsResponse,
                ) -> ListOperationsResponseHttpRequest | None: ...

            @typing.type_check_only
            class PluggableDatabasesResource(googleapiclient.discovery.Resource):
                def get(
                    self, *, name: str, **kwargs: typing.Any
                ) -> PluggableDatabaseHttpRequest: ...
                def list(
                    self,
                    *,
                    parent: str,
                    filter: str | None = ...,
                    pageSize: int | None = ...,
                    pageToken: str | None = ...,
                    **kwargs: typing.Any,
                ) -> ListPluggableDatabasesResponseHttpRequest: ...
                def list_next(
                    self,
                    previous_request: ListPluggableDatabasesResponseHttpRequest,
                    previous_response: ListPluggableDatabasesResponse,
                ) -> ListPluggableDatabasesResponseHttpRequest | None: ...

            def get(
                self, *, name: str, **kwargs: typing.Any
            ) -> LocationHttpRequest: ...
            def list(
                self,
                *,
                name: str,
                extraLocationTypes: str | _list[str] | None = ...,
                filter: str | None = ...,
                pageSize: int | None = ...,
                pageToken: str | None = ...,
                **kwargs: typing.Any,
            ) -> ListLocationsResponseHttpRequest: ...
            def list_next(
                self,
                previous_request: ListLocationsResponseHttpRequest,
                previous_response: ListLocationsResponse,
            ) -> ListLocationsResponseHttpRequest | None: ...
            def autonomousDatabaseBackups(
                self,
            ) -> AutonomousDatabaseBackupsResource: ...
            def autonomousDatabaseCharacterSets(
                self,
            ) -> AutonomousDatabaseCharacterSetsResource: ...
            def autonomousDatabases(self) -> AutonomousDatabasesResource: ...
            def autonomousDbVersions(self) -> AutonomousDbVersionsResource: ...
            def cloudExadataInfrastructures(
                self,
            ) -> CloudExadataInfrastructuresResource: ...
            def cloudVmClusters(self) -> CloudVmClustersResource: ...
            def databaseCharacterSets(self) -> DatabaseCharacterSetsResource: ...
            def databaseConnections(self) -> DatabaseConnectionsResource: ...
            def databases(self) -> DatabasesResource: ...
            def dbSystemComputePerformances(
                self,
            ) -> DbSystemComputePerformancesResource: ...
            def dbSystemInitialStorageSizes(
                self,
            ) -> DbSystemInitialStorageSizesResource: ...
            def dbSystemShapes(self) -> DbSystemShapesResource: ...
            def dbSystems(self) -> DbSystemsResource: ...
            def dbVersions(self) -> DbVersionsResource: ...
            def entitlements(self) -> EntitlementsResource: ...
            def exadbVmClusters(self) -> ExadbVmClustersResource: ...
            def exascaleDbStorageVaults(self) -> ExascaleDbStorageVaultsResource: ...
            def flexComponents(self) -> FlexComponentsResource: ...
            def giVersions(self) -> GiVersionsResource: ...
            def goldengateConnectionAssignments(
                self,
            ) -> GoldengateConnectionAssignmentsResource: ...
            def goldengateConnectionTypes(
                self,
            ) -> GoldengateConnectionTypesResource: ...
            def goldengateConnections(self) -> GoldengateConnectionsResource: ...
            def goldengateDeploymentEnvironments(
                self,
            ) -> GoldengateDeploymentEnvironmentsResource: ...
            def goldengateDeploymentTypes(
                self,
            ) -> GoldengateDeploymentTypesResource: ...
            def goldengateDeploymentVersions(
                self,
            ) -> GoldengateDeploymentVersionsResource: ...
            def goldengateDeployments(self) -> GoldengateDeploymentsResource: ...
            def odbNetworks(self) -> OdbNetworksResource: ...
            def operations(self) -> OperationsResource: ...
            def pluggableDatabases(self) -> PluggableDatabasesResource: ...

        def locations(self) -> LocationsResource: ...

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
    def projects(self) -> ProjectsResource: ...

@typing.type_check_only
class AutonomousDatabaseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> AutonomousDatabase: ...

@typing.type_check_only
class AutonomousDatabaseRefreshableClonesHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> AutonomousDatabaseRefreshableClones: ...

@typing.type_check_only
class CloudExadataInfrastructureHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> CloudExadataInfrastructure: ...

@typing.type_check_only
class CloudVmClusterHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> CloudVmCluster: ...

@typing.type_check_only
class DatabaseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Database: ...

@typing.type_check_only
class DatabaseConnectionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> DatabaseConnection: ...

@typing.type_check_only
class DbSystemHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> DbSystem: ...

@typing.type_check_only
class EmptyHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Empty: ...

@typing.type_check_only
class ExadbVmClusterHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ExadbVmCluster: ...

@typing.type_check_only
class ExascaleDbStorageVaultHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ExascaleDbStorageVault: ...

@typing.type_check_only
class ExecuteSqlResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ExecuteSqlResponse: ...

@typing.type_check_only
class GenerateAutonomousDatabaseWalletResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GenerateAutonomousDatabaseWalletResponse: ...

@typing.type_check_only
class GoldengateConnectionHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoldengateConnection: ...

@typing.type_check_only
class GoldengateConnectionAssignmentHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoldengateConnectionAssignment: ...

@typing.type_check_only
class GoldengateDeploymentHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> GoldengateDeployment: ...

@typing.type_check_only
class ListAutonomousDatabaseBackupsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListAutonomousDatabaseBackupsResponse: ...

@typing.type_check_only
class ListAutonomousDatabaseCharacterSetsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListAutonomousDatabaseCharacterSetsResponse: ...

@typing.type_check_only
class ListAutonomousDatabasesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListAutonomousDatabasesResponse: ...

@typing.type_check_only
class ListAutonomousDbVersionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListAutonomousDbVersionsResponse: ...

@typing.type_check_only
class ListCloudExadataInfrastructuresResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListCloudExadataInfrastructuresResponse: ...

@typing.type_check_only
class ListCloudVmClustersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListCloudVmClustersResponse: ...

@typing.type_check_only
class ListDatabaseCharacterSetsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDatabaseCharacterSetsResponse: ...

@typing.type_check_only
class ListDatabaseConnectionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDatabaseConnectionsResponse: ...

@typing.type_check_only
class ListDatabasesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDatabasesResponse: ...

@typing.type_check_only
class ListDbNodesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDbNodesResponse: ...

@typing.type_check_only
class ListDbServersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDbServersResponse: ...

@typing.type_check_only
class ListDbSystemComputePerformancesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDbSystemComputePerformancesResponse: ...

@typing.type_check_only
class ListDbSystemInitialStorageSizesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDbSystemInitialStorageSizesResponse: ...

@typing.type_check_only
class ListDbSystemShapesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDbSystemShapesResponse: ...

@typing.type_check_only
class ListDbSystemsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDbSystemsResponse: ...

@typing.type_check_only
class ListDbVersionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListDbVersionsResponse: ...

@typing.type_check_only
class ListEntitlementsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListEntitlementsResponse: ...

@typing.type_check_only
class ListExadbVmClustersResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListExadbVmClustersResponse: ...

@typing.type_check_only
class ListExascaleDbStorageVaultsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListExascaleDbStorageVaultsResponse: ...

@typing.type_check_only
class ListFlexComponentsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListFlexComponentsResponse: ...

@typing.type_check_only
class ListGiVersionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListGiVersionsResponse: ...

@typing.type_check_only
class ListGoldengateConnectionAssignmentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListGoldengateConnectionAssignmentsResponse: ...

@typing.type_check_only
class ListGoldengateConnectionTypesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListGoldengateConnectionTypesResponse: ...

@typing.type_check_only
class ListGoldengateConnectionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListGoldengateConnectionsResponse: ...

@typing.type_check_only
class ListGoldengateDeploymentEnvironmentsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListGoldengateDeploymentEnvironmentsResponse: ...

@typing.type_check_only
class ListGoldengateDeploymentTypesResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListGoldengateDeploymentTypesResponse: ...

@typing.type_check_only
class ListGoldengateDeploymentVersionsResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListGoldengateDeploymentVersionsResponse: ...

@typing.type_check_only
class ListGoldengateDeploymentsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListGoldengateDeploymentsResponse: ...

@typing.type_check_only
class ListLocationsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListLocationsResponse: ...

@typing.type_check_only
class ListMinorVersionsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListMinorVersionsResponse: ...

@typing.type_check_only
class ListOdbDnsZonesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListOdbDnsZonesResponse: ...

@typing.type_check_only
class ListOdbNetworksResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListOdbNetworksResponse: ...

@typing.type_check_only
class ListOdbSubnetsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListOdbSubnetsResponse: ...

@typing.type_check_only
class ListOperationsResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListOperationsResponse: ...

@typing.type_check_only
class ListPluggableDatabasesResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> ListPluggableDatabasesResponse: ...

@typing.type_check_only
class LocationHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Location: ...

@typing.type_check_only
class OdbDnsZoneHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> OdbDnsZone: ...

@typing.type_check_only
class OdbNetworkHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> OdbNetwork: ...

@typing.type_check_only
class OdbSubnetHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> OdbSubnet: ...

@typing.type_check_only
class OperationHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> Operation: ...

@typing.type_check_only
class PluggableDatabaseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> PluggableDatabase: ...

@typing.type_check_only
class TestDatabaseConnectionResponseHttpRequest(googleapiclient.http.HttpRequest):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> TestDatabaseConnectionResponse: ...

@typing.type_check_only
class TestGoldengateConnectionAssignmentResponseHttpRequest(
    googleapiclient.http.HttpRequest
):
    def execute(
        self,
        http: httplib2.Http | googleapiclient.http.HttpMock | None = None,
        num_retries: int = 0,
    ) -> TestGoldengateConnectionAssignmentResponse: ...
