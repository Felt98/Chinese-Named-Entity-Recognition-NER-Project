#!/usr/bin/env python
# coding=utf-8

"""
@author: Richard Huang
@license: WHU
@contact: 2539444133@qq.com
@file: change.py
@date: 21/12/17 9:38
@desc: 
"""


"""
将 "\r\n" 转换为 "\n"
"""
import functools
import argparse
import os.path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-file", dest = "fileName")
    args = parser.parse_args()
    fileName = args.fileName
    assert fileName and os.path.exists(fileName), "file not found"

    with open(fileName, "rb") as f:
        data = bytearray(os.path.getsize(fileName))
        f.readinto(data)
        # print(data)
        data = data.replace(b"\r\n", b"\n")
        data = data.replace(b"\r", b"\n")

    with open(fileName, "wb") as f:
        # print(data)
        f.write(data)


if __name__ == "__main__":
    main()