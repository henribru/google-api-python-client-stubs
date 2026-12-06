import typing

_list = list

@typing.type_check_only
class A2ASkill(typing.TypedDict, total=False):
    description: str
    examples: _list[str]
    id: str
    name: str
    tags: _list[str]

@typing.type_check_only
class Agent(typing.TypedDict, total=False):
    agentId: str
    attributes: dict[str, typing.Any]
    card: Card
    createTime: str
    description: str
    displayName: str
    location: str
    name: str
    protocols: _list[Protocol]
    skills: _list[A2ASkill]
    uid: str
    updateTime: str
    version: str

@typing.type_check_only
class AgentSpec(typing.TypedDict, total=False):
    content: dict[str, typing.Any]
    type: typing.Literal["TYPE_UNSPECIFIED", "NO_SPEC", "A2A_AGENT_CARD"]

@typing.type_check_only
class AiApplication(typing.TypedDict, total=False):
    applicationProperties: ApplicationProperties
    attributes: Attributes
    createTime: str
    description: str
    displayName: str
    name: str
    state: typing.Literal["STATE_UNSPECIFIED", "CREATING", "ACTIVE", "DELETING"]
    uid: str
    updateTime: str

@typing.type_check_only
class Annotations(typing.TypedDict, total=False):
    destructiveHint: bool
    idempotentHint: bool
    openWorldHint: bool
    readOnlyHint: bool
    title: str

@typing.type_check_only
class ApplicationProperties(typing.TypedDict, total=False):
    extendedMetadata: dict[str, typing.Any]

@typing.type_check_only
class ArchiveUploadSource(typing.TypedDict, total=False):
    archiveContent: str

@typing.type_check_only
class Attributes(typing.TypedDict, total=False):
    businessOwners: _list[ContactInfo]
    criticality: Criticality
    developerOwners: _list[ContactInfo]
    environment: Environment
    operatorOwners: _list[ContactInfo]

@typing.type_check_only
class AuthProviderBinding(typing.TypedDict, total=False):
    authProvider: str
    continueUri: str
    scopes: _list[str]

@typing.type_check_only
class Binding(typing.TypedDict, total=False):
    authProviderBinding: AuthProviderBinding
    createTime: str
    description: str
    displayName: str
    name: str
    source: Source
    target: Target
    updateTime: str

@typing.type_check_only
class CancelOperationRequest(typing.TypedDict, total=False): ...

@typing.type_check_only
class Card(typing.TypedDict, total=False):
    content: dict[str, typing.Any]
    type: typing.Literal["TYPE_UNSPECIFIED", "A2A_AGENT_CARD"]

@typing.type_check_only
class Channel(typing.TypedDict, total=False):
    uri: str

@typing.type_check_only
class ContactInfo(typing.TypedDict, total=False):
    channel: Channel
    displayName: str
    email: str

@typing.type_check_only
class Criticality(typing.TypedDict, total=False):
    level: str
    missionCritical: bool
    type: typing.Literal[
        "TYPE_UNSPECIFIED", "MISSION_CRITICAL", "HIGH", "MEDIUM", "LOW"
    ]

@typing.type_check_only
class Empty(typing.TypedDict, total=False): ...

@typing.type_check_only
class Endpoint(typing.TypedDict, total=False):
    attributes: dict[str, typing.Any]
    createTime: str
    description: str
    displayName: str
    endpointId: str
    interfaces: _list[Interface]
    name: str
    updateTime: str

@typing.type_check_only
class EndpointSpec(typing.TypedDict, total=False):
    content: dict[str, typing.Any]
    type: typing.Literal["TYPE_UNSPECIFIED", "NO_SPEC"]

@typing.type_check_only
class Environment(typing.TypedDict, total=False):
    environment: str
    type: typing.Literal[
        "TYPE_UNSPECIFIED", "PRODUCTION", "STAGING", "TEST", "DEVELOPMENT"
    ]

@typing.type_check_only
class Expr(typing.TypedDict, total=False):
    description: str
    expression: str
    location: str
    title: str

@typing.type_check_only
class ExtendedMetadata(typing.TypedDict, total=False):
    metadataStruct: dict[str, typing.Any]

@typing.type_check_only
class FetchAvailableBindingsResponse(typing.TypedDict, total=False):
    bindings: _list[Binding]
    nextPageToken: str

@typing.type_check_only
class File(typing.TypedDict, total=False):
    lineNumber: str
    path: str

@typing.type_check_only
class Finding(typing.TypedDict, total=False):
    createTime: str
    detail: str
    files: _list[File]
    findingClass: typing.Literal["FINDING_CLASS_UNSPECIFIED", "VULNERABILITY", "SECRET"]
    name: str
    resource: str
    severity: typing.Literal[
        "SEVERITY_UNSPECIFIED",
        "SEVERITY_CRITICAL",
        "SEVERITY_HIGH",
        "SEVERITY_MEDIUM",
        "SEVERITY_LOW",
    ]
    uid: str
    updateTime: str

