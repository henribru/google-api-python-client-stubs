import typing

_list = list

@typing.type_check_only
class AgentConversationsSendMessageOperationMetadata(typing.TypedDict, total=False):
    consoleUri: str
    conversation: str

@typing.type_check_only
class AsyncOptions(typing.TypedDict, total=False):
    methodMatch: str
    pollingOptions: PollingOptions

@typing.type_check_only
class AuditConfig(typing.TypedDict, total=False):
    auditLogConfigs: _list[AuditLogConfig]
    service: str

@typing.type_check_only
class AuditLogConfig(typing.TypedDict, total=False):
    exemptedMembers: _list[str]
    logType: typing.Literal[
        "LOG_TYPE_UNSPECIFIED", "ADMIN_READ", "DATA_WRITE", "DATA_READ"
    ]

@typing.type_check_only
class BaseType(typing.TypedDict, total=False):
    collectionOverrides: _list[CollectionOverride]
    credential: Credential
    descriptorUrl: str
    options: Options

@typing.type_check_only
class BasicAuth(typing.TypedDict, total=False):
    password: str
    user: str

@typing.type_check_only
class Binding(typing.TypedDict, total=False):
    condition: Expr
    members: _list[str]
    role: str

@typing.type_check_only
class BulkInsertOperationStatus(typing.TypedDict, total=False):
    createdVmCount: int
    deletedVmCount: int
    estimatedAvailabilityTime: str
    failedToCreateVmCount: int
    status: typing.Literal[
        "STATUS_UNSPECIFIED", "CREATING", "ROLLING_BACK", "DONE", "PENDING"
    ]
    targetVmCount: int

@typing.type_check_only
class CollectionOverride(typing.TypedDict, total=False):
    collection: str
    methodMap: MethodMap
    options: Options

@typing.type_check_only
class CompositeType(typing.TypedDict, total=False):
    description: str
    id: str
    insertTime: str
    labels: _list[CompositeTypeLabelEntry]
    name: str
    operation: Operation
    selfLink: str
    status: typing.Literal["UNKNOWN_STATUS", "DEPRECATED", "EXPERIMENTAL", "SUPPORTED"]
    templateContents: TemplateContents

@typing.type_check_only
class CompositeTypeLabelEntry(typing.TypedDict, total=False):
    key: str
    value: str

@typing.type_check_only
class CompositeTypesListResponse(typing.TypedDict, total=False):
    compositeTypes: _list[CompositeType]
    nextPageToken: str

@typing.type_check_only
class ConfigFile(typing.TypedDict, total=False):
    content: str

@typing.type_check_only
class Credential(typing.TypedDict, total=False):
    basicAuth: BasicAuth
    serviceAccount: ServiceAccount
    useProjectDefault: bool

@typing.type_check_only
class DebugInfo(typing.TypedDict, total=False):
    detail: str
    stackEntries: _list[str]

@typing.type_check_only
class Deployment(typing.TypedDict, total=False):
    credential: Credential
    description: str
    fingerprint: str
    id: str
    insertTime: str
    labels: _list[DeploymentLabelEntry]
    manifest: str
    name: str
    operation: Operation
    outputs: _list[DeploymentOutputEntry]
    selfLink: str
    target: TargetConfiguration
    update: DeploymentUpdate
    updateTime: str

@typing.type_check_only
class DeploymentLabelEntry(typing.TypedDict, total=False):
    key: str
    value: str

@typing.type_check_only
class DeploymentOutputEntry(typing.TypedDict, total=False):
    key: str
    value: str

@typing.type_check_only
class DeploymentUpdate(typing.TypedDict, total=False):
    credential: Credential
    description: str
    labels: _list[DeploymentUpdateLabelEntry]
    manifest: str

@typing.type_check_only
class DeploymentUpdateLabelEntry(typing.TypedDict, total=False):
    key: str
    value: str

@typing.type_check_only
class DeploymentsCancelPreviewRequest(typing.TypedDict, total=False):
    fingerprint: str

@typing.type_check_only
class DeploymentsListResponse(typing.TypedDict, total=False):
    deployments: _list[Deployment]
    nextPageToken: str

@typing.type_check_only
class DeploymentsStopRequest(typing.TypedDict, total=False):
    fingerprint: str

@typing.type_check_only
class Diagnostic(typing.TypedDict, total=False):
    field: str
    level: typing.Literal["UNKNOWN", "INFORMATION", "WARNING", "ERROR"]

