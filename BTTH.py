from fastapi import FastAPI
from pydantic import BaseModel,Field
app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class VietHung(BaseModel):
    id: int
    name: str = Field(min_length=1)
    price: float = Field(gt=0)

@app.post("/products")
def add_product(new_product: VietHung):
    products.append(new_product)
    return {
        "Thêm sản phẩm thành công"
    }

@app.get("/products")
def show_product():
    return {
        "message": "Lấy danh sách sản phẩm thành công",
        "data": products
    }   

@app.delete("/products/{product_id}")
def delete_product(product_id: int):    
    for item in products:
        if item["id"] == product_id:
            products.remove(item)
            return {
                "Xoá sản phẩm thành công"
            }
    {
  "Detail": "Không tìm thấy sản phẩm"
}

