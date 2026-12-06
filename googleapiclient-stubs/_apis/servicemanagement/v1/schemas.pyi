import typing

_list = list

@typing.type_check_only
class Advice(typing.TypedDict, total=False):
    description: str

@typing.type_check_only
class Api(typing.TypedDict, total=False):
    edition: str
    methods: _list[Method]
    mixins: _list[Mixin]
    name: str
    options: _list[Option]
    sourceContext: SourceContext
    syntax: typing.Literal["SYNTAX_PROTO2", "SYNTAX_PROTO3", "SYNTAX_EDITIONS"]
    version: str

@typing.type_check_only
class Aspect(typing.TypedDict, total=False):
    kind: str
    rules: _list[AspectRule]
    spec: dict[str, typing.Any]

@typing.type_check_only
class AspectRule(typing.TypedDict, total=False):
    config: dict[str, typing.Any]
    selector: str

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
class AuthProvider(typing.TypedDict, total=False):
    audiences: str
    authorizationUrl: str
    id: str
    issuer: str
    jwksUri: str
    jwtLocations: _list[JwtLocation]

@typing.type_check_only
class AuthRequirement(typing.TypedDict, total=False):
    audiences: str
    providerId: str

@typing.type_check_only
class Authentication(typing.TypedDict, total=False):
    providers: _list[AuthProvider]
    rules: _list[AuthenticationRule]

@typing.type_check_only
class AuthenticationRule(typing.TypedDict, total=False):
    allowWithoutCredential: bool
    oauth: OAuthRequirements
    requirements: _list[AuthRequirement]
    selector: str

@typing.type_check_only
class Backend(typing.TypedDict, total=False):
    rules: _list[BackendRule]

@typing.type_check_only
class BackendRule(typing.TypedDict, total=False):
    address: str
    deadline: float
    disableAuth: bool
    jwtAudience: str
    loadBalancingPolicy: str
    minDeadline: float
    operationDeadline: float
    overridesByRequestProtocol: dict[str, typing.Any]
    pathTranslation: typing.Literal[
        "PATH_TRANSLATION_UNSPECIFIED", "CONSTANT_ADDRESS", "APPEND_PATH_TO_ADDRESS"
    ]
    protocol: str
    selector: str

@typing.type_check_only
class BatchingConfigProto(typing.TypedDict, total=False):
    batchDescriptor: BatchingDescriptorProto
    thresholds: BatchingSettingsProto

@typing.type_check_only
class BatchingDescriptorProto(typing.TypedDict, total=False):
    batchedField: str
    discriminatorFields: _list[str]
    subresponseField: str

@typing.type_check_only
class BatchingSettingsProto(typing.TypedDict, total=False):
    delayThreshold: str
    elementCountLimit: int
    elementCountThreshold: int
    flowControlByteLimit: int
    flowControlElementLimit: int
    flowControlLimitExceededBehavior: typing.Literal[
        "UNSET_BEHAVIOR", "THROW_EXCEPTION", "BLOCK", "IGNORE"
    ]
    requestByteLimit: int
    requestByteThreshold: str

@typing.type_check_only
class Billing(typing.TypedDict, total=False):
    consumerDestinations: _list[BillingDestination]

@typing.type_check_only
class BillingDestination(typing.TypedDict, total=False):
    metrics: _list[str]
    monitoredResource: str

@typing.type_check_only
class Binding(typing.TypedDict, total=False):
    condition: Expr
    members: _list[str]
    role: str

@typing.type_check_only
class ChangeReport(typing.TypedDict, total=False):
    configChanges: _list[ConfigChange]

@typing.type_check_only
class ClientLibrarySettings(typing.TypedDict, total=False):
    cppSettings: CppSettings
    dotnetSettings: DotnetSettings
    goSettings: GoSettings
    javaSettings: JavaSettings
    launchStage: typing.Literal[
        "LAUNCH_STAGE_UNSPECIFIED",
        "UNIMPLEMENTED",
        "PRELAUNCH",
        "EARLY_ACCESS",
        "ALPHA",
        "BETA",
        "GA",
        "DEPRECATED",
    ]
    nodeSettings: NodeSettings
    phpSettings: PhpSettings
    pythonSettings: PythonSettings
    restNumericEnums: bool
    rubySettings: RubySettings
    version: str

