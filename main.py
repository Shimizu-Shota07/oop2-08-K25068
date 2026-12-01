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
    # 計算はステップ2で作る。今は受け取った値を表示するだけ
    return render_template('uranai_play.html', name=name, birthday=birthday_str)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)