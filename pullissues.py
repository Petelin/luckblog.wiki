#!/usr/bin/env python3

import pure
from pushissues import issue_cache, all_issues


def download_issues():
    """create posts html format and make up index.html"""
    for (post_path, _) in pure.all_post_file():
        p = pure.Post(post_path)
        if p.title in issue_cache:
            issue = issue_cache[p.title]
            if hash(p.content) != hash(issue.body):
                print("double check equal: ",p.title, p.content == issue.body)
                p.write(issue.body)
                print("update", p.title)
            issue_cache.pop(p.title)

    for issue in issue_cache.values():
        with open("./fromweb/"+issue.title+".md", "w+") as f:
            print("create", issue.title)
            f.write(issue.body)

if __name__ == '__main__':
    all_issues()
    download_issues()
