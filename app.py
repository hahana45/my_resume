from flask import Flask, jsonify, render_template, request
from models import db, Resume, CustomSection
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# 設定 SQLite 資料庫路徑
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'local_resume.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/init_db')
def init_db():
    with app.app_context():
        db.create_all()
        # 刪除舊資料（確保每次執行 init_db 都是最新內容）
        Resume.query.delete()
    
        my_resume = Resume(
            name="簡子涵",
            english_name="Chien Tzu Han",
            birthday="2001/11/4",
            gender="女",
            profile_pic="my_photo.jpg", # 圖片檔名
            hometown="新北市",
            status="待業中 (隨時可上班)",
            nickname="Hana",
            phone="0975-436-690", 
            email="kelly901104@gmail.com", 
            address="新北市樹林區立仁街22號",
            license="普通重型機車駕照",
            transportation="大眾運輸",
            education="""中原大學 資訊管理學系 畢業 (2021/9~2025/6);
                         樹林高中 畢業""",
            work_exp="""【銷售人員】Hundress均百韓飾 (桃園市中壢區) - 商品陳列與顧客服務;
                        【秘書工讀生】中原大學推廣教育處 (桃園市中壢區) - 文書處理、收發登記郵件、環境整潔""",
            job_preferences="全職工作",
            job_hours="日班、可配合輪班",
            job_days="錄取後隨時可上班",
            job_treatment="依公司規定", 
            job_location="新北市、台北市",
            job_title="資訊助理、資料庫助理",
            job_category="軟體及網路相關業",
            languages="""中文：精通;
                         英文：中等 (GEPT全民英檢中級);cert.jpg""",
            tech_skills="""程式語言：Python（資料擷取、基礎自動化）、PHP（資料庫串接）、Java（基本概念與語法）;
                            資料庫管理：MySQL（基本查詢、資料架構設計、資料串接）;
                            網頁開發：HTML/CSS、JavaScript（基礎前端互動）;
                            辦公工具：Excel、Word、Power BI;
                            核心軟實力：熟悉資訊系統操作，能快速掌握新平台與工具""",
            autobiography="""【關於我｜邏輯思維與資管專業的結合】
我是簡子涵，畢業於中原大學資訊管理學系。在學期間，我接觸了多元的資訊工具與系統課程，培養出以「流程優化」與「資料架構」為核心的問題解決能力。學習過程中，我習慣深入理解原理與背景，再將所學靈活應用到不同情境以提升效率。面對新工具或系統時，我會先建立紮實的邏輯，透過實作與反覆嘗試，在熟悉操作流程後逐步優化。

【技術經歷｜系統開發與數據處理的實作經驗】
資料庫管理：畢業專題以保養需求推薦為主題，前期負責設計頁面、後端資料建置，透過PHP連接前端系統資料寫入MySQL。後期支援各組員debug，將問題排除。
資料處理與視覺化：曾參加台北市黑客松，負責資料擷取工作，使用Python從網頁獲取資料與整理。此外，在不同課程中，將整理後的數據透過圖表進行視覺化呈現。
基礎前/後端開發：課程中參與購物網站開發專案，前端使用 HTML、CSS 與 JavaScript 進行頁面配置，後端使用MySQL進行資料庫連線與管理。
透過這些實作，我建立了嚴謹的程式邏輯，並培養了在過程中找出問題核心的耐心。我也體認到資訊領域需持續主動學習，才能應對快速變化的技術需求。

【工作經驗｜行政支援與服務現場的執行能力】
我具備行政助理與門市兼職經驗，曾於中原大學推廣教育處處理文書資料、回應學員問題；並在飾品店負責商品陳列、補貨與顧客服務。這些經驗讓我在不同情境中保持細心與效率，調整溝通方式以符合對象需求，能在日常工作中可靠地完成交辦事項。

【工作態度與職涯期待｜成為可靠的團隊成員且持續進步】
我重視工作細節，可以確保流程穩定順暢地運作。進入職場後，我希望向前輩學習專業實務，從中累積經驗並以正確且有效率的方式完成交辦任務。我目標在工作中持續精進技術實力，成為一名溝通良好、能與團隊並肩成長的資訊專業人員。""",
            projects="""【保養推薦機器人】
這個是我們的畢業專題，我們做了一個智慧保養品網站，使用者可以輸入自己的膚質，透過聊天機器人得到保養品建議，也能記錄購買紀錄跟到期提醒。
我主要負責的是後端跟資料庫的部分，依照使用者操作流程，設計資料結構，處理會員資料、商品資訊，確保前端操作時資料可以正確存取與正常運作。|FINAL.pdf;

【購物網站開發】
MagicRing是專題開發的一個前端網頁專案。這個專案設計使用者操作流程與畫面互動設計，讓使用者可以直覺地完成操作，而不是只是展示靜態頁面。在這個專案中，我與成員互相配合，從畫面規劃、功能流程設計到實際前端實作都有參與，是一個完整的前端實戰經驗。
另一專案是在既有的前端架構下，負責後端功能與資料處理的部分。在專案中，依照前端既有的操作流程，設計資料表結構，並撰寫後端CRUD邏輯，處理商品、訂單或使用者相關的資料存取，與前端進行資料交換，讓購物流程中的資料可以正確寫入與讀取。
|https://github.com/magicring0610/magicring.git""",
            attachments="""hackathon1.jpg|2024年5月
參加台北參加台北春季程式設計節＿城市儀表板大黑客松，將市政府提供資料清洗與視覺化，呈現簡單易瞭的圖表在儀表板上;
11044220.jpg|2025年6月
應屆畢於中原大學資訊管理學系學士學位"""
        )
        db.session.add(my_resume)
        db.session.commit()
    return "完整履歷資料庫初始化成功！請回到首頁。"



