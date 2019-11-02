#!/usr/bin/env python3

import os
import re
import shutil
from os.path import join, dirname, basename as filename, splitext
from urllib.request import pathname2url

import markdown2
from jinja2 import PackageLoader, Environment


class Post(object):
    def __init__(self, from_file):
        if not os.path.isfile(from_file): raise RuntimeError("not a file")
        self.from_file = from_file
        self.file_name = filename(from_file).rsplit(".")[0]
        self.dir_name = dirname(from_file).rsplit("issue_blog.wiki")[-1].strip("/")
        self.url = wiki_host + pathname2url(self.file_name)
        self._content = None
        self._title = None

    @property
    def content(self):
        if not self._content:
            with open(self.from_file, errors='ignore') as f:
                self._content = f.read(6553600)
        return self._content

    def write(self, body):
        with open(self.from_file, "w+") as f:
            f.write(body)

    @property
    def title(self):
        if not self._title:
            for line in self.content.splitlines():
                if line.startswith("#"):
                    self._title = line.strip().split("#")[-1].strip()
                    return self._title
                self._title = "EMPTY TITLE"
        return self._title


def all_post_file():
    post_basedir = join(root_dir)
    postlist = []
    for root, dirs, files in os.walk(post_basedir):
        for f_name in files:
            # 设置忽略格式
            if not f_name.endswith((".md",)) or f_name in [
                "_Footer.md", "Home.md"
            ]\
                    : continue
            post_path = join(root, f_name)
            c_time = os.stat(post_path).st_ctime
            postlist.append((post_path, c_time))
    return sorted(postlist, key=lambda x:x[1], reverse=True)

def cover_all_post():
    """create posts html format and make up index.html"""
    postlist = []
    for (post_path, _) in all_post_file():
        p = Post(post_path)
        print(p.title)
        postlist.append(p)
    index_t = jinja_env.get_template("index.html")
    with open("./Home.md", "w") as fd:
        fd.write(index_t.render(postlist=postlist))


def push_to_github():
    os.system("""git add * && git commit -m "update" && git push origin master""")


def develop():
    """部署到github"""
    cover_all_post()
    push_to_github()


root_dir = dirname(__file__)
jinja_env = Environment(loader=PackageLoader(__name__))

# 文件输出地址,确定已经git init,可以直接git push origin master
# 博客名字
jinja_env.globals["title"] = "简简单单的博客"

# 博客图标
jinja_env.globals["icon"] = "logo.bmp"

# 直接添加名字和地址
jinja_env.globals["sociallist"] = (("github", "https://github.com/Petelin"),)

wiki_host = "https://github.com/Petelin/issue_blog/wiki/"

if __name__ == "__main__":
    cover_all_post()
