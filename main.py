from flask import Flask, request, render_template
import random
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/janken')
def janken():
    return render_template('janken_form.html')

@app.route('/janken/play', methods=["POST"])
def janken_play():
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    hand = request.form.get("hand", None)
    cpu = random.choice(["rock", "scissor", "paper"])

    # 接待モード：CPUが必ず負ける
    is_settai = request.form.get("is_settai")
    if is_settai:
        if hand is None:
            hand = "rock"   # 後出しでもグー扱いにする
        # プレイヤーの手に負ける手をCPUに出させる
        lose_hand = {"rock": "scissor", "scissor": "paper", "paper": "rock"}
        cpu = lose_hand[hand]

    is_win = False   # 最初は「勝っていない」にしておく

    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "")

    # 5段階それぞれのメッセージ
    messages = {
        5: "最高の一日になります！何事もうまくいくでしょう。",
        4: "良いことがありそうです。積極的に行動しましょう。",
        3: "平穏な一日です。いつも通りのペースを大切に。",
        2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
        1: "今日は無理をせず、ゆっくり休むのが吉です。",
    }

    try:
        if not name:
            raise ValueError("名前が未入力")
        birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")

        today_int = int(datetime.now().strftime("%Y%m%d"))
        birth_int = int(birth_date.strftime("%Y%m%d"))

        results_table = [5, 1, 3, 2, 4]
        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        uranai_rank = results_table[index]
        message = messages[uranai_rank]
    except ValueError:
        uranai_rank = 1
        message = "入力不備で占えませんでした"

    return render_template('uranai_play.html',
                           name=name,
                           birthday=birthday_str,
                           rank=uranai_rank,
                           message=message)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)