#!/usr/bin/env python
# coding=utf-8

"""
@author: Richard Huang
@license: WHU
@contact: 2539444133@qq.com
@file: run.py
@date: 22/01/02 19:19
@desc: 
"""

from utils import load_model
from tkinter import *
import argparse
from data import build_corpus
from utils import extend_maps, prepocess_data_for_crf

def out_result(test_word_lists, word2id, tag2id, word_emb, remove_O=False):
    model = load_model("model/model.pkl")

    pred_tag_lists, test_tag_lists = model.test(test_word_lists, test_word_lists, word2id, tag2id)
    print(pred_tag_lists)
    output = []
    emo = []
    flag = 0
    start = 0
    end = 0
    ner = ''
    pos_neg = ''
    for i in range(len(test_word_lists[0])):
        if pred_tag_lists[0][i] == 'O':
            flag = 0
            continue
        pred_pos, pred_ent = pred_tag_lists[0][i].split('-')
        #print(pred_pos)
        if pred_pos == 'B':
            # print(pred_pos)
            flag = 1
            start = i
        if flag == 1 or flag == 2 and pred_pos == 'M':
            flag = 2
        if pred_pos == 'E' and (flag == 2 or pred_tag_lists[0][i-1][0]=='B'):
            # print(pred_pos)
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
    print(output)
    print(emo)
    return output, emo


if __name__ == "__main__":
    # 读取数据
    _, _, word2id, tag2id, word_emb = build_corpus("train")

    content = "这位美国首席外交官是在美国总统乔·拜登(Joe Biden)访问日本后发表这番讲话的。拜登在日本说，如果中国侵犯民主的台湾，美国愿意进行军事干预，以保护台湾。拜登随后澄清说，美国对台战略模糊政策没有改变。"
    test_word_lists = []
    word_list = []
    for i in range(len(content)):
        word_list.append(content[i])
    test_word_lists.append(word_list)
    print(test_word_lists)

    # 如果是加了CRF的lstm还要加入<start>和<end> (解码的时候需要用到)
    # tag2id = extend_maps(tag2id, for_crf=opt.crf)
    # # crf还需要额外的一些数据处理
    # if opt.crf:
    #     test_word_lists, _ = prepocess_data_for_crf(
    #         test_word_lists, _, test=True
    #     )

    out_result(test_word_lists, word2id, tag2id, word_emb)