@typing.type_check_only
class Frontmatter(typing.TypedDict, total=False):
    compatibility: str
    description: str
    license: str
    metadata: dict[str, typing.Any]
    name: str

@typing.type_check_only
class GcsSource(typing.TypedDict, total=False):
    generation: str
    uri: str

@typing.type_check_only
class GoogleIamV1AuditConfig(typing.TypedDict, total=False):
    auditLogConfigs: _list[GoogleIamV1AuditLogConfig]
    service: str

@typing.type_check_only
class GoogleIamV1AuditLogConfig(typing.TypedDict, total=False):
    exemptedMembers: _list[str]
    logType: typing.Literal[
        "LOG_TYPE_UNSPECIFIED", "ADMIN_READ", "DATA_WRITE", "DATA_READ"
    ]

@typing.type_check_only
class GoogleIamV1Binding(typing.TypedDict, total=False):
    condition: Expr
    members: _list[str]
    role: str

@typing.type_check_only
class GoogleIamV1Policy(typing.TypedDict, total=False):
    auditConfigs: _list[GoogleIamV1AuditConfig]
    bindings: _list[GoogleIamV1Binding]
    etag: str
    version: int

@typing.type_check_only
class GoogleIamV1SetIamPolicyRequest(typing.TypedDict, total=False):
    policy: GoogleIamV1Policy
    updateMask: str

@typing.type_check_only
class GoogleIamV1TestIamPermissionsRequest(typing.TypedDict, total=False):
    permissions: _list[str]

@typing.type_check_only
class GoogleIamV1TestIamPermissionsResponse(typing.TypedDict, total=False):
    permissions: _list[str]

@typing.type_check_only
class Interface(typing.TypedDict, total=False):
    protocolBinding: typing.Literal[
        "PROTOCOL_BINDING_UNSPECIFIED", "JSONRPC", "GRPC", "HTTP_JSON"
    ]
    url: str

@typing.type_check_only
class ListAgentsResponse(typing.TypedDict, total=False):
    agents: _list[Agent]
    nextPageToken: str

@typing.type_check_only
class ListAiApplicationAgentsResponse(typing.TypedDict, total=False):
    agents: _list[Agent]
    nextPageToken: str

@typing.type_check_only
class ListAiApplicationEndpointsResponse(typing.TypedDict, total=False):
    endpoints: _list[Endpoint]
    nextPageToken: str

@typing.type_check_only
class ListAiApplicationMcpServersResponse(typing.TypedDict, total=False):
    mcpServers: _list[McpServer]
    nextPageToken: str

@typing.type_check_only
class ListAiApplicationsResponse(typing.TypedDict, total=False):
    aiApplications: _list[AiApplication]
    nextPageToken: str
    unreachable: _list[str]

@typing.type_check_only
class ListBindingsResponse(typing.TypedDict, total=False):
    bindings: _list[Binding]
    nextPageToken: str

@typing.type_check_only
class ListEndpointsResponse(typing.TypedDict, total=False):
    endpoints: _list[Endpoint]
    nextPageToken: str

@typing.type_check_only
class ListFindingsResponse(typing.TypedDict, total=False):
    findings: _list[Finding]
    nextPageToken: str

@typing.type_check_only
class ListLocationsResponse(typing.TypedDict, total=False):
    locations: _list[Location]
    nextPageToken: str

@typing.type_check_only
class ListMcpServersResponse(typing.TypedDict, total=False):
    mcpServers: _list[McpServer]
    nextPageToken: str

@typing.type_check_only
class ListOperationsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    operations: _list[Operation]
    unreachable: _list[str]

@typing.type_check_only
class ListPublishersResponse(typing.TypedDict, total=False):
    nextPageToken: str
    publishers: _list[Publisher]

@typing.type_check_only
class ListServicesResponse(typing.TypedDict, total=False):
    nextPageToken: str
    services: _list[Service]

@typing.type_check_only
class ListSkillRevisionsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    skillRevisions: _list[SkillRevision]

@typing.type_check_only
class ListSkillsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    skills: _list[Skill]
    unreachable: _list[str]

@typing.type_check_only
class Location(typing.TypedDict, total=False):
    displayName: str
    labels: dict[str, typing.Any]
    locationId: str
    metadata: dict[str, typing.Any]
    name: str

@typing.type_check_only
class McpServer(typing.TypedDict, total=False):
    attributes: dict[str, typing.Any]
    createTime: str
    description: str
    displayName: str
    interfaces: _list[Interface]
    mcpServerId: str
    name: str
    tools: _list[Tool]
    updateTime: str

@typing.type_check_only
class McpServerSpec(typing.TypedDict, total=False):
    content: dict[str, typing.Any]
    type: typing.Literal["TYPE_UNSPECIFIED", "NO_SPEC", "TOOL_SPEC"]

@typing.type_check_only
class Operation(typing.TypedDict, total=False):
    done: bool
    error: Status
    metadata: dict[str, typing.Any]
    name: str
    response: dict[str, typing.Any]

