"""
模擬數據生成器
生成符合 LANGXIntelligence 架構的測試數據
"""
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any

# 固定隨機種子，確保每次生成相同數據
random.seed(42)

# 學生名單
STUDENTS = [
    {"user_id": "u001", "user_name": "田中太郎", "class_id": "3A"},
    {"user_id": "u002", "user_name": "佐藤花子", "class_id": "3A"},
    {"user_id": "u003", "user_name": "鈴木一郎", "class_id": "3A"},
    {"user_id": "u004", "user_name": "高橋美咲", "class_id": "3A"},
    {"user_id": "u005", "user_name": "渡辺健太", "class_id": "3A"},
    {"user_id": "u006", "user_name": "伊藤さくら", "class_id": "3A"},
    {"user_id": "u007", "user_name": "山本拓海", "class_id": "3A"},
    {"user_id": "u008", "user_name": "中村結衣", "class_id": "3A"},
    {"user_id": "u009", "user_name": "小林大輔", "class_id": "3A"},
    {"user_id": "u010", "user_name": "加藤愛", "class_id": "3A"},
    {"user_id": "u011", "user_name": "吉田翔", "class_id": "3B"},
    {"user_id": "u012", "user_name": "山田優", "class_id": "3B"},
    {"user_id": "u013", "user_name": "佐々木莉子", "class_id": "3B"},
    {"user_id": "u014", "user_name": "松本隼人", "class_id": "3B"},
    {"user_id": "u015", "user_name": "井上彩", "class_id": "3B"},
]

# AI Agent 的問題模板
QUESTIONS = [
    "What did you do last weekend?",
    "What is your favorite food and why?",
    "Can you describe your best friend?",
    "What do you want to be in the future?",
    "Tell me about your hobbies.",
    "What did you do during summer vacation?",
    "Describe your typical school day.",
    "What is your favorite subject and why?",
]

