#!/usr/bin/env python3
"""新增教科書章節 83-85 到 guidelines 資料表"""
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
        "title": "Avoiding Common Errors in the ED - Ch.83: Know How to Deal With the Displaced PEG Tube",
        "title_zh": "第83章：如何處理脫落的PEG管",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Julie Y. Valenzuela, Rolando G. Valenzuela

【背景】
- PEG管（經皮內視鏡胃造口管）：用於餵食或胃減壓
- 約10%患者出現某種形式的故障；脫落率高達4.4%

【PEG管正常解剖】
- 單腔管伸入胃部，固定式內側bolster + 滑動式外側bolster
- 正常：管子推至外側bolster前應有1-2 cm的活動空間
- 外側bolster與皮膚間通常有紗布收集滲液
- 正常插入部位：無發紅、滲液、引流

【感染 vs 刺激性皮膚炎的重要鑑別】
- 刺激性皮膚炎：僅輕微發紅
- 感染：發紅 + 疼痛 + 溫熱 + 引流 + 發燒
- ⚠️ 常見錯誤：將感染誤診為刺激性皮膚炎
- 注意：膿瘍、傷口感染、壞死性皮膚感染
- 免疫缺失患者可能不呈現典型感染症狀

【PEG管脫落的高危患者】
躁動、失智、譫妄患者

【關鍵評估：PEG管置入時間與脫落時間】

瘺管成熟度判斷：
- 成熟定義：置入後約10-14天（文獻範圍：1週至6個月）
- 成熟時間更長的情況：老年、營養不良、AIDS、癌症、糖尿病、放射線治療史、免疫缺失

【依成熟度的處置策略】

⚠️ 未成熟瘺管（通常<4週，尤其<10-14天）：
- 高度風險：胃已從腹壁分離 → 盲目置管 → 管子進入腹膜腔
- 主要顧慮：胃內容物腹腔內溢漏 → 敗血症/腹膜炎 → 需緊急外科探查
- 處置：
  1. 廣效抗生素
  2. 置放鼻胃管
  3. 外科會診
  4. PEG管置換：需由專科醫師使用內視鏡技術在受控環境下進行
  5. ❌ 不要盲目置入PEG管

✅ 成熟瘺管（>1個月）：
- 可盲目置入替換PEG管，風險低
- ⚠️ 不要延誤：瘺管在脫落後4-48小時內開始閉合
- 置入後充氣內側氣球
- 若無替換PEG管：使用Foley導尿管維持瘺管通暢（可暫時作為餵食管）
- ⚠️ 注意：即使成熟瘺管，若脫落機制為外力牽引/外傷，可能破壞瘺管 → 盲目置換後仍需確認位置
- 確認方法：腹部X光 + 管內注射顯影劑

【常見急診處置錯誤】
1. 未成熟瘺管時未諮詢專科，逕行盲目置換
2. 未及時用Foley管或替換PEG管維持瘺管通暢，導致瘺管閉合

