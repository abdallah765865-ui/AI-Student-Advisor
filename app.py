
import streamlit as st
import base64
from pathlib import Path

# =====================================
# 1. إعداد التطبيق
# =====================================

st.set_page_config(
    page_title="مستشارك الدراسي الذكي",
    page_icon="🎓",
    layout="wide"
)

# =====================================
# 2. تهيئة بيانات الجلسة
# =====================================

if "initialized" not in st.session_state:
    st.session_state.name = ""
    st.session_state.interests = {}
    st.session_state.abilities = {}
    st.session_state.subjects = []
    st.session_state.current_page = "الرئيسية"
    st.session_state.initialized = True


def go_to(page):
    st.session_state.current_page = page


def back_home():
    st.session_state.current_page = "الرئيسية"


# =====================================
# 3. تحميل صورة الخلفية
# =====================================

background_path = Path("assets/background.png")

background_css = """
.stApp {
    direction: rtl;
    background:
        linear-gradient(
            rgba(245, 249, 255, 0.86),
            rgba(245, 249, 255, 0.90)
        ),
        linear-gradient(#F3F7FC, #F3F7FC);
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}
"""

if background_path.exists():
    with open(background_path, "rb") as image_file:
        image_data = base64.b64encode(
            image_file.read()
        ).decode()

    background_css = """
    .stApp {
        direction: rtl;
        background-image:
            linear-gradient(
                rgba(245, 249, 255, 0.25),
                rgba(245, 249, 255, 0.35)
            ),
            url("data:image/png;base64,IMAGE_DATA");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    """.replace("IMAGE_DATA", image_data)


# =====================================
# 4. التصميم العام
# =====================================

