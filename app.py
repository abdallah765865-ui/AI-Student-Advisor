
import streamlit as st
import json
from pathlib import Path

# =====================================
# 1. إعداد التطبيق
# =====================================

st.set_page_config(
    page_title="مستشارك الدراسي الذكي",
    page_icon="🎓",
    layout="wide"
)

DATA_FILE = Path("student_data.json")

# =====================================
# 2. البيانات
# =====================================

def load_data():
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (OSError, json.JSONDecodeError):
            return {}
    return {}


if "initialized" not in st.session_state:
    data = load_data()

    st.session_state.name = data.get("name", "")
    st.session_state.stage = data.get("stage", "المرحلة الثانوية")
    st.session_state.goal = data.get("goal", "")
    st.session_state.interests = data.get("interests", {})
    st.session_state.abilities = data.get("abilities", {})
    st.session_state.subjects = data.get("subjects", [])

    st.session_state.current_page = "الرئيسية"
    st.session_state.initialized = True


def save_data():
    data = {
        "name": st.session_state.name,
        "stage": st.session_state.stage,
        "goal": st.session_state.goal,
        "interests": st.session_state.interests,
        "abilities": st.session_state.abilities,
        "subjects": st.session_state.subjects
    }

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def go_to(page):
    st.session_state.current_page = page


def back_home():
    st.session_state.current_page = "الرئيسية"


# =====================================
# 3. التصميم
# =====================================

