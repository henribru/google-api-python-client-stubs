import typing

_list = list

@typing.type_check_only
class AdminUser(typing.TypedDict, total=False):
    familyName: str
    givenName: str

@typing.type_check_only
class CancelOperationRequest(typing.TypedDict, total=False): ...

@typing.type_check_only
class Component(typing.TypedDict, total=False):
    name: str
    serviceAttachmentNames: _list[str]

@typing.type_check_only
class ContactCenter(typing.TypedDict, total=False):
    adminUser: AdminUser
    advancedReportingEnabled: bool
    ccaipManagedUsers: bool
    createTime: str
    critical: Critical
    customerDomainPrefix: str
    deleteTime: str
    displayName: str
    early: Early
    expireTime: str
    featureConfig: FeatureConfig
    instanceConfig: InstanceConfig
    kmsKey: str
    labels: dict[str, typing.Any]
    name: str
    normal: Normal
    privateAccess: PrivateAccess
    privateComponents: _list[str]
    purgeTime: str
    releaseVersion: str
    samlParams: SAMLParams
    state: typing.Literal[
        "STATE_UNSPECIFIED",
        "STATE_DEPLOYING",
        "STATE_DEPLOYED",
        "STATE_TERMINATING",
        "STATE_FAILED",
        "STATE_TERMINATING_FAILED",
        "STATE_TERMINATED",
        "STATE_IN_GRACE_PERIOD",
        "STATE_FAILING_OVER",
        "STATE_DEGRADED",
        "STATE_REPAIRING",
        "STATE_EXPIRING",
    ]
    updateTime: str
    uris: URIs
    userEmail: str

@typing.type_check_only
class ContactCenterQuota(typing.TypedDict, total=False):
    contactCenterCountLimit: int
    contactCenterCountSum: int
    quotas: _list[Quota]

@typing.type_check_only
class Critical(typing.TypedDict, total=False):
    peakHours: _list[WeeklySchedule]

@typing.type_check_only
class Date(typing.TypedDict, total=False):
    day: int
    month: int
    year: int

@typing.type_check_only
class DateList(typing.TypedDict, total=False):
    values: _list[Date]

@typing.type_check_only
class DateTime(typing.TypedDict, total=False):
    day: int
    hours: int
    minutes: int
    month: int
    nanos: int
    seconds: int
    timeZone: TimeZone
    utcOffset: str
    year: int

@typing.type_check_only
class Early(typing.TypedDict, total=False): ...

@typing.type_check_only
class EmployeeInfo(typing.TypedDict, total=False):
    id: str
    unwantedEventIntervals: _list[UnwantedEventInterval]

@typing.type_check_only
class Empty(typing.TypedDict, total=False): ...

@typing.type_check_only
class EventTemplate(typing.TypedDict, total=False):
    durationMinutes: int
    id: str
    maximumMinutesAfterShiftStart: int
    minimumMinutesAfterShiftStart: int
    startTimeIncrementMinutes: int

@typing.type_check_only
class FeatureConfig(typing.TypedDict, total=False):
    agentDesktopEnabled: bool

@typing.type_check_only
class GenerateShiftsRequest(typing.TypedDict, total=False):
    employeeInfo: _list[EmployeeInfo]
    planningHorizon: PlanningHorizon
    shiftTemplates: _list[ShiftTemplate]
    solverConfig: SolverConfig
    workforceDemands: WorkforceDemandList

@typing.type_check_only
class GoogleCloudCommonOperationMetadata(typing.TypedDict, total=False):
    apiVersion: str
    cancelRequested: bool
    createTime: str
    endTime: str
    statusDetail: str
    target: str
    verb: str

@typing.type_check_only
class InstanceConfig(typing.TypedDict, total=False):
    instanceSize: typing.Literal[
        "INSTANCE_SIZE_UNSPECIFIED",
        "STANDARD_SMALL",
        "STANDARD_MEDIUM",
        "STANDARD_LARGE",
        "STANDARD_XLARGE",
        "STANDARD_2XLARGE",
        "STANDARD_3XLARGE",
        "MULTIREGION_SMALL",
        "MULTIREGION_MEDIUM",
        "MULTIREGION_LARGE",
        "MULTIREGION_XLARGE",
        "MULTIREGION_2XLARGE",
        "MULTIREGION_3XLARGE",
        "DEV_SMALL",
        "SANDBOX_SMALL",
        "TRIAL_SMALL",
        "TIME_LIMITED_TRIAL_SMALL",
    ]