@typing.type_check_only
class OperationMetadata(typing.TypedDict, total=False):
    apiVersion: str
    createTime: str
    endTime: str
    requestedCancellation: bool
    statusMessage: str
    target: str
    verb: str

@typing.type_check_only
class Protocol(typing.TypedDict, total=False):
    interfaces: _list[Interface]
    protocolVersion: str
    type: typing.Literal["TYPE_UNSPECIFIED", "A2A_AGENT", "CUSTOM"]

@typing.type_check_only
class Publisher(typing.TypedDict, total=False):
    displayName: str
    documentationUri: str
    name: str
    publisherTier: typing.Literal[
        "PUBLISHER_TIER_UNSPECIFIED", "FIRST_PARTY", "THIRD_PARTY", "PRIVATE"
    ]
    supportUri: str
    verifiedPrefix: str

@typing.type_check_only
class ScanResult(typing.TypedDict, total=False):
    errorMessage: str
    findings: _list[str]
    scanState: typing.Literal[
        "SCAN_STATE_UNSPECIFIED",
        "FAILED",
        "UNSUPPORTED_FORMAT",
        "SUCCEEDED",
        "DISABLED",
        "RUNNING",
    ]
    scanTime: str

@typing.type_check_only
class ScanningConfig(typing.TypedDict, total=False):
    policy: typing.Literal[
        "POLICY_UNSPECIFIED", "DISABLED", "ENABLED_BLOCKING", "ENABLED_NONBLOCKING"
    ]

@typing.type_check_only
class SearchAgentsRequest(typing.TypedDict, total=False):
    pageSize: int
    pageToken: str
    searchString: str

@typing.type_check_only
class SearchAgentsResponse(typing.TypedDict, total=False):
    agents: _list[Agent]
    nextPageToken: str

@typing.type_check_only
class SearchMcpServersRequest(typing.TypedDict, total=False):
    pageSize: int
    pageToken: str
    searchString: str

@typing.type_check_only
class SearchMcpServersResponse(typing.TypedDict, total=False):
    mcpServers: _list[McpServer]
    nextPageToken: str

@typing.type_check_only
class SearchSkillsRequest(typing.TypedDict, total=False):
    filter: str
    pageSize: int
    pageToken: str
    searchString: str
    searchType: typing.Literal["SEARCH_TYPE_UNSPECIFIED", "KEYWORD", "SEMANTIC"]

@typing.type_check_only
class SearchSkillsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    skills: _list[Skill]

@typing.type_check_only
class Service(typing.TypedDict, total=False):
    agentSpec: AgentSpec
    createTime: str
    description: str
    displayName: str
    endpointSpec: EndpointSpec
    interfaces: _list[Interface]
    mcpServerSpec: McpServerSpec
    name: str
    registryResource: str
    updateTime: str

@typing.type_check_only
class Skill(typing.TypedDict, total=False):
    createTime: str
    defaultRevision: str
    description: str
    displayName: str
    frontmatter: Frontmatter
    initialRevision: SkillRevision
    name: str
    publisher: str
    scanningConfig: ScanningConfig
    skillId: str
    state: typing.Literal[
        "STATE_UNSPECIFIED",
        "STATE_CREATING",
        "STATE_DRAFT",
        "STATE_ACTIVE",
        "STATE_DISABLED",
        "STATE_DEPRECATED",
        "STATE_DECOMMISSIONED",
        "STATE_DELETING",
    ]
    targetState: typing.Literal[
        "TARGET_STATE_UNSPECIFIED",
        "TARGET_STATE_DRAFT",
        "TARGET_STATE_ACTIVE",
        "TARGET_STATE_DISABLED",
        "TARGET_STATE_DEPRECATED",
        "TARGET_STATE_DECOMMISSIONED",
    ]
    type: typing.Literal["TYPE_UNSPECIFIED", "SIMPLE"]
    uid: str
    updateTime: str

@typing.type_check_only
class SkillEncryptionSpec(typing.TypedDict, total=False):
    createTime: str
    cryptoKeyName: str
    name: str
    updateTime: str

@typing.type_check_only
class SkillRevision(typing.TypedDict, total=False):
    archiveUploadSource: ArchiveUploadSource
    createTime: str
    frontmatter: Frontmatter
    gcsSource: GcsSource
    name: str
    scanResult: ScanResult
    sha256Hash: str
    sizeBytes: str
    state: typing.Literal[
        "STATE_UNSPECIFIED", "CREATING", "ACTIVE", "FAILED", "DELETING"
    ]
    uid: str

@typing.type_check_only
class Source(typing.TypedDict, total=False):
    identifier: str

@typing.type_check_only
class Status(typing.TypedDict, total=False):
    code: int
    details: _list[dict[str, typing.Any]]
    message: str

@typing.type_check_only
class Target(typing.TypedDict, total=False):
    identifier: str

@typing.type_check_only
class Tool(typing.TypedDict, total=False):
    _meta: dict[str, typing.Any]
    annotations: Annotations
    description: str
    name: str
