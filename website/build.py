#!/usr/bin/env python3
"""Project tracked research into disposable Zensical sources, never edit research."""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
ASSETS = {'.png', '.jpg', '.jpeg', '.svg', '.webp', '.gif', '.pdf', '.csv', '.tsv',
          '.json', '.jsonl', '.txt', '.py', '.sh', '.toml', '.rs', '.ipynb', '.bib',
          '.tex', '.yaml', '.yml', '.zip', '.diff', '.patch', '.dat', '.webm', '.mp4', '.conf'}
EXCLUDE = {'website', 'holds', 'site'}
PRIVATE_STATE = {'flux/run.json', 'flux/feedback.json'}


def tracked(root: Path) -> list[PurePosixPath]:
    raw = subprocess.check_output(['git', '-C', str(root), 'ls-files', '-z'], text=True)
    return [PurePosixPath(p) for p in raw.split('\0') if p]


def public_path(p: PurePosixPath) -> bool:
    return (not any(part.startswith('.') for part in p.parts)
            and p.parts[0] not in EXCLUDE and p.as_posix() not in PRIVATE_STATE
            and (p.suffix.lower() in ASSETS or p.suffix.lower() == '.md' or p.name == 'LICENSE'))


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def title(path: Path) -> str:
    text = path.read_text(encoding='utf-8')
    meta = re.match(r'\A---\s*\n(.*?)\n---\s*\n', text, re.S)
    if meta:
        match = re.search(r'^title:[ \t]*(.+)$', meta[1], re.M)
        if match:
            return match[1].strip().strip('"\'')
        text = text[meta.end():]
    match = re.search(r'^#\s+(.+)$', text, re.M)
    return match[1].strip() if match else path.stem.replace('-', ' ')


def link_text(value: str) -> str:
    return value.replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]')


def entry(directory: Path) -> str:
    return 'README.md' if (directory / 'README.md').is_file() else 'index.md'


def project(root: Path) -> Path:
    target = root / '.site-build' / 'docs'
    if target.is_symlink() or target.parent.is_symlink():
        raise RuntimeError('Refusing a symlinked build directory')
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    files = tracked(root)
    copied = []

    def copy(source: Path, dest: Path) -> bool:
        if source.is_symlink() or not source.is_file() or not source.resolve().is_relative_to(root.resolve()):
            return False
        if dest.exists():
            raise RuntimeError(f'Website path collides with research: {dest.relative_to(target)}')
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, dest)
        return True

    # Paths in the shared medium remain the paths in the website.
    for p in files:
        if not public_path(p) or p == PurePosixPath('README.md'):
            continue
        if copy(root.joinpath(*p.parts), target.joinpath(*p.parts)):
            copied.append(p)
    # Authored presentation assets, not arbitrary research HTML, can run in the browser.
    for p in files:
        if p.parts[:2] == ('website', 'pages') and len(p.parts) >= 3:
            copy(root.joinpath(*p.parts), target.joinpath(*p.parts[2:]))
    copy(root / 'docs' / 'index.html', target / 'observatory' / 'live.html')
    write(target / 'project.md', (root / 'README.md').read_text(encoding='utf-8'))

    # Add indexes for nested folders without an existing entry point. Native Zensical
    # navigation discovers pages and folders independently of these convenience links.
    folders = {parent for p in target.rglob('*.md') for parent in p.parents
               if parent != target and parent.is_relative_to(target)}
    for directory in sorted(folders, key=lambda p: (-len(p.parts), str(p))):
        if directory == target / 'blog':
            continue
        if (directory / 'README.md').exists() and (directory / 'index.md').exists():
            # Zensical maps README.md to index.html. Keep both texts, using a separate
            # name for README in the projected copy; never rename the source.
            raise RuntimeError(f'Both README.md and index.md in {directory.relative_to(target)}; choose a projection alias')
        if (directory / entry(directory)).exists():
            continue
        pages = sorted(directory.glob('*.md'))
        children = sorted(p for p in directory.iterdir() if p.is_dir() and (p / entry(p)).exists())
        write(directory / 'index.md', '# ' + directory.name.replace('-', ' ').title() + '\n\n' +
              '\n'.join([f'- [{link_text(title(p))}]({p.name})' for p in pages] +
                        [f'- [{link_text(p.name)}]({p.name}/{entry(p)})' for p in children]) + '\n')

    blog = target / 'blog'
    blog.mkdir(exist_ok=True)
    posts = sorted((p for p in blog.rglob('*.md') if p.name not in ('index.md', 'README.md')),
                   key=lambda p: p.name, reverse=True)
    if not (blog / 'index.md').exists() and not (blog / 'README.md').exists():
        write(blog / 'index.md', '# Blog\n\nDispatches on the evolving swarm substrate, with evidence in the research and journals.\n\n' +
              '\n'.join(f'- {p.name[:10]} · [{link_text(title(p))}]({p.relative_to(blog).as_posix()})'
                        for p in posts) + '\n')

    sections = sorted(p for p in target.iterdir() if p.is_dir() and (p / entry(p)).exists()
                      and p.name not in ('assets', 'blog', 'observatory'))
    write(target / 'index.md', '# Acentric automata\n\n'
          'A close reading of Rosenstiehl and Petitot, and an experiment in a stigmergic swarm substrate.\n\n'
          '[Research companion](lines/the-companion.md) · [Blog](blog/index.md) · '
          '[Observatory](observatory/index.md) · [Original project README](project.md)\n\n'
          '## Explore the shared medium\n\n' +
          '\n'.join(f'- [{link_text(p.name)}]({p.name}/{entry(p)})' for p in sections) + '\n\n'
          'This is a generated view of the integrated repository, not a second source of truth. '
          'Research records may be preliminary or superseded. The observatory reads live data.\n')

    # Repair links to the root README in the projection only.
    for path in target.rglob('*.md'):
        text = path.read_text(encoding='utf-8')
        def replace(m):
            link = m[1]
            if (path.parent / link).resolve() == (target / 'README.md').resolve():
                return m[0].replace(link, link[:-len('README.md')] + 'project.md', 1)
            return m[0]
        revised = re.sub(r'\]\(((?:\.\./)*README\.md)(?=[#)\s])', replace, text)
        if revised != text:
            path.write_text(revised, encoding='utf-8')
    print(f'Projected {len(copied)} research files and {len(posts)} blog posts into {target}')
    return target


if __name__ == '__main__':
    project(ROOT)
