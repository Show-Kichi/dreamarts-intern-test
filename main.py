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


#駅数が多い一本道でも再帰回数の上限に達しないようにする
sys.setrecursionlimit(max(1000, len(graph) + 100))

#現在見つかっている最長距離と経路
best_distance = float('-inf')
best_path = []

#current_stationから行ける経路を調べる関数
def dfs(current_station, visited, current_path, current_distance):
    global best_distance, best_path

    #現在の距離がこれまでの最長距離より長ければ更新する
    if current_distance > best_distance:
        best_distance = current_distance
        best_path = current_path.copy()

#現在の役からつながっている路線を順番に調べる
    for next_station, distance in graph[current_station]:
        
        #すでに訪問した駅には進まない
        if next_station in visited:
            continue

            #次の駅を訪問済みにする経路に追加する
        visited.add(next_station)
        current_path.append(next_station)
            
            #距離を更新して再帰的に探索する
        dfs(next_station,
             visited,
             current_path,
             current_distance + distance
             )
            
            #別の経路を調べるため、進む前の状態に戻す
        current_path.pop()
        visited.remove(next_station)

#すべての役を視点として捜索する
for station in graph.keys():
    visited = set()
    visited.add(station)
    dfs(station,
        visited,
        [station],
        0.0
    )

#最長経路の駅IDをCRLF区切りで出力する
if best_path:
    output = "\r\n".join(str(station_id) for station_id in best_path)
    sys.stdout.buffer.write((output + "\r\n").encode("ascii"))