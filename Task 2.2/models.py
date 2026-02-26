from pydantic import BaseModel
from pydantic import field_validator

bad_words = ["рофл", "кринж", "вайб"]


class FeedBack(BaseModel):
    name: str
    massage: str
    
    @field_validator('name')
    @classmethod 
    def check_name (cls, v):
        if len(v) < 3 or len(v) > 51:
            raise ValueError("Ошибка символов")
        return v
    
    @field_validator('massage')
    @classmethod 
    def check_massage (cls, v):
        if len(v) < 10 or len(v) > 501:
            raise ValueError("Ошибка символов")
        
        v_lower = v.lower()
        for word in bad_words:
            if word in v_lower:
                raise ValueError(f"Сообщение содержит запрещенное слово: {word}")
        
        return v
