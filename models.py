from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# 儲存基本資料
class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    english_name = db.Column(db.String(100))
    birthday = db.Column(db.String(50))
    gender = db.Column(db.String(10))
    profile_pic = db.Column(db.String(200)) 
    status = db.Column(db.String(50))
    hometown = db.Column(db.String(50))
    nickname = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    address = db.Column(db.String(200))
    license = db.Column(db.String(100))
    transportation = db.Column(db.String(100))
    education = db.Column(db.Text)      
    work_exp = db.Column(db.Text)       
    job_preferences = db.Column(db.String(50))
    job_hours = db.Column(db.String(50))
    job_days = db.Column(db.String(50))
    job_treatment = db.Column(db.String(50))
    job_location = db.Column(db.String(50))
    job_title = db.Column(db.String(50))
    job_category = db.Column(db.String(50))
    languages = db.Column(db.Text)      
    tech_skills = db.Column(db.Text)    
    autobiography = db.Column(db.Text)  
    projects = db.Column(db.Text)       
    attachments = db.Column(db.Text)    
    
# 儲存不限數量的「自訂內容」
class CustomSection(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    image_name = db.Column(db.String(100)) 
    description = db.Column(db.Text, nullable=False)      
    link = db.Column(db.String(200))      