st.markdown(
    f"""
    <style>

    {background_css}

    .block-container {{
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }}

    h1, h2, h3, h4, p, label {{
        direction: rtl;
        text-align: right;
    }}

    h1, h2, h3, h4 {{
        color: #12345A !important;
        font-weight: 800 !important;
    }}

    p {{
        color: #263E59 !important;
        line-height: 1.9;
    }}

    .hero {{
        background: rgba(255, 255, 255, 0.92);
        padding: 32px;
        border-radius: 20px;
        border: 1px solid #DCE7F3;
        margin-bottom: 25px;
        box-shadow: 0 8px 25px rgba(20, 55, 90, 0.08);
    }}

    .hero h1 {{
        font-size: 34px;
        color: #173B67 !important;
    }}

    .hero p {{
        font-size: 18px;
        color: #263E59 !important;
    }}

    .tile {{
        background: rgba(255, 255, 255, 0.94);
        border: 1px solid #DCE7F3;
        border-radius: 18px;
        padding: 22px;
        min-height: 125px;
        margin-bottom: 8px;
        box-shadow: 0 5px 18px rgba(20, 55, 90, 0.07);
    }}

    .tile h3 {{
        color: #24558B !important;
    }}

    .tile p {{
        color: #263E59 !important;
        font-size: 16px;
    }}

    .result {{
        background: rgba(255, 255, 255, 0.95);
        padding: 22px;
        border-radius: 16px;
        border-right: 5px solid #547FEA;
        margin: 15px 0;
        box-shadow: 0 5px 18px rgba(20, 55, 90, 0.06);
    }}

    .result p {{
        color: #263E59 !important;
    }}

    .stButton > button {{
        width: 100%;
        min-height: 65px;
        background: rgba(255, 255, 255, 0.96);
        color: #173B67 !important;
        border: 2px solid #DCE7F3;
        border-radius: 15px;
        font-size: 17px;
        font-weight: 800;
        white-space: normal;
    }}

    .stButton > button:hover {{
        border: 2px solid #547FEA;
        color: #2458A6 !important;
        background: #EDF3FF;
    }}

    .stFormSubmitButton > button {{
        background: #2864C5 !important;
        color: white !important;
        border-radius: 12px;
        font-weight: bold;
    }}

    .stApp,
    .stApp p,
    .stApp span,
    .stApp label,
    .stApp li,
    .stMarkdown,
    .stMarkdown p,
    .stMarkdown span,
    [data-testid="stMarkdownContainer"] {{
        color: #172B45;
    }}

    .stRadio label,
    .stCheckbox label,
    .stSelectbox label,
    .stTextInput label,
    .stNumberInput label,
    .stTextArea label {{
        color: #173B67 !important;
        font-weight: 700 !important;
    }}

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {{
        color: #172B45 !important;
        background-color: #FFFFFF !important;
        border-radius: 10px;
    }}

    .stCaption,
    [data-testid="stCaptionContainer"] {{
        color: #455A73 !important;
    }}

    [data-testid="stForm"],
    [data-testid="stExpander"] {{
        background: rgba(255, 255, 255, 0.75);
        border-radius: 14px;
    }}

    div[data-testid="stAlert"] p,
    div[data-testid="stAlert"] span,
    div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
    div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {{
        color: #FFFFFF !important;
        font-size: 18px !important;
        font-weight: 800 !important;
        opacity: 1 !important;
    }}

    div[data-testid="stAlert"] svg {{
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# =====================================
# 5. الصفحة الرئيسية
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
            value=st.session_state.name,
            placeholder="اكتب اسمك هنا"
        )

        if st.form_submit_button("حفظ بياناتي"):

            st.session_state.name = name

            st.success("تم حفظ بياناتك في جلستك الحالية!")

    if st.session_state.name:
        st.info("أهلاً بك يا " + st.session_state.name)

    st.markdown("---")

    st.subheader("اختر الخدمة التي تريد استخدامها")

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
# 6. اكتشاف الاهتمامات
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
# 7. تحليل القدرات - شات بوت مطور
# =====================================

elif page == "تحليل القدرات":

    st.title("🧠 تحليل القدرات")

    st.write(
        "أهلاً بك! هسألك مجموعة أسئلة قصيرة "
        "علشان نتعرف على طريقة تفكيرك ونقاط قوتك."
    )

    # ---------------------------------
    # الأسئلة وتحليل كل إجابة
    # ---------------------------------

    questions = [
        {
            "question": "لما تواجه مشكلة صعبة، إيه أول حاجة بتعملها؟",
            "options": [
                "أحلل المشكلة وأقسمها لأجزاء صغيرة",
                "أجرب حلول مختلفة",
                "أسأل شخص عنده خبرة",
                "أبحث عن معلومات تساعدني"
            ],
            "analysis": {
                "أحلل المشكلة وأقسمها لأجزاء صغيرة": (
                    "التفكير التحليلي",
                    "تميل إلى فهم المشكلة وتقسيمها إلى أجزاء أصغر قبل حلها."
                ),
                "أجرب حلول مختلفة": (
                    "التفكير التجريبي",
                    "تفضل تجربة أكثر من طريقة للوصول إلى الحل المناسب."
                ),
                "أسأل شخص عنده خبرة": (
                    "التعاون والاستفادة من الخبرات",
                    "تعرف متى تستفيد من خبرات الآخرين للوصول إلى حل."
                ),
                "أبحث عن معلومات تساعدني": (
                    "البحث والاستكشاف",
                    "تميل إلى جمع المعلومات وفهم المشكلة قبل اتخاذ القرار."
                )
            }
        },
        {
            "question": "إيه نوع الأنشطة اللي بتستمتع بيها أكتر؟",
            "options": [
                "الأرقام والحسابات",
                "التكنولوجيا والبرمجة",
                "التصميم والأفكار الإبداعية",
                "التعامل مع الناس ومساعدتهم"
            ],
            "analysis": {
                "الأرقام والحسابات": (
                    "التفكير الرياضي",
                    "تستمتع بالأرقام والعلاقات المنطقية والحسابات."
                ),
                "التكنولوجيا والبرمجة": (
                    "التفكير التقني",
                    "لديك اهتمام بفهم التكنولوجيا واستخدامها في بناء الحلول."
                ),
                "التصميم والأفكار الإبداعية": (
                    "الإبداع والابتكار",
                    "تميل إلى ابتكار أفكار جديدة والتعبير عنها بطرق مختلفة."
                ),
                "التعامل مع الناس ومساعدتهم": (
                    "التواصل والتفاعل",
                    "تستمتع بالتعامل مع الآخرين وفهم احتياجاتهم ومساعدتهم."
                )
            }
        },
        {
            "question": "لما تتعلم موضوع جديد، إيه الطريقة المفضلة عندك؟",
            "options": [
                "أقرأ وأبحث بنفسي",
                "أشوف أمثلة وتطبيقات عملية",
                "أسمع شرح من شخص متخصص",
                "أجرب لحد ما أفهم"
            ],
            "analysis": {
                "أقرأ وأبحث بنفسي": (
                    "التعلم المستقل",
                    "تفضل الاعتماد على البحث والقراءة للوصول إلى المعرفة."
                ),
                "أشوف أمثلة وتطبيقات عملية": (
                    "التعلم التطبيقي",
                    "تفهم بصورة أفضل عندما ترى أمثلة وتطبيقات واقعية."
                ),
                "أسمع شرح من شخص متخصص": (
                    "التعلم بالتوجيه",
                    "تستفيد من الشرح المنظم وخبرة الأشخاص المتخصصين."
                ),
                "أجرب لحد ما أفهم": (
                    "التعلم بالتجربة",
                    "تميل إلى التجربة العملية واكتشاف طريقة العمل بنفسك."
                )
            }
        },
        {
            "question": "لو عندك مشروع مع مجموعة، تحب تعمل إيه؟",
            "options": [
                "أنظم المهام وأوزع الأدوار",
                "أشارك بأفكار وحلول جديدة",
                "أحلل المعلومات وأتخذ القرارات",
                "أتواصل مع أعضاء الفريق"
            ],
            "analysis": {
                "أنظم المهام وأوزع الأدوار": (
                    "التنظيم والقيادة",
                    "تميل إلى تنظيم العمل وتحديد المهام ومتابعة تنفيذها."
                ),
                "أشارك بأفكار وحلول جديدة": (
                    "الإبداع والابتكار",
                    "تحب تقديم أفكار جديدة والمساهمة في تطوير المشروع."
                ),
                "أحلل المعلومات وأتخذ القرارات": (
                    "التحليل واتخاذ القرار",
                    "تفضل دراسة المعلومات ومقارنتها قبل اختيار الحل."
                ),
                "أتواصل مع أعضاء الفريق": (
                    "التواصل والعمل الجماعي",
                    "تهتم بالتواصل مع أعضاء الفريق وتحقيق التعاون بينهم."
                )
            }
        },
        {
            "question": "إيه أكتر حاجة بتوصف طريقة تفكيرك؟",
            "options": [
                "بحب المنطق والتحليل",
                "بحب الخيال والابتكار",
                "بحب التفاصيل والدقة",
                "بحب فهم الناس والمواقف"
            ],
            "analysis": {
                "بحب المنطق والتحليل": (
                    "التفكير المنطقي",
                    "تميل إلى استخدام المنطق وربط المعلومات للوصول إلى استنتاجات."
                ),
                "بحب الخيال والابتكار": (
                    "التفكير الإبداعي",
                    "تستمتع بتخيل احتمالات جديدة والتفكير خارج الطرق المعتادة."
                ),
                "بحب التفاصيل والدقة": (
                    "الاهتمام بالتفاصيل",
                    "تهتم بالدقة وملاحظة التفاصيل أثناء تنفيذ المهام."
                ),
                "بحب فهم الناس والمواقف": (
                    "الفهم الاجتماعي",
                    "تهتم بفهم تصرفات الآخرين وتحليل المواقف الاجتماعية."
                )
            }
        },
        {
            "question": "لما يكون عندك هدف محتاج وقت ومجهود، بتتصرف إزاي؟",
            "options": [
                "أقسمه لخطوات وألتزم بخطة",
                "أبدأ فوراً وأتعلم أثناء الطريق",
                "أبحث عن أفضل طريقة قبل ما أبدأ",
                "أفضل أشتغل مع حد يشجعني"
            ],
            "analysis": {
                "أقسمه لخطوات وألتزم بخطة": (
                    "التخطيط والتنظيم",
                    "تميل إلى تقسيم الأهداف إلى خطوات واضحة والعمل وفق خطة."
                ),
                "أبدأ فوراً وأتعلم أثناء الطريق": (
                    "المبادرة والمرونة",
                    "تفضل البدء والتعلم من التجربة وتعديل طريقتك أثناء العمل."
                ),
                "أبحث عن أفضل طريقة قبل ما أبدأ": (
                    "التخطيط والبحث",
                    "تهتم بدراسة الخيارات واختيار الطريقة المناسبة قبل التنفيذ."
                ),
                "أفضل أشتغل مع حد يشجعني": (
                    "التعاون والتحفيز",
                    "تستفيد من العمل المشترك والدعم المتبادل أثناء تحقيق الأهداف."
                )
            }
        }
    ]

    # ---------------------------------
    # تهيئة بيانات المحادثة
    # ---------------------------------

    if "ability_answers" not in st.session_state:
        st.session_state.ability_answers = {}

    if "ability_step" not in st.session_state:
        st.session_state.ability_step = 0

    if "ability_finished" not in st.session_state:
        st.session_state.ability_finished = False

    # ---------------------------------
    # عرض المحادثة السابقة
    # ---------------------------------

    for i, answer in st.session_state.ability_answers.items():

        st.chat_message("assistant").write(
            questions[i]["question"]
        )

        st.chat_message("user").write(answer)

    # ---------------------------------
    # طرح السؤال التالي
    # ---------------------------------

    if not st.session_state.ability_finished:

        step = st.session_state.ability_step

        if step < len(questions):

            st.chat_message("assistant").write(
                questions[step]["question"]
            )

            with st.form(key=f"ability_question_{step}"):

                answer = st.radio(
                    "اختر الإجابة الأقرب ليك:",
                    questions[step]["options"],
                    key=f"ability_answer_{step}"
                )

                submitted = st.form_submit_button("إرسال الإجابة")

                if submitted:

                    st.session_state.ability_answers[step] = answer

                    st.session_state.ability_step += 1

                    if st.session_state.ability_step == len(questions):
                        st.session_state.ability_finished = True

                    st.rerun()

        st.progress(
            len(st.session_state.ability_answers) / len(questions)
        )

        st.caption(
            f"السؤال {step + 1} من {len(questions)}"
        )

    # ---------------------------------
    # تحليل الإجابات وعرض التقرير
    # ---------------------------------

    else:

        st.success(
            "انتهت المحادثة! تم تحليل إجاباتك بنجاح."
        )

        st.subheader("📊 تقرير تحليل قدراتك")

        st.write(
            "بناءً على اختياراتك، دي أبرز الأنماط "
            "اللي ظهرت في طريقة تفكيرك وتعلمك:"
        )

        strengths = {}

        detailed_results = []

        for i, answer in st.session_state.ability_answers.items():

            strength, explanation = questions[i]["analysis"][answer]

            strengths[strength] = strengths.get(strength, 0) + 1

            detailed_results.append({
                "question": questions[i]["question"],
                "answer": answer,
                "strength": strength,
                "explanation": explanation
            })

        # عرض نقاط القوة المتكررة

        st.markdown("### ⭐ أبرز نقاط القوة")

        sorted_strengths = sorted(
            strengths.items(),
            key=lambda item: item[1],
            reverse=True
        )

        for strength, count in sorted_strengths:

            st.markdown(
                f"""
                <div class="result">
                    <h3>{strength}</h3>
                    <p>ظهر هذا النمط في إجاباتك {count} مرة.</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        # عرض تحليل كل إجابة

        st.markdown("---")

        st.subheader("🔎 تحليل إجاباتك بالتفصيل")

        for result in detailed_results:

            with st.expander(result["question"]):

                st.write("**إجابتك:**")
                st.write(result["answer"])

                st.write("**المهارة المرتبطة:**")
                st.info(result["strength"])

                st.write("**ماذا تعني إجابتك؟**")
                st.write(result["explanation"])

        # اقتراح أنشطة لتنمية القدرات

        st.markdown("---")

        st.subheader("🚀 اقتراحات لتنمية قدراتك")

        suggestions = {
            "التفكير التحليلي":
                "جرب حل المشكلات المنطقية وتقسيم المسائل الكبيرة إلى خطوات.",
            "التفكير التجريبي":
                "نفذ مشروعات صغيرة وجرب أكثر من طريقة للوصول إلى الحل.",
            "البحث والاستكشاف":
                "اختر موضوعاً يثير فضولك وابحث عنه من مصادر مختلفة.",
            "التفكير الرياضي":
                "تدرب على المسائل الرياضية والألغاز المنطقية.",
            "التفكير التقني":
                "ابدأ بتعلم البرمجة وأنشئ تطبيقات بسيطة.",
            "الإبداع والابتكار":
                "جرب التصميم أو ابتكار حلول جديدة لمشكلات يومية.",
            "التواصل والتفاعل":
                "شارك في الأنشطة الجماعية وتدرب على عرض أفكارك.",
            "التعلم المستقل":
                "ضع هدفاً تعليمياً صغيراً وابحث عن مصادر لتعلمه بنفسك.",
            "التعلم التطبيقي":
                "اربط كل موضوع تتعلمه بمثال عملي أو مشروع صغير.",
            "التعلم بالتوجيه":
                "استفد من الدروس المنظمة واسأل المتخصصين عند الحاجة.",
            "التنظيم والقيادة":
                "جرب تنظيم مشروع صغير وتقسيم المهام ومتابعة تنفيذها.",
            "التحليل واتخاذ القرار":
                "قارن بين الخيارات المختلفة قبل اختيار الحل المناسب.",
            "التواصل والعمل الجماعي":
                "شارك في مشروع جماعي وتدرب على تبادل الأفكار.",
            "التفكير المنطقي":
                "تدرب على الاستنتاج وربط الأسباب بالنتائج.",
            "التفكير الإبداعي":
                "اكتب أفكاراً متعددة لحل المشكلة الواحدة.",
            "الاهتمام بالتفاصيل":
                "جرب مهام تحتاج إلى الدقة والمراجعة.",
            "الفهم الاجتماعي":
                "اهتم بقراءة المواقف وفهم وجهات النظر المختلفة.",
            "التخطيط والتنظيم":
                "استخدم جدولاً بسيطاً لتقسيم أهدافك ومتابعة تقدمك.",
            "المبادرة والمرونة":
                "ابدأ مشروعات صغيرة وتعلم كيف تعدل خطتك عند ظهور تحديات.",
            "التخطيط والبحث":
                "اجمع المعلومات وقارن البدائل قبل بدء أي مشروع.",
            "التعاون والتحفيز":
                "اعمل مع مجموعة على هدف مشترك وتبادلوا الدعم والخبرات."
        }

        shown_suggestions = set()

        for strength, count in sorted_strengths:

            if strength in suggestions and strength not in shown_suggestions:

                st.markdown(
                    f"**{strength}:** {suggestions[strength]}"
                )

                shown_suggestions.add(strength)

        st.markdown("---")

        st.caption(
            "هذا التحليل استرشادي ويعتمد على إجاباتك في هذه المحادثة، "
            "ولا يمثل اختباراً علمياً أو حكماً نهائياً على قدراتك."
        )

        # إعادة الاختبار

        if st.button("🔄 إعادة الاختبار", key="restart_ability"):

            st.session_state.ability_answers = {}
            st.session_state.ability_step = 0
            st.session_state.ability_finished = False

            for i in range(len(questions)):
                key = f"ability_answer_{i}"
                if key in st.session_state:
                    del st.session_state[key]

            st.rerun()

    st.button("العودة إلى الرئيسية", on_click=back_home)


# =====================================
# 8. استكشاف التخصصات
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
# 9. التخطيط للمستقبل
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

    st.subheader("خطوات مقترحة لتحسين مستواك")

    st.markdown("""
    1. حدد المواد التي تحتاج إلى تحسين.
    2. قسم كل مادة إلى موضوعات صغيرة.
    3. ضع جدولاً واقعياً للمذاكرة.
    4. اختبر فهمك باستمرار.
    5. راجع تقدمك وعدّل خطتك.
    """)

    st.button("العودة إلى الرئيسية", on_click=back_home)


# =====================================
# 10. نهاية الموقع
# =====================================

st.markdown("---")

st.caption("مستشارك الدراسي الذكي | AI Student Advisor")
