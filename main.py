from  pydantic import BaseModel, Field, EmailStr, field_validator, model_validator
import re

class Address(BaseModel):
    city: str = Field(min_length=2)
    street: str = Field(min_length=2)
    house_number: int = Field(gt=2)


class User(BaseModel):
    name: str = Field(min_length=1)
    age: int = Field(gt=0, lt=120)
    email: EmailStr
    is_employed: bool
    address: Address

    @field_validator('name')
    @classmethod
    def name_validator(cls, v):
        if not re.match('^[A-Za-z\s]+$', v):
            raise ValueError('name is not valid')
        return v

    @model_validator(mode='after')
    def is_employed_validate(self):
        if self.is_employed is True:
            if not (18<=self.age<=65):
                print('invalid age')
                raise ValueError('Age must be between 18 and 65')

        return self


