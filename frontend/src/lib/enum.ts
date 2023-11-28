export class PlanId {
  private static readonly _values: PlanId[] = [];

  static readonly FREE = new PlanId(0, 'フリープラン', '無料', 10, '10件');
  static readonly STARTER = new PlanId(
    1000,
    'スタータープラン',
    '40,000円',
    1000,
    '1,000件'
  );
  static readonly GROWTH = new PlanId(
    2000,
    'グロースプラン',
    '40,000円',
    4000,
    '4,000件'
  );
  static readonly BUSINESS = new PlanId(
    3000,
    'ビジネスプラン',
    '100,000円',
    10000,
    '10,000件'
  );
  static readonly ENTERPRISE = new PlanId(
    4000,
    'エンタープライズプラン',
    'お問い合わせください',
    Infinity,
    '上限なし'
  );

  private constructor(
    readonly value: number,
    readonly text: string,
    readonly price: string,
    readonly maxUpload: number,
    readonly maxUploadText: string
  ) {
    PlanId._values.push(this);
  }

  static fromPlanId(value: number): PlanId {
    const res = PlanId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return PlanId.FREE;
    }
  }

  static values(): PlanId[] {
    return PlanId._values;
  }
}

export class StatusId {
  private static readonly _values: StatusId[] = [];

  static readonly DEFAULT = new StatusId(0, '', '');
  static readonly UPLOADING = new StatusId(10000, '分析前', 'アップロード中');
  static readonly ASSORT = new StatusId(15000, '分析前', '再仕分け中');
  static readonly ASSORT_DONE = new StatusId(
    20000,
    '分析前',
    '仕分け完了・1次入力前'
  );
  static readonly FIRST_CHECK_PROCESSING = new StatusId(
    30000,
    '分析中(削除不可)',
    '1次入力中'
  );
  static readonly FIRST_CHECK_DONE = new StatusId(
    40000,
    '分析中(削除不可)',
    '1次入力完了・2次入力前'
  );
  static readonly SECOND_CHECK_PROCESSING = new StatusId(
    50000,
    '分析中(削除不可)',
    '2次入力中'
  );
  static readonly SECOND_CHECK_DONE = new StatusId(
    60000,
    '分析完了',
    '2次入力完了'
  );
  static readonly PROCESSED = new StatusId(70000, '編集中', 'ユーザー編集中');
  static readonly COMPLETED = new StatusId(80000, '完了', '完了');
  static readonly ERROR = new StatusId(90000, '分析不可', '分析不可');

  private constructor(
    readonly value: number,
    readonly text: string,
    readonly adminText: string
  ) {
    StatusId._values.push(this);
  }

  static fromStatusId(value: number): StatusId {
    const res = StatusId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return StatusId.DEFAULT;
    }
  }

  static values(): Array<number> {
    return StatusId._values.map((x) => x.value);
  }

  static uploadingToCompletedValues(): Array<number> {
    return [
      StatusId.UPLOADING.value,
      StatusId.ASSORT.value,
      StatusId.ASSORT_DONE.value,
      StatusId.FIRST_CHECK_PROCESSING.value,
      StatusId.FIRST_CHECK_DONE.value,
      StatusId.SECOND_CHECK_PROCESSING.value,
      StatusId.SECOND_CHECK_DONE.value,
      StatusId.PROCESSED.value,
      StatusId.COMPLETED.value,
    ];
  }

  static secondCheckDoneToCompletedValues(): Array<number> {
    return [
      StatusId.SECOND_CHECK_DONE.value,
      StatusId.PROCESSED.value,
      StatusId.COMPLETED.value,
    ];
  }
}

export class RoleId {
  private static readonly _values: RoleId[] = [];

  static readonly DEFAULT = new RoleId(0, 'ユーザー');
  static readonly ASSISTANT = new RoleId(6000000, 'アルバイト');
  static readonly SUPERVISOR = new RoleId(7000000, '監督者');
  static readonly MANAGER = new RoleId(8000000, '仕分者');
  static readonly ADMIN = new RoleId(9000000, '管理者');

  private constructor(readonly value: number, readonly text: string) {
    RoleId._values.push(this);
  }

  static fromRoleId(value: number): RoleId {
    const res = RoleId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return RoleId.DEFAULT;
    }
  }

  static values(): RoleId[] {
    return RoleId._values;
  }
}

export class LanguageId {
  private static readonly _values: LanguageId[] = [];

  static readonly JAPANESE = new LanguageId(44, '日本語');
  static readonly ENGLISH = new LanguageId(16, '英語');
  static readonly OTHER = new LanguageId(999, 'その他');

  private constructor(readonly value: number, readonly text: string) {
    LanguageId._values.push(this);
  }

  static fromLanguageId(value: number): LanguageId {
    const res = LanguageId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return LanguageId.OTHER;
    }
  }

  static values(): LanguageId[] {
    return LanguageId._values;
  }
}

export class SourceTypeId {
  private static readonly _values: SourceTypeId[] = [];

  static readonly BATCH = new SourceTypeId(0, 'batch');
  static readonly USER = new SourceTypeId(1, 'user');

  private constructor(readonly value: number, readonly text: string) {
    SourceTypeId._values.push(this);
  }

  static fromSourceTypeId(value: number): SourceTypeId {
    const res = SourceTypeId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return SourceTypeId.BATCH;
    }
  }

  static values(): SourceTypeId[] {
    return SourceTypeId._values;
  }
}

export class LawId {
  private static readonly _values: LawId[] = [];

