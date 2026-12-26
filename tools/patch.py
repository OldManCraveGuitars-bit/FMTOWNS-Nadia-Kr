"""FM TOWNS Nadia Korean patcher. Python 3.10+ standard library."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import sys
import tempfile
import zlib

VERSION = 'v0.7'
DATA = (Path(sys._MEIPASS) if getattr(sys, 'frozen', False)
        else Path(__file__).resolve().parents[1]) / 'patch'
MANIFEST = json.loads((DATA / 'manifest.json').read_text('utf8'))
DISCS = MANIFEST['discs']
OUTPUT = MANIFEST['output']
BLOCK = 1024 * 1024


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for part in iter(lambda: f.read(BLOCK), b''):
            h.update(part)
    return h.hexdigest()


def apply_bps(source, patch):
    """Read only the BPS commands used by the three supplied patches."""
    verify(patch[:4] == b'BPS1' and len(patch) > 16, 'BPS 헤더 오류')
    source_crc, target_crc, patch_crc = struct.unpack_from('<III', patch, len(patch)-12)
    verify(zlib.crc32(patch[:-4]) == patch_crc, 'BPS 검사 오류')
    verify(zlib.crc32(source) == source_crc, '원본 데이터 트랙 CRC32 불일치')
    i = 4
    limit = len(patch) - 12

    def number():
        nonlocal i
        result, shift = 0, 1
        while i < limit and shift <= 1 << 35:
            v = patch[i]
            i += 1
            result += (v & 127) * shift
            if v & 128:
                return result
            shift <<= 7
            result += shift
        raise ValueError('손상된 BPS 길이')

    verify(number() == len(source) and number() == len(source), '데이터 트랙 길이 오류')
    metadata = number()
    i += metadata
    out = bytearray()
    relative = 0
    while i < limit:
        op = number()
        mode, size = op & 3, (op >> 2) + 1
        verify(len(out) + size <= len(source), 'BPS 출력 범위 오류')
        if mode == 0:
            out.extend(source[len(out):len(out)+size])
        elif mode == 1:
            verify(i + size <= limit, 'BPS 데이터 부족')
            out.extend(patch[i:i+size])
            i += size
        elif mode == 2:
            offset = number()
            relative += (offset >> 1) * (-1 if offset & 1 else 1)
            verify(0 <= relative <= len(source)-size, 'BPS 복사 범위 오류')
            out.extend(source[relative:relative+size])
            relative += size
        else:
            raise ValueError('지원하지 않는 BPS 명령')
    verify(len(out) == len(source) and zlib.crc32(out) == target_crc, '패치 결과 CRC32 불일치')
    return out


def blank_floppy():
    data = bytearray(1232 * 1024)
    data[:11] = b'\xeb\x3c\x90NADIA   '
    struct.pack_into('<HBHBHHBHHHI', data, 11, 1024, 1, 1, 2, 192, 1232, 0xfe, 2, 8, 2, 0)
    data[510:512] = b'\x55\xaa'
    for pos in (1024, 3072):
        data[pos:pos+3] = b'\xfe\xff\xff'
    return data


def identify(root, notify):
    """Identify exact track bytes. No dependency on cue names or text encoding."""
    sizes = {d['size'] for d in DISCS.values()}
    sizes.update(t['size'] for d in DISCS.values() for t in d['tracks'])
    candidates = []
    for folder, subdirs, files in os.walk(root):
        subdirs[:] = [s for s in subdirs if not s.startswith('.')
                      and not (Path(folder)/s).is_symlink()]
        for name in files:
            file = Path(folder) / name
            if file.suffix.lower() == '.bin' and file.is_file() and file.stat().st_size in sizes:
                candidates.append(file)
    verify(candidates, '원본 BIN을 찾지 못했습니다. 일본판 CD 세 장이 들어 있는 폴더를 선택하세요.')
    found = {}
    for i, file in enumerate(candidates):
        notify('원본 확인   {}/{}'.format(i+1, len(candidates)), (i+1)*35//len(candidates))
        found.setdefault(digest(file), file)
    missing = []
    tracks = {}
    for d, disc in DISCS.items():
        if disc['original'] in found:
            tracks[d] = [found[disc['original']]]
        else:
            tracks[d] = []
            for n, t in enumerate(disc['tracks'], 1):
                if t['sha256'] in found:
                    tracks[d].append(found[t['sha256']])
                else:
                    missing.append('{}-{:02}'.format(d, n))
    verify(not missing, '원본 트랙이 없거나 SHA-256이 다릅니다.\n' +
           ', '.join(missing) + '\n패치 전 일본판 A, B, C를 모두 준비하세요.')
    return tracks


def build(folder, dest, notify):
    folder = Path(folder).resolve()
    dest = Path(dest).resolve()
    verify(folder.is_dir(), '원본 폴더가 없습니다.')
    verify(not dest.exists(), '결과 폴더가 이미 있습니다. 새 경로를 지정하세요.\n' + str(dest))
    tracks = identify(folder, notify)
    dest.parent.mkdir(parents=True, exist_ok=True)
    verify(shutil.disk_usage(dest.parent).free >= sum(d['size'] for d in DISCS.values()) + 8*BLOCK,
           '저장 공간이 부족합니다. 1.5 GB 이상 확보해 주세요.')
    with tempfile.TemporaryDirectory(dir=dest.parent, prefix='.nadia-') as temp:
        stage = Path(temp) / 'out'
        stage.mkdir()
        for j, (d, disc) in enumerate(DISCS.items()):
            notify('CD {}   데이터 트랙 패치'.format(d), 35+21*j)
            patch = (DATA / ('NADIA-'+d+'-Track01.bps')).read_bytes()
            verify(sha(patch) == disc['bps'], 'CD '+d+' BPS 파일 손상')
            h = hashlib.sha256()
            out = stage / ('NADIA-'+d+'.bin')
            with out.open('xb') as writer:
                for k, file in enumerate(tracks[d]):
                    with file.open('rb') as reader:
                        if k == 0:
                            original = reader.read(disc['tracks'][0]['size'])
                            h.update(original)
                            modified = apply_bps(original, patch)
                            verify(sha(modified) == disc['patched_track'], 'CD '+d+' 데이터 트랙 검증 실패')
                            writer.write(modified)
                            del original, modified
                            notify('CD {}   오디오 트랙 복사'.format(d), 42+21*j)
                        for chunk in iter(lambda: reader.read(BLOCK), b''):
                            h.update(chunk)
                            writer.write(chunk)
            verify(h.hexdigest() == disc['original'], 'CD '+d+' 원본이 변경되었습니다.')
            notify('CD {}   결과 SHA-256 대조'.format(d), 49+21*j)
            verify(digest(out) == OUTPUT[out.name] == disc['patched'], 'CD '+d+' 검증 실패')
        (stage/'NADIA-USER.hdm').write_bytes(blank_floppy())
        for name, expected in OUTPUT.items():
            if name.endswith(('.cue', '.m3u')):
                shutil.copyfile(DATA/name, stage/name)
            if not name.endswith('.bin'):
                verify(digest(stage/name) == expected, name+' 검증 실패')
        verify(not dest.exists(), '이미 존재하는 결과 폴더입니다.')
        stage.rename(dest)
    notify('검증 완료   CD 3장과 실행 목록, 저장 플로피를 만들었습니다.', 100)
    return dest


def gui():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    import queue
    import threading
    if os.name == 'nt':
        import ctypes
        ctypes.windll.user32.SetProcessDPIAware()
    w = tk.Tk()
    w.title('신비한 바다의 나디아  ·  한글 패치 '+VERSION)
    w.resizable(True, False)
    w.columnconfigure(0, weight=1)
    w.option_add('*Font', '{Malgun Gothic} 10')
    header = tk.Frame(w, bg='#0c2642', padx=22, pady=17)
    header.grid(sticky='ew')
    tk.Label(header, text='신비한 바다의 나디아', fg='white', bg='#0c2642',
             font=('Malgun Gothic', 17, 'bold')).pack(side='left')
    tk.Label(header, text='FM TOWNS    /    '+VERSION, fg='#97e7d9', bg='#0c2642').pack(side='right')
    box = ttk.Frame(w, padding=22)
    box.grid(sticky='ew')
    box.columnconfigure(0, weight=1)
    src, dst = tk.StringVar(), tk.StringVar()
    name = 'Nadia-KR-'+VERSION

    def choose(field):
        value = filedialog.askdirectory(title='원본 CD 3장이 있는 폴더' if field is src else '결과를 저장할 상위 폴더')
        if value:
            field.set(str(Path(value)))
            if field is src and not dst.get():
                dst.set(str(Path(value).parent))

    fields = []
    for row, (field, label) in enumerate([(src,'일본판 원본 폴더   ·   A, B, C의 하위 폴더도 검사합니다.'),
                                          (dst,'저장 위치   ·   '+name+' 폴더를 새로 만듭니다.')]):
        ttk.Label(box, text=label).grid(row=2*row, columnspan=2, sticky='w', pady=(0,5))
        e = ttk.Entry(box, textvariable=field, width=62)
        e.grid(row=2*row+1, column=0, sticky='ew', pady=(0,14))
        b = ttk.Button(box, text='찾아보기', command=lambda f=field: choose(f))
        b.grid(row=2*row+1, column=1, padx=(10,0), pady=(0,14))
        fields.extend([e,b])
    status = tk.StringVar(value='원본은 그대로 유지됩니다. 여유 공간 1.5 GB가 필요합니다.')
    progress = ttk.Progressbar(box, maximum=100)
    progress.grid(row=4, columnspan=2, sticky='ew', pady=5)
    ttk.Label(box, textvariable=status).grid(row=5, columnspan=2, sticky='w', pady=(5,16))
    q = queue.Queue()

    def worker(folder, dest):
        try:
            result = build(folder, dest, lambda msg, value: q.put((msg,value)))
            q.put((str(result), -1))
        except Exception as exc:
            q.put((str(exc), -2))

    def poll():
        while not q.empty():
            msg, n = q.get()
            if n >= 0:
                status.set(msg)
                progress['value'] = n
                continue
            for widget in fields:
                widget.configure(state='normal')
            w.protocol('WM_DELETE_WINDOW', w.destroy)
            if n == -1:
                if messagebox.askyesno('패치 완료', msg+'\n\nRetroArch에서는 NADIA-KR.m3u를 여세요.\n결과 폴더를 열까요?'):
                    if os.name == 'nt':
                        os.startfile(msg)
            else:
                status.set('패치를 완료하지 못했습니다.')
                messagebox.showerror('확인 필요', msg)
            return
        w.after(80, poll)

    def start():
        if not src.get().strip() or not dst.get().strip():
            messagebox.showinfo('폴더 선택', '원본과 저장 위치를 모두 지정하세요.')
            return
        w.protocol('WM_DELETE_WINDOW', lambda: messagebox.showinfo('작업 중', '파일 검증이 끝날 때까지 기다려 주세요.'))
        for widget in fields:
            widget.configure(state='disabled')
        progress['value'] = 0
        threading.Thread(target=worker, args=(src.get().strip(),Path(dst.get().strip())/name)).start()
        w.after(80,poll)
    button = tk.Button(box, text='한글 패치 적용', command=start, bg='#00665f', fg='white',
                       relief='flat', font=('Malgun Gothic',11,'bold'), pady=9)
    button.grid(row=6, columnspan=2, sticky='ew')
    fields.append(button)
    w.mainloop()


if __name__ == '__main__':
    if len(sys.argv) == 1:
        gui()
    elif len(sys.argv) == 3:
        try:
            build(sys.argv[1], sys.argv[2], lambda s, n: print(s) if sys.stdout else None)
        except Exception as e:
            if sys.stderr:
                print(e, file=sys.stderr)
            sys.exit(1)
    else:
        sys.exit(2)
