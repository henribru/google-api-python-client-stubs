import typing

_list = list

@typing.type_check_only
class GoogleChromeManagementV1AndroidAppInfo(typing.TypedDict, total=False):
    permissions: _list[GoogleChromeManagementV1AndroidAppPermission]

@typing.type_check_only
class GoogleChromeManagementV1AndroidAppPermission(typing.TypedDict, total=False):
    type: str

@typing.type_check_only
class GoogleChromeManagementV1AppDetails(typing.TypedDict, total=False):
    androidAppInfo: GoogleChromeManagementV1AndroidAppInfo
    appId: str
    categoryIds: _list[str]
    chromeAppInfo: GoogleChromeManagementV1ChromeAppInfo
    description: str
    detailUri: str
    displayName: str
    firstPublishTime: str
    homepageUri: str
    iconUri: str
    isPaidApp: bool
    latestPublishTime: str
    name: str
    privacyPolicyUri: str
    publisher: str
    reviewNumber: str
    reviewRating: float
    revisionId: str
    serviceError: GoogleRpcStatus
    type: typing.Literal["APP_ITEM_TYPE_UNSPECIFIED", "CHROME", "ANDROID", "WEB"]

@typing.type_check_only
class GoogleChromeManagementV1AppReport(typing.TypedDict, total=False):
    reportTime: str
    usageData: _list[GoogleChromeManagementV1AppUsageData]

@typing.type_check_only
class GoogleChromeManagementV1AppUsageData(typing.TypedDict, total=False):
    appId: str
    appInstanceId: str
    appType: typing.Literal[
        "TELEMETRY_APPLICATION_TYPE_UNSPECIFIED",
        "APPLICATION_TYPE_ARC",
        "APPLICATION_TYPE_BUILT_IN",
        "APPLICATION_TYPE_CROSTINI",
        "APPLICATION_TYPE_CHROME_APP",
        "APPLICATION_TYPE_WEB",
        "APPLICATION_TYPE_MAC_OS",
        "APPLICATION_TYPE_PLUGIN_VM",
        "APPLICATION_TYPE_STANDALONE_BROWSER",
        "APPLICATION_TYPE_REMOTE",
        "APPLICATION_TYPE_BOREALIS",
        "APPLICATION_TYPE_SYSTEM_WEB",
        "APPLICATION_TYPE_STANDALONE_BROWSER_CHROME_APP",
        "APPLICATION_TYPE_EXTENSION",
        "APPLICATION_TYPE_STANDALONE_BROWSER_EXTENSION",
        "APPLICATION_TYPE_BRUSCHETTA",
    ]
    runningDuration: str

@typing.type_check_only
class GoogleChromeManagementV1AudioStatusReport(typing.TypedDict, total=False):
    inputDevice: str
    inputGain: int
    inputMute: bool
    outputDevice: str
    outputMute: bool
    outputVolume: int
    reportTime: str

@typing.type_check_only
class GoogleChromeManagementV1BatteryInfo(typing.TypedDict, total=False):
    designCapacity: str
    designMinVoltage: int
    manufactureDate: GoogleTypeDate
    manufacturer: str
    serialNumber: str
    technology: str

@typing.type_check_only
class GoogleChromeManagementV1BatterySampleReport(typing.TypedDict, total=False):
    chargeRate: int
    current: str
    dischargeRate: int
    remainingCapacity: str
    reportTime: str
    status: str
    temperature: int
    voltage: str

@typing.type_check_only
class GoogleChromeManagementV1BatteryStatusReport(typing.TypedDict, total=False):
    batteryHealth: typing.Literal[
        "BATTERY_HEALTH_UNSPECIFIED",
        "BATTERY_HEALTH_NORMAL",
        "BATTERY_REPLACE_SOON",
        "BATTERY_REPLACE_NOW",
    ]
    cycleCount: int
    fullChargeCapacity: str
    reportTime: str
    sample: _list[GoogleChromeManagementV1BatterySampleReport]
    serialNumber: str

@typing.type_check_only
class GoogleChromeManagementV1BootPerformanceReport(typing.TypedDict, total=False):
    bootUpDuration: str
    bootUpTime: str
    reportTime: str
    shutdownDuration: str
    shutdownReason: typing.Literal[
        "SHUTDOWN_REASON_UNSPECIFIED",
        "USER_REQUEST",
        "SYSTEM_UPDATE",
        "LOW_BATTERY",
        "OTHER",
    ]
    shutdownTime: str

@typing.type_check_only
class GoogleChromeManagementV1BrowserVersion(typing.TypedDict, total=False):
    channel: typing.Literal[
        "RELEASE_CHANNEL_UNSPECIFIED", "CANARY", "DEV", "BETA", "STABLE"
    ]
    count: str
    deviceOsVersion: str
    system: typing.Literal[
        "DEVICE_SYSTEM_UNSPECIFIED",
        "SYSTEM_OTHER",
        "SYSTEM_ANDROID",
        "SYSTEM_IOS",
        "SYSTEM_CROS",
        "SYSTEM_WINDOWS",
        "SYSTEM_MAC",
        "SYSTEM_LINUX",
    ]
    version: str

@typing.type_check_only
class GoogleChromeManagementV1ChromeAppInfo(typing.TypedDict, total=False):
    googleOwned: bool
    isCwsHosted: bool
    isExtensionPolicySupported: bool
    isKioskOnly: bool
    isTheme: bool
    kioskEnabled: bool
    manifestVersion: str
    minUserCount: int
    permissions: _list[GoogleChromeManagementV1ChromeAppPermission]
    riskAssessment: GoogleChromeManagementV1RiskAssessmentData
    siteAccess: _list[GoogleChromeManagementV1ChromeAppSiteAccess]
    supportEnabled: bool
    type: typing.Literal["ITEM_TYPE_UNSPECIFIED", "EXTENSION", "OTHERS"]

@typing.type_check_only
class GoogleChromeManagementV1ChromeAppPermission(typing.TypedDict, total=False):
    accessUserData: bool
    documentationUri: str
    type: str

@typing.type_check_only
class GoogleChromeManagementV1ChromeAppRequest(typing.TypedDict, total=False):
    appDetails: str
    appId: str
    detailUri: str
    displayName: str
    iconUri: str
    latestRequestTime: str
    requestCount: str

@typing.type_check_only
class GoogleChromeManagementV1ChromeAppSiteAccess(typing.TypedDict, total=False):
    hostMatch: str

@typing.type_check_only
class GoogleChromeManagementV1CountActiveDevicesResponse(typing.TypedDict, total=False):
    sevenDaysCount: str
    thirtyDaysCount: str

@typing.type_check_only
class GoogleChromeManagementV1CountChromeAppRequestsResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    requestedApps: _list[GoogleChromeManagementV1ChromeAppRequest]
    totalSize: int

@typing.type_check_only
class GoogleChromeManagementV1CountChromeBrowsersNeedingAttentionResponse(
    typing.TypedDict, total=False
):
    noRecentActivityCount: str
    pendingBrowserUpdateCount: str
    recentlyEnrolledCount: str

@typing.type_check_only
class GoogleChromeManagementV1CountChromeCrashEventsResponse(
    typing.TypedDict, total=False
):
    crashEventCounts: _list[
        GoogleChromeManagementV1CountChromeCrashEventsResponseCrashEventCount
    ]

@typing.type_check_only
class GoogleChromeManagementV1CountChromeCrashEventsResponseCrashEventCount(
    typing.TypedDict, total=False
):
    browserVersion: str
    count: str
    date: GoogleTypeDate

@typing.type_check_only
class GoogleChromeManagementV1CountChromeDevicesReachingAutoExpirationDateResponse(
    typing.TypedDict, total=False
):
    deviceAueCountReports: _list[GoogleChromeManagementV1DeviceAueCountReport]

@typing.type_check_only
class GoogleChromeManagementV1CountChromeDevicesThatNeedAttentionResponse(
    typing.TypedDict, total=False
):
    noRecentPolicySyncCount: str
    noRecentUserActivityCount: str
    osVersionNotCompliantCount: str
    pendingUpdate: str
    unsupportedPolicyCount: str

@typing.type_check_only
class GoogleChromeManagementV1CountChromeHardwareFleetDevicesResponse(
    typing.TypedDict, total=False
):
    cpuReports: _list[GoogleChromeManagementV1DeviceHardwareCountReport]
    memoryReports: _list[GoogleChromeManagementV1DeviceHardwareCountReport]
    modelReports: _list[GoogleChromeManagementV1DeviceHardwareCountReport]
    storageReports: _list[GoogleChromeManagementV1DeviceHardwareCountReport]

@typing.type_check_only
class GoogleChromeManagementV1CountChromeProfileVersionsResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    profileBrowserVersions: _list[GoogleChromeManagementV1BrowserVersion]
    totalSize: int

@typing.type_check_only
class GoogleChromeManagementV1CountChromeVersionsResponse(
    typing.TypedDict, total=False
):
    browserVersions: _list[GoogleChromeManagementV1BrowserVersion]
    nextPageToken: str
    totalSize: int

@typing.type_check_only
class GoogleChromeManagementV1CountDevicesPerBootTypeResponse(
    typing.TypedDict, total=False
):
    devBootTypeCount: str
    unreportedBootTypeCount: str
    verifiedBootTypeCount: str

@typing.type_check_only
class GoogleChromeManagementV1CountDevicesPerReleaseChannelResponse(
    typing.TypedDict, total=False
):
    betaChannelCount: str
    canaryChannelCount: str
    devChannelCount: str
    ltcChannelCount: str
    ltsChannelCount: str
    stableChannelCount: str
    unreportedChannelCount: str
    unsupportedChannelCount: str

