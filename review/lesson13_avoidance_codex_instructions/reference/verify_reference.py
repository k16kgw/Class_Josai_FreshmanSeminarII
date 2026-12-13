"""教員・Codex用．実ディスプレイまたはXvfbで実行する．"""
import importlib
import math
import tkinter as tk
import traceback
import subprocess
import sys
from pathlib import Path


def close(a, b):
    assert math.isclose(a, b, abs_tol=1e-8), (a, b)


def verify_common(m, button):
    assert m.state == 'ready'
    m.canvas.event_generate('<Motion>', x=40, y=40, when='now')
    m.root.update_idletasks()
    assert (m.player_x, m.player_y) == (240, 290)
    button.invoke()
    assert m.state == 'playing' and m.elapsed == 0
    m.canvas.event_generate('<Motion>', x=50, y=50, when='now')
    m.root.update()
    assert (m.player_x, m.player_y) == (50, 50), (m.player_x,m.player_y,m.canvas.winfo_ismapped())
    assert m.state == 'playing'
    m.canvas.event_generate('<Motion>', x=100, y=80, when='now')
    m.root.update()
    assert m.state == 'lose'
    m.canvas.event_generate('<Motion>', x=20, y=20, when='now')
    m.root.update()
    assert (m.player_x, m.player_y) == (100, 80)
    for _ in range(3):
        button.invoke()
    pending = m.root.tk.call('after', 'info')
    tick_callbacks = [i for i in pending if 'tick' in str(m.root.tk.call('after', 'info', i))]
    assert len(tick_callbacks) == 1, tick_callbacks
    assert m.obstacles == [list(i) for i in m.INITIAL_OBSTACLES]
    assert m.advance_axis(100, 100, .05, 18, 462) == (105, 100)
    assert m.advance_axis(460, 100, .05, 18, 462) == (462, -100)
    assert m.advance_axis(20, -60, .05, 18, 302) == (18, 60)
    assert [m.is_hit(x, y, 100, 80) for x, y in [(100,80),(130,80),(124,104),(131,80)]] == [True,True,False,False]
    m.start_game(100)
    m.update_game(100.05)
    close(m.obstacles[0][0], 105)
    close(m.obstacles[0][1], 83)
    m.start_game(100)
    m.move_player(0, 319, 100)
    assert (m.player_x, m.player_y) == (12, 308)
    m.obstacles[0][:] = [12, 275, 0, 100]
    m.update_game(100.05)
    assert m.state == 'lose'  # プレイヤーを動かさず接触
    snapshot = (m.elapsed, [o.copy() for o in m.obstacles])
    m.update_game(102)
    assert snapshot == (m.elapsed, m.obstacles)
    m.start_game(100)
    m.move_player(100, 80, 115)
    assert m.state == 'lose'  # 同一判定時点の接触を優先


def verify_module(m):
    real_tk = tk.Tk
    errors = []

    def test(root):
        try:
            button = next(w for w in root.winfo_children() if isinstance(w, tk.Button))
            verify_common(m, button)
            m.start_game(100)
            if m.__name__ == 'collect_avoid':
                m.move_player(60, 260, 101)
                assert len(m.items) == 2 and m.state == 'playing'
                m.move_player(60, 260, 101.1)
                assert len(m.items) == 2
                m.move_player(240, 60, 102)
                m.move_player(420, 260, 103)
                assert m.items == [] and m.state == 'playing'
                m.update_game(115)
                assert m.state == 'win' and m.elapsed == 15
                m.start_game(200)
                assert m.items == m.INITIAL_ITEMS and len(m.items) == 3
                m.move_player(60, 260, 215)
                assert m.state == 'incomplete' and len(m.items) == 3
            else:
                m.update_game(115)
                assert m.state == 'win' and m.elapsed == 15
                m.move_player(100, 80, 116)
                assert m.state == 'win' and m.elapsed == 15
            if m.__name__ == 'speed_avoid':
                assert [m.speed_factor(t) for t in [0,4.9,5,9.9,10]] == [1,1,1.5,1.5,2]
                m.start_game(100)
                m.last_time = 104.95
                m.update_game(105)
                close(m.obstacles[0][0], 107.5)
                assert m.obstacles[0][2] == 100
                m.last_time = 109.95
                m.update_game(110)
                close(m.obstacles[0][0], 117.5)
                assert m.obstacles[0][2] == 100
                m.start_game(200)
                assert m.speed_factor(m.elapsed) == 1
            if m.__name__ == 'avoid_game':
                m.GOAL_TIME, m.OBSTACLE_RADIUS = 5, 25
                m.start_game(100)
                assert m.is_hit(137, 80, 100, 80)
                assert not m.is_hit(138, 80, 100, 80)
                m.update_game(105)
                assert m.state == 'win' and m.elapsed == 5
                m.GOAL_TIME, m.OBSTACLE_RADIUS = 15, 18
            m.start_game(300)
            assert m.elapsed == 0 and m.state == 'playing'
            assert m.obstacles == [list(i) for i in m.INITIAL_OBSTACLES]
            # 実際のafter予約でマウス操作なしに障害物が移動することを確認する．
            m.start_game()
            root.after(100, verify_tick, root)
        except Exception:
            errors.append(traceback.format_exc())
            root.destroy()

    def verify_tick(root):
        try:
            assert m.elapsed > 0 and m.obstacles[0][0] > 100
        except Exception:
            errors.append(traceback.format_exc())
        finally:
            root.destroy()

    def factory():
        root = real_tk()
        root.after(80, test, root)
        return root

    tk.Tk = factory
    try:
        m.main()
    finally:
        tk.Tk = real_tk
    assert not errors, '\n'.join(errors)
    print(f'{m.__name__}: PASS')


if __name__ == '__main__':
    if len(sys.argv) == 2:
        verify_module(importlib.import_module(sys.argv[1]))
    else:
        for name in ['avoid_game', 'speed_avoid', 'collect_avoid']:
            subprocess.run([sys.executable, str(Path(__file__).resolve()), name], check=True, timeout=10)
