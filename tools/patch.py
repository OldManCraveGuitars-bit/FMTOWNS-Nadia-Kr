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

def expand_audio(path,d):
    disc=DISCS[d]
    temp=path.with_suffix('.dual')
    with path.open('rb') as f, temp.open('xb') as out:
        out.write(f.read(disc['data_sectors']*2352))
        out.write(bytes(disc['first_audio']*2352-out.tell()))
        for side,s,e in disc['cuts']:
            f.seek(s*2352)
            skip=0 if side=='L' else 2
            count=(e-s)*2352
            while count:
                n=min(count,1048576)
                raw=f.read(n)
                if len(raw)!=n:
                    verify(d=='C' and side=='R' and e==223950 and n-len(raw)<=176400,'CD C 끝 위치 불일치')
                    raw=raw.ljust(n,b'\0')
                ab=bytearray(n)
                ab[0::4]=ab[2::4]=raw[skip::4]
                ab[1::4]=ab[3::4]=raw[skip+1::4]
                out.write(ab)
                count-=n
        verify(out.tell()==disc['sectors']*2352<=359849*2352,'80분 CD 용량 오류')
    os.replace(temp,path)


DATA = (Path(sys._MEIPASS) if getattr(sys, 'frozen', False)
        else Path(__file__).resolve().parents[1]) / 'patch'
MANIFEST = json.loads((DATA / 'manifest.json').read_text('utf8'))
DISCS = MANIFEST['discs']
VERSION = MANIFEST['version']
MODES = {'mono': '모노', 'stereo': '스테레오'}
OUTPUTS = {'mono': MANIFEST['output'], 'stereo': MANIFEST['stereo_output']}


def output_folder(audio):
    return f'Nadia-KR-{VERSION}-{audio.capitalize()}'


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
    """Read only the BPS commands used by the supplied patches."""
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