PEARLS:
- 插入部位發紅+壓痛，尤其有全身感染徵象 → 考慮瘺管感染
- 成熟瘺管PEG管置換後需確認位置（X光+顯影劑）
- 未成熟瘺管（<4週）→ 需外科/內視鏡專科會診，不可盲目置換
""",
        "clinical_summary": "PEG管脫落：關鍵為瘺管成熟度。未成熟（<4週）→禁止盲目置換；廣效抗生素+鼻胃管+外科會診。成熟（>1個月）→可盲目置換但需X光確認位置；無PEG管時用Foley維持瘺管（4-48小時內會閉合）。感染vs刺激性皮膚炎需仔細鑑別。",
        "topics": ["Procedural Skills"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.84: Biliary POCUS Pitfalls",
        "title_zh": "第84章：膽道POCUS的陷阱",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Ryan C. Gibbons

【膽道超音波基本診斷準確性】
- 膽結石：敏感性89%，特異性88%，PLR 7.5，NLR 0.12
- 膽囊炎：敏感性86%，特異性71%，PPV 92%，NPV 99%，PLR 3.32，NLR 0.18

【膽道病理超音波表現】
┌──────────────────┬──────────┬──────────┬──────────┐
│ 病理              │ 回聲     │ 後聲影   │ 移動性   │
├──────────────────┼──────────┼──────────┼──────────┤
│ 膽結石            │ 高回聲   │ ✓        │ ✓        │
│ 膽總管結石        │ 高回聲   │ ✓        │ 嵌頓於頸部│
│ 膽泥              │ 低回聲   │ ✗        │ 依重力沉澱│
│ 息肉              │ 低回聲   │ ✗        │ ✗        │
│ 腺肌症            │ 高回聲   │          │          │
│ 皺褶（Phrygian cap）│ 高回聲  │          │          │
│ 間隔              │ 高回聲   │          │          │
└──────────────────┴──────────┴──────────┴──────────┘

腺肌症：有ring-down artifact（彗星尾影）
Phrygian cap：位於膽囊底部的摺疊

【超音波操作技巧】
探頭：低頻（2-5 MHz）曲線型腹部探頭
步驟：
1. 劍突下縱切面開始，向外滑動尋找沿肝緣的囊狀結構
2. ⚠️ 注意：不要把十二指腸第一段誤認為膽囊
   - 十二指腸：無回聲管壁+蠕動+腔內氣體產生「髒」灰色陰影
   - 膽囊：高回聲管壁包覆無回聲液體的囊狀結構
3. 縱切面從右至左掃描
4. 逆時針旋轉90°改為橫切面，從頭側往尾側掃描

【難以看到膽囊的原因與對策】
難以看到的原因：
- 膽囊缺如（agenesis）
- 異位膽囊（逆位、肝內/肝後）
- 餐後（膽囊收縮）
- 膽囊切除術後
- WES sign（Wall-Echo-Shadow，結石填滿膽囊）
- Porcelain gallbladder（鈣化膽囊壁）→ 約50%與惡性腫瘤相關
- 腸氣遮擋
- 體型肥胖

提高膽囊可視性的技巧：
- 深吸氣
- 左側臥位
- 向頭側滑動探頭
- 使用相控陣列（心臟）探頭的腹部設定，從肋間隙掃描

【WES sign vs Porcelain gallbladder 鑑別】
- WES sign：可見最前方高回聲膽囊壁 + 無回聲膽汁 + 高回聲結石後的聲影，遮蔽膽囊其餘視野
- Porcelain gallbladder：鈣化高回聲前壁，遮蔽整個膽囊
- ⚠️ Porcelain gallbladder：約50%為惡性腫瘤

【膽囊壁厚度評估】
- 測量最前方膽囊壁（後壁因「後聲影增強」偽影顯得較厚）
- 異常：>3 mm
- ⚠️ 壁增厚不只見於膽囊炎：也見於腹水、胰臟炎、肝炎、充血性心衰、肝硬化、腺肌症

【膽囊炎診斷（92% PPV，需膽結石+以下之一）】
- 前壁厚度 >3 mm
- 膽囊旁積液（anechoic）
- 超音波Murphy sign（探頭壓膽囊上方時最大壓痛點）

【Edge artifact（邊緣偽影）】
- 可模擬膽結石
- 發生於囊狀結構邊緣（如膽囊、囊腫、膀胱）
- 機制：折射→囊狀結構邊緣出現無回聲陰影

【膽總管（CBD）評估】
方法：縱切面，從膽囊→高回聲主裂（main lobar fissure）→門靜脈三聯管
- 「Mickey Mouse sign」：門靜脈+膽總管+肝動脈（正面），形似米老鼠
- CBD通常最前外側（30%患者為前內側）
- 使用彩色Doppler區分血管和膽管

正常CBD寬度：
- 內壁到內壁測量，<5 mm正常
- 每超過50歲可增加1 mm（例：60歲→6 mm正常）
- 膽囊切除術後：≤10 mm為正常

⚠️ 無黃疸或正常肝功能時評估CBD的效益有限

【不常見膽囊病理】
- 無結石性膽囊炎（<5%）：重症患者；壁增厚+膽囊旁積液，無結石
- 氣腫性膽囊炎：類似腺肌症（ring-down artifact）；需與腺肌症鑑別
- 膽道積氣（Pneumobilia）：膽道系統內氣體

PEARLS:
- 測量最前方膽囊壁（避免後聲影增強造成的偽厚）
- 難以看到膽囊：深吸氣、左側臥位、相控陣列探頭
- 不要遺漏WES sign或Porcelain gallbladder（惡性腫瘤！）
- 壁增厚>3mm不一定是膽囊炎：腹水/胰臟炎/心衰/肝炎也可引起
- CBD正常：<5mm；>50歲每10年+1mm；膽囊切除後≤10mm
""",
        "clinical_summary": "膽道POCUS：膽結石敏感性89%；膽囊炎敏感性86%。膽囊炎診斷：結石+壁>3mm/膽囊旁積液/超音波Murphy sign→PPV 92%。CBD正常<5mm（>50歲每10年+1mm；切除後≤10mm）。注意：WES sign/Porcelain gallbladder(50%惡性)/邊緣偽影/壁增厚非只見於膽囊炎。",
        "topics": ["Ultrasound"],
    },
    {
        "title": "Avoiding Common Errors in the ED - Ch.85: Ticking Time Bomb: The Gastric Bypass Patient With Abdominal Pain",
        "title_zh": "第85章：胃繞道手術後腹痛——定時炸彈",
        "organization": "Avoiding Common Errors in the ED (3rd Ed)",
        "pub_year": 2023,
        "source_url": None,
        "content": """作者：Dillon Warr, Zachary Repanshek

【背景】
- 2019年美國共進行256,000例減重手術（2011年以來增加61.7%）
- 最常見術式：Gastric sleeve、Laparoscopic gastric banding、RYGB（胃繞道手術）
- 5%接受減重手術患者在術後3個月內因腹痛至急診就診

RYGB（Roux-en-Y Gastric Bypass）手術原理：
- 建立小型胃囊 → 連接空腸，繞過大部分胃、十二指腸、上段空腸
- 術後最常見回急診原因：腹痛 > 嘔吐 > 脫水

【評估重點】
⚠️ 臨床檢查不可靠：截斷型肥胖患者 → 心跳過速可能是唯一手術急症徵兆
⚠️ 標準腹痛鑑別診斷（含代謝性/外科疾病）仍適用

【依術後時間的常見併發症】
術後<1個月：出血、吻合口滲漏、膿瘍、手術傷口感染、吻合口狹窄
術後>30天：腹腔內感染、腸阻塞、疝氣、潰瘍、營養缺乏

⚠️ 重要原則：對手術急症高度懷疑時 → 早期聯絡外科會診；CT影像閾值要低

【RYGB特定併發症】

1. 吻合口滲漏（最嚴重，發生率~2%）
   - 危險部位：胃囊、被排除的胃、GJ吻合（最常見，>50%）、JJ吻合、小腸切割縫合處
   - 症狀：腹痛+發燒+心跳過速+噁心嘔吐+低血壓
   - 影像：CT（PO+IV顯影劑）→ 急診少數需口服顯影劑的適應症之一；次選UGIS
   - ⭐ 心跳過速>120 bpm持續 → 即使CT陰性也需住院觀察（吻合口滲漏早期可CT陰性）
   - 處置：廣效抗生素+液體復甦+外科會診；不穩定→緊急手術；穩定→可考慮穿刺引流或內視鏡處置

2. 吻合口狹窄（GJ或JJ）
   - JJ狹窄：術後早期（第1週），患者不一定嘔吐；膽道肢（biliary limb）擴張→胃擴張→胃穿孔/腹膜炎 → 緊急手術（JJ重建+胃減壓）
   - GJ狹窄：術後數週至數月；典型阻塞症狀（噁心嘔吐腹痛）→ 內視鏡球囊擴張
   - 診斷：UGIS

3. 吻合口邊緣潰瘍（Marginal ulceration）
   - 位置：GJ吻合處；50%在術後3個月內發生
   - 危險因子：空腸暴露於未緩衝的胃酸、NSAIDs、幽門螺旋桿菌、抽菸
   - 症狀：上腹痛、噁心嘔吐、飲食不耐、吐血、黑便；嚴重→上消化道出血/穿孔
   - 穩定患者：PPI治療 + 門診GI追蹤（內視鏡確診）

4. 小腸阻塞（internal hernia占60%）
   - Internal hernia：多為延遲性併發症（體重減輕後腸繫膜間隙產生），可間歇性發作
   - RYGB患者阻塞可能無嘔吐（腸道解剖改變）
   - 診斷：疼痛發作時進行腹部CT（PO+IV顯影劑）
   - 黏連：也可在術後任何時間發生

5. Dumping syndrome（傾倒症候群，~75%患者）
   - 非手術急症但常見
   - 機制：高碳水化合物食物快速進入小腸（缺乏幽門緩衝）→ 腸擴張+液體移位+GI荷爾蒙分泌
   - 早期傾倒（進食後<30分鐘）：脫水、心跳過速、低血壓、腹痛、暈厥
   - 晚期傾倒（進食後2-4小時）：低血糖（餐後胰島素激增）
   - 急診治療：液體+電解質補充+飲食調整

PEARLS:
- 減重手術指多種不同術式，各有獨特解剖變化和特定併發症
- RYGB患者術後臨床檢查不可靠；心跳過速可能是唯一手術急症徵兆
- 高度懷疑手術急症 → 早期外科會診，CT影像閾值要低
- 術後腹痛為急診少數需口服顯影劑CT的適應症之一
- 吻合口狹窄和internal hernia都是阻塞性疾病，但RYGB患者可能無嘔吐
""",
        "clinical_summary": "RYGB術後腹痛：臨床檢查不可靠，心跳過速>120可能是唯一徵兆。主要併發症：吻合口滲漏(2%,最嚴重→CT+外科會診，持續心跳過速>120即使CT陰性需住院)、JJ狹窄(緊急手術)、GJ狹窄(內視鏡擴張)、Internal hernia(間歇性腹痛無嘔吐)、Dumping syndrome(75%)。術後腹痛為急診少數需口服顯影劑CT的適應症。",
        "topics": ["Procedural Skills"],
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