# 學生回答模板（包含不同程度的錯誤）
# 格式: (answer_text, error_type_or_None, correction_or_None, explanation_or_None)
ANSWER_TEMPLATES = {
    "What did you do last weekend?": [
        ("I go to park with my friend.", "tense_error",
         "I went to the park with my friend.", "應使用過去式 'went'"),
        ("I played soccer in the park and we had a great time together.", None, None, None),
        ("I watch movie at home.", "tense_error",
         "I watched a movie at home.", "應使用過去式 'watched'"),
        ("I went shopping with my mother and we bought many things.", None, None, None),
        ("I studied English and play game.", "tense_error",
         "I studied English and played games.", "時態不一致"),
        ("I visit my grandmother.", "tense_error",
         "I visited my grandmother.", "應使用過去式"),
        ("I read a book and listened to music all day. It was very relaxing.", None, None, None),
    ],
    "What is your favorite food and why?": [
        ("I like sushi because it delicious.", "subject_verb_agreement",
         "I like sushi because it is delicious.", "缺少 'is'"),
        ("My favorite food is ramen. It's very tasty and I eat it every week.", None, None, None),
        ("I love pizza because is yummy.", "subject_verb_agreement",
         "I love pizza because it is yummy.", "缺少主語 'it'"),
        ("Curry rice is my favorite. I eat it every week with my family.", None, None, None),
        ("I like hamburger very much because taste good.", "subject_verb_agreement",
         "I like hamburgers very much because they taste good.", "缺少主語和複數"),
        ("I really enjoy eating tempura because it is crispy and delicious.", None, None, None),
    ],
    "Can you describe your best friend?": [
        ("She is kind and funny. We always have a good time together.", None, None, None),
        ("My best friend name is Tom.", "word_order",
         "My best friend's name is Tom.", "缺少所有格 's"),
        ("He very tall and play basketball.", "subject_verb_agreement",
         "He is very tall and plays basketball.", "缺少 'is' 和三單 's'"),
        ("She has long hair and she is very smart. We study together after school.", None, None, None),
        ("My friend is nice person.", "article_error",
         "My friend is a nice person.", "缺少冠詞 'a'"),
        ("He like soccer and he is good at it.", "subject_verb_agreement",
         "He likes soccer and he is good at it.", "三人稱單數需加 's'"),
    ],
    "What do you want to be in the future?": [
        ("I want to be teacher.", "article_error",
         "I want to be a teacher.", "缺少冠詞 'a'"),
        ("I want to become a doctor because I want to help people who are sick.", None, None, None),
        ("I want be soccer player.", "article_error",
         "I want to be a soccer player.", "缺少 'to' 和冠詞"),
        ("In the future, I hope to work as an engineer and build amazing things.", None, None, None),
        ("I want become singer.", "article_error",
         "I want to become a singer.", "缺少 'to' 和冠詞"),
        ("My dream is to be a pilot because I want to fly around the world.", None, None, None),
    ],
    "Tell me about your hobbies.": [
        ("I like reading books and playing the piano. I practice every day after school.", None, None, None),
        ("My hobby is play soccer with my friends on weekends.", "tense_error",
         "My hobby is playing soccer with my friends on weekends.", "動名詞を使う: hobby is playing"),
        ("I enjoy swimming. I go to pool every Saturday.", "article_error",
         "I enjoy swimming. I go to the pool every Saturday.", "定冠詞 'the' が必要"),
        ("I like draw.", "tense_error",
         "I like drawing.", "動名詞を使う: like drawing"),
        ("Playing video games and watching anime is my favorite thing to do after school.", None, None, None),
        ("I collect stamps from many country.", "plural_error",
         "I collect stamps from many countries.", "many + 複数形 countries"),
        ("I have many hobby.", "plural_error",
         "I have many hobbies.", "many + 複数形 hobbies"),
    ],
    "What did you do during summer vacation?": [
        ("I go to Okinawa with my family. We swam in the sea.", "tense_error",
         "I went to Okinawa with my family. We swam in the sea.", "go → went：過去式"),
        ("I visited my grandparents in the countryside. We had barbecue and fireworks together.", None, None, None),
        ("I study English every day during vacation.", "tense_error",
         "I studied English every day during vacation.", "study → studied：過去式"),
        ("I went to summer camp and made many new friends. It was really fun.", None, None, None),
        ("I play games all day.", "tense_error",
         "I played games all day.", "play → played：過去式"),
        ("We go to beach and swim in the ocean.", "tense_error",
         "We went to the beach and swam in the ocean.", "go → went, swim → swam"),
        ("I read many books and watched movies during the vacation. My favorite was Harry Potter.", None, None, None),
    ],
    "Describe your typical school day.": [
        ("I wake up at seven and eat breakfast. Then I go to school by bus.", None, None, None),
        ("I get up at 6:30. I have breakfast and go school.", "preposition_error",
         "I get up at 6:30. I have breakfast and go to school.", "go to school：前置詞 to が必要"),
        ("I study six subject every day.", "plural_error",
         "I study six subjects every day.", "six + 複数形 subjects"),
        ("My school start at 8:30.", "subject_verb_agreement",
         "My school starts at 8:30.", "三人称単数の s が必要"),
        ("I usually eat lunch with my friends in the classroom and we talk about many things.", None, None, None),
        ("After school, I go to club activity and practice until 5 o'clock.", None, None, None),
        ("I arrive at school 8:00.", "preposition_error",
         "I arrive at school at 8:00.", "時刻の前に前置詞 at が必要"),
    ],
    "What is your favorite subject and why?": [
        ("I like math because it interesting.", "subject_verb_agreement",
         "I like math because it is interesting.", "it is：be 動詞が必要"),
        ("My favorite subject is science. I enjoy doing experiments in the lab.", None, None, None),
        ("I like English because I want travel to many countries.", "preposition_error",
         "I like English because I want to travel to many countries.", "want to travel：不定詞 to が必要"),
        ("PE is my favorite because I like play sports.", "tense_error",
         "PE is my favorite because I like playing sports.", "like + 動名詞 playing"),
        ("I really enjoy music class. We sing songs and play instruments every week.", None, None, None),
        ("Math is difficult but I like because it is useful.", "subject_verb_agreement",
         "Math is difficult but I like it because it is useful.", "代名詞 it が必要"),
    ],
}


def generate_dialogue_data(num_sessions: int = 50) -> List[Dict[str, Any]]:
    """生成對話 session 數據"""
    sessions = []
    base_date = datetime(2025, 1, 15)

    for i in range(num_sessions):
        student = random.choice(STUDENTS)
        session_date = base_date + timedelta(days=random.randint(0, 20))

        session = {
            "id": f"session_{i+1:03d}",
            "org_id": "org_langx_demo",
            "class_id": student["class_id"],
            "user_id": student["user_id"],
            "user_name": student["user_name"],
            "timestamp": session_date.strftime("%Y-%m-%d %H:%M:%S"),
            "duration_seconds": random.randint(180, 600),
            "turn_count": random.randint(6, 16),
            "language": "en",
            "topic": random.choice(["daily_life", "hobbies", "school", "future"]),
            "difficulty_level": random.choice(["beginner", "intermediate"]),
        }
        sessions.append(session)

    return sessions


