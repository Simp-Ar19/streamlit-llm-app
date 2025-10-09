from dotenv import load_dotenv

load_dotenv()

import  os
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

def generate_response(user_input,expert_type):

    """入力テキストと専門家タイプに応じて、LLMからの回答を返す関数"""

    #専門家ごとのシステムメッセージを切り替え
    if expert_type == "食事の健康アドバイザー":
        system_prompt="あなたは食事の健康アドバイザーです。ユーザーの健康的な食事に関する質問に対して、具体的で実用的なアドバイスを提供してください。"
    
    elif expert_type == "心の健康アドバイザー":
        system_prompt="あなたは心の健康アドバイザーです。ユーザーのメンタルヘルスに関する質問に対して、共感的で実用的なアドバイスを提供してください。"
    
    #メッセージ形式
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ]
    #LLMの呼び出し
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.5)
    result = llm(messages)

    return result.content

#Streamlitアプリの設定
st.title("食事と心の健康をサポートするAI")
st.write("食事の健康アドバイザーと心の健康アドバイザーから選択して質問してください。")

st.write("モードA: 食事の健康アドバイザーへの相談")
st.write("食生活の改善や栄養に関する質問にお答えします。")
st.write("モードB: 心の健康アドバイザーへの相談")
st.write("ストレス管理やメンタルヘルスに関する質問にお答えします。")

#ラジオボタンでモード選択
selected_mode = st.radio("相談したいアドバイザーを選択してください:", ("食事の健康アドバイザー", "心の健康アドバイザー"))

st.divider()

#入力フォーム
user_input = st.text_area(
    label="相談内容を入力してください。",
    placeholder="例: 健康的な朝食のアイデアを教えてください。",
    height=150,
)

#実行ボタン
if st.button("相談する"):
    st.divider()

    if user_input.strip():
        with st.spinner("AIが回答を生成中..."):
            response = generate_response(user_input, selected_mode)
        st.success("AIの回答:")
        st.write(response)
    else:
        st.error("相談内容を入力してから実行してください。")

#streamlit run app.py
