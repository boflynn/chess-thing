import chess.pgn
import json
import os
import argparse
import sys
import time

def shard_checkmates(pgn_path, games_per_shard=100, max_shards=500):
    if not os.path.exists('puzzles'):
        os.makedirs('puzzles')

    shard_count = 0
    games_in_current_shard = []
    bytes_processed = 0
    start_time = time.time()

    print(f"Target: {max_shards} shards ({max_shards * games_per_shard} checkmates)")
    print(f"Reading from: {pgn_path}")
    print("-" * 50)

    with open(pgn_path, encoding="utf-8") as pgn:
        while shard_count < max_shards:
            game = chess.pgn.read_game(pgn)

            if game is None:
                break

            bytes_processed = pgn.tell()

            if game.end().board().is_checkmate():
                temp_board = game.board()
                moves_san = []
                for move in game.mainline_moves():
                    moves_san.append(temp_board.san(move))
                    temp_board.push(move)

                games_in_current_shard.append({
                    "m": moves_san,
                    "w": game.headers.get("WhiteElo", "?"),
                    "b": game.headers.get("BlackElo", "?")
                })

                if len(games_in_current_shard) >= games_per_shard:
                    shard_count += 1
                    with open(f"puzzles/{shard_count}.json", "w") as f:
                        json.dump(games_in_current_shard, f, separators=(',', ':'))

                    games_in_current_shard = []

            elapsed = time.time() - start_time
            speed = (bytes_processed / (1024**2)) / elapsed if elapsed > 0 else 0

            sys.stdout.write(
                f"\rProgress: [{shard_count}/{max_shards} Shards] | "
                f"Read: {bytes_processed / (1024**2):.1f} MB | "
                f"Speed: {speed:.1f} MB/s"
            )
            sys.stdout.flush()

    with open("puzzles/manifest.json", "w") as f:
        json.dump({"total_shards": shard_count}, f, separators=(',', ':'))

    print(f"\n\nDone! Successfully created {shard_count} shards.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract checkmates into dense shards.")
    parser.add_argument("file", help="Path to the PGN file")
    parser.add_argument("--shards", type=int, default=500, help="Max shards (default: 500)")

    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: File '{args.file}' not found.")
    else:
        shard_checkmates(args.file, max_shards=args.shards)
