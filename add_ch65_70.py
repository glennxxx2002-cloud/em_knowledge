#!/usr/bin/env python3
"""新增教科書章節 65-70 到 guidelines 資料表"""
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "em_knowledge"),
    "user": os.getenv("DB_USER", os.environ.get("USER", "postgres")),
    "password": os.getenv("DB_PASSWORD", ""),
}

CHAPTERS = [
    {
        "title": "Avoiding Common Errors in the ED - Ch.65: Pitfalls in Hypertensive Emergencies",
        "title_zh": "第65章：高血壓急症的陷阱",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Lauren M. Hunter, Aaron M. Blackshaw

【定義】高血壓急症 = 顯著升高的血壓 + 新發或惡化的器官損傷（end-organ damage）
- 常用閾值：BP >180/120 或 MAP >135
- 重點：絕對數值不如以下重要：患者基礎BP、BP上升速率、症狀表現
- 最常見表現：急性心衰合併肺水腫 → 其次：缺血性腦中風、ACS、腦出血、急性主動脈症候群、高血壓性腦病

【常見誘因】
- 最常見：降壓藥物不規律使用
- 其他：高鈉飲食、焦慮/恐慌、嚴重疼痛、尿瀦留
- 戒斷：酒精、benzodiazepines、clonidine、baclofen、tizanidine
- 藥物誘發：NSAIDs、去鼻充血劑、興奮劑、糖皮質素、calcineurin inhibitors（tacrolimus/cyclosporine）、古柯鹼、甲基安非他命

【血壓控制目標（依病況）】
┌─────────────────────────────┬───────────────────────────┬────────────────────────────────────────────┐
│ 病況                         │ 目標BP                     │ 第一線用藥                                │
├─────────────────────────────┼───────────────────────────┼────────────────────────────────────────────┤
│ 缺血性腦中風（未溶栓）        │ <220/120                   │ Labetalol、Nicardipine、Clevidipine        │
│ 缺血性腦中風（溶栓前）        │ ≤185/110                   │ Labetalol、Nicardipine、Clevidipine        │
│ 缺血性腦中風（溶栓後）        │ ≤180/105                   │ 同上                                       │
│ 腦出血（初始SBP 150-220）    │ SBP<140（無慢性高血壓）    │ Labetalol、Nicardipine、Clevidipine        │
│ 腦出血（初始SBP>220）        │ SBP<220                    │ Labetalol、Nicardipine、Clevidipine        │
│ 高血壓性腦病                  │ MAP降低20-25%              │ Labetalol、Nicardipine                     │
│ 子癲前症/子癲症               │ 130-150/80-100             │ Labetalol、Hydralazine、Nifedipine、MgSO4 │
│ 主動脈剝離                    │ SBP 100-120，HR<60         │ Esmolol + Nicardipine/Clevidipine          │
│ 急性冠心症                    │ SBP<140，DBP>60            │ Labetalol、Metoprolol、Nitroglycerin       │
│ 急性心因性肺水腫              │ SBP<140 或MAP降20-25%      │ Nitroglycerin、Loop diuretics、Hydralazine │
└─────────────────────────────┴───────────────────────────┴────────────────────────────────────────────┘

【用藥重點】
- 首選：Nicardipine、Clevidipine（CCB）；Labetalol（beta-blocker）
- Nitroglycerin：強效靜脈擴張，用於嚴重心衰/肺水腫
- Clevidipine：極易滴定，不需肝腎代謝；但供應可能受限
- 古柯鹼引起高血壓急症：Benzodiazepines + CCB + 硝酸鹽；避免beta-blocker（unopposed alpha）
- ⚠️ Hydralazine應避免：引起反射性心跳過速、降壓效果不可預測、持效長達12小時

【高血壓緊急狀態（urgency）】= 無症狀的高血壓升高
- 術語已不被推薦，改稱「無症狀顯著升高血壓」
- ACEP政策：無症狀患者不需在急診常規篩查器官損傷
- 急診不需治療，但需安排門診追蹤

PEARLS:
- 高血壓急症 = 器官損傷；絕對數值不如個人基礎BP和症狀重要
- 治療需依受損器官系統、用藥史、過敏史個別化
- 多數情況下前1-2小時將MAP降低約20%為合理目標；過度降壓→缺血
- Nicardipine/Clevidipine或Labetalol為主要用藥；Hydralazine應避免
- 焦慮和疼痛的輔助治療也有助降壓
- 無症狀高血壓不需急診診斷評估或治療
""",
        "clinical_summary": "高血壓急症=顯著高血壓+器官損傷；治療依器官個別化，前1-2小時MAP降20-25%。CCB(Nicardipine/Clevidipine)或Labetalol為首選；主動脈剝離需HR<60+SBP<120；古柯鹼禁用beta-blocker；Hydralazine應避免。無症狀高血壓不需急診治療。",
        "topics": ["Cardiovascular", "Hypertension"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.66: Chest Pain Plus … Don't Miss Aortic Dissection",
        "title_zh": "第66章：胸痛加上…不要漏診主動脈剝離",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：J. David Gatz

【流行病學】
- 發生率：4.4/100,000人年（少見但高死亡率）
- 未治療Type A：死亡率約1-2%/小時
- 老年患者：慢性高血壓、動脈粥狀硬化、主動脈/主動脈瓣異常
- 年輕患者：交感神經興奮藥物、結締組織病（Marfan、Ehlers-Danlos）

【臨床特徵與似然比】
有預測價值的特徵：
- 局部神經功能缺損：LR+ 4.3
- 脈搏不對稱：LR+ 2.5
- 低血壓或休克：LR+ 1.2-4.3
- 暈厥：LR+ 1-2.4
- 嚴重疼痛：LR+ 1.5-2.3（LR- 0.31-0.68）
- 急性發作：LR+ 1.0-2.6（LR- 0.30-0.98）

⚠️ 以下特徵對AD診斷無顯著預測力（近年研究）：
- 「撕裂感」疼痛、腹痛、移行性疼痛、高血壓（on presentation）
- 新發主動脈瓣關閉不全雜音、肺水腫
- AD可無痛（painless dissection）

多重特徵同時出現 → 大幅增加懷疑指數

【其他表現】腸道缺血、吞嚥困難、咳血、聲音沙啞、Horner syndrome、肢體缺血、暫時性神經症狀

【診斷】
- 首選：緊急CTA（敏感、特異、易取得，不要等腎功能）
- 替代：TEE（技術受限）、MRI（急診受限）
- POCUS：可加速診斷但技術難度高，不能排除AD
  → 發現主動脈flap → 立即開始治療並等待確認影像
- 胸部X光：不夠敏感特異；縱膈寬化/主動脈輪廓異常僅作參考
- D-dimer：不適合診斷AD（敏感性差）
- Troponin：可用於鑑別其他診斷；AD合併STEMI（RCA受累→下壁STEMI）

【分類與處置】Stanford分類：
- Type A：升主動脈受累 → 緊急手術（外科會診）
- Type B：僅降主動脈 → 醫療/血管內介入治療（血管外科會診）

【醫療處置（anti-impulse therapy）】
1. 心跳控制優先：目標HR 60-80 bpm，使用易滴定beta-blocker（如Esmolol）
2. 鎮痛：IV opioids（減少疼痛導致的心跳過速和高血壓）
3. 血壓控制（心跳控制+鎮痛後仍不足時）：加用Nicardipine或Clevidipine
   目標SBP <120 mmHg（需維持足夠器官灌流）
4. ⚠️ 不要先給vasodilator（→ 反射性心跳過速，加重病情）
5. 動脈導管置放（選血壓較高的肢體）+ 住院（手術室或ICU）

【併發症處置】
- 心包填塞（心跳停止）：謹慎處置；新指引建議每次僅抽5-10 mL（過積極抽液可能致命）
- 冠狀動脈受累（RCA）：下壁STEMI表現 → 排除AD後再做PCI
  → 高度懷疑AD時考慮POCUS/CTA後再行心導管

PEARLS:
- AD不一定是老年人的「撕裂感」背痛；任何年齡可多樣表現
- CTA為確診AD及其併發症的最佳影像
- 大多數STEMI/Troponin升高患者是真正的MI；但高度懷疑AD時CTA/US優先於PCI
- 醫療處置：心跳控制+鎮痛優先，之後再評估是否需要降壓
- 升主動脈AD（Type A）→ 立即外科會診
""",
        "clinical_summary": "主動脈剝離(AD)：死亡率1-2%/小時（未治療Type A）。CTA為首選診斷；「撕裂感」並非可靠預測因子。醫療：先心跳控制(Esmolol→HR 60-80)+鎮痛，再血壓控制(SBP<120)；不要先給vasodilator。Type A→緊急手術，Type B→血管外科。懷疑AD時CTA優先於PCI。",
        "topics": ["Aortic Emergency", "Cardiovascular"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.67: Don't Overlook Atypical Risk Factors for ACS",
        "title_zh": "第67章：不要忽略ACS的非典型危險因子",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Michael J. Yoo, Brit Long

非傳統ACS危險因子：

1. 慢性腎臟病（CKD）
   - GFR<60 mL/min/1.73m² = 獨立心血管死亡危險因子
   - GFR分層的心血管事件風險倍數：
     45-59→1.4倍；30-44→2.0倍；15-29→2.8倍；<15→3.4倍
   - 臨床特點：更常以NSTEMI表現；不到一半有典型症狀（胸痛或放射痛）
   - 年輕CKD：單或雙血管病變；老年CKD：多血管病變
   - 機制：慢性發炎、凝血異常、內皮功能障礙、動脈鈣化加速
   - 血液透析患者：容量和電解質波動→直接心肌損傷
   - Statins效果在低GFR時可能較差

2. 風濕免疫疾病（RA、SLE、乾癬）
   - 心肌梗塞風險高達3.7倍
   - 臨床特點：較年輕、女性為主（67%）、以NSTEMI表現（77%）
   - 預後較差：全因死亡率、心衰、再次MI、再介入風險均較高
   - 機制：高血壓盛行率高、慢性發炎、凝血異常、脂質代謝異常
   - ⚠️ 全身性類固醇：活躍使用（尤其前30天）、劑量>10 mg/day prednisolone增加ACS風險

3. 惡性腫瘤
   - 腫瘤患者ACS盛行率：3-17%；佔ACS住院患者8.1%
   - 預後更差：住院心臟死亡RR 2.4、1年心臟死亡RR 1.9
   - 機制：慢性發炎、氧化壓力、高凝血狀態
   - 化療相關心臟毒性：8.3%患者（anthracyclines、alkylating agents、fluoropyrimidines）
     → 冠狀動脈血栓和血管痙攣最常見
   - 放射治療：直接損傷內皮
   - 腫瘤患者ACS：通常為年長男性、STEMI、單或雙血管病變

4. 飲酒
   - <12 g/day：可能有保護效果（有爭議）
   - 12-24 g/day：ACS風險2.7倍；>24 g/day：ACS風險5.4倍
   - 重度飲酒（>2 drinks/day）→ 住院死亡率獨立危險因子
   - 機制：冠狀動脈微血管損傷

5. 妊娠
   - 發生率：10/100,000次妊娠；與同齡非懷孕女性相比增加3-4倍
   - 死亡率高達17%
   - 病因：動脈粥狀硬化（27-43%）、自發性冠狀動脈剝離SCAD（14-43%）、血栓（21%）
   - 最常見表現：NSTEMI（57.6%）
   - 最強危險因子：年齡>30歲（OR 16.2）、既往CVD（OR 15.3）
   - 子癲前症/子癲症、妊娠高血壓、妊娠糖尿病為獨立危險因子

6. 全身性感染
   - 全身感染→ACS風險增加2-3倍
   - 菌血症、呼吸道感染關聯最強；UTI、腸胃感染也有關聯
   - 機制：全身發炎反應→心肌壓力；發炎加速既有動脈粥狀硬化斑塊破裂
   - ⚠️ COVID-19合併ACS：住院死亡率OR 4.95（超生理發炎反應+高凝血）

7. HIV
   - CVD佔HIV死因達22%；MI發生率比同齡HIV陰性高2-3倍
   - 機制：慢性免疫失調、病毒血症→早發冠狀動脈疾病；不穩定、非鈣化斑塊易破裂
   - 抗反轉錄病毒藥物風險：Ritonavir、Lopinavir、Efavirenz、Abacavir
     → 升高三酸甘油酯、LDL、總膽固醇

PEARLS:
- 對有非典型危險因子的患者，應降低啟動ACS評估的門檻
- CKD（GFR<60）↑ACS風險，且典型心絞痛症狀可能缺失
- 風濕免疫病+ACS：通常是年輕女性+NSTEMI
- 癌症及其治療→冠狀動脈血栓、血管痙攣、心包炎、心肌炎、心衰
- 懷孕女性ACS風險增加3-4倍
- 全身感染和HIV→慢性發炎→早發斑塊破裂
""",
        "clinical_summary": "ACS非典型危險因子：CKD(GFR<60,風險1.4-3.4倍,症狀不典型)、風濕免疫病(3.7倍,年輕女性NSTEMI)、癌症/化療(血栓+血管痙攣)、重度飲酒(>24g/day,5.4倍)、妊娠(3-4倍,SCAD)、全身感染(2-3倍)、HIV(2-3倍)。",
        "topics": ["ACS", "Cardiovascular"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.68: Be Aggressive With Nitroglycerin in Acute Cardiogenic Pulmonary Edema",
        "title_zh": "第68章：急性心因性肺水腫應積極使用高劑量硝酸甘油",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Jakob Ottenhoff, Gustavo Carmen Lopez

【傳統觀念 vs. SCAPE病生理】

傳統觀念：心衰→液體滯留→肺水腫 → 治療重心：利尿+液體限制

SCAPE（Sympathetic Crashing Acute Pulmonary Edema）第二型態：
- 急性全身血管阻力上升 → LV後負荷增加
- 功能受損的LV無法代償 → LV充填壓急速升高 → 液體快速移入肺循環
- 器官灌流減少 → 交感神經活化 → 更多血管收縮（惡性循環）
- 交感神經張力升高 → 液體從內臟血管床重新分布至肺循環
- 臨床三聯症：嚴重突發呼吸困難 + 顯著高血壓 + 幾乎無周邊水腫

【治療策略差異】
- 傳統心衰：利尿+限水（SCAPE患者可能並非真正液體過多，利尿效果延遲）
- SCAPE治療重點：快速同時降低前負荷和後負荷

【高劑量硝酸甘油（HDN, High-Dose Nitroglycerin）】
- 低劑量NTG（5-100 mcg/min）：主要作用靜脈→降前負荷、緩解心絞痛
- 高劑量NTG（>250 mcg/min）：同時作用動脈循環→降後負荷（SVR）
- SCAPE的理想用藥：同時靶向前負荷和後負荷

【HDN的臨床證據】
- 持續輸注HDN（100-400 mcg/min）安全且有效
- 與標準治療相比：
  ✅ 減少NIPPV使用
  ✅ 減少氣管內管插管
  ✅ 減少ICU住院
  ✅ 縮短住院天數
  ✅ 無增加併發症（低血壓、MI、腎功能惡化）
- 最新心臟學會指引已開始認可此方法

【NIPPV的角色】
- 可幫助降低前負荷，但HDN更直接針對SCAPE病生理

PEARLS:
- 心因性肺水腫（SCAPE）是危及生命的急症，需快速辨識和處置
- SCAPE通常不是嚴重液體過多，而是交感神經張力增加+後負荷急劇升高；患者可能是正常容積
- HDN是SCAPE理想用藥：同時擴張動脈和靜脈循環，直接針對病理生理
- HDN已被證明安全：不增加ICU住院、插管、住院天數；比標準治療更有效
""",
        "clinical_summary": "SCAPE（交感崩潰急性肺水腫）：突發嚴重喘+顯著高血壓+幾乎無周邊水腫。病生理為SVR急升→LV後負荷失配→急性肺水腫。治療：高劑量硝酸甘油(HDN, 100-400 mcg/min)同時降前後負荷，優於單純利尿。已證明安全並減少插管/ICU率。",
        "topics": ["Cardiovascular", "Heart Failure"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.69: When Good VADs Go Bad",
        "title_zh": "第69章：心室輔助裝置(VAD)急診併發症處置",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：William J. Brady

【VAD基本概念】
- LVAD最常見；RVAD和BiVAD也有
- 植入後1年內：1/3患者出現併發症或裝置故障
- 植入後3年：約80%患者將有不良事件

泵浦類型：
- 脈動式：模擬心臟收縮，固定stroke volume + 可變心率（較舊）
- 持續流式（最常見）：中央轉子無瓣膜，連續非生理性血流，器官灌流更好

LVAD系統組成：流入導管、泵浦腔、流出導管、經皮driveline、系統控制器、電源

【急診評估】
1. ABC評估
2. 確認裝置運作：聽「humming聲」；無humming → 裝置故障 → 快速評估復甦
3. 心律：ECG監測（心律不整發生率達50%）
4. 血壓評估：LVAD為連續流→可能無脈搏 → 用血壓袖帶+Doppler測MAP
   目標MAP：70-90 mmHg
5. 呼氣末CO2監測（正常解讀）
6. Driveline檢查：感染跡象
7. 裝置資訊：speed、flow、power、電量、警報

【常見急診問題】

1. 心律不整（50%患者）
   - ECG早期評估
   - 不穩定→心律轉復/去顫（除顫貼片置前後位）
   - VF/VT即使患者「耐受」也應積極處置
   - 穩定患者：抗心律不整藥物+電擊治療

2. 泵浦血栓（植入後2年內約2%）
   - 降低心輸出量 → 泵浦耗電量增加
   - 治療：抗凝血（Heparin）

3. 右心衰竭（植入後約25%，通常植入後不久出現）

4. 「Suction事件」
   - 機制：低血容量/心包填塞/心律不整/流入導管移位 → VAD產生負壓 → 室間隔左偏
   - 處置：靜脈液體補充 + 超音波 + 緊急會診

5. 出血（約40%患者）
   - 原因：抗凝+抗血小板藥物；後天von Willebrand症候群；持續流造成動靜脈畸形
   - 不穩定：血品補充+逆轉抗凝
   - 穩定：與VAD專科會診後逆轉抗凝

6. 感染
   - 部位：手術傷口、driveline、泵浦、裝置腔
   - 病原：革蘭氏陽性、陰性菌、黴菌
   - 危重患者：廣效抗生素

7. 心跳停止
   - 快速確認控制器電量和連接
   - 超音波評估：心包積液、LV功能、RV擴張
   - CPR可執行（注意：胸壓可能使流入導管移位）

PEARLS:
- 盡快聯絡VAD協調員/專科
- 早期ECG評估心律不整
- 危重患者：考慮出血和敗血症
- 超音波評估：泵浦血栓、RV衰竭、suction事件
- VAD患者心跳停止：CPR合理，但需謹慎
""",
        "clinical_summary": "VAD急診：確認humming聲（無聲=故障）；連續流VAD無脈搏，用Doppler測MAP（目標70-90）。常見問題：心律不整(50%)、泵浦血栓(Heparin)、RV衰竭(25%)、suction事件(補液+超音波)、出血(40%)、感染。盡快聯絡VAD協調員。",
        "topics": ["Cardiovascular", "Heart Failure"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.70: The Myocarditis Masquerade",
        "title_zh": "第70章：偽裝成多種疾病的心肌炎",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Tennessee Park, Joshua Easter

【概述】
- 心肌炎 = 心肌發炎；病生理：感染性、免疫介導、毒性
- 真實盛行率被低估（金標準為心內膜活檢，侵入性高，少做）
- COVID感染和疫苗接種後發生率上升
- 最常影響：年輕成年男性

【臨床表現】（高度變異性）
- 輕：無症狀 到 重：心因性休克
- 前驅期：非特異性倦怠、發燒、咳嗽、噁心、腹瀉
- 最常見症狀：呼吸困難
- 較少：胸痛（可為用力性或胸膜性）
- 其他：暈厥、猝死

心肌炎常模擬的疾病：
┌────────────────┬────────────────────────────────┐
│ 模擬疾病        │ 心肌炎症狀                       │
├────────────────┼────────────────────────────────┤
│ 呼吸道感染      │ 發燒、倦怠、咳嗽、呼吸困難        │
│ 腸胃炎          │ 嘔吐、腹瀉                        │
│ ACS             │ 胸痛、呼吸困難                    │
│ 心律不整        │ 倦怠、心悸                        │
│ 心臟衰竭        │ 呼吸困難、周邊水腫、肝腫大        │
│ 迷走性暈厥      │ 頭暈、短暫失去意識                │
└────────────────┴────────────────────────────────┘

【何時考慮心肌炎】
- 感染症狀（如發燒）+ 胸痛
- 新發且無預期的心臟衰竭（如年輕患者）
- 持續且無法解釋的心跳過速

【各項檢查的診斷敏感性】
- Cardiac MRI：88%（最敏感最特異的非侵入性診斷）
- 超音波心電圖：69%（心室功能下降、壁運動異常、心包積液）
- CRP：78%
- ECG：47%（非特異ST/T波變化；可有心律不整）
- BNP：50%
- Troponin T：53%；Troponin I：34%
- 胸部X光：20%（可正常；心臟擴大、肺水腫、積液）

正常Troponin + CRP + BNP三項合並 → 顯著降低心肌炎可能性

⚠️ 確診需同時排除：可見冠狀動脈病變（血管攝影）、既有心臟病、心外原因

【急診治療（支持性）】
- 心臟衰竭：利尿劑+血管擴張劑
- 心律不整：Amiodarone或心律轉復；急性心衰合併時避免beta-blocker
- 危重患者：考慮ECMO
- 出院患者：初期避免運動（exertion restriction）
- 其他治療（免疫抑制、抗病毒藥物）：需心臟科會診後使用

PEARLS:
- 心肌炎診斷困難，常被誤診或延誤
- 考慮於：感染症狀+胸痛、年輕患者新發心衰、無法解釋的心跳過速
- 無單一檢查可排除；正常Troponin+CRP+BNP組合可顯著降低可能性
- Cardiac MRI為最敏感特異的非侵入性診斷工具
- 急診治療以支持性為主（心衰/心律不整處置），確診前即可開始
- 確定診斷不在急診完成；需排除冠狀動脈疾病後方可確診
""",
        "clinical_summary": "心肌炎偽裝多種疾病（呼吸道感染、腸胃炎、ACS、心衰）。考慮於：感染症狀+胸痛、年輕患者新發心衰、無法解釋心跳過速。Cardiac MRI最敏感(88%)；正常Troponin+CRP+BNP可降低可能性。急診支持性治療；確診需排除冠狀動脈疾病+心臟科會診。",
        "topics": ["Cardiovascular", "Myocarditis"],
    },
]


def get_db():
    return psycopg2.connect(**{k: v for k, v in DB.items() if v})


def main():
    conn = get_db()
    cur = conn.cursor()
    added = 0

    for ch in CHAPTERS:
        topics = ch.pop("topics", [])
        cur.execute("""
            INSERT INTO guidelines (title, title_zh, organization, pub_year, source_url, content, clinical_summary)
            VALUES (%(title)s, %(title_zh)s, %(organization)s, %(pub_year)s, %(source_url)s, %(content)s, %(clinical_summary)s)
            ON CONFLICT DO NOTHING
            RETURNING id
        """, ch)
        row = cur.fetchone()
        if row:
            gid = row[0]
            for topic_name in topics:
                cur.execute("SELECT id FROM em_topics WHERE name = %s", (topic_name,))
                tid = cur.fetchone()
                if tid:
                    cur.execute("""
                        INSERT INTO guideline_topics (guideline_id, topic_id)
                        VALUES (%s, %s) ON CONFLICT DO NOTHING
                    """, (gid, tid[0]))
            added += 1
            print(f"  ✅ {ch['title_zh']}")
        else:
            print(f"  ⚠️  已存在：{ch['title_zh']}")

    conn.commit()
    cur.close()
    conn.close()
    print(f"\n完成！新增 {added} 個章節")


if __name__ == "__main__":
    main()
