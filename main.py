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
def dfs(start_station, current_station, visited, current_path, current_distance):
    global best_distance, best_path

    #現在の距離がこれまでの最長距離より長ければ更新する
    if current_distance > best_distance:
        best_distance = current_distance
        best_path = current_path.copy()

    #現在の役からつながっている路線を順番に調べる
    for next_station, distance in graph[current_station]:
        
        # 始点に戻れる場合は、そこで経路を終了する
        if next_station == start_station:
            if len(current_path) >= 3:
                cycle_distance = current_distance + distance
                
                if cycle_distance > best_distance:
                    best_distance = cycle_distance
                    best_path = current_path.copy() + [start_station]
                    
                    continue
                # 始点以外の訪問済み駅には進まない
                if next_station in visited:
                    continue

            #次の駅を訪問済みにする経路に追加する
            visited.add(next_station)
            current_path.append(next_station)
            
            #距離を更新して再帰的に探索する
            dfs(
                start_station,
                next_station,
                visited,
                current_path,
                current_distance + distance
                )
            
            #別の経路を調べるため、進む前の状態に戻す
            current_path.pop()
            visited.remove(next_station)

#すべての役を視点として捜索する
for start_station in graph:
    dfs(
        start_station,
        start_station,
        {start_station},
        [start_station],
        0.0
    )

#最長経路の駅IDをCRLF区切りで出力する
if best_path:
    output = "\r\n".join(str(station_id) for station_id in best_path)
    sys.stdout.buffer.write((output + "\r\n").encode("ascii"))