@typing.type_check_only
class ErrorInfo(typing.TypedDict, total=False):
    domain: str
    metadatas: dict[str, typing.Any]
    reason: str

@typing.type_check_only
class Expr(typing.TypedDict, total=False):
    description: str
    expression: str
    location: str
    title: str

@typing.type_check_only
class FirewallPolicyRuleOperationMetadata(typing.TypedDict, total=False):
    allocatedPriority: int

@typing.type_check_only
class GetHealthOperationMetadata(typing.TypedDict, total=False):
    healthInfo: GetHealthOperationMetadataHealthInfo

@typing.type_check_only
class GetHealthOperationMetadataHealthInfo(typing.TypedDict, total=False):
    availabilitySloStatus: typing.Literal[
        "AVAILABILITY_SLO_STATUS_UNSPECIFIED",
        "AVAILABILITY_SLO_STATUS_IN_SLO",
        "AVAILABILITY_SLO_STATUS_OUT_OF_SLO",
        "AVAILABILITY_SLO_STATUS_SLO_UNKNOWN",
    ]
    healthStatus: typing.Literal[
        "HEALTH_STATUS_UNSPECIFIED", "HEALTH_STATUS_HEALTHY", "HEALTH_STATUS_UNHEALTHY"
    ]
    repairCategory: typing.Literal[
        "REPAIR_CATEGORY_UNSPECIFIED",
        "REPAIR_CATEGORY_PLANNED_MAINTENANCE",
        "REPAIR_CATEGORY_EMERGENT_MAINTENANCE",
        "REPAIR_CATEGORY_USER_REPORTED_FAULT",
        "REPAIR_CATEGORY_CRITICAL_FAILURE",
    ]
    unhealthyReason: typing.Literal[
        "UNHEALTHY_REASON_UNSPECIFIED",
        "UNHEALTHY_REASON_REPAIRING",
        "UNHEALTHY_REASON_PENDING_USER_APPROVAL",
        "UNHEALTHY_REASON_UNSCHEDULABLE",
    ]
    updateTime: str

@typing.type_check_only
class GetVersionOperationMetadata(typing.TypedDict, total=False):
    inlineHbomInfo: GetVersionOperationMetadataHbomInfo
    inlineSbomInfo: GetVersionOperationMetadataSbomInfo

@typing.type_check_only
class GetVersionOperationMetadataHbomInfo(typing.TypedDict, total=False):
    hardwareComponentInfo: dict[str, typing.Any]

@typing.type_check_only
class GetVersionOperationMetadataHbomInfoComponentValues(typing.TypedDict, total=False):
    values: _list[str]

@typing.type_check_only
class GetVersionOperationMetadataSbomInfo(typing.TypedDict, total=False):
    currentComponentVersions: dict[str, typing.Any]
    targetComponentVersions: dict[str, typing.Any]

@typing.type_check_only
class GlobalSetPolicyRequest(typing.TypedDict, total=False):
    bindings: _list[Binding]
    etag: str
    policy: Policy
    updateMask: str

@typing.type_check_only
class Help(typing.TypedDict, total=False):
    links: _list[HelpLink]

@typing.type_check_only
class HelpLink(typing.TypedDict, total=False):
    description: str
    url: str

@typing.type_check_only
class ImportFile(typing.TypedDict, total=False):
    content: str
    name: str

@typing.type_check_only
class InputMapping(typing.TypedDict, total=False):
    fieldName: str
    location: typing.Literal["UNKNOWN", "PATH", "QUERY", "BODY", "HEADER"]
    methodMatch: str
    value: str

@typing.type_check_only
class InstancesBulkInsertOperationMetadata(typing.TypedDict, total=False):
    machineType: str
    perLocationStatus: dict[str, typing.Any]

@typing.type_check_only
class InstancesTroubleshootOperationMetadata(typing.TypedDict, total=False):
    troubleshootOutput: str

@typing.type_check_only
class LocalizedMessage(typing.TypedDict, total=False):
    locale: str
    message: str

@typing.type_check_only
class Manifest(typing.TypedDict, total=False):
    config: ConfigFile
    expandedConfig: str
    id: str
    imports: _list[ImportFile]
    insertTime: str
    layout: str
    manifestSizeBytes: str
    manifestSizeLimitBytes: str
    name: str
    selfLink: str

@typing.type_check_only
class ManifestsListResponse(typing.TypedDict, total=False):
    manifests: _list[Manifest]
    nextPageToken: str

