#!/usr/bin/env python3
"""新增教科書章節到 guidelines 資料表"""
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
        "title": "Ch52: Know the Differential for ST Segment Elevation: It's More Than Just Acute Coronary Syndrome",
        "title_zh": "第52章：ST段上升鑑別診斷（ELEVATIONS記憶口訣）",
        "organization": "Emergency Medicine Pearls Textbook",
        "pub_year": 2022,
        "source_url": None,
        "content": """作者：Lloyd Tannenbaum, Brit Long

ELEVATIONS 鑑別診斷口訣：
E – Electrolytes（電解質：高鉀血症→V1/V2尖峰T波+STSE；高鈣血症→前導ST上升+短QT）
L – LBBB and paced rhythm（QRS寬化；用modified Sgarbossa criteria判斷急性心肌梗塞）
E – Early repolarization（瀰漫性STSE，無ST壓低，無超急性T波；J點notching/slurring；V6 ST/T比值<0.25）
V – Ventricular hypertrophy（LVH：Sokolov-Lyon criteria V1 S波+V5/6最高R波>35mm；左側導程ST壓低+T波倒置=strain pattern）
A – Aneurysmal LV（MI後>2週持續STSE，多在前導；有Q波；T波振幅相對小；無動態ECG變化）
T – Thrombotic occlusion/MI（超急性T波、QT延長、reciprocal changes；PAILS口訣定reciprocal leads）
I – Inflammation/Pericarditis（瀰漫性concave STSE；僅V1/aVR有ST壓低；PR段壓低；STSE在lead II > lead III；Spodick sign）
O – Osborn waves/Hypothermia（J點正偏折；大小與低溫程度成正比；VF風險；shiver artifact）
N – Neurogenic（ICP升高：V2/V3 STSE+雙相T波；V4-6深倒T波）
S – Sudden death/Brugada（Type1: V1/V2 backslash T波形態；Type2: V2 saddleback；合併暈厥→心臟科會診住院；發燒/藥物可誘發）

鑑別STEMI vs. 其他STSE：
- 超急性T波、ST壓低（尤其非V1/aVR）、reciprocal changes → 急性冠狀動脈阻塞
- 早期repolarization：terminal QRS distortion缺失（V2/V3無S波且無J波 = STEMI特徵）
- LV aneurysm：有良好成形Q波，T波振幅小，無動態ECG變化

PEARLS:
- 並非所有STSE都是ACS
- 使用ELEVATIONS口訣系統化評估
- 需同時評估全張ECG：ST壓低、T波倒置、reciprocal changes、Q波、terminal QRS distortion
""",
        "clinical_summary": "ST段上升鑑別診斷ELEVATIONS口訣：Electrolytes/LBBB/Early repolarization/LVH/LV aneurysm/Thrombotic occlusion(MI)/Inflammation(pericarditis)/Osborn(hypothermia)/Neurogenic/Sudden death(Brugada)。辨別重點：reciprocal changes、超急性T波、terminal QRS distortion。",
        "topics": ["ACS", "Cardiovascular"],
    },
    {
        "title": "Ch53: Be Able to Recognize Lead Misplacement",
        "title_zh": "第53章：ECG導程錯位的辨認",
        "organization": "Emergency Medicine Pearls Textbook",
        "pub_year": 2022,
        "source_url": None,
        "content": """作者：Summer Chavez

正確貼片位置：
- V1：右胸骨緣第4肋間
- V2：左胸骨緣第4肋間
- V3：V2和V4之間
- V4：第5肋間鎖骨中線
- V5：前腋線第5肋間
- V6：中腋線第5肋間

正常ECG規律：lead I應有正向P波和R波；aVR應有負向P波和R波；V1→V4應有正向R波遞進

常見錯誤類型：

1. LA/RA 互換（最常見）：
   - Lead I完全倒置
   - Lead II和III互換；aVL和aVR互換；aVF不變
   - 可能出現右軸偏移
   - 類似dextrocardia但R波遞進正常
   - Lead I P波和QRS負向 → 警示信號

2. RA/RL 互換：
   - Lead II接近等電位線
   - Lead I和III互換
   - Lead I可能有負向P波

3. LA/LL 互換：
   - Lead III倒置
   - Lead I和II互換；aVL和aVF互換；aVR不變
   - Lead I P波振幅大於Lead II

4. V1/V2放置過高（肥胖、女性解剖）：
   - 假性RBBB不完全型
   - 假性Brugada syndrome
   - 前導T波倒置
   - 假性STEMI
   - 假性間隔舊梗塞（Q波）
   - V1 P波完全負向或V2 P波雙相 → 警示信號

臨床tip：Lead I和V6的QRS方向應相符。若ECG與臨床表現不符，重新貼ECG並確認電極位置。

PEARLS:
- Lead I應有正向P波和R波；aVR相反
- Lead I和V6的QRS方向應相符
- LA/RA互換：Lead I倒置、II/III互換、右軸偏移
- RA/RL互換：Lead II等電位或Lead III倒置
- 錯位貼片可產生假性病理ECG
""",
        "clinical_summary": "ECG導程錯位辨認：LA/RA互換→Lead I倒置+右軸偏移；RA/RL→Lead II等電位；LA/LL→Lead III倒置；V1/V2過高→假性Brugada/RBBB/STEMI。Lead I和V6 QRS方向應相符。",
        "topics": ["ACS", "Cardiovascular"],
    },
    {
        "title": "Ch54: Can You Diagnose STEMI in RBBB?",
        "title_zh": "第54章：如何在RBBB中診斷STEMI",
        "organization": "Emergency Medicine Pearls Textbook",
        "pub_year": 2022,
        "source_url": None,
        "content": """作者：William J. Brady

RBBB診斷標準：
1. QRS波寬>0.12秒
2. V1導程出現RsR'波形
3. Lead I和V6出現寬S波

RBBB與repolarization（適當不和諧性，appropriate discordance）：
- 正向QRS複合波 → ST段壓低+T波倒置（預期表現）
- 負向QRS複合波 → ST段上升+直立T波（預期表現）
- 掌握此原則才能辨識異常變化

STEMI在RBBB的診斷：
- RBBB不干擾ECG診斷STEMI（不同於LBBB）
- modified Sgarbossa criteria不適用於RBBB
- 關鍵：辨識非預期的concordant ST變化
  - 正向QRS複合波卻有ST上升 → STEMI（concordant ST elevation）
  - J點上升 + 對應ST段上升 = 早期STEMI徵象

RBBB合併STEMI的臨床意義：
- 發生率約6%（3-30%）的AMI合併RBBB
- 患者多為年長者，常見近端LAD或多血管病變
- 更高風險：急性心衰、低血壓、心因性休克、心跳停止
- 住院及1年死亡率顯著升高
- 新發RBBB合併STEMI = 極高風險，等同新發LBBB

處置：
- 與一般STEMI相同：緊急PCI或fibrinolysis
- 新發RBBB更需積極早期介入

PEARLS:
- RBBB不干擾ECG診斷STEMI
- 必須熟悉RBBB的預期ST/T波表現，才能識別早期STEMI
- 仔細評估RBBB患者的J點和ST段
- 新發RBBB合併STEMI = 極高風險（同新發LBBB）
""",
        "clinical_summary": "RBBB不干擾STEMI診斷（不同於LBBB，modified Sgarbossa不適用）。關鍵：RBBB預期為appropriate discordance（正向QRS→ST壓低）；若出現concordant ST上升即為STEMI。新發RBBB合併STEMI = 極高風險。",
        "topics": ["ACS", "Cardiovascular"],
    },
    {
        "title": "Ch55: High-Sensitivity Troponins—High Yield or High Risk",
        "title_zh": "第55章：高敏感度肌鈣蛋白的臨床應用",
        "organization": "Emergency Medicine Pearls Textbook",
        "pub_year": 2022,
        "source_url": None,
        "content": """作者：Wesley Zeger, Andrew Barnett

背景：
- 缺血性心臟病為全球首要死因
- 胸痛為美國急診最常見主訴之一
- hsTrop assay約2007年開始臨床應用，比傳統assay敏感10-100倍
- 截至2021年多數醫療系統仍使用傳統assay

Type 1 AMI定義（ESC第四版通用定義2018）：
急性心肌損傷（cardiac troponin升高/下降，至少一值>99th percentile URL）+ 臨床急性心肌缺血證據
（缺血症狀 / 新缺血ECG變化 / 新病理Q波 / 新心肌活性喪失影像 / 冠狀動脈血栓）

hsTrop三個重要數值：
1. 99th percentile URL（男女不同，女性較低）
2. LOD（Limit of Detection：最低可測濃度）
3. Delta值（初測與複測的差值，通常2-3小時；各assay delta閾值見2020 ESC指引）

hsTrop整合臨床決策的四個考量：
1. 是否增加非ACS/低風險患者的資源使用？
2. 實施後是否影響死亡率？
3. 不同族群的hsTrop值是否有差異？
4. hsTrop能否安全整合至風險分層？

hsTrop實施後的臨床影響（AHA/ESC建議結構化評估）：
- NSTE-ACS患者：心臟超音波使用增加，但侵入性冠狀動脈攝影在低風險患者減少
- 低風險患者：資源使用未顯著增加
- 住院時間縮短
- NSTE-ACS患者：血管重建或住院死亡率未顯著增加

重要限制：
- 非阻塞性心肌損傷（type 2/3 MI）也可使hsTrop升高
- 右心strain、心肌炎、心內膜炎等也會升高
- 需在適當臨床背景下解讀

PEARLS:
- hsTrop單位：nanograms per liter（ng/L）
- 99th percentile有性別差異，女性較低
- 單次2-3小時delta值可取代連續多次troponin檢測
- hsTrop實施未增加低風險患者的資源使用
""",
        "clinical_summary": "高敏肌鈣蛋白(hsTrop)比傳統assay敏感10-100倍，以ng/L為單位，99th percentile有性別差異（女性較低）。2-3小時delta值可取代連續監測。Type 1 AMI需troponin上升/下降+臨床缺血證據。hsTrop未增加低風險患者資源使用。",
        "topics": ["ACS", "Cardiovascular"],
    },
    {
        "title": "Ch56: Do Not Forget the Non-ACS Causes of Chest Pain",
        "title_zh": "第56章：不要忘記急性胸痛的非ACS原因",
        "organization": "Emergency Medicine Pearls Textbook",
        "pub_year": 2022,
        "source_url": None,
        "content": """作者：Jennifer McGowan, J. Jeremy Thomas

危及生命的非ACS胸痛原因：

1. TAD（主動脈剝離，Thoracic Aortic Dissection）
   - 發生率：3-4/100,000人/年
   - 未治療死亡率約1%/小時
   - 高峰年齡70歲，男性較多，高血壓史
   - <40歲考慮：結締組織病(Marfan/Ehlers-Danlos)、可卡因、先天性主動脈瓣
   - 妊娠（尤其第三孕期）為風險因子
   - 症狀：突發劇烈胸痛（迅速達最高強度）、孤立後背痛、橫跨橫膈症狀
   - 理學：雙側血壓差、肢體脈搏不對稱、主動脈關閉不全雜音、局部神經症狀
   - 診斷：CTA為首選；胸部X光可見縱膈寬化（多數不典型）；D-dimer敏感性82-95%但特異性差

2. PE（肺栓塞）
   - 風險因子：高凝血、近期手術、長期臥床、結締組織病、雌激素使用
   - 症狀：胸痛（常為胸膜性）、呼吸困難；下肢疼痛/單側腫脹、咳嗽、咳血
   - 生命跡象可能完全正常；massive PE→低血壓/休克
   - 低燒可誤導為肺炎
   - 評估：PERC（低風險排除）→ Wells/Geneva分數→ D-dimer或CTA

3. Tension Pneumothorax（張力性氣胸）
   - 高危：外傷、胸腔/頸部/上肢侵入性處置後
   - 症狀：急性胸痛+呼吸困難
   - 理學：單側呼吸音消失、氣管偏移、頸靜脈怒張
   - 生命跡象：低血壓、心跳加速、低血氧
   - 臨床診斷！不要等影像 → 立即解壓縮
   - 床邊超音波：absent lung slide可快速確認

4. Cardiac Tamponade（心包填塞）
   - 原因：惡性腫瘤、外傷、感染症、心包炎、尿毒症、AMI
   - 症狀：胸痛、呼吸困難、疲倦
   - Beck's triad（低血壓+心音遙遠+頸靜脈怒張）= 晚期發現
   - ECG：低電位、心跳過速、電性交替（electrical alternans）
   - 床邊超音波：心包積液+舒張期右心室塌陷 → 緊急心包穿刺

5. Esophageal Rupture（食道破裂/Boerhaave症候群）
   - 少見但高死亡率
   - 誘因：EGD/食道擴張（最常見）、劇烈嘔吐、外傷、腐蝕性物質、食道異物
   - 症狀：胸骨後劇痛（放射至後背/頸部/肩部/腹部）、吞嚥困難、呼吸困難、嘔吐
   - 常呈現休克：心跳加速、低血壓、灌流不足
   - 理學：鎖骨/頸部皮下氣腫
   - X光：氣胸、縱膈氣腫、肋膜積液
   - CT確診：縱膈/食道周圍積氣、肋膜積液、軟組織水腫

PEARLS:
- TAD：突發且迅速達最高強度的劇痛
- PE：可能無心跳加速/呼吸加速/低血氧
- 張力性氣胸：臨床診斷，影像不應延誤處置
- 心包填塞：Beck's triad為晚期表現
- 食道破裂：最常見原因為醫源性（EGD）
""",
        "clinical_summary": "危及生命的非ACS胸痛：TAD（突發劇痛達最高強度，CTA確診，D-dimer敏感性差）、PE（PERC/Wells分層）、Tension PTX（臨床診斷立即處置）、心包填塞（Beck's triad為晚期）、食道破裂（EGD為最常見原因）。",
        "topics": ["ACS", "Cardiovascular", "Pulmonary Embolism", "Aortic Emergency"],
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