st.markdown("""
<style>

.stApp {
    direction: rtl;
    background-color: #F3F7FC;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label {
    direction: rtl;
    text-align: right;
}

h1, h2, h3 {
    color: #173B67;
}

p {
    color: #455A73;
    line-height: 1.9;
}

.hero {
    background: white;
    padding: 32px;
    border-radius: 20px;
    border: 1px solid #DCE7F3;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 34px;
    color: #173B67;
}

.hero p {
    font-size: 18px;
}

.tile {
    background: white;
    border: 1px solid #DCE7F3;
    border-radius: 18px;
    padding: 22px;
    min-height: 125px;
    margin-bottom: 8px;
}

.tile h3 {
    color: #24558B;
}

.result {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border-right: 5px solid #547FEA;
    margin: 15px 0;
}

.stButton > button {
    width: 100%;
    min-height: 65px;
    background: white;
    color: #173B67;
    border: 2px solid #DCE7F3;
    border-radius: 15px;
    font-size: 17px;
    font-weight: bold;
    white-space: normal;
}

.stButton > button:hover {
    border: 2px solid #547FEA;
    color: #2458A6;
    background: #EDF3FF;
}

.stFormSubmitButton > button {
    background: #2864C5;
    color: white;
}
/* جعل النصوص واضحة */
.stApp,
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stMarkdown,
.stMarkdown p,
.stMarkdown span,
.stText,
[data-testid="stMarkdownContainer"] {
    color: #172B45 !important;
}

/* العناوين */
h1, h2, h3, h4 {
    color: #12345A !important;
    font-weight: 800 !important;
}

/* النصوص داخل المربعات والبطاقات */
.tile p,
.hero p,
.result p {
    color: #263E59 !important;
    font-size: 16px !important;
}

/* عناوين الأسئلة والاختيارات */
.stRadio label,
.stCheckbox label,
.stSelectbox label,
.stTextInput label,
.stNumberInput label {
    color: #173B67 !important;
    font-weight: 700 !important;
}

/* النص داخل خانات الكتابة */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    color: #172B45 !important;
    background-color: #FFFFFF !important;
}

/* النصوص الثانوية */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #455A73 !important;
}

/* أزرار الموقع */
.stButton > button {
    color: #173B67 !important;
    font-weight: 800 !important;
}

.stFormSubmitButton > button {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 4. الصفحة الرئيسية
# =====================================

page = st.session_state.current_page

if page == "الرئيسية":

    st.markdown("""
    <div class="hero">
        <h1>🎓 مستشارك الدراسي الذكي</h1>
        <p>
        اكتشف طريقك، وابنِ مستقبلك.
        منصة تساعدك على فهم اهتماماتك وقدراتك
        واستكشاف التخصصات التعليمية والتخطيط لمستقبلك.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("مرحباً بك في مستشارك الدراسي")

    with st.form("profile_form"):

        name = st.text_input(
            "ما الاسم الذي تفضل أن نناديك به؟",
            value=st.session_state.name
        )

        stage_options = [
            "المرحلة الثانوية",
            "المرحلة الجامعية",
            "الدراسات العليا",
            "أخرى"
        ]

        stage = st.selectbox(
            "المرحلة الدراسية",
            stage_options,
            index=stage_options.index(st.session_state.stage)
            if st.session_state.stage in stage_options else 0
        )

        goal = st.text_area(
            "ما هدفك الدراسي أو المهني؟",
            value=st.session_state.goal
        )

        if st.form_submit_button("حفظ بياناتي"):

            st.session_state.name = name
            st.session_state.stage = stage
            st.session_state.goal = goal

            save_data()
            st.success("تم حفظ بياناتك بنجاح!")

    if st.session_state.name:
        st.info("أهلاً بك يا " + st.session_state.name)

    st.markdown("---")

    st.subheader("اختر الخدمة التي تريد استخدامها")

    # المربعات الأربعة

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="tile">
            <h3>🔍 اكتشاف الاهتمامات</h3>
            <p>اكتشف المجالات التي تثير فضولك.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("ابدأ اكتشاف اهتماماتك", key="tile_interest"):
            go_to("اكتشاف الاهتمامات")
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("""
        <div class="tile">
            <h3>🎓 استكشاف التخصصات</h3>
            <p>تعرف على التخصصات والمسارات التعليمية.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("استكشف التخصصات", key="tile_specialty"):
            go_to("استكشاف التخصصات")
            st.rerun()

    with col2:

        st.markdown("""
        <div class="tile">
            <h3>🧠 تحليل القدرات</h3>
            <p>تعرف على مهاراتك ونقاط قوتك.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("حلل قدراتك", key="tile_ability"):
            go_to("تحليل القدرات")
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("""
        <div class="tile">
            <h3>📅 التخطيط للمستقبل</h3>
            <p>نظم موادك وأهدافك الدراسية.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("خطط لمستقبلك", key="tile_plan"):
            go_to("التخطيط للمستقبل")
            st.rerun()


# =====================================
# 5. اكتشاف الاهتمامات
# =====================================

elif page == "اكتشاف الاهتمامات":

    st.title("🔍 اكتشاف الاهتمامات")

    st.write("أجب عن الأسئلة التالية لاكتشاف المجالات الأقرب إليك.")

    questions = [
        (
            "ما الموضوع الذي تستمتع بالتعلم عنه؟",
            [
                "البرمجة والتكنولوجيا",
                "الطب والأحياء",
                "الرياضيات والفيزياء",
                "الأعمال والإدارة",
                "التاريخ والإنسانيات",
                "التصميم والفنون"
            ]
        ),
        (
            "ما النشاط الذي تفضله؟",
            [
                "بناء البرامج وحل المشكلات",
                "فهم جسم الإنسان والكائنات الحية",
                "حل المسائل العلمية",
                "إدارة المشروعات",
                "القراءة والبحث",
                "إنشاء التصاميم"
            ]
        ),
        (
            "ما نوع المشكلات التي تحب حلها؟",
            [
                "المشكلات التقنية",
                "المشكلات الصحية",
                "المشكلات الرياضية",
                "المشكلات الإدارية",
                "القضايا الاجتماعية",
                "المشكلات الإبداعية"
            ]
        )
    ]

    mapping = {
        "البرمجة والتكنولوجيا": "التكنولوجيا والذكاء الاصطناعي",
        "بناء البرامج وحل المشكلات": "التكنولوجيا والذكاء الاصطناعي",
        "المشكلات التقنية": "التكنولوجيا والذكاء الاصطناعي",

        "الطب والأحياء": "العلوم والطب",
        "فهم جسم الإنسان والكائنات الحية": "العلوم والطب",
        "المشكلات الصحية": "العلوم والطب",

        "الرياضيات والفيزياء": "العلوم الأساسية",
        "حل المسائل العلمية": "العلوم الأساسية",
        "المشكلات الرياضية": "العلوم الأساسية",

        "الأعمال والإدارة": "الأعمال والإدارة",
        "إدارة المشروعات": "الأعمال والإدارة",
        "المشكلات الإدارية": "الأعمال والإدارة",

        "التاريخ والإنسانيات": "العلوم الإنسانية",
        "القراءة والبحث": "العلوم الإنسانية",
        "القضايا الاجتماعية": "العلوم الإنسانية",

        "التصميم والفنون": "التصميم والإبداع",
        "إنشاء التصاميم": "التصميم والإبداع",
        "المشكلات الإبداعية": "التصميم والإبداع"
    }

    with st.form("interest_form"):

        answers = []

        for question, options in questions:
            answer = st.radio(question, options)
            answers.append(answer)

        if st.form_submit_button("اعرض نتيجة الاهتمامات"):

            scores = {}

            for answer in answers:
                category = mapping[answer]
                scores[category] = scores.get(category, 0) + 1

            top = max(scores, key=scores.get)

            st.session_state.interests = {
                "scores": scores,
                "top": top
            }

            save_data()
            st.success("تم تحليل إجاباتك!")

    if st.session_state.interests:

        st.markdown("---")
        st.subheader("نتيجة تحليل الاهتمامات")

        st.markdown(
            f'<div class="result"><h2>{st.session_state.interests["top"]}</h2>'
            '<p>هذا المجال ظهر أكثر في إجاباتك.</p></div>',
            unsafe_allow_html=True
        )

        for category, score in st.session_state.interests["scores"].items():
            st.write(category)
            st.progress(score / 3)

        st.caption("النتيجة إرشادية وليست حكماً نهائياً على ميولك.")

    st.button("العودة إلى الرئيسية", on_click=back_home)


# =====================================
# 6. تحليل القدرات
# =====================================

elif page == "تحليل القدرات":

    st.title("🧠 تحليل القدرات")

    st.write("قيّم نفسك في المهارات التالية من 1 إلى 10.")

    skills = [
        "التفكير المنطقي",
        "حل المشكلات",
        "الرياضيات",
        "التواصل",
        "الإبداع",
        "البحث والتعلم",
        "إدارة الوقت"
    ]

    with st.form("ability_form"):

        values = {}

        for skill in skills:
            values[skill] = st.slider(skill, 1, 10, 5)

        if st.form_submit_button("حلل قدراتي"):

            st.session_state.abilities = values
            save_data()
            st.success("تم حفظ تقييمك!")

    if st.session_state.abilities:

        st.markdown("---")
        st.subheader("نتائج تقييمك")

        ordered = sorted(
            st.session_state.abilities.items(),
            key=lambda x: x[1],
            reverse=True
        )

        st.success("أعلى مهارة لديك حسب تقييمك: " + ordered[0][0])
        st.info("المهارة التي يمكنك تطويرها: " + ordered[-1][0])

        for skill, value in ordered:
            st.write(f"{skill}: {value}/10")
            st.progress(value / 10)

        st.caption("هذا تقييم ذاتي إرشادي وليس اختباراً علمياً معتمداً.")

    st.button("العودة إلى الرئيسية", on_click=back_home)


# =====================================
# 7. استكشاف التخصصات
# =====================================

elif page == "استكشاف التخصصات":

    st.title("🎓 استكشاف التخصصات")

    specialties = {
        "الذكاء الاصطناعي وعلوم الحاسب": {
            "description": "دراسة البرمجة والأنظمة الذكية وتحليل البيانات.",
            "departments": [
                "الذكاء الاصطناعي",
                "علوم الحاسب",
                "علم البيانات",
                "هندسة البرمجيات",
                "الأمن السيبراني"
            ],
            "skills": "البرمجة والرياضيات والتفكير المنطقي."
        },
        "العلوم الطبية والبيولوجية": {
            "description": "دراسة الكائنات الحية وصحة الإنسان والبحث العلمي.",
            "departments": [
                "الطب",
                "الصيدلة",
                "التكنولوجيا الحيوية",
                "الميكروبيولوجيا",
                "العلوم البيولوجية"
            ],
            "skills": "الأحياء والبحث العلمي والتحليل."
        },
        "العلوم الأساسية": {
            "description": "فهم القوانين الطبيعية والرياضية والظواهر العلمية.",
            "departments": [
                "الفيزياء",
                "الرياضيات",
                "الكيمياء",
                "الفيزياء الحيوية",
                "الفلك"
            ],
            "skills": "الرياضيات والتحليل والتفكير العلمي."
        },
        "الأعمال والإدارة": {
            "description": "إدارة المؤسسات والتخطيط واتخاذ القرارات.",
            "departments": [
                "إدارة الأعمال",
                "الاقتصاد",
                "المحاسبة",
                "التسويق"
            ],
            "skills": "التواصل والتنظيم والتحليل."
        },
        "العلوم الإنسانية": {
            "description": "دراسة الإنسان والمجتمع والثقافات والسلوك.",
            "departments": [
                "علم النفس",
                "علم الاجتماع",
                "التاريخ",
                "اللغات"
            ],
            "skills": "البحث والقراءة والتحليل."
        }
    }

    selected = st.selectbox(
        "اختر المجال",
        list(specialties.keys())
    )

    data = specialties[selected]

    st.markdown(
        f'<div class="result"><h2>{selected}</h2>'
        f'<p>{data["description"]}</p>'
        f'<h3>المهارات المرتبطة</h3>'
        f'<p>{data["skills"]}</p></div>',
        unsafe_allow_html=True
    )

    st.subheader("التخصصات داخل المجال")

    for department in data["departments"]:

        with st.expander(department):
            st.write(
                f"تخصص {department} يرتبط بمجال {selected}."
            )
            st.write(
                "راجع الخطة الدراسية وشروط القبول والجامعات التي تقدمه."
            )

    st.button("العودة إلى الرئيسية", on_click=back_home)


# =====================================
# 8. التخطيط للمستقبل
# =====================================

elif page == "التخطيط للمستقبل":

    st.title("📅 التخطيط للمستقبل")

    st.write("أضف المواد والدرجات لمتابعة مستواك الدراسي.")

    with st.form("subject_form"):

        subject_name = st.text_input("اسم المادة")

        grade = st.number_input(
            "الدرجة من 100",
            min_value=0,
            max_value=100,
            value=70
        )

        if st.form_submit_button("إضافة المادة"):

            if subject_name.strip():

                st.session_state.subjects.append({
                    "name": subject_name.strip(),
                    "grade": int(grade)
                })

                save_data()
                st.success("تمت إضافة المادة!")

            else:
                st.warning("اكتب اسم المادة أولاً.")

    st.markdown("---")
    st.subheader("المواد المسجلة")

    if st.session_state.subjects:

        for i, subject in enumerate(st.session_state.subjects):

            col1, col2, col3 = st.columns([3, 2, 1])

            with col1:
                st.write(subject["name"])

            with col2:
                st.write(f'{subject["grade"]}/100')

            with col3:
                if st.button("حذف", key=f"delete_{i}"):
                    st.session_state.subjects.pop(i)
                    save_data()
                    st.rerun()

        average = sum(
            s["grade"] for s in st.session_state.subjects
        ) / len(st.session_state.subjects)

        st.metric("متوسط درجاتك", f"{average:.1f}%")

        st.subheader("أولويات المذاكرة")

        for subject in sorted(
            st.session_state.subjects,
            key=lambda x: x["grade"]
        ):

            if subject["grade"] < 50:
                priority = "مرتفعة جداً"
            elif subject["grade"] < 70:
                priority = "مرتفعة"
            elif subject["grade"] < 85:
                priority = "متوسطة"
            else:
                priority = "مراجعة ومتابعة"

            st.markdown(
                f'<div class="result"><h3>{subject["name"]}</h3>'
                f'<p>الدرجة: {subject["grade"]}/100</p>'
                f'<p>الأولوية: {priority}</p></div>',
                unsafe_allow_html=True
            )

    else:
        st.info("لم تضف أي مواد حتى الآن.")

    st.markdown("---")
    st.subheader("هدفي المستقبلي")

    if st.session_state.goal:
        st.info(st.session_state.goal)
    else:
        st.warning("سجل هدفك من الصفحة الرئيسية.")

    st.write("خطوات مقترحة:")
    st.markdown("""
    1. حدد المواد التي تحتاج إلى تحسين.
    2. قسم كل مادة إلى موضوعات صغيرة.
    3. ضع جدولاً واقعياً للمذاكرة.
    4. اختبر فهمك باستمرار.
    5. راجع تقدمك وعدّل خطتك.
    """)

    st.button("العودة إلى الرئيسية", on_click=back_home)


# =====================================
# 9. نهاية الموقع
# =====================================

st.markdown("---")
st.caption("مستشارك الدراسي الذكي | AI Student Advisor")
