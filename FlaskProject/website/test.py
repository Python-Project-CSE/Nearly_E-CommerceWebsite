from intasend import APIService

API_PUBLISHABLE_KEY = 'ISPubKey_test_490d78ed-d6dd-4094-8fd6-ad06a80e452b'
API_TOKEN = 'ISSecretKey_test_64d76e05-753d-4aee-8d10-5b06b1588024'



service = APIService(
    token=API_TOKEN,
    publishable_key=API_PUBLISHABLE_KEY,
    test=True
)


create_order = service.collect.mpesa_stk_push(
    phone_number="254712345678",       # ✅ Correct format
    email="luciferkill.007@gmail.com",
    amount=500,                         # ✅ Numeric, not string
    narrative="Purchase of items"
)

print(create_order)