@typing.type_check_only
class GoogleChromeManagementV1CountInstalledAppsResponse(typing.TypedDict, total=False):
    installedApps: _list[GoogleChromeManagementV1InstalledApp]
    nextPageToken: str
    totalSize: int

@typing.type_check_only
class GoogleChromeManagementV1CountPrintJobsByPrinterResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    printerReports: _list[GoogleChromeManagementV1PrinterReport]
    totalSize: str

@typing.type_check_only
class GoogleChromeManagementV1CountPrintJobsByUserResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    totalSize: str
    userPrintReports: _list[GoogleChromeManagementV1UserPrintReport]

@typing.type_check_only
class GoogleChromeManagementV1CpuInfo(typing.TypedDict, total=False):
    architecture: typing.Literal["ARCHITECTURE_UNSPECIFIED", "X64"]
    keylockerConfigured: bool
    keylockerSupported: bool
    maxClockSpeed: int
    model: str

@typing.type_check_only
class GoogleChromeManagementV1CpuStatusReport(typing.TypedDict, total=False):
    cpuTemperatureInfo: _list[GoogleChromeManagementV1CpuTemperatureInfo]
    cpuUtilizationPct: int
    reportTime: str
    sampleFrequency: str

@typing.type_check_only
class GoogleChromeManagementV1CpuTemperatureInfo(typing.TypedDict, total=False):
    label: str
    temperatureCelsius: int

@typing.type_check_only
class GoogleChromeManagementV1Device(typing.TypedDict, total=False):
    deviceId: str
    machine: str

@typing.type_check_only
class GoogleChromeManagementV1DeviceActivityReport(typing.TypedDict, total=False):
    deviceActivityState: typing.Literal[
        "DEVICE_ACTIVITY_STATE_UNSPECIFIED", "ACTIVE", "IDLE", "LOCKED"
    ]
    reportTime: str

@typing.type_check_only
class GoogleChromeManagementV1DeviceAueCountReport(typing.TypedDict, total=False):
    aueMonth: typing.Literal[
        "MONTH_UNSPECIFIED",
        "JANUARY",
        "FEBRUARY",
        "MARCH",
        "APRIL",
        "MAY",
        "JUNE",
        "JULY",
        "AUGUST",
        "SEPTEMBER",
        "OCTOBER",
        "NOVEMBER",
        "DECEMBER",
    ]
    aueYear: str
    count: str
    expired: bool
    model: str

@typing.type_check_only
class GoogleChromeManagementV1DeviceHardwareCountReport(typing.TypedDict, total=False):
    bucket: str
    count: str

@typing.type_check_only
class GoogleChromeManagementV1DeviceRequestingExtensionDetails(
    typing.TypedDict, total=False
):
    deviceName: str
    justification: str

@typing.type_check_only
class GoogleChromeManagementV1DiskInfo(typing.TypedDict, total=False):
    bytesReadThisSession: str
    bytesWrittenThisSession: str
    discardTimeThisSession: str
    health: str
    ioTimeThisSession: str
    manufacturer: str
    model: str
    readTimeThisSession: str
    serialNumber: str
    sizeBytes: str
    type: str
    volumeIds: _list[str]
    writeTimeThisSession: str

@typing.type_check_only
class GoogleChromeManagementV1DisplayDevice(typing.TypedDict, total=False):
    displayHeightMm: int
    displayName: str
    displayWidthMm: int
    edidVersion: str
    internal: bool
    manufactureYear: int
    manufacturerId: str
    modelId: int
    serialNumber: int

@typing.type_check_only
class GoogleChromeManagementV1DisplayInfo(typing.TypedDict, total=False):
    deviceId: str
    displayName: str
    edidVersion: str
    isInternal: bool
    refreshRate: int
    resolutionHeight: int
    resolutionWidth: int
    serialNumber: int

@typing.type_check_only
class GoogleChromeManagementV1EnumeratePrintJobsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    printJobs: _list[GoogleChromeManagementV1PrintJob]
    totalSize: str

@typing.type_check_only
class GoogleChromeManagementV1FetchDevicesRequestingExtensionResponse(
    typing.TypedDict, total=False
):
    deviceDetails: _list[GoogleChromeManagementV1DeviceRequestingExtensionDetails]
    nextPageToken: str
    totalSize: int

@typing.type_check_only
class GoogleChromeManagementV1FetchUsersRequestingExtensionResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    totalSize: int
    userDetails: _list[GoogleChromeManagementV1UserRequestingExtensionDetails]

@typing.type_check_only
class GoogleChromeManagementV1FindInstalledAppDevicesResponse(
    typing.TypedDict, total=False
):
    devices: _list[GoogleChromeManagementV1Device]
    nextPageToken: str
    totalSize: int

@typing.type_check_only
class GoogleChromeManagementV1FindInstalledAppProfilesResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    profiles: _list[GoogleChromeManagementV1ProfileAppInstallInstance]
    totalSize: int

@typing.type_check_only
class GoogleChromeManagementV1FindSaasUsageBrowsersResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    saasUsageBrowsers: _list[GoogleChromeManagementV1SaasUsageBrowser]
    totalSize: str

@typing.type_check_only
class GoogleChromeManagementV1FindSaasUsageProfilesResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    profileReports: _list[GoogleChromeManagementV1SaasUsageProfileReport]
    totalSize: str

@typing.type_check_only
class GoogleChromeManagementV1FindSaasUsageReportsResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    saasReports: _list[GoogleChromeManagementV1SaasUsageReport]
    totalSize: str

@typing.type_check_only
class GoogleChromeManagementV1GraphicsAdapterInfo(typing.TypedDict, total=False):
    adapter: str
    deviceId: str
    driverVersion: str

@typing.type_check_only
class GoogleChromeManagementV1GraphicsInfo(typing.TypedDict, total=False):
    adapterInfo: GoogleChromeManagementV1GraphicsAdapterInfo
    displayDevices: _list[GoogleChromeManagementV1DisplayDevice]
    eprivacySupported: bool
    touchScreenInfo: GoogleChromeManagementV1TouchScreenInfo

@typing.type_check_only
class GoogleChromeManagementV1GraphicsStatusReport(typing.TypedDict, total=False):
    displays: _list[GoogleChromeManagementV1DisplayInfo]
    reportTime: str

@typing.type_check_only
class GoogleChromeManagementV1HeartbeatStatusReport(typing.TypedDict, total=False):
    reportTime: str
    state: typing.Literal[
        "STATE_UNSPECIFIED", "UNKNOWN", "ONLINE", "OFFLINE", "DEVICE_OUTDATED"
    ]

@typing.type_check_only
class GoogleChromeManagementV1HttpsLatencyRoutineData(typing.TypedDict, total=False):
    latency: str
    problem: typing.Literal[
        "HTTPS_LATENCY_PROBLEM_UNSPECIFIED",
        "FAILED_DNS_RESOLUTIONS",
        "FAILED_HTTPS_REQUESTS",
        "HIGH_LATENCY",
        "VERY_HIGH_LATENCY",
    ]

@typing.type_check_only
class GoogleChromeManagementV1InstalledApp(typing.TypedDict, total=False):
    appId: str
    appInstallType: typing.Literal[
        "APP_INSTALL_TYPE_UNSPECIFIED",
        "MULTIPLE",
        "NORMAL",
        "ADMIN",
        "DEVELOPMENT",
        "SIDELOAD",
        "OTHER",
    ]
    appSource: typing.Literal["APP_SOURCE_UNSPECIFIED", "CHROME_WEBSTORE", "PLAY_STORE"]
    appType: typing.Literal[
        "APP_TYPE_UNSPECIFIED", "EXTENSION", "APP", "THEME", "HOSTED_APP", "ANDROID_APP"
    ]
    browserDeviceCount: str
    description: str
    disabled: bool
    displayName: str
    homepageUri: str
    osUserCount: str
    permissions: _list[str]
    profileCount: str
    riskAssessment: GoogleChromeManagementV1RiskAssessmentData

@typing.type_check_only
class GoogleChromeManagementV1KioskAppStatusReport(typing.TypedDict, total=False):
    appId: str
    appVersion: str
    reportTime: str

@typing.type_check_only
class GoogleChromeManagementV1ListTelemetryDevicesResponse(
    typing.TypedDict, total=False
):
    devices: _list[GoogleChromeManagementV1TelemetryDevice]
    nextPageToken: str

@typing.type_check_only
class GoogleChromeManagementV1ListTelemetryEventsResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    telemetryEvents: _list[GoogleChromeManagementV1TelemetryEvent]

@typing.type_check_only
class GoogleChromeManagementV1ListTelemetryNotificationConfigsResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    telemetryNotificationConfigs: _list[
        GoogleChromeManagementV1TelemetryNotificationConfig
    ]

@typing.type_check_only
class GoogleChromeManagementV1ListTelemetryUsersResponse(typing.TypedDict, total=False):
    nextPageToken: str
    telemetryUsers: _list[GoogleChromeManagementV1TelemetryUser]

@typing.type_check_only
class GoogleChromeManagementV1MemoryInfo(typing.TypedDict, total=False):
    availableRamBytes: str
    totalMemoryEncryption: GoogleChromeManagementV1TotalMemoryEncryptionInfo
    totalRamBytes: str

@typing.type_check_only
class GoogleChromeManagementV1MemoryStatusReport(typing.TypedDict, total=False):
    pageFaults: int
    reportTime: str
    sampleFrequency: str
    systemRamFreeBytes: str

@typing.type_check_only
class GoogleChromeManagementV1NetworkBandwidthReport(typing.TypedDict, total=False):
    downloadSpeedKbps: str
    reportTime: str