@typing.type_check_only
class CommonLanguageSettings(typing.TypedDict, total=False):
    destinations: _list[
        typing.Literal[
            "CLIENT_LIBRARY_DESTINATION_UNSPECIFIED", "GITHUB", "PACKAGE_MANAGER"
        ]
    ]
    referenceDocsUri: str
    selectiveGapicGeneration: SelectiveGapicGeneration

@typing.type_check_only
class ConfigChange(typing.TypedDict, total=False):
    advices: _list[Advice]
    changeType: typing.Literal[
        "CHANGE_TYPE_UNSPECIFIED", "ADDED", "REMOVED", "MODIFIED"
    ]
    element: str
    newValue: str
    oldValue: str

@typing.type_check_only
class ConfigFile(typing.TypedDict, total=False):
    fileContents: str
    filePath: str
    fileType: typing.Literal[
        "FILE_TYPE_UNSPECIFIED",
        "SERVICE_CONFIG_YAML",
        "OPEN_API_JSON",
        "OPEN_API_YAML",
        "FILE_DESCRIPTOR_SET_PROTO",
        "PROTO_FILE",
    ]

@typing.type_check_only
class ConfigRef(typing.TypedDict, total=False):
    name: str

@typing.type_check_only
class ConfigSource(typing.TypedDict, total=False):
    files: _list[ConfigFile]
    id: str

@typing.type_check_only
class Context(typing.TypedDict, total=False):
    rules: _list[ContextRule]

@typing.type_check_only
class ContextRule(typing.TypedDict, total=False):
    allowedRequestExtensions: _list[str]
    allowedResponseExtensions: _list[str]
    provided: _list[str]
    requested: _list[str]
    selector: str

@typing.type_check_only
class Control(typing.TypedDict, total=False):
    environment: str
    methodPolicies: _list[MethodPolicy]

@typing.type_check_only
class CppSettings(typing.TypedDict, total=False):
    common: CommonLanguageSettings

@typing.type_check_only
class CustomError(typing.TypedDict, total=False):
    rules: _list[CustomErrorRule]
    types: _list[str]

@typing.type_check_only
class CustomErrorRule(typing.TypedDict, total=False):
    isErrorType: bool
    selector: str

@typing.type_check_only
class CustomHttpPattern(typing.TypedDict, total=False):
    kind: str
    path: str

@typing.type_check_only
class DeleteServiceStrategy(typing.TypedDict, total=False): ...

@typing.type_check_only
class Diagnostic(typing.TypedDict, total=False):
    kind: typing.Literal["WARNING", "ERROR"]
    location: str
    message: str

@typing.type_check_only
class Documentation(typing.TypedDict, total=False):
    additionalIamInfo: str
    documentationRootUrl: str
    overview: str
    pages: _list[Page]
    rules: _list[DocumentationRule]
    sectionOverrides: _list[Page]
    serviceRootUrl: str
    summary: str

@typing.type_check_only
class DocumentationRule(typing.TypedDict, total=False):
    deprecationDescription: str
    description: str
    disableReplacementWords: str
    selector: str

@typing.type_check_only
class DotnetSettings(typing.TypedDict, total=False):
    common: CommonLanguageSettings
    forcedNamespaceAliases: _list[str]
    handwrittenSignatures: _list[str]
    ignoredResources: _list[str]
    renamedResources: dict[str, typing.Any]
    renamedServices: dict[str, typing.Any]

@typing.type_check_only
class EnableServiceResponse(typing.TypedDict, total=False): ...

@typing.type_check_only
class Endpoint(typing.TypedDict, total=False):
    aliases: _list[str]
    allowCors: bool
    name: str
    target: str

@typing.type_check_only
class Enum(typing.TypedDict, total=False):
    edition: str
    enumvalue: _list[EnumValue]
    name: str
    options: _list[Option]
    sourceContext: SourceContext
    syntax: typing.Literal["SYNTAX_PROTO2", "SYNTAX_PROTO3", "SYNTAX_EDITIONS"]

