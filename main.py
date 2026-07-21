import sys

#駅ごとの路線情報を保存する辞書
graph = {}

#標準入力から1行ずつ読み取る
for line in sys.stdin:

    #改行文字を削除して出力する
    line = line.strip()

    #からの行は無視する
    if not line:
        continue

    #カンマで3つに分ける
    values = line.split(",")

    start_id= int(values[0].strip())
    end_id = int(values[1].strip())
    distance = float(values[2].strip())

    #駅がまだ辞書に登録されていなければ追加する
    if start_id not in graph:
        graph[start_id] = []
    if end_id not in graph:
        graph[end_id] = []

    #路線は双方向に移動できるものとして保存する
    graph[start_id].append((end_id, distance))  
    graph[end_id].append((start_id, distance))

    #保存した路線情報を確認する
    for station_id, routes in graph.items():
        print(station_id, routes)