@app.route('/api/resume')
def get_resume():
    r = Resume.query.first()
    if r:
        # 這裡的 Key 要跟 HTML 裡的 ID 一致
        return jsonify({
            "name": r.name,
            "english_name": r.english_name,
            "birthday": r.birthday,
            "gender": r.gender,
            "profile_pic": r.profile_pic,
            "status": r.status,
            "hometown": r.hometown,   
            "nickname": r.nickname,
            "phone": r.phone,
            "email": r.email,
            "address": r.address,
            "license": r.license,
            "transportation": r.transportation,
            "education": r.education,
            "work_exp": r.work_exp,
            "job_preferences": r.job_preferences,
            "job_hours": r.job_hours,
            "job_days": r.job_days,
            "job_treatment": r.job_treatment,
            "job_location": r.job_location,
            "job_title": r.job_title,
            "job_category": r.job_category,
            "languages": r.languages,
            "tech_skills": r.tech_skills,
            "autobiography": r.autobiography,
            "projects": r.projects,
            "attachments": r.attachments
        })
    return jsonify({"error": "No data found"}), 404




@app.route('/api/custom_sections', methods=['GET'])
def get_custom_sections():
    sections = CustomSection.query.all()
    return jsonify([{
        "id": s.id,
        "title": s.title,
        "image_name": s.image_name,
        "description": s.description,
        "link": s.link
    } for s in sections])



@app.route('/api/custom_sections', methods=['POST'])
def add_custom_section():
    title = request.form.get('title')
    description = request.form.get('description')
    link = request.form.get('link')
    file = request.files.get('file') # 接收檔案

    image_name = None
    if file and file.filename != '':
        # 確保檔名安全，並儲存到 static/images
        filename = secure_filename(file.filename)
        upload_path = os.path.join('static', 'images', filename)
        file.save(upload_path)
        image_name = filename

    new_section = CustomSection(
        title=title,
        description=description,
        image_name=image_name,
        link=link
    )
    db.session.add(new_section)
    db.session.commit()
    return jsonify({"message": "儲存成功！"})



@app.route('/api/custom_sections/<int:section_id>', methods=['DELETE'])
def delete_section(section_id):
    section = CustomSection.query.get(section_id) # 根據 ID 找到那筆資料
    if section:
        db.session.delete(section) # 刪除
        db.session.commit() # 確認提交
        return jsonify({"message": "刪除成功"})
    return jsonify({"error": "找不到該項目"}), 404


@app.route('/api/custom_sections/<int:section_id>', methods=['PUT'])
def update_section(section_id):
    section = CustomSection.query.get(section_id)
    if not section:
        return jsonify({"error": "找不到該項目"}), 404

    # 接收 Form Data (因為可能有新圖片)
    section.title = request.form.get('title')
    section.description = request.form.get('description')
    section.link = request.form.get('link')

    file = request.files.get('file')
    if file and file.filename != '':
        filename = secure_filename(file.filename)
        upload_path = os.path.join('static', 'images', filename)
        file.save(upload_path)
        section.image_name = filename # 更新圖片檔名

    db.session.commit()
    return jsonify({"message": "修改成功！"})


if __name__ == '__main__':
    app.run(debug=True)    