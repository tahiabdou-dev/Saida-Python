import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# 1. إعدادات الصفحة الأساسية
st.set_page_config(page_title="المحاضرة الخامسة - د. تاهي عبد الرحمان", layout="wide")

# 2. الهوية المؤسسية (Branding)
st.markdown("""
    <div style="text-align: center; background-color: #f0f2f6; padding: 20px; border-radius: 10px; border: 2px solid #d1d5db;">
        <h2 style="color: #1e3a8a;">جامعة سعيدة</h2>
        <h3 style="color: #1e3a8a;">كلية العلوم الاقتصادية والتجارية وعلوم التسيير</h3>
        <hr style="border: 1px solid #1e3a8a; width: 50%;">
        <h4 style="color: #111827;">المحاضرة الخامسة: تطبيقات حول التحليل الإحصائي والرسومات البيانية</h4>
        <h5 style="color: #374151;">من تقديم الدكتور: تاهي عبد الرحمان</h5>
    </div>
    <br>
""", unsafe_allow_html=True)

# 3. مقدمة عن قاعدة البيانات
st.header("📂 مقدمة: ما هي قاعدة بيانات Iris؟")
st.info("""
هذه البيانات مستخرجة مباشرة من مكتبة **Seaborn** في لغة البرمجة بايثون. 
تعتبر 'Iris Dataset' من أشهر قواعد البيانات التعليمية في العالم، وهي تحتوي على 150 ملاحظة لثلاثة أنواع من أزهار السوسن. 
القياسات تشمل: طول وعرض السبلة (Sepal)، وطول وعرض البتلة (Petal).
""")

# تحميل البيانات
@st.cache_data
def load_data():
    df = sns.load_dataset('iris')
    # تعريب أسماء الأعمدة للعرض فقط
    df_ar = df.copy()
    df_ar.columns = ['طول_السبلة', 'عرض_السبلة', 'طول_البتلة', 'عرض_البتلة', 'الفصيل']
    return df, df_ar

iris_raw, iris_ar = load_data()

# عرض الكود والبيانات
st.subheader("1. استدعاء البيانات في بايثون")
st.code('''
import seaborn as sns
# تحميل البيانات المدمجة في بايثون
df = sns.load_dataset('iris')
df.head()
''', language='python')

if st.button("عرض جدول البيانات ▶️"):
    st.dataframe(iris_ar.head(10))

st.markdown("---")

# 4. شرح المقاييس الإحصائية
st.header("🔢 المحور الأول: المقاييس الإحصائية الوصفية")

with st.expander("💡 شرح المفاهيم الإحصائية (إضغط للتفاصيل)"):
    st.write("""
    * **المتوسط الحسابي (Mean):** هو مجموع القيم مقسوماً على عددها، ويمثل مركز ثقل البيانات.
    * **الوسيط (Median):** هي القيمة التي تتوسط البيانات بعد ترتيبها تصاعدياً.
    * **المنوال (Mode):** هي القيمة الأكثر تكراراً في البيانات.
    * **الانحراف المعياري (Std Dev):** يقيس مدى تشتت أو ابتعاد البيانات عن متوسطها الحسابي.
    """)

st.write("سنقوم الآن بحساب هذه المقاييس لعمود **طول البتلة (Petal Length)**:")
st.code('''
column = df['petal_length']
stats = {
    "المتوسط": column.mean(),
    "الوسيط": column.median(),
    "المنوال": column.mode()[0],
    "الانحراف المعياري": column.std()
}
''', language='python')

if st.button("حساب النتائج الإحصائية ▶️"):
    col = iris_raw['petal_length']
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("المتوسط الحسابي", f"{col.mean():.2f}")
    c2.metric("الوسيط", f"{col.median():.2f}")
    c3.metric("المنوال", f"{col.mode()[0]:.2f}")
    c4.metric("الانحراف المعياري", f"{col.std():.2f}")

st.markdown("---")

# 5. الرسومات البيانية
st.header("📊 المحور الثاني: الرسومات البيانية الأساسية")

