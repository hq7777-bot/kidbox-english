import sys
sys.path.insert(0, '/opt/xiaozhi-esp32-server')
from plugins_func.functions.play_music import get_music_files, _find_best_match, _parse_oxford

files, names = get_music_files('/opt/xiaozhi-esp32-server/data/lessons', ('.mp3', '.wav'))
print(f'音频总数: {len(files)}  牛津树: {len([f for f in files if "OxfordTree" in f])}')

tests = [
    '播放牛津树 3-5',
    '牛津树5-1',
    '播放牛津树第三级第五本',
    'play oxford 9-12',
    '播放牛津树2-10',
    '牛津树',              # 没给级别 → 不应瞎猜
    '播放牛津树 3-99',      # 不存在
    # 回归
    '播放3-3第15课课文',
    '播放 power up 第一单元故事',
    '播放3-2第七单元单词',
]
for q in tests:
    print(f'  {q!r:28} parse={_parse_oxford(q)}')
    print(f'       -> {_find_best_match(q, files)}')