@typing.type_check_only
class GoogleChromeManagementV1NetworkDevice(typing.TypedDict, total=False):
    iccid: str
    imei: str
    macAddress: str
    mdn: str
    meid: str
    type: typing.Literal[
        "NETWORK_DEVICE_TYPE_UNSPECIFIED",
        "CELLULAR_DEVICE",
        "ETHERNET_DEVICE",
        "WIFI_DEVICE",
    ]

@typing.type_check_only
class GoogleChromeManagementV1NetworkDiagnosticsReport(typing.TypedDict, total=False):
    httpsLatencyData: GoogleChromeManagementV1HttpsLatencyRoutineData
    reportTime: str

@typing.type_check_only
class GoogleChromeManagementV1NetworkInfo(typing.TypedDict, total=False):
    networkDevices: _list[GoogleChromeManagementV1NetworkDevice]

@typing.type_check_only
class GoogleChromeManagementV1NetworkStatusReport(typing.TypedDict, total=False):
    connectionState: typing.Literal[
        "NETWORK_CONNECTION_STATE_UNSPECIFIED",
        "ONLINE",
        "CONNECTED",
        "PORTAL",
        "CONNECTING",
        "NOT_CONNECTED",
    ]
    connectionType: typing.Literal[
        "NETWORK_TYPE_UNSPECIFIED", "CELLULAR", "ETHERNET", "TETHER", "VPN", "WIFI"
    ]
    encryptionOn: bool
    gatewayIpAddress: str
    gatewayIpv6Address: str
    guid: str
    ipv6Address: _list[str]
    lanIpAddress: str
    linkDownSpeedKbps: str
    metered: bool
    receivingBitRateMbps: str
    reportTime: str
    sampleFrequency: str
    signalStrengthDbm: int
    transmissionBitRateMbps: str
    transmissionPowerDbm: int
    wifiLinkQuality: str
    wifiPowerManagementEnabled: bool

@typing.type_check_only
class GoogleChromeManagementV1OsUpdateStatus(typing.TypedDict, total=False):
    lastRebootTime: str
    lastUpdateCheckTime: str
    lastUpdateTime: str
    newPlatformVersion: str
    newRequestedPlatformVersion: str
    updateState: typing.Literal[
        "UPDATE_STATE_UNSPECIFIED",
        "OS_IMAGE_DOWNLOAD_NOT_STARTED",
        "OS_IMAGE_DOWNLOAD_IN_PROGRESS",
        "OS_UPDATE_NEED_REBOOT",
    ]

@typing.type_check_only
class GoogleChromeManagementV1PeripheralsReport(typing.TypedDict, total=False):
    reportTime: str
    usbPeripheralReport: _list[GoogleChromeManagementV1UsbPeripheralReport]

@typing.type_check_only
class GoogleChromeManagementV1PrintJob(typing.TypedDict, total=False):
    colorMode: typing.Literal["COLOR_MODE_UNSPECIFIED", "BLACK_AND_WHITE", "COLOR"]
    completeTime: str
    copyCount: int
    createTime: str
    documentPageCount: int
    duplexMode: typing.Literal[
        "DUPLEX_MODE_UNSPECIFIED",
        "ONE_SIDED",
        "TWO_SIDED_LONG_EDGE",
        "TWO_SIDED_SHORT_EDGE",
    ]
    id: str
    printer: str
    printerId: str
    state: typing.Literal["STATE_UNSPECIFIED", "PRINTED", "CANCELLED", "FAILED"]
    title: str
    userEmail: str
    userId: str

@typing.type_check_only
class GoogleChromeManagementV1PrinterReport(typing.TypedDict, total=False):
    deviceCount: str
    jobCount: str
    printer: str
    printerId: str
    printerModel: str
    userCount: str

@typing.type_check_only
class GoogleChromeManagementV1ProfileAppInstallInstance(typing.TypedDict, total=False):
    email: str
    profileId: str
    profileOrgUnitId: str
    profilePermanentId: str

@typing.type_check_only
class GoogleChromeManagementV1RiskAssessment(typing.TypedDict, total=False):
    assessment: str
    detailsUrl: str
    version: str

@typing.type_check_only
class GoogleChromeManagementV1RiskAssessmentData(typing.TypedDict, total=False):
    entries: _list[GoogleChromeManagementV1RiskAssessmentEntry]
    overallRiskLevel: typing.Literal[
        "RISK_LEVEL_UNSPECIFIED",
        "RISK_LEVEL_LOW",
        "RISK_LEVEL_MEDIUM",
        "RISK_LEVEL_HIGH",
    ]

@typing.type_check_only
class GoogleChromeManagementV1RiskAssessmentEntry(typing.TypedDict, total=False):
    provider: typing.Literal[
        "RISK_ASSESSMENT_PROVIDER_UNSPECIFIED",
        "RISK_ASSESSMENT_PROVIDER_CRXCAVATOR",
        "RISK_ASSESSMENT_PROVIDER_SPIN_AI",
        "RISK_ASSESSMENT_PROVIDER_LAYERX",
        "RISK_ASSESSMENT_PROVIDER_SPIN_AI_V2",
    ]
    riskAssessment: GoogleChromeManagementV1RiskAssessment
    riskLevel: typing.Literal[
        "RISK_LEVEL_UNSPECIFIED",
        "RISK_LEVEL_LOW",
        "RISK_LEVEL_MEDIUM",
        "RISK_LEVEL_HIGH",
    ]

@typing.type_check_only
class GoogleChromeManagementV1RuntimeCountersReport(typing.TypedDict, total=False):
    enterHibernationCount: str
    enterPoweroffCount: str
    enterSleepCount: str
    reportTime: str
    uptimeRuntimeDuration: str

@typing.type_check_only
class GoogleChromeManagementV1SaasUsageBrowser(typing.TypedDict, total=False):
    devicePermanentId: str
    firstNavigationTime: str
    lastNavigationTime: str
    machine: str
    orgUnitId: str
    osPlatform: typing.Literal[
        "DEVICE_SYSTEM_UNSPECIFIED",
        "SYSTEM_OTHER",
        "SYSTEM_ANDROID",
        "SYSTEM_IOS",
        "SYSTEM_CROS",
        "SYSTEM_WINDOWS",
        "SYSTEM_MAC",
        "SYSTEM_LINUX",
    ]
    osVersion: str

@typing.type_check_only
class GoogleChromeManagementV1SaasUsageProfileReport(typing.TypedDict, total=False):
    email: str
    firstNavigationTime: str
    lastNavigationTime: str
    orgUnitId: str
    osPlatform: typing.Literal[
        "DEVICE_SYSTEM_UNSPECIFIED",
        "SYSTEM_OTHER",
        "SYSTEM_ANDROID",
        "SYSTEM_IOS",
        "SYSTEM_CROS",
        "SYSTEM_WINDOWS",
        "SYSTEM_MAC",
        "SYSTEM_LINUX",
    ]
    osVersion: str
    profilePermanentId: str

@typing.type_check_only
class GoogleChromeManagementV1SaasUsageReport(typing.TypedDict, total=False):
    app: str
    category: str
    contentTransferDetails: (
        GoogleChromeManagementV1SaasUsageReportContentTransferDetails
    )
    distinctBrowsersCount: str
    distinctUsersCount: str
    domains: _list[str]
    encryptionProtocols: _list[str]
    firstNavigationTime: str
    foundedYear: int
    headquarters: str
    lastNavigationTime: str
    orgUnitId: str
    organization: str
    primaryDomain: str
    visitsCount: str

@typing.type_check_only
class GoogleChromeManagementV1SaasUsageReportContentTransferDetails(
    typing.TypedDict, total=False
):
    contentTransferCount: str

@typing.type_check_only
class GoogleChromeManagementV1StorageInfo(typing.TypedDict, total=False):
    availableDiskBytes: str
    totalDiskBytes: str
    volume: _list[GoogleChromeManagementV1StorageInfoDiskVolume]

@typing.type_check_only
class GoogleChromeManagementV1StorageInfoDiskVolume(typing.TypedDict, total=False):
    storageFreeBytes: str
    storageTotalBytes: str
    volumeId: str

@typing.type_check_only
class GoogleChromeManagementV1StorageStatusReport(typing.TypedDict, total=False):
    disk: _list[GoogleChromeManagementV1DiskInfo]
    reportTime: str

