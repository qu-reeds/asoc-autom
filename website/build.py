#!/usr/bin/env python3
"""Build a disposable, read-only projection of tracked research for Zensical."""
from __future__ import annotations

import html
import json
import posixpath
import re
import shutil
import subprocess
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
ASSETS = set('.png .jpg .jpeg .svg .webp .gif .pdf .csv .tsv .json .jsonl .txt .py .sh .toml .rs .ipynb .bib .tex .yaml .yml .zip .diff .patch .dat .webm .mp4 .conf'.split())
FRONT = re.compile(r'\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)', re.S)
LINK = re.compile(r'\]\((<?)([^\s)#>]+\.md)(>?)(?=[#)\s])', re.I)


def tracked(root):
    raw = subprocess.check_output(['git', '-C', str(root), 'ls-files', '-z'], text=True)
    return [PurePosixPath(p) for p in raw.split('\0') if p]


def public_path(p):
    if p.as_posix() in ('website/README.md', 'holds/README.md'):
        return True
    return (not any(part.startswith('.') for part in p.parts)
            and p.parts[0] not in {'website', 'holds', 'site'}
            and p.parts[:2] != ('observatory', 'runs')
            and p.as_posix() not in {'flux/run.json', 'flux/feedback.json', 'zensical.toml'}
            and (p.suffix.lower() in ASSETS | {'.md'} or p.name == 'LICENSE'))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def heading(text, fallback):
    m = FRONT.match(text)
    if m:
        t = re.search(r'^title:[ \t]*(.+)$', m[1], re.M)
        if t:
            return t[1].strip().strip('"\'')
        text = text[m.end():]
    h = re.search(r'^#\s+(.+)$', text, re.M)
    return h[1].strip() if h else fallback


def label(s):
    return s.replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]')


def markdown(text, src, aliases):
    # Existing research fields are not necessarily valid YAML. Preserve all of them
    # in the page, but hand Zensical only a safe title (and optional description).
    m = FRONT.match(text)
    if m:
        title = heading(text, src.stem.replace('-', ' '))
        desc = re.search(r'^(?:description|desc):[ \t]*(.+)$', m[1], re.M)
        meta = '---\ntitle: ' + json.dumps(title, ensure_ascii=False) + '\n'
        if desc:
            meta += 'description: ' + json.dumps(desc[1].strip().strip('"\''), ensure_ascii=False) + '\n'
        text = meta + '---\n\n' + text[m.end():].lstrip('\n')
        if src.parts[0] not in {'blog', 'texts'}:
            text = meta + '---\n\n<details><summary>Record metadata</summary><pre>' + html.escape(m[1]) + '</pre></details>\n\n' + text.split('---\n\n', 1)[1]
    def replace(m):
        raw = unquote(m[2])
        if raw.startswith('/') or '://' in raw:
            return m[0]
        old = posixpath.normpath(posixpath.join(src.parent.as_posix(), raw))
        if old not in aliases:
            return m[0]
        new = posixpath.relpath(aliases[old], src.parent.as_posix())
        return '](' + m[1] + quote(new, safe='/.-_') + m[3]
    text = LINK.sub(replace, text)
    if src.parent.as_posix() == 'texts/automate-asocial':
        text = text.replace('%series_toc%', '[French original](original.md) · [English translation](translation.md)')
        text = text.replace('](automate-asocial-original)', '](original.md)').replace('](automate-asocial-translation)', '](translation.md)')
    return text


