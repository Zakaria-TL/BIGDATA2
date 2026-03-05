import pandas as pd
import matplotlib.pyplot as plt
import os

results_file = "results.csv"

if not os.path.exists(results_file):
    print("خطأ: ملف النتائج غير موجود.")
else:
    # قراءة الأعمدة الثلاثة
    df = pd.read_csv(results_file, names=['Method', 'Time', 'RAM'])

    # إنشاء شكل يحتوي على رسمين بيانيين
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # المخطط الأول: زمن التنفيذ
    ax1.bar(df['Method'], df['Time'], color=['skyblue', 'orange', 'lightgreen'])
    ax1.set_title('Execution Time (Seconds)')
    ax1.set_ylabel('Time (s)')
    for i, v in enumerate(df['Time']):
        ax1.text(i, v + 0.5, f"{v}s", ha='center')

    # المخطط الثاني: استهلاك الذاكرة
    ax2.bar(df['Method'], df['RAM'], color=['blue', 'darkorange', 'green'])
    ax2.set_title('RAM Usage (Megabytes)')
    ax2.set_ylabel('Memory (MB)')
    # نضع حداً أعلى للمحور لبيان أننا لم نستهلك الـ 7GB كاملة
    ax2.set_ylim(0, max(df['RAM']) + 100)
    for i, v in enumerate(df['RAM']):
        ax2.text(i, v + 5, f"{v:.1f}MB", ha='center')

    plt.tight_layout()
    plt.savefig('final_comparison_report.png')
    plt.show()