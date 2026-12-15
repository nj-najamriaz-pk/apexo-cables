#!/usr/bin/env python3
"""Inline css/styles.css into every page's <head> (removes the render-blocking
CSS request). Edit css/styles.css, then run:  python3 build-css.py"""
import glob, re

css = open("css/styles.css").read().replace("../fonts/", "fonts/")
css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
css = "\n".join(l.strip() for l in css.splitlines() if l.strip())
block = f"<!-- css:start -->\n<style>\n{css}\n</style>\n<!-- css:end -->"

for page in glob.glob("*.html"):
    html = open(page).read()
    html = re.sub(r'<link rel="stylesheet" href="css/styles.css">', lambda m: block, html)
    html = re.sub(r"<!-- css:start -->.*?<!-- css:end -->", lambda m: block, html, flags=re.S)
    open(page, "w").write(html)
    print("updated", page)