@typing.type_check_only
class MethodMap(typing.TypedDict, total=False):
    create: str
    delete: str
    get: str
    setIamPolicy: str
    update: str

@typing.type_check_only
class MicroVmsExportOperationMetadata(typing.TypedDict, total=False):
    archiveSha256: str
    bucketName: str
    bytesTransferred: str
    filesTransferred: str
    objectName: str

@typing.type_check_only
class MicroVmsImportOperationMetadata(typing.TypedDict, total=False):
    archiveSha256: str
    bucketName: str
    bytesTransferred: str
    filesTransferred: str
    objectName: str
    phase: typing.Literal[
        "PHASE_UNSPECIFIED",
        "SCHEDULING",
        "PROVISIONING_STORAGE",
        "IMPORTING",
        "BOOTING",
    ]
    totalBytes: str

@typing.type_check_only
class Operation(typing.TypedDict, total=False):
    agentConversationsSendMessageOperationMetadata: (
        AgentConversationsSendMessageOperationMetadata
    )
    clientOperationId: str
    creationTimestamp: str
    description: str
    details: OperationDetails
    endTime: str
    error: dict[str, typing.Any]
    firewallPolicyRuleOperationMetadata: FirewallPolicyRuleOperationMetadata
    getHealthOperationMetadata: GetHealthOperationMetadata
    getVersionOperationMetadata: GetVersionOperationMetadata
    httpErrorMessage: str
    httpErrorStatusCode: int
    id: str
    insertTime: str
    instancesBulkInsertOperationMetadata: InstancesBulkInsertOperationMetadata
    instancesTroubleshootOperationMetadata: InstancesTroubleshootOperationMetadata
    kind: str
    microVmsExportOperationMetadata: MicroVmsExportOperationMetadata
    microVmsImportOperationMetadata: MicroVmsImportOperationMetadata
    name: str
    operationGroupId: str
    operationType: str
    progress: int
    region: str
    selfLink: str
    selfLinkWithId: str
    setAutoscalerLinkOperationMetadata: SetAutoscalerLinkOperationMetadata
    setCommonInstanceMetadataOperationMetadata: (
        SetCommonInstanceMetadataOperationMetadata
    )
    startTime: str
    status: typing.Literal["PENDING", "RUNNING", "DONE"]
    statusMessage: str
    targetId: str
    targetLink: str
    user: str
    warnings: _list[dict[str, typing.Any]]
    zone: str

@typing.type_check_only
class OperationDetails(typing.TypedDict, total=False):
    data: dict[str, typing.Any]
    message: str

@typing.type_check_only
class OperationsListResponse(typing.TypedDict, total=False):
    nextPageToken: str
    operations: _list[Operation]

@typing.type_check_only
class Options(typing.TypedDict, total=False):
    asyncOptions: _list[AsyncOptions]
    inputMappings: _list[InputMapping]
    nameProperty: str
    validationOptions: ValidationOptions

@typing.type_check_only
class Policy(typing.TypedDict, total=False):
    auditConfigs: _list[AuditConfig]
    bindings: _list[Binding]
    etag: str
    version: int

@typing.type_check_only
class PollingOptions(typing.TypedDict, total=False):
    diagnostics: _list[Diagnostic]
    failCondition: str
    finishCondition: str
    pollingLink: str
    targetLink: str

@typing.type_check_only
class QuotaExceededInfo(typing.TypedDict, total=False):
    dimensions: dict[str, typing.Any]
    futureLimit: float
    limit: float
    limitName: str
    metricName: str
    rolloutStatus: typing.Literal["ROLLOUT_STATUS_UNSPECIFIED", "IN_PROGRESS"]

@typing.type_check_only
class Resource(typing.TypedDict, total=False):
    accessControl: ResourceAccessControl
    finalProperties: str
    id: str
    insertTime: str
    lastUsedCredential: Credential
    manifest: str
    name: str
    properties: str
    runtimePolicies: _list[
        typing.Literal["CREATE", "DELETE", "UPDATE_ON_CHANGE", "UPDATE_ALWAYS"]
    ]
    type: str
    update: ResourceUpdate
    updateTime: str
    url: str
    warnings: _list[dict[str, typing.Any]]

@typing.type_check_only
class ResourceAccessControl(typing.TypedDict, total=False):
    gcpIamPolicy: str

