#!/usr/bin/env python3
"""新增教科書章節 71-74 到 guidelines 資料表"""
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
        "title": "Avoiding Common Errors in the ED - Ch.71: One Syncope Rule to Rule Them All?",
        "title_zh": "第71章：暈厥風險分層——哪個評分工具最好？",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Vanessa Khoury, Heather Lounsbury

【暈厥定義】
自限性、短暫意識喪失+姿勢張力喪失，由全腦低灌流造成。
- 占急診就診3%，其中高達半數需住院
- 至少半數患者初始評估找不到明確原因
- 不明原因暈厥：30天內不良事件（心律不整、MI、死亡）高達25%

【主要評分工具比較】

1. SFSR（San Francisco Syncope Rule）
   - 評估7天內嚴重不良事件
   - 強調異常ECG和充血性心衰的重要性
   - 最廣泛研究的暈厥預測工具
   - 衍生研究敏感性98%，但外部驗證未能複製

2. CSRS（Canadian Syncope Risk Score）
   - 評估30天嚴重不良事件
   - 高風險因子：異常ECG、心臟病史、Troponin升高
   - 已在加拿大和國際多個隊列外部驗證
   - 系統回顧顯示能準確分層低風險和高風險患者

3. ROSE Score
   - 預測1個月嚴重不良事件及全因死亡
   - 首批納入BNP作為主要風險分層工具之一
   - 低風險患者高陰性預測值，但高風險患者識別不準確

4. FAINT Score
   - 預測暈厥後30天嚴重心臟事件
   - 專為>60歲患者設計，聚焦死亡和嚴重心臟事件
   - 強調NT-proBNP升高為強力預測指標
   - 尚未外部驗證

5. OESIL Score
   - 估計12個月全因死亡率
   - 建議低風險→門診評估；中高風險→住院
   - 系統回顧顯示準確性不足，後續驗證結果不一致

【共同高風險因子（跨多個評分工具）】
- 異常ECG
- 心臟病史（尤其結構性心臟病）
- 年齡>40歲
- Hgb <9 g/dL
- 急診最低SBP <90 mmHg
- 竇性心動過緩（<40 bpm）

【ACEP建議住院的情況】
- 急性失代償心衰或結構性心臟病
- 高風險ECG：新發或未知LBBB、新發非竇性心律、QTc延長、急性缺血、Brugada pattern、雙束支傳導阻滯（伴或不伴PR延長）

【暈厥評估流程】
1. 初始評估（病史、體格檢查、ECG、必要檢查）
   → 找到明確原因 → 依診斷嚴重度決定處置
   → 原因不明 → 使用評分工具/高風險因子表（Table 71.1）進行風險分層

2. 風險分層後處置：
   - 低風險（無症狀）→ 可出院，安排適當追蹤
   - 中度風險 → 依醫院資源（會診、觀察病床）和門診追蹤可及性決定
   - 高風險 → 住院進一步評估和監測

【高風險特徵（Table 71.1）】
病史：運動中/平躺時/伴胸痛呼吸困難/心悸前驅症狀；猝死家族史；心臟病史
生命跡象/症狀：年齡>40、Hgb<9、最低急診SBP<90、竇性心動過緩<40 bpm
ECG：新發或未知LBBB、新發非竇性心律、QTc延長、急性缺血、Brugada pattern、雙束支傳導阻滯伴或不伴PR延長

