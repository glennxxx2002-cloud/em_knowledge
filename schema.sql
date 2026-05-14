-- =============================================
-- Emergency Medicine Knowledge Base Schema
-- =============================================

-- 急診主題分類（支援樹狀結構）
CREATE TABLE IF NOT EXISTS em_topics (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    name_zh VARCHAR(100),
    parent_id INTEGER REFERENCES em_topics(id),
    created_at TIMESTAMP DEFAULT NOW()
);

-- PubMed 文章
CREATE TABLE IF NOT EXISTS articles (
    id SERIAL PRIMARY KEY,
    pmid VARCHAR(20) UNIQUE NOT NULL,
    title TEXT NOT NULL,
    abstract TEXT,
    authors TEXT[],
    journal VARCHAR(200),
    pub_date DATE,
    doi VARCHAR(200),
    is_free_full_text BOOLEAN DEFAULT FALSE,
    pdf_path TEXT,
    study_design VARCHAR(50),   -- RCT / cohort / review / case-series / meta-analysis
    evidence_level VARCHAR(10), -- 1a / 1b / 2a / 2b / 3 / 4 / 5
    pico_p TEXT,                -- Population
    pico_i TEXT,                -- Intervention
    pico_c TEXT,                -- Comparison
    pico_o TEXT,                -- Outcome
    clinical_summary TEXT,      -- AI 生成的臨床重點摘要
    raw_json JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- 臨床指引
CREATE TABLE IF NOT EXISTS guidelines (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    title_zh TEXT,
    organization VARCHAR(200),  -- ACEP / AHA / ILCOR / 台灣急診醫學會
    pub_year INTEGER,
    version VARCHAR(50),
    source_url TEXT,
    content TEXT,
    clinical_summary TEXT,      -- AI 生成摘要
    created_at TIMESTAMP DEFAULT NOW()
);

-- 文章 ↔ 主題
CREATE TABLE IF NOT EXISTS article_topics (
    article_id INTEGER REFERENCES articles(id) ON DELETE CASCADE,
    topic_id INTEGER REFERENCES em_topics(id) ON DELETE CASCADE,
    relevance FLOAT DEFAULT 1.0,
    PRIMARY KEY (article_id, topic_id)
);

-- 指引 ↔ 主題
CREATE TABLE IF NOT EXISTS guideline_topics (
    guideline_id INTEGER REFERENCES guidelines(id) ON DELETE CASCADE,
    topic_id INTEGER REFERENCES em_topics(id) ON DELETE CASCADE,
    PRIMARY KEY (guideline_id, topic_id)
);

-- 全文搜尋索引
CREATE INDEX IF NOT EXISTS idx_articles_title ON articles USING GIN (to_tsvector('english', title));
CREATE INDEX IF NOT EXISTS idx_articles_abstract ON articles USING GIN (to_tsvector('english', coalesce(abstract, '')));
CREATE INDEX IF NOT EXISTS idx_articles_summary ON articles USING GIN (to_tsvector('english', coalesce(clinical_summary, '')));
CREATE INDEX IF NOT EXISTS idx_articles_pub_date ON articles(pub_date DESC);
CREATE INDEX IF NOT EXISTS idx_articles_journal ON articles(journal);

-- =============================================
-- 初始主題分類（急診醫學）
-- =============================================
INSERT INTO em_topics (name, name_zh) VALUES
    ('Resuscitation', '復甦術'),
    ('Cardiovascular', '心臟血管'),
    ('Respiratory', '呼吸'),
    ('Neurology', '神經'),
    ('Trauma', '外傷'),
    ('Infectious Disease', '感染症'),
    ('Toxicology', '毒物'),
    ('Pediatric EM', '兒科急診'),
    ('Procedural Skills', '技術操作'),
    ('Ultrasound', '超音波'),
    ('Pain Management', '疼痛處置')
ON CONFLICT (name) DO NOTHING;

-- 子主題：Resuscitation
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'ACLS', 'ACLS', id FROM em_topics WHERE name = 'Resuscitation'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Post-Cardiac Arrest Care', '心跳停止後處置', id FROM em_topics WHERE name = 'Resuscitation'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Airway Management', '呼吸道處置', id FROM em_topics WHERE name = 'Resuscitation'
ON CONFLICT (name) DO NOTHING;

-- 子主題：Cardiovascular
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'ACS', '急性冠心症', id FROM em_topics WHERE name = 'Cardiovascular'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Heart Failure', '心臟衰竭', id FROM em_topics WHERE name = 'Cardiovascular'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Arrhythmia', '心律不整', id FROM em_topics WHERE name = 'Cardiovascular'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Aortic Emergency', '主動脈急症', id FROM em_topics WHERE name = 'Cardiovascular'
ON CONFLICT (name) DO NOTHING;

-- 子主題：Respiratory
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Pulmonary Embolism', '肺栓塞', id FROM em_topics WHERE name = 'Respiratory'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Asthma / COPD', '氣喘 / 慢阻肺', id FROM em_topics WHERE name = 'Respiratory'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Pneumonia', '肺炎', id FROM em_topics WHERE name = 'Respiratory'
ON CONFLICT (name) DO NOTHING;

-- 子主題：Neurology
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Stroke', '腦中風', id FROM em_topics WHERE name = 'Neurology'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Seizure', '癲癇', id FROM em_topics WHERE name = 'Neurology'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Altered Mental Status', '意識變化', id FROM em_topics WHERE name = 'Neurology'
ON CONFLICT (name) DO NOTHING;

-- 子主題：Infectious Disease
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Sepsis', '敗血症', id FROM em_topics WHERE name = 'Infectious Disease'
ON CONFLICT (name) DO NOTHING;
INSERT INTO em_topics (name, name_zh, parent_id)
SELECT 'Fever Workup', '發燒評估', id FROM em_topics WHERE name = 'Infectious Disease'
ON CONFLICT (name) DO NOTHING;
