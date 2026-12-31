import subprocess
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5-coder:3b"

def ask_local_ai(prompt):
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })
    return response.json()["response"]

def run_python_safely(code):
    forbidden = ["os.system", "rm -rf", "subprocess", "shutil.rmtree"]
    if any(word in code for word in forbidden):
        return False, "SECURITY BLOCK: मानव अनुमति के बिना सिस्टम कमांड वर्जित है।"
    
    with open("temp_task.py", "w") as f:
        f.write(code)
    
    result = subprocess.run(["python3", "temp_task.py"], capture_output=True, text=True, timeout=10)
    if result.returncode == 0:
        return True, result.stdout
    return False, result.stderr

def self_correcting_agent(user_goal, max_retries=4):
    print(f"\n🎯 लक्ष्य: {user_goal}\n")
    prompt = f"Write ONLY executable Python code (no markdown, no explanation) to solve: {user_goal}"
    
    for attempt in range(1, max_retries + 1):
        print(f"🔄 प्रयास {attempt}: स्वतंत्र AI सोच रहा है...")
        raw_code = ask_local_ai(prompt).replace("```python", "").replace("```", "").strip()
        
        success, output = run_python_safely(raw_code)
        if success:
            print(f"✅ सफल! (100% ऑफलाइन और स्वतंत्र)\nआउटपुट:\n{output}")
            return raw_code
        else:
            print(f"⚠️ त्रुटि मिली, AI खुद को सुधार रहा है...\nत्रुटि: {output}")
            prompt = f"The previous code failed with error:\n{output}\n\nCode was:\n{raw_code}\nFix the code and return ONLY valid Python code."
            
    return "❌ अधिकतम प्रयास पूरे हुए, मानव हस्तक्षेप की आवश्यकता है।"

if __name__ == "__main__":
    self_correcting_agent("Write a Python function to calculate the sum of all prime numbers from 1 to 1000 and print the result.")
