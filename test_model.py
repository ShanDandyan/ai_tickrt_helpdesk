from model import predict_ticket

examples = [
    "I forgot my password and cannot log in",
    "How much vacation do I have left?",
    "My account has been locked",
    "I want to apply for leave",
    "Where can I download my salary slip",
    "My laptop is making a strange noise"
]

for text in examples:
    result = predict_ticket(text)
    print("\nTICKET:", text)
    print("INTENT:", result["intent"])
    print("CONFIDENCE:", result["confidence"])
    print("STATUS:", result["status"])
    print("ANSWER:", result["answer"])
