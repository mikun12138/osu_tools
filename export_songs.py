import os
import re
import argparse
from enum import IntEnum

from util import songs_dir

class GameMode(IntEnum):
    osu = 0
    taiko = 1
    catch = 2
    mania = 3
    
def get_mode(song_dir: str) -> set[GameMode]:
    result = set()
    for root, dirs, files in os.walk(song_dir):
        for file in files:
            if file.endswith('.osu'):
                with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                    for line in f:
                        if line.strip().startswith('Mode: '):
                            result.add(GameMode(int(line.removeprefix('Mode: '))))
    return result

# main

parser = argparse.ArgumentParser()
parser.add_argument(
    '-m', '--mode',
    nargs='+', 
    choices=['osu', 'taiko', 'catch', 'mania'],
    default=['osu', 'taiko', 'catch', 'mania'],
    help='游戏模式: osu taiko catch mania'
)
parser.add_argument(
    '-l', '--link',
    action='store_true',
    default=False,
    help='输出下载链接'
)

parser_args = parser.parse_args()
target_game_modes = { GameMode[mode_name] for mode_name in parser_args.mode }
is_output_download_link = parser_args.link


all_song_dir_names2song_id = [
    (dir_name, int(match.group(1)))
    for dir_name in os.listdir('../Songs')
    if os.path.isdir(os.path.join(songs_dir, dir_name)) 
        and (match := re.match(r'^(\d+)', dir_name)) 
        and (get_mode(os.path.join(songs_dir, dir_name)) & target_game_modes)
]

all_song_dir_names2song_id.sort(key=lambda x: x[1])

os.makedirs('output', exist_ok=True)
with open('output/export_songs.txt', 'w', encoding='utf-8') as f:
    for dir_name, song_id in all_song_dir_names2song_id:
        result = f'https://osu.ppy.sh/beatmapsets/{song_id}/download' if is_output_download_link else song_id
        print(result)
        f.write(f'{result}\n')

input('\n Press enter exit...')