@typing.type_check_only
class GoogleChromeManagementV1TelemetryAppInstallEvent(typing.TypedDict, total=False):
    appId: str
    appInstallReason: typing.Literal[
        "APPLICATION_INSTALL_REASON_UNSPECIFIED",
        "APPLICATION_INSTALL_REASON_SYSTEM",
        "APPLICATION_INSTALL_REASON_POLICY",
        "APPLICATION_INSTALL_REASON_OEM",
        "APPLICATION_INSTALL_REASON_DEFAULT",
        "APPLICATION_INSTALL_REASON_SYNC",
        "APPLICATION_INSTALL_REASON_USER",
        "APPLICATION_INSTALL_REASON_SUB_APP",
        "APPLICATION_INSTALL_REASON_KIOSK",
        "APPLICATION_INSTALL_REASON_COMMAND_LINE",
    ]
    appInstallSource: typing.Literal[
        "APPLICATION_INSTALL_SOURCE_UNSPECIFIED",
        "APPLICATION_INSTALL_SOURCE_SYSTEM",
        "APPLICATION_INSTALL_SOURCE_SYNC",
        "APPLICATION_INSTALL_SOURCE_PLAY_STORE",
        "APPLICATION_INSTALL_SOURCE_CHROME_WEB_STORE",
        "APPLICATION_INSTALL_SOURCE_BROWSER",
    ]
    appInstallTime: typing.Literal[
        "APPLICATION_INSTALL_TIME_UNSPECIFIED",
        "APPLICATION_INSTALL_TIME_INIT",
        "APPLICATION_INSTALL_TIME_RUNNING",
    ]
    appType: typing.Literal[
        "TELEMETRY_APPLICATION_TYPE_UNSPECIFIED",
        "APPLICATION_TYPE_ARC",
        "APPLICATION_TYPE_BUILT_IN",
        "APPLICATION_TYPE_CROSTINI",
        "APPLICATION_TYPE_CHROME_APP",
        "APPLICATION_TYPE_WEB",
        "APPLICATION_TYPE_MAC_OS",
        "APPLICATION_TYPE_PLUGIN_VM",
        "APPLICATION_TYPE_STANDALONE_BROWSER",
        "APPLICATION_TYPE_REMOTE",
        "APPLICATION_TYPE_BOREALIS",
        "APPLICATION_TYPE_SYSTEM_WEB",
        "APPLICATION_TYPE_STANDALONE_BROWSER_CHROME_APP",
        "APPLICATION_TYPE_EXTENSION",
        "APPLICATION_TYPE_STANDALONE_BROWSER_EXTENSION",
        "APPLICATION_TYPE_BRUSCHETTA",
    ]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryAppLaunchEvent(typing.TypedDict, total=False):
    appId: str
    appLaunchSource: typing.Literal[
        "APPLICATION_LAUNCH_SOURCE_UNSPECIFIED",
        "APPLICATION_LAUNCH_SOURCE_APP_LIST_GRID",
        "APPLICATION_LAUNCH_SOURCE_APP_LIST_GRID_CONTEXT_MENU",
        "APPLICATION_LAUNCH_SOURCE_APP_LIST_QUERY",
        "APPLICATION_LAUNCH_SOURCE_APP_LIST_QUERY_CONTEXT_MENU",
        "APPLICATION_LAUNCH_SOURCE_APP_LIST_RECOMMENDATION",
        "APPLICATION_LAUNCH_SOURCE_PARENTAL_CONTROLS",
        "APPLICATION_LAUNCH_SOURCE_SHELF",
        "APPLICATION_LAUNCH_SOURCE_FILE_MANAGER",
        "APPLICATION_LAUNCH_SOURCE_LINK",
        "APPLICATION_LAUNCH_SOURCE_OMNIBOX",
        "APPLICATION_LAUNCH_SOURCE_CHROME_INTERNAL",
        "APPLICATION_LAUNCH_SOURCE_KEYBOARD",
        "APPLICATION_LAUNCH_SOURCE_OTHER_APP",
        "APPLICATION_LAUNCH_SOURCE_MENU",
        "APPLICATION_LAUNCH_SOURCE_INSTALLED_NOTIFICATION",
        "APPLICATION_LAUNCH_SOURCE_TEST",
        "APPLICATION_LAUNCH_SOURCE_ARC",
        "APPLICATION_LAUNCH_SOURCE_SHARESHEET",
        "APPLICATION_LAUNCH_SOURCE_RELEASE_NOTES_NOTIFICATION",
        "APPLICATION_LAUNCH_SOURCE_FULL_RESTORE",
        "APPLICATION_LAUNCH_SOURCE_SMART_TEXT_CONTEXT_MENU",
        "APPLICATION_LAUNCH_SOURCE_DISCOVER_TAB_NOTIFICATION",
        "APPLICATION_LAUNCH_SOURCE_MANAGEMENT_API",
        "APPLICATION_LAUNCH_SOURCE_KIOSK",
        "APPLICATION_LAUNCH_SOURCE_COMMAND_LINE",
        "APPLICATION_LAUNCH_SOURCE_BACKGROUND_MODE",
        "APPLICATION_LAUNCH_SOURCE_NEW_TAB_PAGE",
        "APPLICATION_LAUNCH_SOURCE_INTENT_URL",
        "APPLICATION_LAUNCH_SOURCE_OS_LOGIN",
        "APPLICATION_LAUNCH_SOURCE_PROTOCOL_HANDLER",
        "APPLICATION_LAUNCH_SOURCE_URL_HANDLER",
        "APPLICATION_LAUNCH_SOURCE_LOCK_SCREEN",
        "APPLICATION_LAUNCH_SOURCE_APP_HOME_PAGE",
        "APPLICATION_LAUNCH_SOURCE_REPARENTING",
        "APPLICATION_LAUNCH_SOURCE_PROFILE_MENU",
        "APPLICATION_LAUNCH_SOURCE_SYSTEM_TRAY_CALENDAR",
        "APPLICATION_LAUNCH_SOURCE_INSTALLER",
        "APPLICATION_LAUNCH_SOURCE_FIRST_RUN",
        "APPLICATION_LAUNCH_SOURCE_WELCOME_TOUR",
        "APPLICATION_LAUNCH_SOURCE_FOCUS_MODE",
        "APPLICATION_LAUNCH_SOURCE_SPARKY",
        "APPLICATION_LAUNCH_SOURCE_NAVIGATION_CAPTURING",
        "APPLICATION_LAUNCH_SOURCE_WEB_INSTALL_API",
    ]
    appType: typing.Literal[
        "TELEMETRY_APPLICATION_TYPE_UNSPECIFIED",
        "APPLICATION_TYPE_ARC",
        "APPLICATION_TYPE_BUILT_IN",
        "APPLICATION_TYPE_CROSTINI",
        "APPLICATION_TYPE_CHROME_APP",
        "APPLICATION_TYPE_WEB",
        "APPLICATION_TYPE_MAC_OS",
        "APPLICATION_TYPE_PLUGIN_VM",
        "APPLICATION_TYPE_STANDALONE_BROWSER",
        "APPLICATION_TYPE_REMOTE",
        "APPLICATION_TYPE_BOREALIS",
        "APPLICATION_TYPE_SYSTEM_WEB",
        "APPLICATION_TYPE_STANDALONE_BROWSER_CHROME_APP",
        "APPLICATION_TYPE_EXTENSION",
        "APPLICATION_TYPE_STANDALONE_BROWSER_EXTENSION",
        "APPLICATION_TYPE_BRUSCHETTA",
    ]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryAppUninstallEvent(typing.TypedDict, total=False):
    appId: str
    appType: typing.Literal[
        "TELEMETRY_APPLICATION_TYPE_UNSPECIFIED",
        "APPLICATION_TYPE_ARC",
        "APPLICATION_TYPE_BUILT_IN",
        "APPLICATION_TYPE_CROSTINI",
        "APPLICATION_TYPE_CHROME_APP",
        "APPLICATION_TYPE_WEB",
        "APPLICATION_TYPE_MAC_OS",
        "APPLICATION_TYPE_PLUGIN_VM",
        "APPLICATION_TYPE_STANDALONE_BROWSER",
        "APPLICATION_TYPE_REMOTE",
        "APPLICATION_TYPE_BOREALIS",
        "APPLICATION_TYPE_SYSTEM_WEB",
        "APPLICATION_TYPE_STANDALONE_BROWSER_CHROME_APP",
        "APPLICATION_TYPE_EXTENSION",
        "APPLICATION_TYPE_STANDALONE_BROWSER_EXTENSION",
        "APPLICATION_TYPE_BRUSCHETTA",
    ]
    appUninstallSource: typing.Literal[
        "APPLICATION_UNINSTALL_SOURCE_UNSPECIFIED",
        "APPLICATION_UNINSTALL_SOURCE_APP_LIST",
        "APPLICATION_UNINSTALL_SOURCE_APP_MANAGEMENT",
        "APPLICATION_UNINSTALL_SOURCE_SHELF",
        "APPLICATION_UNINSTALL_SOURCE_MIGRATION",
    ]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryAudioSevereUnderrunEvent(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleChromeManagementV1TelemetryDevice(typing.TypedDict, total=False):
    appReport: _list[GoogleChromeManagementV1AppReport]
    audioStatusReport: _list[GoogleChromeManagementV1AudioStatusReport]
    batteryInfo: _list[GoogleChromeManagementV1BatteryInfo]
    batteryStatusReport: _list[GoogleChromeManagementV1BatteryStatusReport]
    bootPerformanceReport: _list[GoogleChromeManagementV1BootPerformanceReport]
    cpuInfo: _list[GoogleChromeManagementV1CpuInfo]
    cpuStatusReport: _list[GoogleChromeManagementV1CpuStatusReport]
    customer: str
    deviceId: str
    graphicsInfo: GoogleChromeManagementV1GraphicsInfo
    graphicsStatusReport: _list[GoogleChromeManagementV1GraphicsStatusReport]
    heartbeatStatusReport: _list[GoogleChromeManagementV1HeartbeatStatusReport]
    kioskAppStatusReport: _list[GoogleChromeManagementV1KioskAppStatusReport]
    memoryInfo: GoogleChromeManagementV1MemoryInfo
    memoryStatusReport: _list[GoogleChromeManagementV1MemoryStatusReport]
    name: str
    networkBandwidthReport: _list[GoogleChromeManagementV1NetworkBandwidthReport]
    networkDiagnosticsReport: _list[GoogleChromeManagementV1NetworkDiagnosticsReport]
    networkInfo: GoogleChromeManagementV1NetworkInfo
    networkStatusReport: _list[GoogleChromeManagementV1NetworkStatusReport]
    orgUnitId: str
    osUpdateStatus: _list[GoogleChromeManagementV1OsUpdateStatus]
    peripheralsReport: _list[GoogleChromeManagementV1PeripheralsReport]
    runtimeCountersReport: _list[GoogleChromeManagementV1RuntimeCountersReport]
    serialNumber: str
    storageInfo: GoogleChromeManagementV1StorageInfo
    storageStatusReport: _list[GoogleChromeManagementV1StorageStatusReport]
    thunderboltInfo: _list[GoogleChromeManagementV1ThunderboltInfo]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryDeviceInfo(typing.TypedDict, total=False):
    deviceId: str
    orgUnitId: str

@typing.type_check_only
class GoogleChromeManagementV1TelemetryEvent(typing.TypedDict, total=False):
    appInstallEvent: GoogleChromeManagementV1TelemetryAppInstallEvent
    appLaunchEvent: GoogleChromeManagementV1TelemetryAppLaunchEvent
    appUninstallEvent: GoogleChromeManagementV1TelemetryAppUninstallEvent
    audioSevereUnderrunEvent: GoogleChromeManagementV1TelemetryAudioSevereUnderrunEvent
    device: GoogleChromeManagementV1TelemetryDeviceInfo
    eventType: typing.Literal[
        "EVENT_TYPE_UNSPECIFIED",
        "AUDIO_SEVERE_UNDERRUN",
        "NETWORK_STATE_CHANGE",
        "USB_ADDED",
        "USB_REMOVED",
        "NETWORK_HTTPS_LATENCY_CHANGE",
        "WIFI_SIGNAL_STRENGTH_LOW",
        "WIFI_SIGNAL_STRENGTH_RECOVERED",
        "VPN_CONNECTION_STATE_CHANGE",
        "APP_INSTALLED",
        "APP_UNINSTALLED",
        "APP_LAUNCHED",
        "OS_CRASH",
        "EXTERNAL_DISPLAY_CONNECTED",
        "EXTERNAL_DISPLAY_DISCONNECTED",
    ]
    externalDisplaysEvent: GoogleChromeManagementV1TelemetryExternalDisplayEvent
    httpsLatencyChangeEvent: GoogleChromeManagementV1TelemetryHttpsLatencyChangeEvent
    name: str
    networkStateChangeEvent: (
        GoogleChromeManagementV1TelemetryNetworkConnectionStateChangeEvent
    )
    osCrashEvent: GoogleChromeManagementV1TelemetryOsCrashEvent
    reportTime: str
    usbPeripheralsEvent: GoogleChromeManagementV1TelemetryUsbPeripheralsEvent
    user: GoogleChromeManagementV1TelemetryUserInfo
    vpnConnectionStateChangeEvent: (
        GoogleChromeManagementV1TelemetryNetworkConnectionStateChangeEvent
    )
    wifiSignalStrengthEvent: GoogleChromeManagementV1TelemetryNetworkSignalStrengthEvent

@typing.type_check_only
class GoogleChromeManagementV1TelemetryEventNotificationFilter(
    typing.TypedDict, total=False
):
    eventTypes: _list[
        typing.Literal[
            "EVENT_TYPE_UNSPECIFIED",
            "AUDIO_SEVERE_UNDERRUN",
            "NETWORK_STATE_CHANGE",
            "USB_ADDED",
            "USB_REMOVED",
            "NETWORK_HTTPS_LATENCY_CHANGE",
            "WIFI_SIGNAL_STRENGTH_LOW",
            "WIFI_SIGNAL_STRENGTH_RECOVERED",
            "VPN_CONNECTION_STATE_CHANGE",
            "APP_INSTALLED",
            "APP_UNINSTALLED",
            "APP_LAUNCHED",
            "OS_CRASH",
            "EXTERNAL_DISPLAY_CONNECTED",
            "EXTERNAL_DISPLAY_DISCONNECTED",
        ]
    ]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryExternalDisplayData(
    typing.TypedDict, total=False
):
    displayName: str
    edidVersion: str
    refreshRate: str
    resolutionHorizontal: int
    resolutionVertical: int
    serialNumber: int

@typing.type_check_only
class GoogleChromeManagementV1TelemetryExternalDisplayEvent(
    typing.TypedDict, total=False
):
    externalDisplayData: _list[GoogleChromeManagementV1TelemetryExternalDisplayData]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryHttpsLatencyChangeEvent(
    typing.TypedDict, total=False
):
    httpsLatencyRoutineData: GoogleChromeManagementV1HttpsLatencyRoutineData
    httpsLatencyState: typing.Literal[
        "HTTPS_LATENCY_STATE_UNSPECIFIED", "RECOVERY", "PROBLEM"
    ]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryNetworkConnectionStateChangeEvent(
    typing.TypedDict, total=False
):
    connectionState: typing.Literal[
        "NETWORK_CONNECTION_STATE_UNSPECIFIED",
        "ONLINE",
        "CONNECTED",
        "PORTAL",
        "CONNECTING",
        "NOT_CONNECTED",
    ]
    guid: str

@typing.type_check_only
class GoogleChromeManagementV1TelemetryNetworkSignalStrengthEvent(
    typing.TypedDict, total=False
):
    guid: str
    signalStrengthDbm: int

@typing.type_check_only
class GoogleChromeManagementV1TelemetryNotificationConfig(
    typing.TypedDict, total=False
):
    customer: str
    filter: GoogleChromeManagementV1TelemetryNotificationFilter
    googleCloudPubsubTopic: str
    name: str

@typing.type_check_only
class GoogleChromeManagementV1TelemetryNotificationFilter(
    typing.TypedDict, total=False
):
    deviceId: str
    deviceOrgUnitId: str
    telemetryEventNotificationFilter: (
        GoogleChromeManagementV1TelemetryEventNotificationFilter
    )
    userEmail: str
    userOrgUnitId: str

@typing.type_check_only
class GoogleChromeManagementV1TelemetryOsCrashEvent(typing.TypedDict, total=False):
    crashId: str
    crashType: typing.Literal[
        "CRASH_TYPE_UNSPECIFIED", "CRASH_TYPE_KERNEL", "CRASH_TYPE_EMBEDDED_CONTROLLER"
    ]
    sessionType: typing.Literal[
        "SESSION_TYPE_UNSPECIFIED",
        "SESSION_TYPE_SIGNED_IN_USER",
        "SESSION_TYPE_KIOSK",
        "SESSION_TYPE_MANAGED_GUEST",
        "SESSION_TYPE_ACTIVE_DIRECTORY",
    ]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryUsbPeripheralsEvent(
    typing.TypedDict, total=False
):
    usbPeripheralReport: _list[GoogleChromeManagementV1UsbPeripheralReport]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryUser(typing.TypedDict, total=False):
    customer: str
    name: str
    orgUnitId: str
    userDevice: _list[GoogleChromeManagementV1TelemetryUserDevice]
    userEmail: str
    userId: str

@typing.type_check_only
class GoogleChromeManagementV1TelemetryUserDevice(typing.TypedDict, total=False):
    appReport: _list[GoogleChromeManagementV1AppReport]
    audioStatusReport: _list[GoogleChromeManagementV1AudioStatusReport]
    deviceActivityReport: _list[GoogleChromeManagementV1DeviceActivityReport]
    deviceId: str
    networkBandwidthReport: _list[GoogleChromeManagementV1NetworkBandwidthReport]
    peripheralsReport: _list[GoogleChromeManagementV1PeripheralsReport]

@typing.type_check_only
class GoogleChromeManagementV1TelemetryUserInfo(typing.TypedDict, total=False):
    email: str
    orgUnitId: str

@typing.type_check_only
class GoogleChromeManagementV1ThunderboltInfo(typing.TypedDict, total=False):
    securityLevel: typing.Literal[
        "THUNDERBOLT_SECURITY_LEVEL_UNSPECIFIED",
        "THUNDERBOLT_SECURITY_NONE_LEVEL",
        "THUNDERBOLT_SECURITY_USER_LEVEL",
        "THUNDERBOLT_SECURITY_SECURE_LEVEL",
        "THUNDERBOLT_SECURITY_DP_ONLY_LEVEL",
        "THUNDERBOLT_SECURITY_USB_ONLY_LEVEL",
        "THUNDERBOLT_SECURITY_NO_PCIE_LEVEL",
    ]

@typing.type_check_only
class GoogleChromeManagementV1TotalMemoryEncryptionInfo(typing.TypedDict, total=False):
    encryptionAlgorithm: typing.Literal[
        "MEMORY_ENCRYPTION_ALGORITHM_UNSPECIFIED",
        "MEMORY_ENCRYPTION_ALGORITHM_UNKNOWN",
        "MEMORY_ENCRYPTION_ALGORITHM_AES_XTS_128",
        "MEMORY_ENCRYPTION_ALGORITHM_AES_XTS_256",
    ]
    encryptionState: typing.Literal[
        "MEMORY_ENCRYPTION_STATE_UNSPECIFIED",
        "MEMORY_ENCRYPTION_STATE_UNKNOWN",
        "MEMORY_ENCRYPTION_STATE_DISABLED",
        "MEMORY_ENCRYPTION_STATE_TME",
        "MEMORY_ENCRYPTION_STATE_MKTME",
    ]
    keyLength: str
    maxKeys: str

@typing.type_check_only
class GoogleChromeManagementV1TouchScreenDevice(typing.TypedDict, total=False):
    displayName: str
    stylusCapable: bool
    touchPointCount: int

@typing.type_check_only
class GoogleChromeManagementV1TouchScreenInfo(typing.TypedDict, total=False):
    devices: _list[GoogleChromeManagementV1TouchScreenDevice]
    touchpadLibrary: str

@typing.type_check_only
class GoogleChromeManagementV1UsbPeripheralReport(typing.TypedDict, total=False):
    categories: _list[str]
    classId: int
    firmwareVersion: str
    name: str
    pid: int
    subclassId: int
    vendor: str
    vid: int

@typing.type_check_only
class GoogleChromeManagementV1UserPrintReport(typing.TypedDict, total=False):
    deviceCount: str
    jobCount: str
    printerCount: str
    userEmail: str
    userId: str

@typing.type_check_only
class GoogleChromeManagementV1UserRequestingExtensionDetails(
    typing.TypedDict, total=False
):
    email: str
    justification: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1AnnualSubscriptionInfo(
    typing.TypedDict, total=False
):
    counts: GoogleChromeManagementVersionsV1LicenseCounts
    subscriptionEndTime: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1AttestationCredential(
    typing.TypedDict, total=False
):
    keyRotationTime: str
    keyTrustLevel: typing.Literal[
        "KEY_TRUST_LEVEL_UNSPECIFIED", "CHROME_BROWSER_HW_KEY", "CHROME_BROWSER_OS_KEY"
    ]
    keyType: typing.Literal["KEY_TYPE_UNSPECIFIED", "RSA_KEY", "EC_KEY"]
    publicKey: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1Browser(typing.TypedDict, total=False):
    browserVersion: str
    channel: typing.Literal[
        "CHANNEL_UNSPECIFIED",
        "CHANNEL_STABLE",
        "CHANNEL_BETA",
        "CHANNEL_DEV",
        "CHANNEL_CANARY",
    ]
    executablePath: str
    lastPolicyFetchTime: str
    lastStatusReportTime: str
    pendingInstallVersion: str
    plugins: _list[GoogleChromeManagementVersionsV1Plugin]
    profiles: _list[GoogleChromeManagementVersionsV1Profile]

@typing.type_check_only
class GoogleChromeManagementVersionsV1BrowserUser(typing.TypedDict, total=False):
    lastStatusReportTime: str
    userName: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1CertificateProvisioningProcess(
    typing.TypedDict, total=False
):
    chromeOsDevice: GoogleChromeManagementVersionsV1ChromeOsDevice
    chromeOsUserSession: GoogleChromeManagementVersionsV1ChromeOsUserSession
    failureMessage: str
    genericCaConnection: GoogleChromeManagementVersionsV1GenericCaConnection
    genericProfile: GoogleChromeManagementVersionsV1GenericProfile
    issuedCertificate: str
    name: str
    provisioningProfileId: str
    scepCaConnection: GoogleChromeManagementVersionsV1ScepCaConnection
    scepProfile: GoogleChromeManagementVersionsV1ScepProfile
    signData: str
    signature: str
    signatureAlgorithm: typing.Literal[
        "SIGNATURE_ALGORITHM_UNSPECIFIED",
        "SIGNATURE_ALGORITHM_RSA_PKCS1_V1_5_SHA256",
        "SIGNATURE_ALGORITHM_ECDSA_SHA256",
    ]
    startTime: str
    subjectPublicKeyInfo: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1CheckEnablementStatusResponse(
    typing.TypedDict, total=False
):
    insightsState: typing.Literal[
        "INSIGHTS_ENABLEMENT_STATE_UNSPECIFIED", "INSIGHTS_ENABLED", "INSIGHTS_DISABLED"
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1ChromeBrowser(typing.TypedDict, total=False):
    annotatedAssetId: str
    annotatedLocation: str
    annotatedNotes: str
    annotatedUser: str
    attestationCredential: GoogleChromeManagementVersionsV1AttestationCredential
    browserPermanentId: str
    browserVersions: _list[str]
    browsers: _list[GoogleChromeManagementVersionsV1Browser]
    deviceIdentifiersHistory: GoogleChromeManagementVersionsV1DeviceIdentifiersHistory
    extensionCount: str
    lastActivityTime: str
    lastDeviceUser: str
    lastDeviceUsers: _list[GoogleChromeManagementVersionsV1BrowserUser]
    lastPolicyFetchTime: str
    lastRegistrationTime: str
    lastStatusReportTime: str
    machineExtensionPolicies: _list[GoogleChromeManagementVersionsV1ExtensionPolicy]
    machineName: str
    machinePolicies: _list[GoogleChromeManagementVersionsV1Policy]
    name: str
    omahaRecentFetchTime: str
    orgUnitId: str
    osArchitecture: str
    osPlatform: str
    osPlatformVersion: str
    osVersion: str
    policyCount: str
    serialNumber: str
    virtualDeviceId: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ChromeBrowserProfile(
    typing.TypedDict, total=False
):
    affiliationState: typing.Literal[
        "AFFILIATION_STATE_UNSPECIFIED",
        "UNAFFILIATED_GENERIC",
        "PROFILE_ONLY",
        "UNAFFILIATED_LOCAL_MACHINE",
        "UNAFFILIATED_CLOUD_MACHINE",
        "AFFILIATED_CLOUD_MANAGED",
    ]
    annotatedLocation: str
    annotatedUser: str
    attestationCredential: GoogleChromeManagementVersionsV1AttestationCredential
    browserChannel: str
    browserVersion: str
    deviceInfo: GoogleChromeManagementVersionsV1DeviceInfo
    displayName: str
    etag: str
    extensionCount: str
    firstEnrollmentTime: str
    identityProvider: typing.Literal[
        "IDENTITY_PROVIDER_UNSPECIFIED",
        "GOOGLE_IDENTITY_PROVIDER",
        "EXTERNAL_IDENTITY_PROVIDER",
    ]
    lastActivityTime: str
    lastPolicyFetchTime: str
    lastPolicySyncTime: str
    lastStatusReportTime: str
    name: str
    osPlatformType: str
    osPlatformVersion: str
    osVersion: str
    policyCount: str
    profileId: str
    profilePermanentId: str
    reportingData: GoogleChromeManagementVersionsV1ReportingData
    supportsFcmNotifications: bool
    userEmail: str
    userId: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ChromeBrowserProfileCommand(
    typing.TypedDict, total=False
):
    commandResult: (
        GoogleChromeManagementVersionsV1ChromeBrowserProfileCommandCommandResult
    )
    commandState: typing.Literal[
        "COMMAND_STATE_UNSPECIFIED", "PENDING", "EXPIRED", "EXECUTED_BY_CLIENT"
    ]
    commandType: str
    issueTime: str
    name: str
    payload: dict[str, typing.Any]
    validDuration: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ChromeBrowserProfileCommandCommandResult(
    typing.TypedDict, total=False
):
    clientExecutionTime: str
    resultCode: str
    resultType: typing.Literal[
        "COMMAND_RESULT_TYPE_UNSPECIFIED", "IGNORED", "FAILURE", "SUCCESS"
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1ChromeOsDevice(typing.TypedDict, total=False):
    deviceDirectoryApiId: str
    serialNumber: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ChromeOsUserSession(
    typing.TypedDict, total=False
):
    chromeOsDevice: GoogleChromeManagementVersionsV1ChromeOsDevice
    userDirectoryApiId: str
    userPrimaryEmail: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ClaimCertificateProvisioningProcessRequest(
    typing.TypedDict, total=False
):
    callerInstanceId: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ClaimCertificateProvisioningProcessResponse(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleChromeManagementVersionsV1ConnectorConfig(typing.TypedDict, total=False):
    details: GoogleChromeManagementVersionsV1ConnectorConfigDetails
    displayName: str
    name: str
    status: GoogleChromeManagementVersionsV1ConnectorConfigStatus
    type: typing.Literal[
        "CONNECTOR_TYPE_UNSPECIFIED",
        "REPORTING",
        "DEVICE_TRUST",
        "XDR",
        "IDENTITY_BASED_ENROLLMENT",
        "CERTIFICATE_AUTHORITY",
        "ROOT_STORE",
        "CONTENT_ANALYSIS",
        "ENTERPRISE_PROXY",
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1ConnectorConfigDetails(
    typing.TypedDict, total=False
):
    crowdStrikeConfig: GoogleChromeManagementVersionsV1CrowdStrikeConfig
    crowdStrikeFalconNextGenConfig: (
        GoogleChromeManagementVersionsV1CrowdStrikeFalconNextGenConfig
    )
    crowdStrikeXdrConfig: GoogleChromeManagementVersionsV1CrowdStrikeXdrConfig
    deviceTrustConfig: GoogleChromeManagementVersionsV1DeviceTrustConfig
    googleSecOpsConfig: GoogleChromeManagementVersionsV1GoogleSecOpsConfig
    mipLabelConfig: GoogleChromeManagementVersionsV1MipLabelConfig
    paloAltoNetworksConfig: GoogleChromeManagementVersionsV1PaloAltoNetworksConfig
    pubSubConfig: GoogleChromeManagementVersionsV1PubSubConfig
    pubSubXdrConfig: GoogleChromeManagementVersionsV1PubSubXdrConfig
    secureGatewayConfig: GoogleChromeManagementVersionsV1SecureGatewayConfig
    splunkConfig: GoogleChromeManagementVersionsV1SplunkConfig

@typing.type_check_only
class GoogleChromeManagementVersionsV1ConnectorConfigStatus(
    typing.TypedDict, total=False
):
    failureStartTime: str
    state: typing.Literal["CONFIG_STATE_UNKNOWN", "ENABLED", "DISABLED_BY_FAILURES"]
    updateTime: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ContentTransfersBreakdown(
    typing.TypedDict, total=False
):
    contentCategory: str
    eventDomain: str
    summary: GoogleChromeManagementVersionsV1ContentTransfersSummary
    user: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ContentTransfersSummary(
    typing.TypedDict, total=False
):
    count: str
    metric: typing.Literal[
        "CONTENT_TRANSFERS_METRIC_UNSPECIFIED",
        "CONTENT_TRANSFERS_METRIC_TOTAL_TRANSFERS",
        "CONTENT_TRANSFERS_METRIC_TOTAL_UPLOADS",
        "CONTENT_TRANSFERS_METRIC_TOTAL_DOWNLOADS",
        "CONTENT_TRANSFERS_METRIC_TOTAL_PRINTS",
        "CONTENT_TRANSFERS_METRIC_TOTAL_SENSITIVE_TRANSFERS",
        "CONTENT_TRANSFERS_METRIC_SENSITIVE_UPLOADS",
        "CONTENT_TRANSFERS_METRIC_SENSITIVE_DOWNLOADS",
        "CONTENT_TRANSFERS_METRIC_SENSITIVE_PRINTS",
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1CrowdStrikeConfig(typing.TypedDict, total=False):
    apiKey: str
    host: str
    reportingSettings: GoogleChromeManagementVersionsV1ReportingSettings

@typing.type_check_only
class GoogleChromeManagementVersionsV1CrowdStrikeFalconNextGenConfig(
    typing.TypedDict, total=False
):
    apiKey: str
    host: str
    reportingSettings: GoogleChromeManagementVersionsV1ReportingSettings

@typing.type_check_only
class GoogleChromeManagementVersionsV1CrowdStrikeXdrConfig(
    typing.TypedDict, total=False
):
    apiKey: str
    host: str
    xdrSettings: GoogleChromeManagementVersionsV1XdrSettings

@typing.type_check_only
class GoogleChromeManagementVersionsV1DeviceIdentifiers(typing.TypedDict, total=False):
    hostName: str
    machineName: str
    serialNumber: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1DeviceIdentifiersHistory(
    typing.TypedDict, total=False
):
    deviceIdCollision: bool
    lastDeviceIdCollisionDetectionTime: str
    records: _list[GoogleChromeManagementVersionsV1DeviceIdentifiersRecord]

@typing.type_check_only
class GoogleChromeManagementVersionsV1DeviceIdentifiersRecord(
    typing.TypedDict, total=False
):
    firstRecordTime: str
    identifiers: GoogleChromeManagementVersionsV1DeviceIdentifiers
    lastActivityTime: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1DeviceInfo(typing.TypedDict, total=False):
    affiliatedDeviceId: str
    deviceType: typing.Literal["DEVICE_TYPE_UNSPECIFIED", "CHROME_BROWSER"]
    hostname: str
    machine: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1DeviceTrustConfig(typing.TypedDict, total=False):
    scope: typing.Literal[
        "BROWSER_ENFORCEMENT_SCOPE_UNSPECIFIED",
        "BROWSERS_ONLY",
        "PROFILES_ONLY",
        "BROWSERS_AND_PROFILES",
    ]
    serviceAccounts: _list[str]
    serviceProvider: typing.Literal[
        "SERVICE_PROVIDER_UNSPECIFIED",
        "UNIVERSAL_DEVICE_TRUST",
        "OKTA",
        "PING_IDENTITY",
        "ONELOGIN",
        "DUO",
        "ZSCALER",
        "OMNISSA",
        "JUMPCLOUD",
    ]
    urlMatchers: _list[str]

@typing.type_check_only
class GoogleChromeManagementVersionsV1DisableInsightsRequest(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleChromeManagementVersionsV1DisableInsightsResponse(
    typing.TypedDict, total=False
):
    insightsState: typing.Literal[
        "INSIGHTS_ENABLEMENT_STATE_UNSPECIFIED", "INSIGHTS_ENABLED", "INSIGHTS_DISABLED"
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1EnableInsightsRequest(
    typing.TypedDict, total=False
):
    targetOus: _list[str]

@typing.type_check_only
class GoogleChromeManagementVersionsV1EnableInsightsResponse(
    typing.TypedDict, total=False
):
    insightsState: typing.Literal[
        "INSIGHTS_ENABLEMENT_STATE_UNSPECIFIED", "INSIGHTS_ENABLED", "INSIGHTS_DISABLED"
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1EnrollmentToken(typing.TypedDict, total=False):
    createTime: str
    creatorId: str
    customerId: str
    name: str
    orgUnitId: str
    revokeTime: str
    revokerId: str
    state: typing.Literal[
        "ENROLLMENT_TOKEN_STATE_UNSPECIFIED",
        "ENROLLMENT_TOKEN_STATE_ACTIVE",
        "ENROLLMENT_TOKEN_STATE_EXPIRED",
        "ENROLLMENT_TOKEN_STATE_REVOKED",
    ]
    token: str
    tokenPermanentId: str
    tokenType: typing.Literal[
        "ENROLLMENT_TOKEN_TYPE_UNSPECIFIED", "ENROLLMENT_TOKEN_TYPE_CHROME_BROWSER"
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1Extension(typing.TypedDict, total=False):
    appType: typing.Literal[
        "EXTENSION_TYPE_UNSPECIFIED", "EXTENSION", "APP", "THEME", "HOSTED_APP"
    ]
    configuredAppPolicy: typing.Literal[
        "CONFIGURED_APP_POLICY_UNSPECIFIED",
        "CONFIGURED_APP_POLICY_NONE",
        "CONFIGURED_APP_POLICY_SHOULD_FORCE",
        "CONFIGURED_APP_POLICY_SHOULD_BLOCK",
    ]
    description: str
    disabled: bool
    extensionId: str
    extensionName: str
    homepageUri: str
    icons: _list[GoogleChromeManagementVersionsV1ExtensionIcon]
    installType: typing.Literal[
        "INSTALLATION_TYPE_UNSPECIFIED",
        "MULTIPLE",
        "NORMAL",
        "ADMIN",
        "DEVELOPMENT",
        "SIDELOAD",
        "OTHER",
    ]
    manifestVersion: int
    permissions: _list[str]
    version: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ExtensionIcon(typing.TypedDict, total=False):
    size: int
    uri: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ExtensionPolicy(typing.TypedDict, total=False):
    extensionId: str
    extensionName: str
    policies: _list[GoogleChromeManagementVersionsV1Policy]

@typing.type_check_only
class GoogleChromeManagementVersionsV1GenericCaConnection(
    typing.TypedDict, total=False
):
    caConnectionAdapterConfigReference: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1GenericProfile(typing.TypedDict, total=False):
    profileAdapterConfigReference: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1GoogleSecOpsConfig(typing.TypedDict, total=False):
    apiKey: str
    host: str
    reportingSettings: GoogleChromeManagementVersionsV1ReportingSettings

@typing.type_check_only
class GoogleChromeManagementVersionsV1LicenseCounts(typing.TypedDict, total=False):
    assignedCount: str
    totalPurchasedCount: str
    unassignedCount: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ListChromeBrowserProfileCommandsResponse(
    typing.TypedDict, total=False
):
    chromeBrowserProfileCommands: _list[
        GoogleChromeManagementVersionsV1ChromeBrowserProfileCommand
    ]
    nextPageToken: str
    totalSize: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ListChromeBrowserProfilesResponse(
    typing.TypedDict, total=False
):
    chromeBrowserProfiles: _list[GoogleChromeManagementVersionsV1ChromeBrowserProfile]
    nextPageToken: str
    totalSize: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ListChromeBrowsersResponse(
    typing.TypedDict, total=False
):
    chromeBrowsers: _list[GoogleChromeManagementVersionsV1ChromeBrowser]
    nextPageToken: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ListConnectorConfigsResponse(
    typing.TypedDict, total=False
):
    connectorConfigs: _list[GoogleChromeManagementVersionsV1ConnectorConfig]
    nextPageToken: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ListEnrollmentTokensResponse(
    typing.TypedDict, total=False
):
    enrollmentTokens: _list[GoogleChromeManagementVersionsV1EnrollmentToken]
    nextPageToken: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1MipLabelConfig(typing.TypedDict, total=False):
    domains: _list[str]
    microsoftTenantId: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1MoveChromeBrowsersRequest(
    typing.TypedDict, total=False
):
    destinationOrgUnitId: str
    resourceIds: _list[str]

@typing.type_check_only
class GoogleChromeManagementVersionsV1MoveChromeBrowsersResponse(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleChromeManagementVersionsV1MoveThirdPartyProfileUserRequest(
    typing.TypedDict, total=False
):
    destinationOrgUnit: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1MoveThirdPartyProfileUserResponse(
    typing.TypedDict, total=False
):
    thirdPartyProfileUser: GoogleChromeManagementVersionsV1ThirdPartyProfileUser

@typing.type_check_only
class GoogleChromeManagementVersionsV1PaloAltoNetworksConfig(
    typing.TypedDict, total=False
):
    apiKey: str
    host: str
    reportingSettings: GoogleChromeManagementVersionsV1ReportingSettings

@typing.type_check_only
class GoogleChromeManagementVersionsV1PerpetualLicenseInfo(
    typing.TypedDict, total=False
):
    conditionallyAvailableCount: str
    counts: GoogleChromeManagementVersionsV1LicenseCounts
    retiredCount: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1Plugin(typing.TypedDict, total=False):
    description: str
    filename: str
    pluginName: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1Policy(typing.TypedDict, total=False):
    error: str
    policyName: str
    source: typing.Literal[
        "POLICY_SOURCE_UNSPECIFIED",
        "MACHINE_PLATFORM",
        "USER_PLATFORM",
        "MACHINE_LEVEL_USER_CLOUD",
        "USER_CLOUD",
        "MACHINE_MERGED",
    ]
    value: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1Profile(typing.TypedDict, total=False):
    chromeSignedInUserEmail: str
    extensionPolicies: _list[GoogleChromeManagementVersionsV1ExtensionPolicy]
    extensions: _list[GoogleChromeManagementVersionsV1Extension]
    id: str
    lastPolicyFetchTime: str
    lastStatusReportTime: str
    profileName: str
    safeBrowsingWarnings: str
    safeBrowsingWarningsClickThroughs: str
    safeBrowsingWarningsResetTime: str
    userPolicies: _list[GoogleChromeManagementVersionsV1Policy]

@typing.type_check_only
class GoogleChromeManagementVersionsV1PubSubConfig(typing.TypedDict, total=False):
    reportingSettings: GoogleChromeManagementVersionsV1ReportingSettings
    topicFullPath: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1PubSubXdrConfig(typing.TypedDict, total=False):
    topicFullPath: str
    xdrSettings: GoogleChromeManagementVersionsV1XdrSettings

@typing.type_check_only
class GoogleChromeManagementVersionsV1QueryContentTransfersBreakdownsResponse(
    typing.TypedDict, total=False
):
    contentTransfersBreakdowns: _list[
        GoogleChromeManagementVersionsV1ContentTransfersBreakdown
    ]
    nextPageToken: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1QueryContentTransfersResponse(
    typing.TypedDict, total=False
):
    summaries: _list[GoogleChromeManagementVersionsV1ContentTransfersSummary]

@typing.type_check_only
class GoogleChromeManagementVersionsV1QueryUrlVisitsBreakdownsResponse(
    typing.TypedDict, total=False
):
    nextPageToken: str
    urlVisitsBreakdowns: _list[GoogleChromeManagementVersionsV1UrlVisitsBreakdown]

@typing.type_check_only
class GoogleChromeManagementVersionsV1QueryUrlVisitsResponse(
    typing.TypedDict, total=False
):
    summaries: _list[GoogleChromeManagementVersionsV1UrlVisitsSummary]

@typing.type_check_only
class GoogleChromeManagementVersionsV1ReportingData(typing.TypedDict, total=False):
    browserExecutablePath: str
    extensionData: _list[GoogleChromeManagementVersionsV1ReportingDataExtensionData]
    extensionPolicyData: _list[
        GoogleChromeManagementVersionsV1ReportingDataExtensionPolicyData
    ]
    installedBrowserVersion: str
    policyData: _list[GoogleChromeManagementVersionsV1ReportingDataPolicyData]
    profilePath: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ReportingDataConflictingPolicyData(
    typing.TypedDict, total=False
):
    source: typing.Literal[
        "POLICY_SOURCE_UNSPECIFIED",
        "MACHINE_PLATFORM",
        "USER_PLATFORM",
        "MACHINE_LEVEL_USER_CLOUD",
        "USER_CLOUD",
        "MACHINE_MERGED",
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1ReportingDataExtensionData(
    typing.TypedDict, total=False
):
    description: str
    extensionId: str
    extensionType: typing.Literal[
        "EXTENSION_TYPE_UNSPECIFIED", "EXTENSION", "APP", "THEME", "HOSTED_APP"
    ]
    homepageUri: str
    installationType: typing.Literal[
        "INSTALLATION_TYPE_UNSPECIFIED",
        "MULTIPLE",
        "NORMAL",
        "ADMIN",
        "DEVELOPMENT",
        "SIDELOAD",
        "OTHER",
    ]
    isDisabled: bool
    isWebstoreExtension: bool
    manifestVersion: int
    name: str
    permissions: _list[str]
    version: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ReportingDataExtensionPolicyData(
    typing.TypedDict, total=False
):
    extensionId: str
    extensionName: str
    policyData: _list[GoogleChromeManagementVersionsV1ReportingDataPolicyData]

@typing.type_check_only
class GoogleChromeManagementVersionsV1ReportingDataPolicyData(
    typing.TypedDict, total=False
):
    conflicts: _list[GoogleChromeManagementVersionsV1ReportingDataConflictingPolicyData]
    error: str
    name: str
    source: typing.Literal[
        "POLICY_SOURCE_UNSPECIFIED",
        "MACHINE_PLATFORM",
        "USER_PLATFORM",
        "MACHINE_LEVEL_USER_CLOUD",
        "USER_CLOUD",
        "MACHINE_MERGED",
    ]
    value: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ReportingSettings(typing.TypedDict, total=False):
    enabledDefaultEvents: _list[
        typing.Literal[
            "DEFAULT_EVENT_UNSPECIFIED",
            "ALL_DEFAULT_EVENTS",
            "BROWSER_CRASH_EVENT",
            "BROWSER_EXTENSION_INSTALL_EVENT",
            "CONTENT_TRANSFER_EVENT",
            "CONTENT_UNSCANNED_EVENT",
            "DATA_ACCESS_CONTROL_EVENT",
            "MALWARE_TRANSFER_EVENT",
            "PASSWORD_CHANGED_EVENT",
            "PASSWORD_REUSE_EVENT",
            "SENSITIVE_DATA_TRANSFER_EVENT",
            "SUSPICIOUS_URL_EVENT",
            "UNSAFE_SITE_VISIT_EVENT",
            "URL_FILTERING_INTERSTITIAL_EVENT",
        ]
    ]
    enabledDeviceEvents: _list[
        typing.Literal[
            "DEVICE_EVENT_UNSPECIFIED",
            "ALL_DEVICE_EVENTS",
            "ADD_REMOVE_USER_EVENT",
            "LOGIN_LOGOUT_EVENT",
            "CRD_EVENT",
            "PERIPHERAL_EVENT",
        ]
    ]
    enabledOptInEvents: _list[
        typing.Literal[
            "OPT_IN_EVENT_UNSPECIFIED",
            "ALL_OPT_IN_EVENTS",
            "LOGIN_EVENT",
            "PASSWORD_BREACH_EVENT",
            "URL_NAVIGATION_EVENT",
            "EXTENSION_TELEMETRY_EVENT",
        ]
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1RevokeEnrollmentTokenRequest(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleChromeManagementVersionsV1ScepCaConnection(typing.TypedDict, total=False):
    caConnectionAdapterConfigReference: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ScepProfile(typing.TypedDict, total=False):
    certificateTemplateName: str
    country: str
    keyUsages: _list[
        typing.Literal[
            "KEY_USAGE_UNSPECIFIED", "KEY_USAGE_SIGNING", "KEY_USAGE_KEY_ENCIPHERMENT"
        ]
    ]
    locality: str
    organization: str
    organizationalUnits: _list[str]
    state: str
    subjectAltNames: _list[GoogleChromeManagementVersionsV1SubjectAltName]
    subjectCommonName: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1SecureGatewayConfig(
    typing.TypedDict, total=False
):
    enabledPlatforms: _list[typing.Literal["PLATFORM_UNSPECIFIED", "ANDROID", "IOS"]]
    resourceId: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1SetFailureRequest(typing.TypedDict, total=False):
    errorMessage: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1SetFailureResponse(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleChromeManagementVersionsV1SignDataMetadata(typing.TypedDict, total=False):
    startTime: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1SignDataRequest(typing.TypedDict, total=False):
    signData: str
    signatureAlgorithm: typing.Literal[
        "SIGNATURE_ALGORITHM_UNSPECIFIED",
        "SIGNATURE_ALGORITHM_RSA_PKCS1_V1_5_SHA256",
        "SIGNATURE_ALGORITHM_ECDSA_SHA256",
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1SignDataResponse(typing.TypedDict, total=False):
    certificateProvisioningProcess: (
        GoogleChromeManagementVersionsV1CertificateProvisioningProcess
    )

@typing.type_check_only
class GoogleChromeManagementVersionsV1SplunkConfig(typing.TypedDict, total=False):
    hecToken: str
    host: str
    portNumber: int
    reportingSettings: GoogleChromeManagementVersionsV1ReportingSettings
    source: str
    unsecureScheme: bool

@typing.type_check_only
class GoogleChromeManagementVersionsV1SubjectAltName(typing.TypedDict, total=False):
    type: typing.Literal[
        "SUBJECT_ALT_NAME_TYPE_UNSPECIFIED",
        "RFC822_NAME",
        "DNS_NAME",
        "OTHER_NAME_USER_PRINCIPAL_NAME",
        "UNIFORM_RESOURCE_IDENTIFIER",
    ]
    value: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1SubscriptionInfo(typing.TypedDict, total=False):
    chromeEnterpriseUpgradeAnnual: (
        GoogleChromeManagementVersionsV1AnnualSubscriptionInfo
    )
    chromePerpetualUpgrade: GoogleChromeManagementVersionsV1PerpetualLicenseInfo
    kioskSignageUpgradeAnnual: GoogleChromeManagementVersionsV1AnnualSubscriptionInfo
    name: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1ThirdPartyProfileUser(
    typing.TypedDict, total=False
):
    name: str
    orgUnitId: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1UploadCertificateRequest(
    typing.TypedDict, total=False
):
    certificatePem: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1UploadCertificateResponse(
    typing.TypedDict, total=False
): ...

@typing.type_check_only
class GoogleChromeManagementVersionsV1UrlVisitsBreakdown(typing.TypedDict, total=False):
    eventDomain: str
    summary: GoogleChromeManagementVersionsV1UrlVisitsSummary
    user: str

@typing.type_check_only
class GoogleChromeManagementVersionsV1UrlVisitsSummary(typing.TypedDict, total=False):
    count: str
    metric: typing.Literal[
        "URL_VISITS_METRIC_UNSPECIFIED",
        "URL_VISITS_METRIC_TOTAL_SUSPICIOUS_URL_VISITS",
        "URL_VISITS_METRIC_HIGH_RISK_URL_VISITS",
        "URL_VISITS_METRIC_MEDIUM_RISK_URL_VISITS",
        "URL_VISITS_METRIC_LOW_RISK_URL_VISITS",
    ]

@typing.type_check_only
class GoogleChromeManagementVersionsV1XdrSettings(typing.TypedDict, total=False):
    enableAllXdrEvents: bool

@typing.type_check_only
class GoogleLongrunningCancelOperationRequest(typing.TypedDict, total=False): ...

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

@typing.type_check_only
class GoogleTypeDate(typing.TypedDict, total=False):
    day: int
    month: int
    year: int
