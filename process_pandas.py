import pandas as pd
import time
import os
import psutil

file_path = "big_gender_voice.csv"

start_time = time.time()
chunk_size = 500000  # نصف مليون صف في كل مرة
total_rows = 0

for chunk in pd.read_csv(file_path, chunksize=chunk_size):
    # هنا نقوم بالمعالجة (مثلاً حساب متوسط تردد الصوت)
    _ = chunk['meanfreq'].mean()
    total_rows += len(chunk)

execution_time = time.time() - start_time

print(f"Pandas Chunking: {time.time() - start_time:.2f} ثانية")

def get_memory_usage():
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / (1024 * 1024)  # تحويل من Byte إلى MB

# --- ضع هذا الجزء في نهاية كل ملف معالجة ---
current_mem = get_memory_usage()

# أضف هذا في نهاية كل ملف مع تغيير الاسم والوقت
with open("results.csv", "a") as f:
    # سيقوم بكتابة: اسم_الطريقة,الوقت
    f.write(f"Pandas Chunks,{execution_time},{current_mem}\n")