@typing.type_check_only
class ListContactCentersResponse(typing.TypedDict, total=False):
    contactCenters: _list[ContactCenter]
    nextPageToken: str
    unreachable: _list[str]

@typing.type_check_only
class ListLocationsResponse(typing.TypedDict, total=False):
    locations: _list[Location]
    nextPageToken: str

@typing.type_check_only
class ListOperationsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    operations: _list[Operation]
    unreachable: _list[str]

@typing.type_check_only
class ListPhoneNumbersResponse(typing.TypedDict, total=False):
    nextPageToken: str
    phoneNumbers: _list[PhoneNumber]

@typing.type_check_only
class Location(typing.TypedDict, total=False):
    displayName: str
    labels: dict[str, typing.Any]
    locationId: str
    metadata: dict[str, typing.Any]
    name: str

@typing.type_check_only
class Normal(typing.TypedDict, total=False): ...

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
    contactCenter: ContactCenter
    createTime: str
    endTime: str
    requestedCancellation: bool
    statusMessage: str
    target: str
    verb: str

@typing.type_check_only
class PhoneNumber(typing.TypedDict, total=False):
    assignmentState: typing.Literal[
        "ASSIGNMENT_STATE_UNSPECIFIED",
        "ASSIGNMENT_STATE_UNASSIGNED",
        "ASSIGNMENT_STATE_ASSIGNED",
        "ASSIGNMENT_STATE_COOLING_OFF",
        "ASSIGNMENT_STATE_PORTING_IN",
        "ASSIGNMENT_STATE_RELEASED",
    ]
    carrier: typing.Literal[
        "CARRIER_UNSPECIFIED",
        "CARRIER_TWILIO",
        "CARRIER_VONAGE",
        "CARRIER_TELNYX",
        "CARRIER_GTP",
    ]
    complianceState: typing.Literal[
        "COMPLIANCE_STATE_UNSPECIFIED",
        "COMPLIANCE_STATE_VERIFIED",
        "COMPLIANCE_STATE_LEGACY_VERIFIED",
        "COMPLIANCE_STATE_PENDING",
        "COMPLIANCE_STATE_REJECTED",
    ]
    countryCode: str
    createTime: str
    numberType: typing.Literal[
        "NUMBER_TYPE_UNSPECIFIED",
        "NUMBER_TYPE_LOCAL",
        "NUMBER_TYPE_TOLL_FREE",
        "NUMBER_TYPE_MOBILE",
        "NUMBER_TYPE_NATIONAL",
    ]
    phoneNumber: str
    regulatoryBundleId: str
    smsState: typing.Literal[
        "SMS_STATE_UNSPECIFIED",
        "SMS_STATE_DISABLED",
        "SMS_STATE_ENABLED",
        "SMS_STATE_PENDING_REGISTRATION",
    ]
    updateTime: str
    voiceEnabled: bool

@typing.type_check_only
class PlanningHorizon(typing.TypedDict, total=False):
    endTime: DateTime
    startTime: DateTime

@typing.type_check_only
class PrivateAccess(typing.TypedDict, total=False):
    egressSettings: _list[Component]
    ingressSettings: _list[Component]
    pscSetting: PscSetting

@typing.type_check_only
class PscSetting(typing.TypedDict, total=False):
    allowedConsumerProjectIds: _list[str]
    producerProjectIds: _list[str]

@typing.type_check_only
class Quota(typing.TypedDict, total=False):
    contactCenterCountLimit: int
    contactCenterCountSum: int
    contactCenterInstanceSize: typing.Literal[
        "INSTANCE_SIZE_UNSPECIFIED",
        "STANDARD_SMALL",
        "STANDARD_MEDIUM",
        "STANDARD_LARGE",
        "STANDARD_XLARGE",
        "STANDARD_2XLARGE",
        "STANDARD_3XLARGE",
        "MULTIREGION_SMALL",
        "MULTIREGION_MEDIUM",
        "MULTIREGION_LARGE",
        "MULTIREGION_XLARGE",
        "MULTIREGION_2XLARGE",
        "MULTIREGION_3XLARGE",
        "DEV_SMALL",
        "SANDBOX_SMALL",
        "TRIAL_SMALL",
        "TIME_LIMITED_TRIAL_SMALL",
    ]

