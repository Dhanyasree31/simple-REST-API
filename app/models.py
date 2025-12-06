from sqlalchemy import Column, Integer, String, Float, Text
from .database import Base

class Robot(Base):
    __tablename__ = "robots"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    type = Column(String)
    status = Column(String)
    battery = Column(Float, default=100)
    location = Column(String, default="Unknown")
    mode = Column(String, default="idle")
    error = Column(String, nullable=True)

class RobotLog(Base):
    __tablename__ = "robot_logs"

    id = Column(Integer, primary_key=True, index=True)
    robot_id = Column(Integer)
    message = Column(Text)
