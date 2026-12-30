#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C++ / Python 两系列的写作日期主表（唯一事实源）。

由 scripts/series_dates_build.py 增量维护：已有条目只增不改，新编号按
「坚果云登记日 + PDF 导出日」定级。定年口径见知识库
outputs/series-book/日期核对表.md。
"""
_RULE = "2026-12-03.1"

CPP = {
    "1": {
        "date": "2018-11-09",
        "file": "孤苑白首二十年（1）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "10": {
        "date": "2018-12-04",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "100": {
        "date": "2019-04-26",
        "file": "孤苑白首二十年（100）.pdf",
        "src": "cd-export"
    },
    "101": {
        "date": "2019-04-27",
        "file": "孤苑白首二十年（101）.pdf",
        "src": "cd-export"
    },
    "102": {
        "date": "2019-04-28",
        "file": "孤苑白首二十年（102）.pdf",
        "src": "cd-export"
    },
    "103": {
        "date": "2019-04-29",
        "file": "孤苑白首二十年（103）.pdf",
        "src": "cd-export"
    },
    "104": {
        "date": "2019-05-05",
        "file": "孤苑白首二十年（104）.pdf",
        "src": "cd-export"
    },
    "105": {
        "date": "2019-05-06",
        "file": "孤苑白首二十年（105）.pdf",
        "src": "cd-export"
    },
    "106": {
        "date": "2019-05-07",
        "file": "孤苑白首二十年（106）.pdf",
        "src": "cd-export"
    },
    "107": {
        "date": "2019-05-08",
        "file": "孤苑白首二十年（107）.pdf",
        "src": "cd-export"
    },
    "108": {
        "date": "2019-05-09",
        "file": "孤苑白首二十年（108）.pdf",
        "src": "cd-export"
    },
    "109": {
        "date": "2019-05-10",
        "file": "孤苑白首二十年（109）.pdf",
        "src": "cd-export"
    },
    "11": {
        "date": "2018-12-06",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "110": {
        "date": "2019-05-11",
        "file": "孤苑白首二十年（110）.pdf",
        "src": "cd-export"
    },
    "111": {
        "date": "2019-05-13",
        "file": "孤苑白首二十年（111）.pdf",
        "src": "cd-export"
    },
    "112": {
        "date": "2019-05-14",
        "file": "孤苑白首二十年（112）.pdf",
        "src": "cd-export"
    },
    "113": {
        "date": "2019-05-15",
        "file": "孤苑白首二十年（113）.pdf",
        "src": "cd-export"
    },
    "114": {
        "date": "2019-05-16",
        "file": "孤苑白首二十年（114）.pdf",
        "src": "cd-export"
    },
    "115": {
        "date": "2019-05-17",
        "file": "孤苑白首二十年（115）.pdf",
        "src": "cd-export"
    },
    "116": {
        "date": "2019-05-17",
        "file": "孤苑白首二十年（116）.pdf",
        "src": "cd-export"
    },
    "117": {
        "date": "2019-05-19",
        "file": "孤苑白首二十年（117）.pdf",
        "src": "cd-export"
    },
    "118": {
        "date": "2019-05-20",
        "file": "孤苑白首二十年（118）.pdf",
        "src": "cd-export"
    },
    "119": {
        "date": "2019-05-21",
        "file": "孤苑白首二十年（119）.pdf",
        "src": "cd-export"
    },
    "12": {
        "date": "2018-12-09",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "120": {
        "date": "2019-05-22",
        "file": "孤苑白首二十年（120）.pdf",
        "src": "cd-export"
    },
    "121": {
        "date": "2019-05-23",
        "file": "孤苑白首二十年（121）.pdf",
        "src": "cd-export"
    },
    "122": {
        "date": "2019-05-24",
        "file": "孤苑白首二十年（122）.pdf",
        "src": "cd-export"
    },
    "123": {
        "date": "2019-05-25",
        "file": "孤苑白首二十年（123）.pdf",
        "src": "cd-export"
    },
    "124": {
        "date": "2019-05-26",
        "file": "孤苑白首二十年（124）.pdf",
        "src": "cd-export"
    },
    "125": {
        "date": "2019-05-27",
        "file": "孤苑白首二十年（125）.pdf",
        "src": "cd-export"
    },
    "126": {
        "date": "2019-05-28",
        "file": "孤苑白首二十年（126）.pdf",
        "src": "cd-export"
    },
    "127": {
        "date": "2019-05-29",
        "file": "孤苑白首二十年（127）.pdf",
        "src": "cd-export"
    },
    "128": {
        "date": "2019-05-30",
        "file": "孤苑白首二十年（128）.pdf",
        "src": "cd-export"
    },
    "129": {
        "date": "2019-05-31",
        "file": "孤苑白首二十年（129）.pdf",
        "src": "cd-export"
    },
    "13": {
        "date": "2018-12-12",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "130": {
        "date": "2019-06-01",
        "file": "孤苑白首二十年（130）.pdf",
        "src": "cd-export"
    },
    "131": {
        "date": "2019-06-03",
        "file": "孤苑白首二十年（131）.pdf",
        "src": "cd-export"
    },
    "132": {
        "date": "2019-06-04",
        "file": "孤苑白首二十年（132）.pdf",
        "src": "cd-export"
    },
    "133": {
        "date": "2019-06-05",
        "file": "孤苑白首二十年（133）.pdf",
        "src": "cd-export"
    },
    "134": {
        "date": "2019-06-08",
        "file": "孤苑白首二十年（134）.pdf",
        "src": "cd-export"
    },
    "135": {
        "date": "2019-06-09",
        "file": "孤苑白首二十年（135）.pdf",
        "src": "cd-export"
    },
    "136": {
        "date": "2019-06-09",
        "file": "孤苑白首二十年（136）.pdf",
        "src": "cd-export"
    },
    "137": {
        "date": "2019-06-10",
        "file": "孤苑白首二十年（137）.pdf",
        "src": "cd-export"
    },
    "138": {
        "date": "2019-06-11",
        "file": "孤苑白首二十年（138）.pdf",
        "src": "cd-export"
    },
    "139": {
        "date": "2019-06-12",
        "file": "孤苑白首二十年（139）.pdf",
        "src": "cd-export"
    },
    "14": {
        "date": "2018-12-14",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "140": {
        "date": "2019-06-14",
        "file": "孤苑白首二十年（140）.pdf",
        "src": "cd-export"
    },
    "141": {
        "date": "2019-06-14",
        "file": "孤苑白首二十年（141）.pdf",
        "src": "cd-export"
    },
    "142": {
        "date": "2019-06-15",
        "file": "孤苑白首二十年（142）.pdf",
        "src": "cd-export"
    },
    "143": {
        "date": "2019-06-16",
        "file": "孤苑白首二十年（143）.pdf",
        "src": "cd-export"
    },
    "144": {
        "date": "2019-06-17",
        "file": "孤苑白首二十年（144）.pdf",
        "src": "cd-export"
    },
    "145": {
        "date": "2019-06-19",
        "file": "孤苑白首二十年（145）.pdf",
        "src": "cd-export"
    },
    "146": {
        "date": "2019-06-20",
        "file": "孤苑白首二十年（146）.pdf",
        "src": "cd-export"
    },
    "147": {
        "date": "2019-06-21",
        "file": "孤苑白首二十年（147）.pdf",
        "src": "cd-export"
    },
    "148": {
        "date": "2019-06-22",
        "file": "孤苑白首二十年（148）.pdf",
        "src": "cd-export"
    },
    "149": {
        "date": "2019-06-23",
        "file": "孤苑白首二十年（149）.pdf",
        "src": "cd-export"
    },
    "15": {
        "date": "2018-12-17",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "150": {
        "date": "2019-06-24",
        "file": "孤苑白首二十年（150）.pdf",
        "src": "cd-export"
    },
    "151": {
        "date": "2019-06-25",
        "file": "孤苑白首二十年（151）.pdf",
        "src": "cd-export"
    },
    "152": {
        "date": "2019-06-26",
        "file": "孤苑白首二十年（152）.pdf",
        "src": "cd-export"
    },
    "153": {
        "date": "2019-06-27",
        "file": "孤苑白首二十年（153）.pdf",
        "src": "cd-export"
    },
    "154": {
        "date": "2019-06-28",
        "file": "孤苑白首二十年（154）.pdf",
        "src": "cd-export"
    },
    "155": {
        "date": "2019-06-29",
        "file": "孤苑白首二十年（155）.pdf",
        "src": "cd-export"
    },
    "156": {
        "date": "2019-06-30",
        "file": "孤苑白首二十年（156）.pdf",
        "src": "cd-export"
    },
    "157": {
        "date": "2019-07-01",
        "file": "孤苑白首二十年（157）.pdf",
        "src": "cd-export"
    },
    "158": {
        "date": "2019-07-02",
        "file": "孤苑白首二十年（158）.pdf",
        "src": "cd-export"
    },
    "159": {
        "date": "2019-07-03",
        "file": "孤苑白首二十年（159）.pdf",
        "src": "cd-export"
    },
    "16": {
        "date": "2018-12-20",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "160": {
        "date": "2019-07-04",
        "file": "孤苑白首二十年（160）.pdf",
        "src": "cd-export"
    },
    "161": {
        "date": "2019-07-06",
        "file": "孤苑白首二十年（161）.pdf",
        "src": "cd-export"
    },
    "162": {
        "date": "2019-07-06",
        "file": "孤苑白首二十年（162）.pdf",
        "src": "cd-export"
    },
    "163": {
        "date": "2019-07-07",
        "file": "孤苑白首二十年（163）.pdf",
        "src": "cd-export"
    },
    "164": {
        "date": "2019-07-08",
        "file": "孤苑白首二十年（164）.pdf",
        "src": "cd-export"
    },
    "165": {
        "date": "2019-07-09",
        "file": "孤苑白首二十年（165）.pdf",
        "src": "cd-export"
    },
    "166": {
        "date": "2019-07-10",
        "file": "孤苑白首二十年（166）.pdf",
        "src": "cd-export"
    },
    "167": {
        "date": "2019-07-11",
        "file": "孤苑白首二十年（167）.pdf",
        "src": "cd-export"
    },
    "168": {
        "date": "2019-07-14",
        "file": "孤苑白首二十年（168）.pdf",
        "src": "cd-export"
    },
    "169": {
        "date": "2019-07-14",
        "file": "孤苑白首二十年（169）.pdf",
        "src": "cd-export"
    },
    "17": {
        "date": "2018-12-22",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "170": {
        "date": "2019-07-15",
        "file": "孤苑白首二十年（170）.pdf",
        "src": "cd-export"
    },
    "171": {
        "date": "2019-07-16",
        "file": "孤苑白首二十年（171）.pdf",
        "src": "cd-export"
    },
    "172": {
        "date": "2019-07-17",
        "file": "孤苑白首二十年（172）.pdf",
        "src": "cd-export"
    },
    "173": {
        "date": "2019-07-18",
        "file": "孤苑白首二十年（173）.pdf",
        "src": "cd-export"
    },
    "174": {
        "date": "2019-07-19",
        "file": "孤苑白首二十年（174）.pdf",
        "src": "cd-export"
    },
    "175": {
        "date": "2019-07-20",
        "file": "孤苑白首二十年（175）.pdf",
        "src": "cd-export"
    },
    "176": {
        "date": "2019-07-21",
        "file": "孤苑白首二十年（176）.pdf",
        "src": "cd-export"
    },
    "177": {
        "date": "2019-07-22",
        "file": "孤苑白首二十年（177）.pdf",
        "src": "cd-export"
    },
    "178": {
        "date": "2019-07-23",
        "file": "孤苑白首二十年（178）.pdf",
        "src": "cd-export"
    },
    "179": {
        "date": "2019-07-24",
        "file": "孤苑白首二十年（179）.pdf",
        "src": "cd-export"
    },
    "18": {
        "date": "2018-12-25",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "180": {
        "date": "2019-07-25",
        "file": "孤苑白首二十年（180）.pdf",
        "src": "cd-export"
    },
    "181": {
        "date": "2019-07-26",
        "file": "孤苑白首二十年（181）.pdf",
        "src": "cd-export"
    },
    "182": {
        "date": "2019-07-28",
        "file": "孤苑白首二十年（182）.pdf",
        "src": "cd-export"
    },
    "183": {
        "date": "2019-07-29",
        "file": "孤苑白首二十年（183）.pdf",
        "src": "cd-export"
    },
    "184": {
        "date": "2019-07-31",
        "file": "孤苑白首二十年（184）.pdf",
        "src": "cd-export"
    },
    "185": {
        "date": "2019-07-31",
        "file": "孤苑白首二十年（185）.pdf",
        "src": "cd-export"
    },
    "186": {
        "date": "2019-08-01",
        "file": "孤苑白首二十年（186）.pdf",
        "src": "cd-export"
    },
    "187": {
        "date": "2019-08-02",
        "file": "孤苑白首二十年（187）.pdf",
        "src": "cd-export"
    },
    "188": {
        "date": "2019-08-04",
        "file": "孤苑白首二十年（188）.pdf",
        "src": "cd-export"
    },
    "189": {
        "date": "2019-08-04",
        "file": "孤苑白首二十年（189）.pdf",
        "src": "cd-export"
    },
    "19": {
        "date": "2018-12-28",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "190": {
        "date": "2019-08-05",
        "file": "孤苑白首二十年（190）.pdf",
        "src": "cd-export"
    },
    "191": {
        "date": "2019-08-06",
        "file": "孤苑白首二十年（191）.pdf",
        "src": "cd-export"
    },
    "192": {
        "date": "2019-08-07",
        "file": "孤苑白首二十年（192）.pdf",
        "src": "cd-export"
    },
    "193": {
        "date": "2019-08-08",
        "file": "孤苑白首二十年（193）.pdf",
        "src": "cd-export"
    },
    "194": {
        "date": "2019-08-09",
        "file": "孤苑白首二十年（194）.pdf",
        "src": "cd-export"
    },
    "195": {
        "date": "2019-08-10",
        "file": "孤苑白首二十年（195）.pdf",
        "src": "cd-export"
    },
    "196": {
        "date": "2019-08-11",
        "file": "孤苑白首二十年（196）.pdf",
        "src": "cd-export"
    },
    "197": {
        "date": "2019-08-12",
        "file": "孤苑白首二十年（197）.pdf",
        "src": "cd-export"
    },
    "198": {
        "date": "2019-08-13",
        "file": "孤苑白首二十年（198）.pdf",
        "src": "cd-export"
    },
    "199": {
        "date": "2019-08-14",
        "file": "孤苑白首二十年（199）.pdf",
        "src": "cd-export"
    },
    "2": {
        "date": "2018-11-12",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "20": {
        "date": "2018-12-31",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "200": {
        "date": "2019-08-15",
        "file": "孤苑白首二十年（200）.pdf",
        "src": "cd-export"
    },
    "201": {
        "date": "2019-08-16",
        "file": "孤苑白首二十年（201）.pdf",
        "src": "cd-export"
    },
    "202": {
        "date": "2019-08-17",
        "file": "孤苑白首二十年（202）.pdf",
        "src": "cd-export"
    },
    "203": {
        "date": "2019-08-19",
        "file": "孤苑白首二十年（203）.pdf",
        "src": "cd-export"
    },
    "204": {
        "date": "2019-08-21",
        "file": "孤苑白首二十年（204）.pdf",
        "src": "cd-export"
    },
    "205": {
        "date": "2019-08-23",
        "file": "孤苑白首二十年（205）.pdf",
        "src": "cd-export"
    },
    "206": {
        "date": "2019-08-27",
        "file": "孤苑白首二十年（206）.pdf",
        "src": "cd-export"
    },
    "207": {
        "date": "2019-08-27",
        "file": "孤苑白首二十年（207）.pdf",
        "src": "cd-export"
    },
    "208": {
        "date": "2019-08-29",
        "file": "孤苑白首二十年（208）.pdf",
        "src": "cd-export"
    },
    "209": {
        "date": "2019-08-30",
        "file": "孤苑白首二十年（209）.pdf",
        "src": "cd-export"
    },
    "21": {
        "date": "2019-01-02",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "210": {
        "date": "2019-09-01",
        "file": "孤苑白首二十年（210）.pdf",
        "src": "cd-export"
    },
    "211": {
        "date": "2019-09-03",
        "file": "孤苑白首二十年（211）.pdf",
        "src": "cd-export"
    },
    "212": {
        "date": "2019-09-06",
        "file": "孤苑白首二十年（212）.pdf",
        "src": "cd-export"
    },
    "213": {
        "date": "2019-09-07",
        "file": "孤苑白首二十年（213）.pdf",
        "src": "cd-export"
    },
    "214": {
        "date": "2019-09-15",
        "file": "孤苑白首二十年（214）.pdf",
        "src": "cd-export"
    },
    "216": {
        "date": "2019-09-15",
        "file": "孤苑白首二十年（215）.pdf",
        "src": "cd-export(文件名215实为216篇，已并入216)"
    },
    "217": {
        "date": "2019-09-16",
        "file": "孤苑白首二十年（217）.pdf",
        "src": "cd-export"
    },
    "218": {
        "date": "2019-09-17",
        "file": "孤苑白首二十年（218）.pdf",
        "src": "cd-export"
    },
    "219": {
        "date": "2019-09-18",
        "file": "孤苑白首二十年（219）.pdf",
        "src": "cd-export"
    },
    "22": {
        "date": "2019-01-05",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "220": {
        "date": "2019-09-19",
        "file": "孤苑白首二十年（220）.pdf",
        "src": "cd-export"
    },
    "221": {
        "date": "2019-09-21",
        "file": "孤苑白首二十年（221）.pdf",
        "src": "cd-export(导出日09-22 00:45，按作者后记归入09-21)"
    },
    "23": {
        "date": "2019-01-08",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "24": {
        "date": "2019-01-10",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "25": {
        "date": "2019-01-13",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "26": {
        "date": "2019-01-16",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "27": {
        "date": "2019-01-19",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "28": {
        "date": "2019-01-21",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "29": {
        "date": "2019-01-24",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "3": {
        "date": "2018-11-15",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "30": {
        "date": "2019-01-27",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "31": {
        "date": "2019-01-29",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "32": {
        "date": "2019-02-01",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "33": {
        "date": "2019-02-04",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "34": {
        "date": "2019-02-06",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "35": {
        "date": "2019-02-09",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "36": {
        "date": "2019-02-12",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "37": {
        "date": "2019-02-15",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "38": {
        "date": "2019-02-17",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "39": {
        "date": "2019-02-20",
        "file": "孤苑白首二十年（39）.pdf",
        "src": "cd-export"
    },
    "4": {
        "date": "2018-11-17",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "40": {
        "date": "2019-02-21",
        "file": "孤苑白首二十年（40）.pdf",
        "src": "cd-export"
    },
    "41": {
        "date": "2019-02-22",
        "file": "孤苑白首二十年（41）.pdf",
        "src": "cd-export"
    },
    "42": {
        "date": "2019-02-22",
        "file": "孤苑白首二十年（42）.pdf",
        "src": "cd-export"
    },
    "43": {
        "date": "2019-02-24",
        "file": "孤苑白首二十年（43）.pdf",
        "src": "cd-export"
    },
    "44": {
        "date": "2019-02-25",
        "file": "孤苑白首二十年（44).pdf",
        "src": "cd-export"
    },
    "45": {
        "date": "2019-02-26",
        "file": "孤苑白首二十年（45）.pdf",
        "src": "cd-export"
    },
    "46": {
        "date": "2019-02-27",
        "file": "孤苑白首二十年（46）.pdf",
        "src": "cd-export"
    },
    "47": {
        "date": "2019-02-28",
        "file": "孤苑白首二十年（47）.pdf",
        "src": "cd-export"
    },
    "48": {
        "date": "2019-03-02",
        "file": "孤苑白首二十年（48）.pdf",
        "src": "cd-export"
    },
    "49": {
        "date": "2019-03-03",
        "file": "孤苑白首二十年（49）.pdf",
        "src": "cd-export"
    },
    "5": {
        "date": "2018-11-20",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "50": {
        "date": "2019-03-04",
        "file": "孤苑白首二十年（50）.pdf",
        "src": "cd-export"
    },
    "51": {
        "date": "2019-03-06",
        "file": "孤苑白首二十年（51）.pdf",
        "src": "cd-export"
    },
    "52": {
        "date": "2019-03-07",
        "file": "孤苑白首二十年（52）.pdf",
        "src": "cd-export"
    },
    "53": {
        "date": "2019-03-08",
        "file": "孤苑白首二十年（53）.pdf",
        "src": "cd-export"
    },
    "54": {
        "date": "2019-03-09",
        "file": "孤苑白首二十年（54）.pdf",
        "src": "cd-export"
    },
    "55": {
        "date": "2019-03-09",
        "file": "孤苑白首二十年（55）.pdf",
        "src": "cd-export"
    },
    "56": {
        "date": "2019-03-11",
        "file": "孤苑白首二十年（56）.pdf",
        "src": "cd-export"
    },
    "57": {
        "date": "2019-03-12",
        "file": "孤苑白首二十年（57）.pdf",
        "src": "cd-export"
    },
    "58": {
        "date": "2019-03-13",
        "file": "孤苑白首二十年（58）.pdf",
        "src": "cd-export"
    },
    "59": {
        "date": "2019-03-14",
        "file": "孤苑白首二十年（59).pdf",
        "src": "cd-export"
    },
    "6": {
        "date": "2018-11-23",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "60": {
        "date": "2019-03-15",
        "file": "孤苑白首二十年（60）.pdf",
        "src": "cd-export"
    },
    "61": {
        "date": "2019-03-17",
        "file": "孤苑白首二十年（61）.pdf",
        "src": "cd-export"
    },
    "62": {
        "date": "2019-03-18",
        "file": "孤苑白首二十年（62）.pdf",
        "src": "cd-export"
    },
    "63": {
        "date": "2019-03-19",
        "file": "孤苑白首二十年（63）.pdf",
        "src": "cd-export"
    },
    "64": {
        "date": "2019-03-20",
        "file": "孤苑白首二十年（64）.pdf",
        "src": "cd-export"
    },
    "65": {
        "date": "2019-03-21",
        "file": "孤苑白首二十年（65）.pdf",
        "src": "cd-export"
    },
    "66": {
        "date": "2019-03-22",
        "file": "孤苑白首二十年（66）.pdf",
        "src": "cd-export"
    },
    "67": {
        "date": "2019-03-23",
        "file": "孤苑白首二十年（67）.pdf",
        "src": "cd-export"
    },
    "68": {
        "date": "2019-03-24",
        "file": "孤苑白首二十年（68）.pdf",
        "src": "cd-export"
    },
    "69": {
        "date": "2019-03-25",
        "file": "孤苑白首二十年（69）.pdf",
        "src": "cd-export"
    },
    "7": {
        "date": "2018-11-25",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "70": {
        "date": "2019-03-26",
        "file": "孤苑白首二十年（70）.pdf",
        "src": "cd-export"
    },
    "71": {
        "date": "2019-03-27",
        "file": "孤苑白首二十年（71）.pdf",
        "src": "cd-export"
    },
    "72": {
        "date": "2019-03-28",
        "file": "孤苑白首二十年（72）.pdf",
        "src": "cd-export"
    },
    "73": {
        "date": "2019-03-29",
        "file": "孤苑白首二十年（73）.pdf",
        "src": "cd-export"
    },
    "74": {
        "date": "2019-03-31",
        "file": "孤苑白首二十年（74）.pdf",
        "src": "cd-export"
    },
    "75": {
        "date": "2019-04-01",
        "file": "孤苑白首二十年（75）.pdf",
        "src": "cd-export"
    },
    "76": {
        "date": "2019-04-02",
        "file": "孤苑白首二十年（76）.pdf",
        "src": "cd-export"
    },
    "77": {
        "date": "2019-04-03",
        "file": "孤苑白首二十年（77）.pdf",
        "src": "cd-export"
    },
    "78": {
        "date": "2019-04-04",
        "file": "孤苑白首二十年（78）.pdf",
        "src": "cd-export"
    },
    "79": {
        "date": "2019-04-05",
        "file": "孤苑白首二十年（79）.pdf",
        "src": "cd-export"
    },
    "8": {
        "date": "2018-11-28",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "80": {
        "date": "2019-04-06",
        "file": "孤苑白首二十年（80）.pdf",
        "src": "cd-export"
    },
    "81": {
        "date": "2019-04-08",
        "file": "孤苑白首二十年（81）.pdf",
        "src": "cd-export"
    },
    "82": {
        "date": "2019-04-09",
        "file": "孤苑白首二十年（82）.pdf",
        "src": "cd-export"
    },
    "83": {
        "date": "2019-04-10",
        "file": "孤苑白首二十年（83）.pdf",
        "src": "cd-export"
    },
    "84": {
        "date": "2019-04-11",
        "file": "孤苑白首二十年（84）.pdf",
        "src": "cd-export"
    },
    "85": {
        "date": "2019-04-12",
        "file": "孤苑白首二十年（85）.pdf",
        "src": "cd-export"
    },
    "86": {
        "date": "2019-04-13",
        "file": "孤苑白首二十年（86）.pdf",
        "src": "cd-export"
    },
    "87": {
        "date": "2019-04-14",
        "file": "孤苑白首二十年（87）.pdf",
        "src": "cd-export"
    },
    "88": {
        "date": "2019-04-16",
        "file": "孤苑白首二十年（88）.pdf",
        "src": "cd-export"
    },
    "89": {
        "date": "2019-04-16",
        "file": "孤苑白首二十年（89）.pdf",
        "src": "cd-export"
    },
    "9": {
        "date": "2018-12-01",
        "file": "孤苑白首二十年（2-38）.pdf",
        "src": "interp-anchor(后记2018-11-07 + 公众号双锚点)"
    },
    "90": {
        "date": "2019-04-17",
        "file": "孤苑白首二十年（90）.pdf",
        "src": "cd-export"
    },
    "91": {
        "date": "2019-04-18",
        "file": "孤苑白首二十年（91）.pdf",
        "src": "cd-export"
    },
    "92": {
        "date": "2019-04-19",
        "file": "孤苑白首二十年（92）.pdf",
        "src": "cd-export"
    },
    "93": {
        "date": "2019-04-21",
        "file": "孤苑白首二十年（93）.pdf",
        "src": "cd-export"
    },
    "94": {
        "date": "2019-04-22",
        "file": "孤苑白首二十年（94）.pdf",
        "src": "cd-export"
    },
    "95": {
        "date": "2019-04-23",
        "file": "孤苑白首二十年（95）.pdf",
        "src": "cd-export"
    },
    "96": {
        "date": "2019-04-23",
        "file": "孤苑白首二十年（96）.pdf",
        "src": "cd-export"
    },
    "97": {
        "date": "2019-04-24",
        "file": "孤苑白首二十年（97）.pdf",
        "src": "cd-export"
    },
    "98": {
        "date": "2019-04-25",
        "file": "孤苑白首二十年（98）.pdf",
        "src": "cd-export"
    },
    "99": {
        "date": "2019-04-25",
        "file": "孤苑白首二十年（99）.pdf",
        "src": "cd-export"
    },
    "之后记": {
        "date": "2019-09-21",
        "file": "孤苑白首二十年之后记.pdf",
        "src": "cd-export"
    },
    "外篇1": {
        "date": "2019-08-18",
        "file": "孤苑白首二十年外篇（1）.pdf",
        "src": "cd-export"
    },
    "外篇2": {
        "date": "2019-08-21",
        "file": "孤苑白首二十年外篇（2）.pdf",
        "src": "cd-export"
    },
    "外篇3": {
        "date": "2019-08-22",
        "file": "孤苑白首二十年外篇（3）.pdf",
        "src": "cd-export"
    },
    "外篇4": {
        "date": "2019-08-24",
        "file": "孤苑白首二十年外篇（4）.pdf",
        "src": "cd-export"
    },
    "外篇5": {
        "date": "2019-08-26",
        "file": "孤苑白首二十年-外篇（5）.pdf",
        "src": "cd-export"
    },
    "外篇6": {
        "date": "2019-08-28",
        "file": "孤苑白首二十年-外篇（6）.pdf",
        "src": "cd-export"
    },
    "外篇7": {
        "date": "2019-08-31",
        "file": "孤苑白首二十年-外篇（7）.pdf",
        "src": "cd-export"
    },
    "外篇8": {
        "date": "2019-09-09",
        "file": "孤苑白首二十年-外篇（8）.pdf",
        "src": "cd-export"
    },
    "外篇9": {
        "date": "2019-09-20",
        "file": "孤苑白首二十年-外篇（9）.pdf",
        "src": "cd-export"
    }
}

PYTHON = {
    "1": {
        "cd": "2024-05-23",
        "date": "2018-11-22",
        "file": "python学习材料01.pdf",
        "mmdd": "1122",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "10": {
        "cd": "2024-05-23",
        "date": "2018-12-06",
        "file": "python学习材料10.pdf",
        "mmdd": "1206",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "100": {
        "cd": "2020-01-22",
        "date": "2020-01-22",
        "file": "Python学习材料100.pdf",
        "mmdd": "0122",
        "src": "cd-export"
    },
    "101": {
        "cd": "2020-01-28",
        "date": "2020-01-28",
        "file": "Python学习材料101.pdf",
        "mmdd": "0128",
        "src": "cd-export"
    },
    "102": {
        "cd": "2020-01-29",
        "date": "2020-01-29",
        "file": "Python学习材料102.pdf",
        "mmdd": "0129",
        "src": "cd-export"
    },
    "103": {
        "cd": "2020-01-30",
        "date": "2020-01-30",
        "file": "Python学习材料103.pdf",
        "mmdd": "0130",
        "src": "cd-export"
    },
    "104": {
        "cd": "2020-02-02",
        "date": "2020-02-02",
        "file": "Python学习材料104.pdf",
        "mmdd": "0202",
        "src": "cd-export"
    },
    "105": {
        "cd": "2020-02-03",
        "date": "2020-02-03",
        "file": "Python学习材料105.pdf",
        "mmdd": "0203",
        "src": "cd-export"
    },
    "106": {
        "cd": "2020-02-04",
        "date": "2020-02-04",
        "file": "Python学习材料106.pdf",
        "mmdd": "0204",
        "src": "cd-export"
    },
    "107": {
        "cd": "2020-02-05",
        "date": "2020-02-05",
        "file": "Python学习材料107.pdf",
        "mmdd": "0205",
        "src": "cd-export"
    },
    "108": {
        "cd": "2020-02-10",
        "date": "2020-02-10",
        "file": "Python学习材料108.pdf",
        "mmdd": "0210",
        "src": "cd-export"
    },
    "109": {
        "cd": "2020-02-11",
        "date": "2020-02-11",
        "file": "Python学习材料109.pdf",
        "mmdd": "0211",
        "src": "cd-export"
    },
    "11": {
        "cd": "2024-05-23",
        "date": "2018-12-08",
        "file": "python学习材料11.pdf",
        "mmdd": "1208",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "110": {
        "cd": "2020-02-12",
        "date": "2020-02-12",
        "file": "Python学习材料110.pdf",
        "mmdd": "0212",
        "src": "cd-export"
    },
    "111": {
        "cd": "2020-02-13",
        "date": "2020-02-13",
        "file": "Python学习材料111.pdf",
        "mmdd": "0213",
        "src": "cd-export"
    },
    "112": {
        "cd": "2020-02-14",
        "date": "2020-02-14",
        "file": "Python学习材料112.pdf",
        "mmdd": "0214",
        "src": "cd-export"
    },
    "113": {
        "cd": "2020-02-16",
        "date": "2020-02-16",
        "file": "Python学习材料113.pdf",
        "mmdd": "0216",
        "src": "cd-export"
    },
    "114": {
        "cd": "2020-02-18",
        "date": "2020-02-18",
        "file": "Python学习材料114.pdf",
        "mmdd": "0218",
        "src": "cd-export"
    },
    "115": {
        "cd": "2020-02-20",
        "date": "2020-02-20",
        "file": "Python学习材料115.pdf",
        "mmdd": "0220",
        "src": "cd-export"
    },
    "116": {
        "cd": "2020-02-22",
        "date": "2020-02-22",
        "file": "Python学习材料116.pdf",
        "mmdd": "0222",
        "src": "cd-export"
    },
    "117": {
        "cd": "2020-02-23",
        "date": "2020-02-23",
        "file": "Python学习材料117.pdf",
        "mmdd": "0223",
        "src": "cd-export"
    },
    "118": {
        "cd": "2020-02-25",
        "date": "2020-02-25",
        "file": "Python学习材料118.pdf",
        "mmdd": "0225",
        "src": "cd-export"
    },
    "119": {
        "cd": "2020-02-29",
        "date": "2020-02-29",
        "file": "Python学习材料119.pdf",
        "mmdd": "0229",
        "src": "cd-export"
    },
    "12": {
        "cd": "2024-05-23",
        "date": "2018-12-09",
        "file": "python学习材料12.pdf",
        "mmdd": "1209",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "120": {
        "cd": "2020-03-03",
        "date": "2020-03-03",
        "file": "Python学习材料120.pdf",
        "mmdd": "0303",
        "src": "cd-export"
    },
    "121": {
        "cd": "2020-03-04",
        "date": "2020-03-04",
        "file": "Python学习材料121.pdf",
        "mmdd": "0304",
        "src": "cd-export"
    },
    "122": {
        "cd": "2020-03-06",
        "date": "2020-03-06",
        "file": "Python学习材料122.pdf",
        "mmdd": "0306",
        "src": "cd-export"
    },
    "123": {
        "cd": "2020-03-07",
        "date": "2020-03-07",
        "file": "Python学习材料123.pdf",
        "mmdd": "0307",
        "src": "cd-export"
    },
    "124": {
        "cd": "2020-03-09",
        "date": "2020-03-09",
        "file": "Python学习材料124.pdf",
        "mmdd": "0309",
        "src": "cd-export"
    },
    "125": {
        "cd": "2020-03-11",
        "date": "2020-03-11",
        "file": "Python学习材料125.pdf",
        "mmdd": "0311",
        "src": "cd-export"
    },
    "126": {
        "cd": "2020-03-16",
        "date": "2020-03-16",
        "file": "Python学习材料126.pdf",
        "mmdd": "0316",
        "src": "cd-export"
    },
    "127": {
        "cd": "2020-03-16",
        "date": "2020-03-16",
        "file": "Python学习材料127.pdf",
        "mmdd": "0316",
        "src": "cd-export"
    },
    "128": {
        "cd": "2020-03-18",
        "date": "2020-03-18",
        "file": "Python学习材料128.pdf",
        "mmdd": "0318",
        "src": "cd-export"
    },
    "129": {
        "cd": "2020-03-20",
        "date": "2020-03-20",
        "file": "Python学习材料129.pdf",
        "mmdd": "0320",
        "src": "cd-export"
    },
    "13": {
        "cd": "2024-05-23",
        "date": "2018-12-10",
        "file": "python学习材料13.pdf",
        "mmdd": "1210",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "130": {
        "cd": "2020-03-22",
        "date": "2020-03-22",
        "file": "Python学习材料130.pdf",
        "mmdd": "0322",
        "src": "cd-export"
    },
    "131": {
        "cd": "2020-03-26",
        "date": "2020-03-26",
        "file": "Python学习材料131.pdf",
        "mmdd": "0326",
        "src": "cd-export"
    },
    "132": {
        "cd": "2020-03-27",
        "date": "2020-03-27",
        "file": "Python学习材料132.pdf",
        "mmdd": "0327",
        "src": "cd-export"
    },
    "133": {
        "cd": "2020-03-29",
        "date": "2020-03-29",
        "file": "Python学习材料133.pdf",
        "mmdd": "0329",
        "src": "cd-export"
    },
    "134": {
        "cd": "2020-03-30",
        "date": "2020-03-30",
        "file": "Python学习材料134.pdf",
        "mmdd": "0330",
        "src": "cd-export"
    },
    "135": {
        "cd": "2020-04-01",
        "date": "2020-04-01",
        "file": "Python学习材料135.pdf",
        "mmdd": "0401",
        "src": "cd-export"
    },
    "136": {
        "cd": "2020-04-03",
        "date": "2020-04-03",
        "file": "Python学习材料136.pdf",
        "mmdd": "0403",
        "src": "cd-export"
    },
    "137": {
        "cd": "2020-04-04",
        "date": "2020-04-04",
        "file": "Python学习材料137.pdf",
        "mmdd": "0404",
        "src": "cd-export"
    },
    "138": {
        "cd": "2020-04-05",
        "date": "2020-04-05",
        "file": "Python学习材料138.pdf",
        "mmdd": "0405",
        "src": "cd-export"
    },
    "139": {
        "cd": "2020-04-10",
        "date": "2020-04-10",
        "file": "Python学习材料139.pdf",
        "mmdd": "0410",
        "src": "cd-export"
    },
    "14": {
        "cd": "2024-05-23",
        "date": "2018-12-12",
        "file": "python学习材料14.pdf",
        "mmdd": "1212",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "140": {
        "cd": "2020-04-11",
        "date": "2020-04-11",
        "file": "Python学习材料140.pdf",
        "mmdd": "0411",
        "src": "cd-export"
    },
    "141": {
        "cd": "2020-04-13",
        "date": "2020-04-13",
        "file": "Python学习材料141.pdf",
        "mmdd": "0413",
        "src": "cd-export"
    },
    "142": {
        "cd": "2020-04-13",
        "date": "2020-04-13",
        "file": "Python学习材料142.pdf",
        "mmdd": "0413",
        "src": "cd-export"
    },
    "143": {
        "cd": "2020-04-14",
        "date": "2020-04-14",
        "file": "Python学习材料143.pdf",
        "mmdd": "0414",
        "src": "cd-export"
    },
    "144": {
        "cd": "2020-04-15",
        "date": "2020-04-15",
        "file": "Python学习材料144.pdf",
        "mmdd": "0415",
        "src": "cd-export"
    },
    "145": {
        "cd": "2020-04-16",
        "date": "2020-04-16",
        "file": "Python学习材料145.pdf",
        "mmdd": "0416",
        "src": "cd-export"
    },
    "146": {
        "cd": "2020-04-22",
        "date": "2020-04-22",
        "file": "Python学习材料146.pdf",
        "mmdd": "0422",
        "src": "cd-export"
    },
    "147": {
        "cd": "2020-04-22",
        "date": "2020-04-22",
        "file": "Python学习材料147.pdf",
        "mmdd": "0422",
        "src": "cd-export"
    },
    "148": {
        "cd": "2020-04-24",
        "date": "2020-04-24",
        "file": "Python学习材料148.pdf",
        "mmdd": "0424",
        "src": "cd-export"
    },
    "149": {
        "cd": "2020-04-25",
        "date": "2020-04-25",
        "file": "Python学习材料149.pdf",
        "mmdd": "0425",
        "src": "cd-export"
    },
    "15": {
        "cd": "2024-05-23",
        "date": "2018-12-14",
        "file": "python学习材料15.pdf",
        "mmdd": "1214",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "150": {
        "cd": "2020-04-27",
        "date": "2020-04-27",
        "file": "Python学习材料150.pdf",
        "mmdd": "0427",
        "src": "cd-export"
    },
    "151": {
        "cd": "2020-04-29",
        "date": "2020-04-29",
        "file": "Python学习材料151.pdf",
        "mmdd": "0429",
        "src": "cd-export"
    },
    "152": {
        "cd": "2020-05-06",
        "date": "2020-05-06",
        "file": "Python学习材料152.pdf",
        "mmdd": "0506",
        "src": "cd-export"
    },
    "153": {
        "cd": "2020-05-09",
        "date": "2020-05-09",
        "file": "Python学习材料153.pdf",
        "mmdd": "0509",
        "src": "cd-export"
    },
    "154": {
        "cd": "2020-05-10",
        "date": "2020-05-10",
        "file": "Python学习材料154.pdf",
        "mmdd": "0510",
        "src": "cd-export"
    },
    "155": {
        "cd": "2020-05-11",
        "date": "2020-05-11",
        "file": "Python学习材料155.pdf",
        "mmdd": "0511",
        "src": "cd-export"
    },
    "156": {
        "cd": "2020-05-13",
        "date": "2020-05-13",
        "file": "Python学习材料156.pdf",
        "mmdd": "0513",
        "src": "cd-export"
    },
    "157": {
        "cd": "2020-05-19",
        "date": "2020-05-19",
        "file": "Python学习材料157.pdf",
        "mmdd": "0519",
        "src": "cd-export"
    },
    "158": {
        "cd": "2020-05-20",
        "date": "2020-05-20",
        "file": "Python学习材料158.pdf",
        "mmdd": "0520",
        "src": "cd-export"
    },
    "159": {
        "cd": "2020-05-21",
        "date": "2020-05-21",
        "file": "Python学习材料159.pdf",
        "mmdd": "0521",
        "src": "cd-export"
    },
    "16": {
        "cd": "2024-05-23",
        "date": "2018-12-15",
        "file": "python学习材料16.pdf",
        "mmdd": "1215",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "160": {
        "cd": "2020-05-23",
        "date": "2020-05-23",
        "file": "Python学习材料160.pdf",
        "mmdd": "0523",
        "src": "cd-export"
    },
    "161": {
        "cd": "2020-05-25",
        "date": "2020-05-25",
        "file": "Python学习材料161.pdf",
        "mmdd": "0525",
        "src": "cd-export"
    },
    "162": {
        "cd": "2020-05-26",
        "date": "2020-05-26",
        "file": "Python学习材料162.pdf",
        "mmdd": "0526",
        "src": "cd-export"
    },
    "163": {
        "cd": "2020-05-29",
        "date": "2020-05-29",
        "file": "Python学习材料163.pdf",
        "mmdd": "0529",
        "src": "cd-export"
    },
    "164": {
        "cd": "2020-06-01",
        "date": "2020-06-01",
        "file": "Python学习材料164.pdf",
        "mmdd": "0601",
        "src": "cd-export"
    },
    "165": {
        "cd": "2020-06-02",
        "date": "2020-06-02",
        "file": "Python学习材料165.pdf",
        "mmdd": "0602",
        "src": "cd-export"
    },
    "166": {
        "cd": "2020-06-05",
        "date": "2020-06-05",
        "file": "Python学习材料166.pdf",
        "mmdd": "0605",
        "src": "cd-export"
    },
    "167": {
        "cd": "2020-06-06",
        "date": "2020-06-06",
        "file": "Python学习材料167.pdf",
        "mmdd": "0606",
        "src": "cd-export"
    },
    "168": {
        "cd": "2020-06-07",
        "date": "2020-06-07",
        "file": "Python学习材料168.pdf",
        "mmdd": "0607",
        "src": "cd-export"
    },
    "169": {
        "cd": "2020-06-11",
        "date": "2020-06-11",
        "file": "Python学习材料169.pdf",
        "mmdd": "0611",
        "src": "cd-export"
    },
    "17": {
        "cd": "2024-05-23",
        "date": "2018-12-16",
        "file": "python学习材料17.pdf",
        "mmdd": "1216",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "170": {
        "cd": "2020-06-12",
        "date": "2020-06-12",
        "file": "Python学习材料170.pdf",
        "mmdd": "0612",
        "src": "cd-export"
    },
    "171": {
        "cd": "2020-06-14",
        "date": "2020-06-14",
        "file": "Python学习材料171.pdf",
        "mmdd": "0614",
        "src": "cd-export"
    },
    "172": {
        "cd": "2020-06-17",
        "date": "2020-06-17",
        "file": "Python学习材料172.pdf",
        "mmdd": "0617",
        "src": "cd-export"
    },
    "173": {
        "cd": "2020-06-20",
        "date": "2020-06-20",
        "file": "Python学习材料173.pdf",
        "mmdd": "0620",
        "src": "cd-export"
    },
    "174": {
        "cd": "2020-06-22",
        "date": "2020-06-22",
        "file": "Python学习材料174.pdf",
        "mmdd": "0622",
        "src": "cd-export"
    },
    "175": {
        "cd": "2020-06-23",
        "date": "2020-06-23",
        "file": "Python学习材料175.pdf",
        "mmdd": "0623",
        "src": "cd-export"
    },
    "176": {
        "cd": "2020-06-26",
        "date": "2020-06-26",
        "file": "Python学习材料176.pdf",
        "mmdd": "0626",
        "src": "cd-export"
    },
    "177": {
        "cd": "2020-06-27",
        "date": "2020-06-27",
        "file": "Python学习材料177.pdf",
        "mmdd": "0627",
        "src": "cd-export"
    },
    "178": {
        "cd": "2020-06-30",
        "date": "2020-06-30",
        "file": "Python学习材料178.pdf",
        "mmdd": "0630",
        "src": "cd-export"
    },
    "179": {
        "cd": "2020-07-02",
        "date": "2020-07-02",
        "file": "Python学习材料179.pdf",
        "mmdd": "0702",
        "src": "cd-export"
    },
    "18": {
        "cd": "2024-05-23",
        "date": "2018-12-18",
        "file": "python学习材料18.pdf",
        "mmdd": "1218",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "180": {
        "cd": "2020-07-04",
        "date": "2020-07-04",
        "file": "Python学习材料180.pdf",
        "mmdd": "0704",
        "src": "cd-export"
    },
    "181": {
        "cd": "2020-07-05",
        "date": "2020-07-05",
        "file": "Python学习材料181.pdf",
        "mmdd": "0705",
        "src": "cd-export"
    },
    "182": {
        "cd": "2020-07-09",
        "date": "2020-07-09",
        "file": "Python学习材料182.pdf",
        "mmdd": "0709",
        "src": "cd-export"
    },
    "183": {
        "cd": "2020-07-10",
        "date": "2020-07-10",
        "file": "Python学习材料183.pdf",
        "mmdd": "0710",
        "src": "cd-export"
    },
    "184": {
        "cd": "2020-07-11",
        "date": "2020-07-11",
        "file": "Python学习材料184.pdf",
        "mmdd": "0711",
        "src": "cd-export"
    },
    "185": {
        "cd": "2020-07-13",
        "date": "2020-07-13",
        "file": "Python学习材料185.pdf",
        "mmdd": "0713",
        "src": "cd-export"
    },
    "186": {
        "cd": "2020-07-15",
        "date": "2020-07-15",
        "file": "Python学习材料186.pdf",
        "mmdd": "0715",
        "src": "cd-export"
    },
    "187": {
        "cd": "2020-07-16",
        "date": "2020-07-16",
        "file": "Python学习材料187.pdf",
        "mmdd": "0716",
        "src": "cd-export"
    },
    "188": {
        "cd": "2020-07-19",
        "date": "2020-07-19",
        "file": "Python学习材料188.pdf",
        "mmdd": "0719",
        "src": "cd-export"
    },
    "189": {
        "cd": "2020-07-24",
        "date": "2020-07-24",
        "file": "Python学习材料189.pdf",
        "mmdd": "0724",
        "src": "cd-export"
    },
    "19": {
        "cd": "2024-05-23",
        "date": "2018-12-20",
        "file": "python学习材料19.pdf",
        "mmdd": "1220",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "190": {
        "cd": "2020-07-25",
        "date": "2020-07-25",
        "file": "Python学习材料190.pdf",
        "mmdd": "0725",
        "src": "cd-export"
    },
    "191": {
        "cd": "2020-07-28",
        "date": "2020-07-28",
        "file": "Python学习材料191.pdf",
        "mmdd": "0728",
        "src": "cd-export"
    },
    "192": {
        "cd": "2020-08-01",
        "date": "2020-08-01",
        "file": "Python学习材料192.pdf",
        "mmdd": "0801",
        "src": "cd-export"
    },
    "193": {
        "cd": "2020-08-04",
        "date": "2020-08-04",
        "file": "Python学习材料193.pdf",
        "mmdd": "0804",
        "src": "cd-export"
    },
    "194": {
        "cd": "2020-08-10",
        "date": "2020-08-10",
        "file": "Python学习材料194.pdf",
        "mmdd": "0810",
        "src": "cd-export"
    },
    "195": {
        "cd": "2020-08-19",
        "date": "2020-08-19",
        "file": "Python学习材料195.pdf",
        "mmdd": "0819",
        "src": "cd-export"
    },
    "196": {
        "cd": "2020-08-16",
        "date": "2020-08-19",
        "file": "Python学习材料196.pdf",
        "mmdd": "0816",
        "src": "cd-export+monotone-fix+monotone-fix+monotone-fix"
    },
    "197": {
        "cd": "2020-08-17",
        "date": "2020-08-20",
        "file": "Python学习材料197.pdf",
        "mmdd": "0817",
        "src": "cd-export+monotone-fix+monotone-fix"
    },
    "198": {
        "cd": "2020-08-18",
        "date": "2020-08-21",
        "file": "Python学习材料198.pdf",
        "mmdd": "0818",
        "src": "cd-export+monotone-fix"
    },
    "199": {
        "cd": "2020-08-23",
        "date": "2020-08-23",
        "file": "Python学习材料199.pdf",
        "mmdd": "0823",
        "src": "cd-export"
    },
    "2": {
        "cd": "2024-05-23",
        "date": "2018-11-24",
        "file": "python学习材料02.pdf",
        "mmdd": "1124",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "20": {
        "cd": "2024-05-23",
        "date": "2018-12-21",
        "file": "python学习材料20.pdf",
        "mmdd": "1221",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "200": {
        "cd": "2020-08-25",
        "date": "2020-08-25",
        "file": "Python学习材料200.pdf",
        "mmdd": "0825",
        "src": "cd-export"
    },
    "201": {
        "cd": "2020-08-30",
        "date": "2020-08-30",
        "file": "Python学习材料201.pdf",
        "mmdd": "0830",
        "src": "cd-export"
    },
    "202": {
        "cd": "2020-09-01",
        "date": "2020-09-01",
        "file": "Python学习材料202.pdf",
        "mmdd": "0901",
        "src": "cd-export"
    },
    "203": {
        "cd": "2020-09-04",
        "date": "2020-09-04",
        "file": "Python学习材料203.pdf",
        "mmdd": "0904",
        "src": "cd-export"
    },
    "204": {
        "cd": "2020-09-07",
        "date": "2020-09-07",
        "file": "Python学习材料204.pdf",
        "mmdd": "0907",
        "src": "cd-export"
    },
    "205": {
        "cd": "2020-09-13",
        "date": "2020-09-13",
        "file": "Python学习材料205.pdf",
        "mmdd": "0913",
        "src": "cd-export"
    },
    "206": {
        "cd": "2020-09-16",
        "date": "2020-09-16",
        "file": "Python学习材料206.pdf",
        "mmdd": "0916",
        "src": "cd-export"
    },
    "207": {
        "cd": "2020-09-24",
        "date": "2020-09-24",
        "file": "Python学习材料207.pdf",
        "mmdd": "0924",
        "src": "cd-export"
    },
    "208": {
        "cd": "2020-09-26",
        "date": "2020-09-26",
        "file": "Python学习材料208.pdf",
        "mmdd": "0926",
        "src": "cd-export"
    },
    "209": {
        "cd": "2020-10-16",
        "date": "2020-10-16",
        "file": "Python学习材料209.pdf",
        "mmdd": "1016",
        "src": "cd-export"
    },
    "21": {
        "cd": "2024-05-23",
        "date": "2018-12-22",
        "file": "python学习材料21.pdf",
        "mmdd": "1222",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "210": {
        "cd": "2020-10-16",
        "date": "2020-10-16",
        "file": "Python学习材料210.pdf",
        "mmdd": "1016",
        "src": "cd-export"
    },
    "211": {
        "cd": "2020-10-16",
        "date": "2020-10-16",
        "file": "Python学习材料211.pdf",
        "mmdd": "1016",
        "src": "cd-export"
    },
    "212": {
        "cd": "2020-10-18",
        "date": "2020-10-18",
        "file": "Python学习材料212.pdf",
        "mmdd": "1018",
        "src": "cd-export"
    },
    "213": {
        "cd": "2020-10-19",
        "date": "2020-10-19",
        "file": "Python学习材料213.pdf",
        "mmdd": "1019",
        "src": "cd-export"
    },
    "214": {
        "cd": "2020-10-21",
        "date": "2020-10-21",
        "file": "Python学习材料214.pdf",
        "mmdd": "1021",
        "src": "cd-export"
    },
    "215": {
        "cd": "2020-10-26",
        "date": "2020-10-26",
        "file": "Python学习材料215.pdf",
        "mmdd": "1026",
        "src": "cd-export"
    },
    "216": {
        "cd": "2020-11-01",
        "date": "2020-11-01",
        "file": "Python学习材料216.pdf",
        "mmdd": "1101",
        "src": "cd-export"
    },
    "217": {
        "cd": "2020-11-12",
        "date": "2020-11-12",
        "file": "Python学习材料217.pdf",
        "mmdd": "1112",
        "src": "cd-export"
    },
    "218": {
        "cd": "2020-11-12",
        "date": "2020-11-12",
        "file": "Python学习材料218.pdf",
        "mmdd": "1112",
        "src": "cd-export"
    },
    "219": {
        "cd": "2020-11-16",
        "date": "2020-11-16",
        "file": "Python学习材料219.pdf",
        "mmdd": "1116",
        "src": "cd-export"
    },
    "22": {
        "cd": None,
        "date": "2018-12-24",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "1224",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "220": {
        "cd": "2020-11-18",
        "date": "2020-11-18",
        "file": "Python学习材料220.pdf",
        "mmdd": "1118",
        "src": "cd-export"
    },
    "221": {
        "cd": "2020-11-20",
        "date": "2020-11-20",
        "file": "Python学习材料221.pdf",
        "mmdd": "1120",
        "src": "cd-export"
    },
    "222": {
        "cd": "2020-11-22",
        "date": "2020-11-22",
        "file": "Python学习材料222.pdf",
        "mmdd": "1122",
        "src": "cd-export"
    },
    "223": {
        "cd": "2020-11-22",
        "date": "2020-11-22",
        "file": "Python学习材料223.pdf",
        "mmdd": "1122",
        "src": "cd-export"
    },
    "224": {
        "cd": "2020-11-25",
        "date": "2020-11-25",
        "file": "python学习材料224.pdf",
        "mmdd": "1125",
        "src": "cd-export"
    },
    "225": {
        "cd": "2020-11-27",
        "date": "2020-11-27",
        "file": "Python学习材料225.pdf",
        "mmdd": "1127",
        "src": "cd-export"
    },
    "226": {
        "cd": "2020-12-01",
        "date": "2020-12-01",
        "file": "python学习材料226.pdf",
        "mmdd": "1201",
        "src": "cd-export"
    },
    "227": {
        "cd": "2020-12-03",
        "date": "2020-12-03",
        "file": "python学习材料227.pdf",
        "mmdd": "1203",
        "src": "cd-export"
    },
    "228": {
        "cd": "2020-12-05",
        "date": "2020-12-05",
        "file": "python学习材料228.pdf",
        "mmdd": "1205",
        "src": "cd-export"
    },
    "229": {
        "cd": "2020-12-07",
        "date": "2020-12-07",
        "file": "python学习材料229.pdf",
        "mmdd": "1207",
        "src": "cd-export"
    },
    "23": {
        "cd": None,
        "date": "2018-12-26",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "1226",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "230": {
        "cd": "2020-12-15",
        "date": "2020-12-15",
        "file": "python学习材料230.pdf",
        "mmdd": "1215",
        "src": "cd-export"
    },
    "231": {
        "cd": "2020-12-13",
        "date": "2020-12-15",
        "file": "python学习材料231.pdf",
        "mmdd": "1213",
        "src": "cd-export+monotone-fix"
    },
    "232": {
        "cd": "2020-12-15",
        "date": "2020-12-15",
        "file": "python学习材料232.pdf",
        "mmdd": "1215",
        "src": "cd-export"
    },
    "233": {
        "cd": "2020-12-17",
        "date": "2020-12-17",
        "file": "python学习材料233.pdf",
        "mmdd": "1217",
        "src": "cd-export"
    },
    "234": {
        "cd": "2020-12-19",
        "date": "2020-12-19",
        "file": "python学习材料234.pdf",
        "mmdd": "1219",
        "src": "cd-export"
    },
    "235": {
        "cd": "2020-12-24",
        "date": "2020-12-24",
        "file": "python学习材料235.pdf",
        "mmdd": "1224",
        "src": "cd-export"
    },
    "236": {
        "cd": "2020-12-24",
        "date": "2020-12-24",
        "file": "python学习材料236.pdf",
        "mmdd": "1224",
        "src": "cd-export"
    },
    "237": {
        "cd": "2020-12-26",
        "date": "2020-12-26",
        "file": "python学习材料237.pdf",
        "mmdd": "1226",
        "src": "cd-export"
    },
    "238": {
        "cd": "2020-12-28",
        "date": "2020-12-28",
        "file": "python学习材料238.pdf",
        "mmdd": "1228",
        "src": "cd-export"
    },
    "239": {
        "cd": "2020-12-31",
        "date": "2020-12-31",
        "file": "python学习材料239.pdf",
        "mmdd": "1231",
        "src": "cd-export"
    },
    "24": {
        "cd": None,
        "date": "2018-12-27",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "1227",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "240": {
        "cd": "2021-01-03",
        "date": "2021-01-03",
        "file": "python学习材料240.pdf",
        "mmdd": "0103",
        "src": "cd-export"
    },
    "241": {
        "cd": "2021-01-07",
        "date": "2021-01-07",
        "file": "python学习材料241.pdf",
        "mmdd": "0107",
        "src": "cd-export"
    },
    "242": {
        "cd": "2021-01-09",
        "date": "2021-01-09",
        "file": "python学习材料242.pdf",
        "mmdd": "0109",
        "src": "cd-export"
    },
    "243": {
        "cd": "2021-01-11",
        "date": "2021-01-11",
        "file": "python学习材料243.pdf",
        "mmdd": "0111",
        "src": "cd-export"
    },
    "244": {
        "cd": "2021-01-13",
        "date": "2021-01-13",
        "file": "python学习材料244.pdf",
        "mmdd": "0113",
        "src": "cd-export"
    },
    "245": {
        "cd": "2021-01-15",
        "date": "2021-01-15",
        "file": "python学习材料245.pdf",
        "mmdd": "0115",
        "src": "cd-export"
    },
    "246": {
        "cd": "2021-01-17",
        "date": "2021-01-17",
        "file": "python学习材料246.pdf",
        "mmdd": "0117",
        "src": "cd-export"
    },
    "247": {
        "cd": "2021-01-19",
        "date": "2021-01-19",
        "file": "python学习材料247.pdf",
        "mmdd": "0119",
        "src": "cd-export"
    },
    "248": {
        "cd": "2021-01-24",
        "date": "2021-01-24",
        "file": "python学习材料248.pdf",
        "mmdd": "0124",
        "src": "cd-export"
    },
    "249": {
        "cd": "2021-01-28",
        "date": "2021-01-28",
        "file": "python学习材料249.pdf",
        "mmdd": "0128",
        "src": "cd-export"
    },
    "25": {
        "cd": None,
        "date": "2018-12-28",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "1228",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "250": {
        "cd": "2021-01-29",
        "date": "2021-01-29",
        "file": "python学习材料250.pdf",
        "mmdd": "0129",
        "src": "cd-export"
    },
    "251": {
        "cd": "2021-02-01",
        "date": "2021-02-01",
        "file": "python学习材料251.pdf",
        "mmdd": "0201",
        "src": "cd-export"
    },
    "252": {
        "cd": "2021-02-04",
        "date": "2021-02-04",
        "file": "python学习材料252.pdf",
        "mmdd": "0204",
        "src": "cd-export"
    },
    "253": {
        "cd": "2021-02-06",
        "date": "2021-02-06",
        "file": "python学习材料253.pdf",
        "mmdd": "0206",
        "src": "cd-export"
    },
    "254": {
        "cd": "2021-02-09",
        "date": "2021-02-09",
        "file": "python学习材料254.pdf",
        "mmdd": "0209",
        "src": "cd-export"
    },
    "255": {
        "cd": "2021-02-19",
        "date": "2021-02-19",
        "file": "python学习材料255.pdf",
        "mmdd": "0219",
        "src": "cd-export"
    },
    "256": {
        "cd": "2021-02-25",
        "date": "2021-02-25",
        "file": "python学习材料256.pdf",
        "mmdd": "0225",
        "src": "cd-export"
    },
    "257": {
        "cd": "2021-02-25",
        "date": "2021-02-25",
        "file": "python学习材料257.pdf",
        "mmdd": "0225",
        "src": "cd-export"
    },
    "258": {
        "cd": "2021-02-27",
        "date": "2021-02-27",
        "file": "python学习材料258.pdf",
        "mmdd": "0227",
        "src": "cd-export"
    },
    "259": {
        "cd": "2021-03-02",
        "date": "2021-03-02",
        "file": "python学习材料259.pdf",
        "mmdd": "0302",
        "src": "cd-export"
    },
    "26": {
        "cd": None,
        "date": "2018-12-30",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "1230",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "260": {
        "cd": "2021-03-09",
        "date": "2021-03-09",
        "file": "python学习材料260.pdf",
        "mmdd": "0309",
        "src": "cd-export"
    },
    "261": {
        "cd": "2021-03-11",
        "date": "2021-03-11",
        "file": "python学习材料261.pdf",
        "mmdd": "0311",
        "src": "cd-export"
    },
    "262": {
        "cd": "2021-03-13",
        "date": "2021-03-13",
        "file": "python学习材料262.pdf",
        "mmdd": "0313",
        "src": "cd-export"
    },
    "263": {
        "cd": "2021-03-19",
        "date": "2021-03-19",
        "file": "python学习材料263.pdf",
        "mmdd": "0319",
        "src": "cd-export"
    },
    "264": {
        "cd": "2021-03-19",
        "date": "2021-03-19",
        "file": "python学习材料264.pdf",
        "mmdd": "0319",
        "src": "cd-export"
    },
    "265": {
        "cd": "2021-03-23",
        "date": "2021-03-23",
        "file": "python学习材料265.pdf",
        "mmdd": "0323",
        "src": "cd-export"
    },
    "266": {
        "cd": "2021-03-25",
        "date": "2021-03-25",
        "file": "python学习材料266.pdf",
        "mmdd": "0325",
        "src": "cd-export"
    },
    "267": {
        "cd": "2021-03-27",
        "date": "2021-03-27",
        "file": "python学习材料267.pdf",
        "mmdd": "0327",
        "src": "cd-export"
    },
    "268": {
        "cd": "2021-03-31",
        "date": "2021-03-31",
        "file": "python学习材料268.pdf",
        "mmdd": "0331",
        "src": "cd-export"
    },
    "269": {
        "cd": "2021-04-02",
        "date": "2021-04-02",
        "file": "python学习材料269.pdf",
        "mmdd": "0402",
        "src": "cd-export"
    },
    "27": {
        "cd": None,
        "date": "2019-01-01",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "0101",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "270": {
        "cd": "2021-04-07",
        "date": "2021-04-07",
        "file": "python学习材料270.pdf",
        "mmdd": "0407",
        "src": "cd-export"
    },
    "271": {
        "cd": "2021-04-09",
        "date": "2021-04-09",
        "file": "python学习材料271.pdf",
        "mmdd": "0409",
        "src": "cd-export"
    },
    "272": {
        "cd": "2021-04-16",
        "date": "2021-04-16",
        "file": "python学习材料272.pdf",
        "mmdd": "0416",
        "src": "cd-export"
    },
    "273": {
        "cd": "2021-04-24",
        "date": "2021-04-24",
        "file": "python学习材料273.pdf",
        "mmdd": "0424",
        "src": "cd-export"
    },
    "274": {
        "cd": "2021-04-26",
        "date": "2021-04-26",
        "file": "python学习材料274.pdf",
        "mmdd": "0426",
        "src": "cd-export"
    },
    "275": {
        "cd": "2021-04-28",
        "date": "2021-04-28",
        "file": "python学习材料275.pdf",
        "mmdd": "0428",
        "src": "cd-export"
    },
    "276": {
        "cd": "2021-05-04",
        "date": "2021-05-04",
        "file": "python学习材料276.pdf",
        "mmdd": "0504",
        "src": "cd-export"
    },
    "277": {
        "cd": "2021-05-08",
        "date": "2021-05-08",
        "file": "python学习材料277.pdf",
        "mmdd": "0508",
        "src": "cd-export"
    },
    "278": {
        "cd": "2021-05-10",
        "date": "2021-05-10",
        "file": "python学习材料278.pdf",
        "mmdd": "0510",
        "src": "cd-export"
    },
    "279": {
        "cd": "2021-05-14",
        "date": "2021-05-14",
        "file": "python学习材料279.pdf",
        "mmdd": "0514",
        "src": "cd-export"
    },
    "28": {
        "cd": None,
        "date": "2019-01-02",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "0102",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "280": {
        "cd": "2021-05-17",
        "date": "2021-05-17",
        "file": "python学习材料280.pdf",
        "mmdd": "0517",
        "src": "cd-export"
    },
    "281": {
        "cd": "2021-05-19",
        "date": "2021-05-19",
        "file": "python学习材料281.pdf",
        "mmdd": "0519",
        "src": "cd-export"
    },
    "282": {
        "cd": "2021-05-23",
        "date": "2021-05-23",
        "file": "python学习材料282.pdf",
        "mmdd": "0523",
        "src": "cd-export"
    },
    "283": {
        "cd": "2021-05-25",
        "date": "2021-05-25",
        "file": "python学习材料283.pdf",
        "mmdd": "0525",
        "src": "cd-export"
    },
    "284": {
        "cd": "2021-05-27",
        "date": "2021-05-27",
        "file": "python学习材料284.pdf",
        "mmdd": "0527",
        "src": "cd-export"
    },
    "285": {
        "cd": "2021-05-30",
        "date": "2021-05-30",
        "file": "python学习材料285.pdf",
        "mmdd": "0530",
        "src": "cd-export"
    },
    "286": {
        "cd": "2021-06-04",
        "date": "2021-06-04",
        "file": "python学习材料286.pdf",
        "mmdd": "0604",
        "src": "cd-export"
    },
    "287": {
        "cd": "2021-06-08",
        "date": "2021-06-08",
        "file": "python学习材料287.pdf",
        "mmdd": "0608",
        "src": "cd-export"
    },
    "288": {
        "cd": "2021-06-12",
        "date": "2021-06-12",
        "file": "python学习材料288.pdf",
        "mmdd": "0612",
        "src": "cd-export"
    },
    "289": {
        "cd": "2021-06-16",
        "date": "2021-06-16",
        "file": "python学习材料289.pdf",
        "mmdd": "0616",
        "src": "cd-export"
    },
    "29": {
        "cd": None,
        "date": "2019-01-03",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "0103",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "290": {
        "cd": "2021-06-18",
        "date": "2021-06-18",
        "file": "python学习材料290.pdf",
        "mmdd": "0618",
        "src": "cd-export"
    },
    "291": {
        "cd": "2021-06-20",
        "date": "2021-06-20",
        "file": "python学习材料291.pdf",
        "mmdd": "0620",
        "src": "cd-export"
    },
    "292": {
        "cd": "2021-06-22",
        "date": "2021-06-22",
        "file": "python学习材料292.pdf",
        "mmdd": "0622",
        "src": "cd-export"
    },
    "293": {
        "cd": "2021-06-28",
        "date": "2021-06-28",
        "file": "python学习材料293.pdf",
        "mmdd": "0628",
        "src": "cd-export"
    },
    "294": {
        "cd": "2021-07-05",
        "date": "2021-07-05",
        "file": "python学习材料294.pdf",
        "mmdd": "0705",
        "src": "cd-export"
    },
    "295": {
        "cd": "2021-07-07",
        "date": "2021-07-07",
        "file": "python学习材料295.pdf",
        "mmdd": "0707",
        "src": "cd-export"
    },
    "296": {
        "cd": "2021-07-11",
        "date": "2021-07-11",
        "file": "python学习材料296.pdf",
        "mmdd": "0711",
        "src": "cd-export"
    },
    "297": {
        "cd": "2021-07-16",
        "date": "2021-07-16",
        "file": "python学习材料297.pdf",
        "mmdd": "0716",
        "src": "cd-export"
    },
    "298": {
        "cd": "2021-07-21",
        "date": "2021-07-21",
        "file": "python学习材料298.pdf",
        "mmdd": "0721",
        "src": "cd-export"
    },
    "299": {
        "cd": "2021-07-28",
        "date": "2021-07-28",
        "file": "python学习材料299.pdf",
        "mmdd": "0728",
        "src": "cd-exact"
    },
    "3": {
        "cd": "2024-05-23",
        "date": "2018-11-26",
        "file": "python学习材料03.pdf",
        "mmdd": "1126",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "30": {
        "cd": None,
        "date": "2019-01-05",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "0105",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "300": {
        "cd": "2021-08-01",
        "date": "2021-08-01",
        "file": "python学习材料300.pdf",
        "mmdd": "0801",
        "src": "cd-exact"
    },
    "301": {
        "cd": "2021-08-03",
        "date": "2021-08-03",
        "file": "python学习材料301.pdf",
        "mmdd": "0803",
        "src": "cd-exact"
    },
    "302": {
        "cd": "2021-08-09",
        "date": "2021-08-09",
        "file": "python学习材料302.pdf",
        "mmdd": "0809",
        "src": "cd-exact"
    },
    "303": {
        "cd": "2021-08-11",
        "date": "2021-08-11",
        "file": "python学习材料303.pdf",
        "mmdd": "0811",
        "src": "cd-exact"
    },
    "304": {
        "cd": "2021-08-13",
        "date": "2021-08-13",
        "file": "python学习材料304.pdf",
        "mmdd": "0813",
        "src": "cd-exact"
    },
    "305": {
        "cd": "2021-08-16",
        "date": "2021-08-16",
        "file": "python学习材料305.pdf",
        "mmdd": "0816",
        "src": "cd-exact"
    },
    "306": {
        "cd": "2021-08-20",
        "date": "2021-08-20",
        "file": "python学习材料306.pdf",
        "mmdd": "0820",
        "src": "cd-exact"
    },
    "307": {
        "cd": "2021-08-23",
        "date": "2021-08-23",
        "file": "python学习材料307.pdf",
        "mmdd": "0823",
        "src": "cd-exact"
    },
    "308": {
        "cd": "2021-08-27",
        "date": "2021-08-27",
        "file": "python学习材料308.pdf",
        "mmdd": "0827",
        "src": "cd-exact"
    },
    "309": {
        "cd": "2021-08-31",
        "date": "2021-08-31",
        "file": "python学习材料309.pdf",
        "mmdd": "0831",
        "src": "cd-exact"
    },
    "31": {
        "cd": None,
        "date": "2019-01-23",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "0123",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "310": {
        "cd": "2021-09-02",
        "date": "2021-09-02",
        "file": "python学习材料310.pdf",
        "mmdd": "0902",
        "src": "cd-exact"
    },
    "311": {
        "cd": "2021-09-08",
        "date": "2021-09-08",
        "file": "python学习材料311.pdf",
        "mmdd": "0908",
        "src": "cd-exact"
    },
    "312": {
        "cd": "2021-09-10",
        "date": "2021-09-10",
        "file": "python学习材料312.pdf",
        "mmdd": "0910",
        "src": "cd-exact"
    },
    "313": {
        "cd": "2021-09-14",
        "date": "2021-09-14",
        "file": "python学习材料313.pdf",
        "mmdd": "0914",
        "src": "cd-exact"
    },
    "314": {
        "cd": "2021-09-22",
        "date": "2021-09-22",
        "file": "python学习材料314.pdf",
        "mmdd": "0922",
        "src": "cd-exact"
    },
    "315": {
        "cd": "2021-09-26",
        "date": "2021-09-26",
        "file": "python学习材料315.pdf",
        "mmdd": "0926",
        "src": "cd-exact"
    },
    "316": {
        "cd": "2021-09-29",
        "date": "2021-09-29",
        "file": "python学习材料316.pdf",
        "mmdd": "0929",
        "src": "cd-exact"
    },
    "317": {
        "cd": "2021-10-07",
        "date": "2021-10-07",
        "file": "python学习材料317.pdf",
        "mmdd": "1007",
        "src": "cd-exact"
    },
    "318": {
        "cd": "2021-10-09",
        "date": "2021-10-09",
        "file": "python学习材料318.pdf",
        "mmdd": "1009",
        "src": "cd-exact"
    },
    "319": {
        "cd": "2021-10-13",
        "date": "2021-10-13",
        "file": "python学习材料319.pdf",
        "mmdd": "1013",
        "src": "cd-exact"
    },
    "32": {
        "cd": None,
        "date": "2019-02-11",
        "file": "Python学习材料22-32.pdf",
        "mmdd": "0211",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "320": {
        "cd": "2021-10-15",
        "date": "2021-10-15",
        "file": "python学习材料320.pdf",
        "mmdd": "1015",
        "src": "cd-exact"
    },
    "321": {
        "cd": "2021-10-19",
        "date": "2021-10-19",
        "file": "python学习材料321.pdf",
        "mmdd": "1019",
        "src": "cd-exact"
    },
    "322": {
        "cd": "2021-10-21",
        "date": "2021-10-21",
        "file": "python学习材料322.pdf",
        "mmdd": "1021",
        "src": "cd-exact"
    },
    "323": {
        "cd": "2021-10-25",
        "date": "2021-10-25",
        "file": "python学习材料323.pdf",
        "mmdd": "1025",
        "src": "cd-exact"
    },
    "324": {
        "cd": "2021-10-27",
        "date": "2021-10-27",
        "file": "python学习材料324.pdf",
        "mmdd": "1027",
        "src": "cd-exact"
    },
    "325": {
        "cd": "2021-11-01",
        "date": "2021-11-01",
        "file": "python学习材料325.pdf",
        "mmdd": "1101",
        "src": "cd-exact"
    },
    "326": {
        "cd": "2021-11-03",
        "date": "2021-11-03",
        "file": "python学习材料326.pdf",
        "mmdd": "1103",
        "src": "cd-exact"
    },
    "327": {
        "cd": "2021-11-07",
        "date": "2021-11-07",
        "file": "python学习材料327.pdf",
        "mmdd": "1107",
        "src": "cd-exact"
    },
    "328": {
        "cd": "2021-11-09",
        "date": "2021-11-09",
        "file": "python学习材料328.pdf",
        "mmdd": "1109",
        "src": "cd-exact"
    },
    "329": {
        "cd": "2021-11-11",
        "date": "2021-11-11",
        "file": "python学习材料329.pdf",
        "mmdd": "1111",
        "src": "cd-exact"
    },
    "33": {
        "cd": "2019-03-01",
        "date": "2019-03-01",
        "file": "Python学习材料33.pdf",
        "mmdd": "0301",
        "src": "cd-export"
    },
    "330": {
        "cd": "2021-11-15",
        "date": "2021-11-15",
        "file": "python学习材料330.pdf",
        "mmdd": "1115",
        "src": "cd-exact"
    },
    "331": {
        "cd": "2021-11-21",
        "date": "2021-11-21",
        "file": "python学习材料331.pdf",
        "mmdd": "1121",
        "src": "cd-exact"
    },
    "332": {
        "cd": "2021-11-25",
        "date": "2021-11-25",
        "file": "python学习材料332.pdf",
        "mmdd": "1125",
        "src": "cd-exact"
    },
    "333": {
        "cd": "2021-11-29",
        "date": "2021-11-29",
        "file": "python学习材料333.pdf",
        "mmdd": "1129",
        "src": "cd-exact"
    },
    "334": {
        "cd": "2021-12-01",
        "date": "2021-12-01",
        "file": "python学习材料334.pdf",
        "mmdd": "1201",
        "src": "cd-exact"
    },
    "335": {
        "cd": "2021-12-05",
        "date": "2021-12-05",
        "file": "python学习材料335.pdf",
        "mmdd": "1205",
        "src": "cd-exact"
    },
    "336": {
        "cd": "2021-12-07",
        "date": "2021-12-07",
        "file": "python学习材料336.pdf",
        "mmdd": "1207",
        "src": "cd-exact"
    },
    "337": {
        "cd": "2021-12-09",
        "date": "2021-12-09",
        "file": "python学习材料337.pdf",
        "mmdd": "1209",
        "src": "cd-exact"
    },
    "338": {
        "cd": "2021-12-11",
        "date": "2021-12-11",
        "file": "python学习材料338.pdf",
        "mmdd": "1211",
        "src": "cd-exact"
    },
    "339": {
        "cd": "2021-12-15",
        "date": "2021-12-15",
        "file": "python学习材料339.pdf",
        "mmdd": "1215",
        "src": "cd-exact"
    },
    "34": {
        "cd": "2019-03-05",
        "date": "2019-03-05",
        "file": "Python学习材料34.pdf",
        "mmdd": "0305",
        "src": "cd-export"
    },
    "340": {
        "cd": "2021-12-19",
        "date": "2021-12-19",
        "file": "python学习材料340.pdf",
        "mmdd": "1219",
        "src": "cd-exact"
    },
    "341": {
        "cd": "2021-12-24",
        "date": "2021-12-24",
        "file": "python学习材料341.pdf",
        "mmdd": "1224",
        "src": "cd-exact"
    },
    "342": {
        "cd": "2022-01-03",
        "date": "2022-01-03",
        "file": "python学习材料342.pdf",
        "mmdd": "0103",
        "src": "cd-exact"
    },
    "343": {
        "cd": "2022-01-05",
        "date": "2022-01-05",
        "file": "python学习材料343.pdf",
        "mmdd": "0105",
        "src": "cd-exact"
    },
    "344": {
        "cd": "2022-01-07",
        "date": "2022-01-07",
        "file": "python学习材料344.pdf",
        "mmdd": "0107",
        "src": "cd-exact"
    },
    "345": {
        "cd": "2022-01-11",
        "date": "2022-01-11",
        "file": "python学习材料345.pdf",
        "mmdd": "0111",
        "src": "cd-exact"
    },
    "346": {
        "cd": "2022-01-13",
        "date": "2022-01-13",
        "file": "python学习材料346.pdf",
        "mmdd": "0113",
        "src": "cd-exact"
    },
    "347": {
        "cd": "2022-01-17",
        "date": "2022-01-17",
        "file": "python学习材料347.pdf",
        "mmdd": "0117",
        "src": "cd-exact"
    },
    "348": {
        "cd": "2022-01-19",
        "date": "2022-01-19",
        "file": "python学习材料348.pdf",
        "mmdd": "0119",
        "src": "cd-exact"
    },
    "349": {
        "cd": "2022-01-23",
        "date": "2022-01-23",
        "file": "python学习材料349.pdf",
        "mmdd": "0123",
        "src": "cd-exact"
    },
    "35": {
        "cd": "2019-10-05",
        "date": "2019-10-05",
        "file": "Python学习材料35.pdf",
        "mmdd": "1005",
        "src": "cd-export"
    },
    "350": {
        "cd": "2022-01-25",
        "date": "2022-01-25",
        "file": "python学习材料350.pdf",
        "mmdd": "0125",
        "src": "cd-exact"
    },
    "351": {
        "cd": "2022-01-29",
        "date": "2022-01-29",
        "file": "python学习材料351.pdf",
        "mmdd": "0129",
        "src": "cd-exact"
    },
    "352": {
        "cd": "2022-02-05",
        "date": "2022-02-05",
        "file": "python学习材料352.pdf",
        "mmdd": "0205",
        "src": "cd-exact"
    },
    "353": {
        "cd": "2022-02-08",
        "date": "2022-02-08",
        "file": "python学习材料353.pdf",
        "mmdd": "0208",
        "src": "cd-exact"
    },
    "354": {
        "cd": "2022-02-10",
        "date": "2022-02-10",
        "file": "python学习材料354.pdf",
        "mmdd": "0210",
        "src": "cd-exact"
    },
    "355": {
        "cd": "2022-02-14",
        "date": "2022-02-14",
        "file": "python学习材料355.pdf",
        "mmdd": "0214",
        "src": "cd-exact"
    },
    "356": {
        "cd": "2022-02-18",
        "date": "2022-02-18",
        "file": "python学习材料356.pdf",
        "mmdd": "0218",
        "src": "cd-exact"
    },
    "357": {
        "cd": "2022-02-21",
        "date": "2022-02-21",
        "file": "python学习材料357.pdf",
        "mmdd": "0221",
        "src": "cd-exact"
    },
    "358": {
        "cd": "2022-02-23",
        "date": "2022-02-23",
        "file": "python学习材料358.pdf",
        "mmdd": "0223",
        "src": "cd-exact"
    },
    "359": {
        "cd": "2022-02-27",
        "date": "2022-02-27",
        "file": "python学习材料359.pdf",
        "mmdd": "0227",
        "src": "cd-exact"
    },
    "36": {
        "cd": "2019-10-08",
        "date": "2019-10-08",
        "file": "Python学习材料36.pdf",
        "mmdd": "1008",
        "src": "cd-export"
    },
    "360": {
        "cd": "2022-03-01",
        "date": "2022-03-01",
        "file": "python学习材料360.pdf",
        "mmdd": "0301",
        "src": "cd-exact"
    },
    "361": {
        "cd": "2022-03-05",
        "date": "2022-03-05",
        "file": "python学习材料361.pdf",
        "mmdd": "0305",
        "src": "cd-exact"
    },
    "362": {
        "cd": "2022-03-07",
        "date": "2022-03-07",
        "file": "python学习材料362.pdf",
        "mmdd": "0307",
        "src": "cd-exact"
    },
    "363": {
        "cd": "2022-03-11",
        "date": "2022-03-11",
        "file": "python学习材料363.pdf",
        "mmdd": "0311",
        "src": "cd-exact"
    },
    "364": {
        "cd": "2022-03-13",
        "date": "2022-03-13",
        "file": "python学习材料364.pdf",
        "mmdd": "0313",
        "src": "cd-exact"
    },
    "365": {
        "cd": "2022-03-18",
        "date": "2022-03-18",
        "file": "python学习材料365.pdf",
        "mmdd": "0318",
        "src": "cd-exact"
    },
    "366": {
        "cd": "2022-03-22",
        "date": "2022-03-22",
        "file": "python学习材料366.pdf",
        "mmdd": "0322",
        "src": "cd-exact"
    },
    "367": {
        "cd": "2022-03-25",
        "date": "2022-03-25",
        "file": "python学习材料367.pdf",
        "mmdd": "0325",
        "src": "cd-exact"
    },
    "368": {
        "cd": "2022-03-30",
        "date": "2022-03-30",
        "file": "python学习材料368.pdf",
        "mmdd": "0330",
        "src": "cd-exact"
    },
    "369": {
        "cd": "2022-04-01",
        "date": "2022-04-01",
        "file": "python学习材料369.pdf",
        "mmdd": "0401",
        "src": "cd-exact"
    },
    "37": {
        "cd": "2019-10-09",
        "date": "2019-10-09",
        "file": "Python学习材料37.pdf",
        "mmdd": "1009",
        "src": "cd-export"
    },
    "370": {
        "cd": "2022-04-05",
        "date": "2022-04-05",
        "file": "python学习材料370.pdf",
        "mmdd": "0405",
        "src": "cd-exact"
    },
    "371": {
        "cd": "2022-04-10",
        "date": "2022-04-10",
        "file": "python学习材料371.pdf",
        "mmdd": "0410",
        "src": "cd-exact"
    },
    "372": {
        "cd": "2022-04-14",
        "date": "2022-04-14",
        "file": "python学习材料372.pdf",
        "mmdd": "0414",
        "src": "cd-exact"
    },
    "373": {
        "cd": "2022-04-18",
        "date": "2022-04-18",
        "file": "python学习材料373.pdf",
        "mmdd": "0418",
        "src": "cd-exact"
    },
    "374": {
        "cd": "2022-04-22",
        "date": "2022-04-22",
        "file": "python学习材料374.pdf",
        "mmdd": "0422",
        "src": "cd-exact"
    },
    "375": {
        "cd": "2022-04-26",
        "date": "2022-04-26",
        "file": "python学习材料375.pdf",
        "mmdd": "0426",
        "src": "cd-exact"
    },
    "376": {
        "cd": "2022-04-28",
        "date": "2022-04-28",
        "file": "python学习材料376.pdf",
        "mmdd": "0428",
        "src": "cd-exact"
    },
    "377": {
        "cd": "2022-05-07",
        "date": "2022-05-07",
        "file": "python学习材料377.pdf",
        "mmdd": "0507",
        "src": "cd-exact"
    },
    "378": {
        "cd": "2022-05-09",
        "date": "2022-05-09",
        "file": "python学习材料378.pdf",
        "mmdd": "0509",
        "src": "cd-exact"
    },
    "379": {
        "cd": "2022-05-13",
        "date": "2022-05-13",
        "file": "python学习材料379.pdf",
        "mmdd": "0513",
        "src": "cd-exact"
    },
    "38": {
        "cd": "2019-10-10",
        "date": "2019-10-10",
        "file": "Python学习材料38.pdf",
        "mmdd": "1010",
        "src": "cd-export"
    },
    "380": {
        "cd": "2022-05-15",
        "date": "2022-05-15",
        "file": "python学习材料380.pdf",
        "mmdd": "0515",
        "src": "cd-export"
    },
    "381": {
        "cd": "2022-05-19",
        "date": "2022-05-19",
        "file": "python学习材料381.pdf",
        "mmdd": "0519",
        "src": "cd-exact"
    },
    "382": {
        "cd": "2022-05-21",
        "date": "2022-05-21",
        "file": "python学习材料382.pdf",
        "mmdd": "0521",
        "src": "cd-exact"
    },
    "383": {
        "cd": "2022-05-25",
        "date": "2022-05-25",
        "file": "python学习材料383.pdf",
        "mmdd": "0525",
        "src": "cd-exact"
    },
    "384": {
        "cd": "2022-05-27",
        "date": "2022-05-27",
        "file": "python学习材料384.pdf",
        "mmdd": "0527",
        "src": "cd-exact"
    },
    "385": {
        "cd": "2022-05-31",
        "date": "2022-05-31",
        "file": "python学习材料385.pdf",
        "mmdd": "0531",
        "src": "cd-exact"
    },
    "386": {
        "cd": "2022-06-02",
        "date": "2022-06-02",
        "file": "python学习材料386.pdf",
        "mmdd": "0602",
        "src": "cd-exact"
    },
    "387": {
        "cd": "2022-06-07",
        "date": "2022-06-07",
        "file": "python学习材料387.pdf",
        "mmdd": "0607",
        "src": "cd-exact"
    },
    "388": {
        "cd": "2022-06-09",
        "date": "2022-06-09",
        "file": "python学习材料388.pdf",
        "mmdd": "0609",
        "src": "cd-exact"
    },
    "389": {
        "cd": "2022-06-13",
        "date": "2022-06-13",
        "file": "python学习材料389.pdf",
        "mmdd": "0613",
        "src": "cd-exact"
    },
    "39": {
        "cd": "2019-10-11",
        "date": "2019-10-11",
        "file": "python学习材料39.pdf",
        "mmdd": "1011",
        "src": "cd-export"
    },
    "390": {
        "cd": "2022-06-15",
        "date": "2022-06-15",
        "file": "python学习材料390.pdf",
        "mmdd": "0615",
        "src": "cd-exact"
    },
    "391": {
        "cd": "2022-06-18",
        "date": "2022-06-18",
        "file": "python学习材料391.pdf",
        "mmdd": "0618",
        "src": "cd-exact"
    },
    "392": {
        "cd": "2022-06-22",
        "date": "2022-06-22",
        "file": "python学习材料392.pdf",
        "mmdd": "0622",
        "src": "cd-exact"
    },
    "393": {
        "cd": "2022-06-24",
        "date": "2022-06-24",
        "file": "python学习材料393.pdf",
        "mmdd": "0624",
        "src": "cd-exact"
    },
    "394": {
        "cd": "2022-06-28",
        "date": "2022-06-28",
        "file": "python学习材料394.pdf",
        "mmdd": "0628",
        "src": "cd-exact"
    },
    "395": {
        "cd": "2022-07-01",
        "date": "2022-07-01",
        "file": "python学习材料395.pdf",
        "mmdd": "0701",
        "src": "cd-exact"
    },
    "396": {
        "cd": "2022-07-03",
        "date": "2022-07-03",
        "file": "python学习材料396.pdf",
        "mmdd": "0703",
        "src": "cd-exact"
    },
    "397": {
        "cd": "2022-07-07",
        "date": "2022-07-07",
        "file": "python学习材料397.pdf",
        "mmdd": "0707",
        "src": "cd-exact"
    },
    "398": {
        "cd": "2022-07-09",
        "date": "2022-07-09",
        "file": "python学习材料398.pdf",
        "mmdd": "0709",
        "src": "cd-exact"
    },
    "399": {
        "cd": "2022-07-14",
        "date": "2022-07-14",
        "file": "python学习材料399.pdf",
        "mmdd": "0714",
        "src": "cd-exact"
    },
    "4": {
        "cd": "2024-05-23",
        "date": "2018-11-27",
        "file": "python学习材料04.pdf",
        "mmdd": "1127",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "40": {
        "cd": "2019-10-12",
        "date": "2019-10-12",
        "file": "Python学习材料40.pdf",
        "mmdd": "1012",
        "src": "cd-export"
    },
    "400": {
        "cd": "2022-07-16",
        "date": "2022-07-16",
        "file": "python学习材料400.pdf",
        "mmdd": "0716",
        "src": "cd-exact"
    },
    "401": {
        "cd": "2022-07-20",
        "date": "2022-07-20",
        "file": "python学习材料401.pdf",
        "mmdd": "0720",
        "src": "cd-exact"
    },
    "402": {
        "cd": "2022-07-22",
        "date": "2022-07-22",
        "file": "python学习材料402.pdf",
        "mmdd": "0722",
        "src": "cd-exact"
    },
    "403": {
        "cd": "2022-07-24",
        "date": "2022-07-24",
        "file": "python学习材料403.pdf",
        "mmdd": "0724",
        "src": "cd-exact"
    },
    "404": {
        "cd": "2022-07-28",
        "date": "2022-07-28",
        "file": "python学习材料404.pdf",
        "mmdd": "0728",
        "src": "cd-exact"
    },
    "405": {
        "cd": "2022-07-30",
        "date": "2022-07-30",
        "file": "python学习材料405.pdf",
        "mmdd": "0730",
        "src": "cd-exact"
    },
    "406": {
        "cd": "2022-08-04",
        "date": "2022-08-04",
        "file": "python学习材料406.pdf",
        "mmdd": "0804",
        "src": "cd-exact"
    },
    "407": {
        "cd": "2022-08-06",
        "date": "2022-08-06",
        "file": "python学习材料407.pdf",
        "mmdd": "0806",
        "src": "cd-exact"
    },
    "408": {
        "cd": "2022-08-10",
        "date": "2022-08-10",
        "file": "python学习材料408.pdf",
        "mmdd": "0810",
        "src": "cd-exact"
    },
    "409": {
        "cd": "2022-08-12",
        "date": "2022-08-12",
        "file": "python学习材料409.pdf",
        "mmdd": "0812",
        "src": "cd-exact"
    },
    "41": {
        "cd": "2019-10-14",
        "date": "2019-10-14",
        "file": "Python学习材料41.pdf",
        "mmdd": "1014",
        "src": "cd-export"
    },
    "410": {
        "cd": "2022-08-16",
        "date": "2022-08-16",
        "file": "python学习材料410.pdf",
        "mmdd": "0816",
        "src": "cd-exact"
    },
    "411": {
        "cd": "2022-08-18",
        "date": "2022-08-18",
        "file": "python学习材料411.pdf",
        "mmdd": "0818",
        "src": "cd-exact"
    },
    "412": {
        "cd": "2022-08-20",
        "date": "2022-08-20",
        "file": "python学习材料412.pdf",
        "mmdd": "0820",
        "src": "cd-exact"
    },
    "413": {
        "cd": "2022-08-25",
        "date": "2022-08-25",
        "file": "python学习材料413.pdf",
        "mmdd": "0825",
        "src": "cd-exact"
    },
    "414": {
        "cd": "2022-08-27",
        "date": "2022-08-27",
        "file": "python学习材料414.pdf",
        "mmdd": "0827",
        "src": "cd-exact"
    },
    "415": {
        "cd": "2022-09-01",
        "date": "2022-09-01",
        "file": "python学习材料415.pdf",
        "mmdd": "0901",
        "src": "cd-exact"
    },
    "416": {
        "cd": "2022-09-03",
        "date": "2022-09-03",
        "file": "python学习材料416.pdf",
        "mmdd": "0903",
        "src": "cd-exact"
    },
    "417": {
        "cd": "2022-09-05",
        "date": "2022-09-05",
        "file": "python学习材料417.pdf",
        "mmdd": "0905",
        "src": "cd-export"
    },
    "418": {
        "cd": "2022-09-09",
        "date": "2022-09-09",
        "file": "python学习材料418.pdf",
        "mmdd": "0909",
        "src": "cd-exact"
    },
    "419": {
        "cd": "2022-09-12",
        "date": "2022-09-12",
        "file": "python学习材料419.pdf",
        "mmdd": "0912",
        "src": "cd-exact"
    },
    "42": {
        "cd": "2019-10-15",
        "date": "2019-10-15",
        "file": "Python学习材料42.pdf",
        "mmdd": "1015",
        "src": "cd-export"
    },
    "420": {
        "cd": "2022-09-16",
        "date": "2022-09-16",
        "file": "python学习材料420.pdf",
        "mmdd": "0916",
        "src": "cd-exact"
    },
    "421": {
        "cd": "2022-09-18",
        "date": "2022-09-18",
        "file": "python学习材料421.pdf",
        "mmdd": "0918",
        "src": "cd-exact"
    },
    "422": {
        "cd": "2022-09-20",
        "date": "2022-09-20",
        "file": "python学习材料422.pdf",
        "mmdd": "0920",
        "src": "cd-exact"
    },
    "423": {
        "cd": "2022-09-22",
        "date": "2022-09-22",
        "file": "python学习材料423.pdf",
        "mmdd": "0922",
        "src": "cd-exact"
    },
    "424": {
        "cd": "2022-09-26",
        "date": "2022-09-26",
        "file": "python学习材料424.pdf",
        "mmdd": "0926",
        "src": "cd-exact"
    },
    "425": {
        "cd": "2022-09-28",
        "date": "2022-09-28",
        "file": "python学习材料425.pdf",
        "mmdd": "0928",
        "src": "cd-exact"
    },
    "426": {
        "cd": "2022-09-30",
        "date": "2022-09-30",
        "file": "python学习材料426.pdf",
        "mmdd": "0930",
        "src": "cd-exact"
    },
    "427": {
        "cd": "2022-10-08",
        "date": "2022-10-08",
        "file": "python学习材料427.pdf",
        "mmdd": "1008",
        "src": "cd-exact"
    },
    "428": {
        "cd": "2022-10-10",
        "date": "2022-10-10",
        "file": "python学习材料428.pdf",
        "mmdd": "1010",
        "src": "cd-exact"
    },
    "429": {
        "cd": "2022-10-12",
        "date": "2022-10-12",
        "file": "python学习材料429.pdf",
        "mmdd": "1012",
        "src": "cd-exact"
    },
    "43": {
        "cd": "2019-10-16",
        "date": "2019-10-16",
        "file": "Python学习材料43.pdf",
        "mmdd": "1016",
        "src": "cd-export"
    },
    "430": {
        "cd": "2022-10-16",
        "date": "2022-10-16",
        "file": "python学习材料430.pdf",
        "mmdd": "1016",
        "src": "cd-exact"
    },
    "431": {
        "cd": "2022-10-18",
        "date": "2022-10-18",
        "file": "python学习材料431.pdf",
        "mmdd": "1018",
        "src": "cd-exact"
    },
    "432": {
        "cd": "2022-10-22",
        "date": "2022-10-22",
        "file": "python学习材料432.pdf",
        "mmdd": "1022",
        "src": "cd-exact"
    },
    "433": {
        "cd": "2022-10-25",
        "date": "2022-10-25",
        "file": "python学习材料433.pdf",
        "mmdd": "1025",
        "src": "cd-exact"
    },
    "434": {
        "cd": "2022-10-29",
        "date": "2022-10-29",
        "file": "python学习材料434.pdf",
        "mmdd": "1029",
        "src": "cd-exact"
    },
    "435": {
        "cd": "2022-10-31",
        "date": "2022-10-31",
        "file": "python学习材料435.pdf",
        "mmdd": "1031",
        "src": "cd-exact"
    },
    "436": {
        "cd": "2022-11-04",
        "date": "2022-11-04",
        "file": "python学习材料436.pdf",
        "mmdd": "1104",
        "src": "cd-exact"
    },
    "437": {
        "cd": "2022-11-06",
        "date": "2022-11-06",
        "file": "python学习材料437.pdf",
        "mmdd": "1106",
        "src": "cd-exact"
    },
    "438": {
        "cd": "2022-11-08",
        "date": "2022-11-08",
        "file": "python学习材料438.pdf",
        "mmdd": "1108",
        "src": "cd-exact"
    },
    "439": {
        "cd": "2022-11-12",
        "date": "2022-11-12",
        "file": "python学习材料439.pdf",
        "mmdd": "1112",
        "src": "cd-exact"
    },
    "44": {
        "cd": "2019-10-17",
        "date": "2019-10-17",
        "file": "Python学习材料44.pdf",
        "mmdd": "1017",
        "src": "cd-export"
    },
    "440": {
        "cd": "2022-11-14",
        "date": "2022-11-14",
        "file": "python学习材料440.pdf",
        "mmdd": "1114",
        "src": "cd-exact"
    },
    "441": {
        "cd": "2022-11-16",
        "date": "2022-11-16",
        "file": "python学习材料441.pdf",
        "mmdd": "1116",
        "src": "cd-exact"
    },
    "442": {
        "cd": "2022-11-20",
        "date": "2022-11-20",
        "file": "python学习材料442.pdf",
        "mmdd": "1120",
        "src": "cd-exact"
    },
    "443": {
        "cd": "2022-11-22",
        "date": "2022-11-22",
        "file": "python学习材料443.pdf",
        "mmdd": "1122",
        "src": "cd-exact"
    },
    "444": {
        "cd": "2022-11-25",
        "date": "2022-11-25",
        "file": "python学习材料444.pdf",
        "mmdd": "1125",
        "src": "cd-exact"
    },
    "445": {
        "cd": "2022-11-29",
        "date": "2022-11-29",
        "file": "python学习材料445.pdf",
        "mmdd": "1129",
        "src": "cd-exact"
    },
    "446": {
        "cd": "2022-12-01",
        "date": "2022-12-01",
        "file": "python学习材料446.pdf",
        "mmdd": "1201",
        "src": "cd-exact"
    },
    "447": {
        "cd": "2022-12-05",
        "date": "2022-12-05",
        "file": "python学习材料447.pdf",
        "mmdd": "1205",
        "src": "cd-exact"
    },
    "448": {
        "cd": "2022-12-09",
        "date": "2022-12-09",
        "file": "python学习材料448.pdf",
        "mmdd": "1209",
        "src": "cd-exact"
    },
    "449": {
        "cd": "2022-12-11",
        "date": "2022-12-11",
        "file": "python学习材料449.pdf",
        "mmdd": "1211",
        "src": "cd-exact"
    },
    "45": {
        "cd": "2019-10-18",
        "date": "2019-10-18",
        "file": "Python学习材料45.pdf",
        "mmdd": "1018",
        "src": "cd-export"
    },
    "450": {
        "cd": "2022-12-13",
        "date": "2022-12-13",
        "file": "python学习材料450.pdf",
        "mmdd": "1213",
        "src": "cd-exact"
    },
    "451": {
        "cd": "2022-12-17",
        "date": "2022-12-17",
        "file": "python学习材料451.pdf",
        "mmdd": "1217",
        "src": "cd-exact"
    },
    "452": {
        "cd": "2022-12-19",
        "date": "2022-12-19",
        "file": "python学习材料452.pdf",
        "mmdd": "1219",
        "src": "cd-exact"
    },
    "453": {
        "cd": "2022-12-23",
        "date": "2022-12-23",
        "file": "python学习材料453.pdf",
        "mmdd": "1223",
        "src": "cd-exact"
    },
    "454": {
        "cd": "2022-12-29",
        "date": "2022-12-29",
        "file": "python学习材料454.pdf",
        "mmdd": "1229",
        "src": "cd-exact"
    },
    "455": {
        "cd": "2023-01-02",
        "date": "2023-01-02",
        "file": "Python学习材料455.pdf",
        "mmdd": "0102",
        "src": "cd-exact"
    },
    "456": {
        "cd": "2023-01-04",
        "date": "2023-01-04",
        "file": "python学习材料456.pdf",
        "mmdd": "0104",
        "src": "cd-exact"
    },
    "457": {
        "cd": "2023-01-09",
        "date": "2023-01-09",
        "file": "python学习材料457.pdf",
        "mmdd": "0109",
        "src": "cd-exact"
    },
    "458": {
        "cd": "2023-01-13",
        "date": "2023-01-13",
        "file": "python学习材料458.pdf",
        "mmdd": "0113",
        "src": "cd-exact"
    },
    "459": {
        "cd": "2023-01-15",
        "date": "2023-01-15",
        "file": "python学习材料459.pdf",
        "mmdd": "0115",
        "src": "cd-exact"
    },
    "46": {
        "cd": "2019-10-19",
        "date": "2019-10-19",
        "file": "Python学习材料46.pdf",
        "mmdd": "1019",
        "src": "cd-export"
    },
    "460": {
        "cd": "2023-01-19",
        "date": "2023-01-19",
        "file": "python学习材料460.pdf",
        "mmdd": "0119",
        "src": "cd-exact"
    },
    "461": {
        "cd": "2023-01-23",
        "date": "2023-01-23",
        "file": "python学习材料461.pdf",
        "mmdd": "0123",
        "src": "cd-exact"
    },
    "462": {
        "cd": "2023-01-30",
        "date": "2023-01-30",
        "file": "python学习材料462.pdf",
        "mmdd": "0130",
        "src": "cd-exact"
    },
    "463": {
        "cd": "2023-02-01",
        "date": "2023-02-01",
        "file": "python学习材料463.pdf",
        "mmdd": "0201",
        "src": "cd-exact"
    },
    "464": {
        "cd": "2023-02-05",
        "date": "2023-02-05",
        "file": "python学习材料464.pdf",
        "mmdd": "0205",
        "src": "cd-exact"
    },
    "465": {
        "cd": "2023-02-07",
        "date": "2023-02-07",
        "file": "python学习材料465.pdf",
        "mmdd": "0207",
        "src": "cd-exact"
    },
    "466": {
        "cd": "2023-02-11",
        "date": "2023-02-11",
        "file": "python学习材料466.pdf",
        "mmdd": "0211",
        "src": "cd-exact"
    },
    "467": {
        "cd": "2023-02-13",
        "date": "2023-02-13",
        "file": "python学习材料467.pdf",
        "mmdd": "0213",
        "src": "cd-exact"
    },
    "468": {
        "cd": "2023-02-17",
        "date": "2023-02-17",
        "file": "python学习材料468.pdf",
        "mmdd": "0217",
        "src": "cd-exact"
    },
    "469": {
        "cd": "2023-02-19",
        "date": "2023-02-19",
        "file": "python学习材料469.pdf",
        "mmdd": "0219",
        "src": "cd-exact"
    },
    "47": {
        "cd": "2019-10-20",
        "date": "2019-10-20",
        "file": "Python学习材料47.pdf",
        "mmdd": "1020",
        "src": "cd-export"
    },
    "470": {
        "cd": "2023-02-21",
        "date": "2023-02-21",
        "file": "python学习材料470.pdf",
        "mmdd": "0221",
        "src": "cd-exact"
    },
    "471": {
        "cd": "2023-02-25",
        "date": "2023-02-25",
        "file": "python学习材料471.pdf",
        "mmdd": "0225",
        "src": "cd-exact"
    },
    "472": {
        "cd": "2023-02-27",
        "date": "2023-02-27",
        "file": "python学习材料472.pdf",
        "mmdd": "0227",
        "src": "cd-exact"
    },
    "473": {
        "cd": "2023-03-03",
        "date": "2023-03-03",
        "file": "python学习材料473.pdf",
        "mmdd": "0303",
        "src": "cd-exact"
    },
    "474": {
        "cd": "2023-03-05",
        "date": "2023-03-05",
        "file": "python学习材料474.pdf",
        "mmdd": "0305",
        "src": "cd-exact"
    },
    "475": {
        "cd": "2023-03-09",
        "date": "2023-03-09",
        "file": "python学习材料475.pdf",
        "mmdd": "0309",
        "src": "cd-exact"
    },
    "476": {
        "cd": "2023-03-11",
        "date": "2023-03-11",
        "file": "python学习材料476.pdf",
        "mmdd": "0311",
        "src": "cd-exact"
    },
    "477": {
        "cd": "2023-03-15",
        "date": "2023-03-15",
        "file": "python学习材料477.pdf",
        "mmdd": "0315",
        "src": "cd-exact"
    },
    "478": {
        "cd": "2023-03-17",
        "date": "2023-03-17",
        "file": "python学习材料478.pdf",
        "mmdd": "0317",
        "src": "cd-exact"
    },
    "479": {
        "cd": "2023-03-19",
        "date": "2023-03-19",
        "file": "python学习材料479.pdf",
        "mmdd": "0319",
        "src": "cd-exact"
    },
    "48": {
        "cd": "2019-10-21",
        "date": "2019-10-21",
        "file": "Python学习材料48.pdf",
        "mmdd": "1021",
        "src": "cd-export"
    },
    "480": {
        "cd": "2023-03-22",
        "date": "2023-03-22",
        "file": "python学习材料480.pdf",
        "mmdd": "0322",
        "src": "cd-exact"
    },
    "481": {
        "cd": "2023-03-26",
        "date": "2023-03-26",
        "file": "python学习材料481.pdf",
        "mmdd": "0326",
        "src": "cd-exact"
    },
    "482": {
        "cd": "2023-03-30",
        "date": "2023-03-30",
        "file": "python学习材料482.pdf",
        "mmdd": "0330",
        "src": "cd-exact"
    },
    "483": {
        "cd": "2023-04-01",
        "date": "2023-04-01",
        "file": "python学习材料483.pdf",
        "mmdd": "0401",
        "src": "cd-exact"
    },
    "484": {
        "cd": "2023-04-03",
        "date": "2023-04-03",
        "file": "python学习材料484.pdf",
        "mmdd": "0403",
        "src": "cd-exact"
    },
    "485": {
        "cd": "2023-04-07",
        "date": "2023-04-07",
        "file": "python学习材料485.pdf",
        "mmdd": "0407",
        "src": "cd-exact"
    },
    "486": {
        "cd": "2023-04-09",
        "date": "2023-04-09",
        "file": "python学习材料486.pdf",
        "mmdd": "0409",
        "src": "cd-exact"
    },
    "487": {
        "cd": "2023-04-13",
        "date": "2023-04-13",
        "file": "Python学习材料487.pdf",
        "mmdd": "0413",
        "src": "cd-exact"
    },
    "488": {
        "cd": "2023-04-15",
        "date": "2023-04-15",
        "file": "python学习材料488.pdf",
        "mmdd": "0415",
        "src": "cd-exact"
    },
    "489": {
        "cd": "2023-04-17",
        "date": "2023-04-17",
        "file": "python学习材料489.pdf",
        "mmdd": "0417",
        "src": "cd-exact"
    },
    "49": {
        "cd": "2019-10-22",
        "date": "2019-10-22",
        "file": "Python学习材料49.pdf",
        "mmdd": "1022",
        "src": "cd-export"
    },
    "490": {
        "cd": "2023-04-21",
        "date": "2023-04-21",
        "file": "Python学习材料490.pdf",
        "mmdd": "0421",
        "src": "cd-exact"
    },
    "491": {
        "cd": "2023-04-23",
        "date": "2023-04-23",
        "file": "python学习材料491.pdf",
        "mmdd": "0423",
        "src": "cd-exact"
    },
    "492": {
        "cd": "2023-04-27",
        "date": "2023-04-27",
        "file": "python学习材料492.pdf",
        "mmdd": "0427",
        "src": "cd-exact"
    },
    "493": {
        "cd": "2023-05-04",
        "date": "2023-05-04",
        "file": "python学习材料493.pdf",
        "mmdd": "0504",
        "src": "cd-exact"
    },
    "494": {
        "cd": "2023-05-06",
        "date": "2023-05-06",
        "file": "python学习材料494.pdf",
        "mmdd": "0506",
        "src": "cd-exact"
    },
    "495": {
        "cd": "2023-05-10",
        "date": "2023-05-10",
        "file": "python学习材料495.pdf",
        "mmdd": "0510",
        "src": "cd-exact"
    },
    "496": {
        "cd": "2023-05-12",
        "date": "2023-05-12",
        "file": "python学习材料496.pdf",
        "mmdd": "0512",
        "src": "cd-exact"
    },
    "497": {
        "cd": "2023-05-14",
        "date": "2023-05-14",
        "file": "python学习材料497.pdf",
        "mmdd": "0514",
        "src": "cd-exact"
    },
    "498": {
        "cd": "2023-05-18",
        "date": "2023-05-18",
        "file": "python学习材料498.pdf",
        "mmdd": "0518",
        "src": "cd-exact"
    },
    "499": {
        "cd": "2023-05-20",
        "date": "2023-05-20",
        "file": "python学习材料499.pdf",
        "mmdd": "0520",
        "src": "cd-exact"
    },
    "5": {
        "cd": "2024-05-23",
        "date": "2018-11-28",
        "file": "python学习材料05.pdf",
        "mmdd": "1128",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "50": {
        "cd": "2019-10-23",
        "date": "2019-10-23",
        "file": "Python学习材料50.pdf",
        "mmdd": "1023",
        "src": "cd-export"
    },
    "500": {
        "cd": "2023-05-24",
        "date": "2023-05-24",
        "file": "python学习材料500.pdf",
        "mmdd": "0524",
        "src": "cd-exact"
    },
    "501": {
        "cd": "2023-05-26",
        "date": "2023-05-26",
        "file": "python学习材料501.pdf",
        "mmdd": "0526",
        "src": "cd-exact"
    },
    "502": {
        "cd": "2023-05-28",
        "date": "2023-05-28",
        "file": "python学习材料502.pdf",
        "mmdd": "0528",
        "src": "cd-exact"
    },
    "503": {
        "cd": "2023-05-30",
        "date": "2023-05-30",
        "file": "python学习材料503.pdf",
        "mmdd": "0530",
        "src": "cd-exact"
    },
    "504": {
        "cd": "2023-06-03",
        "date": "2023-06-03",
        "file": "python学习材料504.pdf",
        "mmdd": "0603",
        "src": "cd-exact"
    },
    "505": {
        "cd": "2023-06-05",
        "date": "2023-06-05",
        "file": "python学习材料505.pdf",
        "mmdd": "0605",
        "src": "cd-exact"
    },
    "506": {
        "cd": "2023-06-09",
        "date": "2023-06-09",
        "file": "python学习材料506.pdf",
        "mmdd": "0609",
        "src": "cd-exact"
    },
    "507": {
        "cd": "2023-06-11",
        "date": "2023-06-11",
        "file": "python学习材料507.pdf",
        "mmdd": "0611",
        "src": "cd-exact"
    },
    "508": {
        "cd": "2023-06-13",
        "date": "2023-06-13",
        "file": "python学习材料508.pdf",
        "mmdd": "0613",
        "src": "cd-exact"
    },
    "509": {
        "cd": "2023-06-17",
        "date": "2023-06-17",
        "file": "Python学习材料509.pdf",
        "mmdd": "0617",
        "src": "cd-exact"
    },
    "51": {
        "cd": "2019-10-24",
        "date": "2019-10-24",
        "file": "Python学习材料51.pdf",
        "mmdd": "1024",
        "src": "cd-export"
    },
    "510": {
        "cd": "2023-06-19",
        "date": "2023-06-19",
        "file": "python学习材料510.pdf",
        "mmdd": "0619",
        "src": "cd-exact"
    },
    "511": {
        "cd": "2023-06-23",
        "date": "2023-06-23",
        "file": "Python学习材料511.pdf",
        "mmdd": "0623",
        "src": "cd-exact"
    },
    "512": {
        "cd": "2023-06-25",
        "date": "2023-06-25",
        "file": "python学习材料512.pdf",
        "mmdd": "0625",
        "src": "cd-exact"
    },
    "513": {
        "cd": "2023-06-29",
        "date": "2023-06-29",
        "file": "python学习材料513.pdf",
        "mmdd": "0629",
        "src": "cd-exact"
    },
    "514": {
        "cd": "2023-07-01",
        "date": "2023-07-01",
        "file": "Python学习材料514.pdf",
        "mmdd": "0701",
        "src": "cd-exact"
    },
    "515": {
        "cd": "2023-07-05",
        "date": "2023-07-05",
        "file": "python学习材料515.pdf",
        "mmdd": "0705",
        "src": "cd-exact"
    },
    "516": {
        "cd": "2023-07-07",
        "date": "2023-07-07",
        "file": "python学习材料516.pdf",
        "mmdd": "0707",
        "src": "cd-exact"
    },
    "517": {
        "cd": "2023-07-09",
        "date": "2023-07-09",
        "file": "python学习材料517.pdf",
        "mmdd": "0709",
        "src": "cd-exact"
    },
    "518": {
        "cd": "2023-07-11",
        "date": "2023-07-11",
        "file": "python学习材料518.pdf",
        "mmdd": "0711",
        "src": "cd-exact"
    },
    "519": {
        "cd": "2023-07-15",
        "date": "2023-07-15",
        "file": "python学习材料519.pdf",
        "mmdd": "0715",
        "src": "cd-exact"
    },
    "52": {
        "cd": "2019-10-25",
        "date": "2019-10-25",
        "file": "Python学习材料52.pdf",
        "mmdd": "1025",
        "src": "cd-export"
    },
    "520": {
        "cd": "2023-07-17",
        "date": "2023-07-17",
        "file": "python学习材料520.pdf",
        "mmdd": "0717",
        "src": "cd-exact"
    },
    "521": {
        "cd": "2023-07-21",
        "date": "2023-07-21",
        "file": "python学习材料521.pdf",
        "mmdd": "0721",
        "src": "cd-exact"
    },
    "522": {
        "cd": "2023-07-23",
        "date": "2023-07-23",
        "file": "python学习材料522.pdf",
        "mmdd": "0723",
        "src": "cd-exact"
    },
    "523": {
        "cd": "2023-07-25",
        "date": "2023-07-25",
        "file": "python学习材料523.pdf",
        "mmdd": "0725",
        "src": "cd-exact"
    },
    "524": {
        "cd": "2023-07-29",
        "date": "2023-07-29",
        "file": "Python学习材料524.pdf",
        "mmdd": "0729",
        "src": "cd-exact"
    },
    "525": {
        "cd": "2023-07-31",
        "date": "2023-07-31",
        "file": "python学习材料525.pdf",
        "mmdd": "0731",
        "src": "cd-exact"
    },
    "526": {
        "cd": "2023-08-04",
        "date": "2023-08-04",
        "file": "python学习材料526.pdf",
        "mmdd": "0804",
        "src": "cd-exact"
    },
    "527": {
        "cd": "2023-08-06",
        "date": "2023-08-06",
        "file": "python学习材料527.pdf",
        "mmdd": "0806",
        "src": "cd-exact"
    },
    "528": {
        "cd": "2023-08-08",
        "date": "2023-08-08",
        "file": "python学习材料528.pdf",
        "mmdd": "0808",
        "src": "cd-exact"
    },
    "529": {
        "cd": "2023-08-12",
        "date": "2023-08-12",
        "file": "python学习材料529.pdf",
        "mmdd": "0812",
        "src": "cd-exact"
    },
    "53": {
        "cd": "2019-10-27",
        "date": "2019-10-27",
        "file": "Python学习材料53.pdf",
        "mmdd": "1027",
        "src": "cd-export"
    },
    "530": {
        "cd": "2023-08-14",
        "date": "2023-08-14",
        "file": "python学习材料530.pdf",
        "mmdd": "0814",
        "src": "cd-exact"
    },
    "531": {
        "cd": "2023-08-18",
        "date": "2023-08-18",
        "file": "python学习材料531.pdf",
        "mmdd": "0818",
        "src": "cd-exact"
    },
    "532": {
        "cd": "2023-08-20",
        "date": "2023-08-20",
        "file": "python学习材料532.pdf",
        "mmdd": "0820",
        "src": "cd-exact"
    },
    "533": {
        "cd": "2023-08-24",
        "date": "2023-08-24",
        "file": "python学习材料533.pdf",
        "mmdd": "0824",
        "src": "cd-exact"
    },
    "534": {
        "cd": "2023-08-26",
        "date": "2023-08-26",
        "file": "python学习材料534.pdf",
        "mmdd": "0826",
        "src": "cd-exact"
    },
    "535": {
        "cd": "2023-08-28",
        "date": "2023-08-28",
        "file": "python学习材料535.pdf",
        "mmdd": "0828",
        "src": "cd-exact"
    },
    "536": {
        "cd": "2023-09-01",
        "date": "2023-09-01",
        "file": "python学习材料536.pdf",
        "mmdd": "0901",
        "src": "cd-exact"
    },
    "537": {
        "cd": "2023-09-03",
        "date": "2023-09-03",
        "file": "python学习材料537.pdf",
        "mmdd": "0903",
        "src": "cd-exact"
    },
    "538": {
        "cd": "2023-09-07",
        "date": "2023-09-07",
        "file": "python学习材料538.pdf",
        "mmdd": "0907",
        "src": "cd-exact"
    },
    "539": {
        "cd": "2023-09-09",
        "date": "2023-09-09",
        "file": "python学习材料539.pdf",
        "mmdd": "0909",
        "src": "cd-exact"
    },
    "54": {
        "cd": "2019-10-28",
        "date": "2019-10-28",
        "file": "Python学习材料54.pdf",
        "mmdd": "1028",
        "src": "cd-export"
    },
    "540": {
        "cd": "2023-09-11",
        "date": "2023-09-11",
        "file": "python学习材料540.pdf",
        "mmdd": "0911",
        "src": "cd-exact"
    },
    "541": {
        "cd": "2023-09-15",
        "date": "2023-09-15",
        "file": "python学习材料541.pdf",
        "mmdd": "0915",
        "src": "cd-exact"
    },
    "542": {
        "cd": "2023-09-17",
        "date": "2023-09-17",
        "file": "python学习材料542.pdf",
        "mmdd": "0917",
        "src": "cd-exact"
    },
    "543": {
        "cd": "2023-09-21",
        "date": "2023-09-21",
        "file": "python学习材料543.pdf",
        "mmdd": "0921",
        "src": "cd-exact"
    },
    "544": {
        "cd": "2023-09-23",
        "date": "2023-09-23",
        "file": "python学习材料544.pdf",
        "mmdd": "0923",
        "src": "cd-exact"
    },
    "545": {
        "cd": "2023-09-25",
        "date": "2023-09-25",
        "file": "python学习材料545.pdf",
        "mmdd": "0925",
        "src": "cd-exact"
    },
    "546": {
        "cd": "2023-09-30",
        "date": "2023-09-30",
        "file": "python学习材料546.pdf",
        "mmdd": "0930",
        "src": "cd-exact"
    },
    "547": {
        "cd": "2023-10-04",
        "date": "2023-10-04",
        "file": "python学习材料547.pdf",
        "mmdd": "1004",
        "src": "cd-exact"
    },
    "548": {
        "cd": "2023-10-10",
        "date": "2023-10-10",
        "file": "python学习材料548.pdf",
        "mmdd": "1010",
        "src": "cd-exact"
    },
    "549": {
        "cd": "2023-10-12",
        "date": "2023-10-12",
        "file": "python学习材料549.pdf",
        "mmdd": "1012",
        "src": "cd-exact"
    },
    "55": {
        "cd": "2019-10-29",
        "date": "2019-10-29",
        "file": "Python学习材料55.pdf",
        "mmdd": "1029",
        "src": "cd-export"
    },
    "550": {
        "cd": "2023-10-14",
        "date": "2023-10-14",
        "file": "python学习材料550.pdf",
        "mmdd": "1014",
        "src": "cd-exact"
    },
    "551": {
        "cd": "2023-10-17",
        "date": "2023-10-18",
        "file": "python学习材料551.pdf",
        "mmdd": "1018",
        "src": "cd-near"
    },
    "552": {
        "cd": "2023-10-20",
        "date": "2023-10-20",
        "file": "python学习材料552.pdf",
        "mmdd": "1020",
        "src": "cd-exact"
    },
    "553": {
        "cd": "2023-10-22",
        "date": "2023-10-22",
        "file": "python学习材料553.pdf",
        "mmdd": "1022",
        "src": "cd-exact"
    },
    "554": {
        "cd": "2023-10-26",
        "date": "2023-10-26",
        "file": "python学习材料554.pdf",
        "mmdd": "1026",
        "src": "cd-exact"
    },
    "555": {
        "cd": "2023-10-28",
        "date": "2023-10-28",
        "file": "python学习材料555.pdf",
        "mmdd": "1028",
        "src": "cd-exact"
    },
    "556": {
        "cd": "2023-11-01",
        "date": "2023-11-01",
        "file": "python学习材料556.pdf",
        "mmdd": "1101",
        "src": "cd-exact"
    },
    "557": {
        "cd": "2023-11-03",
        "date": "2023-11-03",
        "file": "python学习材料557.pdf",
        "mmdd": "1103",
        "src": "cd-exact"
    },
    "558": {
        "cd": "2023-11-05",
        "date": "2023-11-05",
        "file": "python学习材料558.pdf",
        "mmdd": "1105",
        "src": "cd-exact"
    },
    "559": {
        "cd": "2023-11-07",
        "date": "2023-11-07",
        "file": "python学习材料559.pdf",
        "mmdd": "1107",
        "src": "cd-exact"
    },
    "56": {
        "cd": "2019-11-02",
        "date": "2019-11-02",
        "file": "Python学习材料56.pdf",
        "mmdd": "1102",
        "src": "cd-export"
    },
    "560": {
        "cd": "2023-11-11",
        "date": "2023-11-11",
        "file": "python学习材料560.pdf",
        "mmdd": "1111",
        "src": "cd-exact"
    },
    "561": {
        "cd": "2023-11-13",
        "date": "2023-11-13",
        "file": "python学习材料561.pdf",
        "mmdd": "1113",
        "src": "cd-exact"
    },
    "562": {
        "cd": "2023-11-17",
        "date": "2023-11-17",
        "file": "python学习材料562.pdf",
        "mmdd": "1117",
        "src": "cd-exact"
    },
    "563": {
        "cd": "2023-11-19",
        "date": "2023-11-19",
        "file": "python学习材料563.pdf",
        "mmdd": "1119",
        "src": "cd-exact"
    },
    "564": {
        "cd": "2023-11-23",
        "date": "2023-11-23",
        "file": "python学习材料564.pdf",
        "mmdd": "1123",
        "src": "cd-exact"
    },
    "565": {
        "cd": "2023-11-25",
        "date": "2023-11-25",
        "file": "python学习材料565.pdf",
        "mmdd": "1125",
        "src": "cd-exact"
    },
    "566": {
        "cd": "2023-11-29",
        "date": "2023-11-29",
        "file": "python学习材料566.pdf",
        "mmdd": "1129",
        "src": "cd-exact"
    },
    "567": {
        "cd": "2023-12-01",
        "date": "2023-12-01",
        "file": "python学习材料567.pdf",
        "mmdd": "1201",
        "src": "cd-exact"
    },
    "568": {
        "cd": "2023-12-03",
        "date": "2023-12-03",
        "file": "python学习材料568.pdf",
        "mmdd": "1203",
        "src": "cd-exact"
    },
    "569": {
        "cd": "2023-12-07",
        "date": "2023-12-07",
        "file": "python学习材料569.pdf",
        "mmdd": "1207",
        "src": "cd-exact"
    },
    "57": {
        "cd": "2019-11-03",
        "date": "2019-11-03",
        "file": "Python学习材料57.pdf",
        "mmdd": "1103",
        "src": "cd-export"
    },
    "570": {
        "cd": "2023-12-09",
        "date": "2023-12-09",
        "file": "python学习材料570.pdf",
        "mmdd": "1209",
        "src": "cd-exact"
    },
    "571": {
        "cd": "2023-12-13",
        "date": "2023-12-13",
        "file": "python学习材料571.pdf",
        "mmdd": "1213",
        "src": "cd-exact"
    },
    "572": {
        "cd": "2023-12-15",
        "date": "2023-12-15",
        "file": "python学习材料572.pdf",
        "mmdd": "1215",
        "src": "cd-exact"
    },
    "573": {
        "cd": "2023-12-17",
        "date": "2023-12-17",
        "file": "python学习材料573.pdf",
        "mmdd": "1217",
        "src": "cd-exact"
    },
    "574": {
        "cd": "2023-12-21",
        "date": "2023-12-21",
        "file": "python学习材料574.pdf",
        "mmdd": "1221",
        "src": "cd-exact"
    },
    "575": {
        "cd": "2023-12-23",
        "date": "2023-12-23",
        "file": "python学习材料575.pdf",
        "mmdd": "1223",
        "src": "cd-exact"
    },
    "576": {
        "cd": "2023-12-27",
        "date": "2023-12-27",
        "file": "python学习材料576.pdf",
        "mmdd": "1227",
        "src": "cd-exact"
    },
    "577": {
        "cd": "2023-12-29",
        "date": "2023-12-29",
        "file": "python学习材料577.pdf",
        "mmdd": "1229",
        "src": "cd-exact"
    },
    "578": {
        "cd": "2024-01-04",
        "date": "2024-01-04",
        "file": "python学习材料578.pdf",
        "mmdd": "0104",
        "src": "cd-exact"
    },
    "579": {
        "cd": "2024-01-07",
        "date": "2024-01-07",
        "file": "python学习材料579.pdf",
        "mmdd": "0107",
        "src": "cd-exact"
    },
    "58": {
        "cd": "2019-11-11",
        "date": "2019-11-11",
        "file": "Python学习材料58.pdf",
        "mmdd": "1111",
        "src": "cd-export"
    },
    "580": {
        "cd": "2024-01-11",
        "date": "2024-01-11",
        "file": "python学习材料580.pdf",
        "mmdd": "0111",
        "src": "cd-exact"
    },
    "581": {
        "cd": "2024-01-13",
        "date": "2024-01-13",
        "file": "python学习材料581.pdf",
        "mmdd": "0113",
        "src": "cd-exact"
    },
    "582": {
        "cd": "2024-01-17",
        "date": "2024-01-17",
        "file": "python学习材料582.pdf",
        "mmdd": "0117",
        "src": "cd-exact"
    },
    "583": {
        "cd": "2024-01-19",
        "date": "2024-01-19",
        "file": "python学习材料583.pdf",
        "mmdd": "0119",
        "src": "cd-exact"
    },
    "584": {
        "cd": "2024-01-21",
        "date": "2024-01-21",
        "file": "python学习材料584.pdf",
        "mmdd": "0121",
        "src": "cd-exact"
    },
    "585": {
        "cd": "2024-01-25",
        "date": "2024-01-25",
        "file": "python学习材料585.pdf",
        "mmdd": "0125",
        "src": "cd-exact"
    },
    "586": {
        "cd": "2024-01-27",
        "date": "2024-01-27",
        "file": "python学习材料586.pdf",
        "mmdd": "0127",
        "src": "cd-exact"
    },
    "587": {
        "cd": "2024-01-31",
        "date": "2024-01-31",
        "file": "python学习材料587.pdf",
        "mmdd": "0131",
        "src": "cd-exact"
    },
    "588": {
        "cd": "2024-02-02",
        "date": "2024-02-02",
        "file": "python学习材料588.pdf",
        "mmdd": "0202",
        "src": "cd-exact"
    },
    "589": {
        "cd": "2024-02-04",
        "date": "2024-02-04",
        "file": "python学习材料589.pdf",
        "mmdd": "0204",
        "src": "cd-exact"
    },
    "59": {
        "cd": "2019-11-12",
        "date": "2019-11-12",
        "file": "Python学习材料59.pdf",
        "mmdd": "1112",
        "src": "cd-export"
    },
    "590": {
        "cd": "2024-02-08",
        "date": "2024-02-08",
        "file": "python学习材料590.pdf",
        "mmdd": "0208",
        "src": "cd-exact"
    },
    "591": {
        "cd": "2024-02-13",
        "date": "2024-02-13",
        "file": "python学习材料591.pdf",
        "mmdd": "0213",
        "src": "cd-exact"
    },
    "592": {
        "cd": "2024-02-20",
        "date": "2024-02-20",
        "file": "python学习材料592.pdf",
        "mmdd": "0220",
        "src": "cd-exact"
    },
    "593": {
        "cd": "2024-02-22",
        "date": "2024-02-22",
        "file": "python学习材料593.pdf",
        "mmdd": "0222",
        "src": "cd-exact"
    },
    "594": {
        "cd": "2024-02-24",
        "date": "2024-02-24",
        "file": "python学习材料594.pdf",
        "mmdd": "0224",
        "src": "cd-exact"
    },
    "595": {
        "cd": "2024-02-28",
        "date": "2024-02-28",
        "file": "python学习材料595.pdf",
        "mmdd": "0228",
        "src": "cd-exact"
    },
    "596": {
        "cd": "2024-03-01",
        "date": "2024-03-01",
        "file": "python学习材料596.pdf",
        "mmdd": "0301",
        "src": "cd-exact"
    },
    "597": {
        "cd": "2024-03-03",
        "date": "2024-03-03",
        "file": "python学习材料597.pdf",
        "mmdd": "0303",
        "src": "cd-exact"
    },
    "598": {
        "cd": "2024-03-07",
        "date": "2024-03-07",
        "file": "python学习材料598.pdf",
        "mmdd": "0307",
        "src": "cd-exact"
    },
    "599": {
        "cd": "2024-03-09",
        "date": "2024-03-09",
        "file": "python学习材料599.pdf",
        "mmdd": "0309",
        "src": "cd-exact"
    },
    "6": {
        "cd": "2024-05-23",
        "date": "2018-11-30",
        "file": "python学习材料06.pdf",
        "mmdd": "1130",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "60": {
        "cd": "2019-11-13",
        "date": "2019-11-13",
        "file": "Python学习材料60.pdf",
        "mmdd": "1113",
        "src": "cd-export"
    },
    "600": {
        "cd": "2024-03-13",
        "date": "2024-03-13",
        "file": "python学习材料600.pdf",
        "mmdd": "0313",
        "src": "cd-exact"
    },
    "601": {
        "cd": "2024-03-15",
        "date": "2024-03-15",
        "file": "python学习材料601.pdf",
        "mmdd": "0315",
        "src": "cd-exact"
    },
    "602": {
        "cd": "2024-03-17",
        "date": "2024-03-17",
        "file": "python学习材料602.pdf",
        "mmdd": "0317",
        "src": "cd-exact"
    },
    "603": {
        "cd": "2024-03-21",
        "date": "2024-03-21",
        "file": "python学习材料603.pdf",
        "mmdd": "0321",
        "src": "cd-exact"
    },
    "604": {
        "cd": "2024-03-23",
        "date": "2024-03-23",
        "file": "python学习材料604.pdf",
        "mmdd": "0323",
        "src": "cd-exact"
    },
    "605": {
        "cd": "2024-03-28",
        "date": "2024-03-28",
        "file": "python学习材料605.pdf",
        "mmdd": "0328",
        "src": "cd-exact"
    },
    "606": {
        "cd": "2024-03-30",
        "date": "2024-03-30",
        "file": "python学习材料606.pdf",
        "mmdd": "0330",
        "src": "cd-exact"
    },
    "607": {
        "cd": "2024-04-01",
        "date": "2024-04-01",
        "file": "python学习材料607.pdf",
        "mmdd": "0401",
        "src": "cd-exact"
    },
    "608": {
        "cd": "2024-04-05",
        "date": "2024-04-05",
        "file": "python学习材料608.pdf",
        "mmdd": "0405",
        "src": "cd-exact"
    },
    "609": {
        "cd": "2024-04-07",
        "date": "2024-04-07",
        "file": "python学习材料609.pdf",
        "mmdd": "0407",
        "src": "cd-exact"
    },
    "61": {
        "cd": "2019-11-15",
        "date": "2019-11-15",
        "file": "Python学习材料61.pdf",
        "mmdd": "1115",
        "src": "cd-export"
    },
    "610": {
        "cd": "2024-04-11",
        "date": "2024-04-11",
        "file": "python学习材料610.pdf",
        "mmdd": "0411",
        "src": "cd-exact"
    },
    "611": {
        "cd": "2024-04-13",
        "date": "2024-04-13",
        "file": "python学习材料611.pdf",
        "mmdd": "0413",
        "src": "cd-exact"
    },
    "612": {
        "cd": "2024-04-17",
        "date": "2024-04-17",
        "file": "python学习材料612.pdf",
        "mmdd": "0417",
        "src": "cd-exact"
    },
    "613": {
        "cd": "2024-04-19",
        "date": "2024-04-19",
        "file": "python学习材料613.pdf",
        "mmdd": "0419",
        "src": "cd-exact"
    },
    "614": {
        "cd": "2024-04-23",
        "date": "2024-04-23",
        "file": "python学习材料614.pdf",
        "mmdd": "0423",
        "src": "cd-exact"
    },
    "615": {
        "cd": "2024-04-25",
        "date": "2024-04-25",
        "file": "python学习材料615.pdf",
        "mmdd": "0425",
        "src": "cd-exact"
    },
    "616": {
        "cd": "2024-04-29",
        "date": "2024-04-29",
        "file": "python学习材料616.pdf",
        "mmdd": "0429",
        "src": "cd-exact"
    },
    "617": {
        "cd": "2024-05-06",
        "date": "2024-05-06",
        "file": "python学习材料617.pdf",
        "mmdd": "0506",
        "src": "cd-exact"
    },
    "618": {
        "cd": "2024-05-08",
        "date": "2024-05-08",
        "file": "python学习材料618.pdf",
        "mmdd": "0508",
        "src": "cd-exact"
    },
    "619": {
        "cd": "2024-05-12",
        "date": "2024-05-12",
        "file": "python学习材料619.pdf",
        "mmdd": "0512",
        "src": "cd-exact"
    },
    "62": {
        "cd": "2019-11-18",
        "date": "2019-11-18",
        "file": "Python学习材料62.pdf",
        "mmdd": "1118",
        "src": "cd-export"
    },
    "620": {
        "cd": "2024-05-16",
        "date": "2024-05-16",
        "file": "python学习材料620.pdf",
        "mmdd": "0516",
        "src": "cd-exact"
    },
    "621": {
        "cd": "2024-05-18",
        "date": "2024-05-18",
        "file": "python学习材料621.pdf",
        "mmdd": "0518",
        "src": "cd-exact"
    },
    "622": {
        "cd": "2024-05-22",
        "date": "2024-05-22",
        "file": "python学习材料622.pdf",
        "mmdd": "0522",
        "src": "cd-exact"
    },
    "623": {
        "cd": "2024-05-24",
        "date": "2024-05-24",
        "file": "python学习材料623.pdf",
        "mmdd": "0524",
        "src": "cd-exact"
    },
    "624": {
        "cd": "2024-05-26",
        "date": "2024-05-26",
        "file": "python学习材料624.pdf",
        "mmdd": "0526",
        "src": "cd-exact"
    },
    "625": {
        "cd": "2024-05-30",
        "date": "2024-05-30",
        "file": "python学习材料625.pdf",
        "mmdd": "0530",
        "src": "cd-exact"
    },
    "626": {
        "cd": "2024-06-01",
        "date": "2024-06-01",
        "file": "python学习材料626.pdf",
        "mmdd": "0601",
        "src": "cd-exact"
    },
    "627": {
        "cd": "2024-06-05",
        "date": "2024-06-05",
        "file": "python学习材料627.pdf",
        "mmdd": "0605",
        "src": "cd-exact"
    },
    "628": {
        "cd": "2024-06-07",
        "date": "2024-06-07",
        "file": "python学习材料628.pdf",
        "mmdd": "0607",
        "src": "cd-exact"
    },
    "629": {
        "cd": "2024-06-09",
        "date": "2024-06-09",
        "file": "python学习材料629.pdf",
        "mmdd": "0609",
        "src": "cd-exact"
    },
    "63": {
        "cd": "2019-11-20",
        "date": "2019-11-20",
        "file": "Python学习材料63.pdf",
        "mmdd": "1120",
        "src": "cd-export"
    },
    "630": {
        "cd": "2024-06-13",
        "date": "2024-06-13",
        "file": "python学习材料630.pdf",
        "mmdd": "0613",
        "src": "cd-exact"
    },
    "631": {
        "cd": "2024-06-15",
        "date": "2024-06-15",
        "file": "python学习材料631.pdf",
        "mmdd": "0615",
        "src": "cd-exact"
    },
    "632": {
        "cd": "2024-06-19",
        "date": "2024-06-19",
        "file": "python学习材料632.pdf",
        "mmdd": "0619",
        "src": "cd-exact"
    },
    "633": {
        "cd": "2024-06-21",
        "date": "2024-06-21",
        "file": "python学习材料633.pdf",
        "mmdd": "0621",
        "src": "cd-exact"
    },
    "634": {
        "cd": "2024-06-23",
        "date": "2024-06-23",
        "file": "python学习材料634.pdf",
        "mmdd": "0623",
        "src": "cd-exact"
    },
    "635": {
        "cd": "2024-06-27",
        "date": "2024-06-27",
        "file": "python学习材料635.pdf",
        "mmdd": "0627",
        "src": "cd-exact"
    },
    "636": {
        "cd": "2024-06-29",
        "date": "2024-06-29",
        "file": "python学习材料636.pdf",
        "mmdd": "0629",
        "src": "cd-exact"
    },
    "637": {
        "cd": "2024-07-03",
        "date": "2024-07-03",
        "file": "python学习材料637.pdf",
        "mmdd": "0703",
        "src": "cd-exact"
    },
    "638": {
        "cd": "2024-07-05",
        "date": "2024-07-05",
        "file": "python学习材料638.pdf",
        "mmdd": "0705",
        "src": "cd-exact"
    },
    "639": {
        "cd": "2024-07-07",
        "date": "2024-07-07",
        "file": "python学习材料639.pdf",
        "mmdd": "0707",
        "src": "cd-exact"
    },
    "64": {
        "cd": "2019-11-21",
        "date": "2019-11-21",
        "file": "Python学习材料64.pdf",
        "mmdd": "1121",
        "src": "cd-export"
    },
    "640": {
        "cd": "2024-07-11",
        "date": "2024-07-11",
        "file": "python学习材料640.pdf",
        "mmdd": "0711",
        "src": "cd-exact"
    },
    "641": {
        "cd": "2024-07-13",
        "date": "2024-07-13",
        "file": "python学习材料641.pdf",
        "mmdd": "0713",
        "src": "cd-exact"
    },
    "642": {
        "cd": "2024-07-17",
        "date": "2024-07-17",
        "file": "python学习材料642.pdf",
        "mmdd": "0717",
        "src": "cd-exact"
    },
    "643": {
        "cd": "2024-07-18",
        "date": "2024-07-19",
        "file": "python学习材料643.pdf",
        "mmdd": "0719",
        "src": "cd-near"
    },
    "644": {
        "cd": "2024-07-21",
        "date": "2024-07-21",
        "file": "python学习材料644.pdf",
        "mmdd": "0721",
        "src": "cd-exact"
    },
    "645": {
        "cd": "2024-07-25",
        "date": "2024-07-25",
        "file": "python学习材料645.pdf",
        "mmdd": "0725",
        "src": "cd-exact"
    },
    "646": {
        "cd": "2024-07-27",
        "date": "2024-07-27",
        "file": "python学习材料646.pdf",
        "mmdd": "0727",
        "src": "cd-exact"
    },
    "647": {
        "cd": "2024-07-31",
        "date": "2024-07-31",
        "file": "python学习材料647.pdf",
        "mmdd": "0731",
        "src": "cd-exact"
    },
    "648": {
        "cd": "2024-08-02",
        "date": "2024-08-02",
        "file": "python学习材料648.pdf",
        "mmdd": "0802",
        "src": "cd-exact"
    },
    "649": {
        "cd": "2024-08-04",
        "date": "2024-08-04",
        "file": "python学习材料649.pdf",
        "mmdd": "0804",
        "src": "cd-exact"
    },
    "65": {
        "cd": "2019-11-22",
        "date": "2019-11-22",
        "file": "Python学习材料65.pdf",
        "mmdd": "1122",
        "src": "cd-export"
    },
    "650": {
        "cd": "2024-08-08",
        "date": "2024-08-08",
        "file": "python学习材料650.pdf",
        "mmdd": "0808",
        "src": "cd-exact"
    },
    "651": {
        "cd": "2024-08-10",
        "date": "2024-08-10",
        "file": "python学习材料651.pdf",
        "mmdd": "0810",
        "src": "cd-exact"
    },
    "652": {
        "cd": "2024-08-14",
        "date": "2024-08-14",
        "file": "python学习材料652.pdf",
        "mmdd": "0814",
        "src": "cd-exact"
    },
    "653": {
        "cd": "2024-08-16",
        "date": "2024-08-16",
        "file": "python学习材料653.pdf",
        "mmdd": "0816",
        "src": "cd-exact"
    },
    "654": {
        "cd": "2024-08-18",
        "date": "2024-08-18",
        "file": "python学习材料654.pdf",
        "mmdd": "0818",
        "src": "cd-exact"
    },
    "655": {
        "cd": "2024-08-22",
        "date": "2024-08-22",
        "file": "python学习材料655.pdf",
        "mmdd": "0822",
        "src": "cd-exact"
    },
    "656": {
        "cd": "2024-08-24",
        "date": "2024-08-24",
        "file": "python学习材料656.pdf",
        "mmdd": "0824",
        "src": "cd-exact"
    },
    "657": {
        "cd": "2024-08-28",
        "date": "2024-08-28",
        "file": "python学习材料657.pdf",
        "mmdd": "0828",
        "src": "cd-exact"
    },
    "658": {
        "cd": "2024-08-30",
        "date": "2024-08-30",
        "file": "python学习材料658.pdf",
        "mmdd": "0830",
        "src": "cd-exact"
    },
    "659": {
        "cd": "2024-09-01",
        "date": "2024-09-01",
        "file": "python学习材料659.pdf",
        "mmdd": "0901",
        "src": "cd-exact"
    },
    "66": {
        "cd": "2019-11-23",
        "date": "2019-11-23",
        "file": "Python学习材料66.pdf",
        "mmdd": "1123",
        "src": "cd-export"
    },
    "660": {
        "cd": "2024-09-05",
        "date": "2024-09-05",
        "file": "python学习材料660.pdf",
        "mmdd": "0905",
        "src": "cd-exact"
    },
    "661": {
        "cd": "2024-09-07",
        "date": "2024-09-07",
        "file": "python学习材料661.pdf",
        "mmdd": "0907",
        "src": "cd-exact"
    },
    "662": {
        "cd": "2024-09-11",
        "date": "2024-09-11",
        "file": "python学习材料662.pdf",
        "mmdd": "0911",
        "src": "cd-exact"
    },
    "663": {
        "cd": "2024-09-13",
        "date": "2024-09-13",
        "file": "python学习材料663.pdf",
        "mmdd": "0913",
        "src": "cd-exact"
    },
    "664": {
        "cd": "2024-09-15",
        "date": "2024-09-15",
        "file": "python学习材料664.pdf",
        "mmdd": "0915",
        "src": "cd-exact"
    },
    "665": {
        "cd": "2024-09-19",
        "date": "2024-09-19",
        "file": "python学习材料665.pdf",
        "mmdd": "0919",
        "src": "cd-exact"
    },
    "666": {
        "cd": "2024-09-21",
        "date": "2024-09-21",
        "file": "python学习材料666.pdf",
        "mmdd": "0921",
        "src": "cd-exact"
    },
    "667": {
        "cd": "2024-09-25",
        "date": "2024-09-25",
        "file": "python学习材料667.pdf",
        "mmdd": "0925",
        "src": "cd-exact"
    },
    "668": {
        "cd": "2024-09-27",
        "date": "2024-09-27",
        "file": "python学习材料668.pdf",
        "mmdd": "0927",
        "src": "cd-exact"
    },
    "669": {
        "cd": "2024-09-29",
        "date": "2024-09-29",
        "file": "python学习材料669.pdf",
        "mmdd": "0929",
        "src": "cd-exact"
    },
    "67": {
        "cd": "2019-11-24",
        "date": "2019-11-24",
        "file": "Python学习材料67.pdf",
        "mmdd": "1124",
        "src": "cd-export"
    },
    "670": {
        "cd": "2024-10-04",
        "date": "2024-10-04",
        "file": "python学习材料670.pdf",
        "mmdd": "1004",
        "src": "cd-exact"
    },
    "671": {
        "cd": "2024-10-10",
        "date": "2024-10-10",
        "file": "python学习材料671.pdf",
        "mmdd": "1010",
        "src": "cd-exact"
    },
    "672": {
        "cd": "2024-10-12",
        "date": "2024-10-12",
        "file": "python学习材料672.pdf",
        "mmdd": "1012",
        "src": "cd-exact"
    },
    "673": {
        "cd": "2024-10-16",
        "date": "2024-10-16",
        "file": "python学习材料673.pdf",
        "mmdd": "1016",
        "src": "cd-exact"
    },
    "674": {
        "cd": "2024-10-18",
        "date": "2024-10-18",
        "file": "python学习材料674.pdf",
        "mmdd": "1018",
        "src": "cd-exact"
    },
    "675": {
        "cd": "2024-10-22",
        "date": "2024-10-22",
        "file": "python学习材料675.pdf",
        "mmdd": "1022",
        "src": "cd-exact"
    },
    "676": {
        "cd": "2024-10-24",
        "date": "2024-10-24",
        "file": "python学习材料676.pdf",
        "mmdd": "1024",
        "src": "cd-exact"
    },
    "677": {
        "cd": "2024-10-26",
        "date": "2024-10-26",
        "file": "python学习材料677.pdf",
        "mmdd": "1026",
        "src": "cd-exact"
    },
    "678": {
        "cd": "2024-10-30",
        "date": "2024-10-30",
        "file": "python学习材料678.pdf",
        "mmdd": "1030",
        "src": "cd-exact"
    },
    "679": {
        "cd": "2024-11-01",
        "date": "2024-11-01",
        "file": "python学习材料679.pdf",
        "mmdd": "1101",
        "src": "cd-exact"
    },
    "68": {
        "cd": "2019-11-26",
        "date": "2019-11-26",
        "file": "Python学习材料68.pdf",
        "mmdd": "1126",
        "src": "cd-export"
    },
    "680": {
        "cd": "2024-11-05",
        "date": "2024-11-05",
        "file": "python学习材料680.pdf",
        "mmdd": "1105",
        "src": "cd-exact"
    },
    "681": {
        "cd": "2024-11-07",
        "date": "2024-11-07",
        "file": "python学习材料681.pdf",
        "mmdd": "1107",
        "src": "cd-exact"
    },
    "682": {
        "cd": "2024-11-09",
        "date": "2024-11-09",
        "file": "python学习材料682.pdf",
        "mmdd": "1109",
        "src": "cd-exact"
    },
    "683": {
        "cd": "2024-11-13",
        "date": "2024-11-13",
        "file": "python学习材料683.pdf",
        "mmdd": "1113",
        "src": "cd-exact"
    },
    "684": {
        "cd": "2024-11-15",
        "date": "2024-11-15",
        "file": "python学习材料684.pdf",
        "mmdd": "1115",
        "src": "cd-exact"
    },
    "685": {
        "cd": "2024-11-17",
        "date": "2024-11-17",
        "file": "python学习材料685.pdf",
        "mmdd": "1117",
        "src": "cd-exact"
    },
    "686": {
        "cd": "2024-11-21",
        "date": "2024-11-21",
        "file": "python学习材料686.pdf",
        "mmdd": "1121",
        "src": "cd-exact"
    },
    "687": {
        "cd": "2024-11-23",
        "date": "2024-11-23",
        "file": "python学习材料687.pdf",
        "mmdd": "1123",
        "src": "cd-exact"
    },
    "688": {
        "cd": "2024-11-27",
        "date": "2024-11-27",
        "file": "python学习材料688.pdf",
        "mmdd": "1127",
        "src": "cd-exact"
    },
    "689": {
        "cd": "2024-11-29",
        "date": "2024-11-29",
        "file": "python学习材料689.pdf",
        "mmdd": "1129",
        "src": "cd-exact"
    },
    "69": {
        "cd": "2019-11-27",
        "date": "2019-11-27",
        "file": "Python学习材料69.pdf",
        "mmdd": "1127",
        "src": "cd-export"
    },
    "690": {
        "cd": "2024-12-01",
        "date": "2024-12-01",
        "file": "python学习材料690.pdf",
        "mmdd": "1201",
        "src": "cd-exact"
    },
    "691": {
        "cd": "2024-12-05",
        "date": "2024-12-05",
        "file": "python学习材料691.pdf",
        "mmdd": "1205",
        "src": "cd-exact"
    },
    "692": {
        "cd": "2024-12-07",
        "date": "2024-12-07",
        "file": "python学习材料692.pdf",
        "mmdd": "1207",
        "src": "cd-exact"
    },
    "693": {
        "cd": "2024-12-11",
        "date": "2024-12-11",
        "file": "python学习材料693.pdf",
        "mmdd": "1211",
        "src": "cd-exact"
    },
    "694": {
        "cd": "2024-12-13",
        "date": "2024-12-13",
        "file": "python学习材料694.pdf",
        "mmdd": "1213",
        "src": "cd-exact"
    },
    "695": {
        "cd": "2024-12-15",
        "date": "2024-12-15",
        "file": "python学习材料695.pdf",
        "mmdd": "1215",
        "src": "cd-exact"
    },
    "696": {
        "cd": "2024-12-19",
        "date": "2024-12-19",
        "file": "python学习材料696.pdf",
        "mmdd": "1219",
        "src": "cd-exact"
    },
    "697": {
        "cd": "2024-12-21",
        "date": "2024-12-21",
        "file": "python学习材料697.pdf",
        "mmdd": "1221",
        "src": "cd-exact"
    },
    "698": {
        "cd": "2024-12-25",
        "date": "2024-12-25",
        "file": "python学习材料698.pdf",
        "mmdd": "1225",
        "src": "cd-exact"
    },
    "699": {
        "cd": "2024-12-27",
        "date": "2024-12-27",
        "file": "python学习材料699.pdf",
        "mmdd": "1227",
        "src": "cd-exact"
    },
    "7": {
        "cd": "2024-05-23",
        "date": "2018-12-02",
        "file": "python学习材料07.pdf",
        "mmdd": "1202",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "70": {
        "cd": "2019-11-29",
        "date": "2019-11-29",
        "file": "Python学习材料70.pdf",
        "mmdd": "1129",
        "src": "cd-export"
    },
    "700": {
        "cd": "2024-12-29",
        "date": "2024-12-29",
        "file": "python学习材料700.pdf",
        "mmdd": "1229",
        "src": "cd-exact"
    },
    "701": {
        "cd": "2025-01-04",
        "date": "2025-01-04",
        "file": "python学习材料701.pdf",
        "mmdd": "0104",
        "src": "cd-exact"
    },
    "702": {
        "cd": "2025-01-08",
        "date": "2025-01-08",
        "file": "python学习材料702.pdf",
        "mmdd": "0108",
        "src": "cd-exact"
    },
    "703": {
        "cd": "2025-01-10",
        "date": "2025-01-10",
        "file": "python学习材料703.pdf",
        "mmdd": "0110",
        "src": "cd-exact"
    },
    "704": {
        "cd": "2025-01-12",
        "date": "2025-01-12",
        "file": "python学习材料704.pdf",
        "mmdd": "0112",
        "src": "cd-exact"
    },
    "705": {
        "cd": "2025-01-16",
        "date": "2025-01-16",
        "file": "python学习材料705.pdf",
        "mmdd": "0116",
        "src": "cd-exact"
    },
    "706": {
        "cd": "2025-01-18",
        "date": "2025-01-18",
        "file": "python学习材料706.pdf",
        "mmdd": "0118",
        "src": "cd-exact"
    },
    "707": {
        "cd": "2025-01-22",
        "date": "2025-01-22",
        "file": "python学习材料707.pdf",
        "mmdd": "0122",
        "src": "cd-exact"
    },
    "708": {
        "cd": "2025-01-24",
        "date": "2025-01-24",
        "file": "python学习材料708.pdf",
        "mmdd": "0124",
        "src": "cd-exact"
    },
    "709": {
        "cd": "2025-01-26",
        "date": "2025-01-26",
        "file": "python学习材料709.pdf",
        "mmdd": "0126",
        "src": "cd-exact"
    },
    "71": {
        "cd": "2019-11-30",
        "date": "2019-11-30",
        "file": "Python学习材料71.pdf",
        "mmdd": "1130",
        "src": "cd-export"
    },
    "710": {
        "cd": "2025-01-30",
        "date": "2025-01-30",
        "file": "python学习材料710.pdf",
        "mmdd": "0130",
        "src": "cd-exact"
    },
    "711": {
        "cd": "2025-02-03",
        "date": "2025-02-03",
        "file": "python学习材料711.pdf",
        "mmdd": "0203",
        "src": "cd-exact"
    },
    "712": {
        "cd": "2025-02-06",
        "date": "2025-02-06",
        "file": "python学习材料712.pdf",
        "mmdd": "0206",
        "src": "cd-exact"
    },
    "713": {
        "cd": "2025-02-08",
        "date": "2025-02-08",
        "file": "python学习材料713.pdf",
        "mmdd": "0208",
        "src": "cd-exact"
    },
    "714": {
        "cd": "2025-02-12",
        "date": "2025-02-12",
        "file": "python学习材料714.pdf",
        "mmdd": "0212",
        "src": "cd-exact"
    },
    "715": {
        "cd": "2025-02-14",
        "date": "2025-02-14",
        "file": "python学习材料715.pdf",
        "mmdd": "0214",
        "src": "cd-exact"
    },
    "716": {
        "cd": "2025-02-16",
        "date": "2025-02-16",
        "file": "python学习材料716.pdf",
        "mmdd": "0216",
        "src": "cd-exact"
    },
    "717": {
        "cd": "2025-02-20",
        "date": "2025-02-20",
        "file": "python学习材料717.pdf",
        "mmdd": "0220",
        "src": "cd-exact"
    },
    "718": {
        "cd": "2025-02-22",
        "date": "2025-02-22",
        "file": "python学习材料718.pdf",
        "mmdd": "0222",
        "src": "cd-exact"
    },
    "719": {
        "cd": "2025-02-26",
        "date": "2025-02-26",
        "file": "python学习材料719.pdf",
        "mmdd": "0226",
        "src": "cd-exact"
    },
    "72": {
        "cd": "2019-12-02",
        "date": "2019-12-02",
        "file": "Python学习材料72.pdf",
        "mmdd": "1202",
        "src": "cd-export"
    },
    "720": {
        "cd": "2025-02-28",
        "date": "2025-02-28",
        "file": "python学习材料720.pdf",
        "mmdd": "0228",
        "src": "cd-exact"
    },
    "721": {
        "cd": "2025-03-02",
        "date": "2025-03-02",
        "file": "python学习材料721.pdf",
        "mmdd": "0302",
        "src": "cd-exact"
    },
    "722": {
        "cd": "2025-03-06",
        "date": "2025-03-06",
        "file": "python学习材料722.pdf",
        "mmdd": "0306",
        "src": "cd-exact"
    },
    "723": {
        "cd": "2025-03-08",
        "date": "2025-03-08",
        "file": "python学习材料723.pdf",
        "mmdd": "0308",
        "src": "cd-exact"
    },
    "724": {
        "cd": "2025-03-12",
        "date": "2025-03-12",
        "file": "python学习材料724.pdf",
        "mmdd": "0312",
        "src": "cd-exact"
    },
    "725": {
        "cd": "2025-03-14",
        "date": "2025-03-14",
        "file": "python学习材料725.pdf",
        "mmdd": "0314",
        "src": "cd-exact"
    },
    "726": {
        "cd": "2025-03-16",
        "date": "2025-03-16",
        "file": "python学习材料726.pdf",
        "mmdd": "0316",
        "src": "cd-exact"
    },
    "727": {
        "cd": "2025-03-20",
        "date": "2025-03-20",
        "file": "python学习材料727.pdf",
        "mmdd": "0320",
        "src": "cd-exact"
    },
    "728": {
        "cd": "2025-03-22",
        "date": "2025-03-22",
        "file": "python学习材料728.pdf",
        "mmdd": "0322",
        "src": "cd-exact"
    },
    "729": {
        "cd": "2025-03-26",
        "date": "2025-03-26",
        "file": "python学习材料729.pdf",
        "mmdd": "0326",
        "src": "cd-exact"
    },
    "73": {
        "cd": "2019-12-03",
        "date": "2019-12-03",
        "file": "Python学习材料73.pdf",
        "mmdd": "1203",
        "src": "cd-export"
    },
    "730": {
        "cd": "2025-03-28",
        "date": "2025-03-28",
        "file": "python学习材料730.pdf",
        "mmdd": "0328",
        "src": "cd-exact"
    },
    "731": {
        "cd": "2025-03-30",
        "date": "2025-03-30",
        "file": "python学习材料731.pdf",
        "mmdd": "0330",
        "src": "cd-exact"
    },
    "732": {
        "cd": "2025-04-03",
        "date": "2025-04-03",
        "file": "python学习材料732.pdf",
        "mmdd": "0403",
        "src": "cd-exact"
    },
    "733": {
        "cd": "2025-04-05",
        "date": "2025-04-05",
        "file": "python学习材料733.pdf",
        "mmdd": "0405",
        "src": "cd-exact"
    },
    "734": {
        "cd": "2025-04-10",
        "date": "2025-04-10",
        "file": "python学习材料734.pdf",
        "mmdd": "0410",
        "src": "cd-exact"
    },
    "735": {
        "cd": "2025-04-12",
        "date": "2025-04-12",
        "file": "python学习材料735.pdf",
        "mmdd": "0412",
        "src": "cd-exact"
    },
    "736": {
        "cd": "2025-04-16",
        "date": "2025-04-16",
        "file": "python学习材料736.pdf",
        "mmdd": "0416",
        "src": "cd-exact"
    },
    "737": {
        "cd": "2025-04-18",
        "date": "2025-04-18",
        "file": "python学习材料737.pdf",
        "mmdd": "0418",
        "src": "cd-exact"
    },
    "738": {
        "cd": "2025-04-20",
        "date": "2025-04-20",
        "file": "python学习材料738.pdf",
        "mmdd": "0420",
        "src": "cd-exact"
    },
    "739": {
        "cd": "2025-04-24",
        "date": "2025-04-24",
        "file": "python学习材料739.pdf",
        "mmdd": "0424",
        "src": "cd-exact"
    },
    "74": {
        "cd": "2019-12-04",
        "date": "2019-12-04",
        "file": "Python学习材料74.pdf",
        "mmdd": "1204",
        "src": "cd-export"
    },
    "740": {
        "cd": "2025-04-26",
        "date": "2025-04-26",
        "file": "python学习材料740.pdf",
        "mmdd": "0426",
        "src": "cd-exact"
    },
    "741": {
        "cd": "2025-04-30",
        "date": "2025-04-30",
        "file": "python学习材料741.pdf",
        "mmdd": "0430",
        "src": "cd-exact"
    },
    "742": {
        "cd": "2025-05-07",
        "date": "2025-05-07",
        "file": "python学习材料742.pdf",
        "mmdd": "0507",
        "src": "cd-exact"
    },
    "743": {
        "cd": "2025-05-09",
        "date": "2025-05-09",
        "file": "python学习材料743.pdf",
        "mmdd": "0509",
        "src": "cd-exact"
    },
    "744": {
        "cd": "2025-05-11",
        "date": "2025-05-11",
        "file": "python学习材料744.pdf",
        "mmdd": "0511",
        "src": "cd-exact"
    },
    "745": {
        "cd": "2025-05-15",
        "date": "2025-05-15",
        "file": "python学习材料745.pdf",
        "mmdd": "0515",
        "src": "cd-exact"
    },
    "746": {
        "cd": "2025-05-17",
        "date": "2025-05-17",
        "file": "python学习材料746.pdf",
        "mmdd": "0517",
        "src": "cd-exact"
    },
    "747": {
        "cd": "2025-05-21",
        "date": "2025-05-21",
        "file": "python学习材料747.pdf",
        "mmdd": "0521",
        "src": "cd-exact"
    },
    "748": {
        "cd": "2025-05-23",
        "date": "2025-05-23",
        "file": "python学习材料748.pdf",
        "mmdd": "0523",
        "src": "cd-exact"
    },
    "749": {
        "cd": "2025-05-25",
        "date": "2025-05-25",
        "file": "python学习材料749.pdf",
        "mmdd": "0525",
        "src": "cd-exact"
    },
    "75": {
        "cd": "2019-12-05",
        "date": "2019-12-05",
        "file": "Python学习材料75.pdf",
        "mmdd": "1205",
        "src": "cd-export"
    },
    "750": {
        "cd": "2025-05-30",
        "date": "2025-05-30",
        "file": "python学习材料750.pdf",
        "mmdd": "0530",
        "src": "cd-exact"
    },
    "751": {
        "cd": "2025-06-05",
        "date": "2025-06-05",
        "file": "python学习材料751.pdf",
        "mmdd": "0605",
        "src": "cd-exact"
    },
    "752": {
        "cd": "2025-06-07",
        "date": "2025-06-07",
        "file": "python学习材料752.pdf",
        "mmdd": "0607",
        "src": "cd-exact"
    },
    "753": {
        "cd": "2025-06-11",
        "date": "2025-06-11",
        "file": "python学习材料753.pdf",
        "mmdd": "0611",
        "src": "cd-exact"
    },
    "754": {
        "cd": "2025-06-13",
        "date": "2025-06-13",
        "file": "python学习材料754.pdf",
        "mmdd": "0613",
        "src": "cd-exact"
    },
    "755": {
        "cd": "2025-06-15",
        "date": "2025-06-15",
        "file": "python学习材料755.pdf",
        "mmdd": "0615",
        "src": "cd-exact"
    },
    "756": {
        "cd": "2025-06-19",
        "date": "2025-06-19",
        "file": "python学习材料756.pdf",
        "mmdd": "0619",
        "src": "cd-exact"
    },
    "757": {
        "cd": "2025-06-21",
        "date": "2025-06-21",
        "file": "python学习材料757.pdf",
        "mmdd": "0621",
        "src": "cd-exact"
    },
    "758": {
        "cd": "2025-06-25",
        "date": "2025-06-25",
        "file": "python学习材料758.pdf",
        "mmdd": "0625",
        "src": "cd-exact"
    },
    "759": {
        "cd": "2025-06-27",
        "date": "2025-06-27",
        "file": "python学习材料759.pdf",
        "mmdd": "0627",
        "src": "cd-exact"
    },
    "76": {
        "cd": "2019-12-06",
        "date": "2019-12-06",
        "file": "Python学习材料76.pdf",
        "mmdd": "1206",
        "src": "cd-export"
    },
    "760": {
        "cd": "2025-06-29",
        "date": "2025-06-29",
        "file": "python学习材料760.pdf",
        "mmdd": "0629",
        "src": "cd-exact"
    },
    "761": {
        "cd": "2025-07-03",
        "date": "2025-07-03",
        "file": "python学习材料761.pdf",
        "mmdd": "0703",
        "src": "cd-exact"
    },
    "762": {
        "cd": "2025-07-05",
        "date": "2025-07-05",
        "file": "python学习材料762.pdf",
        "mmdd": "0705",
        "src": "cd-exact"
    },
    "763": {
        "cd": "2025-07-09",
        "date": "2025-07-09",
        "file": "python学习材料763.pdf",
        "mmdd": "0709",
        "src": "cd-exact"
    },
    "764": {
        "cd": "2025-07-11",
        "date": "2025-07-11",
        "file": "python学习材料764.pdf",
        "mmdd": "0711",
        "src": "cd-exact"
    },
    "765": {
        "cd": "2025-07-13",
        "date": "2025-07-13",
        "file": "python学习材料765.pdf",
        "mmdd": "0713",
        "src": "cd-exact"
    },
    "766": {
        "cd": "2025-07-17",
        "date": "2025-07-17",
        "file": "python学习材料766.pdf",
        "mmdd": "0717",
        "src": "cd-exact"
    },
    "767": {
        "cd": "2025-07-19",
        "date": "2025-07-19",
        "file": "python学习材料767.pdf",
        "mmdd": "0719",
        "src": "cd-exact"
    },
    "768": {
        "cd": "2025-07-23",
        "date": "2025-07-23",
        "file": "python学习材料768.pdf",
        "mmdd": "0723",
        "src": "cd-exact"
    },
    "769": {
        "cd": "2025-07-25",
        "date": "2025-07-25",
        "file": "python学习材料769.pdf",
        "mmdd": "0725",
        "src": "cd-exact"
    },
    "77": {
        "cd": "2019-12-08",
        "date": "2019-12-08",
        "file": "Python学习材料77.pdf",
        "mmdd": "1208",
        "src": "cd-export"
    },
    "770": {
        "cd": "2025-07-27",
        "date": "2025-07-27",
        "file": "python学习材料770.pdf",
        "mmdd": "0727",
        "src": "cd-exact"
    },
    "771": {
        "cd": "2025-07-31",
        "date": "2025-07-31",
        "file": "python学习材料771.pdf",
        "mmdd": "0731",
        "src": "cd-exact"
    },
    "772": {
        "cd": "2025-08-02",
        "date": "2025-08-02",
        "file": "python学习材料772.pdf",
        "mmdd": "0802",
        "src": "cd-exact"
    },
    "773": {
        "cd": "2025-08-06",
        "date": "2025-08-06",
        "file": "python学习材料773.pdf",
        "mmdd": "0806",
        "src": "cd-exact"
    },
    "774": {
        "cd": "2025-08-08",
        "date": "2025-08-08",
        "file": "python学习材料774.pdf",
        "mmdd": "0808",
        "src": "cd-exact"
    },
    "775": {
        "cd": "2025-08-10",
        "date": "2025-08-10",
        "file": "python学习材料775.pdf",
        "mmdd": "0810",
        "src": "cd-exact"
    },
    "776": {
        "cd": "2025-08-14",
        "date": "2025-08-14",
        "file": "python学习材料776.pdf",
        "mmdd": "0814",
        "src": "cd-exact"
    },
    "777": {
        "cd": "2025-08-16",
        "date": "2025-08-16",
        "file": "python学习材料777.pdf",
        "mmdd": "0816",
        "src": "cd-exact"
    },
    "778": {
        "cd": "2025-08-20",
        "date": "2025-08-20",
        "file": "python学习材料778.pdf",
        "mmdd": "0820",
        "src": "cd-exact"
    },
    "779": {
        "cd": "2025-08-22",
        "date": "2025-08-22",
        "file": "python学习材料779.pdf",
        "mmdd": "0822",
        "src": "cd-exact"
    },
    "78": {
        "cd": "2019-12-10",
        "date": "2019-12-10",
        "file": "Python学习材料78.pdf",
        "mmdd": "1210",
        "src": "cd-export"
    },
    "780": {
        "cd": "2025-08-24",
        "date": "2025-08-24",
        "file": "python学习材料780.pdf",
        "mmdd": "0824",
        "src": "cd-exact"
    },
    "781": {
        "cd": "2025-08-28",
        "date": "2025-08-28",
        "file": "python学习材料781.pdf",
        "mmdd": "0828",
        "src": "cd-exact"
    },
    "782": {
        "cd": "2025-08-30",
        "date": "2025-08-30",
        "file": "python学习材料782.pdf",
        "mmdd": "0830",
        "src": "cd-exact"
    },
    "783": {
        "cd": "2025-09-03",
        "date": "2025-09-03",
        "file": "python学习材料783.pdf",
        "mmdd": "0903",
        "src": "cd-exact"
    },
    "784": {
        "cd": "2025-09-05",
        "date": "2025-09-05",
        "file": "python学习材料784.pdf",
        "mmdd": "0905",
        "src": "cd-exact"
    },
    "785": {
        "cd": "2025-09-07",
        "date": "2025-09-07",
        "file": "python学习材料785.pdf",
        "mmdd": "0907",
        "src": "cd-exact"
    },
    "786": {
        "cd": "2025-09-11",
        "date": "2025-09-11",
        "file": "python学习材料786.pdf",
        "mmdd": "0911",
        "src": "cd-exact"
    },
    "787": {
        "cd": "2025-09-13",
        "date": "2025-09-13",
        "file": "python学习材料787.pdf",
        "mmdd": "0913",
        "src": "cd-exact"
    },
    "788": {
        "cd": "2025-09-17",
        "date": "2025-09-17",
        "file": "python学习材料788.pdf",
        "mmdd": "0917",
        "src": "cd-exact"
    },
    "789": {
        "cd": "2025-09-19",
        "date": "2025-09-19",
        "file": "python学习材料789.pdf",
        "mmdd": "0919",
        "src": "cd-exact"
    },
    "79": {
        "cd": "2019-12-12",
        "date": "2019-12-12",
        "file": "Python学习材料79.pdf",
        "mmdd": "1212",
        "src": "cd-export"
    },
    "790": {
        "cd": "2025-09-21",
        "date": "2025-09-21",
        "file": "python学习材料790.pdf",
        "mmdd": "0921",
        "src": "cd-exact"
    },
    "791": {
        "cd": "2025-09-25",
        "date": "2025-09-25",
        "file": "python学习材料791.pdf",
        "mmdd": "0925",
        "src": "cd-exact"
    },
    "792": {
        "cd": "2025-09-27",
        "date": "2025-09-27",
        "file": "python学习材料792.pdf",
        "mmdd": "0927",
        "src": "cd-exact"
    },
    "793": {
        "cd": "2025-10-04",
        "date": "2025-10-04",
        "file": "python学习材料793.pdf",
        "mmdd": "1004",
        "src": "cd-exact"
    },
    "794": {
        "cd": "2025-10-08",
        "date": "2025-10-08",
        "file": "python学习材料794.pdf",
        "mmdd": "1008",
        "src": "cd-exact"
    },
    "795": {
        "cd": "2025-10-12",
        "date": "2025-10-12",
        "file": "python学习材料795.pdf",
        "mmdd": "1012",
        "src": "cd-exact"
    },
    "796": {
        "cd": "2025-10-14",
        "date": "2025-10-14",
        "file": "python学习材料796.pdf",
        "mmdd": "1014",
        "src": "cd-exact"
    },
    "797": {
        "cd": "2025-10-16",
        "date": "2025-10-16",
        "file": "python学习材料797.pdf",
        "mmdd": "1016",
        "src": "cd-exact"
    },
    "798": {
        "cd": "2025-10-20",
        "date": "2025-10-20",
        "file": "python学习材料798.pdf",
        "mmdd": "1020",
        "src": "cd-exact"
    },
    "799": {
        "cd": "2025-10-22",
        "date": "2025-10-22",
        "file": "python学习材料799.pdf",
        "mmdd": "1022",
        "src": "cd-exact"
    },
    "8": {
        "cd": "2024-05-23",
        "date": "2018-12-03",
        "file": "python学习材料08.pdf",
        "mmdd": "1203",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "80": {
        "cd": "2019-12-17",
        "date": "2019-12-17",
        "file": "Python学习材料80.pdf",
        "mmdd": "1217",
        "src": "cd-export"
    },
    "800": {
        "cd": "2025-10-24",
        "date": "2025-10-24",
        "file": "python学习材料800.pdf",
        "mmdd": "1024",
        "src": "cd-exact"
    },
    "801": {
        "cd": "2025-10-28",
        "date": "2025-10-28",
        "file": "python学习材料801.pdf",
        "mmdd": "1028",
        "src": "cd-exact"
    },
    "802": {
        "cd": "2025-10-30",
        "date": "2025-10-30",
        "file": "python学习材料802.pdf",
        "mmdd": "1030",
        "src": "cd-exact"
    },
    "803": {
        "cd": "2025-11-03",
        "date": "2025-11-03",
        "file": "python学习材料803.pdf",
        "mmdd": "1103",
        "src": "cd-exact"
    },
    "804": {
        "cd": "2025-11-05",
        "date": "2025-11-05",
        "file": "python学习材料804.pdf",
        "mmdd": "1105",
        "src": "cd-exact"
    },
    "805": {
        "cd": "2025-11-07",
        "date": "2025-11-07",
        "file": "python学习材料805.pdf",
        "mmdd": "1107",
        "src": "cd-exact"
    },
    "806": {
        "cd": "2025-11-09",
        "date": "2025-11-09",
        "file": "python学习材料806.pdf",
        "mmdd": "1109",
        "src": "cd-exact"
    },
    "807": {
        "cd": "2025-11-13",
        "date": "2025-11-13",
        "file": "python学习材料807.pdf",
        "mmdd": "1113",
        "src": "cd-exact"
    },
    "808": {
        "cd": "2025-11-15",
        "date": "2025-11-15",
        "file": "python学习材料808.pdf",
        "mmdd": "1115",
        "src": "cd-exact"
    },
    "809": {
        "cd": "2025-11-19",
        "date": "2025-11-19",
        "file": "python学习材料809.pdf",
        "mmdd": "1119",
        "src": "cd-exact"
    },
    "81": {
        "cd": "2019-12-19",
        "date": "2019-12-19",
        "file": "Python学习材料81.pdf",
        "mmdd": "1219",
        "src": "cd-export"
    },
    "810": {
        "cd": "2025-11-21",
        "date": "2025-11-21",
        "file": "python学习材料810.pdf",
        "mmdd": "1121",
        "src": "cd-exact"
    },
    "811": {
        "cd": "2025-11-23",
        "date": "2025-11-23",
        "file": "python学习材料811.pdf",
        "mmdd": "1123",
        "src": "cd-exact"
    },
    "812": {
        "cd": "2025-11-27",
        "date": "2025-11-27",
        "file": "python学习材料812.pdf",
        "mmdd": "1127",
        "src": "cd-exact"
    },
    "813": {
        "cd": "2025-11-29",
        "date": "2025-11-29",
        "file": "python学习材料813.pdf",
        "mmdd": "1129",
        "src": "cd-exact"
    },
    "814": {
        "cd": "2025-12-03",
        "date": "2025-12-03",
        "file": "python学习材料814.pdf",
        "mmdd": "1203",
        "src": "cd-exact"
    },
    "815": {
        "cd": "2025-12-05",
        "date": "2025-12-05",
        "file": "python学习材料815.pdf",
        "mmdd": "1205",
        "src": "cd-exact"
    },
    "816": {
        "cd": "2025-12-07",
        "date": "2025-12-07",
        "file": "python学习材料816.pdf",
        "mmdd": "1207",
        "src": "cd-exact"
    },
    "817": {
        "cd": "2025-12-09",
        "date": "2025-12-09",
        "file": "python学习材料817.pdf",
        "mmdd": "1209",
        "src": "cd-exact"
    },
    "818": {
        "cd": "2025-12-11",
        "date": "2025-12-11",
        "file": "python学习材料818.pdf",
        "mmdd": "1211",
        "src": "cd-exact"
    },
    "819": {
        "cd": "2025-12-13",
        "date": "2025-12-13",
        "file": "python学习材料819.pdf",
        "mmdd": "1213",
        "src": "cd-exact"
    },
    "82": {
        "cd": "2019-12-21",
        "date": "2019-12-21",
        "file": "Python学习材料82.pdf",
        "mmdd": "1221",
        "src": "cd-export"
    },
    "820": {
        "cd": "2025-12-17",
        "date": "2025-12-17",
        "file": "python学习材料820.pdf",
        "mmdd": "1217",
        "src": "cd-exact"
    },
    "821": {
        "cd": "2025-12-19",
        "date": "2025-12-19",
        "file": "python学习材料821.pdf",
        "mmdd": "1219",
        "src": "cd-exact"
    },
    "822": {
        "cd": "2025-12-21",
        "date": "2025-12-21",
        "file": "python学习材料822.pdf",
        "mmdd": "1221",
        "src": "cd-exact"
    },
    "823": {
        "cd": "2025-12-25",
        "date": "2025-12-25",
        "file": "python学习材料823.pdf",
        "mmdd": "1225",
        "src": "cd-exact"
    },
    "824": {
        "cd": "2025-12-27",
        "date": "2025-12-27",
        "file": "python学习材料824.pdf",
        "mmdd": "1227",
        "src": "cd-exact"
    },
    "825": {
        "cd": "2026-01-02",
        "date": "2026-01-02",
        "file": "python学习材料825.pdf",
        "mmdd": "0102",
        "src": "cd-exact"
    },
    "826": {
        "cd": "2026-01-05",
        "date": "2026-01-05",
        "file": "python学习材料826.pdf",
        "mmdd": "0105",
        "src": "cd-exact"
    },
    "827": {
        "cd": "2026-01-09",
        "date": "2026-01-09",
        "file": "python学习材料827.pdf",
        "mmdd": "0109",
        "src": "cd-exact"
    },
    "828": {
        "cd": "2026-01-11",
        "date": "2026-01-11",
        "file": "python学习材料828.pdf",
        "mmdd": "0111",
        "src": "cd-exact"
    },
    "829": {
        "cd": "2026-01-15",
        "date": "2026-01-15",
        "file": "python学习材料829.pdf",
        "mmdd": "0115",
        "src": "cd-exact"
    },
    "83": {
        "cd": "2019-12-22",
        "date": "2019-12-22",
        "file": "Python学习材料83.pdf",
        "mmdd": "1222",
        "src": "cd-export"
    },
    "830": {
        "cd": "2026-01-17",
        "date": "2026-01-17",
        "file": "python学习材料830.pdf",
        "mmdd": "0117",
        "src": "cd-exact"
    },
    "831": {
        "cd": "2026-01-21",
        "date": "2026-01-21",
        "file": "python学习材料831.pdf",
        "mmdd": "0121",
        "src": "cd-exact"
    },
    "832": {
        "cd": "2026-01-23",
        "date": "2026-01-23",
        "file": "python学习材料832.pdf",
        "mmdd": "0123",
        "src": "cd-exact"
    },
    "833": {
        "cd": "2026-01-25",
        "date": "2026-01-25",
        "file": "python学习材料833.pdf",
        "mmdd": "0125",
        "src": "cd-exact"
    },
    "834": {
        "cd": "2026-01-29",
        "date": "2026-01-29",
        "file": "python学习材料834.pdf",
        "mmdd": "0129",
        "src": "cd-exact"
    },
    "835": {
        "cd": "2026-01-31",
        "date": "2026-01-31",
        "file": "python学习材料835.pdf",
        "mmdd": "0131",
        "src": "cd-exact"
    },
    "836": {
        "cd": "2026-02-04",
        "date": "2026-02-04",
        "file": "python学习材料836.pdf",
        "mmdd": "0204",
        "src": "cd-exact"
    },
    "837": {
        "cd": "2026-02-06",
        "date": "2026-02-06",
        "file": "python学习材料837.pdf",
        "mmdd": "0206",
        "src": "cd-exact"
    },
    "838": {
        "cd": "2026-02-08",
        "date": "2026-02-08",
        "file": "python学习材料838.pdf",
        "mmdd": "0208",
        "src": "cd-exact"
    },
    "839": {
        "cd": "2026-02-12",
        "date": "2026-02-12",
        "file": "python学习材料839.pdf",
        "mmdd": "0212",
        "src": "cd-exact"
    },
    "84": {
        "cd": "2019-12-24",
        "date": "2019-12-24",
        "file": "Python学习材料84.pdf",
        "mmdd": "1224",
        "src": "cd-export"
    },
    "840": {
        "cd": "2026-02-15",
        "date": "2026-02-15",
        "file": "python学习材料840.pdf",
        "mmdd": "0215",
        "src": "cd-exact"
    },
    "841": {
        "cd": "2026-02-23",
        "date": "2026-02-23",
        "file": "python学习材料841.pdf",
        "mmdd": "0223",
        "src": "cd-exact"
    },
    "842": {
        "cd": "2026-02-25",
        "date": "2026-02-25",
        "file": "python学习材料842.pdf",
        "mmdd": "0225",
        "src": "cd-exact"
    },
    "843": {
        "cd": "2026-03-01",
        "date": "2026-03-01",
        "file": "python学习材料843.pdf",
        "mmdd": "0301",
        "src": "cd-exact"
    },
    "844": {
        "cd": "2026-03-03",
        "date": "2026-03-03",
        "file": "python学习材料844.pdf",
        "mmdd": "0303",
        "src": "cd-exact"
    },
    "845": {
        "cd": "2026-03-07",
        "date": "2026-03-07",
        "file": "python学习材料845.pdf",
        "mmdd": "0307",
        "src": "cd-exact"
    },
    "846": {
        "cd": "2026-03-09",
        "date": "2026-03-09",
        "file": "python学习材料846.pdf",
        "mmdd": "0309",
        "src": "cd-exact"
    },
    "847": {
        "cd": "2026-03-13",
        "date": "2026-03-13",
        "file": "python学习材料847.pdf",
        "mmdd": "0313",
        "src": "cd-exact"
    },
    "848": {
        "cd": "2026-03-15",
        "date": "2026-03-15",
        "file": "python学习材料848.pdf",
        "mmdd": "0315",
        "src": "cd-exact"
    },
    "849": {
        "cd": "2026-03-19",
        "date": "2026-03-19",
        "file": "python学习材料849.pdf",
        "mmdd": "0319",
        "src": "cd-exact"
    },
    "85": {
        "cd": "2019-12-26",
        "date": "2019-12-26",
        "file": "Python学习材料85.pdf",
        "mmdd": "1226",
        "src": "cd-export"
    },
    "850": {
        "cd": "2026-03-21",
        "date": "2026-03-21",
        "file": "python学习材料850.pdf",
        "mmdd": "0321",
        "src": "cd-exact"
    },
    "851": {
        "cd": "2026-03-25",
        "date": "2026-03-25",
        "file": "python学习材料851.pdf",
        "mmdd": "0325",
        "src": "cd-exact"
    },
    "852": {
        "cd": "2026-03-27",
        "date": "2026-03-27",
        "file": "python学习材料852.pdf",
        "mmdd": "0327",
        "src": "cd-exact"
    },
    "853": {
        "cd": "2026-03-29",
        "date": "2026-03-29",
        "file": "python学习材料853.pdf",
        "mmdd": "0329",
        "src": "cd-exact"
    },
    "854": {
        "cd": "2026-04-02",
        "date": "2026-04-02",
        "file": "python学习材料854.pdf",
        "mmdd": "0402",
        "src": "cd-exact"
    },
    "855": {
        "cd": "2026-04-04",
        "date": "2026-04-04",
        "file": "python学习材料855.pdf",
        "mmdd": "0404",
        "src": "cd-exact"
    },
    "856": {
        "cd": "2026-04-06",
        "date": "2026-04-06",
        "file": "python学习材料856.pdf",
        "mmdd": "0406",
        "src": "cd-exact"
    },
    "857": {
        "cd": "2026-04-10",
        "date": "2026-04-10",
        "file": "python学习材料857.pdf",
        "mmdd": "0410",
        "src": "cd-exact"
    },
    "858": {
        "cd": "2026-04-12",
        "date": "2026-04-12",
        "file": "python学习材料858.pdf",
        "mmdd": "0412",
        "src": "cd-exact"
    },
    "859": {
        "cd": "2026-04-16",
        "date": "2026-04-16",
        "file": "python学习材料859.pdf",
        "mmdd": "0416",
        "src": "cd-exact"
    },
    "86": {
        "cd": "2019-12-28",
        "date": "2019-12-28",
        "file": "Python学习材料86.pdf",
        "mmdd": "1228",
        "src": "cd-export"
    },
    "860": {
        "cd": "2026-04-18",
        "date": "2026-04-18",
        "file": "python学习材料860.pdf",
        "mmdd": "0418",
        "src": "cd-exact"
    },
    "861": {
        "cd": "2026-04-22",
        "date": "2026-04-22",
        "file": "python学习材料861.pdf",
        "mmdd": "0422",
        "src": "cd-exact"
    },
    "862": {
        "cd": "2026-04-24",
        "date": "2026-04-24",
        "file": "python学习材料862.pdf",
        "mmdd": "0424",
        "src": "cd-exact"
    },
    "863": {
        "cd": "2026-04-26",
        "date": "2026-04-26",
        "file": "python学习材料863.pdf",
        "mmdd": "0426",
        "src": "cd-exact"
    },
    "864": {
        "cd": "2026-04-30",
        "date": "2026-04-30",
        "file": "python学习材料864.pdf",
        "mmdd": "0430",
        "src": "cd-exact"
    },
    "865": {
        "cd": "2026-05-04",
        "date": "2026-05-05",
        "file": "python学习材料865.pdf",
        "mmdd": "0505",
        "src": "cd-near"
    },
    "866": {
        "cd": "2026-05-07",
        "date": "2026-05-07",
        "file": "python学习材料866.pdf",
        "mmdd": "0507",
        "src": "cd-exact"
    },
    "867": {
        "cd": "2026-05-09",
        "date": "2026-05-09",
        "file": "python学习材料867.pdf",
        "mmdd": "0509",
        "src": "cd-exact"
    },
    "868": {
        "cd": "2026-05-13",
        "date": "2026-05-13",
        "file": "python学习材料868.pdf",
        "mmdd": "0513",
        "src": "cd-exact"
    },
    "869": {
        "cd": "2026-05-15",
        "date": "2026-05-15",
        "file": "python学习材料869.pdf",
        "mmdd": "0515",
        "src": "cd-exact"
    },
    "87": {
        "cd": "2019-12-30",
        "date": "2019-12-30",
        "file": "Python学习材料87.pdf",
        "mmdd": "1230",
        "src": "cd-export"
    },
    "870": {
        "cd": "2026-05-17",
        "date": "2026-05-17",
        "file": "python学习材料870.pdf",
        "mmdd": "0517",
        "src": "cd-exact"
    },
    "871": {
        "cd": "2026-05-21",
        "date": "2026-05-21",
        "file": "python学习材料871.pdf",
        "mmdd": "0521",
        "src": "cd-exact"
    },
    "872": {
        "cd": "2026-05-23",
        "date": "2026-05-23",
        "file": "python学习材料872.pdf",
        "mmdd": "0523",
        "src": "cd-exact"
    },
    "873": {
        "cd": "2026-05-27",
        "date": "2026-05-27",
        "file": "python学习材料873.pdf",
        "mmdd": "0527",
        "src": "cd-exact"
    },
    "874": {
        "cd": "2026-05-29",
        "date": "2026-05-29",
        "file": "python学习材料874.pdf",
        "mmdd": "0529",
        "src": "cd-exact"
    },
    "875": {
        "cd": "2026-05-31",
        "date": "2026-05-31",
        "file": "python学习材料875.pdf",
        "mmdd": "0531",
        "src": "cd-exact"
    },
    "876": {
        "cd": "2026-06-04",
        "date": "2026-06-04",
        "file": "python学习材料876.pdf",
        "mmdd": "0604",
        "src": "cd-exact"
    },
    "877": {
        "cd": "2026-06-06",
        "date": "2026-06-06",
        "file": "python学习材料877.pdf",
        "mmdd": "0606",
        "src": "cd-exact"
    },
    "878": {
        "cd": "2026-06-10",
        "date": "2026-06-10",
        "file": "python学习材料878.pdf",
        "mmdd": "0610",
        "src": "cd-exact"
    },
    "879": {
        "cd": "2026-06-12",
        "date": "2026-06-12",
        "file": "python学习材料879.pdf",
        "mmdd": "0612",
        "src": "cd-exact"
    },
    "88": {
        "cd": "2020-01-01",
        "date": "2020-01-01",
        "file": "Python学习材料88.pdf",
        "mmdd": "0101",
        "src": "cd-export"
    },
    "880": {
        "cd": "2026-06-14",
        "date": "2026-06-14",
        "file": "python学习材料880.pdf",
        "mmdd": "0614",
        "src": "cd-exact"
    },
    "881": {
        "cd": "2026-06-18",
        "date": "2026-06-18",
        "file": "python学习材料881.pdf",
        "mmdd": "0618",
        "src": "cd-exact"
    },
    "882": {
        "cd": "2026-06-20",
        "date": "2026-06-20",
        "file": "python学习材料882.pdf",
        "mmdd": "0620",
        "src": "cd-exact"
    },
    "883": {
        "cd": "2026-06-24",
        "date": "2026-06-24",
        "file": "python学习材料883.pdf",
        "mmdd": "0624",
        "src": "cd-exact"
    },
    "884": {
        "cd": "2026-06-26",
        "date": "2026-06-26",
        "file": "python学习材料884.pdf",
        "mmdd": "0626",
        "src": "cd-exact"
    },
    "885": {
        "cd": "2026-06-28",
        "date": "2026-06-28",
        "file": "python学习材料885.pdf",
        "mmdd": "0628",
        "src": "cd-exact"
    },
    "886": {
        "cd": "2026-07-02",
        "date": "2026-07-02",
        "file": "python学习材料886.pdf",
        "mmdd": "0702",
        "src": "cd-exact"
    },
    "887": {
        "cd": "2026-07-04",
        "date": "2026-07-04",
        "file": "python学习材料887.pdf",
        "mmdd": "0704",
        "src": "cd-exact"
    },
    "888": {
        "cd": "2026-07-08",
        "date": "2026-07-08",
        "file": "python学习材料888.pdf",
        "mmdd": "0708",
        "src": "cd-exact"
    },
    "889": {
        "cd": "2026-07-10",
        "date": "2026-07-10",
        "file": "python学习材料889.pdf",
        "mmdd": "0710",
        "src": "cd-exact"
    },
    "89": {
        "cd": "2020-01-04",
        "date": "2020-01-04",
        "file": "Python学习材料89.pdf",
        "mmdd": "0104",
        "src": "cd-export"
    },
    "890": {
        "cd": "2026-07-12",
        "date": "2026-07-12",
        "file": "python学习材料890.pdf",
        "mmdd": "0712",
        "src": "cd-exact"
    },
    "891": {
        "cd": "2026-07-16",
        "date": "2026-07-16",
        "file": "python学习材料891.pdf",
        "mmdd": "0716",
        "src": "cd-exact"
    },
    "892": {
        "cd": "2026-07-18",
        "date": "2026-07-18",
        "file": "python学习材料892.pdf",
        "mmdd": "0718",
        "src": "cd-exact"
    },
    "893": {
        "cd": "2026-07-22",
        "date": "2026-07-22",
        "file": "python学习材料893.pdf",
        "mmdd": "0722",
        "src": "cd-exact"
    },
    "894": {
        "cd": "2026-07-24",
        "date": "2026-07-24",
        "file": "python学习材料894.pdf",
        "mmdd": "0724",
        "src": "cd-exact"
    },
    "895": {
        "cd": "2026-07-26",
        "date": "2026-07-26",
        "file": "python学习材料895.pdf",
        "mmdd": "0726",
        "src": "cd-exact"
    },
    "896": {
        "cd": "2026-07-29",
        "date": "2026-07-30",
        "file": "python学习材料896.pdf",
        "mmdd": "0730",
        "src": "cd-near"
    },
    "897": {
        "cd": "2026-08-01",
        "date": "2026-08-01",
        "file": "python学习材料897.pdf",
        "mmdd": "0801",
        "src": "cd-exact"
    },
    "898": {
        "cd": "2026-08-05",
        "date": "2026-08-05",
        "file": "python学习材料898.pdf",
        "mmdd": "0805",
        "src": "cd-exact"
    },
    "899": {
        "cd": "2026-08-07",
        "date": "2026-08-07",
        "file": "python学习材料899.pdf",
        "mmdd": "0807",
        "src": "cd-exact"
    },
    "9": {
        "cd": "2024-05-23",
        "date": "2018-12-04",
        "file": "python学习材料09.pdf",
        "mmdd": "1204",
        "src": "inferred-anchor(公众号2019-01-05已更新至第30篇)"
    },
    "90": {
        "cd": "2020-01-05",
        "date": "2020-01-05",
        "file": "Python学习材料90.pdf",
        "mmdd": "0105",
        "src": "cd-export"
    },
    "900": {
        "cd": "2026-08-09",
        "date": "2026-08-09",
        "file": "python学习材料900.pdf",
        "mmdd": "0809",
        "src": "cd-exact"
    },
    "901": {
        "cd": "2026-08-13",
        "date": "2026-08-13",
        "file": "python学习材料901.pdf",
        "mmdd": "0813",
        "src": "cd-exact"
    },
    "902": {
        "cd": "2026-08-15",
        "date": "2026-08-15",
        "file": "python学习材料902.pdf",
        "mmdd": "0815",
        "src": "cd-exact"
    },
    "903": {
        "cd": "2026-08-19",
        "date": "2026-08-19",
        "file": "python学习材料903.pdf",
        "mmdd": "0819",
        "src": "cd-exact"
    },
    "904": {
        "cd": "2026-08-21",
        "date": "2026-08-21",
        "file": "python学习材料904.pdf",
        "mmdd": "0821",
        "src": "cd-exact"
    },
    "905": {
        "cd": "2026-08-25",
        "date": "2026-08-25",
        "file": "python学习材料905.pdf",
        "mmdd": "0825",
        "src": "cd-exact"
    },
    "906": {
        "cd": "2026-08-27",
        "date": "2026-08-27",
        "file": "python学习材料906.pdf",
        "mmdd": "0827",
        "src": "cd-exact"
    },
    "907": {
        "cd": "2026-08-29",
        "date": "2026-08-29",
        "file": "python学习材料907.pdf",
        "mmdd": "0829",
        "src": "cd-exact"
    },
    "908": {
        "cd": "2026-09-02",
        "date": "2026-09-02",
        "file": "python学习材料908.pdf",
        "mmdd": "0902",
        "src": "cd-exact"
    },
    "909": {
        "cd": "2026-09-04",
        "date": "2026-09-04",
        "file": "python学习材料909.pdf",
        "mmdd": "0904",
        "src": "cd-exact"
    },
    "91": {
        "cd": "2020-01-06",
        "date": "2020-01-06",
        "file": "Python学习材料91.pdf",
        "mmdd": "0106",
        "src": "cd-export"
    },
    "910": {
        "cd": "2026-09-06",
        "date": "2026-09-06",
        "file": "python学习材料910.pdf",
        "mmdd": "0906",
        "src": "cd-exact"
    },
    "911": {
        "cd": "2026-09-10",
        "date": "2026-09-10",
        "file": "python学习材料911.pdf",
        "mmdd": "0910",
        "src": "cd-exact"
    },
    "912": {
        "cd": "2026-09-12",
        "date": "2026-09-12",
        "file": "python学习材料912.pdf",
        "mmdd": "0912",
        "src": "cd-exact"
    },
    "913": {
        "cd": "2026-09-16",
        "date": "2026-09-16",
        "file": "python学习材料913.pdf",
        "mmdd": "0916",
        "src": "cd-exact"
    },
    "914": {
        "cd": "2026-09-18",
        "date": "2026-09-18",
        "file": "python学习材料914.pdf",
        "mmdd": "0918",
        "src": "cd-exact"
    },
    "915": {
        "cd": "2026-09-20",
        "date": "2026-09-20",
        "file": "python学习材料915.pdf",
        "mmdd": "0920",
        "src": "cd-exact"
    },
    "916": {
        "cd": "2026-09-24",
        "date": "2026-09-24",
        "file": "python学习材料916.pdf",
        "mmdd": "0924",
        "src": "cd-exact"
    },
    "917": {
        "cd": "2026-09-26",
        "date": "2026-09-26",
        "file": "python学习材料917.pdf",
        "mmdd": "0926",
        "src": "cd-exact"
    },
    "918": {
        "cd": "2026-09-28",
        "date": "2026-09-28",
        "file": "python学习材料918.pdf",
        "mmdd": "0928",
        "src": "cd-exact"
    },
    "919": {
        "cd": "2026-10-04",
        "date": "2026-10-04",
        "file": "python学习材料919.pdf",
        "mmdd": "1004",
        "src": "cd-exact"
    },
    "92": {
        "cd": "2020-01-09",
        "date": "2020-01-09",
        "file": "Python学习材料92.pdf",
        "mmdd": "0109",
        "src": "cd-export"
    },
    "920": {
        "cd": "2026-10-08",
        "date": "2026-10-08",
        "file": "python学习材料920.pdf",
        "mmdd": "1008",
        "src": "cd-exact"
    },
    "921": {
        "cd": "2026-10-10",
        "date": "2026-10-10",
        "file": "python学习材料921.pdf",
        "mmdd": "1010",
        "src": "cd-exact"
    },
    "922": {
        "cd": "2026-10-14",
        "date": "2026-10-14",
        "file": "python学习材料922.pdf",
        "mmdd": "1014",
        "src": "cd-exact"
    },
    "923": {
        "cd": "2026-10-16",
        "date": "2026-10-16",
        "file": "python学习材料923.pdf",
        "mmdd": "1016",
        "src": "cd-exact"
    },
    "924": {
        "cd": "2026-10-18",
        "date": "2026-10-18",
        "file": "python学习材料924.pdf",
        "mmdd": "1018",
        "src": "cd-exact"
    },
    "925": {
        "cd": "2026-10-22",
        "date": "2026-10-22",
        "file": "python学习材料925.pdf",
        "mmdd": "1022",
        "src": "cd-exact"
    },
    "926": {
        "cd": "2026-10-24",
        "date": "2026-10-24",
        "file": "python学习材料926.pdf",
        "mmdd": "1024",
        "src": "cd-exact"
    },
    "927": {
        "cd": "2026-10-28",
        "date": "2026-10-28",
        "file": "python学习材料927.pdf",
        "mmdd": "1028",
        "src": "cd-exact"
    },
    "928": {
        "cd": "2026-10-30",
        "date": "2026-10-30",
        "file": "python学习材料928.pdf",
        "mmdd": "1030",
        "src": "cd-exact"
    },
    "929": {
        "cd": "2026-11-01",
        "date": "2026-11-01",
        "file": "python学习材料929.pdf",
        "mmdd": "1101",
        "src": "cd-exact"
    },
    "93": {
        "cd": "2020-01-10",
        "date": "2020-01-10",
        "file": "Python学习材料93.pdf",
        "mmdd": "0110",
        "src": "cd-export"
    },
    "930": {
        "cd": "2026-11-05",
        "date": "2026-11-05",
        "file": "python学习材料930.pdf",
        "mmdd": "1105",
        "src": "cd-exact"
    },
    "931": {
        "cd": "2026-11-07",
        "date": "2026-11-07",
        "file": "python学习材料931.pdf",
        "mmdd": "1107",
        "src": "cd-exact"
    },
    "932": {
        "cd": "2026-11-11",
        "date": "2026-11-11",
        "file": "python学习材料932.pdf",
        "mmdd": "1111",
        "src": "cd-exact"
    },
    "933": {
        "cd": "2026-11-13",
        "date": "2026-11-13",
        "file": "python学习材料933.pdf",
        "mmdd": "1113",
        "src": "cd-exact"
    },
    "934": {
        "cd": "2026-11-16",
        "date": "2026-11-16",
        "file": "python学习材料934.pdf",
        "mmdd": "1116",
        "src": "cd-exact"
    },
    "935": {
        "cd": "2026-11-20",
        "date": "2026-11-20",
        "file": "python学习材料935.pdf",
        "mmdd": "1120",
        "src": "cd-exact"
    },
    "936": {
        "cd": "2026-11-22",
        "date": "2026-11-22",
        "file": "python学习材料936.pdf",
        "mmdd": "1122",
        "src": "cd-exact"
    },
    "937": {
        "cd": "2026-11-26",
        "date": "2026-11-26",
        "file": "python学习材料937.pdf",
        "mmdd": "1126",
        "src": "cd-exact"
    },
    "938": {
        "cd": "2026-11-28",
        "date": "2026-11-28",
        "file": "python学习材料938.pdf",
        "mmdd": "1128",
        "src": "cd-exact"
    },
    "939": {
        "cd": "2026-12-02",
        "date": "2026-12-02",
        "file": "python学习材料939.pdf",
        "src": "cd-exact"
    },
    "94": {
        "cd": "2020-01-11",
        "date": "2020-01-11",
        "file": "Python学习材料94.pdf",
        "mmdd": "0111",
        "src": "cd-export"
    },
    "940": {
        "cd": "2026-12-04",
        "date": "2026-12-04",
        "file": "python学习材料940.pdf",
        "src": "cd-exact"
    },
    "941": {
        "cd": "2026-12-06",
        "date": "2026-12-06",
        "file": "python学习材料941.pdf",
        "src": "cd-exact"
    },
    "942": {
        "cd": "2026-12-10",
        "date": "2026-12-10",
        "file": "python学习材料942.pdf",
        "src": "cd-exact"
    },
    "943": {
        "cd": "2026-12-12",
        "date": "2026-12-12",
        "file": "python学习材料943.pdf",
        "src": "cd-exact"
    },
    "944": {
        "cd": "2026-12-16",
        "date": "2026-12-16",
        "file": "python学习材料944.pdf",
        "src": "cd-exact"
    },
    "945": {
        "cd": "2026-12-18",
        "date": "2026-12-18",
        "file": "python学习材料945.pdf",
        "src": "cd-exact"
    },
    "946": {
        "cd": "2026-12-20",
        "date": "2026-12-20",
        "file": "python学习材料946.pdf",
        "src": "cd-exact"
    },
    "947": {
        "cd": "2026-12-24",
        "date": "2026-12-24",
        "file": "python学习材料947.pdf",
        "src": "cd-exact"
    },
    "948": {
        "cd": "2026-12-26",
        "date": "2026-12-26",
        "file": "python学习材料948.pdf",
        "src": "cd-exact"
    },
    "949": {
        "cd": "2026-12-30",
        "date": "2026-12-30",
        "file": "python学习材料949.pdf",
        "src": "cd-exact"
    },
    "95": {
        "cd": "2020-01-13",
        "date": "2020-01-13",
        "file": "Python学习材料95.pdf",
        "mmdd": "0113",
        "src": "cd-export"
    },
    "96": {
        "cd": "2020-01-17",
        "date": "2020-01-17",
        "file": "Python学习材料96.pdf",
        "mmdd": "0117",
        "src": "cd-export"
    },
    "97": {
        "cd": "2020-01-17",
        "date": "2020-01-17",
        "file": "Python学习材料97.pdf",
        "mmdd": "0117",
        "src": "cd-export"
    },
    "98": {
        "cd": "2020-01-20",
        "date": "2020-01-20",
        "file": "Python学习材料98.pdf",
        "mmdd": "0120",
        "src": "cd-export"
    },
    "99": {
        "cd": "2020-01-21",
        "date": "2020-01-21",
        "file": "Python学习材料99.pdf",
        "mmdd": "0121",
        "src": "cd-export"
    }
}

WP = {
    "1": {
        "cd": "2019-12-09",
        "date": "2019-12-09",
        "file": "外篇01.pdf",
        "mmdd": "1209",
        "src": "cd-export"
    },
    "10": {
        "cd": "2020-01-14",
        "date": "2020-01-14",
        "file": "外篇10.pdf",
        "mmdd": "0114",
        "src": "cd-export"
    },
    "100": {
        "cd": "2021-12-03",
        "date": "2021-12-03",
        "file": "外篇100.pdf",
        "mmdd": "1203",
        "src": "cd-exact"
    },
    "101": {
        "cd": "2021-12-13",
        "date": "2021-12-13",
        "file": "外篇101.pdf",
        "mmdd": "1213",
        "src": "cd-exact"
    },
    "102": {
        "cd": "2021-12-17",
        "date": "2021-12-17",
        "file": "外篇102.pdf",
        "mmdd": "1217",
        "src": "cd-exact"
    },
    "103": {
        "cd": "2021-12-22",
        "date": "2021-12-22",
        "file": "外篇103.pdf",
        "mmdd": "1222",
        "src": "cd-exact"
    },
    "104": {
        "cd": "2021-12-26",
        "date": "2021-12-26",
        "file": "外篇104.pdf",
        "mmdd": "1226",
        "src": "cd-exact"
    },
    "105": {
        "cd": "2022-01-09",
        "date": "2022-01-09",
        "file": "外篇105.pdf",
        "mmdd": "0109",
        "src": "cd-exact"
    },
    "106": {
        "cd": "2022-01-15",
        "date": "2022-01-15",
        "file": "外篇106.pdf",
        "mmdd": "0115",
        "src": "cd-exact"
    },
    "107": {
        "cd": "2022-01-21",
        "date": "2022-01-21",
        "file": "外篇107.pdf",
        "mmdd": "0121",
        "src": "cd-exact"
    },
    "108": {
        "cd": "2022-01-27",
        "date": "2022-01-27",
        "file": "外篇108.pdf",
        "mmdd": "0127",
        "src": "cd-exact"
    },
    "109": {
        "cd": "2022-02-12",
        "date": "2022-02-12",
        "file": "外篇109.pdf",
        "mmdd": "0212",
        "src": "cd-exact"
    },
    "11": {
        "cd": "2020-01-19",
        "date": "2020-01-19",
        "file": "外篇11.pdf",
        "mmdd": "0119",
        "src": "cd-export"
    },
    "110": {
        "cd": "2022-02-16",
        "date": "2022-02-16",
        "file": "外篇110.pdf",
        "mmdd": "0216",
        "src": "cd-exact"
    },
    "111": {
        "cd": "2022-02-25",
        "date": "2022-02-25",
        "file": "外篇111.pdf",
        "mmdd": "0225",
        "src": "cd-exact"
    },
    "112": {
        "cd": "2022-03-03",
        "date": "2022-03-03",
        "file": "外篇112.pdf",
        "mmdd": "0303",
        "src": "cd-exact"
    },
    "113": {
        "cd": "2022-03-09",
        "date": "2022-03-09",
        "file": "外篇113.pdf",
        "mmdd": "0309",
        "src": "cd-exact"
    },
    "114": {
        "cd": "2022-03-15",
        "date": "2022-03-15",
        "file": "外篇114.pdf",
        "mmdd": "0315",
        "src": "cd-exact"
    },
    "115": {
        "cd": "2022-03-20",
        "date": "2022-03-20",
        "file": "外篇115.pdf",
        "mmdd": "0320",
        "src": "cd-exact"
    },
    "116": {
        "cd": "2022-03-27",
        "date": "2022-03-27",
        "file": "外篇116.pdf",
        "mmdd": "0327",
        "src": "cd-exact"
    },
    "117": {
        "cd": "2022-04-03",
        "date": "2022-04-03",
        "file": "外篇117.pdf",
        "mmdd": "0403",
        "src": "cd-exact"
    },
    "118": {
        "cd": "2022-04-08",
        "date": "2022-04-08",
        "file": "外篇118.pdf",
        "mmdd": "0408",
        "src": "cd-exact"
    },
    "119": {
        "cd": "2022-04-12",
        "date": "2022-04-12",
        "file": "外篇119.pdf",
        "mmdd": "0412",
        "src": "cd-exact"
    },
    "12": {
        "cd": "2020-01-27",
        "date": "2020-01-27",
        "file": "外篇12.pdf",
        "mmdd": "0127",
        "src": "cd-export"
    },
    "120": {
        "cd": "2022-04-16",
        "date": "2022-04-16",
        "file": "外篇120.pdf",
        "mmdd": "0416",
        "src": "cd-exact"
    },
    "121": {
        "cd": "2022-04-20",
        "date": "2022-04-20",
        "file": "外篇121.pdf",
        "mmdd": "0420",
        "src": "cd-exact"
    },
    "122": {
        "cd": "2022-04-24",
        "date": "2022-04-24",
        "file": "外篇122.pdf",
        "mmdd": "0424",
        "src": "cd-exact"
    },
    "123": {
        "cd": "2022-04-30",
        "date": "2022-04-30",
        "file": "外篇123.pdf",
        "mmdd": "0430",
        "src": "cd-exact"
    },
    "124": {
        "cd": "2022-05-05",
        "date": "2022-05-05",
        "file": "外篇124.pdf",
        "mmdd": "0505",
        "src": "cd-exact"
    },
    "125": {
        "cd": "2022-05-11",
        "date": "2022-05-11",
        "file": "外篇125.pdf",
        "mmdd": "0511",
        "src": "cd-exact"
    },
    "126": {
        "cd": "2022-05-17",
        "date": "2022-05-17",
        "file": "外篇126.pdf",
        "mmdd": "0517",
        "src": "cd-exact"
    },
    "127": {
        "cd": "2022-05-23",
        "date": "2022-05-23",
        "file": "外篇127.pdf",
        "mmdd": "0523",
        "src": "cd-exact"
    },
    "128": {
        "cd": "2022-05-29",
        "date": "2022-05-29",
        "file": "外篇128.pdf",
        "mmdd": "0529",
        "src": "cd-exact"
    },
    "129": {
        "cd": "2022-06-05",
        "date": "2022-06-05",
        "file": "外篇129.pdf",
        "mmdd": "0605",
        "src": "cd-exact"
    },
    "13": {
        "cd": "2020-02-08",
        "date": "2020-02-08",
        "file": "外篇13.pdf",
        "mmdd": "0208",
        "src": "cd-export"
    },
    "130": {
        "cd": "2022-06-11",
        "date": "2022-06-11",
        "file": "外篇130.pdf",
        "mmdd": "0611",
        "src": "cd-exact"
    },
    "131": {
        "cd": "2022-06-20",
        "date": "2022-06-20",
        "file": "外篇131.pdf",
        "mmdd": "0620",
        "src": "cd-exact"
    },
    "132": {
        "cd": "2022-06-26",
        "date": "2022-06-26",
        "file": "外篇132.pdf",
        "mmdd": "0626",
        "src": "cd-exact"
    },
    "133": {
        "cd": "2022-07-05",
        "date": "2022-07-05",
        "file": "外篇133.pdf",
        "mmdd": "0705",
        "src": "cd-exact"
    },
    "134": {
        "cd": "2022-07-11",
        "date": "2022-07-11",
        "file": "外篇134.pdf",
        "mmdd": "0711",
        "src": "cd-exact"
    },
    "135": {
        "cd": "2022-07-18",
        "date": "2022-07-18",
        "file": "外篇135.pdf",
        "mmdd": "0718",
        "src": "cd-exact"
    },
    "136": {
        "cd": "2022-07-26",
        "date": "2022-07-26",
        "file": "外篇136.pdf",
        "mmdd": "0726",
        "src": "cd-exact"
    },
    "137": {
        "cd": "2022-08-01",
        "date": "2022-08-01",
        "file": "外篇137.pdf",
        "mmdd": "0801",
        "src": "cd-exact"
    },
    "138": {
        "cd": "2022-08-08",
        "date": "2022-08-08",
        "file": "外篇138.pdf",
        "mmdd": "0808",
        "src": "cd-exact"
    },
    "139": {
        "cd": "2022-08-14",
        "date": "2022-08-14",
        "file": "外篇139.pdf",
        "mmdd": "0814",
        "src": "cd-exact"
    },
    "14": {
        "cd": "2020-02-19",
        "date": "2020-02-19",
        "file": "外篇14.pdf",
        "mmdd": "0219",
        "src": "cd-export"
    },
    "140": {
        "cd": "2022-08-22",
        "date": "2022-08-22",
        "file": "外篇140.pdf",
        "mmdd": "0822",
        "src": "cd-exact"
    },
    "141": {
        "cd": "2022-08-29",
        "date": "2022-08-29",
        "file": "外篇141.pdf",
        "mmdd": "0829",
        "src": "cd-exact"
    },
    "142": {
        "cd": "2022-09-07",
        "date": "2022-09-07",
        "file": "外篇142.pdf",
        "mmdd": "0907",
        "src": "cd-exact"
    },
    "143": {
        "cd": "2022-09-14",
        "date": "2022-09-14",
        "file": "外篇143.pdf",
        "mmdd": "0914",
        "src": "cd-exact"
    },
    "144": {
        "cd": "2022-09-24",
        "date": "2022-09-24",
        "file": "外篇144.pdf",
        "mmdd": "0924",
        "src": "cd-exact"
    },
    "145": {
        "cd": "2022-10-04",
        "date": "2022-10-04",
        "file": "外篇145.pdf",
        "mmdd": "1004",
        "src": "cd-exact"
    },
    "146": {
        "cd": "2022-10-14",
        "date": "2022-10-14",
        "file": "外篇146.pdf",
        "mmdd": "1014",
        "src": "cd-exact"
    },
    "147": {
        "cd": "2022-10-20",
        "date": "2022-10-20",
        "file": "外篇147.pdf",
        "mmdd": "1020",
        "src": "cd-exact"
    },
    "148": {
        "cd": "2022-10-27",
        "date": "2022-10-27",
        "file": "外篇148.pdf",
        "mmdd": "1027",
        "src": "cd-exact"
    },
    "149": {
        "cd": "2022-11-02",
        "date": "2022-11-02",
        "file": "外篇149.pdf",
        "mmdd": "1102",
        "src": "cd-exact"
    },
    "15": {
        "cd": "2020-02-20",
        "date": "2020-02-20",
        "file": "外篇15.pdf",
        "mmdd": "0220",
        "src": "cd-export"
    },
    "150": {
        "cd": "2022-11-10",
        "date": "2022-11-10",
        "file": "外篇150.pdf",
        "mmdd": "1110",
        "src": "cd-exact"
    },
    "151": {
        "cd": "2022-11-18",
        "date": "2022-11-18",
        "file": "外篇151.pdf",
        "mmdd": "1118",
        "src": "cd-exact"
    },
    "152": {
        "cd": "2022-11-27",
        "date": "2022-11-27",
        "file": "外篇152.pdf",
        "mmdd": "1127",
        "src": "cd-exact"
    },
    "153": {
        "cd": "2022-12-03",
        "date": "2022-12-03",
        "file": "外篇153.pdf",
        "mmdd": "1203",
        "src": "cd-exact"
    },
    "154": {
        "cd": "2022-12-07",
        "date": "2022-12-07",
        "file": "外篇154.pdf",
        "mmdd": "1207",
        "src": "cd-exact"
    },
    "155": {
        "cd": "2022-12-15",
        "date": "2022-12-15",
        "file": "外篇155.pdf",
        "mmdd": "1215",
        "src": "cd-exact"
    },
    "156": {
        "cd": "2022-12-21",
        "date": "2022-12-21",
        "file": "外篇156.pdf",
        "mmdd": "1221",
        "src": "cd-exact"
    },
    "157": {
        "cd": "2022-12-27",
        "date": "2022-12-27",
        "file": "外篇157.pdf",
        "mmdd": "1227",
        "src": "cd-exact"
    },
    "158": {
        "cd": "2023-01-06",
        "date": "2023-01-06",
        "file": "外篇158.pdf",
        "mmdd": "0106",
        "src": "cd-exact"
    },
    "159": {
        "cd": "2023-01-11",
        "date": "2023-01-11",
        "file": "外篇159.pdf",
        "mmdd": "0111",
        "src": "cd-exact"
    },
    "16": {
        "cd": "2020-02-24",
        "date": "2020-02-24",
        "file": "外篇16.pdf",
        "mmdd": "0224",
        "src": "cd-export"
    },
    "160": {
        "cd": "2023-01-17",
        "date": "2023-01-17",
        "file": "外篇160.pdf",
        "mmdd": "0117",
        "src": "cd-exact"
    },
    "161": {
        "cd": "2023-01-27",
        "date": "2023-01-28",
        "file": "外篇161.pdf",
        "mmdd": "0128",
        "src": "cd-near"
    },
    "162": {
        "cd": "2023-02-03",
        "date": "2023-02-03",
        "file": "外篇162.pdf",
        "mmdd": "0203",
        "src": "cd-exact"
    },
    "163": {
        "cd": "2023-02-09",
        "date": "2023-02-09",
        "file": "外篇163.pdf",
        "mmdd": "0209",
        "src": "cd-exact"
    },
    "164": {
        "cd": "2023-02-15",
        "date": "2023-02-15",
        "file": "外篇164.pdf",
        "mmdd": "0215",
        "src": "cd-exact"
    },
    "165": {
        "cd": "2023-02-23",
        "date": "2023-02-23",
        "file": "外篇165.pdf",
        "mmdd": "0223",
        "src": "cd-exact"
    },
    "166": {
        "cd": "2023-03-01",
        "date": "2023-03-01",
        "file": "外篇166.pdf",
        "mmdd": "0301",
        "src": "cd-exact"
    },
    "167": {
        "cd": "2023-03-07",
        "date": "2023-03-07",
        "file": "外篇167.pdf",
        "mmdd": "0307",
        "src": "cd-exact"
    },
    "168": {
        "cd": "2023-03-13",
        "date": "2023-03-13",
        "file": "外篇168.pdf",
        "mmdd": "0313",
        "src": "cd-exact"
    },
    "169": {
        "cd": "2023-03-24",
        "date": "2023-03-24",
        "file": "外篇169.pdf",
        "mmdd": "0324",
        "src": "cd-exact"
    },
    "17": {
        "cd": "2020-02-26",
        "date": "2020-02-26",
        "file": "外篇17.pdf",
        "mmdd": "0226",
        "src": "cd-export"
    },
    "170": {
        "cd": "2023-03-28",
        "date": "2023-03-28",
        "file": "外篇170.pdf",
        "mmdd": "0328",
        "src": "cd-exact"
    },
    "171": {
        "cd": "2023-04-05",
        "date": "2023-04-05",
        "file": "外篇171.pdf",
        "mmdd": "0405",
        "src": "cd-exact"
    },
    "172": {
        "cd": "2023-04-11",
        "date": "2023-04-11",
        "file": "外篇172.pdf",
        "mmdd": "0411",
        "src": "cd-exact"
    },
    "173": {
        "cd": "2023-04-19",
        "date": "2023-04-19",
        "file": "外篇173.pdf",
        "mmdd": "0419",
        "src": "cd-exact"
    },
    "174": {
        "cd": "2023-04-25",
        "date": "2023-04-25",
        "file": "外篇174.pdf",
        "mmdd": "0425",
        "src": "cd-exact"
    },
    "175": {
        "cd": "2023-04-30",
        "date": "2023-04-30",
        "file": "外篇175.pdf",
        "mmdd": "0430",
        "src": "cd-exact"
    },
    "176": {
        "cd": "2023-05-08",
        "date": "2023-05-08",
        "file": "外篇176.pdf",
        "mmdd": "0508",
        "src": "cd-exact"
    },
    "177": {
        "cd": "2023-05-16",
        "date": "2023-05-16",
        "file": "外篇177.pdf",
        "mmdd": "0516",
        "src": "cd-exact"
    },
    "178": {
        "cd": "2023-05-22",
        "date": "2023-05-22",
        "file": "外篇178.pdf",
        "mmdd": "0522",
        "src": "cd-exact"
    },
    "179": {
        "cd": "2023-06-01",
        "date": "2023-06-01",
        "file": "外篇179.pdf",
        "mmdd": "0601",
        "src": "cd-exact"
    },
    "18": {
        "cd": "2020-03-10",
        "date": "2020-03-10",
        "file": "外篇18.pdf",
        "mmdd": "0310",
        "src": "cd-export"
    },
    "180": {
        "cd": "2023-06-07",
        "date": "2023-06-07",
        "file": "外篇180.pdf",
        "mmdd": "0607",
        "src": "cd-export"
    },
    "181": {
        "cd": "2023-06-15",
        "date": "2023-06-15",
        "file": "外篇181.pdf",
        "mmdd": "0615",
        "src": "cd-exact"
    },
    "182": {
        "cd": "2023-06-21",
        "date": "2023-06-21",
        "file": "外篇182.pdf",
        "mmdd": "0621",
        "src": "cd-exact"
    },
    "183": {
        "cd": "2023-06-27",
        "date": "2023-06-27",
        "file": "外篇183.pdf",
        "mmdd": "0627",
        "src": "cd-exact"
    },
    "184": {
        "cd": "2023-07-03",
        "date": "2023-07-03",
        "file": "外篇184.pdf",
        "mmdd": "0703",
        "src": "cd-exact"
    },
    "185": {
        "cd": "2023-07-13",
        "date": "2023-07-13",
        "file": "外篇185.pdf",
        "mmdd": "0713",
        "src": "cd-exact"
    },
    "186": {
        "cd": "2023-07-19",
        "date": "2023-07-19",
        "file": "外篇186.pdf",
        "mmdd": "0719",
        "src": "cd-exact"
    },
    "187": {
        "cd": "2023-07-27",
        "date": "2023-07-27",
        "file": "外篇187.pdf",
        "mmdd": "0727",
        "src": "cd-exact"
    },
    "188": {
        "cd": "2023-08-02",
        "date": "2023-08-02",
        "file": "外篇188.pdf",
        "mmdd": "0802",
        "src": "cd-exact"
    },
    "189": {
        "cd": "2023-08-10",
        "date": "2023-08-10",
        "file": "外篇189.pdf",
        "mmdd": "0810",
        "src": "cd-exact"
    },
    "19": {
        "cd": "2020-03-19",
        "date": "2020-03-19",
        "file": "外篇19.pdf",
        "mmdd": "0319",
        "src": "cd-export"
    },
    "190": {
        "cd": "2023-08-16",
        "date": "2023-08-16",
        "file": "外篇190.pdf",
        "mmdd": "0816",
        "src": "cd-exact"
    },
    "191": {
        "cd": "2023-08-22",
        "date": "2023-08-22",
        "file": "外篇191.pdf",
        "mmdd": "0822",
        "src": "cd-exact"
    },
    "192": {
        "cd": "2023-08-30",
        "date": "2023-08-30",
        "file": "外篇192.pdf",
        "mmdd": "0830",
        "src": "cd-exact"
    },
    "193": {
        "cd": "2023-09-05",
        "date": "2023-09-05",
        "file": "外篇193.pdf",
        "mmdd": "0905",
        "src": "cd-exact"
    },
    "194": {
        "cd": "2023-09-13",
        "date": "2023-09-13",
        "file": "外篇194.pdf",
        "mmdd": "0913",
        "src": "cd-exact"
    },
    "195": {
        "cd": "2023-09-19",
        "date": "2023-09-19",
        "file": "外篇195.pdf",
        "mmdd": "0919",
        "src": "cd-exact"
    },
    "196": {
        "cd": "2023-09-27",
        "date": "2023-09-27",
        "file": "外篇196.pdf",
        "mmdd": "0927",
        "src": "cd-exact"
    },
    "197": {
        "cd": "2023-10-08",
        "date": "2023-10-08",
        "file": "外篇197.pdf",
        "mmdd": "1008",
        "src": "cd-exact"
    },
    "198": {
        "cd": "2023-10-16",
        "date": "2023-10-16",
        "file": "外篇198.pdf",
        "mmdd": "1016",
        "src": "cd-exact"
    },
    "199": {
        "cd": "2023-10-24",
        "date": "2023-10-24",
        "file": "外篇199.pdf",
        "mmdd": "1024",
        "src": "cd-exact"
    },
    "2": {
        "cd": "2019-12-11",
        "date": "2019-12-11",
        "file": "外篇02.pdf",
        "mmdd": "1211",
        "src": "cd-export"
    },
    "20": {
        "cd": "2020-03-23",
        "date": "2020-03-23",
        "file": "外篇20.pdf",
        "mmdd": "0323",
        "src": "cd-export"
    },
    "200": {
        "cd": "2023-10-30",
        "date": "2023-10-30",
        "file": "外篇200.pdf",
        "mmdd": "1030",
        "src": "cd-exact"
    },
    "201": {
        "cd": "2023-11-09",
        "date": "2023-11-09",
        "file": "外篇201.pdf",
        "mmdd": "1109",
        "src": "cd-exact"
    },
    "202": {
        "cd": "2023-11-15",
        "date": "2023-11-15",
        "file": "外篇202.pdf",
        "mmdd": "1115",
        "src": "cd-exact"
    },
    "203": {
        "cd": "2023-11-21",
        "date": "2023-11-21",
        "file": "外篇203.pdf",
        "mmdd": "1121",
        "src": "cd-exact"
    },
    "204": {
        "cd": "2023-11-27",
        "date": "2023-11-27",
        "file": "外篇204.pdf",
        "mmdd": "1127",
        "src": "cd-exact"
    },
    "205": {
        "cd": "2023-12-05",
        "date": "2023-12-05",
        "file": "外篇205.pdf",
        "mmdd": "1205",
        "src": "cd-exact"
    },
    "206": {
        "cd": "2023-12-11",
        "date": "2023-12-11",
        "file": "外篇206.pdf",
        "mmdd": "1211",
        "src": "cd-exact"
    },
    "207": {
        "cd": "2023-12-19",
        "date": "2023-12-19",
        "file": "外篇207.pdf",
        "mmdd": "1219",
        "src": "cd-exact"
    },
    "208": {
        "cd": "2023-12-25",
        "date": "2023-12-25",
        "file": "外篇208.pdf",
        "mmdd": "1225",
        "src": "cd-exact"
    },
    "209": {
        "cd": "2024-01-02",
        "date": "2024-01-02",
        "file": "外篇209.pdf",
        "mmdd": "0102",
        "src": "cd-exact"
    },
    "21": {
        "cd": "2020-04-07",
        "date": "2020-04-07",
        "file": "外篇21.pdf",
        "mmdd": "0407",
        "src": "cd-export"
    },
    "210": {
        "cd": "2024-01-09",
        "date": "2024-01-09",
        "file": "外篇210.pdf",
        "mmdd": "0109",
        "src": "cd-exact"
    },
    "211": {
        "cd": "2024-01-15",
        "date": "2024-01-15",
        "file": "外篇211.pdf",
        "mmdd": "0115",
        "src": "cd-exact"
    },
    "212": {
        "cd": "2024-01-23",
        "date": "2024-01-23",
        "file": "外篇212.pdf",
        "mmdd": "0123",
        "src": "cd-exact"
    },
    "213": {
        "cd": "2024-01-29",
        "date": "2024-01-29",
        "file": "外篇213.pdf",
        "mmdd": "0129",
        "src": "cd-exact"
    },
    "214": {
        "cd": "2024-02-06",
        "date": "2024-02-06",
        "file": "外篇214.pdf",
        "mmdd": "0206",
        "src": "cd-exact"
    },
    "215": {
        "cd": "2024-02-17",
        "date": "2024-02-17",
        "file": "外篇215.pdf",
        "mmdd": "0217",
        "src": "cd-exact"
    },
    "216": {
        "cd": "2024-02-26",
        "date": "2024-02-26",
        "file": "外篇216.pdf",
        "mmdd": "0226",
        "src": "cd-exact"
    },
    "217": {
        "cd": "2024-03-05",
        "date": "2024-03-05",
        "file": "外篇217.pdf",
        "mmdd": "0305",
        "src": "cd-exact"
    },
    "218": {
        "cd": "2024-03-11",
        "date": "2024-03-11",
        "file": "外篇218.pdf",
        "mmdd": "0311",
        "src": "cd-exact"
    },
    "219": {
        "cd": "2024-03-19",
        "date": "2024-03-19",
        "file": "外篇219.pdf",
        "mmdd": "0319",
        "src": "cd-exact"
    },
    "22": {
        "cd": "2020-04-10",
        "date": "2020-04-10",
        "file": "外篇22.pdf",
        "mmdd": "0410",
        "src": "cd-export"
    },
    "220": {
        "cd": "2024-03-26",
        "date": "2024-03-26",
        "file": "外篇220.pdf",
        "mmdd": "0326",
        "src": "cd-exact"
    },
    "221": {
        "cd": "2024-04-03",
        "date": "2024-04-03",
        "file": "外篇221.pdf",
        "mmdd": "0403",
        "src": "cd-exact"
    },
    "222": {
        "cd": "2024-04-09",
        "date": "2024-04-09",
        "file": "外篇222.pdf",
        "mmdd": "0409",
        "src": "cd-exact"
    },
    "223": {
        "cd": "2024-04-15",
        "date": "2024-04-15",
        "file": "外篇223.pdf",
        "mmdd": "0415",
        "src": "cd-exact"
    },
    "224": {
        "cd": "2024-04-21",
        "date": "2024-04-21",
        "file": "外篇224.pdf",
        "mmdd": "0421",
        "src": "cd-exact"
    },
    "225": {
        "cd": "2024-04-27",
        "date": "2024-04-27",
        "file": "外篇225.pdf",
        "mmdd": "0427",
        "src": "cd-exact"
    },
    "226": {
        "cd": "2024-05-02",
        "date": "2024-05-02",
        "file": "外篇226.pdf",
        "mmdd": "0502",
        "src": "cd-exact"
    },
    "227": {
        "cd": "2024-05-10",
        "date": "2024-05-10",
        "file": "外篇227.pdf",
        "mmdd": "0510",
        "src": "cd-exact"
    },
    "228": {
        "cd": "2024-05-14",
        "date": "2024-05-14",
        "file": "外篇228.pdf",
        "mmdd": "0514",
        "src": "cd-exact"
    },
    "229": {
        "cd": "2024-05-20",
        "date": "2024-05-20",
        "file": "外篇229.pdf",
        "mmdd": "0520",
        "src": "cd-exact"
    },
    "23": {
        "cd": "2020-04-20",
        "date": "2020-04-20",
        "file": "外篇23.pdf",
        "mmdd": "0420",
        "src": "cd-export"
    },
    "230": {
        "cd": "2024-05-28",
        "date": "2024-05-28",
        "file": "外篇230.pdf",
        "mmdd": "0528",
        "src": "cd-exact"
    },
    "231": {
        "cd": "2024-06-03",
        "date": "2024-06-03",
        "file": "外篇231.pdf",
        "mmdd": "0603",
        "src": "cd-exact"
    },
    "232": {
        "cd": "2024-06-11",
        "date": "2024-06-11",
        "file": "外篇232.pdf",
        "mmdd": "0611",
        "src": "cd-exact"
    },
    "233": {
        "cd": "2024-06-17",
        "date": "2024-06-17",
        "file": "外篇233.pdf",
        "mmdd": "0617",
        "src": "cd-exact"
    },
    "234": {
        "cd": "2024-06-25",
        "date": "2024-06-25",
        "file": "外篇234.pdf",
        "mmdd": "0625",
        "src": "cd-exact"
    },
    "235": {
        "cd": "2024-07-01",
        "date": "2024-07-01",
        "file": "外篇235.pdf",
        "mmdd": "0701",
        "src": "cd-exact"
    },
    "236": {
        "cd": "2024-07-09",
        "date": "2024-07-09",
        "file": "外篇236.pdf",
        "mmdd": "0709",
        "src": "cd-exact"
    },
    "237": {
        "cd": "2024-07-15",
        "date": "2024-07-15",
        "file": "外篇237.pdf",
        "mmdd": "0715",
        "src": "cd-exact"
    },
    "238": {
        "cd": "2024-07-23",
        "date": "2024-07-23",
        "file": "外篇238.pdf",
        "mmdd": "0723",
        "src": "cd-exact"
    },
    "239": {
        "cd": "2024-07-29",
        "date": "2024-07-29",
        "file": "外篇239.pdf",
        "mmdd": "0729",
        "src": "cd-exact"
    },
    "24": {
        "cd": "2020-04-21",
        "date": "2020-04-21",
        "file": "外篇24.pdf",
        "mmdd": "0421",
        "src": "cd-export"
    },
    "240": {
        "cd": "2024-08-06",
        "date": "2024-08-06",
        "file": "外篇240.pdf",
        "mmdd": "0806",
        "src": "cd-exact"
    },
    "241": {
        "cd": "2024-08-12",
        "date": "2024-08-12",
        "file": "外篇241.pdf",
        "mmdd": "0812",
        "src": "cd-exact"
    },
    "242": {
        "cd": "2024-08-20",
        "date": "2024-08-20",
        "file": "外篇242.pdf",
        "mmdd": "0820",
        "src": "cd-exact"
    },
    "243": {
        "cd": "2024-08-26",
        "date": "2024-08-26",
        "file": "外篇243.pdf",
        "mmdd": "0826",
        "src": "cd-exact"
    },
    "244": {
        "cd": "2024-09-03",
        "date": "2024-09-03",
        "file": "外篇244.pdf",
        "mmdd": "0903",
        "src": "cd-exact"
    },
    "245": {
        "cd": "2024-09-09",
        "date": "2024-09-09",
        "file": "外篇245.pdf",
        "mmdd": "0909",
        "src": "cd-exact"
    },
    "246": {
        "cd": "2024-09-17",
        "date": "2024-09-17",
        "file": "外篇246.pdf",
        "mmdd": "0917",
        "src": "cd-exact"
    },
    "247": {
        "cd": "2024-09-23",
        "date": "2024-09-23",
        "file": "外篇247.pdf",
        "mmdd": "0923",
        "src": "cd-exact"
    },
    "248": {
        "cd": "2024-10-08",
        "date": "2024-10-08",
        "file": "外篇248.pdf",
        "mmdd": "1008",
        "src": "cd-exact"
    },
    "249": {
        "cd": "2024-10-14",
        "date": "2024-10-14",
        "file": "外篇249.pdf",
        "mmdd": "1014",
        "src": "cd-exact"
    },
    "25": {
        "cd": "2020-04-26",
        "date": "2020-04-26",
        "file": "外篇25.pdf",
        "mmdd": "0426",
        "src": "cd-export"
    },
    "250": {
        "cd": "2024-10-20",
        "date": "2024-10-20",
        "file": "外篇250.pdf",
        "mmdd": "1020",
        "src": "cd-exact"
    },
    "251": {
        "cd": "2024-10-28",
        "date": "2024-10-28",
        "file": "外篇251.pdf",
        "mmdd": "1028",
        "src": "cd-exact"
    },
    "252": {
        "cd": "2024-11-03",
        "date": "2024-11-03",
        "file": "外篇252.pdf",
        "mmdd": "1103",
        "src": "cd-exact"
    },
    "253": {
        "cd": "2024-11-11",
        "date": "2024-11-11",
        "file": "外篇253.pdf",
        "mmdd": "1111",
        "src": "cd-exact"
    },
    "254": {
        "cd": "2024-11-19",
        "date": "2024-11-19",
        "file": "外篇254.pdf",
        "mmdd": "1119",
        "src": "cd-exact"
    },
    "255": {
        "cd": "2024-11-25",
        "date": "2024-11-25",
        "file": "外篇255.pdf",
        "mmdd": "1125",
        "src": "cd-exact"
    },
    "256": {
        "cd": "2024-12-03",
        "date": "2024-12-03",
        "file": "外篇256.pdf",
        "mmdd": "1203",
        "src": "cd-exact"
    },
    "257": {
        "cd": "2024-12-09",
        "date": "2024-12-09",
        "file": "外篇257.pdf",
        "mmdd": "1209",
        "src": "cd-exact"
    },
    "258": {
        "cd": "2024-12-17",
        "date": "2024-12-17",
        "file": "外篇258.pdf",
        "mmdd": "1217",
        "src": "cd-exact"
    },
    "259": {
        "cd": "2024-12-23",
        "date": "2024-12-23",
        "file": "外篇259.pdf",
        "mmdd": "1223",
        "src": "cd-exact"
    },
    "26": {
        "cd": "2020-04-28",
        "date": "2020-04-28",
        "file": "外篇26.pdf",
        "mmdd": "0428",
        "src": "cd-export"
    },
    "260": {
        "cd": "2025-01-02",
        "date": "2025-01-02",
        "file": "外篇260.pdf",
        "mmdd": "0102",
        "src": "cd-exact"
    },
    "261": {
        "cd": "2025-01-06",
        "date": "2025-01-06",
        "file": "外篇261.pdf",
        "mmdd": "0106",
        "src": "cd-exact"
    },
    "262": {
        "cd": "2025-01-14",
        "date": "2025-01-14",
        "file": "外篇262.pdf",
        "mmdd": "0114",
        "src": "cd-exact"
    },
    "263": {
        "cd": "2025-01-20",
        "date": "2025-01-20",
        "file": "外篇263.pdf",
        "mmdd": "0120",
        "src": "cd-exact"
    },
    "264": {
        "cd": "2025-02-10",
        "date": "2025-02-10",
        "file": "外篇264.pdf",
        "mmdd": "0210",
        "src": "cd-exact"
    },
    "265": {
        "cd": "2025-02-18",
        "date": "2025-02-18",
        "file": "外篇265.pdf",
        "mmdd": "0218",
        "src": "cd-exact"
    },
    "266": {
        "cd": "2025-02-24",
        "date": "2025-02-24",
        "file": "外篇266.pdf",
        "mmdd": "0224",
        "src": "cd-exact"
    },
    "267": {
        "cd": "2025-03-04",
        "date": "2025-03-04",
        "file": "外篇267.pdf",
        "mmdd": "0304",
        "src": "cd-exact"
    },
    "268": {
        "cd": "2025-03-10",
        "date": "2025-03-10",
        "file": "外篇268.pdf",
        "mmdd": "0310",
        "src": "cd-exact"
    },
    "269": {
        "cd": "2025-03-18",
        "date": "2025-03-18",
        "file": "外篇269.pdf",
        "mmdd": "0318",
        "src": "cd-exact"
    },
    "27": {
        "cd": "2020-05-09",
        "date": "2020-05-09",
        "file": "外篇27.pdf",
        "mmdd": "0509",
        "src": "cd-export"
    },
    "270": {
        "cd": "2025-03-24",
        "date": "2025-03-24",
        "file": "外篇270.pdf",
        "mmdd": "0324",
        "src": "cd-exact"
    },
    "271": {
        "cd": "2025-04-01",
        "date": "2025-04-01",
        "file": "外篇271.pdf",
        "mmdd": "0401",
        "src": "cd-exact"
    },
    "272": {
        "cd": "2025-04-08",
        "date": "2025-04-08",
        "file": "外篇272.pdf",
        "mmdd": "0408",
        "src": "cd-exact"
    },
    "273": {
        "cd": "2025-04-14",
        "date": "2025-04-14",
        "file": "外篇273.pdf",
        "mmdd": "0414",
        "src": "cd-exact"
    },
    "274": {
        "cd": "2025-04-22",
        "date": "2025-04-22",
        "file": "外篇274.pdf",
        "mmdd": "0422",
        "src": "cd-exact"
    },
    "275": {
        "cd": "2025-04-28",
        "date": "2025-04-28",
        "file": "外篇275 .pdf",
        "mmdd": "0428",
        "src": "cd-exact"
    },
    "276": {
        "cd": "2025-05-04",
        "date": "2025-05-04",
        "file": "外篇276.pdf",
        "mmdd": "0504",
        "src": "cd-exact"
    },
    "277": {
        "cd": "2025-05-13",
        "date": "2025-05-13",
        "file": "外篇277.pdf",
        "mmdd": "0513",
        "src": "cd-exact"
    },
    "278": {
        "cd": "2025-05-19",
        "date": "2025-05-19",
        "file": "外篇278.pdf",
        "mmdd": "0519",
        "src": "cd-exact"
    },
    "279": {
        "cd": "2025-05-27",
        "date": "2025-05-27",
        "file": "外篇279.pdf",
        "mmdd": "0527",
        "src": "cd-exact"
    },
    "28": {
        "cd": "2020-05-14",
        "date": "2020-05-14",
        "file": "外篇28.pdf",
        "mmdd": "0514",
        "src": "cd-export"
    },
    "280": {
        "cd": "2025-06-03",
        "date": "2025-06-03",
        "file": "外篇280.pdf",
        "mmdd": "0603",
        "src": "cd-exact"
    },
    "281": {
        "cd": "2025-06-09",
        "date": "2025-06-09",
        "file": "外篇281.pdf",
        "mmdd": "0609",
        "src": "cd-exact"
    },
    "282": {
        "cd": "2025-06-17",
        "date": "2025-06-17",
        "file": "外篇282.pdf",
        "mmdd": "0617",
        "src": "cd-exact"
    },
    "283": {
        "cd": "2025-06-23",
        "date": "2025-06-23",
        "file": "外篇283.pdf",
        "mmdd": "0623",
        "src": "cd-exact"
    },
    "284": {
        "cd": "2025-07-01",
        "date": "2025-07-01",
        "file": "外篇284.pdf",
        "mmdd": "0701",
        "src": "cd-exact"
    },
    "285": {
        "cd": "2025-07-07",
        "date": "2025-07-07",
        "file": "外篇285.pdf",
        "mmdd": "0707",
        "src": "cd-exact"
    },
    "286": {
        "cd": "2025-07-15",
        "date": "2025-07-15",
        "file": "外篇286.pdf",
        "mmdd": "0715",
        "src": "cd-exact"
    },
    "287": {
        "cd": "2025-07-21",
        "date": "2025-07-21",
        "file": "外篇287.pdf",
        "mmdd": "0721",
        "src": "cd-exact"
    },
    "288": {
        "cd": "2025-07-29",
        "date": "2025-07-29",
        "file": "外篇288.pdf",
        "mmdd": "0729",
        "src": "cd-exact"
    },
    "289": {
        "cd": "2025-08-04",
        "date": "2025-08-04",
        "file": "外篇289.pdf",
        "mmdd": "0804",
        "src": "cd-exact"
    },
    "29": {
        "cd": "2020-05-28",
        "date": "2020-05-28",
        "file": "外篇29.pdf",
        "mmdd": "0528",
        "src": "cd-export"
    },
    "290": {
        "cd": "2025-08-12",
        "date": "2025-08-12",
        "file": "外篇290.pdf",
        "mmdd": "0812",
        "src": "cd-exact"
    },
    "291": {
        "cd": "2025-08-18",
        "date": "2025-08-18",
        "file": "外篇291.pdf",
        "mmdd": "0818",
        "src": "cd-exact"
    },
    "292": {
        "cd": "2025-08-26",
        "date": "2025-08-26",
        "file": "外篇292.pdf",
        "mmdd": "0826",
        "src": "cd-exact"
    },
    "293": {
        "cd": "2025-09-01",
        "date": "2025-09-01",
        "file": "外篇293.pdf",
        "mmdd": "0901",
        "src": "cd-exact"
    },
    "294": {
        "cd": "2025-09-09",
        "date": "2025-09-09",
        "file": "外篇294.pdf",
        "mmdd": "0909",
        "src": "cd-exact"
    },
    "295": {
        "cd": "2025-09-15",
        "date": "2025-09-15",
        "file": "外篇295.pdf",
        "mmdd": "0915",
        "src": "cd-exact"
    },
    "296": {
        "cd": "2025-09-23",
        "date": "2025-09-23",
        "file": "外篇296.pdf",
        "mmdd": "0923",
        "src": "cd-exact"
    },
    "297": {
        "cd": "2025-09-30",
        "date": "2025-09-30",
        "file": "外篇297.pdf",
        "mmdd": "0930",
        "src": "cd-exact"
    },
    "298": {
        "cd": "2025-10-10",
        "date": "2025-10-10",
        "file": "外篇298.pdf",
        "mmdd": "1010",
        "src": "cd-exact"
    },
    "299": {
        "cd": "2025-10-18",
        "date": "2025-10-18",
        "file": "外篇299.pdf",
        "mmdd": "1018",
        "src": "cd-exact"
    },
    "3": {
        "cd": "2019-12-13",
        "date": "2019-12-13",
        "file": "外篇03.pdf",
        "mmdd": "1213",
        "src": "cd-export"
    },
    "30": {
        "cd": "2020-06-08",
        "date": "2020-06-08",
        "file": "外篇30.pdf",
        "mmdd": "0608",
        "src": "cd-export"
    },
    "300": {
        "cd": "2025-10-26",
        "date": "2025-10-26",
        "file": "外篇300.pdf",
        "mmdd": "1026",
        "src": "cd-exact"
    },
    "301": {
        "cd": "2025-11-01",
        "date": "2025-11-01",
        "file": "外篇301.pdf",
        "mmdd": "1101",
        "src": "cd-exact"
    },
    "302": {
        "cd": "2025-11-11",
        "date": "2025-11-11",
        "file": "外篇302.pdf",
        "mmdd": "1111",
        "src": "cd-exact"
    },
    "303": {
        "cd": "2025-11-17",
        "date": "2025-11-17",
        "file": "外篇303.pdf",
        "mmdd": "1117",
        "src": "cd-exact"
    },
    "304": {
        "cd": "2025-11-24",
        "date": "2025-11-25",
        "file": "外篇304.pdf",
        "mmdd": "1125",
        "src": "cd-near"
    },
    "305": {
        "cd": "2025-11-30",
        "date": "2025-12-01",
        "file": "外篇305.pdf",
        "mmdd": "1201",
        "src": "seq"
    },
    "306": {
        "cd": "2025-12-15",
        "date": "2025-12-15",
        "file": "外篇306.pdf",
        "mmdd": "1215",
        "src": "cd-exact"
    },
    "307": {
        "cd": "2025-12-23",
        "date": "2025-12-23",
        "file": "外篇307.pdf",
        "mmdd": "1223",
        "src": "cd-exact"
    },
    "308": {
        "cd": "2025-12-29",
        "date": "2025-12-29",
        "file": "外篇308.pdf",
        "mmdd": "1229",
        "src": "cd-exact"
    },
    "309": {
        "cd": "2026-01-07",
        "date": "2026-01-07",
        "file": "外篇309.pdf",
        "mmdd": "0107",
        "src": "cd-exact"
    },
    "31": {
        "cd": "2020-06-09",
        "date": "2020-06-09",
        "file": "外篇31.pdf",
        "mmdd": "0609",
        "src": "cd-export"
    },
    "310": {
        "cd": "2026-01-13",
        "date": "2026-01-13",
        "file": "外篇310.pdf",
        "mmdd": "0113",
        "src": "cd-exact"
    },
    "311": {
        "cd": "2026-01-19",
        "date": "2026-01-19",
        "file": "外篇311.pdf",
        "mmdd": "0119",
        "src": "cd-exact"
    },
    "312": {
        "cd": "2026-01-27",
        "date": "2026-01-27",
        "file": "外篇312.pdf",
        "mmdd": "0127",
        "src": "cd-exact"
    },
    "313": {
        "cd": "2026-02-02",
        "date": "2026-02-02",
        "file": "外篇313.pdf",
        "mmdd": "0202",
        "src": "cd-exact"
    },
    "314": {
        "cd": "2026-02-10",
        "date": "2026-02-10",
        "file": "外篇314.pdf",
        "mmdd": "0210",
        "src": "cd-exact"
    },
    "315": {
        "cd": "2026-02-19",
        "date": "2026-02-19",
        "file": "外篇315.pdf",
        "mmdd": "0219",
        "src": "cd-exact"
    },
    "316": {
        "cd": "2026-02-27",
        "date": "2026-02-27",
        "file": "外篇316.pdf",
        "mmdd": "0227",
        "src": "cd-exact"
    },
    "317": {
        "cd": "2026-03-05",
        "date": "2026-03-05",
        "file": "外篇317.pdf",
        "mmdd": "0305",
        "src": "cd-exact"
    },
    "318": {
        "cd": "2026-03-11",
        "date": "2026-03-11",
        "file": "外篇318.pdf",
        "mmdd": "0311",
        "src": "cd-exact"
    },
    "319": {
        "cd": "2026-03-17",
        "date": "2026-03-17",
        "file": "外篇319.pdf",
        "mmdd": "0317",
        "src": "cd-exact"
    },
    "32": {
        "cd": "2020-06-29",
        "date": "2020-06-29",
        "file": "外篇32.pdf",
        "mmdd": "0629",
        "src": "cd-export"
    },
    "320": {
        "cd": "2026-03-23",
        "date": "2026-03-23",
        "file": "外篇320.pdf",
        "mmdd": "0323",
        "src": "cd-exact"
    },
    "321": {
        "cd": "2026-03-31",
        "date": "2026-03-31",
        "file": "外篇321.pdf",
        "mmdd": "0331",
        "src": "cd-exact"
    },
    "322": {
        "cd": "2026-04-08",
        "date": "2026-04-08",
        "file": "外篇322.pdf",
        "mmdd": "0408",
        "src": "cd-exact"
    },
    "323": {
        "cd": "2026-04-14",
        "date": "2026-04-14",
        "file": "外篇323.pdf",
        "mmdd": "0414",
        "src": "cd-exact"
    },
    "324": {
        "cd": "2026-04-20",
        "date": "2026-04-20",
        "file": "外篇324.pdf",
        "mmdd": "0420",
        "src": "cd-exact"
    },
    "325": {
        "cd": "2026-04-28",
        "date": "2026-04-28",
        "file": "外篇325.pdf",
        "mmdd": "0428",
        "src": "cd-exact"
    },
    "326": {
        "cd": "2026-05-11",
        "date": "2026-05-11",
        "file": "外篇326.pdf",
        "mmdd": "0511",
        "src": "cd-exact"
    },
    "327": {
        "cd": "2026-05-19",
        "date": "2026-05-19",
        "file": "外篇327.pdf",
        "mmdd": "0519",
        "src": "cd-exact"
    },
    "328": {
        "cd": "2026-05-25",
        "date": "2026-05-25",
        "file": "外篇328.pdf",
        "mmdd": "0525",
        "src": "cd-exact"
    },
    "329": {
        "cd": "2026-06-02",
        "date": "2026-06-02",
        "file": "外篇329.pdf",
        "mmdd": "0602",
        "src": "cd-exact"
    },
    "33": {
        "cd": "2020-07-06",
        "date": "2020-07-06",
        "file": "外篇33.pdf",
        "mmdd": "0706",
        "src": "cd-export"
    },
    "330": {
        "cd": "2026-06-08",
        "date": "2026-06-08",
        "file": "外篇330.pdf",
        "mmdd": "0608",
        "src": "cd-exact"
    },
    "331": {
        "cd": "2026-06-16",
        "date": "2026-06-16",
        "file": "外篇331.pdf",
        "mmdd": "0616",
        "src": "cd-exact"
    },
    "332": {
        "cd": "2026-06-22",
        "date": "2026-06-22",
        "file": "外篇332.pdf",
        "mmdd": "0622",
        "src": "cd-exact"
    },
    "333": {
        "cd": "2026-06-30",
        "date": "2026-06-30",
        "file": "外篇333.pdf",
        "mmdd": "0630",
        "src": "cd-exact"
    },
    "334": {
        "cd": "2026-07-06",
        "date": "2026-07-06",
        "file": "外篇334.pdf",
        "mmdd": "0706",
        "src": "cd-exact"
    },
    "335": {
        "cd": "2026-07-14",
        "date": "2026-07-14",
        "file": "外篇335.pdf",
        "mmdd": "0714",
        "src": "cd-exact"
    },
    "336": {
        "cd": "2026-07-20",
        "date": "2026-07-20",
        "file": "外篇336.pdf",
        "mmdd": "0720",
        "src": "cd-exact"
    },
    "337": {
        "cd": "2026-07-28",
        "date": "2026-07-28",
        "file": "外篇337.pdf",
        "mmdd": "0728",
        "src": "cd-exact"
    },
    "338": {
        "cd": "2026-08-03",
        "date": "2026-08-03",
        "file": "外篇338.pdf",
        "mmdd": "0803",
        "src": "cd-exact"
    },
    "339": {
        "cd": "2026-08-11",
        "date": "2026-08-11",
        "file": "外篇339.pdf",
        "mmdd": "0811",
        "src": "cd-exact"
    },
    "34": {
        "cd": "2020-07-20",
        "date": "2020-07-20",
        "file": "外篇34.pdf",
        "mmdd": "0720",
        "src": "cd-export"
    },
    "340": {
        "cd": "2026-08-17",
        "date": "2026-08-17",
        "file": "外篇340.pdf",
        "mmdd": "0817",
        "src": "cd-exact"
    },
    "341": {
        "cd": "2026-08-23",
        "date": "2026-08-23",
        "file": "外篇341.pdf",
        "mmdd": "0823",
        "src": "cd-exact"
    },
    "342": {
        "cd": "2026-08-31",
        "date": "2026-08-31",
        "file": "外篇342.pdf",
        "mmdd": "0831",
        "src": "cd-exact"
    },
    "343": {
        "cd": "2026-09-08",
        "date": "2026-09-08",
        "file": "外篇343.pdf",
        "mmdd": "0908",
        "src": "cd-exact"
    },
    "344": {
        "cd": "2026-09-14",
        "date": "2026-09-14",
        "file": "外篇344.pdf",
        "mmdd": "0914",
        "src": "cd-exact"
    },
    "345": {
        "cd": "2026-09-22",
        "date": "2026-09-22",
        "file": "外篇345.pdf",
        "mmdd": "0922",
        "src": "cd-exact"
    },
    "346": {
        "cd": "2026-09-30",
        "date": "2026-09-30",
        "file": "外篇346.pdf",
        "mmdd": "0930",
        "src": "cd-exact"
    },
    "347": {
        "cd": "2026-10-12",
        "date": "2026-10-12",
        "file": "外篇347.pdf",
        "mmdd": "1012",
        "src": "cd-exact"
    },
    "348": {
        "cd": "2026-10-20",
        "date": "2026-10-20",
        "file": "外篇348.pdf",
        "mmdd": "1020",
        "src": "cd-exact"
    },
    "349": {
        "cd": "2026-10-26",
        "date": "2026-10-26",
        "file": "外篇349.pdf",
        "mmdd": "1026",
        "src": "cd-exact"
    },
    "35": {
        "cd": "2020-07-22",
        "date": "2020-07-22",
        "file": "外篇35.pdf",
        "mmdd": "0722",
        "src": "cd-export"
    },
    "350": {
        "cd": "2026-11-02",
        "date": "2026-11-03",
        "file": "外篇350.pdf",
        "mmdd": "1103",
        "src": "cd-near"
    },
    "351": {
        "cd": "2026-11-09",
        "date": "2026-11-09",
        "file": "外篇351.pdf",
        "mmdd": "1109",
        "src": "cd-exact"
    },
    "352": {
        "cd": "2026-11-18",
        "date": "2026-11-18",
        "file": "外篇352.pdf",
        "mmdd": "1118",
        "src": "cd-exact"
    },
    "353": {
        "cd": "2026-11-24",
        "date": "2026-11-24",
        "file": "外篇353.pdf",
        "mmdd": "1124",
        "src": "cd-exact"
    },
    "354": {
        "cd": "2026-11-30",
        "date": "2026-11-30",
        "file": "外篇354.pdf",
        "mmdd": "1130",
        "src": "cd-exact"
    },
    "355": {
        "cd": "2026-12-08",
        "date": "2026-12-08",
        "file": "外篇355.pdf",
        "src": "cd-exact"
    },
    "356": {
        "cd": "2026-12-14",
        "date": "2026-12-14",
        "file": "外篇356.pdf",
        "src": "cd-exact"
    },
    "357": {
        "cd": "2026-12-22",
        "date": "2026-12-22",
        "file": "外篇357.pdf",
        "src": "cd-exact"
    },
    "36": {
        "cd": "2020-07-29",
        "date": "2020-07-29",
        "file": "外篇36.pdf",
        "mmdd": "0729",
        "src": "cd-export"
    },
    "37": {
        "cd": "2020-07-29",
        "date": "2020-07-29",
        "file": "外篇37.pdf",
        "mmdd": "0729",
        "src": "cd-export"
    },
    "38": {
        "cd": "2020-07-31",
        "date": "2020-07-31",
        "file": "外篇38.pdf",
        "mmdd": "0731",
        "src": "cd-export"
    },
    "39": {
        "cd": "2020-08-05",
        "date": "2020-08-05",
        "file": "外篇39.pdf",
        "mmdd": "0805",
        "src": "cd-export"
    },
    "4": {
        "cd": "2019-12-18",
        "date": "2019-12-18",
        "file": "外篇04.pdf",
        "mmdd": "1218",
        "src": "cd-export"
    },
    "40": {
        "cd": "2020-08-11",
        "date": "2020-08-11",
        "file": "外篇40.pdf",
        "mmdd": "0811",
        "src": "cd-export"
    },
    "41": {
        "cd": "2020-08-19",
        "date": "2020-08-19",
        "file": "外篇41.pdf",
        "mmdd": "0819",
        "src": "cd-export"
    },
    "42": {
        "cd": "2020-08-20",
        "date": "2020-08-20",
        "file": "外篇42.pdf",
        "mmdd": "0820",
        "src": "cd-export"
    },
    "43": {
        "cd": "2020-08-24",
        "date": "2020-08-24",
        "file": "外篇43.pdf",
        "mmdd": "0824",
        "src": "cd-export"
    },
    "44": {
        "cd": "2020-08-27",
        "date": "2020-08-27",
        "file": "外篇44.pdf",
        "mmdd": "0827",
        "src": "cd-export"
    },
    "45": {
        "cd": "2020-09-12",
        "date": "2020-09-12",
        "file": "外篇45.pdf",
        "mmdd": "0912",
        "src": "cd-export"
    },
    "46": {
        "cd": "2020-09-15",
        "date": "2020-09-15",
        "file": "外篇46.pdf",
        "mmdd": "0915",
        "src": "cd-export"
    },
    "47": {
        "cd": "2020-09-17",
        "date": "2020-09-17",
        "file": "外篇47.pdf",
        "mmdd": "0917",
        "src": "cd-export"
    },
    "48": {
        "cd": "2020-10-10",
        "date": "2020-10-10",
        "file": "外篇48.pdf",
        "mmdd": "1010",
        "src": "cd-export"
    },
    "49": {
        "cd": "2020-10-09",
        "date": "2020-10-10",
        "file": "外篇49.pdf",
        "mmdd": "1009",
        "src": "cd-export+monotone-fix"
    },
    "5": {
        "cd": "2019-12-23",
        "date": "2019-12-23",
        "file": "外篇05.pdf",
        "mmdd": "1223",
        "src": "cd-export"
    },
    "50": {
        "cd": "2020-10-11",
        "date": "2020-10-11",
        "file": "外篇50.pdf",
        "mmdd": "1011",
        "src": "cd-export"
    },
    "51": {
        "cd": "2020-10-16",
        "date": "2020-10-16",
        "file": "外篇51.pdf",
        "mmdd": "1016",
        "src": "cd-export"
    },
    "52": {
        "cd": "2020-10-30",
        "date": "2020-10-30",
        "file": "外篇52.pdf",
        "mmdd": "1030",
        "src": "cd-export"
    },
    "53": {
        "cd": "2020-11-15",
        "date": "2020-11-15",
        "file": "外篇53.pdf",
        "mmdd": "1115",
        "src": "cd-export"
    },
    "54": {
        "cd": "2020-11-23",
        "date": "2020-11-23",
        "file": "外篇54.pdf",
        "mmdd": "1123",
        "src": "cd-export"
    },
    "55": {
        "cd": "2020-12-08",
        "date": "2020-12-08",
        "file": "外篇55.pdf",
        "mmdd": "1208",
        "src": "cd-export"
    },
    "56": {
        "cd": "2021-01-05",
        "date": "2021-01-05",
        "file": "外篇56.pdf",
        "mmdd": "0105",
        "src": "cd-export"
    },
    "57": {
        "cd": "2021-01-26",
        "date": "2021-01-26",
        "file": "外篇57.pdf",
        "mmdd": "0126",
        "src": "cd-export"
    },
    "58": {
        "cd": "2021-02-22",
        "date": "2021-02-22",
        "file": "外篇58.pdf",
        "mmdd": "0222",
        "src": "cd-export"
    },
    "59": {
        "cd": "2021-03-04",
        "date": "2021-03-04",
        "file": "外篇59.pdf",
        "mmdd": "0304",
        "src": "cd-export"
    },
    "6": {
        "cd": "2019-12-26",
        "date": "2019-12-26",
        "file": "外篇06.pdf",
        "mmdd": "1226",
        "src": "cd-export"
    },
    "60": {
        "cd": "2021-03-06",
        "date": "2021-03-06",
        "file": "外篇60.pdf",
        "mmdd": "0306",
        "src": "cd-export"
    },
    "61": {
        "cd": "2021-04-16",
        "date": "2021-04-16",
        "file": "外篇61.pdf",
        "mmdd": "0416",
        "src": "cd-export"
    },
    "62": {
        "cd": "2021-04-16",
        "date": "2021-04-16",
        "file": "外篇62.pdf",
        "mmdd": "0416",
        "src": "cd-export"
    },
    "63": {
        "cd": "2021-04-16",
        "date": "2021-04-16",
        "file": "外篇63.pdf",
        "mmdd": "0416",
        "src": "cd-export"
    },
    "64": {
        "cd": "2021-04-16",
        "date": "2021-04-16",
        "file": "外篇64.pdf",
        "mmdd": "0416",
        "src": "cd-export"
    },
    "65": {
        "cd": "2021-04-21",
        "date": "2021-04-21",
        "file": "外篇65.pdf",
        "mmdd": "0421",
        "src": "cd-export"
    },
    "66": {
        "cd": "2021-04-21",
        "date": "2021-04-21",
        "file": "外篇66.pdf",
        "mmdd": "0421",
        "src": "cd-export"
    },
    "67": {
        "cd": "2021-04-28",
        "date": "2021-04-28",
        "file": "外篇67.pdf",
        "mmdd": "0428",
        "src": "cd-export"
    },
    "68": {
        "cd": "2021-05-12",
        "date": "2021-05-12",
        "file": "外篇68.pdf",
        "mmdd": "0512",
        "src": "cd-export"
    },
    "69": {
        "cd": "2021-05-21",
        "date": "2021-05-21",
        "file": "外篇69.pdf",
        "mmdd": "0521",
        "src": "cd-export"
    },
    "7": {
        "cd": "2020-01-02",
        "date": "2020-01-02",
        "file": "外篇07.pdf",
        "mmdd": "0102",
        "src": "cd-export"
    },
    "70": {
        "cd": "2021-06-01",
        "date": "2021-06-01",
        "file": "外篇70.pdf",
        "mmdd": "0601",
        "src": "cd-export"
    },
    "71": {
        "cd": "2021-06-10",
        "date": "2021-06-10",
        "file": "外篇71.pdf",
        "mmdd": "0610",
        "src": "cd-export"
    },
    "72": {
        "cd": "2021-06-24",
        "date": "2021-06-24",
        "file": "外篇72.pdf",
        "mmdd": "0624",
        "src": "cd-export"
    },
    "73": {
        "cd": "2021-07-03",
        "date": "2021-07-03",
        "file": "外篇73.pdf",
        "mmdd": "0703",
        "src": "cd-export"
    },
    "74": {
        "cd": "2021-07-09",
        "date": "2021-07-09",
        "file": "外篇74.pdf",
        "mmdd": "0709",
        "src": "cd-export"
    },
    "75": {
        "cd": "2021-07-14",
        "date": "2021-07-14",
        "file": "外篇75.pdf",
        "mmdd": "0714",
        "src": "cd-export"
    },
    "76": {
        "cd": "2021-07-23",
        "date": "2021-07-23",
        "file": "外篇76.pdf",
        "mmdd": "0723",
        "src": "cd-export"
    },
    "77": {
        "cd": "2021-07-26",
        "date": "2021-07-26",
        "file": "外篇77.pdf",
        "mmdd": "0726",
        "src": "cd-exact"
    },
    "78": {
        "cd": "2021-07-30",
        "date": "2021-07-30",
        "file": "外篇78.pdf",
        "mmdd": "0730",
        "src": "cd-exact"
    },
    "79": {
        "cd": "2021-08-05",
        "date": "2021-08-05",
        "file": "外篇79.pdf",
        "mmdd": "0805",
        "src": "cd-exact"
    },
    "8": {
        "cd": "2020-01-03",
        "date": "2020-01-03",
        "file": "外篇08.pdf",
        "mmdd": "0103",
        "src": "cd-export"
    },
    "80": {
        "cd": "2021-08-07",
        "date": "2021-08-07",
        "file": "外篇80.pdf",
        "mmdd": "0807",
        "src": "cd-exact"
    },
    "81": {
        "cd": "2021-08-18",
        "date": "2021-08-18",
        "file": "外篇81.pdf",
        "mmdd": "0818",
        "src": "cd-exact"
    },
    "82": {
        "cd": "2021-08-25",
        "date": "2021-08-25",
        "file": "外篇82.pdf",
        "mmdd": "0825",
        "src": "cd-exact"
    },
    "83": {
        "cd": "2021-08-29",
        "date": "2021-08-29",
        "file": "外篇83.pdf",
        "mmdd": "0829",
        "src": "cd-exact"
    },
    "84": {
        "cd": "2021-09-04",
        "date": "2021-09-04",
        "file": "外篇84.pdf",
        "mmdd": "0904",
        "src": "cd-exact"
    },
    "85": {
        "cd": "2021-09-06",
        "date": "2021-09-06",
        "file": "外篇85.pdf",
        "mmdd": "0906",
        "src": "cd-exact"
    },
    "86": {
        "cd": "2021-09-13",
        "date": "2021-09-12",
        "file": "外篇86.pdf",
        "mmdd": "0912",
        "src": "cd-near"
    },
    "87": {
        "cd": "2021-09-16",
        "date": "2021-09-16",
        "file": "外篇87.pdf",
        "mmdd": "0916",
        "src": "cd-exact"
    },
    "88": {
        "cd": "2021-09-24",
        "date": "2021-09-24",
        "file": "外篇88.pdf",
        "mmdd": "0924",
        "src": "cd-exact"
    },
    "89": {
        "cd": "2021-10-02",
        "date": "2021-10-02",
        "file": "外篇89.pdf",
        "mmdd": "1002",
        "src": "cd-exact"
    },
    "9": {
        "cd": "2020-01-07",
        "date": "2020-01-07",
        "file": "外篇09.pdf",
        "mmdd": "0107",
        "src": "cd-export"
    },
    "90": {
        "cd": "2021-10-11",
        "date": "2021-10-11",
        "file": "外篇90.pdf",
        "mmdd": "1011",
        "src": "cd-exact"
    },
    "91": {
        "cd": "2021-10-17",
        "date": "2021-10-17",
        "file": "外篇91.pdf",
        "mmdd": "1017",
        "src": "cd-exact"
    },
    "92": {
        "cd": "2021-10-23",
        "date": "2021-10-23",
        "file": "外篇92.pdf",
        "mmdd": "1023",
        "src": "cd-exact"
    },
    "93": {
        "cd": "2021-10-30",
        "date": "2021-10-30",
        "file": "外篇93.pdf",
        "mmdd": "1030",
        "src": "cd-exact"
    },
    "94": {
        "cd": "2021-11-05",
        "date": "2021-11-05",
        "file": "外篇94.pdf",
        "mmdd": "1105",
        "src": "cd-exact"
    },
    "95": {
        "cd": "2021-11-13",
        "date": "2021-11-13",
        "file": "外篇95.pdf",
        "mmdd": "1113",
        "src": "cd-exact"
    },
    "96": {
        "cd": "2021-11-17",
        "date": "2021-11-17",
        "file": "外篇96.pdf",
        "mmdd": "1117",
        "src": "cd-exact"
    },
    "97": {
        "cd": "2021-11-19",
        "date": "2021-11-19",
        "file": "外篇97.pdf",
        "mmdd": "1119",
        "src": "cd-exact"
    },
    "98": {
        "cd": "2021-11-23",
        "date": "2021-11-23",
        "file": "外篇98.pdf",
        "mmdd": "1123",
        "src": "cd-exact"
    },
    "99": {
        "cd": "2021-11-27",
        "date": "2021-11-27",
        "file": "外篇99.pdf",
        "mmdd": "1127",
        "src": "cd-exact"
    }
}


def build_tables() -> dict:
    return {"cpp": CPP, "python": PYTHON, "wp": WP, "rule_version": _RULE}
