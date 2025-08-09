import sys

def solve_beginner_fixed():
    """
    単純な往復をサイクルと見なさないように修正したバージョン。
    """
    # --- ステップ1: データを読み込んで路線図（グラフ）を作る ---
    graph = {}
    nodes = set()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            start, end, dist_str = line.split(',')
            start_node = int(start.strip())
            end_node = int(end.strip())
            distance = float(dist_str.strip())

            nodes.add(start_node)
            nodes.add(end_node)

            if start_node not in graph:
                graph[start_node] = []
            if end_node not in graph:
                graph[end_node] = []
            
            graph[start_node].append((end_node, distance))
            graph[end_node].append((start_node, distance))
        except (ValueError, IndexError):
            continue

    longest_path = []
    max_distance = 0.0

    # --- ステップ2: すべての駅をスタート地点として試す ---
    for start_node in list(nodes):
        stack = [(start_node, [start_node], {start_node}, 0.0)]

        # --- ステップ3: 「やる事リスト」が空になるまで探索を続ける ---
        while stack:
            current_node, path, visited, distance = stack.pop()

            if distance > max_distance:
                max_distance = distance
                longest_path = path

            if current_node in graph:
                for neighbor, edge_distance in graph[current_node]:
                    
                    # ★★★★★★★★★★★★★★★★★★★★★★★★★★★★★
                    # 修正点：サイクルの条件を len(path) > 2 に変更
                    # これにより、3つ以上の駅を巡る周回のみをサイクルと見なす
                    # ★★★★★★★★★★★★★★★★★★★★★★★★★★★★★
                    if neighbor == start_node and len(path) > 2:
                        cycle_distance = distance + edge_distance
                        if cycle_distance > max_distance:
                            max_distance = cycle_distance
                            longest_path = path + [neighbor]
                        continue

                    if neighbor not in visited:
                        new_visited = visited.copy()
                        new_visited.add(neighbor)
                        stack.append((
                            neighbor,
                            path + [neighbor],
                            new_visited,
                            distance + edge_distance
                        ))

    # --- ステップ4: 最終結果の出力 ---
    if longest_path:
        output = "\r\n".join(map(str, longest_path))
        sys.stdout.buffer.write(output.encode('utf-8'))
        sys.stdout.buffer.write(b'\r\n')

if __name__ == "__main__":
    solve_beginner_fixed()