# أ. المدرج التكراري (Histogram)
st.subheader("أ- المدرج التكراري (Histogram)")
st.write("يستخدم لوصف توزيع البيانات وتكرار القيم في فئات محددة.")
st.code('''
sns.histplot(df['petal_length'], kde=True, color='purple')
''', language='python')
if st.button("رسم المدرج التكراري ▶️"):
    fig, ax = plt.subplots()
    sns.histplot(iris_raw['petal_length'], kde=True, color='purple', ax=ax)
    ax.set_title("توزيع طول البتلة")
    st.pyplot(fig)

# ب. المخطط الشريطي (Bar Chart)
st.subheader("ب- المخطط الشريطي (Bar Chart)")
st.write("يستخدم للمقارنة بين تكرار الفئات (الأنواع) المختلفة.")
st.code('''
sns.countplot(x='species', data=df)
''', language='python')
if st.button("رسم المخطط الشريطي ▶️"):
    fig, ax = plt.subplots()
    sns.countplot(x='species', data=iris_raw, palette='viridis', ax=ax)
    ax.set_title("عدد العينات لكل فصيل")
    st.pyplot(fig)

# ج. المخطط الدائري (Pie Chart)
st.subheader("ج- المخطط الدائري (Pie Chart)")
st.write("يستخدم لإظهار نسبة كل جزء من المجموع الكلي.")
st.code('''
# حساب النسب المئوية لكل نوع
counts = df['species'].value_counts()
plt.pie(counts, labels=counts.index, autopct='%1.1f%%')
''', language='python')
if st.button("رسم المخطط الدائري ▶️"):
    counts = iris_raw['species'].value_counts()
    fig = px.pie(values=counts.values, names=counts.index, title="نسبة الفصائل في البيانات")
    st.plotly_chart(fig)

st.markdown("---")
st.caption("تم إعداد هذا التطبيق التفاعلي لطلاب جامعة سعيدة - د. تاهي عبد الرحمان")
# ==========================================
# القسم الرابع: الرسومات البيانية (Data Visualization)
# ==========================================
st.header("4. الرسومات البيانية (Data Visualization)")
st.write("تساعدنا الرسومات في فهم البيانات بشكل بصري أسرع. اختر الرسم الذي تريد تنفيذه:")

# استخدام التبويبات (Tabs) لتنظيم الرسومات
tab1, tab2, tab3, tab4 = st.tabs(["مخطط التوزيع (KDE)", "مخطط التشتت (Scatter)", "مخطط التشتت ثلاثي الأبعاد", "مخطط الخط (Line)"])

with tab1:
    st.code('''
import seaborn as sns
import matplotlib.pyplot as plt

sns.displot(data=iris, x='petal_length', hue='species', kind='kde', fill=True)
plt.show()
    ''', language='python')
    if st.button("رسم التوزيع ▶️", key="plot1"):
        fig = sns.displot(data=iris, x='petal_length', hue='species', kind='kde', fill=True).fig
        st.pyplot(fig)

with tab2:
    st.code('''
plt.scatter(iris['sepal_length'], iris['sepal_width'])
plt.xlabel('Sepal Length')
plt.ylabel('Sepal Width')
plt.show()
    ''', language='python')
    if st.button("رسم التشتت ▶️", key="plot2"):
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.scatter(iris['sepal_length'], iris['sepal_width'], color='green')
        ax.set_xlabel('Sepal Length (cm)')
        ax.set_ylabel('Sepal Width (cm)')
        st.pyplot(fig)

with tab3:
    st.code('''
import plotly.express as px

fig = px.scatter_3d(iris, x='sepal_length', y='sepal_width', z='petal_length', color='species')
fig.show()
    ''', language='python')
    if st.button("الرسم ثلاثي الأبعاد ▶️", key="plot3"):
        fig3d = px.scatter_3d(iris, x='sepal_length', y='sepal_width', z='petal_length', color='species', title='3D Scatter Plot')
        st.plotly_chart(fig3d)

with tab4:
    st.code('''
plt.plot(iris['sepal_length'])
plt.show()
    ''', language='python')
    if st.button("الرسم الخطي ▶️", key="plot4"):
        fig_line, ax_line = plt.subplots(figsize=(10, 4))
        ax_line.plot(iris['sepal_length'])
        ax_line.set_title('Sepal Length')
        st.pyplot(fig_line)