PEARLS:
- 沒有任何單一評分工具被指引推薦為首選
- 不明原因暈厥使用評分工具輔助風險分層
- 評分工具應作為臨床判斷的輔助，不能單獨使用
- ECG異常、心衰、結構性心臟病 → 住院
- 評分工具對低風險患者的處置決策更有價值
- 資源有限的環境中評分工具更重要
""",
        "clinical_summary": "暈厥風險分層工具：CSRS外部驗證最佳（30天不良事件）；SFSR衍生敏感性高但驗證不一致。共同高風險：異常ECG、心臟病史、結構性心臟病。ACEP建議：心衰/結構性心臟病/高風險ECG→住院。評分工具應輔助臨床判斷，不能單獨使用。",
        "topics": ["Cardiovascular", "Arrhythmia"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.72: Can Appendicitis Be Treated With Antibiotics Alone?",
        "title_zh": "第72章：急性闌尾炎可以只用抗生素治療嗎？",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Clare Roepke

【背景】
- 闌尾炎發生率：75/100,000人/年
- 最常見於10-19歲
- 為兒童最常見腹痛原因（>1歲）及妊娠最常見非產科外科急症

【傳統 vs 新觀念】
傳統：診斷急性未併發闌尾炎→立即外科會診→闌尾切除術
新觀念：單純抗生素治療在部分患者中非劣於闌尾切除術
- RCT顯示約70%未併發闌尾炎患者可只用抗生素治療
- 但抗生素治療組：5年內40%疾病復發，最終需要手術

【不適合抗生素單獨治療的患者（以下任一）】
臨床條件：
- 敗血症徵象
- 休克
- 腹膜炎
- 免疫缺失
- 妊娠
- 兒童（<18歲）
- 老年（>60歲）

影像學特徵（以下任一）：
- 糞石（fecalith）
- 膿瘍（abscess）
- 蜂窩組織炎（phlegmon）
- 腹水（ascites）
- 游離空氣（free air）
- 腫瘤（neoplasm）

【適合抗生素單獨治療的患者】
- 年齡18-60歲
- 無上述禁忌的臨床或影像特徵
- 第一次發作的急性未併發闌尾炎
- 需進行共同決策（shared decision-making）：手術 vs 抗生素

【兒科考量】
- 目前兒童（<18歲）診斷闌尾炎仍建議闌尾切除術
- 成人抗生素治療的證據不適用於兒科，仍具爭議性

【抗生素選擇】
- 適合患者：先住院並靜脈注射抗生素24-72小時
- 臨床監測：追蹤惡化或疼痛加劇
- 需覆蓋需氧和厭氧革蘭氏陰性菌
- 可用藥：Ampicillin/sulbactam、Piperacillin/tazobactam、Cefoxitin
  或 Metronidazole + Ciprofloxacin

PEARLS:
- 單純抗生素治療特定低風險患者已被證明非劣於闌尾切除術
- 抗生素治療組5年內約40%復發需手術
- 禁忌：敗血症/休克/腹膜炎/免疫缺失/妊娠/<18歲/>60歲
- 影像禁忌：糞石/膿瘍/蜂窩炎/腹水/游離空氣/腫瘤
- 兒童抗生素治療仍具爭議性
""",
        "clinical_summary": "急性未併發闌尾炎抗生素治療：70%患者可避免立即手術，但5年內40%復發。禁忌：敗血症/腹膜炎/免疫缺失/妊娠/<18或>60歲/影像見糞石/膿瘍/游離空氣。適合者住院IV抗生素24-72h，需共同決策。兒童<18歲仍建議手術。",
        "topics": ["Trauma"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.73: Don't Underestimate an Acute Variceal Hemorrhage!",
        "title_zh": "第73章：不要低估急性靜脈曲張出血",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Lee Plantmason

【背景】
- AVH（急性靜脈曲張出血）= 肝硬化患者UGIB的最常見原因，佔約50%
- 死亡率高達20%
- 機制：肝硬化→肝纖維化→門靜脈阻力↑→胃食道交接處側支血管擴張（靜脈曲張）

【病史重點】
有酒精濫用史/已知肝硬化/曾有靜脈曲張 + UGIB → 假設為靜脈曲張出血並相應治療
評估：出血量和途徑（吐血？黑便？血便？）
    抗凝藥和NSAIDs使用史
    其他UGIB風險因子
警示症狀：胸痛、呼吸困難、蒼白、尿量減少、意識改變 → 器官低灌流/休克

【穩定化】
- 大口徑靜脈通路 + 密切監測
- 大量吐血/意識改變/血流動力學不穩 → 早期氣道管理（吸入性肺炎風險 + 利於內視鏡）
- 液體復甦：晶體液+血製品；目標Hgb>7 g/dL（器官功能障礙風險者可更高）
- 凝血異常矯正：Plasma或PCC + 血小板，目標INR<1.8、血小板>50,000
- ⚠️ 急性失血時Hgb下降有時間延遲 → 依血流動力學和灌流狀態治療，不要只看數字！

【檢查】
CBC、凝血功能、肝功能、基本代謝（BUN升高=上消化道出血），Cr、Type & Cross
NGL（鼻胃管灌洗）：除最嚴重者外效益有限且造成不適

【藥物治療】
1. PPI（質子幫浦抑制劑）：
   - 肝硬化UGIB常合併消化性潰瘍 → 經驗性使用
   - Pantoprazole 80 mg IV bolus + 8 mg/h infusion
   - 近年meta-analysis：間歇性bolus不劣於bolus+infusion

2. Octreotide（somatostatin類似物）：
   - 減少門靜脈高壓，建議用於靜脈曲張出血
   - 劑量：25-50 mcg IV bolus，接 25-50 mcg/h infusion
   - 增加早期（5天）止血率，但未改變不良事件或死亡率

3. 預防性抗生素（⭐ 有死亡率效益）：
   - 常用：Ceftriaxone 2 g IV
   - 效益：降低死亡率 + 減少再出血 + 縮短住院天數
   - 所有急性靜脈曲張出血均應給予

【會診與處置】
- 早期胃腸科會診 → 立即內視鏡（50%靜脈曲張出血不會自行停止）
- 大多數AVH需ICU：
  適應症：需緊急內視鏡、血流動力學不穩/意識改變、活動性出血（吐血或大量灌洗出血）、重大共病（CAD、癌症、酒精戒斷等）
- 內視鏡治療失敗 → 緊急TIPS（降低門靜脈壓力）

【球囊填塞（最後手段）】
- 適用於：血流動力學不穩 + 無法即時內視鏡
- 前提：氣管插管後使用
- 類型：Sengstaken-Blakemore/Minnesota（胃氣球+食道氣球）；Linton-Nachlas（單一胃氣球）
- 嚴重併發症：食道破裂、呼吸道阻塞、吸入性肺炎

PEARLS:
- 肝硬化患者UGIB → 假設為AVH並相應治療
- 患者病況危重，常需早期氣道管理和多種血製品復甦
- 第一線治療：內視鏡（早期GI會診）+ 藥物（PPI + Octreotide + Ceftriaxone）
- 無法控制的出血：考慮TIPS或球囊填塞
""",
        "clinical_summary": "急性靜脈曲張出血(AVH)：肝硬化UGIB最常見原因(50%)，死亡率20%。治療：早期GI會診+內視鏡、PPI(Pantoprazole)、Octreotide(25-50mcg IV bolus+infusion)、⭐Ceftriaxone 2g IV（有死亡率效益）。目標Hgb>7、INR<1.8、PLT>50,000。失敗→TIPS；緊急替代→球囊填塞（需先插管）。",
        "topics": ["Infectious Disease"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.74: High Risk: Acute Mesenteric Ischemia",
        "title_zh": "第74章：高風險診斷：急性腸繫膜缺血",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Kalle J. Fjeld, Alison Marshall

【定義與預後】
AMI（急性腸繫膜缺血）= 小腸血流不足以維持正常腸道功能
- 若未在腸壞死前及時辨識與處置 → 死亡率>70%
- 腸壞死通常發生於症狀出現後10-12小時；此時死亡率約70%

【病因分類】

1. 急性腸繫膜動脈阻塞（65-70%，最常見、死亡率最高）
   多見於老年患者，分為：
   a. 栓塞性阻塞：心臟血栓栓塞至SMA
      危險因子：心房顫動、心肌梗塞/心室壁運動異常、血管疾病、瓣膜性心臟病（含細菌性心內膜炎）
   b. 血栓性阻塞：嚴重動脈粥狀硬化患者SMA近端in situ血栓
      病生理類似心肌梗塞；危險因子/病史類似ACS（年齡、高血壓、血管疾病、餐後腹絞痛）

2. 非阻塞性腸繫膜缺血（NOMI，20%）
   - 多見於住院患者，無血管阻塞證據
   - 病因：休克、心輸出量減少、AV nodal blockers、血管收縮藥
   - 死亡率高（常因誘發病因）

3. 腸繫膜靜脈血栓（MVT，5-15%）
   - 唯一常見於年輕患者的AMI類型
   - 病生理類似靜脈血栓栓塞症；多數有DVT/高凝血狀態病史
   - 死亡率約20-50%（較前兩者低）

【臨床表現】
- 突發劇烈、絞痛性、定位不清腹痛，疼痛程度常「與檢查不成比例」
- 常伴腹瀉
- 早期：輕微瀰漫性腹部不適，腹部檢查可能正常
- ⚠️ 腹脹和腹膜炎徵象 = 晚期表現，代表腸道已壞死
- 敗血性休克和多器官衰竭可在腸壞死前出現

【診斷】
影像：
- 首選：腹部和骨盆CTA（含動脈期和靜脈期）
- 不要使用口服顯影劑（遮蔽血管視野）
- ⭐ 重要：CTA申請時明確記載「懷疑AMI」→ 診斷正確率97% vs 未提示時81%

實驗室：
- 乳酸（Lactate）：晚期指標（廣泛腸道缺血才升高）→ 急診不適合用於早期篩查，陰性不能排除AMI
- D-dimer：可用於血栓栓塞性AMI篩查，但無明確閾值，不建議單獨使用
- ⚠️ 乳酸的敏感性低於D-dimer → 在高度懷疑AMI時，不應用乳酸篩查

【處置】
一般措施：
- 靜脈液體復甦
- 靜脈抗生素（廣效）
- 鼻胃管置放
- 避免AV nodal blockers和血管收縮藥
- 早期外科會診

升壓藥選擇：若需升壓 → 避免alpha-agonists（如Phenylephrine）→ 加重腸繫膜缺血

緊急手術指徵：腹膜炎或CT顯示腸壞死 → 立即剖腹手術

依病因的特定處置：
- 動脈阻塞：血管內介入（IR）或手術血栓切除/溶栓 → 血管重建
- 靜脈血栓（MVT）：抗凝治療（IV Heparin）
- NOMI：治療原發病因 + 考慮動脈內vasodilator輸注

PEARLS:
- AMI是高死亡率急症，需早期懷疑並快速介入
- 乳酸正常或腹部檢查良性 ≠ 排除AMI
- CTA為AMI首選影像；CTA申請應明確記載懷疑AMI以提高診斷準確率
- 特定治療依病因而異，但均需立即外科會診
""",
        "clinical_summary": "急性腸繫膜缺血(AMI)：死亡率>70%（腸壞死後），症狀後10-12h出現壞死。疼痛與檢查不成比例是特點。首選CTA（申請時明確寫AMI→正確率97% vs 81%）。乳酸為晚期指標，陰性不能排除。處置：IV液體+抗生素+外科會診；避免alpha-agonists；動脈阻塞→血管重建；MVT→Heparin；腹膜炎→立即手術。",
        "topics": ["Resuscitation"],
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
