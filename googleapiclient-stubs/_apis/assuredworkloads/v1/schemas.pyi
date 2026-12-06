import typing

_list = list

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1AcknowledgeViolationRequest(
    typing.TypedDict, total=False
):
    acknowledgeType: typing.Literal[
        "ACKNOWLEDGE_TYPE_UNSPECIFIED",
        "SINGLE_VIOLATION",
        "EXISTING_CHILD_RESOURCE_VIOLATIONS",
    ]
    comment: str
    nonCompliantOrgPolicy: str
    view: typing.Literal[
        "VIOLATION_VIEW_UNSPECIFIED",
        "VIOLATION_VIEW_ASSURED_WORKLOADS",
        "VIOLATION_VIEW_DATA_BOUNDARY",
    ]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1AcknowledgeViolationResponse(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1AnalyzeWorkloadMoveResponse(
    typing.TypedDict, total=False
):
    assetMoveAnalyses: _list[GoogleCloudAssuredworkloadsV1AssetMoveAnalysis]
    nextPageToken: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ApplyWorkloadUpdateOperationMetadata(
    typing.TypedDict, total=False
):
    action: typing.Literal["WORKLOAD_UPDATE_ACTION_UNSPECIFIED", "APPLY"]
    createTime: str
    updateName: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ApplyWorkloadUpdateRequest(
    typing.TypedDict, total=False
):
    action: typing.Literal["WORKLOAD_UPDATE_ACTION_UNSPECIFIED", "APPLY"]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ApplyWorkloadUpdateResponse(
    typing.TypedDict, total=False
):
    appliedUpdate: GoogleCloudAssuredworkloadsV1WorkloadUpdate

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1AssetMoveAnalysis(typing.TypedDict, total=False):
    analysisGroups: _list[GoogleCloudAssuredworkloadsV1MoveAnalysisGroup]
    asset: str
    assetType: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1CreateWorkloadOperationMetadata(
    typing.TypedDict, total=False
):
    complianceRegime: typing.Literal[
        "COMPLIANCE_REGIME_UNSPECIFIED",
        "ASSURED_WORKLOADS_FOR_PARTNERS",
        "AUSTRALIA_DATA_BOUNDARY_AND_SUPPORT",
        "CANADA_DATA_BOUNDARY_AND_SUPPORT",
        "DATA_BOUNDARY_FOR_CANADA_CONTROLLED_GOODS",
        "DATA_BOUNDARY_FOR_CANADA_PROTECTED_B",
        "DATA_BOUNDARY_FOR_CJIS",
        "DATA_BOUNDARY_FOR_FEDRAMP_HIGH",
        "DATA_BOUNDARY_FOR_FEDRAMP_MODERATE",
        "DATA_BOUNDARY_FOR_IL2",
        "DATA_BOUNDARY_FOR_IL4",
        "DATA_BOUNDARY_FOR_IL5",
        "DATA_BOUNDARY_FOR_IRS_PUBLICATION_1075",
        "DATA_BOUNDARY_FOR_ITAR",
        "EU_DATA_BOUNDARY_AND_SUPPORT",
        "ISRAEL_DATA_BOUNDARY_AND_SUPPORT",
        "JAPAN_DATA_BOUNDARY",
        "SWITZERLAND_DATA_BOUNDARY_WITH_ACCESS_JUSTIFICATIONS",
        "KSA_DATA_BOUNDARY_WITH_ACCESS_JUSTIFICATIONS",
        "REGIONAL_DATA_BOUNDARY",
        "US_DATA_BOUNDARY_AND_SUPPORT",
        "US_DATA_BOUNDARY_FOR_HEALTHCARE_AND_LIFE_SCIENCES",
        "US_DATA_BOUNDARY_FOR_HEALTHCARE_AND_LIFE_SCIENCES_WITH_SUPPORT",
        "AU_REGIONS_AND_US_SUPPORT",
        "CA_PROTECTED_B",
        "CA_REGIONS_AND_SUPPORT",
        "CANADA_CONTROLLED_GOODS",
        "CJIS",
        "EU_REGIONS_AND_SUPPORT",
        "FEDRAMP_HIGH",
        "FEDRAMP_MODERATE",
        "HEALTHCARE_AND_LIFE_SCIENCES_CONTROLS",
        "HEALTHCARE_AND_LIFE_SCIENCES_CONTROLS_US_SUPPORT",
        "HIPAA",
        "HITRUST",
        "IL2",
        "IL4",
        "IL5",
        "IRS_1075",
        "ISR_REGIONS",
        "ISR_REGIONS_AND_SUPPORT",
        "ITAR",
        "JP_REGIONS_AND_SUPPORT",
        "KSA_REGIONS_AND_SUPPORT_WITH_SOVEREIGNTY_CONTROLS",
        "REGIONAL_CONTROLS",
        "US_REGIONAL_ACCESS",
    ]
    createTime: str
    displayName: str
    parent: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1EnableComplianceUpdatesResponse(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1EnableResourceMonitoringResponse(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ListViolationsResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    totalSize: int
    violations: _list[GoogleCloudAssuredworkloadsV1Violation]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ListWorkloadUpdatesResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    workloadUpdates: _list[GoogleCloudAssuredworkloadsV1WorkloadUpdate]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ListWorkloadsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    workloads: _list[GoogleCloudAssuredworkloadsV1Workload]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1MoveAnalysisGroup(typing.TypedDict, total=False):
    analysisResult: GoogleCloudAssuredworkloadsV1MoveAnalysisResult
    displayName: str
    error: GoogleRpcStatus

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1MoveAnalysisResult(typing.TypedDict, total=False):
    blockers: _list[GoogleCloudAssuredworkloadsV1MoveImpact]
    warnings: _list[GoogleCloudAssuredworkloadsV1MoveImpact]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1MoveImpact(typing.TypedDict, total=False):
    detail: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1MutatePartnerPermissionsRequest(
    typing.TypedDict, total=False
):
    etag: str
    partnerPermissions: GoogleCloudAssuredworkloadsV1WorkloadPartnerPermissions
    updateMask: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1OrgPolicy(typing.TypedDict, total=False):
    constraint: str
    inherit: bool
    reset: bool
    resource: str
    rule: GoogleCloudAssuredworkloadsV1OrgPolicyPolicyRule

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1OrgPolicyPolicyRule(typing.TypedDict, total=False):
    allowAll: bool
    denyAll: bool
    enforce: bool
    values: GoogleCloudAssuredworkloadsV1OrgPolicyPolicyRuleStringValues

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1OrgPolicyPolicyRuleStringValues(
    typing.TypedDict, total=False
):
    allowedValues: _list[str]
    deniedValues: _list[str]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1OrgPolicyUpdate(typing.TypedDict, total=False):
    appliedPolicy: GoogleCloudAssuredworkloadsV1OrgPolicy
    suggestedPolicy: GoogleCloudAssuredworkloadsV1OrgPolicy

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1RestrictAllowedResourcesRequest(
    typing.TypedDict, total=False
):
    restrictionType: typing.Literal[
        "RESTRICTION_TYPE_UNSPECIFIED",
        "ALLOW_ALL_GCP_RESOURCES",
        "ALLOW_COMPLIANT_RESOURCES",
        "APPEND_COMPLIANT_RESOURCES",
    ]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1RestrictAllowedResourcesResponse(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1UpdateDetails(typing.TypedDict, total=False):
    orgPolicyUpdate: GoogleCloudAssuredworkloadsV1OrgPolicyUpdate

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1Violation(typing.TypedDict, total=False):
    acknowledged: bool
    acknowledgementTime: str
    affectedFrameworks: _list[str]
    associatedOrgPolicyViolationId: str
    auditLogLink: str
    beginTime: str
    category: str
    childResourceViolationCount: int
    description: str
    exceptionAuditLogLink: str
    exceptionContexts: _list[GoogleCloudAssuredworkloadsV1ViolationExceptionContext]
    name: str
    nonCompliantOrgPolicy: str
    orgPolicyConstraint: str
    parentProjectNumber: str
    remediation: GoogleCloudAssuredworkloadsV1ViolationRemediation
    remediationMarkdown: str
    resolveTime: str
    resourceName: str
    resourceType: str
    state: typing.Literal["STATE_UNSPECIFIED", "RESOLVED", "UNRESOLVED", "EXCEPTION"]
    updateTime: str
    violationType: typing.Literal[
        "VIOLATION_TYPE_UNSPECIFIED", "ORG_POLICY", "RESOURCE"
    ]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ViolationExceptionContext(
    typing.TypedDict, total=False
):
    acknowledgementTime: str
    comment: str
    userName: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ViolationRemediation(typing.TypedDict, total=False):
    compliantValues: _list[str]
    instructions: GoogleCloudAssuredworkloadsV1ViolationRemediationInstructions
    remediationType: typing.Literal[
        "REMEDIATION_TYPE_UNSPECIFIED",
        "REMEDIATION_BOOLEAN_ORG_POLICY_VIOLATION",
        "REMEDIATION_LIST_ALLOWED_VALUES_ORG_POLICY_VIOLATION",
        "REMEDIATION_LIST_DENIED_VALUES_ORG_POLICY_VIOLATION",
        "REMEDIATION_RESTRICT_CMEK_CRYPTO_KEY_PROJECTS_ORG_POLICY_VIOLATION",
        "REMEDIATION_RESOURCE_VIOLATION",
        "REMEDIATION_RESOURCE_VIOLATION_NON_CMEK_SERVICES",
    ]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ViolationRemediationInstructions(
    typing.TypedDict, total=False
):
    consoleInstructions: (
        GoogleCloudAssuredworkloadsV1ViolationRemediationInstructionsConsole
    )
    gcloudInstructions: (
        GoogleCloudAssuredworkloadsV1ViolationRemediationInstructionsGcloud
    )

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ViolationRemediationInstructionsConsole(
    typing.TypedDict, total=False
):
    additionalLinks: _list[str]
    consoleUris: _list[str]
    steps: _list[str]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1ViolationRemediationInstructionsGcloud(
    typing.TypedDict, total=False
):
    additionalLinks: _list[str]
    gcloudCommands: _list[str]
    steps: _list[str]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1Workload(typing.TypedDict, total=False):
    billingAccount: str
    complianceRegime: typing.Literal[
        "COMPLIANCE_REGIME_UNSPECIFIED",
        "ASSURED_WORKLOADS_FOR_PARTNERS",
        "AUSTRALIA_DATA_BOUNDARY_AND_SUPPORT",
        "CANADA_DATA_BOUNDARY_AND_SUPPORT",
        "DATA_BOUNDARY_FOR_CANADA_CONTROLLED_GOODS",
        "DATA_BOUNDARY_FOR_CANADA_PROTECTED_B",
        "DATA_BOUNDARY_FOR_CJIS",
        "DATA_BOUNDARY_FOR_FEDRAMP_HIGH",
        "DATA_BOUNDARY_FOR_FEDRAMP_MODERATE",
        "DATA_BOUNDARY_FOR_IL2",
        "DATA_BOUNDARY_FOR_IL4",
        "DATA_BOUNDARY_FOR_IL5",
        "DATA_BOUNDARY_FOR_IRS_PUBLICATION_1075",
        "DATA_BOUNDARY_FOR_ITAR",
        "EU_DATA_BOUNDARY_AND_SUPPORT",
        "ISRAEL_DATA_BOUNDARY_AND_SUPPORT",
        "JAPAN_DATA_BOUNDARY",
        "SWITZERLAND_DATA_BOUNDARY_WITH_ACCESS_JUSTIFICATIONS",
        "KSA_DATA_BOUNDARY_WITH_ACCESS_JUSTIFICATIONS",
        "REGIONAL_DATA_BOUNDARY",
        "US_DATA_BOUNDARY_AND_SUPPORT",
        "US_DATA_BOUNDARY_FOR_HEALTHCARE_AND_LIFE_SCIENCES",
        "US_DATA_BOUNDARY_FOR_HEALTHCARE_AND_LIFE_SCIENCES_WITH_SUPPORT",
        "AU_REGIONS_AND_US_SUPPORT",
        "CA_PROTECTED_B",
        "CA_REGIONS_AND_SUPPORT",
        "CANADA_CONTROLLED_GOODS",
        "CJIS",
        "EU_REGIONS_AND_SUPPORT",
        "FEDRAMP_HIGH",
        "FEDRAMP_MODERATE",
        "HEALTHCARE_AND_LIFE_SCIENCES_CONTROLS",
        "HEALTHCARE_AND_LIFE_SCIENCES_CONTROLS_US_SUPPORT",
        "HIPAA",
        "HITRUST",
        "IL2",
        "IL4",
        "IL5",
        "IRS_1075",
        "ISR_REGIONS",
        "ISR_REGIONS_AND_SUPPORT",
        "ITAR",
        "JP_REGIONS_AND_SUPPORT",
        "KSA_REGIONS_AND_SUPPORT_WITH_SOVEREIGNTY_CONTROLS",
        "REGIONAL_CONTROLS",
        "US_REGIONAL_ACCESS",
    ]
    complianceStatus: GoogleCloudAssuredworkloadsV1WorkloadComplianceStatus
    compliantButDisallowedServices: _list[str]
    createTime: str
    displayName: str
    ekmProvisioningResponse: (
        GoogleCloudAssuredworkloadsV1WorkloadEkmProvisioningResponse
    )
    enableSovereignControls: bool
    etag: str
    kajEnrollmentState: typing.Literal[
        "KAJ_ENROLLMENT_STATE_UNSPECIFIED",
        "KAJ_ENROLLMENT_STATE_PENDING",
        "KAJ_ENROLLMENT_STATE_COMPLETE",
    ]
    kmsSettings: GoogleCloudAssuredworkloadsV1WorkloadKMSSettings
    labels: dict[str, typing.Any]
    name: str
    partner: typing.Literal[
        "PARTNER_UNSPECIFIED",
        "LOCAL_CONTROLS_BY_S3NS",
        "SOVEREIGN_CONTROLS_BY_T_SYSTEMS",
        "SOVEREIGN_CONTROLS_BY_SIA_MINSAIT",
        "SOVEREIGN_CONTROLS_BY_PSN",
        "SOVEREIGN_CONTROLS_BY_CNTXT",
        "SOVEREIGN_CONTROLS_BY_CNTXT_NO_EKM",
        "SPAIN_DATA_BOUNDARY_BY_TELEFONICA",
    ]
    partnerPermissions: GoogleCloudAssuredworkloadsV1WorkloadPartnerPermissions
    partnerServicesBillingAccount: str
    provisionedResourcesParent: str
    resourceMonitoringEnabled: bool
    resourceSettings: _list[GoogleCloudAssuredworkloadsV1WorkloadResourceSettings]
    resources: _list[GoogleCloudAssuredworkloadsV1WorkloadResourceInfo]
    saaEnrollmentResponse: GoogleCloudAssuredworkloadsV1WorkloadSaaEnrollmentResponse
    violationNotificationsEnabled: bool
    workloadOptions: GoogleCloudAssuredworkloadsV1WorkloadWorkloadOptions

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadComplianceStatus(
    typing.TypedDict, total=False
):
    acknowledgedResourceViolationCount: int
    acknowledgedViolationCount: int
    activeResourceViolationCount: int
    activeViolationCount: int

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadEkmProvisioningResponse(
    typing.TypedDict, total=False
):
    ekmProvisioningErrorDomain: typing.Literal[
        "EKM_PROVISIONING_ERROR_DOMAIN_UNSPECIFIED",
        "UNSPECIFIED_ERROR",
        "GOOGLE_SERVER_ERROR",
        "EXTERNAL_USER_ERROR",
        "EXTERNAL_PARTNER_ERROR",
        "TIMEOUT_ERROR",
    ]
    ekmProvisioningErrorMapping: typing.Literal[
        "EKM_PROVISIONING_ERROR_MAPPING_UNSPECIFIED",
        "INVALID_SERVICE_ACCOUNT",
        "MISSING_METRICS_SCOPE_ADMIN_PERMISSION",
        "MISSING_EKM_CONNECTION_ADMIN_PERMISSION",
    ]
    ekmProvisioningState: typing.Literal[
        "EKM_PROVISIONING_STATE_UNSPECIFIED",
        "EKM_PROVISIONING_STATE_PENDING",
        "EKM_PROVISIONING_STATE_FAILED",
        "EKM_PROVISIONING_STATE_COMPLETED",
    ]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadKMSSettings(typing.TypedDict, total=False):
    nextRotationTime: str
    rotationPeriod: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadPartnerPermissions(
    typing.TypedDict, total=False
):
    accessTransparencyLogsSupportCaseViewer: bool
    assuredWorkloadsMonitoring: bool
    dataLogsViewer: bool
    serviceAccessApprover: bool

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadResourceInfo(typing.TypedDict, total=False):
    resourceId: str
    resourceType: typing.Literal[
        "RESOURCE_TYPE_UNSPECIFIED",
        "CONSUMER_PROJECT",
        "CONSUMER_FOLDER",
        "ENCRYPTION_KEYS_PROJECT",
        "KEYRING",
    ]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadResourceSettings(
    typing.TypedDict, total=False
):
    displayName: str
    resourceId: str
    resourceType: typing.Literal[
        "RESOURCE_TYPE_UNSPECIFIED",
        "CONSUMER_PROJECT",
        "CONSUMER_FOLDER",
        "ENCRYPTION_KEYS_PROJECT",
        "KEYRING",
    ]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadSaaEnrollmentResponse(
    typing.TypedDict, total=False
):
    setupErrors: _list[
        typing.Literal[
            "SETUP_ERROR_UNSPECIFIED",
            "ERROR_INVALID_BASE_SETUP",
            "ERROR_MISSING_EXTERNAL_SIGNING_KEY",
            "ERROR_NOT_ALL_SERVICES_ENROLLED",
            "ERROR_SETUP_CHECK_FAILED",
        ]
    ]
    setupStatus: typing.Literal[
        "SETUP_STATE_UNSPECIFIED", "STATUS_PENDING", "STATUS_COMPLETE"
    ]

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadUpdate(typing.TypedDict, total=False):
    createTime: str
    details: GoogleCloudAssuredworkloadsV1UpdateDetails
    name: str
    state: typing.Literal["STATE_UNSPECIFIED", "AVAILABLE", "APPLIED", "WITHDRAWN"]
    updateTime: str

@typing.type_check_only
class GoogleCloudAssuredworkloadsV1WorkloadWorkloadOptions(
    typing.TypedDict, total=False
):
    kajEnrollmentType: typing.Literal[
        "KAJ_ENROLLMENT_TYPE_UNSPECIFIED", "KEY_ACCESS_TRANSPARENCY_OFF"
    ]

@typing.type_check_only
class GoogleLongrunningListOperationsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    operations: _list[GoogleLongrunningOperation]
    unreachable: _list[str]

@typing.type_check_only
class GoogleLongrunningOperation(typing.TypedDict, total=False):
    done: bool
    error: GoogleRpcStatus
    metadata: dict[str, typing.Any]
    name: str
    response: dict[str, typing.Any]

@typing.type_check_only
class GoogleProtobufEmpty(typing.TypedDict, total=False): ...

@typing.type_check_only
class GoogleRpcStatus(typing.TypedDict, total=False):
    code: int
    details: _list[dict[str, typing.Any]]
    message: str
