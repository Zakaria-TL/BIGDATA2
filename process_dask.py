import dask.dataframe as dd
import time
import psutil
import os

file_path = "big_gender_voice.csv"

start_time = time.time()
# Dask لا يقرأ الملف فعلياً الآن، بل يضع "خطة" للعمل
ddf = dd.read_csv(file_path)
result = ddf['meanfreq'].mean().compute() # compute() هي التي تطلق التنفيذ

execution_time = time.time() - start_time

print(f"Dask Processing: {time.time() - start_time:.2f} ثانية")

def get_memory_usage():
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / (1024 * 1024)  # تحويل من Byte إلى MB

# --- ضع هذا الجزء في نهاية كل ملف معالجة ---
current_mem = get_memory_usage()

# أضف هذا في نهاية كل ملف مع تغيير الاسم والوقت
with open("results.csv", "a") as f:
    # سيقوم بكتابة: اسم_الطريقة,الوقت
    f.write(f"Dask Parallel,{execution_time:.2f},{current_mem}\n")