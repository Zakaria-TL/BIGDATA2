import pandas as pd
import numpy as np
import os


def generate_big_csv(filename, target_gb=7.0):
    print(f"جاري إنشاء ملف بحجم {target_gb} جيجابايت... قد يستغرق هذا دقائق.")

    # تقدير عدد الصفوف (تقريبًا 1 مليون صف يساوي 100-150 ميجابايت حسب عدد الأعمدة)
    rows_per_chunk = 1_000_000
    num_chunks = int((target_gb * 1024) / 120)  # تقدير تقريبي

    header = True
    for i in range(num_chunks):
        # إنشاء بيانات عشوائية تحاكي خصائص الصوت
        df = pd.DataFrame({
            'meanfreq': np.random.rand(rows_per_chunk),
            'sd': np.random.rand(rows_per_chunk),
            'median': np.random.rand(rows_per_chunk),
            'Q25': np.random.rand(rows_per_chunk),
            'Q75': np.random.rand(rows_per_chunk),
            'IQR': np.random.rand(rows_per_chunk),
            'label': np.random.choice(['male', 'female'], rows_per_chunk)
        })

        df.to_csv(filename, mode='a', index=False, header=header)
        header = False
        print(f"تمت كتابة الجزء {i + 1}/{num_chunks}")

    print(f"تم الانتهاء! حجم الملف الحالي: {os.path.getsize(filename) / (1024 ** 3):.2f} GB")


# تشغيل الدالة
file_path = "big_gender_voice.csv"
generate_big_csv(file_path)