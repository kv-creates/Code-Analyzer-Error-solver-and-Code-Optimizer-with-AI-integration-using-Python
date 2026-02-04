import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import ast
import re
from threading import Thread
from collections import deque

class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop() if self.items else None
    def peek(self):
        return self.items[-1] if self.items else None
    def is_empty(self):
        return len(self.items) == 0
    def size(self):
        return len(self.items)

class Queue:
    def __init__(self):
        self.items = deque()
    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        return self.items.popleft() if self.items else None
    def is_empty(self):
        return len(self.items) == 0
    def size(self):
        return len(self.items)

class ErrorCache:
    def __init__(self, max_size=10):
        self.cache = {}
        self.access_order = deque()
        self.max_size = max_size
    def get(self, key):
        if key in self.cache:
            self.access_order.remove(key)
            self.access_order.append(key)
            return self.cache[key]
        return None
    def set(self, key, value):
        if key in self.cache:
            self.access_order.remove(key)
        elif len(self.cache) >= self.max_size:
            oldest = self.access_order.popleft()
            del self.cache[oldest]
        self.cache[key] = value
        self.access_order.append(key)

class CodeAnalyzer:
    def __init__(self):
        self.complexity_patterns = {
            r'for\s+\w+\s+in\s+range\([^)]+\):(?:\s*for\s+\w+\s+in\s+range\([^)]+\):)+': 'O(n²)',
            r'for\s+\w+\s+in\s+range\([^)]+\):(?:\s*for\s+\w+\s+in\s+range\([^)]+\):){2}': 'O(n³)',
            r'for\s+\w+\s+in\s+range\([^)]+\):': 'O(n)',
            r'while\s+[^:]+:': 'O(n)',
            r'\.sort\(\)': 'O(n log n)',
            r'sorted\(': 'O(n log n)'
        }
        self.error_history = Stack()
        self.analysis_queue = Queue()
        self.cache = ErrorCache()
    def analyze_complexity(self, code):
        cached = self.cache.get(code)
        if cached:
            return cached
        max_complexity = 'O(1)'
        complexities = []
        for pattern, complexity in self.complexity_patterns.items():
            if re.search(pattern, code, re.MULTILINE):
                complexities.append(complexity)
        if 'O(n³)' in complexities:
            max_complexity = 'O(n³)'
        elif 'O(n²)' in complexities:
            max_complexity = 'O(n²)'
        elif 'O(n log n)' in complexities:
            max_complexity = 'O(n log n)'
        elif 'O(n)' in complexities:
            max_complexity = 'O(n)'
        self.cache.set(code, max_complexity)
        return max_complexity
    def detect_errors(self, code):
        errors = []
        try:
            ast.parse(code)
        except SyntaxError as e:
            errors.append(f"Syntax Error: {str(e)}")
            self.error_history.push(errors[0])
            return errors
        if 'list.append' in code or 'list.remove' in code:
            errors.append("Error: Using 'list' as variable name")
        if re.search(r'for\s+\w+\s+in\s+range\([^)]+\):[\s\S]*?\.append\([^)]+\)', code):
            errors.append("Warning: Appending in loop")
        if re.search(r'for\s+\w+\s+in\s+range\([^)]+\):(?:\s*for\s+\w+\s+in\s+range\([^)]+\):)+', code):
            errors.append("Performance: Nested loops O(n²)")
        if re.search(r'if\s+\w+\s+in\s+\[', code):
            errors.append("Optimization: Use set not list")
        for error in errors:
            self.error_history.push(error)
        return errors

class HuggingFaceAPI:
    def __init__(self):
        self.client = None
        self.api_key = None
        self.model = "zai-org/GLM-4.7-Flash:novita"
    def set_api_key(self, key):
        self.api_key = key
        try:
            from openai import OpenAI
            self.client = OpenAI(base_url="https://router.huggingface.co/v1", api_key=key)
            return True
        except:
            return False
    def analyze_errors(self, code):
        if not self.client:
            return "Error: API key not set"
        prompt = f"""Analyze this Python code for errors:
{code}
Provide:
1. All errors found
2. Fixed code
3. Explanation"""
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert Python code analyzer."},
                    {"role": "user", "content": prompt}
                ]
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"
    def optimize_code(self, code):
        if not self.client:
            return "Error: API key not set"
        prompt = f"""Optimize this Python code:
{code}
Provide:
1. Optimized code
2. Big-O before and after
3. Explanation"""
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert in algorithms and optimization."},
                    {"role": "user", "content": prompt}
                ]
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"

class DSAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DSA Error Solver & Code Optimizer")
        self.root.geometry("1000x700")
        self.analyzer = CodeAnalyzer()
        self.api = HuggingFaceAPI()
        self.setup_ui()
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        api_frame = ttk.LabelFrame(main_frame, text="HF Token", padding="5")
        api_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(api_frame, text="Token:").pack(side=tk.LEFT, padx=5)
        self.token_entry = ttk.Entry(api_frame, width=40, show="*")
        self.token_entry.pack(side=tk.LEFT, padx=5)
        ttk.Button(api_frame, text="Set", command=self.set_token).pack(side=tk.LEFT, padx=5)
        paned = ttk.PanedWindow(main_frame, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True)
        left_frame = ttk.Frame(paned)
        paned.add(left_frame, weight=1)
        ttk.Label(left_frame, text="Python Code:", font=('Arial', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        self.code_input = scrolledtext.ScrolledText(left_frame, height=20, font=('Consolas', 9))
        self.code_input.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        btn_frame = ttk.Frame(left_frame)
        btn_frame.pack(pady=5)
        ttk.Button(btn_frame, text="Analyze", command=self.analyze).pack(side=tk.LEFT, padx=3)
        ttk.Button(btn_frame, text="AI Fix", command=self.ai_fix).pack(side=tk.LEFT, padx=3)
        ttk.Button(btn_frame, text="AI Optimize", command=self.ai_optimize).pack(side=tk.LEFT, padx=3)
        ttk.Button(btn_frame, text="Clear", command=self.clear).pack(side=tk.LEFT, padx=3)
        right_frame = ttk.Frame(paned)
        paned.add(right_frame, weight=1)
        ttk.Label(right_frame, text="Results:", font=('Arial', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        self.output = scrolledtext.ScrolledText(right_frame, height=20, font=('Consolas', 9))
        self.output.pack(fill=tk.BOTH, expand=True)
        self.status = ttk.Label(main_frame, text="Ready | Using Stack, Queue, Cache (DSA)", relief=tk.SUNKEN)
        self.status.pack(fill=tk.X, pady=(5, 0))
    def set_token(self):
        token = self.token_entry.get().strip()
        if token:
            if self.api.set_api_key(token):
                messagebox.showinfo("Success", "Token set")
            else:
                messagebox.showerror("Error", "Install: pip install openai")
        else:
            messagebox.showwarning("Warning", "Enter token")
    def analyze(self):
        code = self.code_input.get('1.0', tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "Enter code")
            return
        errors = self.analyzer.detect_errors(code)
        complexity = self.analyzer.analyze_complexity(code)
        self.output.delete('1.0', tk.END)
        self.output.insert('1.0', f"Complexity: {complexity}\n\n")
        if errors:
            self.output.insert(tk.END, "Errors:\n")
            for i, error in enumerate(errors, 1):
                self.output.insert(tk.END, f"{i}. {error}\n")
        else:
            self.output.insert(tk.END, "No errors")
        self.status.config(text=f"Analysis done - {complexity} | History: {self.analyzer.error_history.size()} errors")
    def ai_fix(self):
        code = self.code_input.get('1.0', tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "Enter code")
            return
        if not self.api.client:
            messagebox.showwarning("Warning", "Set token first")
            return
        self.status.config(text="AI analyzing...")
        self.output.delete('1.0', tk.END)
        self.output.insert('1.0', "Processing...\n")
        def process():
            result = self.api.analyze_errors(code)
            self.root.after(0, lambda: self.display(result, "AI Fix"))
        Thread(target=process, daemon=True).start()
    def ai_optimize(self):
        code = self.code_input.get('1.0', tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "Enter code")
            return
        if not self.api.client:
            messagebox.showwarning("Warning", "Set token first")
            return
        self.status.config(text="AI optimizing...")
        self.output.delete('1.0', tk.END)
        self.output.insert('1.0', "Processing...\n")
        def process():
            result = self.api.optimize_code(code)
            self.root.after(0, lambda: self.display(result, "AI Optimize"))
        Thread(target=process, daemon=True).start()
    def display(self, result, mode):
        self.output.delete('1.0', tk.END)
        self.output.insert('1.0', result)
        self.status.config(text=f"{mode} complete | Cache: {len(self.analyzer.cache.cache)} items")
    def clear(self):
        self.code_input.delete('1.0', tk.END)
        self.output.delete('1.0', tk.END)
        self.status.config(text="Ready | DSA structures active")

def main():
    root = tk.Tk()
    app = DSAApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