def identify(root, notify, report=None):
    """Resolve split or combined BINs in the order of the verified Japanese CUEs."""
    verify(root.is_dir(), 'CD A, B, C가 모두 들어 있는 원본 폴더를 선택하세요.')
    sizes = {d[k] for d in DISCS.values() for k in ('size', 'dual_size')}
    sizes.update(t['size'] for d in DISCS.values() for t in d['tracks'])
    candidates = []
    for folder, subdirs, files in os.walk(root):
        subdirs[:] = [s for s in subdirs if not s.startswith('.')
                      and not (Path(folder)/s).is_symlink()]
        for name in files:
            file = Path(folder) / name
            if file.suffix.lower() == '.bin' and file.is_file() and file.stat().st_size in sizes:
                candidates.append(file)
    verify(candidates, '지원하는 일본판 BIN이 없습니다.\n\nZIP 또는 7Z는 먼저 압축을 풀어 주세요. CUE만 있거나 ISO 또는 CHD 형식이면 사용할 수 없습니다.\nCD 3장의 BIN이 들어 있는 상위 폴더를 선택하세요.')
    found = {}
    for i, file in enumerate(candidates):
        notify('원본 BIN 확인   {}/{}'.format(i+1, len(candidates)), (i+1)*30//len(candidates))
        found.setdefault(digest(file), file)
    missing = []
    tracks = {}
    for d, disc in DISCS.items():
        if disc['original'] in found:
            tracks[d] = [found[disc['original']]]
            info = '합본 확인 완료'
        else:
            items = disc['tracks']
            tracks[d] = [found[t['sha256']] for t in items if t['sha256'] in found]
            bad = [f'{n:02}' for n, t in enumerate(items, 1) if t['sha256'] not in found]
            info = f'분할 {len(tracks[d])}/{len(items)}'
            if bad:
                if any(mode[f'NADIA-{d}.bin'] in found for mode in OUTPUTS.values()):
                    reason = '이미 한글 패치한 BIN입니다.'
                elif not tracks[d]:
                    reason = '일본판 CD 전체를 찾지 못했습니다.'
                else:
                    reason = '트랙 ' + ', '.join(bad) + ' 누락 또는 불일치'
                missing.append(f'CD {d}   {reason}')
                info += ' 확인 필요'
        if report:
            report(d, info)
    verify(not missing, '\n'.join(missing) +
           '\n\n일본판 세 장이 들어 있는 상위 폴더를 선택하세요.\n분할본은 01번부터 마지막 음성 트랙까지 모두 필요합니다.')
    return tracks


def merge_disc(stage, d, files, notify):
    """Write a private, verified original BIN/CUE before any patch is applied."""
    disc = DISCS[d]
    out = stage / f'NADIA-{d}.bin'
    cue = out.with_suffix('.cue')
    done = 0
    with out.open('xb') as writer:
        for i, path in enumerate(files, 1):
            label = '합본 복사' if len(files) == 1 else f'분할 BIN 병합   {i}/{len(files)}'
            notify(f'CD {d}   {label}', done / disc['size'])
            with path.open('rb') as reader:
                while chunk := reader.read(BLOCK):
                    done += len(chunk)
                    verify(done <= disc['size'], f'CD {d} 원본 크기가 변경되었습니다.')
                    writer.write(chunk)
    notify(f'CD {d}   병합한 일본판 SHA-256 대조', 1)
    verify(digest(out) == disc['original'], f'CD {d} 병합 결과가 일본판 원본과 다릅니다.')
    shutil.copyfile(DATA/('JP-'+cue.name), cue)
    verify(digest(cue) == disc['original_cue'], f'CD {d} CUE 검증 실패')


def patch_disc(stage, d, audio):
    mono = audio == 'mono'
    output = OUTPUTS[audio]
    suffix = '' if mono else '-Stereo'
    disc = DISCS[d]
    patch = (DATA / f'NADIA-{d}{suffix}-Track01.bps').read_bytes()
    verify(sha(patch) == disc['bps' if mono else 'stereo_bps'], f'CD {d} BPS 파일 손상')
    out = stage / f'NADIA-{d}.bin'
    with out.open('r+b') as stream:
        original = stream.read(disc['tracks'][0]['size'])
        verify(sha(original) == disc['tracks'][0]['sha256'], f'CD {d} 트랙 01 원본 불일치')
        modified = apply_bps(original, patch)
        verify(sha(modified) == disc['patched_track' if mono else 'stereo_track'], f'CD {d} 데이터 트랙 검증 실패')
        stream.seek(0)
        stream.write(modified)
    cue = out.with_suffix('.cue')
    if mono:
        shutil.copyfile(DATA / cue.name, cue)
        expand_audio(out, d)
    # For original stereo keep both the merged CUE and all CD-DA sectors intact.
    verify(digest(cue) == output[cue.name], f'CD {d} CUE 오류')
    verify(out.stat().st_size == disc['dual_size' if mono else 'size'], f'CD {d} 길이 오류')
    verify(digest(out) == output[out.name], f'CD {d} 한글판 검증 실패')


def build(folder, dest, notify, merge_only=False, report=None, audio='mono'):
    verify(audio in MODES, '음성 설정을 확인하세요.')
    folder = Path(folder).resolve()
    dest = Path(dest).resolve()
    verify(not dest.exists(), '결과 폴더가 이미 있습니다. 다른 저장 위치를 지정하세요.\n' + str(dest))
    tracks = identify(folder, notify, report)
    dest.parent.mkdir(parents=True, exist_ok=True)
    required = sum(d['size'] for d in DISCS.values()) if merge_only or audio == 'stereo' else sum(d['dual_size'] for d in DISCS.values()) + max(d['size'] for d in DISCS.values())
    verify(shutil.disk_usage(dest.parent).free >= required + 16*BLOCK,
           f'저장 공간이 부족합니다. 작업 공간을 {(required+16*BLOCK)/1e9:.2f} GB 이상 확보해 주세요.')
    # Only the staging directory is ever opened for writing, including for combined input.
    with tempfile.TemporaryDirectory(dir=dest.parent, prefix='.nadia-') as temp:
        stage = Path(temp) / 'out'
        stage.mkdir()
        step = 23 if merge_only else 13
        for j, d in enumerate(DISCS):
            def progress(msg, fraction):
                notify(msg, 30 + step*j + int((step-3)*fraction))
            merge_disc(stage, d, tracks[d], progress)
            if report:
                report(d, '일본판 검증 완료')
        if not merge_only:
            for j, d in enumerate(DISCS):
                notify(f'CD {d}   {MODES[audio]} 한글 패치 및 검증', 69+10*j)
                patch_disc(stage, d, audio)
                if report:
                    report(d, '한글판 검증 완료')
            for name in ('NADIA-USER.hdm', 'NADIA-KR.m3u'):
                if name.endswith('.hdm'):
                    (stage/name).write_bytes(blank_floppy())
                else:
                    shutil.copyfile(DATA/name, stage/name)
                verify(digest(stage/name) == OUTPUTS[audio][name], name+' 검증 실패')
        verify(not dest.exists(), '이미 존재하는 결과 폴더입니다.')
        stage.rename(dest)
    notify('일본판 BIN/CUE 3쌍을 저장했습니다.' if merge_only else
           f'{MODES[audio]} 한글판 CD 3장과 실행 목록, 저장 플로피를 만들었습니다.', 100)
    return dest


HELP = """일본판 CD 3장을 압축 해제하고, 아래 예시의 Nadia 폴더를 선택하세요.
각각의 BIN이나 CUE 파일을 따로 선택할 필요가 없습니다.

Nadia   ← 이 상위 폴더 선택
    Disc A     Track 01.bin ~ Track 10.bin   +   A.cue
    Disc B     Track 01.bin ~ Track 13.bin   +   B.cue
    Disc C     Track 01.bin ~ Track 15.bin   +   C.cue

• 분할본은 총 38개 BIN이 필요합니다. 01번은 게임 데이터이고
  02번부터는 음성·음악이라서 빼면 안 됩니다.
• 이미 합쳤다면 오디오가 포함된 일본판 BIN이 CD마다 1개씩
  필요합니다. 분할본과 합본이 섞여 있어도 됩니다.
• 파일명과 폴더명은 그대로 두세요. BIN의 SHA-256으로 식별하며
  CUE는 원본과 함께 보관하세요. 결과용 CUE는 자동 생성합니다.
• CUE만 있는 폴더, ISO, CHD, 압축 파일, 한글판은 지원하지 않습니다.

‘원본 검사’로 CD별 파일을 확인할 수 있습니다. 누락 또는 불일치가
나오면 해당 번호의 원본 BIN과 상위 폴더를 다시 확인하세요.

음성 방식을 고른 뒤 ‘한글 패치’를 누르세요.
• 모노는 대사를 양쪽 스피커로 똑같이 재생합니다. 기본값입니다.
  약 2.51 GB이며 80분 CD-R 3장에 들어갑니다.
• 스테레오는 일본판의 좌우 채널을 유지합니다. 약 1.49 GB입니다.
  각 채널에 다른 대사가 있어 한쪽에서만 들릴 수 있습니다.
두 방식은 번역과 자막이 같습니다. FM과 PCM 효과음은 유지합니다.

기존 판에서 바꿀 때는 세이브를 먼저 백업하세요. BIN 3개와 CUE 3개를
모두 교체하고 HDM과 D77은 유지하세요. 다른 버전의 CUE와 섞지 마세요.
KairoTowns는 ‘라이브러리 관리 → 모든 파일 다시 확인’ 후 NADIA-A.cue
항목을 실행하세요. RetroArch에서는 NADIA-KR.m3u를 여세요.

‘원본 병합만’은 일본판 BIN/CUE 3쌍을 Nadia-JP-Merged에 저장합니다.
이 단계는 선택 사항입니다. 한글판만 필요하면 바로 패치하세요."""


def gui():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    import queue
    import threading
    if os.name == 'nt':
        import ctypes
        ctypes.windll.user32.SetProcessDPIAware()
    w = tk.Tk()
    w.title('신비한 바다의 나디아  ·  한글 패치 '+VERSION+'  ·  패처 R9 · 음성 선택')
    w.resizable(True, False)
    w.columnconfigure(0, weight=1)
    w.option_add('*Font', '{Malgun Gothic} 10')
    navy, teal = '#0c2642', '#00665f'
    bold = ('Malgun Gothic', 10, 'bold')
    header = tk.Frame(w, bg=navy, padx=20, pady=13)
    header.grid(sticky='ew')
    tk.Label(header, text='신비한 바다의 나디아', fg='white', bg=navy,
             font=('Malgun Gothic', 16, 'bold')).pack(side='left')
    tk.Label(header, text='FM TOWNS    /    '+VERSION+'    /    R9', fg='#97e7d9', bg=navy).pack(side='right')
    box = ttk.Frame(w, padding=(20,14,20,16))
    box.grid(sticky='ew')
    box.columnconfigure(0, weight=1)
    src, dst = tk.StringVar(), tk.StringVar()
    status = tk.StringVar()
    cards = {}

    def help_window():
        popup = tk.Toplevel(w)
        popup.title('원본 파일 구성과 사용법')
        popup.transient(w)
        content = tk.Text(popup, wrap='word', width=68, height=26, padx=14, pady=10,
                          relief='flat', spacing1=2, spacing3=2)
        scroll = ttk.Scrollbar(popup, command=content.yview)
        content.configure(yscrollcommand=scroll.set)
        content.insert('1.0', HELP)
        content.configure(state='disabled')
        scroll.pack(side='right', fill='y')
        content.pack(fill='both', expand=True)
        popup.bind('<Escape>', lambda e: popup.destroy())

    def choose(field):
        value = filedialog.askdirectory(title='CD A, B, C가 모두 들어 있는 상위 폴더' if field is src else '결과를 저장할 상위 폴더')
        if value:
            field.set(str(Path(value)))
            if field is src and not dst.get():
                dst.set(str(Path(value).parent))

    fields = []

    def entry(row, field):
        e = ttk.Entry(box, textvariable=field, width=60)
        e.grid(row=row, column=0, sticky='ew', pady=5)
        b = ttk.Button(box, text='찾아보기', command=lambda: choose(field))
        b.grid(row=row, column=1, sticky='ew', padx=(10,0))
        fields.extend([e,b])

    ttk.Label(box, text='1    일본판 CD 3장이 들어 있는 상위 폴더', font=bold).grid(row=0, column=0, sticky='w')
    ttk.Button(box, text='폴더 예시와 도움말', command=help_window).grid(row=0, column=1, sticky='e')
    entry(1, src)
    ttk.Label(box, text='압축을 풀고 A·B·C가 든 폴더 하나를 선택하세요. 파일을 하나씩 고를 필요가 없습니다.').grid(row=2, columnspan=2, sticky='w')
    grid = tk.Frame(box, bg='#f0f0f0')
    grid.grid(row=3, columnspan=2, sticky='ew', pady=(10,6))
    for i, (d, disc) in enumerate(DISCS.items()):
        grid.columnconfigure(i, weight=1, uniform='disc')
        card = tk.Frame(grid, bg='#e0ebf3', pady=6)
        card.grid(row=0, column=i, padx=(0 if not i else 6,0), sticky='nsew')
        count = len(disc['tracks'])
        tk.Label(card, text=f'CD {d}   ·   BIN {count}개', font=bold, bg='#e0ebf3', fg=navy).pack()
        cards[d] = tk.StringVar()
        tk.Label(card, textvariable=cards[d], fg='#234966', bg='#e0ebf3').pack()
    ttk.Label(box, text='분할본은 트랙 01부터 마지막 음성 BIN까지 모두 필요합니다. 합본은 CD당 BIN 1개입니다.\n'
              '80분 CD-R 3장용입니다. 각 디스크의 새 CUE로 기록하세요.',
              foreground='#30475a').grid(row=4, columnspan=2, sticky='w')
    ttk.Label(box, text='2    결과를 저장할 위치', font=bold).grid(row=5, columnspan=2, sticky='w', pady=(14,0))
    entry(6, dst)
    ttk.Label(box, text='원본과 기존 결과는 덮어쓰지 않습니다. 모노는 3.4 GB, 스테레오는 1.6 GB의 작업 공간을 권장합니다.',
              foreground='#30475a').grid(row=7, columnspan=2, sticky='w')
    audio = tk.StringVar(value='mono')
    audio_hint = tk.StringVar()
    ttk.Label(box, text='3    CD 음성 출력', font=bold).grid(row=8, columnspan=2, sticky='w', pady=(12, 4))
    choices = tk.Frame(box, bg='#e0ebf3', padx=8, pady=5)
    choices.grid(row=9, columnspan=2, sticky='ew')
    for i, (mode, caption) in enumerate([
            ('mono', '모노  ·  양쪽에 같은 대사 (권장)'),
            ('stereo', '스테레오  ·  원본 좌우 분리')]):
        choices.columnconfigure(i, weight=1, uniform='audio')
        rb = tk.Radiobutton(choices, text=caption, variable=audio, value=mode,
                            font=bold, anchor='w', bg='#e0ebf3', activebackground='#e0ebf3',
                            fg=navy, selectcolor='white')
        rb.grid(row=0, column=i, sticky='ew')
        fields.append(rb)

    def audio_changed(*_):
        choice = audio.get()
        detail = ('대사를 양쪽에서 똑같이 재생합니다.  ·  약 2.51 GB' if choice == 'mono'
                  else '장면에 따라 대사가 한쪽에서만 들립니다.  ·  약 1.49 GB')
        audio_hint.set(f'{output_folder(choice)}  /  {detail}')

    audio.trace_add('write', audio_changed)
    audio_changed()
    ttk.Label(box, textvariable=audio_hint, foreground=teal).grid(
        row=10, columnspan=2, sticky='w', pady=(5, 0))
    progress = ttk.Progressbar(box, maximum=100)
    progress.grid(row=11, columnspan=2, sticky='ew', pady=(14,5))
    ttk.Label(box, textvariable=status).grid(row=12, columnspan=2, sticky='w', pady=(0,10))
    q = queue.Queue()

    def reset(*args):
        for d, disc in DISCS.items():
            cards[d].set(f"트랙 01 ~ {len(disc['tracks']):02}")
        status.set('원본 검사   →   CD별 병합   →   원본 해시 확인   →   한글 패치 및 검증')
        progress['value'] = 0

    def worker(folder, dest, mode, choice):
        def notify(msg, n):
            q.put((msg, n))

        def report(d, info):
            q.put(((d, info), -3))

        try:
            if mode == 'check':
                identify(Path(folder).resolve(), notify, report)
                notify('원본 3장을 확인했습니다. ‘한글 패치’을 눌러 진행하세요.', 100)
                q.put(('', -1))
            else:
                result = build(folder, dest, notify, merge_only=mode == 'merge', report=report, audio=choice)
                q.put((str(result), -1))
        except Exception as exc:
            q.put((str(exc), -2))

    def poll(mode):
        while not q.empty():
            msg, n = q.get()
            if n >= 0:
                status.set(msg)
                progress['value'] = n
                continue
            if n == -3:
                d, info = msg
                cards[d].set(info)
                continue
            for widget in fields:
                widget.configure(state='normal')
            w.protocol('WM_DELETE_WINDOW', w.destroy)
            if n == -2:
                status.set('작업을 중단했습니다. 안내에 따라 선택한 폴더를 확인하세요.')
                messagebox.showerror('확인 필요', msg)
            elif mode != 'check':
                hint = ('일본판 BIN/CUE 3쌍을 만들었습니다. 한글 패치는 적용하지 않았습니다.'
                        if mode == 'merge' else '기존 판은 BIN·CUE 6개를 함께 교체하고 세이브는 유지하세요.\nKairoTowns는 모든 파일 다시 확인 후 CD A, RetroArch는 NADIA-KR.m3u를 여세요.')
                if messagebox.askyesno('병합 완료' if mode == 'merge' else '패치 완료',
                                       msg+'\n\n'+hint+'\n결과 폴더를 열까요?') and os.name == 'nt':
                    os.startfile(msg)
            return
        w.after(80, poll, mode)

    def start(mode):
        folder = src.get().strip().strip('"')
        parent = dst.get().strip().strip('"')
        if not folder or (mode != 'check' and not parent):
            messagebox.showinfo('폴더 선택', '일본판 CD 3장이 있는 상위 폴더를 선택하세요.' if not folder else '저장 위치를 지정하세요.')
            return
        choice = audio.get()
        dest = Path(parent) / ('Nadia-JP-Merged' if mode == 'merge' else output_folder(choice))
        w.protocol('WM_DELETE_WINDOW', lambda: messagebox.showinfo('작업 중', '파일 검증이 끝날 때까지 기다려 주세요.'))
        reset()
        status.set('하위 폴더에서 일본판 BIN을 찾고 있습니다.')
        for widget in fields:
            widget.configure(state='disabled')
        threading.Thread(target=worker, args=(folder,dest,mode,choice)).start()
        w.after(80, poll, mode)

    actions = tk.Frame(box)
    actions.grid(row=13, columnspan=2, sticky='ew')
    for i, (mode, title) in enumerate([('check','원본 검사'),('merge','원본 병합만'),('patch','한글 패치')]):
        actions.columnconfigure(i, weight=2 if i == 2 else 1)
        button = tk.Button(actions, text=title, command=lambda m=mode: start(m),
                           bg=teal if i == 2 else '#d8e1ea', fg='white' if i == 2 else navy,
                           relief='flat', font=bold, pady=9)
        button.grid(row=0, column=i, padx=(0 if not i else 7,0), sticky='ew')
        fields.append(button)
    src.trace_add('write', reset)
    reset()
    w.mainloop()


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        gui()
    else:
        try:
            if len(args) == 2 and args[0] == '--check':
                identify(Path(args[1]).resolve(), lambda s, n: print(s) if sys.stdout else None,
                         lambda d, info: print(d, info) if sys.stdout else None)
            elif ((len(args) == 2 and not args[0].startswith('--')) or
                  (len(args) == 3 and args[0] in ('--merge-only', '--mono', '--stereo'))):
                build(args[-2], args[-1], lambda s, n: print(s) if sys.stdout else None,
                      merge_only=args[0] == '--merge-only',
                      audio='stereo' if args[0] == '--stereo' else 'mono')
            else:
                sys.exit(2)
        except Exception as e:
            if sys.stderr:
                print(e, file=sys.stderr)
            sys.exit(1)