@typing.type_check_only
class ResourceUpdate(typing.TypedDict, total=False):
    accessControl: ResourceAccessControl
    credential: Credential
    error: dict[str, typing.Any]
    finalProperties: str
    intent: typing.Literal[
        "CREATE_OR_ACQUIRE", "DELETE", "ACQUIRE", "UPDATE", "ABANDON", "CREATE"
    ]
    manifest: str
    properties: str
    runtimePolicies: _list[
        typing.Literal["CREATE", "DELETE", "UPDATE_ON_CHANGE", "UPDATE_ALWAYS"]
    ]
    state: typing.Literal["PENDING", "IN_PROGRESS", "IN_PREVIEW", "FAILED", "ABORTED"]
    warnings: _list[dict[str, typing.Any]]

@typing.type_check_only
class ResourcesListResponse(typing.TypedDict, total=False):
    nextPageToken: str
    resources: _list[Resource]

@typing.type_check_only
class ServiceAccount(typing.TypedDict, total=False):
    email: str

@typing.type_check_only
class SetAutoscalerLinkOperationMetadata(typing.TypedDict, total=False):
    zonalIgmIds: _list[str]
    zoneToIgmIds: dict[str, typing.Any]

@typing.type_check_only
class SetCommonInstanceMetadataOperationMetadata(typing.TypedDict, total=False):
    clientOperationId: str
    perLocationOperations: dict[str, typing.Any]

@typing.type_check_only
class SetCommonInstanceMetadataOperationMetadataPerLocationOperationInfo(
    typing.TypedDict, total=False
):
    error: Status
    state: typing.Literal[
        "UNSPECIFIED", "PROPAGATING", "PROPAGATED", "ABANDONED", "FAILED", "DONE"
    ]

@typing.type_check_only
class Status(typing.TypedDict, total=False):
    code: int
    details: _list[dict[str, typing.Any]]
    message: str

@typing.type_check_only
class TargetConfiguration(typing.TypedDict, total=False):
    config: ConfigFile
    imports: _list[ImportFile]

@typing.type_check_only
class TemplateContents(typing.TypedDict, total=False):
    imports: _list[ImportFile]
    interpreter: typing.Literal["UNKNOWN_INTERPRETER", "PYTHON", "JINJA"]
    mainTemplate: str
    schema: str
    template: str

@typing.type_check_only
class TestPermissionsRequest(typing.TypedDict, total=False):
    permissions: _list[str]

@typing.type_check_only
class TestPermissionsResponse(typing.TypedDict, total=False):
    permissions: _list[str]

@typing.type_check_only
class Type(typing.TypedDict, total=False):
    base: BaseType
    description: str
    id: str
    insertTime: str
    labels: _list[TypeLabelEntry]
    name: str
    operation: Operation
    selfLink: str

@typing.type_check_only
class TypeInfo(typing.TypedDict, total=False):
    description: str
    documentationLink: str
    kind: str
    name: str
    schema: TypeInfoSchemaInfo
    selfLink: str
    title: str

@typing.type_check_only
class TypeInfoSchemaInfo(typing.TypedDict, total=False):
    input: str
    output: str

@typing.type_check_only
class TypeLabelEntry(typing.TypedDict, total=False):
    key: str
    value: str

@typing.type_check_only
class TypeProvider(typing.TypedDict, total=False):
    collectionOverrides: _list[CollectionOverride]
    credential: Credential
    customCertificateAuthorityRoots: _list[str]
    description: str
    descriptorUrl: str
    id: str
    insertTime: str
    labels: _list[TypeProviderLabelEntry]
    name: str
    operation: Operation
    options: Options
    selfLink: str

@typing.type_check_only
class TypeProviderLabelEntry(typing.TypedDict, total=False):
    key: str
    value: str

@typing.type_check_only
class TypeProvidersListResponse(typing.TypedDict, total=False):
    nextPageToken: str
    typeProviders: _list[TypeProvider]

@typing.type_check_only
class TypeProvidersListTypesResponse(typing.TypedDict, total=False):
    nextPageToken: str
    types: _list[TypeInfo]

@typing.type_check_only
class TypesListResponse(typing.TypedDict, total=False):
    nextPageToken: str
    types: _list[Type]

@typing.type_check_only
class ValidationOptions(typing.TypedDict, total=False):
    schemaValidation: typing.Literal[
        "UNKNOWN", "IGNORE", "IGNORE_WITH_WARNINGS", "FAIL"
    ]
    undeclaredProperties: typing.Literal[
        "UNKNOWN",
        "INCLUDE",
        "IGNORE",
        "INCLUDE_WITH_WARNINGS",
        "IGNORE_WITH_WARNINGS",
        "FAIL",
    ]
