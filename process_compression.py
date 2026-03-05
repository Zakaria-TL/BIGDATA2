import pandas as pd
import time
import os
import psutil

original_file = "big_gender_voice.csv"
compressed_file = "big_gender_voice.csv.gz"

# # --- الخطوة 1: ضغط الملف (نقوم بها مرة واحدة فقط) ---
# if not os.path.exists(compressed_file):
#     print("جاري ضغط الملف (7GB)... قد يستغرق هذا وقتاً طويلاً لأن الضغط يستهلك CPU...")
#     # نقرأ الملف الأصلي كـ chunks ونحفظه مضغوطاً
#     for chunk in pd.read_csv(original_file, chunksize=1000000):
#         chunk.to_csv(compressed_file, mode='a', index=False, compression='gzip', header=not os.path.exists(compressed_file))
#     print("تم الانتهاء من الضغط!")

# --- الخطوة 2: قياس وقت قراءة الملف المضغوط ---
start_time = time.time()
print("جاري قراءة ومعالجة الملف المضغوط...")

# Pandas تكتشف الضغط تلقائياً من اللاحقة .gz
df = pd.read_csv(original_file)
total_rows = len(df)



execution_time = time.time() - start_time
end_time = time.time()

# --- الخطوة 3: عرض النتائج للمقارنة ---
original_size_gb = os.path.getsize(original_file) / (1024**3)
compressed_size_gb = os.path.getsize(compressed_file) / (1024**3)

print("-" * 30)
print(f"Compression Handling Time: {end_time - start_time:.2f} ثانية")
print(f"Original Size: {original_size_gb:.2f} GB")
print(f"Compressed Size: {compressed_size_gb:.2f} GB")
print(f"نسبة التوفير في المساحة: {((original_size_gb - compressed_size_gb) / original_size_gb) * 100:.1f}%")

def get_memory_usage():
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / (1024 * 1024)  # تحويل من Byte إلى MB

# --- ضع هذا الجزء في نهاية كل ملف معالجة ---
current_mem = get_memory_usage()

# أضف هذا في نهاية كل ملف مع تغيير الاسم والوقت
with open("results.csv", "a") as f:
    # سيقوم بكتابة: اسم_الطريقة,الوقت
    f.write(f"Compression GZIP,{execution_time},{current_mem}\n")