@typing.type_check_only
class SAMLParams(typing.TypedDict, total=False):
    authenticationContexts: _list[
        typing.Literal[
            "AUTHENTICATION_CONTEXT_UNSPECIFIED",
            "INTERNET_PROTOCOL",
            "INTERNET_PROTOCOL_PASSWORD",
            "KERBEROS",
            "MOBILE_ONE_FACTOR_UNREGISTERED",
            "MOBILE_TWO_FACTOR_UNREGISTERED",
            "MOBILE_ONE_FACTOR_CONTRACT",
            "MOBILE_TWO_FACTOR_CONTRACT",
            "PASSWORD",
            "PASSWORD_PROTECTED_TRANSPORT",
            "PREVIOUS_SESSION",
            "PUBLIC_KEY_X509",
            "PUBLIC_KEY_PGP",
            "PUBLIC_KEY_SPKI",
            "PUBLIC_KEY_XML_DIGITAL_SIGNATURE",
            "SMARTCARD",
            "SMARTCARD_PKI",
            "SOFTWARE_PKI",
            "TELEPHONY",
            "TELEPHONY_NOMADIC",
            "TELEPHONY_PERSONALIZED",
            "TELEPHONY_AUTHENTICATED",
            "SECURE_REMOTE_PASSWORD",
            "SSL_TLS_CERTIFICATE_BASED",
            "TIME_SYNC_TOKEN",
        ]
    ]
    certificate: str
    emailMapping: str
    entityId: str
    ssoUri: str
    userEmail: str

@typing.type_check_only
class ShiftTemplate(typing.TypedDict, total=False):
    assignableEmployeeIds: _list[str]
    daysOffCountPerWeek: int
    daysOffDates: DateList
    durationMinutes: int
    earliestStartTime: TimeOfDay
    eventTemplates: _list[EventTemplate]
    id: str
    latestStartTime: TimeOfDay
    maximumEmployeeCount: int
    minimumEmployeeCount: int
    minimumIntereventGapMinutes: int
    startTimeIncrementMinutes: int

@typing.type_check_only
class SolverConfig(typing.TypedDict, total=False):
    maximumProcessingDuration: str
    scheduleType: typing.Literal[
        "SCHEDULE_TYPE_UNSPECIFIED",
        "SINGLE_SHIFT",
        "WEEKLY_WITH_FIXED_EVENTS",
        "WEEKLY_WITH_VARIABLE_EVENTS",
    ]

@typing.type_check_only
class Status(typing.TypedDict, total=False):
    code: int
    details: _list[dict[str, typing.Any]]
    message: str

@typing.type_check_only
class TimeOfDay(typing.TypedDict, total=False):
    hours: int
    minutes: int
    nanos: int
    seconds: int

@typing.type_check_only
class TimeZone(typing.TypedDict, total=False):
    id: str
    version: str

@typing.type_check_only
class URIs(typing.TypedDict, total=False):
    chatBotUri: str
    mediaUri: str
    rootUri: str
    virtualAgentStreamingServiceUri: str

@typing.type_check_only
class UnwantedEventInterval(typing.TypedDict, total=False):
    durationMinutes: int
    startTime: DateTime

@typing.type_check_only
class WeeklySchedule(typing.TypedDict, total=False):
    days: _list[
        typing.Literal[
            "DAY_OF_WEEK_UNSPECIFIED",
            "MONDAY",
            "TUESDAY",
            "WEDNESDAY",
            "THURSDAY",
            "FRIDAY",
            "SATURDAY",
            "SUNDAY",
        ]
    ]
    duration: str
    endTime: TimeOfDay
    startTime: TimeOfDay

@typing.type_check_only
class WorkforceDemand(typing.TypedDict, total=False):
    employeeCount: int
    endTime: DateTime
    startTime: DateTime

@typing.type_check_only
class WorkforceDemandList(typing.TypedDict, total=False):
    values: _list[WorkforceDemand]
