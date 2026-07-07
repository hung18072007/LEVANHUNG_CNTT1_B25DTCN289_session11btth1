from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from schemas import InventoryCreate, InventoryResponse
import inventory_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/inventories", response_model=InventoryResponse, status_code=status.HTTP_201_CREATED)
def create_inventory(payload: InventoryCreate, db: Session = Depends(get_db)):
    check_exist = inventory_service.check_warehouse_exists(db, payload.warehouse_code)

    if check_exist:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )

    return inventory_service.save_new_inventory(db, payload)