def project(root):
    root = root.resolve()
    target = root / '.site-build' / 'docs'
    if target.is_symlink() or target.parent.is_symlink():
        raise RuntimeError('Refusing a symlinked build directory')
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    files = tracked(root)
    mapping = {p: p for p in files if public_path(p)}
    # Site-owned pages and browser assets are separate from research. No research
    # script is run by the builder, and arbitrary standalone HTML is not copied.
    for p in files:
        if p.parts[:2] == ('website', 'pages') and len(p.parts) >= 3:
            mapping[p] = PurePosixPath(*p.parts[2:])
    mapping[PurePosixPath('docs/index.html')] = PurePosixPath('observatory/live.html')
    used = set(mapping.values())
    aliases = {}
    for src, dest in list(mapping.items()):
        if dest == PurePosixPath('README.md') or (dest.name == 'README.md' and dest.with_name('index.md') in used):
            name = 'project' if dest.parent == PurePosixPath('.') else 'README-source'
            candidate = dest.with_name(name + '.md')
            n = 2
            while candidate in used:
                candidate = dest.with_name(f'{name}-{n}.md')
                n += 1
            mapping[src] = candidate
            used.add(candidate)
            aliases[src.as_posix()] = candidate.as_posix()
    for src, dest in sorted(mapping.items()):
        source = root.joinpath(*src.parts)
        if not source.is_file() or source.is_symlink() or not source.resolve().is_relative_to(root):
            continue
        out = target.joinpath(*dest.parts)
        if out.exists():
            # Authored research wins over a presentation-only path. No new task
            # or manual navigation entry is required to resolve an ordinary collision.
            print(f'Projection path already present: {dest}; retaining first copy')
            continue
        if src.suffix.lower() == '.md':
            write(out, markdown(source.read_text(encoding='utf-8'), dest, aliases))
        else:
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, out)

    def entry(directory):
        return next((n for n in ('index.md', 'README.md') if (directory / n).is_file()), None)

    # Generate only missing folder indexes; native navigation is always automatic.
    folders = {parent for p in target.rglob('*.md') for parent in p.parents
               if parent != target and parent.is_relative_to(target)}
    for directory in sorted(folders, key=lambda p: (-len(p.parts), str(p))):
        if entry(directory) or directory == target / 'blog':
            continue
        children = [p for p in sorted(directory.iterdir()) if p.is_dir() and entry(p)]
        pages = sorted(directory.glob('*.md'))
        write(directory / 'index.md', '# ' + directory.name.replace('-', ' ').title() + '\n\n' +
              '\n'.join([f'- [{label(heading(p.read_text(encoding="utf-8"), p.stem))}]({quote(p.name)})' for p in pages] +
                        [f'- [{label(p.name)}]({quote(p.name)}/{entry(p)})' for p in children]) + '\n')
    blog = target / 'blog'
    blog.mkdir(exist_ok=True)
    posts = sorted((p for p in blog.rglob('*.md') if p.name not in ('index.md', 'README.md')),
                   key=lambda p: p.name, reverse=True)
    if not entry(blog):
        write(blog / 'index.md', '# Blog\n\nNotes on the evolving swarm substrate.\n\n' +
              '\n'.join(f'- {p.name[:10]} · [{label(heading(p.read_text(encoding="utf-8"), p.stem))}]({quote(p.relative_to(blog).as_posix())})' for p in posts) + '\n')
    if not entry(target):
        project_readme = aliases.get('README.md', 'project.md')
        sections = [p for p in sorted(target.iterdir()) if p.is_dir() and entry(p)
                    and p.name not in ('assets', 'blog', 'observatory')]
        write(target / 'index.md', '# Acentric automata\n\n'
              '![Interlacing paths, a study in acentric form](assets/acentric.svg){ .cover-art }\n\n'
              'Pierre Rosenstiehl and Jean Petitot · 1974\n\n'
              'A reading of the article and an experiment in collective research without a coordinator.\n\n'
              '[The article](texts/automate-asocial/index.md) · [Companion in progress](lines/the-companion.md) · '
              '[Blog](blog/index.md) · [Observatory](observatory/index.md)\n\n'
              '## The shared medium\n\n' + '\n'.join(f'- [{label(p.name)}]({quote(p.name)}/{entry(p)})' for p in sections) +
              f'\n\n[Project README]({project_readme})\n\n'
              'This is a view of integrated research, not a finished scholarly edition. Records may be provisional or superseded.\n')
    print(f'Projected {len(mapping)} files and {len(posts)} blog posts into {target}')
    return target


if __name__ == '__main__':
    project(ROOT)
