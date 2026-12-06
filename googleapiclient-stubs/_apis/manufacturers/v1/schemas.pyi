import typing

_list = list

@typing.type_check_only
class Attributes(typing.TypedDict, total=False):
    additionalImageLink: _list[Image]
    ageGroup: str
    brand: str
    capacity: Capacity
    certification: _list[GoogleShoppingManufacturersV1ProductCertification]
    color: str
    count: Count
    description: str
    disclosureDate: str
    documentLink: _list[str]
    excludedDestination: _list[str]
    featureDescription: _list[FeatureDescription]
    flavor: str
    format: str
    gender: str
    grocery: Grocery
    gtin: _list[str]
    imageLink: Image
    includedDestination: _list[str]
    intendedCountry: _list[str]
    itemGroupId: str
    itemGroupTitle: str
    material: str
    mpn: str
    nutrition: Nutrition
    pattern: str
    popularityRank: float
    productDetail: _list[ProductDetail]
    productHighlight: _list[str]
    productLine: str
    productName: str
    productPageUrl: str
    productType: _list[str]
    questionAndAnswer: _list[QuestionAndAnswer]
    relatedProduct: _list[RelatedProduct]
    releaseDate: str
    richProductContent: _list[str]
    scent: str
    size: str
    sizeSystem: str
    sizeType: _list[str]
    suggestedRetailPrice: Price
    targetClientId: str
    theme: str
    title: str
    variantOption: _list[VariantOption]
    videoLink: _list[str]
    virtualModelLink: str

@typing.type_check_only
class Capacity(typing.TypedDict, total=False):
    unit: str
    value: str

@typing.type_check_only
class Certification(typing.TypedDict, total=False):
    authority: str
    code: str
    documentLink: str
    labelLink: str
    link: str
    logo: str
    name: str
    validUntil: str
    value: str

@typing.type_check_only
class Count(typing.TypedDict, total=False):
    unit: str
    value: str

@typing.type_check_only
class DestinationStatus(typing.TypedDict, total=False):
    approvedCountries: _list[str]
    destination: str
    disapprovedCountries: _list[str]
    pendingCountries: _list[str]
    status: typing.Literal["UNKNOWN", "ACTIVE", "PENDING", "DISAPPROVED"]

@typing.type_check_only
class Empty(typing.TypedDict, total=False): ...

@typing.type_check_only
class FeatureDescription(typing.TypedDict, total=False):
    headline: str
    image: Image
    text: str

@typing.type_check_only
class FloatUnit(typing.TypedDict, total=False):
    amount: float
    unit: str

@typing.type_check_only
class GoogleShoppingManufacturersV1ProductCertification(typing.TypedDict, total=False):
    authority: str
    code: str
    documentLink: str
    labelLink: str
    link: str
    logo: str
    name: str
    validUntil: str
    value: str

@typing.type_check_only
class Grocery(typing.TypedDict, total=False):
    activeIngredients: str
    alcoholByVolume: float
    allergens: str
    derivedNutritionClaim: _list[str]
    directions: str
    indications: str
    ingredients: str
    nutritionClaim: _list[str]
    storageInstructions: str

@typing.type_check_only
class Image(typing.TypedDict, total=False):
    imageUrl: str
    status: typing.Literal[
        "STATUS_UNSPECIFIED",
        "PENDING_PROCESSING",
        "PENDING_CRAWL",
        "OK",
        "ROBOTED",
        "XROBOTED",
        "CRAWL_ERROR",
        "PROCESSING_ERROR",
        "DECODING_ERROR",
        "TOO_BIG",
        "CRAWL_SKIPPED",
        "HOSTLOADED",
        "HTTP_404",
    ]
    type: typing.Literal["TYPE_UNSPECIFIED", "CRAWLED", "UPLOADED"]

@typing.type_check_only
class Issue(typing.TypedDict, total=False):
    applicableCountries: _list[str]
    attribute: str
    description: str
    destination: str
    resolution: typing.Literal[
        "RESOLUTION_UNSPECIFIED", "USER_ACTION", "PENDING_PROCESSING"
    ]
    severity: typing.Literal["SEVERITY_UNSPECIFIED", "ERROR", "WARNING", "INFO"]
    timestamp: str
    title: str
    type: str

@typing.type_check_only
class ListProductCertificationsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    productCertifications: _list[ProductCertification]

@typing.type_check_only
class ListProductsResponse(typing.TypedDict, total=False):
    nextPageToken: str
    products: _list[Product]

@typing.type_check_only
class Nutrition(typing.TypedDict, total=False):
    addedSugars: FloatUnit
    addedSugarsDailyPercentage: float
    calcium: FloatUnit
    calciumDailyPercentage: float
    cholesterol: FloatUnit
    cholesterolDailyPercentage: float
    dietaryFiber: FloatUnit
    dietaryFiberDailyPercentage: float
    energy: FloatUnit
    energyFromFat: FloatUnit
    folateDailyPercentage: float
    folateFolicAcid: FloatUnit
    folateMcgDfe: float
    iron: FloatUnit
    ironDailyPercentage: float
    monounsaturatedFat: FloatUnit
    nutritionFactMeasure: str
    polyols: FloatUnit
    polyunsaturatedFat: FloatUnit
    potassium: FloatUnit
    potassiumDailyPercentage: float
    preparedSizeDescription: str
    protein: FloatUnit
    proteinDailyPercentage: float
    saturatedFat: FloatUnit
    saturatedFatDailyPercentage: float
    servingSizeDescription: str
    servingSizeMeasure: FloatUnit
    servingsPerContainer: str
    sodium: FloatUnit
    sodiumDailyPercentage: float
    starch: FloatUnit
    totalCarbohydrate: FloatUnit
    totalCarbohydrateDailyPercentage: float
    totalFat: FloatUnit
    totalFatDailyPercentage: float
    totalSugars: FloatUnit
    totalSugarsDailyPercentage: float
    transFat: FloatUnit
    transFatDailyPercentage: float
    vitaminD: FloatUnit
    vitaminDDailyPercentage: float
    voluntaryNutritionFact: _list[VoluntaryNutritionFact]

@typing.type_check_only
class Price(typing.TypedDict, total=False):
    amount: str
    currency: str

@typing.type_check_only
class Product(typing.TypedDict, total=False):
    attributes: Attributes
    contentLanguage: str
    destinationStatuses: _list[DestinationStatus]
    feedLabel: str
    issues: _list[Issue]
    name: str
    parent: str
    productId: str
    targetCountry: str

@typing.type_check_only
class ProductCertification(typing.TypedDict, total=False):
    brand: str
    certification: _list[Certification]
    countryCode: _list[str]
    destinationStatuses: _list[DestinationStatus]
    issues: _list[Issue]
    mpn: _list[str]
    name: str
    productCode: _list[str]
    productType: _list[str]
    title: str

@typing.type_check_only
class ProductDetail(typing.TypedDict, total=False):
    attributeName: str
    attributeValue: str
    sectionName: str

@typing.type_check_only
class QuestionAndAnswer(typing.TypedDict, total=False):
    answer: str
    question: str

@typing.type_check_only
class RelatedProduct(typing.TypedDict, total=False):
    identifier: str
    identifierType: str
    relationshipType: str

@typing.type_check_only
class VariantOption(typing.TypedDict, total=False):
    name: str
    value: str

@typing.type_check_only
class VoluntaryNutritionFact(typing.TypedDict, total=False):
    dailyPercentage: float
    name: str
    value: FloatUnit
