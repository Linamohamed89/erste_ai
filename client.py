import requests

# عنوان الـ API
API_URL = "http://127.0.0.1:8000"

def ask_question(question: str):
    """يرسل سؤالاً للـ API ويرجع الإجابة"""
    response = requests.post(
        f"{API_URL}/ask",
        json={"question": question}
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"📤 السؤال: {data['question']}")
        print(f"🤖 الإجابة: {data['answer']}")
        print(f"⚙️  النموذج: {data['model']}")
    else:
        print(f"❌ خطأ {response.status_code}: {response.text}")


# اختبار
if __name__ == "__main__":
    print("=" * 50)
    print("🤖 AI API Client")
    print("=" * 50)
    
    while True:
        question = input("\nاكتب سؤالك (أو 'exit' للخروج): ").strip()
        
        if question.lower() in ["exit", "quit", "خروج"]:
            print("👋 مع السلامة!")
            break
        
        if not question:
            continue
        
        ask_question(question)
