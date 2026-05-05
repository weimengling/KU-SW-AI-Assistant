# 고려대학교 SW 과제 개인 AI 비서 프로그램
# GitHub 업로드용 최종 제출본

import json
import os
from datetime import datetime

# 개인 기본 정보 설정
USER_NAME = "고려대 학생"
USER_MAJOR = "사회복지학과"
SAVE_FILE = "chat_log.json"

# 대화 기록 불러오기
def load_chat_log():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# 대화 기록 저장하기
def save_chat_log(log):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

# AI 응답 생성 로직
def ai_reply(user_text):
    user_text = user_text.strip()

    if user_text == "안녕":
        return f"안녕하세요! {USER_MAJOR} {USER_NAME}입니다."
    elif user_text == "시간":
        return "현재 시간 : " + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    elif user_text == "도움말":
        return "가능한 명령 : 안녕 / 시간 / 종료"
    elif user_text == "종료":
        return "프로그램을 종료합니다."
    else:
        return "질문 확인했습니다. 더 궁금한 내용은 다시 물어보세요."

# 메인 실행
def main():
    print("=== 고려대 SW 개인 AI 비서 ===")
    chat_log = load_chat_log()

    while True:
        user_input = input("나 : ")
        reply = ai_reply(user_input)
        print("AI :", reply)

        # 기록 저장
        chat_log.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user": user_input,
            "ai": reply
        })
        save_chat_log(chat_log)

        if user_input == "종료":
            break

if __name__ == "__main__":
    main()