@typing.type_check_only
class EnumValue(typing.TypedDict, total=False):
    name: str
    number: int
    options: _list[Option]

@typing.type_check_only
class ExperimentalFeatures(typing.TypedDict, total=False):
    protobufPythonicTypesEnabled: bool
    restAsyncIoEnabled: bool
    unversionedPackageDisabled: bool

@typing.type_check_only
class Expr(typing.TypedDict, total=False):
    description: str
    expression: str
    location: str
    title: str

@typing.type_check_only
class Field(typing.TypedDict, total=False):
    cardinality: typing.Literal[
        "CARDINALITY_UNKNOWN",
        "CARDINALITY_OPTIONAL",
        "CARDINALITY_REQUIRED",
        "CARDINALITY_REPEATED",
    ]
    defaultValue: str
    jsonName: str
    kind: typing.Literal[
        "TYPE_UNKNOWN",
        "TYPE_DOUBLE",
        "TYPE_FLOAT",
        "TYPE_INT64",
        "TYPE_UINT64",
        "TYPE_INT32",
        "TYPE_FIXED64",
        "TYPE_FIXED32",
        "TYPE_BOOL",
        "TYPE_STRING",
        "TYPE_GROUP",
        "TYPE_MESSAGE",
        "TYPE_BYTES",
        "TYPE_UINT32",
        "TYPE_ENUM",
        "TYPE_SFIXED32",
        "TYPE_SFIXED64",
        "TYPE_SINT32",
        "TYPE_SINT64",
    ]
    name: str
    number: int
    oneofIndex: int
    options: _list[Option]
    packed: bool
    typeUrl: str

@typing.type_check_only
class FieldPolicy(typing.TypedDict, total=False):
    resourcePermission: str
    resourceType: str
    selector: str

@typing.type_check_only
class FlowErrorDetails(typing.TypedDict, total=False):
    exceptionType: str
    flowStepId: str

@typing.type_check_only
class GenerateConfigReportRequest(typing.TypedDict, total=False):
    newConfig: dict[str, typing.Any]
    oldConfig: dict[str, typing.Any]

@typing.type_check_only
class GenerateConfigReportResponse(typing.TypedDict, total=False):
    changeReports: _list[ChangeReport]
    diagnostics: _list[Diagnostic]
    id: str
    serviceName: str

@typing.type_check_only
class GetIamPolicyRequest(typing.TypedDict, total=False):
    options: GetPolicyOptions

@typing.type_check_only
class GetPolicyOptions(typing.TypedDict, total=False):
    requestedPolicyVersion: int

@typing.type_check_only
class GoSettings(typing.TypedDict, total=False):
    common: CommonLanguageSettings
    renamedServices: dict[str, typing.Any]

@typing.type_check_only
class GoogleApiFieldInfo(typing.TypedDict, total=False):
    format: typing.Literal[
        "FORMAT_UNSPECIFIED", "UUID4", "IPV4", "IPV6", "IPV4_OR_IPV6"
    ]
    referencedTypes: _list[TypeReference]

@typing.type_check_only
class Http(typing.TypedDict, total=False):
    fullyDecodeReservedExpansion: bool
    rules: _list[HttpRule]

@typing.type_check_only
class HttpRule(typing.TypedDict, total=False):
    additionalBindings: _list[HttpRule]
    body: str
    custom: CustomHttpPattern
    delete: str
    get: str
    patch: str
    post: str
    put: str
    responseBody: str
    selector: str

@typing.type_check_only
class JavaSettings(typing.TypedDict, total=False):
    common: CommonLanguageSettings
    libraryPackage: str
    serviceClassNames: dict[str, typing.Any]

@typing.type_check_only
class JwtLocation(typing.TypedDict, total=False):
    cookie: str
    header: str
    query: str
    valuePrefix: str

@typing.type_check_only
class LabelDescriptor(typing.TypedDict, total=False):
    description: str
    key: str
    valueType: typing.Literal["STRING", "BOOL", "INT64"]