  static readonly DEFAULT = new LawId(0, "", "", "")
  static readonly LAW_ENCS = new LawId(100000000, "化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS", "化学物質の審査及び製造等の規制に関する法律 ; 化審法", "Chemical Substances Control Law ; CSCL | ENCS")
  static readonly LAW_PRTR = new LawId(100010000, "化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR", "化学物質排出把握管理促進法（PRTR） ; 化管法", "Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR")
  static readonly LAW_ISHL = new LawId(100020000, "労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL", "労働安全衛生法 ; 安衛法 | 労安法", "Industrial Safety and Health Act ; ISHA | ISHL")
  static readonly LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT = new LawId(100030000, "毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -", "毒物及び劇物取締法 ; 毒劇法", "Poisonous and Deleterious Substances Control Act ; -")
  static readonly LAW_FIRE_SERVICE_ACT = new LawId(100040000, "消防法 ; - ; Fire Service Act ; -", "消防法", "Fire Service Act")
  static readonly LAW_FOREIGN_EXCHANGE_AND_FOREIGN_TRADE_ACT = new LawId(100050000, "外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -", "外国為替及び外国貿易法 ; 外為法", "Foreign Exchange and Foreign Trade Act")
  static readonly LAW_ACT_ON_THE_PROTECTION_OF_THE_OZONE_LAYER = new LawId(100060000, "特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -", "特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法", "Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances")
  static readonly LAW_AIR_POLLUTION_CONTROL_ACT = new LawId(100070000, "大気汚染防止法 ; - ; Air Pollution Control Act ; -", "大気汚染防止法", "Air Pollution Control Act")
  static readonly LAW_WATER_POLLUTION_PREVENTION_ACT = new LawId(100080000, "水質汚濁防止法 ; - ; Water Pollution Prevention Act ; -", "水質汚濁防止法", "Water Pollution Prevention Act")
  static readonly LAW_SOIL_CONTAMINATION_COUNTERMEASURES_ACT = new LawId(100090000, "土壌汚染対策法 ; - ; Soil Contamination Countermeasures Act ; -", "土壌汚染対策法", "Soil Contamination Countermeasures Act")
  static readonly LAW_FOOD_SANITATION_ACT = new LawId(100100000, "食品衛生法 ; - ; Food Sanitation Act ; -", "食品衛生法", "Food Sanitation Act")
  static readonly LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION = new LawId(100110000, "海洋汚染等及び海上災害の防止に関する法律 ; 海洋汚染防止法 ; Act on Prevention of Marine Pollution and Maritime Disaster ; -", "海洋汚染等及び海上災害の防止に関する法律 ; 海洋汚染防止法", "Act on Prevention of Marine Pollution and Maritime Disaster")
  static readonly LAW_SHIP_SAFETY_LAW = new LawId(100120000, "船舶安全法 ; - ; Ship Safety Law ; -", "船舶安全法", "Ship Safety Law")
  static readonly LAW_CIVIL_AERONAUTICS_ACT = new LawId(100130000, "航空法 ; - ; Civil Aeronautics Act ; -", "航空法", "Civil Aeronautics Act")
  static readonly LAW_PORT_REGULATIONS_ACT = new LawId(100140000, "港則法  ; - ; Port Regulations Act ; -", "港則法", "Port Regulations Act")
  static readonly LAW_WASTE_MANAGEMENT_AND_PUBLIC_CLEANSING_ACT = new LawId(100150000, "廃棄物の処理及び清掃に関する法律 ; 廃棄物処理法 | 廃掃法 ; Waste Management and Public Cleansing Act ; -", "廃棄物の処理及び清掃に関する法律 ; 廃棄物処理法 | 廃掃法", "Waste Management and Public Cleansing Act")
  static readonly LAW_ACT_ON_PROHIBITION_OF_CHEMICAL_WEAPONS = new LawId(100160000, "化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法 ; Act on Prohibition of Chemical Weapons and Control, etc. of Specific Chemicals ; -", "化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法", "Act on Prohibition of Chemical Weapons and Control, etc. of Specific Chemicals")
  static readonly LAW_ACT_ON_THE_CONTROL_OF_HOUSEHOLD_PRODUCTS_CONTAINING_HARMFUL_SUBSTANCES = new LawId(100170000, "有害物質を含有する家庭用品の規制に関する法律 ; 家庭用品規制法 ; Act on the Control of Household Products Containing Harmful Substances ; -", "有害物質を含有する家庭用品の規制に関する法律 ; 家庭用品規制法", "Act on the Control of Household Products Containing Harmful Substances")
  static readonly LAW_HIGH_PRESSURE_GAS_SAFETY_ACT = new LawId(100180000, "高圧ガス保安法 ; - ; High Pressure Gas Safety Act ; -", "高圧ガス保安法", "High Pressure Gas Safety Act")
  static readonly LAW_THE_PNEUMOCONIOSIS_LAW = new LawId(100190000, "じん肺法 ; - ; The Pneumoconiosis Law ; -", "じん肺法", "The Pneumoconiosis Law")
  static readonly LAW_ETHANOL_BUSINESS_ACT = new LawId(100200000, "アルコール事業法 ; - ; Ethanol Business Act ; -", "アルコール事業法", "Ethanol Business Act")
  static readonly LAW_LIQUOR_TAX_LAW = new LawId(100210000, "酒税法 ; - ; Liquor Tax Law ; -", "酒税法", "Liquor Tax Law")
  static readonly LAW_ACT_ON_PROMOTION_OF_GLOBAL_WARMING_COUNTERMEASURES = new LawId(100220000, "地球温暖化対策の推進に関わる法律 ; - ; Act on Promotion of Global Warming Countermeasures ; -", "地球温暖化対策の推進に関わる法律", "Act on Promotion of Global Warming Countermeasures")
  static readonly LAW_WATER_SUPPLY_ACT = new LawId(100230000, "水道法 ; - ; Water Supply Act ; -", "水道法", "Water Supply Act")
  static readonly LAW_SEWERAGE_ACT = new LawId(100240000, "下水道法 ; - ; Sewerage Act ; -", "下水道法", "Sewerage Act")
  static readonly LAW_LABOR_STANDARDS_ACT = new LawId(100250000, "労働基準法 ; - ; Labor Standards Act ; -", "労働基準法", "Labor Standards Act")
  static readonly LAW_ROAD_ACT = new LawId(100260000, "道路法 ; - ; Road Act ; -", "道路法", "Road Act")
  static readonly LAW_ACT_ON_CONTROL_OF_EXPORT_IMPORT_AND_OTHERS_OF_SPECIFIED_HAZARDOUS_WASTES_AND_OTHER_WASTES = new LawId(100270000, "特定有害廃棄物輸出入規制法（バーゼル法） ; - ; Act on Control of Export, Import and Others of Specified Hazardous Wastes and Other Wastes ; -", "特定有害廃棄物輸出入規制法（バーゼル法）", "Act on Control of Export, Import and Others of Specified Hazardous Wastes and Other Wastes")
  static readonly LAW_ORDER_FOR_ENFORCEMENT_OF_THE_AGRICULTURAL_CHEMICALS_REGULATION_ACT = new LawId(100280000, "農薬取締法 ; - ; Order for Enforcement of the Agricultural Chemicals Regulation Act ; -", "農薬取締法", "Order for Enforcement of the Agricultural Chemicals Regulation Act")
  static readonly LAW_OFFENSIVE_ODOR_CONTROL_ACT = new LawId(100290000, "悪臭防止法 ; - ; Offensive Odor Control Act ; -", "悪臭防止法", "Offensive Odor Control Act")
  static readonly LAW_PMD_ACT = new LawId(100300000, "医薬品医療機器等法 ; 薬機法 ; Pharmaceutical and Medical Device Act ; PMD Act", "医薬品医療機器等法 ; 薬機法", "Pharmaceutical and Medical Device Act ; PMD Act")
  static readonly LAW_EXPLOSIVES_CONTROL_ACT = new LawId(100310000, "火薬類取締法 ; - ; Explosives Control Act ; -", "火薬類取締法", "Explosives Control Act")
  static readonly LAW_NARCOTICS_AND_PSYCHOTROPICS_CONTROL_ACT = new LawId(100320000, "麻薬及び向精神薬取締法 ; - ; Narcotics and Psychotropics Control Act ; -", "麻薬及び向精神薬取締法", "Narcotics and Psychotropics Control Act")
  static readonly LAW_STIMULANTS_CONTROL_ACT = new LawId(100330000, "覚せい剤取締法 ; - ; Stimulants Control Act ; -", "覚せい剤取締法", "Stimulants Control Act")
  static readonly LAW_JAS = new LawId(100340000, "日本農林規格等に関する法律 ; JAS法 ; Japanese Agricultural Standard ; JAS", "日本農林規格等に関する法律 ; JAS法", "Japanese Agricultural Standard ; JAS")
  static readonly LAW_MEASUREMENT_ACT = new LawId(100350000, "計量法 ; - ; Measurement Act ; -", "計量法", "Measurement Act")
  static readonly LAW_WORKING_ENVIRONMENT_MEASUREMENT_ACT = new LawId(100360000, "作業環境測定法 ; - ; Working Environment Measurement Act ; -", "作業環境測定法", "Working Environment Measurement Act")
  static readonly LAW_CRUSHED_STONE_ACT = new LawId(100370000, "砕石法 ; - ; Crushed Stone Act ; -", "砕石法", "Crushed Stone Act")
  static readonly LAW_ACT_ON_SAFETY_ASSURANCE = new LawId(100380000, "飼料の安全性の確保及び品質の改善に関する法律 ; 飼料安全法 ; Act on Safety Assurance and Quality Improvement of Feeds ; -", "飼料の安全性の確保及び品質の改善に関する法律 ; 飼料安全法", "Act on Safety Assurance and Quality Improvement of Feeds")
  static readonly LAW_FERTILIZER_CONTROL_ACT = new LawId(100390000, "肥料の品質の確保等に関する法律 ; - ; Fertilizer Control Act ; -", "肥料の品質の確保等に関する法律", "Fertilizer Control Act")
  static readonly LAW_MARINERS_LAW = new LawId(100400000, "船員法 ; - ; Mariners Law ; -", "船員法", "Mariners Law")
  static readonly LAW_JSQI = new LawId(100410000, "医薬部外品原料規格 ; - ; Japanese Standards of Quasi-drug Ingredients ; JSQI", "医薬部外品原料規格", "Japanese Standards of Quasi-drug Ingredients ; JSQI")
  static readonly LAW_JSCI = new LawId(100420000, "化粧品原料基準 ; - ; The Japanese Standards of Cosmetic Ingredients ; JSCI", "化粧品原料基準", "The Japanese Standards of Cosmetic Ingredients ; JSCI")
  static readonly LAW_THE_PHARMACEUTICAL_AFFAIRS_LAW = new LawId(100430000, "薬事法 ; - ; The Pharmaceutical Affairs Law ; -", "薬事法", "The Pharmaceutical Affairs Law")
  static readonly LAW_BUILDING_STANDARDS_ACT = new LawId(100440000, "建築基準法 ; - ; Building Standards Act ; -", "建築基準法", "Building Standards Act")
  static readonly LAW_SALT_INDUSTRY_ACT = new LawId(100450000, "塩事業法 ; - ; Salt Industry Act ; -", "塩事業法", "Salt Industry Act")
  static readonly LAW_ROAD_TRUCKING_VEHICLE_ACT = new LawId(100460000, "道路運送車両法 ; - ; Road Trucking Vehicle Act ; -", "道路運送車両法", "Road Trucking Vehicle Act")
  static readonly LAW_THE_CONTAINERS_AND_PACKAGING_RECYCLING_LAW = new LawId(100470000, "包装容器リサイクル法 ; - ; The Containers and Packaging Recycling Law ; -", "包装容器リサイクル法", "The Containers and Packaging Recycling Law")
  static readonly LAW_EXPLOSIVES_CONTROL_LAW = new LawId(100480000, "火薬取締法 ; - ; Explosives Control Law ; -", "火薬取締法", "Explosives Control Law")
  static readonly LAW_IMDG = new LawId(100490000, "国際海上危険物規定 ; - ; International Maritime Dangerous Goods Code ; IMDG", "国際海上危険物規定", "International Maritime Dangerous Goods Code")
  static readonly LAW_ICAO = new LawId(100500000, "国際民間航空機関 ; - ; International Civil Aviation Organization ; ICAO", "国際民間航空機関", "International Civil Aviation Organization")
  static readonly LAW_FIRE_PREVENTION_PROPERTY = new LawId(100510000, "火災予防条例 ; - ; Fire Prevention Property ; -", "火災予防条例", "Fire Prevention Property")
  static readonly LAW_MARPOL = new LawId(100520000, "マルポール条約 ; - ; International Convention for the Prevention of Pollution from Ships, 1973, as modified by the Protocol of 1978 relating thereto ; MARPOL", "マルポール条約", "")
  static readonly LAW_ACT_CONCERNING_THE_RECOVERY_AND_DESTRUCTION_OF_FLUOROCARBONS = new LawId(100530000, "特定製品に係るフロン類の回収及び破壊の実施の確保等に関する法律 ; フロン回収破壊法 ; Act Concerning the Recovery and Destruction of Fluorocarbons ; -", "特定製品に係るフロン類の回収及び破壊の実施の確保等に関する法律", "Act Concerning the Recovery and Destruction of Fluorocarbons")
  static readonly LAW_CWC = new LawId(100540000, "国際化学兵器禁止条約 ; - ; Chemical Weapons Convention ; CWC", "国際化学兵器禁止条約", "Chemical Weapons Convention")
  static readonly LAW_ACT_TO_PREVENT_SOIL_CONTAMINATION_ON_AGRICULTURAL_LAND = new LawId(100550000, "農用地の土壌の汚染防止等に関する法律 ; 農用地汚染防止法 ; Act to Prevent Soil Contamination on Agricultural Land ; -", "農用地の土壌の汚染防止等に関する法律", "Act to Prevent Soil Contamination on Agricultural Land")
  static readonly LAW_POPS = new LawId(100560000, "残留性有機汚染物質に関するストックホルム条約 ; POPs条約 ; Stockholm Convention on Persistent Organic Pollutants ; POPs", "残留性有機汚染物質に関するストックホルム条約", "Stockholm Convention on Persistent Organic Pollutants")
  static readonly LAW_EXPORT_TRADE_CONTROL_ORDER = new LawId(100570000, "輸出貿易管理令 ; - ; Export Trade Control Order ; -", "輸出貿易管理令", "Export Trade Control Order")
  static readonly LAW_OSHA = new LawId(100580000, "改正産業安全保健法 ; 改正OSHA ; - ; -", "改正産業安全保健法", "OSHA")
  static readonly LAW_ACT_CONCERNING_THE_SECURING_OF_SAFETY_AND_THE_OPTIMIZATION_OF_TRANSACTION_OF_LIQUEFIED_PETROLEUM_GAS = new LawId(100590000, "液化石油ガスの保安の確保及び取引の適正化に関する法律 ; - ; Act Concerning the Securing of Safety and the Optimization of Transaction of Liquefied Petroleum Gas ; -", "液化石油ガスの保安の確保及び取引の適正化に関する法律", "Act Concerning the Securing of Safety and the Optimization of Transaction of Liquefied Petroleum Gas")
  static readonly LAW_CUSTOMS_TARIFF_ACT = new LawId(100600000, "関税定率法 ; - ; Customs Tariff Act ; -", "関税定率法", "Customs Tariff Act")
  static readonly LAW_FOOD_LABELING_ACT = new LawId(100610000, "食品表示法 ; - ; Food Labeling Act ; -", "食品表示法", "Food Labeling Act")
  static readonly LAW_OPIUM_CONTROL_ACT = new LawId(100620000, "あへん法 ; - ; Opium Control Act ; -", "あへん法", "Opium Control Act")
  static readonly LAW_ACT_CONCERNING_SPECIAL_PROVISIONS_FOR_THE_NARCOTICS = new LawId(100630000, "国際的な協力の下に規制薬物に係る不正行為を助長する行為等の防止を図るための麻薬及び向精神薬取締法等の特例等に関する法律 ; 麻薬特例法 ; - ; -", "国際的な協力の下に規制薬物に係る不正行為を助長する行為等の防止を図るための麻薬及び向精神薬取締法等の特例等に関する法律", "Act Concerning Special Provisions for the Narcotics and Psychotropics Control Act, etc. and Other Matters for the Prevention of Activities Encouraging Illicit Conducts and Other Activities Involving Controlled Substances through International Cooperation")
  static readonly LAW_CANNABIS_CONTROL_ACT = new LawId(100640000, "大麻取締法 ; - ; Cannabis Control Act ; -", "大麻取締法", "Cannabis Control Act")
  static readonly LAW_HOUSEHOLD_GOODS_QUALITY_LABELING_ACT = new LawId(100650000, "家庭用品品質表示法 ; - ; Household Goods Quality Labeling Act ; -", "家庭用品品質表示法", "Household Goods Quality Labeling Act")
  static readonly LAW_HOME_APPLIANCE_RECYCLING_LAW = new LawId(100660000, "特定家庭用機器再商品化法 ; 家電リサイクル法 ; Act on Recycling of Specified Kinds of Home Appliance ; Home Appliance Recycling Law", "特定家庭用機器再商品化法", "Home Appliance Recycling Law")
  static readonly LAW_MONTREAL_PROTOCOL_ON_SUBSTANCES_THAT_DEPLETE_THE_OZONE_LAYER = new LawId(100670000, "オゾン層を破壊する物質に関するモントリオール議定書 ; モントリオール議定書 ; Montreal Protocol on Substances that Deplete the Ozone Layer ; -", "オゾン層を破壊する物質に関するモントリオール議定書", "Montreal Protocol on Substances that Deplete the Ozone Layer")
  static readonly LAW_PIC = new LawId(100680000, "ロッテルダム条約 ; - ; Prior Informed Consent ; PIC", "ロッテルダム条約", "PIC")
  static readonly LAW_ORDINANCE_ON_PREVENTION_OF_HAZARDS_DUE_TO_DUST_MINISTRY_OF_LABOUR_ORDINANCE = new LawId(100690000, "粉塵障害防止規則 ; - ; Ordinance on Prevention of Hazards Due to Dust Ministry of Labour Ordinance ; -", "粉塵障害防止規則", "")
  static readonly LAW_ACT_ON_TEMPORARY_MEASURES_CONCERNING_CUSTOMS = new LawId(100700000, "関税暫定措置法 ; - ; Act on Temporary Measures concerning Customs ; -", "関税暫定措置法", "Act on Temporary Measures concerning Customs")

