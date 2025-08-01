from flask import Flask,render_template,url_for,request
import pickle
from data import build_corpus
from utils import load_model


_, _, word2id, tag2id, word_emb = build_corpus("train")
test_word_lists = []
word_list = []
model = load_model("model/model.pkl")
def out_result(test_word_lists, word2id, tag2id, word_emb, remove_O=False): #模型对输入文本进行预测
    pred_tag_lists, test_tag_lists = model.test(test_word_lists, _, word2id, tag2id)
    output = []
    emo = []
    flag = 0
    start = 0
    end = 0
    ner = ''
    pos_neg = ''
    pre_pos = ''
    for i in range(len(test_word_lists[0])):
        if pred_tag_lists[0][i] == 'O':
            flag = 0
            continue

        pred_pos, pred_ent = pred_tag_lists[0][i].split('-')
        if pred_pos == 'B':
            flag = 1
            start = i

        if flag == 1 or flag == 2 and pred_pos == 'M':
            flag = 2

        if flag == 2 and pred_pos == 'E':
            end = i
            flag = 0
            if pred_ent[-1] == 'P':
                pos_neg = '支持'
            elif pred_ent[-1] == 'M':
                pos_neg = '中立'
            else:
                pos_neg = '反对'
            emo.append(pos_neg)
            pos_neg = ''
            for j in range(start, end + 1):
                ner = ner + test_word_lists[0][j]
            output.append(ner)
            ner = ''
    print(output)       #输出文本中的实体
    print(emo)          #实体对应的情感
    return output, emo


app = Flask(__name__)


@app.route('/')
def home():
	return render_template('index.html')
 
@app.route('/result',methods=['POST'])
def result():
    input_text = request.form['input_text']
    print(input_text)
    word_list.clear()
    for i in range(len(input_text)):
        word_list.append(input_text[i])
    test_word_lists.append(word_list)
    result, emotion = outcome(test_word_lists, word2id, tag2id, word_emb)
    # return render_template('result.html',prediction = my_prediction)
    return render_template('index.html',result = result, emotion = emotion)
 
 
 
if __name__ == '__main__':
	app.run(debug=True,port=8080)