@typing.type_check_only
class ListOperationsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    operations: _list[Operation]
    unreachable: _list[str]

@typing.type_check_only
class ListServiceConfigsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    serviceConfigs: _list[Service]

@typing.type_check_only
class ListServiceRolloutsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    rollouts: _list[Rollout]

@typing.type_check_only
class ListServicesResponse(typing.TypedDict, total=False):
    nextPageToken: str
    services: _list[ManagedService]

@typing.type_check_only
class LogDescriptor(typing.TypedDict, total=False):
    description: str
    displayName: str
    labels: _list[LabelDescriptor]
    name: str

@typing.type_check_only
class Logging(typing.TypedDict, total=False):
    consumerDestinations: _list[LoggingDestination]
    producerDestinations: _list[LoggingDestination]

@typing.type_check_only
class LoggingDestination(typing.TypedDict, total=False):
    logs: _list[str]
    monitoredResource: str

@typing.type_check_only
class LongRunning(typing.TypedDict, total=False):
    initialPollDelay: str
    maxPollDelay: str
    pollDelayMultiplier: float
    totalPollTimeout: str

@typing.type_check_only
class ManagedService(typing.TypedDict, total=False):
    producerProjectId: str
    serviceName: str

@typing.type_check_only
class Method(typing.TypedDict, total=False):
    edition: str
    name: str
    options: _list[Option]
    requestStreaming: bool
    requestTypeUrl: str
    responseStreaming: bool
    responseTypeUrl: str
    syntax: typing.Literal["SYNTAX_PROTO2", "SYNTAX_PROTO3", "SYNTAX_EDITIONS"]

@typing.type_check_only
class MethodPolicy(typing.TypedDict, total=False):
    requestPolicies: _list[FieldPolicy]
    selector: str

@typing.type_check_only
class MethodSettings(typing.TypedDict, total=False):
    autoPopulatedFields: _list[str]
    batching: BatchingConfigProto
    longRunning: LongRunning
    selector: str

@typing.type_check_only
class MetricDescriptor(typing.TypedDict, total=False):
    description: str
    displayName: str
    labels: _list[LabelDescriptor]
    launchStage: typing.Literal[
        "LAUNCH_STAGE_UNSPECIFIED",
        "UNIMPLEMENTED",
        "PRELAUNCH",
        "EARLY_ACCESS",
        "ALPHA",
        "BETA",
        "GA",
        "DEPRECATED",
    ]
    metadata: MetricDescriptorMetadata
    metricKind: typing.Literal[
        "METRIC_KIND_UNSPECIFIED", "GAUGE", "DELTA", "CUMULATIVE"
    ]
    monitoredResourceTypes: _list[str]
    name: str
    type: str
    unit: str
    valueType: typing.Literal[
        "VALUE_TYPE_UNSPECIFIED",
        "BOOL",
        "INT64",
        "DOUBLE",
        "STRING",
        "DISTRIBUTION",
        "MONEY",
    ]

@typing.type_check_only
class MetricDescriptorMetadata(typing.TypedDict, total=False):
    ingestDelay: str
    launchStage: typing.Literal[
        "LAUNCH_STAGE_UNSPECIFIED",
        "UNIMPLEMENTED",
        "PRELAUNCH",
        "EARLY_ACCESS",
        "ALPHA",
        "BETA",
        "GA",
        "DEPRECATED",
    ]
    samplePeriod: str
    timeSeriesResourceHierarchyLevel: _list[
        typing.Literal[
            "TIME_SERIES_RESOURCE_HIERARCHY_LEVEL_UNSPECIFIED",
            "PROJECT",
            "ORGANIZATION",
            "FOLDER",
        ]
    ]

@typing.type_check_only
class MetricRule(typing.TypedDict, total=False):
    agenticMetricCosts: dict[str, typing.Any]
    metricCosts: dict[str, typing.Any]
    nonagenticMetricCosts: dict[str, typing.Any]
    selector: str

@typing.type_check_only
class Mixin(typing.TypedDict, total=False):
    name: str
    root: str