  private constructor(
    readonly value: number,
    readonly text: string,
    readonly textJp: string,
    readonly textEn: string,
  ) {
    LawId._values.push(this);
  }

  static fromId(value: number): LawId {
    const res = LawId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return LawId.DEFAULT;
    }
  }

  static values(): LawId[] {
    return LawId._values;
  }
}

export class RegulationId {
  private static readonly _values: RegulationId[] = [];

  static readonly DEFAULT = new RegulationId(0, "", "", "")
  static readonly REGULATION1_LAW_ENCS_0000 = new RegulationId(200000000, "第一種特定化学物質 ; Class I Specified Chemical Substances", "第一種特定化学物質", "Class I Specified Chemical Substances")
  static readonly REGULATION1_LAW_ENCS_0001 = new RegulationId(200000001, "第二種特定化学物質 ; Class II Specified Chemical Substances", "第二種特定化学物質", "Class II Specified Chemical Substances")
  static readonly REGULATION1_LAW_ENCS_0002 = new RegulationId(200000002, "監視化学物質 ; Monitoring Chemical Substances", "監視化学物質", "Monitoring Chemical Substances")
  static readonly REGULATION1_LAW_ENCS_0003 = new RegulationId(200000003, "優先評価化学物質 ; Priority Assessment Chemical Substances", "優先評価化学物質", "Priority Assessment Chemical Substances")
  static readonly REGULATION1_LAW_ENCS_0004 = new RegulationId(200000004, "（取消）優先評価化学物質 ; Canceled Priority Assessment Chemical Substances", "（取消）優先評価化学物質", "Canceled Priority Assessment Chemical Substances")
  static readonly REGULATION1_LAW_ENCS_0005 = new RegulationId(200000005, "新規公示化学物質 ; Newly Announced Chemical Substances", "新規公示化学物質", "Newly Announced Chemical Substances")
  static readonly REGULATION1_LAW_ENCS_0006 = new RegulationId(200000006, "新規公示化学物質（2011年4月1日以降届出） ; Newly Announced Chemical Substances (notified on and after April 1, 2011)", "新規公示化学物質（2011年4月1日以降届出）", "Newly Announced Chemical Substances (notified on and after April 1, 2011)")
  static readonly REGULATION1_LAW_ENCS_0007 = new RegulationId(200000007, "新規公示化学物質（2011年3月31日以前届出） ; Newly Announced Chemical Substances (notified by March 31, 2011)", "新規公示化学物質（2011年3月31日以前届出）", "Newly Announced Chemical Substances (notified by March 31, 2011)")
  static readonly REGULATION1_LAW_ENCS_0008 = new RegulationId(200000008, "既存化学物質 ; Existing Chemical Substances", "既存化学物質", "Existing Chemical Substances")
  static readonly REGULATION1_LAW_ENCS_0009 = new RegulationId(200000009, "旧第二種監視化学物質 ; Type II Monitoring Chemical Substances (before amendment)", "旧第二種監視化学物質", "Type II Monitoring Chemical Substances (before amendment)")
  static readonly REGULATION1_LAW_ENCS_0010 = new RegulationId(200000010, "旧第三種監視化学物質 ; Type III Monitoring Chemical Substances (before amendment)", "旧第三種監視化学物質", "Type III Monitoring Chemical Substances (before amendment)")
  static readonly REGULATION1_LAW_ENCS_0011 = new RegulationId(200000011, "製造輸入量の届出を要しない物質（届出不要物質） ; Chemical Substances exempted from notification of manufacturing or import amount", "製造輸入量の届出を要しない物質（届出不要物質）", "Chemical Substances exempted from notification of manufacturing or import amount")
  static readonly REGULATION1_LAW_PRTR_0000 = new RegulationId(200010000, "指定化学物質", "指定化学物質", "")
  static readonly REGULATION1_LAW_PRTR_0001 = new RegulationId(200010001, "第一種指定化学物質 ; Class I", "第一種指定化学物質", "Class I")
  static readonly REGULATION1_LAW_PRTR_0002 = new RegulationId(200010002, "第二種指定化学物質 ; Class II", "第二種指定化学物質", "Class II")
  static readonly REGULATION1_LAW_PRTR_0003 = new RegulationId(200010003, "特定第一種指定化学物質 ; Specified Class I", "特定第一種指定化学物質", "Specified Class I")
  static readonly REGULATION1_LAW_PRTR_0004 = new RegulationId(200010004, "2023年3月31日まで　第一種指定化学物質 ; Class I (notified by March 31, 2023)", "2023年3月31日まで　第一種指定化学物質", "Class I (notified by March 31, 2023)")
  static readonly REGULATION1_LAW_PRTR_0005 = new RegulationId(200010005, "2023年3月31日まで　第二種指定化学物質 ; Class II (notified by March 31, 2023)", "2023年3月31日まで　第二種指定化学物質", "Class II (notified by March 31, 2023)")
  static readonly REGULATION1_LAW_PRTR_0006 = new RegulationId(200010006, "2023年3月31日まで　特定第一種指定化学物質 ; Specified Class I (notified by March 31, 2023)", "2023年3月31日まで　特定第一種指定化学物質", "Specified Class I (notified by March 31, 2023)")
  static readonly REGULATION1_LAW_PRTR_0007 = new RegulationId(200010007, "2023年4月1日から　第一種指定化学物質 ; Class I (notified on and after April 1, 2023)", "2023年4月1日から　第一種指定化学物質", "Class I (notified on and after April 1, 2023)")
  static readonly REGULATION1_LAW_PRTR_0008 = new RegulationId(200010008, "2023年4月1日から　第二種指定化学物質 ; Class II (notified on and after April 1, 2023)", "2023年4月1日から　第二種指定化学物質", "Class II (notified on and after April 1, 2023)")
  static readonly REGULATION1_LAW_PRTR_0009 = new RegulationId(200010009, "2023年4月1日から　特定第一種指定化学物質 ; Specified Class I (notified on and after April 1, 2023)", "2023年4月1日から　特定第一種指定化学物質", "Specified Class I (notified on and after April 1, 2023)")
  static readonly REGULATION1_LAW_PRTR_0010 = new RegulationId(200010010, "2023年3月31日まで", "2023年3月31日まで", "2023年3月31日まで")
  static readonly REGULATION1_LAW_PRTR_0011 = new RegulationId(200010011, "2023年4月1日から", "2023年4月1日から", "2023年4月1日から")
  static readonly REGULATION1_LAW_ISHL_0000 = new RegulationId(200020000, "既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)", "既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)", "Existing Chemical Substances (including Newly Announced Chemical Substances)")
  static readonly REGULATION1_LAW_ISHL_0001 = new RegulationId(200020001, "新規名称公表化学物質 ; Newly Announced Chemical Substances", "新規名称公表化学物質", "Newly Announced Chemical Substances")
  static readonly REGULATION1_LAW_ISHL_0002 = new RegulationId(200020002, "製造等が禁止される有害物等 ; Chemical Substances Prohibited to Manufacturing, etc", "製造等が禁止される有害物等", "Chemical Substances Prohibited to Manufacturing, etc")
  static readonly REGULATION1_LAW_ISHL_0003 = new RegulationId(200020003, "製造の許可を受けるべき有害物 ; Chemical Substances Requiring Permission for Manufacture, etc", "製造の許可を受けるべき有害物", "Chemical Substances Requiring Permission for Manufacture, etc")
  static readonly REGULATION1_LAW_ISHL_0004 = new RegulationId(200020004, "表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条 ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.", "表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条", "Chemical Substances Requiring Labeling and Delivery of Documents, etc.")
  static readonly REGULATION1_LAW_ISHL_0005 = new RegulationId(200020005, "第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質） ; Guidelines for Carcinogenic Substances", "第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質）", "Guidelines for Carcinogenic Substances")
  static readonly REGULATION1_LAW_ISHL_0006 = new RegulationId(200020006, "危険物 ; Dangerous", "危険物", "危険物 ; Dangerous")
  static readonly REGULATION1_LAW_ISHL_0007 = new RegulationId(200020007, "特定化学物質障害予防規則（特定化学物質等・特化則） ; Specified Chemical Substances", "特定化学物質障害予防規則（特定化学物質等・特化則）", "Specified Chemical Substances")
  static readonly REGULATION1_LAW_ISHL_0008 = new RegulationId(200020008, "有機溶剤中毒予防規則（有機溶剤等・有機則） ; Ordinance on Prevention of Organic Solvent Poisoning", "有機溶剤中毒予防規則（有機溶剤等・有機則）", "Ordinance on Prevention of Organic Solvent Poisoning")
  static readonly REGULATION1_LAW_ISHL_0009 = new RegulationId(200020009, "強い変異原性が認められた化学物質（変異原性:57条の4） ; Strong Mutagenic Chemical Substances", "強い変異原性が認められた化学物質（変異原性:57条の4）", "Strong Mutagenic Chemical Substances")
  static readonly REGULATION1_LAW_ISHL_0010 = new RegulationId(200020010, "変異原性が認められた化学物質（変異原性:57条の5） ; Mutagenic Chemical Substances", "変異原性が認められた化学物質（変異原性:57条の5）", "Mutagenic Chemical Substances")
  static readonly REGULATION1_LAW_ISHL_0011 = new RegulationId(200020011, "変異原性が認められた化学物質（変異原性:57条の5）既存化学物質 ; Mutagenic Chemical Substances", "変異原性が認められた化学物質（変異原性:57条の5）既存化学物質", "Mutagenic Chemical Substances")
  static readonly REGULATION1_LAW_ISHL_0012 = new RegulationId(200020012, "変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質 ; Mutagenic Chemical Substances", "変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質", "Mutagenic Chemical Substances")
  static readonly REGULATION1_LAW_ISHL_0013 = new RegulationId(200020013, "鉛等（鉛中毒予防規則） ; Ordinance on Prevention of Lead Poisoning", "鉛等（鉛中毒予防規則）", "Ordinance on Prevention of Lead Poisoning")
  static readonly REGULATION1_LAW_ISHL_0014 = new RegulationId(200020014, "四アルキル鉛等（四アルキル鉛中毒予防規則） ; Ordinance on Prevention of Tetraalkyl Lead Poisoning, etc", "四アルキル鉛等（四アルキル鉛中毒予防規則）", "Ordinance on Prevention of Tetraalkyl Lead Poisoning, etc")
  static readonly REGULATION1_LAW_ISHL_0015 = new RegulationId(200020015, "作業環境評価基準で定める管理濃度 ; Administrative Control Levels of Working Environment Evaluation Standards", "作業環境評価基準で定める管理濃度", "Administrative Control Levels of Working Environment Evaluation Standards")
  static readonly REGULATION1_LAW_ISHL_0016 = new RegulationId(200020016, "粉塵障害防止規則 ; Ordinance on Prevention of Hazards due to Dust", "粉塵障害防止規則", "Ordinance on Prevention of Hazards due to Dust")
  static readonly REGULATION1_LAW_ISHL_0017 = new RegulationId(200020017, "腐食性液体 ; Corrosive Liquids", "腐食性液体", "Corrosive Liquids")
  static readonly REGULATION1_LAW_ISHL_0018 = new RegulationId(200020018, "健康診断対象物質 ; Substances Subject to Medical Examination", "健康診断対象物質", "Substances Subject to Medical Examination")
  static readonly REGULATION1_LAW_ISHL_0019 = new RegulationId(200020019, "酸素欠乏症防止規則 ; Ordinance on Prevention of Anoxia", "酸素欠乏症防止規則", "Ordinance on Prevention of Anoxia")
  static readonly REGULATION1_LAW_ISHL_0020 = new RegulationId(200020020, "事務所衛生基準規則 ; Ordinance on Health Standards in the Office", "事務所衛生基準規則", "Ordinance on Health Standards in the Office")
  static readonly REGULATION1_LAW_ISHL_0021 = new RegulationId(200020021, "リスクアセスメント対象物質 ; Substances requiring Risk Assessment", "リスクアセスメント対象物質", "Substances requiring Risk Assessment")
  static readonly REGULATION1_LAW_ISHL_0022 = new RegulationId(200020022, "危険有害化学物質等(規則第24条の14)", "危険有害化学物質等(規則第24条の14)", "危険有害化学物質等(規則第24条の14)")
  static readonly REGULATION1_LAW_ISHL_0023 = new RegulationId(200020023, "特定危険有害化学物質等(規則第24条の15)", "特定危険有害化学物質等(規則第24条の15)", "特定危険有害化学物質等(規則第24条の15)")
  static readonly REGULATION1_LAW_ISHL_0024 = new RegulationId(200020024, "皮膚吸収性有害物質 ; Skin Absorbable Hazardous Substances", "皮膚吸収性有害物質", "Skin Absorbable Hazardous Substances")
  static readonly REGULATION1_LAW_ISHL_0025 = new RegulationId(200020025, "がん原性物質（作業記録等の30年保存対象物質） ; Carcinogenicity", "がん原性物質（作業記録等の30年保存対象物質）", "Carcinogenicity")
  static readonly REGULATION1_LAW_ISHL_0026 = new RegulationId(200020026, "名称公表化学物質 ; Existing Chemical Substances", "名称公表化学物質", "Existing Chemical Substances")
  static readonly REGULATION1_LAW_ISHL_0027 = new RegulationId(200020027, "がん原性に係る指針対象物質（健康障害を防止するための指針） ; Guidelines for Carcinogenic Substances", "がん原性に係る指針対象物質（健康障害を防止するための指針）", "Guidelines for Carcinogenic Substances")
  static readonly REGULATION1_LAW_ISHL_0028 = new RegulationId(200020028, "特定化学物質等（特化則） ; Specified Chemical Substances", "特定化学物質等（特化則）", "Specified Chemical Substances")
  static readonly REGULATION1_LAW_ISHL_0029 = new RegulationId(200020029, "第一類特定化学物質 ; Class I", "第一類特定化学物質", "Class I")
  static readonly REGULATION1_LAW_ISHL_0030 = new RegulationId(200020030, "第二類特定化学物質 ; Class II", "第二類特定化学物質", "Class II")
  static readonly REGULATION1_LAW_ISHL_0031 = new RegulationId(200020031, "第三類特定化学物質 ; Class III", "第三類特定化学物質", "Class III")
  static readonly REGULATION1_LAW_ISHL_0032 = new RegulationId(200020032, "危険有害化学物質等(規則第24条の14)", "危険有害化学物質等(規則第24条の14)", "危険有害化学物質等(規則第24条の14)")
  static readonly REGULATION1_LAW_ISHL_0033 = new RegulationId(200020033, "特定危険有害化学物質等(規則第24条の15)", "特定危険有害化学物質等(規則第24条の15)", "特定危険有害化学物質等(規則第24条の15)")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0000 = new RegulationId(200030000, "有機シアン化合物から除かれるもの ; Substances Excluded from Organic Cyanide Compounds", "有機シアン化合物から除かれるもの", "Substances Excluded from Organic Cyanide Compounds")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0001 = new RegulationId(200030001, "毒物（法令） ; Poisonous Substances", "毒物（法令）", "Poisonous Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0002 = new RegulationId(200030002, "毒物（政令） ; Poisonous Substances", "毒物（政令）", "Poisonous Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0003 = new RegulationId(200030003, "劇物（法令） ; Deleterious Substances", "劇物（法令）", "Deleterious Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0004 = new RegulationId(200030004, "劇物（政令） ; Deleterious Substances", "劇物（政令）", "Deleterious Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0005 = new RegulationId(200030005, "特定毒物（法令） ; Specified Poisonous Substances", "特定毒物（法令）", "Specified Poisonous Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0006 = new RegulationId(200030006, "特定毒物（政令） ; Specified Poisonous Substances", "特定毒物（政令）", "Specified Poisonous Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0007 = new RegulationId(200030007, "法律・毒物／政令・毒物 ; Poisonous Substances", "法律・毒物／政令・毒物", "Poisonous Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0008 = new RegulationId(200030008, "法律・劇物／政令・劇物 ; Deleterious Substances", "法律・劇物／政令・劇物", "Deleterious Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0009 = new RegulationId(200030009, "法律・特定毒物／政令・特定毒物 ; Specified Poisonous Substances", "法律・特定毒物／政令・特定毒物", "Specified Poisonous Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0010 = new RegulationId(200030010, "毒物 ; Poisonous Substances", "毒物", "Poisonous Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0011 = new RegulationId(200030011, "劇物 ; Deleterious Substances", "劇物", "Deleterious Substances")
  static readonly REGULATION1_LAW_POISONOUS_AND_DELETERIOUS_SUBSTANCES_CONTROL_ACT_0012 = new RegulationId(200030012, "特定毒物 ; Specified Poisonous Substances", "特定毒物", "Specified Poisonous Substances")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0000 = new RegulationId(200040000, "第1類 ; Category1", "第1類", "Category1")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0001 = new RegulationId(200040001, "第2類 ; Category2", "第2類", "Category2")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0002 = new RegulationId(200040002, "第3類 ; Category3", "第3類", "Category3")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0003 = new RegulationId(200040003, "第4類 ; Category4", "第4類", "Category4")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0004 = new RegulationId(200040004, "第5類 ; Category5", "第5類", "Category5")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0005 = new RegulationId(200040005, "第6類 ; Category6", "第6類", "Category6")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0007 = new RegulationId(200040007, "指定可燃物 ; Specified Combustibles", "指定可燃物", "Specified Combustibles")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0008 = new RegulationId(200040008, "貯蔵等の届出を要する物質（法第9条の3） ; Article 9-3 Substances requiring notification of storage", "貯蔵等の届出を要する物質（法第9条の3）", "Article 9-3 Substances requiring notification of storage")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0009 = new RegulationId(200040009, "火災予防条例 ; Fire Prevention Ordinance", "火災予防条例", "Fire Prevention Ordinance")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0010 = new RegulationId(200040010, "危険等級 I ; Hazard Class 1", "危険等級 I", "Hazard Class 1")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0011 = new RegulationId(200040011, "危険等級 II ; Hazard Class 2", "危険等級 II", "Hazard Class 2")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0012 = new RegulationId(200040012, "危険等級 III ; Hazard Class 3", "危険等級 III", "Hazard Class 3")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0013 = new RegulationId(200040013, "危険等級 - 非該当 ; Non Hazard Class", "危険等級 - 非該当", "Non Hazard Class")
  static readonly REGULATION1_LAW_FIRE_SERVICE_ACT_0014 = new RegulationId(200040014, "非危険物 ; Non-Hazardous Material", "非危険物", "Non-Hazardous Material")
  static readonly REGULATION1_LAW_FOREIGN_EXCHANGE_AND_FOREIGN_TRADE_ACT_0000 = new RegulationId(200050000, "輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制 ; Catch-All Controls (Export Trade Control Order Article 1 Appended table 1)", "輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制", "Catch-All Controls (Export Trade Control Order Article 1 Appended table 1)")
  static readonly REGULATION1_LAW_FOREIGN_EXCHANGE_AND_FOREIGN_TRADE_ACT_0001 = new RegulationId(200050001, "輸出貿易管理令別表第二 輸出の承認 ; Export Trade Control Appended Table 2 (Export Approval)", "輸出貿易管理令別表第二 輸出の承認", "Export Trade Control Appended Table 2 (Export Approval)")
  static readonly REGULATION1_LAW_ACT_ON_THE_PROTECTION_OF_THE_OZONE_LAYER_0000 = new RegulationId(200060000, "特定物質 ; Specified substance", "特定物質", "Specified substance")
  static readonly REGULATION1_LAW_ACT_ON_THE_PROTECTION_OF_THE_OZONE_LAYER_0001 = new RegulationId(200060001, "特定物質代替物質 ; Alternatives", "特定物質代替物質", "Alternatives")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0000 = new RegulationId(200070000, "ばい煙（有害物質） ; Soot and Smoke (Hazardous Substances)", "ばい煙（有害物質）", "Soot and Smoke (Hazardous Substances)")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0001 = new RegulationId(200070001, "ばい煙 ; Soot and Smoke", "ばい煙", "Soot and Smoke")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0002 = new RegulationId(200070002, "揮発性有機化合物（VOC） ; Volatile Organic Compound (VOC)", "揮発性有機化合物（VOC）", "Volatile Organic Compound (VOC)")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0003 = new RegulationId(200070003, "VOCの除外物質 ; VOC Excluded Substances", "VOCの除外物質", "VOC Excluded Substances")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0004 = new RegulationId(200070004, "特定粉じん ; Specified Particulates", "特定粉じん", "Specified Particulates")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0005 = new RegulationId(200070005, "水銀等 ; Mercury and Its Compounds", "水銀等", "Mercury and Its Compounds")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0006 = new RegulationId(200070006, "有害大気汚染物質（優先取組） ; Hazardous Air Pollutant (Priority Chemicals)", "有害大気汚染物質（優先取組）", "Hazardous Air Pollutant (Priority Chemicals)")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0007 = new RegulationId(200070007, "有害大気汚染物質（指定物質） ; Hazardous Air Pollutant (Designated Substance)", "有害大気汚染物質（指定物質）", "Hazardous Air Pollutant (Designated Substance)")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0008 = new RegulationId(200070008, "有害大気汚染物質 ; Hazardous Air Pollutant", "有害大気汚染物質", "Hazardous Air Pollutant")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0009 = new RegulationId(200070009, "自動車排出ガス ; Automobile Exhaust", "自動車排出ガス", "Automobile Exhaust")
  static readonly REGULATION1_LAW_AIR_POLLUTION_CONTROL_ACT_0010 = new RegulationId(200070010, "特定物質 ; Specified Substance", "特定物質", "Specified Substance")
  static readonly REGULATION1_LAW_WATER_POLLUTION_PREVENTION_ACT_0000 = new RegulationId(200080000, "有害物質 ; Harmful Substances", "有害物質", "Harmful Substances")
  static readonly REGULATION1_LAW_WATER_POLLUTION_PREVENTION_ACT_0001 = new RegulationId(200080001, "指定物質 ; Designated Substances", "指定物質", "Designated Substances")
  static readonly REGULATION1_LAW_WATER_POLLUTION_PREVENTION_ACT_0002 = new RegulationId(200080002, "排出規制 ; Effluent Regulation", "排出規制", "Effluent Regulation")
  static readonly REGULATION1_LAW_WATER_POLLUTION_PREVENTION_ACT_0003 = new RegulationId(200080003, "油分排出規制 ; Oil Effluent Regulation", "油分排出規制", "Oil Effluent Regulation")
  static readonly REGULATION1_LAW_WATER_POLLUTION_PREVENTION_ACT_0004 = new RegulationId(200080004, "個別輸送（個品運送） ; Individual Transportation", "個別輸送（個品運送）", "Individual Transportation")
  static readonly REGULATION1_LAW_WATER_POLLUTION_PREVENTION_ACT_0005 = new RegulationId(200080005, "個品運送P ; Individual Transportation P", "個品運送P", "Individual Transportation P")
  static readonly REGULATION1_LAW_SOIL_CONTAMINATION_COUNTERMEASURES_ACT_0000 = new RegulationId(200090000, "特定有害物質 ; Designated Hazardous Substances", "特定有害物質", "Designated Hazardous Substances")
  static readonly REGULATION1_LAW_SOIL_CONTAMINATION_COUNTERMEASURES_ACT_0001 = new RegulationId(200090001, "第一種特定有害物質 ; Class 1 Designated Hazardous Substances", "第一種特定有害物質", "Class 1 Designated Hazardous Substances")
  static readonly REGULATION1_LAW_SOIL_CONTAMINATION_COUNTERMEASURES_ACT_0002 = new RegulationId(200090002, "第二種特定有害物質 ; Class 2 Designated Hazardous Substances", "第二種特定有害物質", "Class 2 Designated Hazardous Substances")
  static readonly REGULATION1_LAW_SOIL_CONTAMINATION_COUNTERMEASURES_ACT_0003 = new RegulationId(200090003, "第三種特定有害物質 ; Class 3 Designated Hazardous Substances", "第三種特定有害物質", "Class 3 Designated Hazardous Substances")
  static readonly REGULATION1_LAW_FOOD_SANITATION_ACT_0000 = new RegulationId(200100000, "基ポリマー（プラスチック） ; Base polymers (Plastics)", "基ポリマー（プラスチック）", "Base polymers (Plastics)")
  static readonly REGULATION1_LAW_FOOD_SANITATION_ACT_0001 = new RegulationId(200100001, "基ポリマー（コーティング等） ;  Base polymers (Coatings)", "基ポリマー（コーティング等）", "Base polymers (Coatings)")
  static readonly REGULATION1_LAW_FOOD_SANITATION_ACT_0002 = new RegulationId(200100002, "基ポリマー（微量モノマー） ; Base polymers (Trace amount monomer)", "基ポリマー（微量モノマー）", "Base polymers (Trace amount monomer)")
  static readonly REGULATION1_LAW_FOOD_SANITATION_ACT_0003 = new RegulationId(200100003, "基ポリマー ; Base polymers", "基ポリマー", "Base polymers")
  static readonly REGULATION1_LAW_FOOD_SANITATION_ACT_0004 = new RegulationId(200100004, "添加剤 ; Additives", "添加剤", "Additives")
  static readonly REGULATION1_LAW_FOOD_SANITATION_ACT_0005 = new RegulationId(200100005, "指定添加物 ; Additives", "指定添加物", "Additives")
  static readonly REGULATION1_LAW_FOOD_SANITATION_ACT_0006 = new RegulationId(200100006, "人の健康を損なう恐れのない添加物 ; Additives", "人の健康を損なう恐れのない添加物", "Additives")
  static readonly REGULATION1_LAW_FOOD_SANITATION_ACT_0007 = new RegulationId(200100007, "食品包装として使用する場合", "食品包装として使用する場合", "食品包装として使用する場合")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0000 = new RegulationId(200110000, "有害液体物質（Z類物質） ; Harmful Liquid Substances (Z)", "有害液体物質（Z類物質）", "Harmful Liquid Substances (Z)")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0001 = new RegulationId(200110001, "火薬類 ; Explosives", "火薬類", "Explosives")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0002 = new RegulationId(200110002, "高圧ガス ; High-pressure gases", "高圧ガス", "High-pressure gases")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0003 = new RegulationId(200110003, "引火性液体類 ; Inflammable liquids", "引火性液体類", "Inflammable liquids")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0004 = new RegulationId(200110004, "可燃性物質類 ; Flammable substances", "可燃性物質類", "Flammable substances")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0005 = new RegulationId(200110005, "酸化性物質類 ; Oxidizing Substances", "酸化性物質類", "Oxidizing Substances")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0006 = new RegulationId(200110006, "毒物類 ; Poisons", "毒物類", "Poisons")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0007 = new RegulationId(200110007, "放射性物質等 ; Radioactive substances", "放射性物質等", "Radioactive substances")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0008 = new RegulationId(200110008, "腐食性物質 ; Corrosive substances", "腐食性物質", "Corrosive substances")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0009 = new RegulationId(200110009, "有害性物質 ; Toxic substances", "有害性物質", "Toxic substances")
  static readonly REGULATION1_LAW_ACT_ON_PREVENTION_OF_MARINE_POLLUTION_0010 = new RegulationId(200110010, "危険物船舶運送及び貯蔵規則（危規則）; Regulations for the Carriage and Storage of Dangerous Goods in Ship", "危険物船舶運送及び貯蔵規則（危規則）; Regulations for the Carriage and Storage of Dangerous Goods in Ship", "Regulations for the Carriage and Storage of Dangerous Goods in Ship")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0000 = new RegulationId(200130000, "第１号　火薬類 ; Class. 1 Explosives", "第１号　火薬類", "Class. 1 Explosives")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0001 = new RegulationId(200130001, "第２号　高圧ガス（引火性ガス、毒性ガス、その他のガス） ; Class. 2 High pressure gases (flammable gases, toxic gases, other gases)", "第２号　高圧ガス（引火性ガス、毒性ガス、その他のガス）", "Class. 2 High pressure gases (flammable gases, toxic gases, other gases)")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0002 = new RegulationId(200130002, "第３号　引火性液体 ; Class. 3 Inflammable liquids", "第３号　引火性液体", "Class. 3 Inflammable liquids")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0003 = new RegulationId(200130003, "第４号　可燃性物質類（可燃性物質、自然発火性物質、水反応可燃性物質） ; Class. 4 Combustible substances (combustible substances, spontaneous combustible substances, water-reactive combustible substances)", "第４号　可燃性物質類（可燃性物質、自然発火性物質、水反応可燃性物質）", "Class. 4 Combustible substances (combustible substances, spontaneous combustible substances, water-reactive combustible substances)")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0004 = new RegulationId(200130004, "第５号　酸化性物質類（酸化性物質、有機過酸化物） ; Class. 5 Oxidizing substances (oxidizing substances, organic peroxides)", "第５号　酸化性物質類（酸化性物質、有機過酸化物）", "Class. 5 Oxidizing substances (oxidizing substances, organic peroxides)")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0005 = new RegulationId(200130005, "第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)", "第６号　毒物類（毒物、病毒を移しやすい物質）", " Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0006 = new RegulationId(200130006, "第７号　放射性物質等 ; Class. 7 Radioactive substances, etc.", "第７号　放射性物質等", "Class. 7 Radioactive substances, etc.")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0007 = new RegulationId(200130007, "第８号　腐食性物質 ; Class. 8 Corrosive substances", "第８号　腐食性物質", "Class. 8 Corrosive substances")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0008 = new RegulationId(200130008, "第９号　その他の有害物件 ; Class. 9 Other harmful substances", "第９号　その他の有害物件", "Class. 9 Other harmful substances")
  static readonly REGULATION1_LAW_CIVIL_AERONAUTICS_ACT_0009 = new RegulationId(200130009, "第１０号　凶器 ; Class. 10 Weapons", "第１０号　凶器", "Class. 10 Weapons")
  static readonly REGULATION1_LAW_PORT_REGULATIONS_ACT_0000 = new RegulationId(200140000, "その他の危険物・腐食性物質 ; Other Harmful or Corrosive Substances", "その他の危険物・腐食性物質", "Other Harmful or Corrosive Substances")
  static readonly REGULATION1_LAW_WASTE_MANAGEMENT_AND_PUBLIC_CLEANSING_ACT_0000 = new RegulationId(200150000, "特別管理産業廃棄物 ; Specially Controlled Industrial Waste", "特別管理産業廃棄物", "Specially Controlled Industrial Waste")
  static readonly REGULATION1_LAW_WASTE_MANAGEMENT_AND_PUBLIC_CLEANSING_ACT_0001 = new RegulationId(200150001, "産業廃棄物 ; Industrial waste", "産業廃棄物", "Industrial waste")
  static readonly REGULATION1_LAW_ACT_ON_THE_CONTROL_OF_HOUSEHOLD_PRODUCTS_CONTAINING_HARMFUL_SUBSTANCES_0000 = new RegulationId(200170000, "有害物質 ; Hazardous Substances", "有害物質", "Hazardous Substances")
  static readonly REGULATION1_LAW_ACT_ON_THE_CONTROL_OF_HOUSEHOLD_PRODUCTS_CONTAINING_HARMFUL_SUBSTANCES_0001 = new RegulationId(200170001, "特定芳香族アミン ; Specific Aromatic Amine", "特定芳香族アミン", "Specific Aromatic Amine")
  static readonly REGULATION1_LAW_WATER_SUPPLY_ACT_0000 = new RegulationId(200230000, "有害物質 ; Harmful Substances", "有害物質", "Harmful Substances")
  static readonly REGULATION1_LAW_SEWERAGE_ACT_0000 = new RegulationId(200240000, "鉱油類排出規制 ; Mineral oil emission regulations", "鉱油類排出規制", "Mineral oil emission regulations")
  static readonly REGULATION1_LAW_LABOR_STANDARDS_ACT_0000 = new RegulationId(200250000, "エポキシ樹脂の硬化剤による健康障害防止", "エポキシ樹脂の硬化剤による健康障害防止", "エポキシ樹脂の硬化剤による健康障害防止")
  static readonly REGULATION2_LAW_ISHL_0000 = new RegulationId(300020000, "発火性 ; Ignitable", "発火性", "Ignitable")
  static readonly REGULATION2_LAW_ISHL_0001 = new RegulationId(300020001, "酸化性 ; Oxidizing", "酸化性", "Oxidizing")
  static readonly REGULATION2_LAW_ISHL_0002 = new RegulationId(300020002, "可燃性ガス ; Flammable Gas", "可燃性ガス", "Flammable Gas")
  static readonly REGULATION2_LAW_ISHL_0003 = new RegulationId(300020003, "引火性 ; Dangerous Substances_Flammable", "引火性", "Dangerous Substances_Flammable")
  static readonly REGULATION2_LAW_ISHL_0004 = new RegulationId(300020004, "第一類特定化学物質 ; Class I", "第一類特定化学物質", "Class I")
  static readonly REGULATION2_LAW_ISHL_0005 = new RegulationId(300020005, "第二類特定化学物質 ; Class II", "第二類特定化学物質", "Class II")
  static readonly REGULATION2_LAW_ISHL_0006 = new RegulationId(300020006, "第三類特定化学物質 ; Class III", "第三類特定化学物質", "Class III")
  static readonly REGULATION2_LAW_ISHL_0007 = new RegulationId(300020007, "第一種有機溶剤 ; Class I", "第一種有機溶剤", "Class I")
  static readonly REGULATION2_LAW_ISHL_0008 = new RegulationId(300020008, "第二種有機溶剤 ; Class II", "第二種有機溶剤", "Class II")
  static readonly REGULATION2_LAW_ISHL_0009 = new RegulationId(300020009, "第三種有機溶剤 ; Class III", "第三種有機溶剤", "Class III")
  static readonly REGULATION2_LAW_ISHL_0010 = new RegulationId(300020010, "既存化学物質 ; Strong Mutagenic Chemical Substances_Existing Chemical Substances", "既存化学物質", "Strong Mutagenic Chemical Substances_Existing Chemical Substances")
  static readonly REGULATION2_LAW_ISHL_0011 = new RegulationId(300020011, "新規届出化学物質 ; Newly Announced Chemical Substances", "新規届出化学物質", "Newly Announced Chemical Substances")
  static readonly REGULATION2_LAW_ISHL_0012 = new RegulationId(300020012, "爆発性 ; Explosive", "爆発性", "Explosive")
  static readonly REGULATION2_LAW_FIRE_SERVICE_ACT_0001 = new RegulationId(300040001, "自己反応性物質 ; Self-Reactive Substances", "自己反応性物質", "Self-Reactive Substances")
  static readonly REGULATION2_LAW_FIRE_SERVICE_ACT_0002 = new RegulationId(300040002, "酸化性固体 ; Oxidizing Solids", "酸化性固体", "Oxidizing Solids")
  static readonly REGULATION2_LAW_FIRE_SERVICE_ACT_0003 = new RegulationId(300040003, "酸化性液体 ; Oxidizing Liquids", "酸化性液体", "Oxidizing Liquids")
  static readonly REGULATION2_LAW_FIRE_SERVICE_ACT_0004 = new RegulationId(300040004, "可燃性固体 ; Flammable Solids", "可燃性固体", "Flammable Solids")
  static readonly REGULATION2_LAW_FIRE_SERVICE_ACT_0005 = new RegulationId(300040005, "引火性液体 ; Flammable Liquids", "引火性液体", "Flammable Liquids")
  static readonly REGULATION2_LAW_FIRE_SERVICE_ACT_0000 = new RegulationId(300040000, "自然発火性及び禁水性物質 ; Pyrophoric And Water-Prohibiting Substances", "自然発火性及び禁水性物質", "Pyrophoric And Water-Prohibiting Substances")
  static readonly REGULATION2_LAW_CIVIL_AERONAUTICS_ACT_0000 = new RegulationId(300130000, "施行規則第194条危険物告示別表第1", "施行規則第194条危険物告示別表第1", "施行規則第194条危険物告示別表第1")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0000 = new RegulationId(400040000, "第1種 ; Class1", "第1種", "Class1")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0001 = new RegulationId(400040001, "第2種 ; Class2", "第2種", "Class2")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0002 = new RegulationId(400040002, "第3種 ; Class3", "第3種", "Class3")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0003 = new RegulationId(400040003, "特殊引火物 ; Special Inflammable Materials", "特殊引火物", "Special Inflammable Materials")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0004 = new RegulationId(400040004, "アルコール類 ; Alcohols", "アルコール類", "Alcohols")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0005 = new RegulationId(400040005, "第1石油類 ; Class I Petroleums", "第1石油類", "Class I Petroleums")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0006 = new RegulationId(400040006, "第2石油類 ; Class II Petroleums", "第2石油類", "Class II Petroleums")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0007 = new RegulationId(400040007, "第3石油類 ; Class III Petroleums", "第3石油類", "Class III Petroleums")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0008 = new RegulationId(400040008, "第4石油類 ; Class IV Petroleums", "第4石油類", "Class IV Petroleums")
  static readonly REGULATION3_LAW_FIRE_SERVICE_ACT_0009 = new RegulationId(400040009, "動植物油類 ; Oil Extracted From Plants And Animals", "動植物油類", "Oil Extracted From Plants And Animals")
  static readonly REGULATION4_LAW_FIRE_SERVICE_ACT_0000 = new RegulationId(500040000, "非水溶性 ; Water-Insoluble", "非水溶性", "Water-Insoluble")
  static readonly REGULATION4_LAW_FIRE_SERVICE_ACT_0001 = new RegulationId(500040001, "水溶性 ; Water-Soluble", "水溶性", "Water-Soluble")

  private constructor(
    readonly value: number,
    readonly text: string,
    readonly textJp: string,
    readonly textEn: string,
  ) {
    RegulationId._values.push(this);
  }

  static fromId(value: number): RegulationId {
    const res = RegulationId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return RegulationId.DEFAULT;
    }
  }

  static values(): RegulationId[] {
    return RegulationId._values;
  }
}

export class CompositionId {
  private static readonly _values: CompositionId[] = [];

  static readonly DEFAULT = new CompositionId(0, 'なし ; None', 'なし', ' None')
  static readonly SUBSTANCE = new CompositionId(100, '単一製品・化学物質 ; Substance', '単一製品・化学物質', 'Substance')
  static readonly MIXTURES = new CompositionId(101, '混合物 ; Mixtures (preparation)', '混合物', 'Mixtures (preparation)')
  static readonly UVCB = new CompositionId(102, 'UVCB物質 ; UVCB', 'UVCB物質', 'UVCB')

  private constructor(
    readonly value: number,
    readonly text: string,
    readonly textJp: string,
    readonly textEn: string,
  ) {
    CompositionId._values.push(this);
  }

  static fromId(value: number): CompositionId {
    const res = CompositionId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return CompositionId.DEFAULT;
    }
  }

  static values(): CompositionId[] {
    return CompositionId._values;
  }
}