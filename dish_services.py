from sqlalchemy.orm import Session
from models import ModelDish
from fastapi import Request, status, HTTPException
from response import create_response

def create_menu_dished_services(request: Request, db: Session, data):
    existing_dist = db.query(ModelDish).filter(ModelDish.dish_code == data.dish_code).first()
    if existing_dist:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail="Mã món ăn đã tồn tại")
    try:
        new_data = ModelDish(**data.model_dump())
        db.add(new_data)
        db.commit()
        db.refresh(new_data)
        return create_response(request, status.HTTP_201_CREATED, "Tạo món mới thành công!" , new_data)
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail= f"Đã xảy ra lỗi {e} hệ thống, không thể tạo món ăn."
        )

def get_menu_services(request: Request, db: Session):
    list_menu = db.query(ModelDish).all()
    if not list_menu:
        raise HTTPException(status_code = status.HTTP_204_NO_CONTENT, detail= "Danh sách món ăn hiện đang trống! ")
    data = [
        {   
            "id" : item.id,
            "dish_code": item.dish_code,
            "dish_name": item.dish_name,
            "calorie_count": item.calorie_count, 
            "price": item.price,
            "status": item.status
        }
        for item in list_menu
    ]

    return create_response(request, status.HTTP_200_OK, "Danh sách món ăn: ", data)

def get_menu_id_services(item_id: int , request: Request, db: Session):
    dish = db.query(ModelDish).filter(ModelDish.id == item_id).first()
    if not dish:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail= "Không tìm thấy món ăn ")
    data = {   
            "id" : dish.id,
            "dish_code": dish.dish_code,
            "dish_name": dish.dish_name,
            "calorie_count": dish.calorie_count, 
            "price": dish.price,
            "status": dish.status
           }

    return create_response(request, status.HTTP_200_OK, "Danh sách món ăn: ", data)

def put_menu_id_services(item_id: int, data , request: Request, db: Session):
    dished = db.query(ModelDish).filter(ModelDish.id == item_id).first()
    if not dished:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Không tồn tại món ăn"
        )
    try:
        update_data = data.model_dump(exclude_unset = True)
        for key, value in update_data.items():
            setattr(dished, key, value)

        data_update = {   
                "id" : dished.id,
                "dish_code": dished.dish_code,
                "dish_name": dished.dish_name,
                "calorie_count": dished.calorie_count, 
                "price": dished.price,
                "status": dished.status
            }
        db.commit()
        db.refresh(dished)

        return create_response(request, status.HTTP_200_OK, "Cập nhật thành công ", data_update)
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= f"Hệ thống đang lỗi {e}"
        )
# ĐÔI KHI YÊU CHỈ LÀ ÁNH MẮT VỘI NHÌN, LÀM TRÁI TIM CHẬM NHỊP, CHẲNG BUỒN LO O Ó

def delete_dished_services(item_id: int, request: Request, db: Session):
    dished = db.query(ModelDish).filter(ModelDish.id == item_id).first()
    if not dished:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Không tồn tại món ăn"
        )
    try:
        db.delete(dished)
        data_update = {   
                "id" : dished.id,
                "dish_code": dished.dish_code,
                "dish_name": dished.dish_name,
                "calorie_count": dished.calorie_count, 
                "price": dished.price,
                "status": dished.status
            }
        db.commit()
        db.refresh()
        return create_response(request, status.HTTP_200_OK, "Đã xóa thành công", data_update)
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= f"Hệ thống đang lỗi {e}"
        )


