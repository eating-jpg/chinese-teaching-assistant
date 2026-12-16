
import streamlit as st

st.set_page_config(
    page_title="AI 華語學習者錯誤診斷工具",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI 華語學習者錯誤診斷與補救教學生成器")
st.write("協助教師分析學習者的華語錯誤，設計補救教學與延伸練習。")

st.info("本工具目前採用規則式初步分析，提供教師教學參考，並非 AI 模型自動診斷。")

st.divider()

st.subheader("一、學習者資料")

level = st.selectbox(
    "學習者程度",
    ["A1-A2 初級", "B1-B2 中級", "C1-C2 高級"]
)

error_type = st.selectbox(
    "錯誤類型",
    [
        "詞彙使用錯誤",
        "語法結構錯誤",
        "語序錯誤",
        "量詞使用錯誤",
        "漢字書寫錯誤",
        "其他／尚不確定"
    ]
)

st.subheader("二、輸入錯誤句子")

wrong_sentence = st.text_area(
    "學生的錯誤句子",
    placeholder="例如：我昨天去學校了嗎。"
)

correct_sentence = st.text_area(
    "教師提供的正確句子（選填）",
    placeholder="例如：我昨天去了學校。"
)

observation = st.text_area(
    "教師觀察紀錄（選填）",
    placeholder="例如：學生經常混淆句末語氣詞與動態助詞。"
)

if st.button("開始錯誤診斷", type="primary"):

    if not wrong_sentence.strip():
        st.warning("請先輸入學生的錯誤句子。")

    else:
        st.divider()
        st.header("三、初步錯誤分析")

        st.write("**學習者程度：**", level)
        st.write("**錯誤類型：**", error_type)
        st.write("**學生原句：**", wrong_sentence)

        if correct_sentence.strip():
            st.write("**教師提供的正確句：**", correct_sentence)

        st.subheader("可能的錯誤原因")

        reasons = {
            "詞彙使用錯誤":
                "學習者可能尚未掌握詞彙的語意範圍、搭配限制或使用情境。",
            "語法結構錯誤":
                "學習者可能尚未掌握句型的結構、語意功能或使用條件。",
            "語序錯誤":
                "學習者可能受到母語語序影響，或尚未熟悉華語句子的排列方式。",
            "量詞使用錯誤":
                "學習者可能尚未建立名詞與量詞之間的搭配關係。",
            "漢字書寫錯誤":
                "學習者可能混淆漢字部件、字形結構或相似字形。",
            "其他／尚不確定":
                "目前資料不足以判定錯誤原因，建議教師結合上下文與學習者訪談進一步觀察。"
        }

        st.write(reasons[error_type])

        if observation.strip():
            st.write("**教師觀察補充：**", observation)

        st.subheader("四、補救教學建議")

        suggestions = {
            "詞彙使用錯誤": [
                "透過圖片或情境建立詞義。",
                "比較相近詞語的語意與搭配。",
                "設計句子填空與情境造句活動。"
            ],
            "語法結構錯誤": [
                "使用句型公式呈現語法結構。",
                "比較正確與錯誤句子的差異。",
                "透過替換練習與情境造句鞏固語法。"
            ],
            "語序錯誤": [
                "使用句子卡片進行排序活動。",
                "以顏色標示主語、動詞及其他句子成分。",
                "透過重組句子練習建立語序概念。"
            ],
            "量詞使用錯誤": [
                "整理常見名詞與量詞搭配表。",
                "利用圖片進行量詞配對。",
                "設計生活情境中的量詞選擇活動。"
            ],
            "漢字書寫錯誤": [
                "比較目標字與相似字的部件差異。",
                "利用部件拆解與字形觀察教學。",
                "設計辨字、配對及書寫練習。"
            ],
            "其他／尚不確定": [
                "請學習者說明原句的表達意圖。",
                "蒐集更多相似錯誤例句。",
                "依據觀察結果調整教學策略。"
            ]
        }

        for item in suggestions[error_type]:
            st.write("•", item)

        st.subheader("五、延伸練習")

        st.write("1. 請學習者重新表達原句。")
        st.write("2. 請學習者自行造出兩個相似句子。")
        st.write("3. 請學習者說明正確句子的使用情境。")

        st.subheader("六、教師評量檢核")

        st.write("- [ ] 能辨識原句中的問題。")
        st.write("- [ ] 能理解正確表達方式。")
        st.write("- [ ] 能在新情境中正確使用。")

        st.success("初步分析完成！請教師依照教學情境判斷與調整。")
