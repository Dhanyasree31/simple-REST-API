from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
from .models import Robot, RobotLog
from .auth import verify_token

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/robots")
def register_robot(data: dict, db: Session = Depends(get_db)):
    robot = Robot(**data)
    db.add(robot)
    db.commit()
    return robot

@router.put("/robots/{robot_id}/status")
def update_status(robot_id: int, data: dict, db: Session = Depends(get_db)):
    robot = db.query(Robot).filter(Robot.id == robot_id).first()
    if not robot:
        return {"error": "Robot not found"}

    for key, value in data.items():
        setattr(robot, key, value)

    db.commit()
    return robot

@router.get("/robots")
def list_robots(db: Session = Depends(get_db)):
    return db.query(Robot).all()

@router.get("/robots/{robot_id}")
def get_robot(robot_id: int, db: Session = Depends(get_db)):
    robot = db.query(Robot).filter(Robot.id == robot_id).first()
    if not robot:
        return {"error": "Robot not found"}
    return robot

@router.post("/robots/{robot_id}/logs")
def add_log(robot_id: int, data: dict, db: Session = Depends(get_db)):
    log = RobotLog(robot_id=robot_id, message=data["message"])
    db.add(log)
    db.commit()
    return log

@router.get("/robots/{robot_id}/logs")
def get_logs(robot_id: int, db: Session = Depends(get_db)):
    return db.query(RobotLog).filter(RobotLog.robot_id == robot_id).all()
