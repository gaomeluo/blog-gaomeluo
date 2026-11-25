#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从 blog 站 Typecho SQL dump 提取每篇文章的历史阅读量(views)，
写入 content/posts/*.md 的 frontmatter: views: N

用法： python scripts/migrate_views_blog.py <typecho.sql>
"""
import re, sys, glob, os

def extract_values(sql):
    """定位 typecho_contents 的 INSERT，用括号深度扫描出完整 VALUES 段（跳过字符串内括号）。"""
    i = sql.find('INSERT INTO `typecho_contents` VALUES')
    if i < 0:
        return None
    s = sql.find('(', i)
    depth, in_str, esc = 0, False, False
    k = s
    while k < len(sql):
        c = sql[k]
        if in_str:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == "'":
                in_str = False
            k += 1
            continue
        if c == "'":
            in_str = True
        elif c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                # 若后面是 ,( 则还有下一个元组，继续扫；否则 VALUES 结束
                nxt = sql[k + 1:k + 3]
                if nxt == ',(':
                    depth = 0
                    k += 1
                    continue
                return sql[s:k + 1]
        k += 1
    return None

def parse_rows(values):
    """把 VALUES (..),(..) 切成每行的字段列表。"""
    rows, row, buf = [], [], []
    depth, in_str, esc = 0, False, False
    i = 0
    while i < len(values):
        c = values[i]
        if in_str:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == "'":
                in_str = False
            buf.append(c)
            i += 1
            continue
        if c == "'":
            in_str = True; buf.append(c)
        elif c == '(':
            depth += 1
            if depth > 1:
                buf.append(c)
        elif c == ')':
            depth -= 1
            if depth == 0:
                row.append(''.join(buf).strip()); rows.append(row); row = []
            else:
                buf.append(c)
        elif c == ',' and depth == 1:
            row.append(''.join(buf).strip()); buf = []
        elif depth >= 1:
            buf.append(c)
        i += 1
    return rows

def main():
    sql_path = sys.argv[1] if len(sys.argv) > 1 else '_server_export/typecho.sql'
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(sql_path, encoding='utf-8', errors='replace') as f:
        sql = f.read()
    values = extract_values(sql)
    if not values:
        print("未找到 typecho_contents INSERT"); return
    rows = parse_rows(values)
    print(f"解析到 {len(rows)} 行, 字段数样本: {len(rows[0]) if rows else 0}")
    views_by_slug = {}
    for fields in rows:
        if len(fields) < 19:
            continue
        slug_m = re.match(r"^'(.*)'$", fields[2], re.S)
        if not slug_m:
            continue
        slug = slug_m.group(1)
        try:
            views = int(fields[-2])
        except ValueError:
            continue
        views_by_slug[slug.lower()] = views
    print(f"提取到 {len(views_by_slug)} 个 slug 的阅读量")
    changed = 0
    for p in glob.glob(os.path.join(root, 'content', 'posts', '*.md')):
        with open(p, encoding='utf-8') as f:
            txt = f.read()
        fm_m = re.match(r'^---\s*\n(.*?)\n---\s*\n', txt, re.S)
        if not fm_m:
            continue
        fm = fm_m.group(1)
        s_m = re.search(r'(?m)^slug\s*:\s*"?([^"\n]+)"?\s*$', fm)
        slug = (s_m.group(1).strip() if s_m else os.path.splitext(os.path.basename(p))[0])
        v = views_by_slug.get(slug.lower())
        if v is None:
            continue
        if re.search(r'(?m)^views\s*:', fm):
            new_fm = re.sub(r'(?m)^views\s*:.*$', f'views: {v}', fm)
        else:
            new_fm = fm + f'\nviews: {v}'
        with open(p, 'w', encoding='utf-8') as f:
            f.write('---\n' + new_fm + '\n---\n' + txt[fm_m.end():])
        changed += 1
    print(f"已写入 {changed} 篇文章的 views 字段")

if __name__ == '__main__':
    main()
