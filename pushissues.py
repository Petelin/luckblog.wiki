#!/usr/bin/env python3
import os

import pure
from github import Github

g = Github(os.getenv("github_access_token"))
repo = g.get_repo("Petelin/issue_blog")
issue_cache = {}

def all_issues():
    for elem in repo.get_issues(state="open"):
        issue_cache[elem.title] = elem

def cover_all_post():
    """create posts html format and make up index.html"""
    for (post_path, _) in pure.all_post_file()[::-1]:
        p = pure.Post(post_path)
        localbody = p.content

        if p.title not in issue_cache:
            print("create", p.title, p.dir_name)

            labels = {p.dir_name}
            if p.dir_name != "fromweb":
                labels.add("fromapi")

            repo.create_issue(title=p.title, body=localbody,labels=labels,assignee="Petelin")
        else:
            issue = issue_cache[p.title]
            if hash(localbody) != hash(issue.body):
                issue.edit(body=localbody)
                print("update to lasted: ", p.title)
            else:
                print("not change: ", p.title)

if __name__ == '__main__':
    all_issues()
    cover_all_post()