def generate_dialogue_turns(sessions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """生成對話 turn 數據"""
    turns = []
    turn_id = 1

    for session in sessions:
        session_id = session["id"]

        # 每個 session 包含 3-5 個問答對
        num_qa_pairs = random.randint(3, 5)
        turn_index = 1

        for qa_idx in range(num_qa_pairs):
            # Agent 問題
            question = random.choice(QUESTIONS)
            agent_turn = {
                "id": f"turn_{turn_id:05d}",
                "session_id": session_id,
                "org_id": session["org_id"],
                "turn_index": turn_index,
                "speaker": "agent",
                "utterance": question,
                "timestamp": session["timestamp"],
                "word_count": len(question.split()),
            }
            turns.append(agent_turn)
            turn_id += 1
            turn_index += 1

            # User 回答 — 所有問題都有模板
            if question in ANSWER_TEMPLATES:
                answer_data = random.choice(ANSWER_TEMPLATES[question])
                answer_text = answer_data[0]
            else:
                answer_text = "I don't know."

            user_turn = {
                "id": f"turn_{turn_id:05d}",
                "session_id": session_id,
                "org_id": session["org_id"],
                "turn_index": turn_index,
                "speaker": "user",
                "utterance": answer_text,
                "timestamp": session["timestamp"],
                "word_count": len(answer_text.split()),
            }
            turns.append(user_turn)
            turn_id += 1
            turn_index += 1

    return turns


def generate_grammar_analysis(sessions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """生成文法分析摘要數據"""
    analyses = []

    for session in sessions:
        analysis = {
            "id": f"analysis_{session['id']}",
            "session_id": session["id"],
            "org_id": session["org_id"],
            "user_id": session["user_id"],
            "analyzed_at": session["timestamp"],
            "total_errors": random.randint(0, 5),
        }
        analyses.append(analysis)

    return analyses


def generate_grammar_errors(turns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """生成文法錯誤詳細數據"""
    errors = []
    error_id = 1

    # 找出所有 user 的 turns
    user_turns = [t for t in turns if t["speaker"] == "user"]

    for turn in user_turns:
        # 檢查這個回答是否有對應的錯誤模板
        utterance = turn["utterance"]

        # 在 ANSWER_TEMPLATES 中查找
        for question, templates in ANSWER_TEMPLATES.items():
            for template in templates:
                if template[0] == utterance and template[1] is not None:
                    error = {
                        "id": f"error_{error_id:05d}",
                        "session_id": turn["session_id"],
                        "org_id": turn["org_id"],
                        "user_id": None,  # 在 get_all_mock_data() 中補充
                        "turn_index": turn["turn_index"],
                        "error_type": template[1],
                        "original": template[0],
                        "correction": template[2],
                        "explanation": template[3],
                    }
                    errors.append(error)
                    error_id += 1
                    break

    return errors


def get_all_mock_data() -> Dict[str, List[Dict[str, Any]]]:
    """生成所有模擬數據"""
    print("生成模擬數據...")

    sessions = generate_dialogue_data(num_sessions=50)
    print(f"✓ 生成 {len(sessions)} 個對話 sessions")

    turns = generate_dialogue_turns(sessions)
    print(f"✓ 生成 {len(turns)} 個對話 turns")

    analyses = generate_grammar_analysis(sessions)
    print(f"✓ 生成 {len(analyses)} 個文法分析")

    errors = generate_grammar_errors(turns)

    # 補充 errors 的 user_id
    session_to_user = {s["id"]: s["user_id"] for s in sessions}
    for error in errors:
        error["user_id"] = session_to_user.get(error["session_id"], "unknown")

    print(f"✓ 生成 {len(errors)} 個文法錯誤記錄")

    return {
        "dialogue_data": sessions,
        "dialogue_turns": turns,
        "grammar_analysis": analyses,
        "grammar_errors": errors,
    }


if __name__ == "__main__":
    data = get_all_mock_data()
    print("\n數據生成完成！")
    print(f"Sessions: {len(data['dialogue_data'])}")
    print(f"Turns: {len(data['dialogue_turns'])}")
    print(f"Analyses: {len(data['grammar_analysis'])}")
    print(f"Errors: {len(data['grammar_errors'])}")
