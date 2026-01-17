import inspect
from schemas import UserAuthSchema

print(f"UserAuthSchema loaded from: {inspect.getfile(UserAuthSchema)}")
print("UserAuthSchema fields:")
for field_name in UserAuthSchema().fields:
    print(f"  {field_name}")
