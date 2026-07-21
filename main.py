import sys

#標準入力から1行ずつ読み取る
for line in sys.stdin:
    #改行文字を削除して出力する
    line = line.strip()

    #からの行は無視する
    if not line:
        continue

    #カンマで3つに分ける
    values = line.split(",")

    start_id= int(valueds[0].strip())
    end_id = int(values[1].strip())
    distance = float(values[2].strip())

    #正しく読み取れているかを確認
    print(start_id, end_id, distance)
    