from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func

db = SQLAlchemy()

class BaseModel(db.Model):
    __abstract__ = True  # 這個類不會在數據庫中創建表格

    created_at = db.Column(db.DateTime, default=func.now())
    updated_at = db.Column(db.DateTime, default=func.now(), onupdate=func.now())

    def to_dict(self):
        return {c.name: getattr(self, c.name, None) for c in self.__table__.columns}