from sqlalchemy.orm import Session
from models import InventoryModel
from schemas import InventoryCreate

def check_warehouse_exists(db: Session, warehouse_code: str):
    return db.query(InventoryModel).filter(
        InventoryModel.warehouse_code == warehouse_code
    ).first()

def save_new_inventory(db: Session, payload: InventoryCreate):
    new_item = InventoryModel(
        warehouse_code=payload.warehouse_code,
        location=payload.location
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item