@typing.type_check_only
class MonitoredResourceDescriptor(typing.TypedDict, total=False):
    description: str
    displayName: str
    labels: _list[LabelDescriptor]
    launchStage: typing.Literal[
        "LAUNCH_STAGE_UNSPECIFIED",
        "UNIMPLEMENTED",
        "PRELAUNCH",
        "EARLY_ACCESS",
        "ALPHA",
        "BETA",
        "GA",
        "DEPRECATED",
    ]
    name: str
    type: str

@typing.type_check_only
class Monitoring(typing.TypedDict, total=False):
    consumerDestinations: _list[MonitoringDestination]
    producerDestinations: _list[MonitoringDestination]

@typing.type_check_only
class MonitoringDestination(typing.TypedDict, total=False):
    metrics: _list[str]
    monitoredResource: str

@typing.type_check_only
class NodeSettings(typing.TypedDict, total=False):
    common: CommonLanguageSettings

@typing.type_check_only
class OAuthRequirements(typing.TypedDict, total=False):
    canonicalScopes: str

@typing.type_check_only
class Operation(typing.TypedDict, total=False):
    done: bool
    error: Status
    metadata: dict[str, typing.Any]
    name: str
    response: dict[str, typing.Any]

@typing.type_check_only
class OperationInfo(typing.TypedDict, total=False):
    metadataType: str
    responseType: str

@typing.type_check_only
class OperationMetadata(typing.TypedDict, total=False):
    progressPercentage: int
    resourceNames: _list[str]
    startTime: str
    steps: _list[Step]

@typing.type_check_only
class Option(typing.TypedDict, total=False):
    name: str
    value: dict[str, typing.Any]

@typing.type_check_only
class Page(typing.TypedDict, total=False):
    content: str
    name: str
    subpages: _list[Page]

@typing.type_check_only
class PhpSettings(typing.TypedDict, total=False):
    common: CommonLanguageSettings
    libraryPackage: str

@typing.type_check_only
class Policy(typing.TypedDict, total=False):
    auditConfigs: _list[AuditConfig]
    bindings: _list[Binding]
    etag: str
    version: int

@typing.type_check_only
class Publishing(typing.TypedDict, total=False):
    apiShortName: str
    codeownerGithubTeams: _list[str]
    docTagPrefix: str
    documentationUri: str
    githubLabel: str
    librarySettings: _list[ClientLibrarySettings]
    methodSettings: _list[MethodSettings]
    newIssueUri: str
    organization: typing.Literal[
        "CLIENT_LIBRARY_ORGANIZATION_UNSPECIFIED",
        "CLOUD",
        "ADS",
        "PHOTOS",
        "STREET_VIEW",
        "SHOPPING",
        "GEO",
        "GENERATIVE_AI",
        "HEALTH",
    ]
    protoReferenceDocumentationUri: str
    restReferenceDocumentationUri: str

@typing.type_check_only
class PythonSettings(typing.TypedDict, total=False):
    common: CommonLanguageSettings
    experimentalFeatures: ExperimentalFeatures

@typing.type_check_only
class Quota(typing.TypedDict, total=False):
    limits: _list[QuotaLimit]
    metricRules: _list[MetricRule]

@typing.type_check_only
class QuotaLimit(typing.TypedDict, total=False):
    defaultLimit: str
    description: str
    displayName: str
    duration: str
    freeTier: str
    maxLimit: str
    metric: str
    name: str
    trafficSource: typing.Literal[
        "TRAFFIC_SOURCE_UNSPECIFIED",
        "TRAFFIC_SOURCE_NONAGENTIC",
        "TRAFFIC_SOURCE_AGENTIC",
    ]
    unit: str
    values: dict[str, typing.Any]

@typing.type_check_only
class ResourceReference(typing.TypedDict, total=False):
    childType: str
    type: str

@typing.type_check_only
class Rollout(typing.TypedDict, total=False):
    createTime: str
    createdBy: str
    deleteServiceStrategy: DeleteServiceStrategy
    rolloutId: str
    serviceName: str
    status: typing.Literal[
        "ROLLOUT_STATUS_UNSPECIFIED",
        "IN_PROGRESS",
        "SUCCESS",
        "CANCELLED",
        "FAILED",
        "PENDING",
        "FAILED_ROLLED_BACK",
    ]
    trafficPercentStrategy: TrafficPercentStrategy

