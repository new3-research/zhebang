"""Account for each audited proof exactly once, independently of shared definitions."""
import argparse
import re
from models import LIB, ROOT, rows, link
from observations import rows as read_table

CHECKS = {
    'People.sourceExists': '档案至少有一轨记录',
    'People.originalOnly': '仅有原片时不认作解说提及',
    'People.symmetric': '同一期出现的对称性',
    'People.recorded': '档案时间线非空',
}


def render():
    proofs = list(rows('proofs'))
    reps = {proof: name for name, _, proof, _ in rows('models')}
    related = list(rows('related'))
    rest = dict(related)
    deps = dict(rows('dependencies'))
    names = {p for p, _, _ in proofs}
    if (len(names) != len(proofs) or len(rest) != len(related) or reps.keys() & rest.keys()
            or names != reps.keys() | rest.keys() or names != deps.keys()
            or {p for p, t in related if t == '-'} != CHECKS.keys()):
        raise ValueError('请检查定理清单、代表定理和 related.tsv 的重复或遗漏')
    scenes = {t for _, ts, _, _ in read_table(ROOT / 'observations/events.tsv') for t in ts.split('|')}
    quotes = {t for _, t, *_ in rows('originals')}
    if set(reps.values()) != quotes or scenes != quotes:
        raise ValueError('理论、原话和观测未对齐')
    out = ['# 从 Lean 定理反查剧情与解说', '',
           f'{len(names)} 条定理中，{len(reps)} 条用作理论库的代表定理，'
           f'{len(rest)-len(CHECKS)} 条是同主题的补充证明、反例或比较，'
           f'{len(CHECKS)} 条只检查人物档案。', '',
           '点击定理查源码，点击主题查蓝字，点击「观测」查剧情和字幕。'
           '「引用定义」表示 Lean 在定理类型或证明中找到了该条目的定义。'
           '「同主题」表示人工归类，可能采用不同定义。两者均不意味着折棒说过证明的结论。', '',
           '[全部定义依赖](dependencies.tsv)包含共享定义的间接引用，不能单凭它判断语义归属。'
           '[人工关联表](related.tsv)只维护非代表定理。', '']
    current = None
    for proof, file, line in proofs:
        if current != file:
            current = file
            out += [f'## {file}', '', '| 定理 | 用途 | 原话与剧情 |', '|---|---|---|']
        links = []
        role = '代表' if proof in reps else '补充'
        refs = deps[proof].split('|')
        if proof in reps and reps[proof] not in refs:
            raise ValueError(proof)
        if proof in CHECKS:
            role = '档案校验'
            links.append(CHECKS[proof])
        else:
            for title in reps.get(proof, rest.get(proof)).split('|'):
                if title not in quotes:
                    raise ValueError((proof, title))
                slug = re.sub(r'[^\w-]', '', title).lower()
                how = '引用定义' if title in refs else '同主题'
                links.append(f'[{title}](README.md#{slug}) · [观测](../observations/README.md#{slug})（{how}）')
        out.append(f'| {link(proof, file, line)} | {role} | {"<br>".join(links)} |')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    dest = LIB / 'reverse.md'
    text = render()
    if parser.parse_args().check:
        if dest.read_text() != text:
            raise SystemExit('请运行 python3 scripts/reverse.py 更新反查表')
    else:
        dest.write_text(text)