@typing.type_check_only
class RubySettings(typing.TypedDict, total=False):
    common: CommonLanguageSettings

@typing.type_check_only
class SelectiveGapicGeneration(typing.TypedDict, total=False):
    generateOmittedAsInternal: bool
    methods: _list[str]

@typing.type_check_only
class Service(typing.TypedDict, total=False):
    apis: _list[Api]
    aspects: _list[Aspect]
    authentication: Authentication
    backend: Backend
    billing: Billing
    configVersion: int
    context: Context
    control: Control
    customError: CustomError
    documentation: Documentation
    endpoints: _list[Endpoint]
    enums: _list[Enum]
    http: Http
    id: str
    logging: Logging
    logs: _list[LogDescriptor]
    metrics: _list[MetricDescriptor]
    monitoredResources: _list[MonitoredResourceDescriptor]
    monitoring: Monitoring
    name: str
    producerProjectId: str
    publishing: Publishing
    quota: Quota
    sourceInfo: SourceInfo
    systemParameters: SystemParameters
    systemTypes: _list[Type]
    title: str
    types: _list[Type]
    usage: Usage

@typing.type_check_only
class SetIamPolicyRequest(typing.TypedDict, total=False):
    policy: Policy
    updateMask: str

@typing.type_check_only
class SourceContext(typing.TypedDict, total=False):
    fileName: str

@typing.type_check_only
class SourceInfo(typing.TypedDict, total=False):
    sourceFiles: _list[dict[str, typing.Any]]

@typing.type_check_only
class Status(typing.TypedDict, total=False):
    code: int
    details: _list[dict[str, typing.Any]]
    message: str

@typing.type_check_only
class Step(typing.TypedDict, total=False):
    description: str
    status: typing.Literal[
        "STATUS_UNSPECIFIED",
        "DONE",
        "NOT_STARTED",
        "IN_PROGRESS",
        "FAILED",
        "CANCELLED",
    ]

@typing.type_check_only
class SubmitConfigSourceRequest(typing.TypedDict, total=False):
    configSource: ConfigSource
    validateOnly: bool

@typing.type_check_only
class SubmitConfigSourceResponse(typing.TypedDict, total=False):
    serviceConfig: Service

@typing.type_check_only
class SystemParameter(typing.TypedDict, total=False):
    httpHeader: str
    name: str
    urlQueryParameter: str

@typing.type_check_only
class SystemParameterRule(typing.TypedDict, total=False):
    parameters: _list[SystemParameter]
    selector: str

@typing.type_check_only
class SystemParameters(typing.TypedDict, total=False):
    rules: _list[SystemParameterRule]

@typing.type_check_only
class TestIamPermissionsRequest(typing.TypedDict, total=False):
    permissions: _list[str]

@typing.type_check_only
class TestIamPermissionsResponse(typing.TypedDict, total=False):
    permissions: _list[str]

@typing.type_check_only
class TrafficPercentStrategy(typing.TypedDict, total=False):
    percentages: dict[str, typing.Any]

@typing.type_check_only
class Type(typing.TypedDict, total=False):
    edition: str
    fields: _list[Field]
    name: str
    oneofs: _list[str]
    options: _list[Option]
    sourceContext: SourceContext
    syntax: typing.Literal["SYNTAX_PROTO2", "SYNTAX_PROTO3", "SYNTAX_EDITIONS"]

@typing.type_check_only
class TypeReference(typing.TypedDict, total=False):
    typeName: str

@typing.type_check_only
class UndeleteServiceResponse(typing.TypedDict, total=False):
    service: ManagedService

@typing.type_check_only
class Usage(typing.TypedDict, total=False):
    producerNotificationChannel: str
    requirements: _list[str]
    rules: _list[UsageRule]

@typing.type_check_only
class UsageRule(typing.TypedDict, total=False):
    allowUnregisteredCalls: bool
    selector: str
    skipServiceControl: bool
